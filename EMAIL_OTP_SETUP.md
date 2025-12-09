# Email OTP Setup Complete! 📧

## What Changed

I've successfully replaced Firebase Phone Auth with **Email OTP** using Resend. Here's what was implemented:

### 1. **New API Route** (`/api/send-otp`)
- Generates 6-digit OTP codes
- Sends beautiful HTML emails via Resend
- Stores OTPs temporarily (5-minute expiration)
- Verifies OTP codes

### 2. **Updated Security Page**
- Removed Firebase Phone Auth
- Now looks up employee's **email** instead of phone number
- Sends OTP via email
- Verifies OTP through API

### 3. **Updated DepotCard**
- Now normalizes email addresses from Excel uploads
- Handles various email column names: `email`, `Email`, `emailAddress`, `emailId`

### 4. **Environment Variable**
- Added `RESEND_API_KEY` to `.env.local`

---

## How to Use

### Step 1: Update Your Employee Excel Files
Add an **email column** to your employee data. The system will automatically detect these column names:
- `email`
- `Email`
- `emailAddress`
- `emailId`

Example:
```
Employee ID | Name          | Email
KM-2024-001 | John Doe      | john@example.com
KM-2024-002 | Jane Smith    | jane@example.com
```

### Step 2: Re-upload Employee Data
1. Go to Admin Dashboard
2. Click "Update Employee Database" on each depot
3. Upload your Excel file with email addresses

### Step 3: Test the Login Flow
1. Go to Security Page
2. Enter an Employee ID
3. Check the employee's email for OTP (check spam folder too!)
4. Enter the 6-digit code
5. Success! 🎉

---

## Email Template

The OTP email includes:
- ✅ Beautiful dark-themed design
- ✅ Large, easy-to-read OTP code
- ✅ 5-minute validity timer
- ✅ Security warnings
- ✅ Employee ID confirmation
- ✅ Timestamp

---

## Important Notes

### Resend Free Tier
- **3,000 emails/month** for free
- Perfect for your use case!

### Email Sender
Currently using: `onboarding@resend.dev`

**For production**, you should:
1. Add your own domain in Resend dashboard
2. Update the "from" address in `/api/send-otp/route.ts`

### OTP Storage
Currently stored in memory (Map). For production with multiple servers, consider:
- Redis
- Database
- Firebase Realtime Database

---

## Troubleshooting

### "No email address registered"
- Make sure your Excel file has an email column
- Re-upload the employee data

### Email not received
- Check spam/junk folder
- Verify the email address is correct in Firestore
- Check Resend dashboard for delivery status

### OTP expired
- OTPs expire after 5 minutes
- Request a new one by re-entering Employee ID

---

## Next Steps

1. ✅ Add email column to all employee Excel files
2. ✅ Re-upload employee data for all depots
3. ✅ Test the login flow
4. 🔜 (Optional) Add your own domain to Resend
5. 🔜 (Optional) Implement Redis for OTP storage in production

---

**You're all set!** 🚀
