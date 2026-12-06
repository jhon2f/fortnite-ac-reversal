# EAC Section SHA-256 Hashes

Generated: 2026-12-06 13:17:57

SHA-256 of every file-raw-size section of every EAC PE.  These are byte-exact receipts: anyone with the PE on disk can independently recompute these and verify every byte of this file inventory.

## driver

- Path: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`
- File size: 46,171,808 bytes
- Image base: `0x140000000`
- **SHA-256 of entire file**: `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`

| section | VA start | raw off | raw size | virt size | exec | writable | SHA-256 |
|---|---|---:|---:|---:|---|---|---|
| `..text` | `0x140001000` | 0x400 | 2,602,496 | 2,602,084 | yes | no | `a431a4a57a43e762df6f9505eb8cc502e1b31714893d2bb3479729cf6fa2412c` |
| `..rdata` | `0x14027d000` | 0x27ba00 | 694,784 | 694,324 | no | no | `afd44014ad6e09162f7ff7db7ab07f616af8a8dac8ab108d310874fcd6ed5d40` |
| `..data` | `0x140327000` | 0x325400 | 8,704 | 331,056 | no | yes | `5e39aab0e32292204380046f82a16331205d4ab351fa5dff2a2d6c0d7eb85f7b` |
| `.<anon>` | `0x140378000` | 0x327600 | 32,256 | 32,076 | no | no | `47a22accc6fb0aedaf4a5cf8014bdd569ead0efad399fdb8de134235e7c9bb10` |
| `..rsrc` | `0x140380000` | 0x32f400 | 1,024 | 816 | no | no | `c2ab92550cbc28eea1cbcc68a5f8e381a17191ef19f44c00b07d8ee7197b08cc` |
| `..reloc` | `0x140381000` | 0x32f800 | 13,312 | 12,868 | no | no | `1d9386d4fc51a9e639b1f65df601adc28585cb53150819bee034a2d186704ec7` |
| `.<anon>` | `0x140385000` | 0x332c00 | 31,744 | 31,744 | yes | no | `7452427b818f755963e25acf543ff975eb07187b8bd5658d60315532fd605bc3` |
| `.<anon>` | `0x14038d000` | 0x33a800 | 42,697,728 | 42,700,800 | yes | no | `9f5472bade9369469dd21214e256427807e7723aac1e5fbc83327e5ead4b78c2` |
| `..pdata` | `0x142c46000` | 0x2bf2c00 | 67,584 | 69,632 | no | no | `428566288fe67d5211e1265d650e3f110bc05bd4d6b12a6715ec07a1d5092f13` |

## bdll

- Path: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll`
- File size: 24,245,760 bytes
- Image base: `0x180000000`
- **SHA-256 of entire file**: `c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0`

| section | VA start | raw off | raw size | virt size | exec | writable | SHA-256 |
|---|---|---:|---:|---:|---|---|---|
| `..text` | `0x180001000` | 0x400 | 2,694,144 | 2,693,658 | yes | no | `b78bd817f3d251b8b70108326cd4bfba70d6f02025d6f6c8f96d662a5756d670` |
| `..rdata` | `0x180293000` | 0x292000 | 487,424 | 487,404 | no | no | `4fd374e4ed4d00c592051e594689bd370675e89e1ee9a3f5a3c8662cce123326` |
| `..data` | `0x18030a000` | 0x309000 | 512 | 487,316 | no | yes | `df2a71acb9d7a281868923db28f51fcc8cfa773f57954150f46a1b1f5441b449` |
| `.<anon>` | `0x180381000` | 0x309200 | 33,792 | 33,612 | no | no | `904cc818da7f8339cc5ea26ae49ec7f7d33bbca04f63902ea9c2bcd6012532a7` |
| `._RDATA` | `0x18038a000` | 0x311600 | 512 | 504 | no | no | `8dd896d7162a7369092c12d855e4730461d246a8872d10ad539866eec4bf59a4` |
| `..reloc` | `0x18038b000` | 0x311800 | 18,432 | 18,072 | no | no | `ac5cad1cc0aed66b7d66d30637944a6f6ae97299faa60baeb71c59a347bb5d21` |
| `.<anon>` | `0x180390000` | 0x316000 | 20,975,104 | 20,975,616 | yes | no | `bcaa79b1220e7005cf09be3717ba101e5a5ac4f1c1527d1261e2bec8ec62c63e` |
| `..pdata` | `0x181791000` | 0x1716e00 | 34,816 | 36,864 | no | no | `0ba96785cf58ff5cefc031ad0acd00f7aa86d1dfe7cc49d1b240ad7ec65b6636` |

## adll

- Path: `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll`
- File size: 36,403,128 bytes
- Image base: `0x180000000`
- **SHA-256 of entire file**: `28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7`

| section | VA start | raw off | raw size | virt size | exec | writable | SHA-256 |
|---|---|---:|---:|---:|---|---|---|
| `..text` | `0x180001000` | 0x400 | 951,808 | 951,498 | yes | no | `ad70fbf7410396dbeaa5c691d5596a755c7c3f0912a4709861bcc21466124dec` |
| `..rdata` | `0x1800ea000` | 0xe8a00 | 100,352 | 99,864 | no | no | `de33495031622cebf8002a07977fb31ebf80b63494c09faae9ac7a3cd1aed048` |
| `..data` | `0x180103000` | 0x101200 | 34,396,672 | 34,672,320 | no | yes | `574ad5b1ba1f3851a87a65c855fe696d92c188a086a2c166a512a5b9e4fcec96` |
| `..pdata` | `0x182214000` | 0x21cec00 | 9,728 | 9,480 | no | no | `26dc0ff7b554ac674f33473a9bb2c0e9188ef021365a1d9ae9e00f60c6c8978f` |
| `._RDATA` | `0x182217000` | 0x21d1200 | 512 | 500 | no | no | `b7054678b11eea263b33a001ac1815c28ac117d87fa09568df994affd99468b9` |
| `..reloc` | `0x182218000` | 0x21d1400 | 6,144 | 5,824 | no | no | `da6fd251681028af02b530485ff910cbe786c3cf0c36fff2ab27225f245ff18c` |
| `.<anon>` | `0x18221a000` | 0x21d2c00 | 926,208 | 929,792 | yes | no | `28d2bfd4ab5761cfbeea97d20d290d5aacea8ad517487d88b4db800ef32ce22c` |

## eossdk

- Path: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- File size: 47,891,344 bytes
- Image base: `0x180000000`
- **SHA-256 of entire file**: `35d960292e1c4d379d744913ef19169aca3bf479683fb104cfcd270079635b60`

| section | VA start | raw off | raw size | virt size | exec | writable | SHA-256 |
|---|---|---:|---:|---:|---|---|---|
| `..text` | `0x180001000` | 0x400 | 27,782,144 | 27,782,065 | yes | no | `05f6d2b35697cbf240ac5cb260684592bab45868b1356e60c02ab3d161c3538e` |
| `.malloc_h` | `0x181a80000` | 0x1a7f000 | 2,048 | 2,009 | yes | no | `2e18f2fddbc7900fa4675742572a396817dbbec0feac70165eb227df4ae4be0b` |
| `..rodata` | `0x181a81000` | 0x1a7f800 | 2,560 | 2,240 | yes | no | `29007087b271d86b3eabaffd19fcffbb53b79525e291987cecdcc5c00aea616f` |
| `..rdata` | `0x181a82000` | 0x1a80200 | 18,790,912 | 18,790,714 | no | no | `f014e0c96feea6ddf2e7ef8074003605978a3193fd43e59296fdfd389ece0dcf` |
| `..data` | `0x182c6e000` | 0x2c6bc00 | 169,472 | 1,161,048 | no | yes | `d3a127c9e62b3875c8d90d8fb6b6eaedd18a026132a310921f0a827342f2a107` |
| `..pdata` | `0x182d8a000` | 0x2c95200 | 970,240 | 969,912 | no | no | `1daf2522f10f376713721bc24af5862e074e8fbe3b897ea92c5e6dd814d0b493` |
| `..eos` | `0x182e77000` | 0x2d82000 | 512 | 164 | no | no | `56699a4bcc68d97eba95e0e541b481d3a2fda23e48e22cba4a5474043af62638` |
| `._RDATA` | `0x182e78000` | 0x2d82200 | 9,216 | 8,968 | no | no | `fa2bef0b305f171645172a165eb5b65d4f14cc37de5b01c0e123be0ecacf77af` |
| `..rsrc` | `0x182e7b000` | 0x2d84600 | 27,136 | 26,792 | no | no | `fdba38608d7ef26d8e8ec868b42ff226d913a141f09daf50e92887c43935976c` |
| `..reloc` | `0x182e82000` | 0x2d8b000 | 114,688 | 114,472 | no | no | `1c80c64d57cb2dcc9f316dec798fe4d38464a3a71fae2835ec649842eb74c6d8` |

## launcher

- Path: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe`
- File size: 5,210,040 bytes
- Image base: `0x140000000`
- **SHA-256 of entire file**: `623c2d5ab02d9b2addea963ae9028baa39aeaa424248287f700b9bced48b2e02`

| section | VA start | raw off | raw size | virt size | exec | writable | SHA-256 |
|---|---|---:|---:|---:|---|---|---|
| `..text` | `0x140001000` | 0x600 | 3,030,528 | 3,030,422 | yes | no | `9689cac5e99f641214a86f5dfef4d571a21e5ccf352fbe788560ce244a2ee81b` |
| `..rdata` | `0x1402e5000` | 0x2e4400 | 1,802,240 | 1,801,972 | no | no | `cc3deda379b140d1428f7da1c9bbb36482624492a641a0db3dd1c1cf58fe9159` |
| `..data` | `0x14049d000` | 0x49c400 | 39,936 | 72,664 | no | yes | `00522c66285b2c6ef80a6a02b2dd5a9f855045f1f3ab16859cc11c4e1c4c73b6` |
| `..pdata` | `0x1404af000` | 0x4a6000 | 156,160 | 155,940 | no | no | `ceceda8667a8324f83b80f324381b0c24416054bb2c92873067868297be511c6` |
| `..fptable` | `0x1404d6000` | 0x4cc200 | 512 | 256 | no | yes | `076a27c79e5ace2a3d47f9dd2e83e4ff6ea8872b3c2218f66c92b89b55f36560` |
| `..tls` | `0x1404d7000` | 0x4cc400 | 512 | 9 | no | yes | `4c6474903705cb450bb6434c29e8854f17d8324efca1fdb9ee9008599060883a` |
| `._RDATA` | `0x1404d8000` | 0x4cc600 | 512 | 500 | no | no | `d79265c70fa28b88538a06c18f5c001f985547c3e3532ba9dc78b5564afe3143` |
| `..rsrc` | `0x1404d9000` | 0x4cc800 | 138,752 | 138,584 | no | no | `b934699a150ccaa20c42f29785269f350acd02d0a1f4acb2612dedad961c2558` |
| `..reloc` | `0x1404fb000` | 0x4ee600 | 28,672 | 28,260 | no | no | `2a84e3eea842a229c73204e6ac208401c24258edd044208bb57c17ab5000ca45` |

## svc

- Path: `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe`
- File size: 1,041,336 bytes
- Image base: `0x400000`
- **SHA-256 of entire file**: `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9`

| section | VA start | raw off | raw size | virt size | exec | writable | SHA-256 |
|---|---|---:|---:|---:|---|---|---|
| `..text` | `0x401000` | 0x400 | 716,800 | 716,380 | yes | no | `5df566bd6a8b30a57e66fd552062cbbf0e3dddd4a05eefb4bbae52fe55ff5274` |
| `..rdata` | `0x4b0000` | 0xaf400 | 135,680 | 135,412 | no | no | `fdbae44b190004e892f1820e19bb74768d382707b96b26c699d088f7feb4929a` |
| `..data` | `0x4d2000` | 0xd0600 | 7,168 | 14,568 | no | yes | `4acde2eeb5a9d97de6926c6536c92731af58ded0269ecaea4fc830c30bdfaf13` |
| `..fptable` | `0x4d6000` | 0xd2200 | 512 | 128 | no | yes | `076a27c79e5ace2a3d47f9dd2e83e4ff6ea8872b3c2218f66c92b89b55f36560` |
| `..tls` | `0x4d7000` | 0xd2400 | 512 | 9 | no | yes | `4c6474903705cb450bb6434c29e8854f17d8324efca1fdb9ee9008599060883a` |
| `..rsrc` | `0x4d8000` | 0xd2600 | 139,776 | 139,736 | no | no | `e88d4dd65564a3772dc59228b9a0ce25a3331b5ba02146a91257dc4f8268bb63` |
| `..reloc` | `0x4fb000` | 0xf4800 | 29,184 | 28,884 | no | no | `7738135235b38e39a630f1935a3ba57b6fa92781e55df014fd8d0350912a1a3b` |

