# EAC VMP — K3 constant reuse analysis (VM op classification)

K3 is the third per-handler key constant (added to rax after K1-mixed rcx rolls through ctx[0xc0]). Unlike K1 and K2 (100% unique per handler), **K3 is REUSED** across handlers.

- Total K3 extractions: **9191** (from 9191 of 9,191 primary handlers)
- Unique K3 values: **5007**
- Reuse rate: ~1.84x on average

**Interpretation**: Handlers sharing the same K3 implement the same VM operation (or very similar ones). K3 is effectively a VM-opcode identifier. Combined with the 73 handler-exit signature classes, the K3 analysis reveals finer semantic granularity: ~5,007 distinct VM op flavors.

---

## K3 reuse distribution

| K3 shared by N handlers | Number of such K3 values |
|---|---|
| 1 | 2196 |
| 2 | 1691 |
| 3 | 868 |
| 4 | 251 |
| 5 | 1 |

## Top 50 most-reused K3 values (candidate "hottest VM ops")

| K3 | Handlers sharing it |
|---|---|
| `0xb43cb514f5fcba6a` | 5 |
| `0x105961e6a8f1df9` | 4 |
| `0x18b17b8f979111b` | 4 |
| `0x328ce39d4646cbd` | 4 |
| `0x331958814d6d03e` | 4 |
| `0x3f0439deae6c48c` | 4 |
| `0x63211a3fb070a7f` | 4 |
| `0x8426c717f6f8962` | 4 |
| `0x9c05c12b7fa77a7` | 4 |
| `0x9ed31bcc438753a` | 4 |
| `0xa071b800d5fa116` | 4 |
| `0xa48a7a50a3f0d4e` | 4 |
| `0xb3b6fe98efccd5b` | 4 |
| `0xbc49ef21bf12340` | 4 |
| `0xe0f2b2e2a7bc283` | 4 |
| `0xf2a46e9e8964c12` | 4 |
| `0xf5af27c3a8fceb0` | 4 |
| `0x127b4b6fdb71dd90` | 4 |
| `0x13a8d31229778452` | 4 |
| `0x13d67a547e2f95fa` | 4 |
| `0x14b248101b8f47e7` | 4 |
| `0x158dce224021cc60` | 4 |
| `0x177a77b23a42b748` | 4 |
| `0x17915172acddf0cf` | 4 |
| `0x184b45acfd3fe988` | 4 |
| `0x18b80cc49b23f85e` | 4 |
| `0x1b113e5be5f72f27` | 4 |
| `0x1b3f540d9141c394` | 4 |
| `0x1b92f5247f8ccb9b` | 4 |
| `0x1bb2a3e9c73fc422` | 4 |
| `0x1bc74e1c25cbbf0d` | 4 |
| `0x1c35cdafe142e512` | 4 |
| `0x1c62d451754dfa1c` | 4 |
| `0x1c95a8aa0ddb747a` | 4 |
| `0x1caaa2043d0e424a` | 4 |
| `0x1ccd9e76df1f7c9d` | 4 |
| `0x1d1cf7edac45323a` | 4 |
| `0x1e6017e1861344a3` | 4 |
| `0x1e85b2812b24bfd1` | 4 |
| `0x232d4d8668102bac` | 4 |
| `0x2400006a491055f8` | 4 |
| `0x243b4c57f43198fb` | 4 |
| `0x24affe3c4ab2aadc` | 4 |
| `0x2684f61b9a44e403` | 4 |
| `0x27b72369566edc1e` | 4 |
| `0x27c731530c24a0ff` | 4 |
| `0x27d2e8f5be76a487` | 4 |
| `0x297531f30335b683` | 4 |
| `0x2998f05a578f666a` | 4 |
| `0x2aaeae2fad240fea` | 4 |

|---|---|
| `0xd0e899d0ba13a537` | 5 |
| `0xb43cb514f5fcba6a` | 5 |
| `0xae95c0d7e89bf103` | 5 |
| `0x2c43ee2c2e73fb87` | 5 |
| `0x969cd0b41daff9ab` | 5 |
| `0xf5af27c3a8fceb0` | 5 |
| `0xf0a64a792445cfce` | 5 |
| `0x2684f61b9a44e403` | 5 |
| `0x71de43c63624bf81` | 5 |
| `0xd7a74b5ae744c229` | 5 |
| `0x1c62d451754dfa1c` | 5 |
| `0xf05faa344b36d6a0` | 5 |
| `0x79eaa41ae37cd125` | 4 |
| `0x341769b7e2ab2cb3` | 4 |
| `0x759e60d179f0976` | 4 |
| `0x2f03988d7c1b38e5` | 4 |
| `0xe485d4cf0b8384e1` | 4 |
| `0xb3b6fe98efccd5b` | 4 |
| `0xfd03a89fd704476` | 4 |
| `0xc32d6b552b854c45` | 4 |
| `0x5b319e44a4f1b165` | 4 |
| `0xf103b870f3b1ebd9` | 4 |
| `0x3caaa55f705fc7b9` | 4 |
| `0x9ee7e6960b90cba6` | 4 |
| `0xc35a44644e9f1470` | 4 |
| `0x3f460fbf2c9b9c15` | 4 |
| `0xb7aafdc1d7857651` | 4 |
| `0xba4d791da45dbebb` | 4 |
| `0x69d6b6ccc9427e3f` | 4 |
| `0xa8449831431c8620` | 4 |
| `0x9dec0f10577a2c90` | 4 |
| `0x9ef556ccb0029efe` | 4 |
| `0x862b6704c46c895b` | 4 |
| `0x91418ede655d6fb4` | 4 |
| `0x1d1cf7edac45323a` | 4 |
| `0xdb86eba75e3e3ef4` | 4 |
| `0x5f2b42f86ace0815` | 4 |
| `0xa27d36920b06ad81` | 4 |
| `0xa7b4772cf2b17783` | 4 |
| `0x232d4d8668102bac` | 4 |
| `0x7c0eff9bba8ee63c` | 4 |
| `0xfa46687e4886ed71` | 4 |
| `0xa02ef97282fd459f` | 4 |
| `0x314be1536a34c4dd` | 4 |
| `0x5d61ca5f9ff64b8c` | 4 |
| `0x7c01eccfdbc33f3a` | 4 |
| `0x742b5007f7a7ff8e` | 4 |
| `0xcc42c52a491787d9` | 4 |
| `0x9c05c12b7fa77a7` | 4 |
| `0x9e4f5d19f1b244ae` | 4 |
