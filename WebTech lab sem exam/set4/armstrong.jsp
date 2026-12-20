<%@ page language="java" contentType="text/html; charset=UTF-8" %>
<!DOCTYPE html>
<html>
<head>
    <title>Check Armstrong Number</title>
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
    <h2>Check Armstrong Number</h2>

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
                    int original = Integer.parseInt(input.trim());
                    int num = original;
                    int sum = 0;

                    if (original >= 0) {
                        int digits = String.valueOf(original).length();
                        while (num > 0) {
                            int rem = num % 10;
                            sum += (int) Math.pow(rem, digits);
                            num = num / 10;
                        }
                    }

                    if (original >= 0 && sum == original) {
                        out.println("<p>" + original + " is an Armstrong number.</p>");
                    } else {
                        out.println("<p>" + original + " is NOT an Armstrong number.</p>");
                    }
                } catch (NumberFormatException e) {
                    out.println("<p>Please enter a valid integer.</p>");
                }
            }
        %>
    </div>
</body>
</html>
