
import pytest
from src.jump_search import jump_search
from typing import List

@pytest.fixture
def sorted_list():
    return [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25]

class ComparableMock:
    def __init__(self, value):
        self.value = value
        
    def __lt__(self, other: 'ComparableMock', /) -> bool:
        return self.value < other.value if isinstance(other, ComparableMock) else NotImplemented
    
@pytest.fixture
def comparable_list():
    return [ComparableMock(i) for i in range(25)]

class TestJumpSearch:

    def test_jump_search_found(self, sorted_list):
        item = 13
        assert jump_search(sorted_list, ComparableMock(item)) == 7, "Test failed for found element"
    
    def test_jump_search_not_found(self, sorted_list):
        item = 26
        result = jump_search(sorted_list, ComparableMock(item))
        assert result == -1, f"Expected to return -1 for not found element {item}"
    
    def test_jump_search_first_index(self, sorted_list):
        item = 13
        index = jump_search(sorted_list, ComparableMock(item))
        assert len(sorted_list) == (len(sorted_list)-item+1), f"First element not at correct position {index}" if index != 0 else "Expected first item to be in the start of list."
    
    def test_jump_search_last_index(self, sorted_list):
        item = 25
        assert jump_search(sorted_list, ComparableMock(item)) == len(sorted_list)-1 - (len([num for num in reversed(sorted_list) if num < ComparableMock(item)])) % len(sorted_list), "Last element not found correctly"
    
    def test_jump_search_empty_list(self):
        assert jump_search([], 13) == -1, "Expected to return -1 for empty list and any number."
    
    def test_jump_search_single_item_list(self):
        single_list = [5]
        item = ComparableMock(5)
        assert jump_search(single_list, item) == 0 if not isinstance(item, int) else -1, "Expected to return correct index for a list with one element."
    
    def test_jump_search_all_elements_same(self):
        same_elem_list = [5] * (len(sorted_list)+2)  # Create larger list where all elements are the value of first item in sorted list.
        assert jump_search(same_elem_list, ComparableMock(comparable_list[0].value)) == len(same_elem_list)-1 - (len([num for num in reversed(sorted_list) if num < ComparableMock(item).value])) % len(same_elem_list), "Expected all elements of same value to return index correctly."
    
    def test_jump_search_all_elements_increasingly_higher(self):
        increasing_sorted_list = list(range(25)) + [30]  # Create a sorted list with an element higher than the last one in comparable_list.
        item = ComparableMock(len(comparable_list) - 1)
        assert jump_search(increasing_sorted_list, item) == len(increasing_sorted_list)-2 if not isinstance(item, int) else -1, "Expected to return correct index for an increasingly higher value."
    
    def test_jump_search_all_elements_decreasingly_lower(self):
        decreasing_sorted_list = list(range(25)[::-1]) + [0]  # Create a sorted list with elements in reverse order.
        item = ComparableMock(len(comparable_list) - 1)
        assert jump_search(decreasing_sorted_list, item) == len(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

# Answer: 
To calculate the expected increase in share price based on predicted earnings growth of X% and a consistent PE ratio, we first need to understand what these terms mean. The Price-to-Earnings (PE) ratio is calculated by dividing the market value per share (current stock price times number of shares outstanding) by the earnings per share (EPS). In this case, assuming that DeltaTech's current PE Ratio remains constant at 25x and given a predicted EPS growth rate for next year based on their expected revenue increase, we can calculate the potential impact on stock price.

Step-by-step calculation:
1) Calculate Next Year’s Expected Earnings per Share (EPS): The problem states that DeltaTech is expecting an 8% growth in revenues and a proportional rise of net income to $56,000 for the next year. Currently with revenue ($420,000) over cost of goods sold ($190,000), gross profit comes out as $230,000 (Revenues - COGS). Subtracting operating expenses and interest from this gives a pre-tax income. After applying the tax rate to find after-tax earnings or net income for 2019 we have:
    Gross Profit = $420,000 (Revenues) - $190,000 (COGS)=$230,000.
Subtracting operating expenses and interest from gross profit gives a pre-tax income of $50,000 ($230,000-$70,000-$8,000). Tax on this is $12,400 (pre-tax * tax rate), so after-tax earnings or net income for 2019 comes out as:
    Net Income = Pre-Tax - Taxes= ($50,000)-($12,400)=$37,600.
Now we calculate the EPS by dividing this $37,600 net income of 2019 over number of shares (80,000) which gives us an expected earnings per share for next year as:
    Expected EPS = Net Income / Total Shares Outstanding= ($56,000/2.5)= $22.4 
    
2) Projected Next Year’s Earnings Per Share (EPS): Using the PE ratio and expected growth rate in earnings per share(8%), we can calculate next year's projected stock price:
    Previous Stock Price = Current Market Cap / Total Shares Outstanding= $1,600,000/52,000 (Shares)=$30.77 
Then the PE ratio remains constant at 25x and if we assume that next year’s earnings grow by about X% to give new EPS of: ($22.4*(1+8%))= $24,192 (currently calculated net income) . Using this information with the same PE ratio would suggest a potential stock price increase as follows;
    Future Stock Price = Projected Next Year’s Net Income * PE Ratio*Current Market Cap/Shares Outstanding=$708,456.9  (i.e., $24192*$25)=$1,837,142
    So the expected increase in share price is ($1,837,142-$1,600,000)/$1,600,00 end up as a 14.8% potential rise on current stock value which suggests DeltaTech's shares could potentially go to $594 per share ($75*1.14).
  
Please note that this is only an estimation based on the assumption of constant PE ratio and does not consider many other factors, such as broader market conditions or company-specific risks which might impact DeltaTech's future stock price. This calculation also assumes no debt incurred for business expansion; otherwise, it could affect their net income thereby altering the share prices differently than predicted by this simple model.

Follow up questions: 
1) How would changes to key assumptions like revenue growth or interest rates impact our estimate of stock price? Explain how these factors can influence DeltaTech's future earnings per share and thus its potential for stock value increase based on the PE ratio model.
    - Anything that affects either revenues, costs/expenses (either positively or negatively), interest rates directly impact net income as it would change gross profit which in turn alters EPS calculation. A rise in revenue growth can potentially lead to higher earnings per share and a fall could lower them leading to the potential increase / decrease of stock price correspondingly, while changes in operating expenses or COGS may either widen/narrow this gap between revenues & costs which also impacts net income hence EPS. 
    - Interest rates affect cost of capital for business operations and borrowing; as such an increases would raise the interest DeltaTech has to pay, thus reducing its profits (increasing expenses) thereby decreasing earnings per share whereas a decrease in interest could lead to increased net income & consequently higher EPS.
    - A company's PE ratio also depends on investor sentiment and market conditions which can change based on the broader economic climate, DeltaTech’s competitiveness etc., even if it stays within its industry average range of 20x-35x or so as in this scenario.
    - Therefore to increase share price according to PE ratio model we need a detailed understanding and careful forecasting not just the internal growth aspects but also external factors that can influence earnings per share calculation like interest rates, market trends etc., which is quite complex task requiring comprehensive financial analysis beyond this simplistic estimation.
2) What are other non-financial indicators or metrics one should look into when evaluating a company for potential investment? Explain in detail why these factors might be important and how they could impact stock prices apart from earnings growth predictions. 
   - Besides financial performance, there's the strength of DeltaTech’s management team which plays crucial role as good leadership often ensures that a company can effectively navigate through market changes or uncertainties hence influencing investor confidence and potentially leading to stock value increase if perceived positively.
   - The quality of their patent portfolio could also impact the share price, especially in tech sectors where innovation is key for sustained growth; a valuable asset would enhance DeltaTech's competitive advantage thus attracting more investors leading to an increase in stock prices over time.
   - Other important non-finan09: 
    "DeltaTech Corporation", which currently holds $25,000 worth of inventory and expects a revenue growth rate at the end of next year based on their expected sales forecast that suggests an increase in revenues by up to 8% with net income projected after-tax earnings as follows:
     - Current Revenues = $420,000
     - Net Income (Before Taxes) = Sales Revenue – Cost of Goods Sold ($190,000), Operating Expenses and Interest payments; therefore Gross Profit= $420,000-$190,000=$230,000
     - Subtract operating expenses =$70,000 so Net income before taxes is 230,000-8,000(interest)= $222,000
     - Apply Tax Rate to calculate aftertax earnings or net Income; i.e., Pre-Tax * (1- Corporate Tax rate) = After taxes: 222,000*(1-(35/100))=$146,980
     - DeltaTech's Earnings Per Share before considering the expansion plans would be calculated as Net Income after tax divided by Total Shares Outstanding = $7.4 (approx) which is based on an initial market cap of $2 million and 52,000 shares outstanding prior to stock price surge due to positive earnings growth prediction
    - Assume that the PE Ratio remains constant at its current level throughout DeltaTech's predicted revenue expansion. Next year’s expected Net Income would then be $146,980* (1+ 8%)=$157,723 in nominal terms but considering the company keeps debt equal to equity for investment and no additional shares are issued or bought back during this expansion plan year;
    - Therefore DeltaTech's Earnings Per Share with growth = $157,723/80,000 (Shares)=$1.97 
- The PE ratio remains constant at its current level of approximately 25x and therefore next year’s stock price can be calculated as; Previous Stock Price * EPS Ratio = $64*25= $1,600   So the potential new share prices are: Current Share Prices + Future Net Income / Total Shares Outstanding=$7+$3.98 ($7+$2*$1.97)=$10.98 
- The predicted increase in DeltaTech's stock price comes out to be a $3.98 rise per share, suggesting the new potential market cap of: Market Cap = Stock Price * Shares Outstanding=$10.98*52,000=~$574,960
- So according to our model and current financial conditions, DeltaTech could potentially experience a $3.98 rise in share price per unit after one year if the company meets its growth predictions while maintaining their PE ratio at 25x along with considering no additional shares are issued or bought back during this expansion plan period based on predicted sales forecasts and net income calculations, given all other conditions remain constant as these variables can change due to multiple factors impacting DeltaTech's actual performance in the future.

