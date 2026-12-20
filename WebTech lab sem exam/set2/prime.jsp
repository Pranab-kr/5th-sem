<%@ page language="java" contentType="text/html; charset=UTF-8" %>
<!DOCTYPE html>
<html>
<head>
    <title>Check Prime Number</title>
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
    <h2>Check Prime Number</h2>

    <div class="box">
        <form method="post">
            Enter a number:<br>
            <input type="text" name="num">
            <input type="submit" value="Check">
        </form>

        <%
            String input = request.getParameter("num");
            if (input != null && !input.trim().isEmpty()) {
                try {
                    int num = Integer.parseInt(input.trim());
                    boolean isPrime = true;

                    if (num <= 1) {
                        isPrime = false;
                    } else {
                        for (int i = 2; i <= num / 2; i++) {
                            if (num % i == 0) {
                                isPrime = false;
                                break;
                            }
                        }
                    }

                    if (isPrime) {
                        out.println("<p>" + num + " is a Prime number.</p>");
                    } else {
                        out.println("<p>" + num + " is NOT a Prime number.</p>");
                    }
                } catch (NumberFormatException e) {
                    out.println("<p>Please enter a valid integer.</p>");
                }
            }
        %>
    </div>
</body>
</html>
