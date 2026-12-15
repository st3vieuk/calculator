from batch_calculator import process_calculation

def test_process_calculation_add():

    operation = "add"
    a_text = "4"
    b_text = "6"

    result = process_calculation(operation, a_text, b_text)

    assert result == ("OK", 10, "")