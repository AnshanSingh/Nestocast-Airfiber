const express = require("express");
const bodyParser = require("body-parser");
const cors = require("cors");
const nodemailer = require("nodemailer");

const app = express();
const PORT = 5000;

// Middlewares
app.use(cors());
app.use(bodyParser.json());

// Route to handle form submission
app.post("/send-email", async (req, res) => {
  const { name, email, subject, message } = req.body;

  try {
    // Configure your email transport
    let transporter = nodemailer.createTransport({
      service: "gmail", // or use Outlook, Yahoo etc.
      auth: {
        user: "yourgmail@gmail.com", // your email
        pass: "your_app_password", // use App Password (not your Gmail password)
      },
    });

    // Email options
    let mailOptions = {
      from: email,
      to: "yourgmail@gmail.com", // where you want to receive emails
      subject: `New Contact Form Submission: ${subject}`,
      text: `
        Name: ${name}
        Email: ${email}
        Subject: ${subject}
        Message: ${message}
      `,
    };

    // Send email
    await transporter.sendMail(mailOptions);

    res.status(200).json({ success: true, message: "Email sent successfully!" });
  } catch (error) {
    console.error(error);
    res.status(500).json({ success: false, message: "Email failed to send." });
  }
});

app.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});
