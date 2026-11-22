from typing import Dict

from util.typedDicts.OutputCard import OutputCard


class CardCounter:
    def __init__(self):
        self._countsPerSet: Dict[str, "_CardCountForSet"] = {}

    def addCard(self, card: OutputCard):
        setCode: str = card["setCode"]
        if setCode not in self._countsPerSet:
            self._countsPerSet[setCode] = _CardCountForSet()
        self._countsPerSet[setCode].addCard(card)

    def getCountsForSet(self, setCode: str) -> Dict[str, int]:
        setCounts: _CardCountForSet = self._countsPerSet.get(setCode, _CardCountForSet())
        return setCounts.toDict()


class _CardCountForSet:
    def __init__(self):
        self._baseCount: int = 0
        self._nonBaseCount: int = 0
        self._promoCount: int = 0
        self._total: int = 0

    def addCard(self, card: OutputCard):
        if "promoGrouping" in card:
            self._promoCount += 1
        elif "baseId" in card:
            self._nonBaseCount += 1
        else:
            self._baseCount += 1
        self._total += 1

    def toDict(self) -> Dict[str, int]:
        return {"base": self._baseCount, "nonBase": self._nonBaseCount, "promo": self._promoCount, "total": self._total}
