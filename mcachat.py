import json
import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
nltk.download('punkt', quiet=True)
class AdmissionChatBot:
    def __init__(self):
        self.ps = PorterStemmer()
        self.load_knowledge_base("knowledge_base.json")
        self.context = {}
    def load_knowledge_base(self, filepath):
        with open(filepath, encoding='utf-8') as f:
            self.knowledge = json.load(f)

    def preprocess(self, text):
        tokens = word_tokenize(text.lower())
        return [self.ps.stem(t) for t in tokens if t.isalnum()]

    def match_intent(self, query):
        tokens = self.preprocess(query)

        intent_keywords = {
            "deadlines": ["deadlin", "last", "date", "close", "due", "submiss", "open", "start", "registr", "final"],
            "eligibility": ["eligib", "qualif", "criteria", "require", "bachelor", "graduat", "score", "exam", "entranc", "percent"],
            "fees": ["fee", "tuit", "cost", "price", "charg", "amount", "₹", "rs", "refund", "deposit"],
            "contact": ["contact", "email", "phone", "reach", "helpdesk", "support", "address", "inquir", "connect", "assist"],
            "programs": ["program", "course", "subject", "field", "special", "mca", "stream", "option", "track", "curriculum"],
            "installments": ["install", "emi", "split", "payment", "part", "plan", "scheme", "financ", "late", "due"],
            "scholarship": ["scholar", "merit", "award", "assist", "aid", "fund", "benefit", "top", "rank", "score"],
            "hostel": ["hostel", "accommod", "stay", "room", "mess", "bed", "lodg", "resid", "facil", "hall"],
            "documents": ["document", "certif", "photo", "id", "proof", "upload", "submit", "paper", "mark", "sheet"],
            "entrance_exam": ["exam", "test", "entranc", "paper", "pattern", "syllabus", "question", "mock", "attempt", "mode"],
            "application": ["applic", "form", "fill", "submit", "apply", "portal", "status", "edit", "correct", "track"],
            "results": ["result", "rank", "score", "merit", "list", "cutoff", "publish", "announce", "check", "outcome"],
            "internship": ["intern", "train", "experi", "project", "industry", "skill", "real", "world", "exposur", "practic"],
            "placements": ["place", "job", "offer", "hir", "compani", "drive", "interview", "recruit", "packag", "campus"],
            "location": ["campus", "locat", "address", "map", "situat", "where", "city", "state", "region", "reach"],
            "duration": ["durat", "length", "time", "year", "semest", "month", "period", "complet", "total", "span"],
            "uniform": ["uniform", "dress", "code", "wear", "clothes", "attire"],
            "cultural_activity": ["cultur", "fest", "event", "dance", "sing", "perform", "celebr", "tradit", "day", "week"],
            "picnic": ["picnic", "trip", "tour", "visit", "travel", "outdoor", "excurs", "camp"],
            "annual_day": ["annual", "day", "function", "celebr", "event", "ceremoni", "chief", "guest"],
            "sports": ["sport", "game", "team", "match", "tournament", "athlet", "indoor", "outdoor"],
            "competition": ["competit", "contest", "quiz", "hackathon", "debate", "olympiad", "event", "rank"],
            "transportation": ["bus", "transport", "commut", "pick", "drop", "travel", "vehicl", "ride", "route", "shuttl"],
            "mess": ["mess", "food", "dine", "canteen", "lunch", "meal", "menu", "breakfast", "dinner", "eat"],
            "extra_charge": ["extra", "charg", "fee", "fine", "late", "addit", "cost", "payment", "amount"],
            "penalty": ["penalti", "fine", "punish", "disciplin", "violat", "rule", "action", "warn", "complain"],
            "timings": ["time", "timing", "arrival","schedul", "hour", "clock", "start", "end", "close", "open"]
        }

        for intent, keywords in intent_keywords.items():
            if any(word in tokens for word in keywords):
                return intent
        return None

    def generate_response(self, intent):
        if intent in self.knowledge:
            return self.knowledge[intent]
        return ("I'm here to help with MCA admissions – ask me about fees, eligibility, deadlines, "
                "programs, contact info, or installments.")

    def handle_query(self, query):
        intent = self.match_intent(query)
        if intent:
            print(f"Detected intent: {intent}")
        else:
            print("Intent could not be determined.")
        response = self.generate_response(intent)
        self.log_conversation(query, response, intent)
        return response

    def log_conversation(self, query, response, intent):
        with open("conversation_log.txt", "a", encoding='utf-8') as f:
            f.write(f"User: {query}\nIntent: {intent}\nBot: {response}\n\n")
knowledge_base = {
    "deadlines": "The MCA admission process ends on September 30, 2025. Late applications are accepted until October 15 with a late fee.",
    "eligibility": "To be eligible for MCA admission, candidates must have a Bachelor's degree with at least 50% marks and a valid entrance exam score.",
    "fees": "The tuition fee for the MCA program is ₹1,20,000 per year. Additional charges may apply for hostel and materials.",
    "contact": "You can contact the admissions team at mcaadmissions@spcputtur.ac.in or call +91-9480010171.",
    "programs": "We offer an MCA program with specializations in Artificial Intelligence, Cybersecurity, and Data Science.",
    "installments": "The yearly fee can be paid in two installments. Details will be provided after admission confirmation.",
    "scholarship": "Scholarships are available for the top 10% scorers in the entrance exam. Need-based financial aid is also offered.",
    "hostel": "Hostel facilities are available with separate buildings for boys and girls. Rooms are allotted on a first-come, first-serve basis.",
    "documents": "You’ll need to submit your marksheets, ID proof, entrance exam scorecard, passport-size photos, and other relevant documents.",
    "entrance_exam": "The MCA entrance exam includes sections on reasoning, mathematics, and computer fundamentals. Check the official syllabus for more details.",
    "application": "The application form can be filled online through our portal. Make sure to double-check all details before submission.",
    "results": "Entrance exam results will be announced in the first week of July. Candidates can check their ranks and merit list online.",
    "internship": "Our MCA program includes a mandatory internship in the final semester to gain industry exposure and practical experience.",
    "placements": "Top tech companies visit our campus for placements. The average package is around ₹6 LPA, and 90% of students get placed.",
    "location": "Our campus is located in Puttur, Karnataka. You can find the full address and directions on the official website.",
    "duration": "The MCA program is a 2-year full-time course divided into 4 semesters, including project work and internship.",
    "uniform": "Students are expected to wear formal attire as per the institutional dress code on all working days.",
    "cultural_activity": "The institution hosts regular cultural festivals, talent shows, and celebrations promoting student participation.",
    "picnic": "The institution organizes annual picnics and field trips to provide students with relaxation and experiential learning.",
    "annual_day": "The Annual Day is a grand celebration featuring performances, speeches, and an award ceremony with a chief guest.",
    "sports": "We offer both indoor and outdoor sports facilities and conduct regular inter-college tournaments and matches.",
    "competition": "Various academic and extracurricular competitions like quizzes, debates, and hackathons are held regularly.",
    "transportation": "Bus services are available on major routes covering nearby towns and cities. Shuttle details are shared after admission.",
    "mess": "Our mess provides nutritious meals three times a day, and special dietary needs can be accommodated.",
    "extra_charge": "Some facilities may incur additional charges like late payment fees, lab usage fees, or optional service subscriptions.",
    "penalty": "Disciplinary violations can attract penalties ranging from warnings to fines, depending on severity.",
    "timings": "The campus operates from 9 AM to 5 PM, Monday to Saturday. Hostel entry closes by 9:30 PM."
}
with open("knowledge_base.json", "w", encoding='utf-8') as f:
    json.dump(knowledge_base, f, ensure_ascii=False, indent=4)
if __name__ == "__main__":
    bot = AdmissionChatBot()
    print("Admission Bot: Hi! Ask me about MCA admissions (type 'quit' to exit)\n")
    while True:
        user_input = input("You: ")
        if user_input.strip().lower() in ['quit', 'exit']:
            print("Bot: Thank you! Feel free to reach out for more help.")
            break
        print("Bot:", bot.handle_query(user_input))
