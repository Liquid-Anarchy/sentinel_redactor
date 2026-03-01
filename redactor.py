
import re



def student_id_retrieval(chat_log):
    regex=  r"(\b\d{8,10}\b)"
    student_id = "[STUDENT_ID]"
    redacted = re.sub(regex, student_id, chat_log)
    return redacted