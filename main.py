from pyscript import document

def compute_average(event):
    # Get the input values and convert to float
    mon = float(document.getElementById("mon").value)
    tues = float(document.getElementById("tues").value)
    wed = float(document.getElementById("wed").value)
    thurs = float(document.getElementById("thurs").value)
    fri = float(document.getElementById("fri").value)

    # Compute average
    average = (mon + tues + wed + thurs + fri) / 5

    # Determine how good the average is
    if average >= 200:
        result = "Excellent! ^^"
    elif average >= 100:
        result = "Good! :)"
    else:
        result = "Not enough... :("

    # Display results
    document.getElementById("average").innerText = str(round(average, 5))
    document.getElementById("result").innerText = result
