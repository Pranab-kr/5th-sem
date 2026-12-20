<%@ page language="java" contentType="text/html; charset=UTF-8" %>
<!DOCTYPE html>
<html>
<head>
    <title>Fibonacci Series</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f0f4f8;
            margin: 20px;
        }
        h2 {
            text-align: center;
            color: #1a5276;
        }
        .box {
            width: 360px;
            margin: auto;
            padding: 20px;
            background-color: #ffffff;
            border: 1px solid #ccc;
            border-radius: 6px;
            text-align: center;
        }
        input[type="text"] {
            padding: 6px;
            width: 140px;
            margin: 8px 4px;
        }
        input[type="submit"] {
            padding: 6px 14px;
            background-color: #1a5276;
            color: white;
            border: none;
            border-radius: 4px;
        }
        p {
            font-weight: bold;
            color: #1a5276;
            margin-top: 15px;
        }
    </style>
</head>
<body>
    <h2>Fibonacci Series</h2>

    <div class="box">
        <form method="post">
            Enter number of terms:<br>
            <input type="text" name="terms">
            <input type="submit" value="Generate">
        </form>

        <%
            String input = request.getParameter("terms");
            if (input != null && !input.trim().isEmpty()) {
                try {
                    int n = Integer.parseInt(input.trim());

                    if (n <= 0) {
                        out.println("<p>Please enter a positive integer.</p>");
                    } else {
                        out.println("<p>Fibonacci series (" + n + " terms): ");
                        long a = 0, b = 1;
                        for (int i = 1; i <= n; i++) {
                            out.print(a + (i < n ? ", " : ""));
                            long c = a + b;
                            a = b;
                            b = c;
                        }
                        out.println("</p>");
                    }
                } catch (NumberFormatException e) {
                    out.println("<p>Please enter a valid integer.</p>");
                }
            }
        %>
    </div>
</body>
</html>
