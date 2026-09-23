import win32com.client

app = win32com.client.GetObject("SAPGUI").GetScriptingEngine

print("Connections:", app.Children.Count)

for i in range(app.Children.Count):
    conn = app.Children(i)
    print(i, conn.Description, "sessions:", conn.Children.Count)

    for j in range(conn.Children.Count):
        sess = conn.Children(j)
        try:
            print("   session", j, "->", sess.findById("wnd[0]").Text)
        except Exception as e:
            print("   session", j, "findById failed:", e)