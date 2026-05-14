from ccd_watcher.config import Settings
from ccd_watcher.filters import matches_keywords, should_notify
from ccd_watcher.models import Listing


def test_matches_keywords():
    assert matches_keywords("Canon PowerShot A95", ("Canon PowerShot",))
    assert not matches_keywords("Sony DSC", ("Canon PowerShot",))


def test_should_notify_price_and_keyword():
    s = Settings()
    ok = Listing(
        title="Canon IXY digital",
        price_jpy=5000,
        url="https://example.com/1",
        source="mercari",
    )
    assert should_notify(ok, s)

    too_expensive = Listing(
        title="Canon IXY digital",
        price_jpy=15000,
        url="https://example.com/2",
        source="mercari",
    )
    assert not should_notify(too_expensive, s)
