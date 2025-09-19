# Görev #3
from translate import Translator
import requests
from collections import defaultdict
# Görev #5
class TextAnalysis():   
    
    memory = defaultdict(list)
    # Görev #1
    def __init__(self, text, owner):
        # Görev #2
        TextAnalysis.memory[owner].append(self)
        self.text = text
        # Görev #5: hazır cevaplar sözlüğü
        questions = {
            "adın ne?": "ben süper havalı bir botum ve amacım size yardım etmek!",
            "kaç yaşındasın?": "bu çok felsefi bir soru..."
        }
        # Görev #6: gelen mesaj sözlükte var mı?
        if self.text.lower() in questions.keys():
            self.response = questions[self.text.lower()]
        else:
            self.translation = self.__translate(self.text, "tr", "en")
            self.response = self.get_answer()
    
    def get_answer(self):
        res = self.__translate("I don't know how to help", "en", "tr")
        return res
    
    def __translate(self, text, from_lang, to_lang):
        try:
            translator = Translator(from_lang=from_lang,to_lang=to_lang)
            translation = translator.translate(text)
            return translation
        except:
            return "Çeviri girişimi başarısız oldu"