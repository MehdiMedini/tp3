import pytest
from src.stringCalculator import stringCalculator
@pytest.mark.parametrize('string,expected_result', [('', 0),('0',0),('1',1),('2',2),('3',3),('4',4),('5',5),('6',6),('7',7),('8',8),('9',9),('10',10),('0,0',0),('0,1',1),('1,0',1),('1,1',2),('2,2',4),('3,3',6),('4,4',8),('5,5',10),('6,6',12),('7,7',14),('8,8',16),('9,9',18),('10,10',20)])
def test_string_return_result_expected(string, expected_result):
    actual_result = stringCalculator(string)
    assert expected_result == actual_result