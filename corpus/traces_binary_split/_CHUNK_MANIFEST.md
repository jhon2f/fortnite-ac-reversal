# Binary chunk manifest - traces_binary_split/

- Source: (reconstructed from chunks on disk)
- Chunks: 76 across 7 blobs
- Generated: 2026-12-06T19:18:25

To rebuild each original blob:

```
cat <orig_name>.part*.bin > <orig_name>
sha256sum <orig_name>  # compare against 'Original SHA256' column
```

| Blob | Original size | Original SHA256 | Chunks |
|-|-:|-|-:|
| `EAC_Network_Trace.cab` | 918.2 MB | `1679a7c3c7ef72188d0acb6026c157a2a8960e3ecc74a870e238469a7cefb6b4` | 10 |
| `EAC_Network_Trace.etl` | 404.5 MB | `a6332c1dd6e3abe91f841b83a53a784c0ad746eeda1c2111bf81d3bbc96d414d` | 5 |
| `EAC_Network_Trace.pcapng` | 983.3 MB | `b20d19928cdca891ca5f0bdc278534b9020460ebc7ca4cda4ca91380c7e29c0c` | 11 |
| `EAC_ProcMon.pml` | 1.4 GB | `e6a491cf92a5b5ca30170b5129751e9a9fe4d3a0561a80da672e44c4bd7d4c0b` | 15 |
| `EAC_Runtime_Trace.etl` | 2.7 GB | `cb980fd119b99d31b8ae4726ed39b9958ded900d23dedb33bc5195f8529fdb76` | 30 |
| `EAC_Runtime_Trace_Focused.etl` | 337.9 MB | `d2509706cd7bd572eb361528e242b08f3b7f5dbca0edee48743579726728a002` | 4 |
| `test.etl` | 13.4 MB | `6c5dc625b6d66d61fa7e43befc43866d20ba68462a3ed26645af460a786127dd` | 1 |

## Per-chunk SHA256

| Chunk | SHA256 | Size |
|-|-|-:|
| `EAC_Network_Trace.cab.part001.bin` | `4798774ada03c3b099a3d7f564130b88309bac3b0ca13086ea6ba93d25554cd2` | 95.0 MB |
| `EAC_Network_Trace.cab.part002.bin` | `650caa5c4ed6c2b9753fdbcd49f1e8cf9431273ff3649f079e1f9296be079d2c` | 95.0 MB |
| `EAC_Network_Trace.cab.part003.bin` | `b456f7ac28cec979ff87c407e966496442a6046e84276570c96588972c4c55f3` | 95.0 MB |
| `EAC_Network_Trace.cab.part004.bin` | `0cc34eebd6fa7a09272dc734b0d245baa3086e26a61aa615ac82f79a67a2bb76` | 95.0 MB |
| `EAC_Network_Trace.cab.part005.bin` | `2298f57228f1356821ba66e65cff02ea9eb35c02413f2deb08bc627e8b89de98` | 95.0 MB |
| `EAC_Network_Trace.cab.part006.bin` | `48fd01eac11fb6b544b72d989687cc655da41a2528d891dc5b05824eaa86b7eb` | 95.0 MB |
| `EAC_Network_Trace.cab.part007.bin` | `21ece71dba7595f54447ed9a3df5d4176549bfa3d4d4f89ef63b5535babc4c34` | 95.0 MB |
| `EAC_Network_Trace.cab.part008.bin` | `35ed71e9e4e86cd1c0a76001bbf21f86007bad21cdb9ca320d66df4965248272` | 95.0 MB |
| `EAC_Network_Trace.cab.part009.bin` | `9b1aa6dc03a4377b79c267d59cc2a0a9f09791a6a67dc372ae873e47e734b716` | 95.0 MB |
| `EAC_Network_Trace.cab.part010.bin` | `48ba94e692bff67ac25041ba5ffb592f326ef0c37e65bbb690b64e41504bf4f8` | 63.2 MB |
| `EAC_Network_Trace.etl.part001.bin` | `67da98eece458101eede6839679b99987e347b3cccce35d5d3dbf5a99204983e` | 95.0 MB |
| `EAC_Network_Trace.etl.part002.bin` | `3c9aec61ddecda5e7dfdda424c8fe21a614fd6afb8cd963793f5b8274eddc12e` | 95.0 MB |
| `EAC_Network_Trace.etl.part003.bin` | `b01b94d2a713361175d422abf93bf2dd07b81b609157e36a09c5a9d9c4b59cf8` | 95.0 MB |
| `EAC_Network_Trace.etl.part004.bin` | `1633d0c372fe36ca78d075e8701cb823c60dbe17e41e74c7fcd7be5d0498ae7b` | 95.0 MB |
| `EAC_Network_Trace.etl.part005.bin` | `d85f227d91a2fd90558a1500cf32f10d27691bc2f9409c0cd9e3a5bf56d802af` | 24.5 MB |
| `EAC_Network_Trace.pcapng.part001.bin` | `e19cdca2d2c5c0900e01e0d029d925ca4e0c785d3fc6934c1cd28774c928b692` | 95.0 MB |
| `EAC_Network_Trace.pcapng.part002.bin` | `c3d4ba58e04b6eb9fd5296a5ed3afa092b107707c0897f7cd603738c1ed3a801` | 95.0 MB |
| `EAC_Network_Trace.pcapng.part003.bin` | `650c437cc71d0241d274282cf3d07844be0d8f5867a24352ae11f0765d687bb4` | 95.0 MB |
| `EAC_Network_Trace.pcapng.part004.bin` | `c1254aad32966ce12a2c67b0e5121a999cb02db604eaba6655ccc9976cac4ac2` | 95.0 MB |
| `EAC_Network_Trace.pcapng.part005.bin` | `aa8ac6b8c6aee541a9f59101bc1b9c1ff2b05b5b3c72361c01147813c21b18ff` | 95.0 MB |
| `EAC_Network_Trace.pcapng.part006.bin` | `cc8205cb78ba3f3f2b3cd9c8af640deaab06817c09d301513b4effde207d4b31` | 95.0 MB |
| `EAC_Network_Trace.pcapng.part007.bin` | `2517c776f28bb8bcc9f1431cda7c1c63b138ad8d5b07b25f8f660b33cc662522` | 95.0 MB |
| `EAC_Network_Trace.pcapng.part008.bin` | `f789ac24716ee9c173826ea05f0458e7f5dfd9f9290b5ec667806ed61d79337d` | 95.0 MB |
| `EAC_Network_Trace.pcapng.part009.bin` | `885bcb16a1076830ff98dc5eeb0c50324d93c87c1cc1e805b0386258c017282e` | 95.0 MB |
| `EAC_Network_Trace.pcapng.part010.bin` | `40173b3b6617b2adefeb7b85f353182be3e572a89f80e6b37354699c45d06301` | 95.0 MB |
| `EAC_Network_Trace.pcapng.part011.bin` | `1a53337b00a8f88e7f4b1098b7989c48a47623e0fd570a589d8bbc5727fd02a5` | 33.3 MB |
| `EAC_ProcMon.pml.part001.bin` | `c45c091f9a6ac63222af773254c29060f01b166703f158da0d2a7f44aef24b67` | 95.0 MB |
| `EAC_ProcMon.pml.part002.bin` | `8795db36ca856a1f8bfc4176ae0a30fa270bccb38075b984259150b67eb8eb5f` | 95.0 MB |
| `EAC_ProcMon.pml.part003.bin` | `a9eea3f6cef72dad3576d23e8c29b69e0cfda2904681027bfaf2ec7842085dcf` | 95.0 MB |
| `EAC_ProcMon.pml.part004.bin` | `bd817fb390662bf51d017d996dbee888cd0877f57e8b4e3088e698259bba9471` | 95.0 MB |
| `EAC_ProcMon.pml.part005.bin` | `2a6e247ec45e28b310d698f31901ed0429783763467fa3a8eaf2bc35b5e826b6` | 95.0 MB |
| `EAC_ProcMon.pml.part006.bin` | `22a329dbcee929c74440fa4c4548da3715dc88151d1c9854feb009b9d6409f82` | 95.0 MB |
| `EAC_ProcMon.pml.part007.bin` | `299e434f4e0af4346f8435cb8703c7e09961c365caa7bc4347354aa95f1280a5` | 95.0 MB |
| `EAC_ProcMon.pml.part008.bin` | `c5183070f1b490f0153ccd06e064eedd86a65596a2dc74c4bf54357640ad6a66` | 95.0 MB |
| `EAC_ProcMon.pml.part009.bin` | `5cbe90c70d7b191a629020e727681a4bee92fbe9b8c4099acff36c88efc98b48` | 95.0 MB |
| `EAC_ProcMon.pml.part010.bin` | `f5ad9f6195db4c4a1e3fe38a90be2f275554454516a1000a42a9afce59a9c62e` | 95.0 MB |
| `EAC_ProcMon.pml.part011.bin` | `87ea185493ad1d5746335e247ff7cf42914608a40c2d4a51ed5db955efa9a0e7` | 95.0 MB |
| `EAC_ProcMon.pml.part012.bin` | `8d4ba5c286b5d0752081868646128aa2d6cef6d9ad26ce1e7a2b8b52ea2eac51` | 95.0 MB |
| `EAC_ProcMon.pml.part013.bin` | `f07798f97943d30f88cf6f17c6562db57a96b61a4f480edde602deffc06fba2e` | 95.0 MB |
| `EAC_ProcMon.pml.part014.bin` | `2a1b1130cd0c9aaa1441a4fedd71355bfade50daaa4fead60223296a3c8204e1` | 95.0 MB |
| `EAC_ProcMon.pml.part015.bin` | `9bff27602bf0d5997bfae8ea0bff5a977de883166299f798a842708aaa8d4bab` | 79.7 MB |
| `EAC_Runtime_Trace.etl.part001.bin` | `bf770b0a6380085fb6fa97e02c573736c3fb8e45b5c357bc2eff1b7ed5668864` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part002.bin` | `bebac2b14793c9ab98852daae7259409a30fd193b146e82e0e40e6e86ae8f49b` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part003.bin` | `a33e441ca88fe92bfb8e21989f0893090de2ec5434f86025801560ba46d59d3f` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part004.bin` | `a5c050827fbce6bb024ff7fcf26ec40a37abccc83efacae90b6929450f5366d5` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part005.bin` | `6cd5bb9c291095fc983e3d9644c9e5d8fca021f0312fa8c40ab4bc54b88a63a1` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part006.bin` | `4081d2204210e5255f9aee72ddadb18dfa2bff1ee739f2b3b8d1b4d9b9c166f7` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part007.bin` | `d49abd276ac7448de4c2533c91fa6846b397d1f1ae8e7547b3d85b3639b0117c` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part008.bin` | `92e780b0315b1677cb2682576a76630679356f41ad76e5c09bd54d6211aaeae7` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part009.bin` | `8e07a6f5fbeae3be601d7b46d4ec41c173d6e56cd3a44d29084fee33085c1644` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part010.bin` | `e15255c770ae23cd21137f8cffe40d6532f24e94e64f8a7a892869049dfa0266` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part011.bin` | `eab45593bea89257010d3d61243414fcfa11cf4e9d0bf0c7ea4ca0a7f7cd4862` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part012.bin` | `53d4c78d65441043135dc6459e0ee614580ea51569eb468a9fcf7f5be5cf227e` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part013.bin` | `a7b9be893577f1a226bd2cbf666d6cc43e73f55c9c5db6d6923fdc97d1133a5d` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part014.bin` | `2c48cafb2e6195aee134b0df754e1638f8e30df4da54d0c0b6937715e9b2345e` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part015.bin` | `e44cc92649a5d98aec6e2df91d11c2536df570178d6407c67c349f1d1dd81118` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part016.bin` | `b7ab09b154b30c8834a02673664ac400be0c341760e35909696a19c0819d33cb` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part017.bin` | `de96d322da404acfbb8b956eb194532d6b1b3a237b53e857210e724a03ef5c44` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part018.bin` | `2a10f3b60af0a7d89b496621c4b969d0a4784f4e918453d81661cb9b4f933142` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part019.bin` | `0b26c364b25ef6ecaef026fbdabe2d8d1984440be442a74dd519155564aa04c3` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part020.bin` | `b757b63bace04bd0b852be326ece5f1056cf6e3f492ebb121e94bbd8c7339dfc` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part021.bin` | `fe8f23e47c9c30ec340f3cb79b4b7f06cf58d4863c4ebf8c52e5adde973f06ec` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part022.bin` | `4d93ace545b8f531847c0877c61b0f7036d11ab8212e13388c9850de58d52aa3` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part023.bin` | `9197083a821a6dc8696604f3c1faf7391a030b01f245bcc2e946e992c01de5a0` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part024.bin` | `970e4986d6878ad74ed620eb797be931406615e024a9757f5bd2fca60cd07437` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part025.bin` | `ae032b6eec7f7802aff33fdded25a8cca129d9e5b4bf91b56eb00032997b4c7b` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part026.bin` | `5cb3b31ac5e56d64aa8cd617f7226549abe4f29b60c3db2823dd77014937bb35` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part027.bin` | `a59dee7b150b300705af9ca83f36cdd7f6ca258403e1809b8dac4a74bc1d8472` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part028.bin` | `d6e23883449b0fab10f09cbad866667d95396d3e6f3e44b6e8c8a9087c060ae1` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part029.bin` | `6b22422f2f575b1d96ad75a6e86cf38fc48250d808503ca7924b660ee45e316a` | 95.0 MB |
| `EAC_Runtime_Trace.etl.part030.bin` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 B |
| `EAC_Runtime_Trace_Focused.etl.part001.bin` | `e643d64afcd17aed114090e6b0253944a538e2ce331777f723e4179b370d8c61` | 95.0 MB |
| `EAC_Runtime_Trace_Focused.etl.part002.bin` | `bcc7443b7e335ce9025a6cc0673586d47074697944f0da3ee2219ea7dd45bcb0` | 95.0 MB |
| `EAC_Runtime_Trace_Focused.etl.part003.bin` | `e7426e9e59d575d30ccf9d4620bb66696ad4d8cdb12836ff2a4277dffbfb20d3` | 95.0 MB |
| `EAC_Runtime_Trace_Focused.etl.part004.bin` | `c0c40becae54497f8d2743a6f13cc44923ddbce599116f67700a2bac6901e511` | 52.9 MB |
| `test.etl.part001.bin` | `6c5dc625b6d66d61fa7e43befc43866d20ba68462a3ed26645af460a786127dd` | 13.4 MB |