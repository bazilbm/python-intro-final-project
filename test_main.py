from main import process_data

SAMPLE_RECORDS = [{"names": {"common": "Abkhazia", "official": "Republic of Abkhazia"},
        "capitals": [{"legislative": False,"primary": True,
        "coordinates": {"lat": 43.0033, "lng": 41.0153},
        "name": "Sukhumi",}],"region": "Asia",
        "population": 244236,"_meta": {"lastUpdatedTimestamp": 1788557516},},
        {"names": {"common": "Canada", "official": "Canada"},
        "capitals": [{"name": "Ottawa"}],"region": "Americas",
        "population": 38005238,},{
        # Copy of Abkhazia with the "capitals" field intentionally deleted to test
        "names": {"common": "Abkhazia", "official": "Republic of Abkhazia"},
        "region": "Asia",
        "population": 244236,},]

SAMPLE_PAYLOAD = {"data": {"objects": SAMPLE_RECORDS}}

def test_complete_record():
    results = process_data(SAMPLE_PAYLOAD)
    assert results[0] == {"name": "Abkhazia","capital": "Sukhumi","region": "Asia",
        "population": 244236,}


def test_missing_field():
    results = process_data(SAMPLE_PAYLOAD)
    assert results[2]["name"] == "Abkhazia"
    assert results[2]["capital"] == "N/A"
    assert results[2]["region"] == "Asia"
    assert results[2]["population"] == 244236


def test_failed_request():
    assert process_data({}) == []
    
