# Deploying UpshiftAI (free tiers)

One Render web service, a MongoDB Atlas database and Brevo for email.

## 1. Database (MongoDB Atlas)
1. Create an account at https://www.mongodb.com/cloud/atlas and a **free** cluster.
2. Add a database user with a password.
3. Under Network Access, allow `0.0.0.0/0` (Render's addresses change; the password protects the database).
4. Copy the connection string and put `/upshift` before the `?`.

## 2. Load the course content
From the project folder, in Git Bash:

```bash
read -rs -p "Atlas connection string: " MONGODB_URI && export MONGODB_URI
node scripts/python.js load_content.py
unset MONGODB_URI
```

## 3. Email (Brevo)
Render's free services block the ports Gmail sending uses, so the hosted app uses Brevo.
1. Create a free account at https://www.brevo.com.
2. Add and verify your address as a **sender**.
3. Create an **API key** (not an SMTP key).

## 4. Hosting (Render)
1. Push the project to GitHub.
2. At https://render.com choose **New > Blueprint** and select the repository.
3. Enter `MONGODB_URI`, `BREVO_API_KEY` and `EMAIL_FROM` when asked.

## Good to know
- The free service sleeps when idle, so the first visit after a while is slow.
- Hints are not deployed; "Get a hint" says the service is not running.
- Mail sent from a free address such as Gmail through Brevo may land in spam. A domain of your own fixes that.
- After editing `content/tracks.json`, repeat step 2.
