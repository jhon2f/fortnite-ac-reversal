# a.dll — export call-sequence probe results

Call each export in different sequences, track .data state changes.

---

## Sequence `d-b-c`

- `d()` = `2096776301`
- `b()` = `2`
- `c()` = `243101872`
- .data changed: **False**

---

## Sequence `d-d-d`

- `d()` = `2096776301`
- `d()` = `2096776301`
- `d()` = `2096776301`
- .data changed: **False**

---

## Sequence `b-b-b`

- `b()` = `321982955`
- `b()` = `2`
- `b()` = `2`
- .data changed: **False**

---

## Sequence `c-c-c`

- `c()` = `0`
- `c()` = `243101872`
- `c()` = `243101872`
- .data changed: **False**

---

