# **תרגילים: חיבור, טבלה והכנסת נתונים**

**מצגת 43 · חיבור, טבלה והכנסת נתונים (Connections and Tables)**

התרגילים מבוססים רק על מה שנלמד במצגת הזו ובמצגות שלפניה.

# **תרגיל 1: Health Check**

כתבו קוד שמתחבר למסד school, מריץ שתי שאילתות בדיקה — SELECT 1 \+ 1 ו-SELECT 'ok' — מדפיס את התוצאות, וסוגר את החיבור **בכל מקרה**.

**פלט צפוי:**

| The database computed: 2 Status: ok Connection closed |
| :---- |

# **תרגיל 2: Connection ו-Cursor**

1\. מה ההבדל בין Connection לבין Cursor?

connection manages the comunication betweeen the programer and the db while curor manages actions

2\. מה ההבדל בין fetchone() ל-fetchall() ?

fetch one gets one fetch all gets all

# **תרגיל 3: CREATE TABLE IF NOT EXISTS**

כתבו קוד Python שיוצר במסד school את טבלת students (id, name, age, email ייחודי) רק אם היא לא קיימת. הריצו את היצירה פעמיים, והראו שאין שגיאה.

**פלט צפוי:**

| table ready table ready |
| :---- |

# **תרגיל 4: INSERT INTO**

המשיכו: הוסיפו שלושה סטודנטים — דנה (24), אבי (31) ונועה (22) — ושמרו. אחר כך ספרו כמה שורות יש בטבלה.

**פלט צפוי:**

| Rows: 3 |
| :---- |

# **תרגיל 5: המסד מסרב**

הכניסו לטבלה סטודנט, ואז נסו להכניס סטודנט נוסף עם **אותו אימייל**, וסטודנט **עם גיל NULL**. תפסו את השגיאה של כל ניסיון והדפיסו את ההודעה שלה (error.msg).

**פלט צפוי:**

| Rejected: Duplicate entry 'dana@mail.com' for key 'students.email' Rejected: Column 'age' cannot be null |
| :---- |

