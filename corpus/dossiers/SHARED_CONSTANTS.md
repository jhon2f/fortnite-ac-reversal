# EAC — constants shared across binaries

64-bit movabs constants (top-nibble non-0) appearing in multiple EAC binaries.

| Cross-binary set | Unique constant count |
|---|---|
| driver+bdll+adll (all 3) | 31 |
| driver+bdll only | 1008 |
| driver+adll only | 49 |
| bdll+adll only | 4769 |

---

## All-3-binary shared constants (31)

- `0x0101010101010101`
- `0x01ffffffffffffff`
- `0x03ffffffffffffff`
- `0x07ffffffffffffff`
- `0x0fffffffffffffff`
- `0x15ae6a6d1916ad31`
- `0x1909b722f2c34f59`
- `0x2b6aba2ac6d2b331`
- `0x32b76491ad5511c9`
- `0x34e76e8da4bab51d`
- `0x395924527749c8d1`
- `0x3fffffffffffffff`
- `0x495aacb71d65c65d`
- `0x497369529ddb2ccb`
- `0x5132995b16464a29`
- `0x5ced52e3989d3637`
- `0x6666666666666667`
- `0x6733b15155b65195`
- `0x688e32e3b466dd19`
- `0x68925ba35569c99d`
- `0x7fffffffffffffff`
- `0x8000000000000000`
- `0x8e652a65aad6e6dd`
- `0x918bb94e725a55b5`
- `0x91a3a568eb46891d`
- `0x9c599d5a2d9ac9db`
- `0xaaaaaaaaaaaaaaab`
- `0xb92d24e9c45cad45`
- `0xc95c52ea5cdb5ceb`
- `0xe2571c958eba5523`
- `0xead6b36b462d12a3`

---

## driver+bdll shared (first 100)

- `0x0400060006000000`
- `0x0480741052ce03a9`
- `0x048b49e0ffc80148`
- `0x11176a9d24cb6663`
- `0x1136aab463773a27`
- `0x115a499cd5b1b9ab`
- `0x1175ce32394a5c73`
- `0x118c68966959372b`
- `0x1192e4e2e972b257`
- `0x1196d565cd3b3ac7`
- `0x11ad8996d389712b`
- `0x11aeed2ae311958f`
- `0x11b1c72e98913453`
- `0x11b48dc76ceec765`
- `0x11b8c4a471524677`
- `0x11c594b6a5ddb16b`
- `0x1222a7669cb34e6b`
- `0x1259cd76254a2911`
- `0x12622ee8b8ea2b97`
- `0x1272eb595c9598cd`
- `0x12738ed74a448d99`
- `0x129331312e5c9b77`
- `0x129dddb368a453b7`
- `0x12a23ab639ad6265`
- `0x12a8ccd72b173b67`
- `0x12ac98b371c98a5d`
- `0x12b6646dd5a8d3b5`
- `0x12baa5516ac8a951`
- `0x12c9ab1ac919a727`
- `0x12e315aac96ccdb3`
- `0x132b88a98c766b63`
- `0x132ebae2d8d8e8a3`
- `0x13648a54563b2e9d`
- `0x1396922d26922e4b`
- `0x13a62ed3aac44aa5`
- `0x13b1465dce38d49b`
- `0x144d2d195ca38a2b`
- `0x146d4cae8897149d`
- `0x148b55523b5391d1`
- `0x1492d89971dda597`
- `0x14a4e53ae9892895`
- `0x14c5b8cb24b5b62d`
- `0x1544711a4d6b6ab7`
- `0x1574b67476eadd6d`
- `0x1588a2726cc8a59d`
- `0x15b174ceacacd1ad`
- `0x15b9b2abb352ed93`
- `0x162aceb8ac71a9d3`
- `0x169dd65ae73b5151`
- `0x16a34a66e91623b9`
- `0x16c8ae2288b965ab`
- `0x17118ad24eea5d33`
- `0x1714b292a71a226d`
- `0x172c9538a3389675`
- `0x17462a2a946dbbab`
- `0x17736d9977174cef`
- `0x18944d964b9748b9`
- `0x189593976cc769c5`
- `0x1898d44d2e258c9b`
- `0x18a93a32add6a56b`
- `0x18aaa7532d2dcadd`
- `0x18ce669226e726b3`
- `0x1916ddc5bab1b8ad`
- `0x191c592464644d35`
- `0x192652cac997248d`
- `0x19273559a4975cab`
- `0x195ccd29cd62e8b1`
- `0x198eb88ba5274eeb`
- `0x1995895b1471dd77`
- `0x19ab76ced49c8e6b`
- `0x19ad62dd468e7767`
- `0x19d4912255494593`
- `0x19d4b4e5ac4e576f`
- `0x1b5a5a6e29bad36b`
- `0x1b671d29b3239897`
- `0x1b7576ab33636aa7`
- `0x1b88b8a26eeaa465`
- `0x1ba5574e4b229c63`
- `0x1c4991c8e358b353`
- `0x1c65595a51a69a71`
- `0x1cae2e3a4a748ee7`
- `0x1ce398eb9756acd1`
- `0x1d1658ad52d1dba3`
- `0x1d44cb9aaa677193`
- `0x1d58912d56496aa3`
- `0x1d89364b2cebaa45`
- `0x1da4c63ae59c594d`
- `0x1dbbabb6c9148a5b`
- `0x1dd75aa36c8d6699`
- `0x222645b16bb1a931`
- `0x225cd57736e74e2f`
- `0x22745c58d2c71ab3`
- `0x22abba54ae4c6d2d`
- `0x22d57691a6e8a9db`
- `0x231a55dcd8b5266f`
- `0x234c52c55272c775`
- `0x235ae6eab29b592b`
- `0x23656c444a48c473`
- `0x2365b973564d2a65`
- `0x23753a938e6ee9c7`
... +908 more
