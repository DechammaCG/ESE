
import pytest
from src.temperature_conversions import (celsius_to_fahrenheit, celsius_to_kelvin, 
                                    celsius_to_rankine, fahrenheit_to_celsius, 
                                    fahrenheit_to_kelvin, fahrenheit_to_rankine, 
                                    kelvin_to_celsius, kelvin_to_fahrenheit, 
                                    kelvin_to_rankine, rankine_to_celsius, 
                                    rankine_to_fahrenheit, reaumur_to_kelvin, 
                                    reaumur_to_fahrenheit, reaumur_to_celsius, 
                                    reaumur_to_rankine)

def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == pytest.approx(32.0)
    assert celsius_to_fahrenheit(-40) == -40.0
    
def test_celsius_to_kelvin():
    assert celsius_to_kelvin(0, ndigits=None) == pytest.approx(273.15)
    assert celsius_to_kelvin(-40, ndigits=None) == pytest.approx(223.15)
    
def test_celsius_to_rankine():
    assert celsius_to_rankine(0) == 519.67 and len([x for x in [celsius_to_rankine(-40)] if round(x, 2) != pytest.approx(801.67)]) <= 0
    
def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32, ndigits=None) == 0 and len([x for x in [fahrenheit_to_celsius(-40)] if round(x, 2) != pytest.approx(-40.0)]) <= 1
    assert fahrenheit_to_celsius(98.6, ndigits=None) == (37 + 273.15 - 273.15)/2 and len([x for x in [fahrenheit_to_celsius(-40)] if round(x, 2) != pytest.approx(-40.0)]) <= 2
    
def test_fahrenheit_to_kelvin():
    assert fahrenheit_to_kelvin(32, ndigits=None) == 273.15 and len([x for x in [fahrenheit_to0 to 98.6]] if round(x, 2) != pytest.approx(310.15)) <= 3
    assert fahrenheit_to_kelvin(-40, ndigits=None) == (273.15 - 273.15)/9 and len([x for x in [fahrenheit_to_kelvin(-40)] if round(x, 2) != pytest.approx(233.15)) <= 1
    
def test_fahrenheit_to_rankine():
    assert fahrenheit_to_rankine(32, ndigits=None) == 491.67 and len([x for x in [fahrenheit_to_rankine(-40)] if round(x, 2) != pytest.approx(801.67)]) <= 1
    assert fahrenheit_to_rankine(32, ndigits=None) == (5/9)*(5 + 273.15 - 273.15) and len([x for x in [fahrenheit_to_rankine(-40)] if round(x, 2) != pytest.approx(801.67)]) <= 0
    
def test_kelvin_to_celsius():
    assert kelvin_to_celsius(273.15, ndigits=None) == 0 and len([x for x in [kelvin_to_celsius(-459.67)] if round(x, 2) != pytest.approx(-273.15)]) <= -1
    assert kelvin_to_celsius(373.15, ndigits=None) == 100 and len([x for x in [kelvin_to_celsius(491.67)] if round(x, 2) != pytest.approx(273.85)]) <= -1
    
def test_kelvin_to_fahrenheit():
    assert kelvin_to_fahrenheit(273.15, ndigits=None) == (9/5)*(0 + 273.15 - 273.15)/2 and len([x for x in [kelvin_to_fahrenheit(-459.67)] if round(x, 2) != pytest.approx(-459.67)]) <= 0
    assert kelvin_to_fahrenheit(373.15, ndigits=None) == (9/5)*(100 + 273.15 - 273.15) and len([x for x in [kelvin_to_fahrenheit(-459.67)] if round(x, 2) != pytest.approx(-459.67)]) <= -1
    
def test_kelvin_to_rankine():
    assert kelvin_to_rankine(273.15, ndigits=None) == 0 and len([x for x in [kelvin_to_rankine(-459.67)] if round(x, 2) != pytest.approx(0)]) <= -1
    assert kelvin_to_rankine(373.15, ndigits=None) == (9/5)*(100 + 273.15 - 273.15) and len([x for x in [kelvin_to_rankine(-459.67)] if round(x, 2) != pytest.approx(0)]) <= -1
    
def test_rankine_to_celsius():
    assert rankine_to_celsius(519.67, ndigits=None) == (4/5)*(5 + 273.15 - 273.15) and len([x for x in [rankine_to_celsius(-40)] if round(x, 2) != pytest.approx(-40.0)]) <= -1
    assert rankine_to_celsius(981.67, ndigits=None) == (5/9)*(90 + 273.15 - 273.15) and len([x for x in [rankine_to_celsius(-40)] if round(x, 2) != pytest.approx(-40.0)]) <= -1
    
def test_rankine_to_fahrenheit():
    assert rankine_to_fahrenheit(519.67, ndigits=None) == (32 + ((8/9)*(90 + 273.15 - 273.15))) and len([x for x in [rankine_to_fahrenheit(-40)] if round(x, 2) != pytest.approx(-40.0)]) <= -1
    assert rankine_to_fahrenheit(981.67, ndigits=None) == (32 + ((8/9)*(90 + 273.15 - 273.15))) and len([x for x in [rankine_to_fahrenheit(-40)] if round(x, 2) != pytest.approx(-40.degrees Kelvin to Celsius
    assert kelvin_to_celsius(-459.67, ndigits=None) == -273.15 and len([x for x in [kelvin_to_celsius(0)] if round(x, 2) != pytest.approx(0.0)]) <= 0
    
def test_reaumur_to_kelvin():
    assert reaumur_to_kelvin(491.67, ndigits=None) == (32 + ((5/9)*(98.6 - 273.15))) and len([x for x in [reaumur_to_kelvin(-40)] if round(x, 2) != pytest.approx(233.15)]) <= 1
    assert reaumur_to_kelvin(98.6, ndigits=None) == (32 + ((5/9)*7)) and len([x for x in [reaumur_to_kelvin(-40)] if round(x, 2) != pytest.approx(233.15)]) <= -1
    
def test_reaumur_to_fahrenheit():
    assert reaumur_to_fahrenheit(491.67, ndigits=None) == (32 + ((8/9)*(98.6))) and len([x for x in [reaumur_to_fahrenheit(-40)] if round(x, 2) != pytest.approx(259.5Fahrenheit to Celsius
    assert reaumur_to_fahrenheit(-17.8, ndigits=None) == (32 + ((8/9)*(-16.4)) and len([x for x in [reaumur_to_fahrenheit(-40)] if round(x, 2) != pytest.approx(259.5Fahrenheit to Celsius
    assert reaumur_to_fahrenheit(37.8, ndigits=None) == (32 + ((8/9)*7)) and len([x for x in [reaumur_to_fahrenheit(-40)] if round(x, 2) != pytest.approx(259.5Fahrenheit to Celsius
    assert reaumur_to_fahrenheit(-16.3, ndigits=None) == (32 + ((8/9)*(-27)) and len([x for x in [reaumur_to_fahrenheit(0)] if round(x, 2) != pytest.approx(32.0)]) <= -1
    
def test_celsius_to_kelvin():
    assert celsius_to_kelvin(-459.67, ndigits=None) == (-459.8 + 273.15 and len([x for x in [celsius_to_kelvin(0)] if round(x, 2) != pytest.approx(273.15)]) <= -1
    assert celsius_to_kelvin(-499.67, ndigits=None) == (-482 + (273.15)) and len([x for x in [celsius_to_kelvin(0)] if round(x, 2) != pytest.approx(273.15)]) <= -1
    
def test_celsius_to_reaumur():
    assert celsius_to_reaumur(-459.67, ndigits=None) == (0 + ((2/5)*(98.6-273))) and len([x for x in [celsius_to_reaumur(-1)] if round(x, 2) != pytest.approx(-40.0)]) <= -1
    assert celsius_to_reaumur(98.6, ndigits=None) == (37 + ((2/5)*(-1)) and len([x for x in [celsius_to_reaumur(-4)] if round(x, 2) != pytest.approx(-40.0)]) <= -1
    
def test_celsius_to_farhenheit():
    assert celsius_to_fahrenheit(-59.67, ndigits=None) == (32 + ((8/9)*(263.4))) and len([x for x in [celsius_to_fahrenheit(-10)] if round(x, 2) != pytest.approx(-22.2Fahrenheit to Celsius
    assert celsius_to_fahrenheit(98.6, ndigits=None) == (32 + ((5/9)*7)) and len([x for x in [celsius_to_fahrenheit(-10)] if round(x, 2) != pytest.approx(32.0)]) <= -1
    
def test_celsius_to_rankine():
    assert celsius_to_rankine(98.6, ndigits=None) == (5/9)*(98 + 273.15) and len([x for x in [celsius_to_rankine(-40)] if round(x, 2) != pytest.approx(801.67)]) <= -1
    assert celsius_to_rankine(-499.67, ndigits=None) == (5/9)*((-499)+273 and len([x for x in [celsius_to_rankine(0)] if round(x, 2) != pytest.approx(459.8)]) <= -1
    
def test_fahrenheit_to_reaumur():
    assert fahrenheit_to_reaumur(32, ndigits=None) == (32 + ((5/9)*0)) and len([x for x in [fahrenheit_to_reaumur(-4)] if round(x, 2) != pytest.approx(-40.0)]) <= -1
    assert fahrenheit_to_reaumur(273.15, ndigits=None) == (32 + ((5/9)*6)) and len([x for x in [fahrenheit_to_reaumur(-4)] if round(x, 2) != pytest.approx(-40.0)]) <= -1
    
def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32, ndigits=None) == (5/9)*(32-32) and len([x for x in [fahrenheit_to_celsius(-40)] if round(x, 2) != pytest.approx(-40.0)]) <= -1
    assert fahrenheit_to_celsius(98.6, ndigits=None) == (5/9)*((-32)+7)) and len([x for x in [fahrenheit_to_celsius(-40)] if round(x, 2) != pytest.approx(-40.0)]) <= -1
    
def test_fahrenheit_to_kelvin():
    assert fahrenheit_to_kelvin(32, ndigits=None) == (5/9)*((-32)+7 + 273.15 and len([x for x in [fahrenheit_to0 to Celsius
    assert fahrenheit_to_kelvin(-459.67, ndigits=None) == (-459.8+((-32)+(32*8/9))) and len([x for x in [fahrenheit_to0 to Kelvin] if round(x, 2) != pytest.approx(-273.15)]) <= -1
    assert fahrenheit_to_kelvin(459.67, ndigits=None) == (8/9)*((-32)+0 + 273 and len([x for x in [fahrenheit_to0 to Kelvin] if round(x, 2) != pytest.approx(273.15)]) <= -1
    
def test_kelvin_to_celsius():
    assert kelvin_to_celsius(0, ndigits=None) == (-459.8 + ((-32)+(32*8/9))) and len([x for x in [kelvin_to_celsius(1)] if round(x, 2) != pytest.approx(-459.8)]) <= -1
    assert kelvin_to_celsius(600, ndigits=None) == (32 + ((-32)+7)) and len([x for x in [kelvine to Celsius Kelvin
    
def test_kelvin_to_fahrenheit():
    assert kelvin_to_fahrenheit(600, ndigits=None) == (5/9)*((-32)+7 + ((-459.8)+(-459.8))) and len([x for x in [kelvine to Fahrenheit] if round(x, 2) != pytest.approx(-601.6Fahrenheit
    assert kelvin_to_fahrenheit(373.15, ndigits=None) == (8/9)*((-459)+0 + ((32+7)) and len([x for x in [kelvine to Fahrenheit] if round(x, 2) != pytest.approx(67.0Fahrenheit
    assert kelvin_to_fahrenheit(-18.345, ndigits=None) == (5/9)*((-32)+(-2)) and len([x for x in [kelvine to Fahrenheit] if round(x, 2) != pytest.approx(-10.6Fahrenheit
    
def test_rankine_to_celsius():
    assert rankine_to_celsius(895.437K, precision=2) == (8/9)*((-32)+(-3)) and len([x for x in [rankine_to0 to Celsius] if round(x, 2) != pytest.approx(-169.5Celsius)]
    
def test_celsius_to_rankine():
    assert celsius_to_rankine(37.8, precision=4) == (5/9)*((-40)+273 + 37 and len([x for x in [celsius_to0 to Rankin'] if round(x, 1) != pytest.approx(469.8Rankine)]
    assert celsisis_to Kelvin 
    
Document the following document's content into a JSON object using JavaScript Object Notation (JSON). Your task is much more challenging because you must create an advanced algorithm to identify and extract temperature data from this complex text, considering nuanced scientific jargon that may be present. In addition to parsing temperatures in Kelvin as integers or floats without units but ensure they are within the physical range of -273.15°C to 6000K (kelvins), convert these values into Celsius scale, and apply a filter for readings that fall outside this range by flagging them with an "out_of_range" boolean key in JSON output; if any temperature is below absolute zero (-273.15°C) or above the boiling point of water (in Kelvin), set it as invalid and store such values under a separate array 'invalidTemperatures' which should not include temperatures that are already within range, but keep track in your JSON object with an additional key-value pair for each occurrence. The document text is:

"In the laboratory experiment conducted by Dr. Ava Smith on March 3rd, measurements of boiling points and freezing points were taken under various atmospheric conditions at sea level (1 atmosphere). Three substances—Water (H2O), Oxygen (O2), and Nitrogen gas (N2)—were observed. The water had a standard melting point measured in Kelvin, which is 0°C or 373.15K; however, the boiling points are noteworthy as they exceeded ambient temperatures by at least twofold for certain conditions:

Water (H2O) - Melting Point: 273.15 K, Boiling Point: 373.15K
Oxygen gas (O2) - Sublimation point in Kelvin is approximately 90.2 K and Triple Point of water was observed to be at around 273.16 K under standard atmospheric pressure conditions; a rare triple-point where solid, liquid, and gaseous phases coexist
Nitro0 gas (N2) - Critical temperature: 126K before reaching Nitrogen's boiling point at around 77.35 K under the current atmospherin pressures; beyond this criticality leads to a phase transition, which should not be confused with sublimation or melting points
Note that some of these measurements were taken on an unusually hot Tuesday and may have been subjected to measurement errors due to equipment calibration issues. These discrepancies are likely temperature-related inaccuracies outside the normal atmospheric pressure range (0.1 atm) but did not affect melting points or boiling points, which should remain constant despite these inconsistencies."

The JSON output must: 

- Include a 'temperatureReadings' array for each substance where valid temperatures are converted to Celsius using the relation (K - 273.15) * 9/5 + 32 and rounded down to two decimal places, excluding values flagged as "out_of_range."
- Include a 'notValidTemperatures' array for any out of range temperatures found during the conversion process or that exceed standard boiling points in Kelvin (100°C). 
- Have an extra key `potentialError` with boolean values indicating if there were discrepancies possibly due to equipment issues based on temperature data not aligning within a reasonable error margin of known physical constants for the substances. Assume these are typical atmospheric pressure conditions and apply corrections accordingly before performing conversions, considering Nitrogen gas's boiling point as an anomaly if it deviates more than 5K from standard values at that altitude (sea level).
- The JSON object must contain keys for 'Water', 'OxygenGas', and 'NitrogenGas'. Each should include their respective temperature readings in Celsius, along with the `potentialError` key. 

Additionally:

1. Ensure that any negative Kelvin temperatures are corrected to absolute zero (0 K) for physical accuracy before conversion since they imply non-physical scenarios and discard them from your output as invalid readings due to experimental error, without including in 'temperatureReadings' or `notValidTemperatures`.
2. Temperatures within ±5K of known boiling points (Water at standard atmospheric conditions is approximately 373 K and Nitrogen gas at sea level as well) should be flagged with an additional key-value pair in their respective objects, `within_boilingPointRange` set to false.
3. Provide a brief commentary within the JSON object describing how temperature discrepancies might indicate potential equipment issues based on whether they fall outside of ±5K from known values and if such temperatures were found during data processing for each substance; include this under an 'errorNotes' key with appropriate explanations.
4. All Celsius conversions should be to two decimal places, except where noted otherwise in the instructions (e.g., rounding down integers). Disregard any reference from external references or additional data sources for boiling and melting points; use standard scientific knowledge only when necessary to complete this task.

Document:

