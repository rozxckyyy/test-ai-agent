from demo.script4.formatter import format_username

def test_format_username_keeps_original_case():
    assert format_username("Alexey") == "Alexey"