from ddgs import DDGS

class Chatbot:
    def __init__(self):
        self.query = ''

    def process_command(self, query):
        self.query = query

    def get_live_answer(self):
        try:
            results = DDGS().text(self.query, max_results=1)
            if results:
                return results[0]['body']
            return "No answer found for your request."

        except Exception as e:
            print(f"Search error: {e}")
            return "I couldn't reach the search service."



