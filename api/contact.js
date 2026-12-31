// Vercel Serverless Function: /api/contact
export default async function handler(req, res) {
  // Set CORS headers
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method Not Allowed' });
  }

  try {
    const { name, email, phone, company, service, budget, details, type, website_hp } = req.body || {};

    // Honeypot anti-spam check (bots fill hidden fields)
    if (website_hp) {
      return res.status(200).json({ success: true, message: 'Received.' });
    }

    const isNewsletter = type === 'newsletter';
    if (!email || (!isNewsletter && !name)) {
      return res.status(400).json({ error: 'Name and email are required fields.' });
    }

    const submissionTime = new Date().toISOString();
    const leadData = {
      type: isNewsletter ? 'newsletter' : 'project_inquiry',
      name: name ? String(name).trim() : 'Newsletter Subscriber',
      email: String(email).trim(),
      phone: phone ? String(phone).trim() : 'Not provided',
      company: company ? String(company).trim() : 'Not provided',
      service: isNewsletter ? 'Newsletter' : (service || 'General Consultation'),
      budget: budget || 'Flexible',
      details: details ? String(details).trim() : '',
      submittedAt: submissionTime,
    };

    console.log('[Webvorn New Lead]:', JSON.stringify(leadData, null, 2));

    // Optional webhook forwarder (Discord, Telegram, Slack, Zapier, Make)
    if (process.env.LEAD_WEBHOOK_URL) {
      try {
        await fetch(process.env.LEAD_WEBHOOK_URL, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            content: isNewsletter
              ? `📬 **New Webvorn Newsletter Subscriber:** ${leadData.email}`
              : `🚀 **New Webvorn Lead from ${leadData.name}**\n• Email: ${leadData.email}\n• Phone: ${leadData.phone}\n• Service: ${leadData.service}\n• Budget: ${leadData.budget}\n• Details: ${leadData.details}`
          })
        });
      } catch (webhookErr) {
        console.error('Webhook dispatch error:', webhookErr);
      }
    }

    // Optional Resend email notification (set RESEND_API_KEY & LEAD_TO_EMAIL in Vercel)
    if (process.env.RESEND_API_KEY) {
      try {
        await fetch('https://api.resend.com/emails', {
          method: 'POST',
          headers: {
            'Authorization': `Bearer ${process.env.RESEND_API_KEY}`,
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            from: 'Webvorn Leads <onboarding@resend.dev>',
            to: [process.env.LEAD_TO_EMAIL || 'webvorn2026@gmail.com'],
            subject: isNewsletter
              ? `New Webvorn Newsletter Subscriber: ${leadData.email}`
              : `New Webvorn Project Brief: ${leadData.name} (${leadData.service})`,
            text: JSON.stringify(leadData, null, 2),
          }),
        });
      } catch (mailErr) {
        console.error('Resend dispatch error:', mailErr);
      }
    }

    return res.status(200).json({
      success: true,
      message: isNewsletter
        ? 'Subscribed to Webvorn updates!'
        : 'Thank you! Your project inquiry has been received by Webvorn.',
      lead: {
        name: leadData.name,
        service: leadData.service
      }
    });
  } catch (error) {
    console.error('Contact API Error:', error);
    return res.status(500).json({ error: 'Internal server error processing inquiry.' });
  }
}

