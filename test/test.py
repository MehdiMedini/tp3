import pytest
from src.stringCalculator import stringCalculator
@pytest.mark.parametrize('string,expected_result', [('', 0),('0',0),('1',1),('2',2),('3',3),('4',4),('5',5),('6',6),('7',7),('8',8),('9',9),('10',10),('0,0',0),('0,1',1)])
def test_string_return_result_expected(string, expected_result):
    actual_result = stringCalculator(string)
    assert expected_result == actual_result