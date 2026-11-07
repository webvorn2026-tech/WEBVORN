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
    const { name, email, phone, company, service, budget, details } = req.body || {};

    if (!name || !email) {
      return res.status(400).json({ error: 'Name and email are required fields.' });
    }

    const submissionTime = new Date().toISOString();
    const leadData = {
      name: String(name).trim(),
      email: String(email).trim(),
      phone: phone ? String(phone).trim() : 'Not provided',
      company: company ? String(company).trim() : 'Not provided',
      service: service || 'General Consultation',
      budget: budget || 'Flexible',
      details: details ? String(details).trim() : '',
      submittedAt: submissionTime,
    };

    console.log('[Webvorn New Project Lead]:', JSON.stringify(leadData, null, 2));

    // Optional webhook forwarder (e.g. Discord, Telegram, Slack, or Zapier/Make if env set)
    if (process.env.LEAD_WEBHOOK_URL) {
      try {
        await fetch(process.env.LEAD_WEBHOOK_URL, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            content: `🚀 **New Webvorn Lead from ${leadData.name}**\n• Email: ${leadData.email}\n• Phone: ${leadData.phone}\n• Service: ${leadData.service}\n• Budget: ${leadData.budget}\n• Details: ${leadData.details}`
          })
        });
      } catch (webhookErr) {
        console.error('Webhook dispatch error:', webhookErr);
      }
    }

    return res.status(200).json({
      success: true,
      message: 'Thank you! Your project inquiry has been received by Webvorn.',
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

