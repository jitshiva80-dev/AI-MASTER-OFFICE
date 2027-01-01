
class ScriptWriter:

    def __init__(self):
        self.name = "Script Writer Agent"

    def create_script(self, topic):

        if not topic or not topic.strip():
            raise ValueError("Topic cannot be empty")

        script = f"""
वीडियो का विषय: {topic}

HOOK:
क्या आप जानते हैं {topic} के बारे में
कुछ रोचक बातें?

MAIN CONTENT:
आज हम जानेंगे {topic} के बारे में।
इस वीडियो में हम कुछ महत्वपूर्ण
और रोचक बातें समझेंगे।

पहली बात:
{topic} हमारे जीवन में महत्वपूर्ण भूमिका निभा सकता है।

दूसरी बात:
इसके बारे में जानना हमारे लिए उपयोगी है।

तीसरी बात:
इस विषय में लगातार नई जानकारी सामने आ रही है।

ENDING:
अगर आपको यह वीडियो पसंद आया,
तो ऐसी ही जानकारी के लिए हमें फॉलो करें।
धन्यवाद!
"""

        return script.strip()


if __name__ == "__main__":

    writer = ScriptWriter()

    result = writer.create_script("Artificial Intelligence")

    print("SCRIPT WRITER AGENT")
    print("===================")
    print(result)
    
