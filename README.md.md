# MCA CHATBOT

## 

## 📌 Features

Intent detection using keyword-based matching and stemming



Predefined knowledge base stored in JSON format



Logging of all conversations for future reference



Simple command-line interface



Handles over 25 different intent categories



#### 🛠️ Requirements

Install the following Python packages before running the chatbot:

bash

Copy

Edit

pip install nltk

NLTK's tokenizer also needs to download the 'punkt' model:

python

Copy

Edit

import nltk

nltk.download('punkt')



📁 Project Structure

bash

Copy

Edit

mca\_admission\_chatbot/

│

├── knowledge\_base.json         # Contains responses to predefined intents

├── conversation\_log.txt        # Logs all user-bot interactions

├── chatbot.py                  # Main chatbot script

├── README.md                   # Project documentation

🚀 How to Run

Make sure knowledge\_base.json exists in the same directory.



Run the chatbot script using:

bash

Copy

Edit

python chatbot.py

Start chatting! To exit, type quit or exit.



#### 💬 Sample Conversation

vbnet

Copy

Edit

You: What are the MCA admission fees?

Bot: The tuition fee for the MCA program is ₹1,20,000 per year. Additional charges may apply for hostel and materials.



You: Tell me about scholarships

Bot: Scholarships are available for the top 10% scorers in the entrance exam. Need-based financial aid is also offered.

📚 Knowledge Base

All responses are stored in knowledge\_base.json. You can easily modify or expand this file to include more questions and answers.



📝 Logs

All interactions are saved in a file named conversation\_log.txt with the following format:



vbnet

Copy

Edit

User: Your question

Intent: matched\_intent

Bot: Bot's response

📦 Future Improvements

Add GUI/web interface



Use machine learning for more flexible intent detection



Add multilingual support



📧 Contact

For queries related to the chatbot or MCA admissions, reach out to:



📩 mcaadmissions@spcputtur.ac.in

📞 +91-9480010171



🏁 License

This project is open-source and free to use for educational or personal purposes.

