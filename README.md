# OmniStore Iterative Learning Agent 🤖📈

Welcome to the OmniStore Assistant! This project features an AI agent built with the **Google Agent Development Kit (ADK)** that doesn't just follow rules—it actually **learns** from experts in real-time.

## 🌟 The Main Use Case: Iterative Learning
Imagine you have a new store employee. Usually, they only know what's in the handbook (the "Core List"). But what if a customer asks a question that's NOT in the handbook? 

In this project, a **Domain Expert** can talk to the agent and teach it new info on the fly. 
- **The Magic Words**: When the expert says **"NEW INFO INCOMING"**, the agent listens carefully and saves that knowledge forever.
- **Result**: The next time *anyone* asks that same question, the agent will remember the answer!

## 🧒 Code Explanation (The "Kid Version")

Think of this project like a Lego Robot helper:

1.  **The Brain (`agent.py`)**: This is the robot's head. It has a tiny instruction book inside that tells it how to be polite and where to look for answers.
2.  **The Suitcase (`Dockerfile`)**: Since the robot needs to travel to the "Cloud" (the magic sky computers), we pack it into a digital suitcase so it has everything it needs to run.
3.  **The Secret Notebook (`save_extra_knowledge`)**: This is where the robot writes down new things it learns. It uses a magic pen to write in a library far away (Cloud Storage). 
4.  **Checking the Notebook (`search_extra_knowledge`)**: If someone asks a question the robot doesn't know, it quickly runs to its notebook to see if an expert taught it the answer earlier.
5.  **The Sky Hotel (**Cloud Run**)**: This is where the robot lives. It stays asleep to save energy (and money!) until someone knocks on its door to chat.

---

## 📸 See it in Action!

### 1. Teaching the Robot
When we find something new, we use the keyword **"NEW INFO INCOMING"**. The robot uses its `save_extra_knowledge` tool to write it in the magic notebook.

![Saving New Info](learning_save.png)

### 2. The Robot Remembers
Once saved, the robot can now answer that question perfectly using its `search_extra_knowledge` tool!

![Retrieving Info](learning_retrieve.png)

---

## 🚀 How to Deploy (The Secure Way)

We deploy this using **Google Cloud Run** and **Workload Identity**. This means we **never** have to put scary passwords or API keys inside our code.

### Step 1: Give the Agent its "Badges" (Permissions)
We tell Google Cloud that our agent is allowed to use AI and talk to the storage library:
```bash
# Allow it to use the smart Brain (Gemini)
gcloud projects add-iam-policy-binding [YOUR_PROJECT_ID] \
    --member="serviceAccount:[YOUR_SERVICE_ACCOUNT]" \
    --role="roles/aiplatform.user"

# Allow it to write in its Notebook (Storage)
gcloud projects add-iam-policy-binding [YOUR_PROJECT_ID] \
    --member="serviceAccount:[YOUR_SERVICE_ACCOUNT]" \
    --role="roles/storage.admin"
```

### Step 2: Push it to the Cloud
We send our "Suitcase" (the code) to its new home in the Sky Hotel:
```bash
gcloud run deploy omni-agent \
    --source . \
    --service-account="[YOUR_SERVICE_ACCOUNT]" \
    --project=[YOUR_PROJECT_ID] \
    --region=us-central1 \
    --allow-unauthenticated \
    --set-env-vars="GCP_PROJECT_ID=[YOUR_PROJECT_ID],GCP_BUCKET_NAME=[YOUR_BUCKET_NAME],STORAGE_PATH=knowledge.json"
```

*Don't forget to replace the `[...]` parts with your own secret details!*
