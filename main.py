from js import document, alert

def calculate_total():
    try:
        table = document.getElementById("tableBody")
        rows = table.getElementsByTagName("tr")

        total = 0
        for i in range(rows.length):
            row = rows.item(i)
            cells = row.getElementsByTagName("td")

            if cells.length > 0:
                # The expense value is in the last column
                expense_cell = cells.item(cells.length - 1)
                val = expense_cell.innerText.strip()

                if val:
                    try:
                        total += float(val)
                    except ValueError:
                        continue

        document.getElementById("total").innerText = str(total)
        
        if total > 10000:
            alert("Warning: Total expense is more than 10,000!")

    except Exception as e:
        alert(f"Error calculating total: {str(e)}")
