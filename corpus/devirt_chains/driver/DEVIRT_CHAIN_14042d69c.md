# Devirtualized pseudocode — chain driver_14042d69c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042d69c` |
| seed | `0x14b1743f3f511b87` |
| insns_emulated | `4000` |
| expected_insns | `1306` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141cd29e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3602 |
| raw mem_writes | 2921 |
| stmts after lifting | 6521 |
| constant-only writes before fold | 4464 |
| constant-only writes after fold  | 4464 |
| byte-stores coalesced | 298 |
| stmts killed by DCE | 3528 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa
   rdx = 0xafafbaa95f0b8791
   r12 = 0x1
   r13 = 0xa66986549a7e5b03
   rsp = 0x7fff001fed40
   rip = 0x141cd29e8
```

## CSE common sub-expressions

```
    t1 = (v2997 + v2989)
    t2 = (v2989 + v2403)
    t3 = (v4581 * v3061)
    t4 = (v4587 & v4583)
    t5 = (v4596 & v4598)
    t6 = (v4614 >> 0x23)
    t7 = zext<?>(v4631)
    t8 = (v4632 << 0x23)
    t9 = (v4600 - v4418)
   t10 = (v4647 + v4640)
   t11 = (v4835 & v4598)
   t12 = zext<?>(v4865)
   t13 = (v4866 << 0x23)
   t14 = (v4843 - v4816)
   t15 = (v4881 + v4874)
   t16 = zext<?>(v4897)
   t17 = zext<?>(v4904)
   t18 = zext<?>(v4912)
   t19 = zext<?>(v4919)
   t20 = zext<?>(v4928)
   t21 = zext<?>(v4952)
   t22 = zext<?>(v4960)
   t23 = zext<?>(v5001)
   t24 = zext<?>(v5009)
   t25 = zext<?>(v5020)
   t26 = concat(0x0, (((~(v5037) & ~(v5041)) == 1) ? 0x1 : 0x0))
   t27 = concat(0x0, (((~(v5054) & ~(v5058)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v5062)
   t29 = zext<?>(v5073)
   t30 = zext<?>(v5081)
   t31 = zext<?>(v5090)
   t32 = zext<?>(v5099)
   t33 = zext<?>(v5107)
   t34 = zext<?>(v5115)
   t35 = zext<?>(v5132)
   t36 = zext<?>(v5140)
   t37 = concat(0x0, (((~(v5157) & ~(v5161)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5165)
   t39 = concat(0x0, ((v5186 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v5190)
   t41 = zext<?>(v5198)
   t42 = concat(0x0, (((~(v5215) & ~(v5219)) == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5223)
   t44 = zext<?>(v5232)
   t45 = concat(0x0, ((v5253 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5257)
   t47 = zext<?>(v5265)
   t48 = zext<?>(v5273)
   t49 = zext<?>(v5282)
   t50 = zext<?>(v5291)
   t51 = zext<?>(v5300)
   t52 = zext<?>(v5309)
   t53 = zext<?>(v5319)
   t54 = zext<?>(v5327)
   t55 = (v5374 * v3061)
   t56 = (v5382 ^ v5380)
   t57 = (v5384 * v5380)
   t58 = (v5395 >> 0x3c)
   t59 = (v5404 >> 0x20)
   t60 = (v5406 >> (zext<64>(extract<7:0>(v5397)) & 0x3f))
   t61 = (v5413 ^ v5391)
   t62 = (v5429 ^ v5427)
   t63 = (v5431 * v5427)
   t64 = (v5442 >> 0x3c)
   t65 = (v5451 >> 0x20)
   t66 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
   t67 = (v5420 * v5380)
   t68 = (v5460 ^ v5438)
   t69 = (v5471 * v5427)
   t70 = (v5467 ^ v5478)
   t71 = (v5491 ^ v5489)
   t72 = (v5493 * v5489)
   t73 = (v5504 >> 0x3c)
   t74 = (v5513 >> 0x20)
   t75 = (v5515 >> (zext<64>(extract<7:0>(v5506)) & 0x3f))
   t76 = (v5529 ^ v5482)
   t77 = (v5522 ^ v5500)
   t78 = (v5538 * v5489)
   t79 = (v5545 ^ v5478)
   t80 = (v5567 ^ v5549)
   t81 = (v5569 | v5531)
   t82 = concat(0x0, ((v5600 == 1) ? 0x1 : 0x0))
   t83 = (v5606 ^ v5604)
   t84 = (v5608 * v5604)
   t85 = (v5619 >> 0x3c)
   t86 = (v5628 >> 0x20)
   t87 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t88 = (v5637 ^ v5615)
   t89 = (v5644 * v5604)
   t90 = (v5651 ^ v5478)
   t91 = concat(0x0, ((v5670 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5676)
   t93 = (v5366 * v5677)
   t94 = (v5684 + v5580)
   t95 = (v5821 * v5677)
   t96 = (v5829 + v5751)
   t97 = (v5833 - v5763)
   t98 = (v5923 - v5914)
   t99 = (v5937 - v5914)
  t100 = (v6541 ^ v6537)
  t101 = (v6543 * v6537)
  t102 = (v6554 >> 0x3c)
  t103 = (v6563 >> 0x20)
  t104 = (v6565 >> (zext<64>(extract<7:0>(v6556)) & 0x3f))
  t105 = (v6572 ^ v6550)
  t106 = (v6587 * v6537)
  t107 = (v6600 ^ v6598)
  t108 = (v6602 * v6598)
  t109 = (v6613 >> 0x3c)
  t110 = (v6622 >> 0x20)
  t111 = (v6624 >> (zext<64>(extract<7:0>(v6615)) & 0x3f))
  t112 = (v6631 ^ v6609)
  t113 = (v6638 * v6598)
  t114 = (v6594 ^ v6645)
  t115 = (v6694 ^ v6687)
  t116 = concat(0x0, ((v6708 == 0) ? 0x1 : 0x0))
  t117 = (v6725 ^ v6723)
  t118 = (v6727 * v6723)
  t119 = (v6738 >> 0x3c)
  t120 = (v6747 >> 0x20)
  t121 = (v6749 >> (zext<64>(extract<7:0>(v6740)) & 0x3f))
  t122 = (v6756 ^ v6734)
  t123 = (v6763 * v6723)
  t124 = (v6770 ^ v6645)
  t125 = (v6781 ^ v6774)
  t126 = concat(0x0, ((v6795 == 0) ? 0x1 : 0x0))
  t127 = (v6790 | v6703)
  t128 = concat(extract<63:8>(v6703), ((v6815 == 1) ? 0x1 : 0x0))
  t129 = (v6821 ^ v6819)
  t130 = (v6823 * v6819)
  t131 = (v6834 >> 0x3c)
  t132 = (v6843 >> 0x20)
  t133 = (v6845 >> (zext<64>(extract<7:0>(v6836)) & 0x3f))
  t134 = (v6852 ^ v6830)
  t135 = (v6859 * v6819)
  t136 = (v6866 ^ v6645)
  t137 = concat(0x0, ((v6899 == 0) ? 0x1 : 0x0))
  t138 = concat(0x0, ((v6899 == 1) ? 0x1 : 0x0))
  t139 = (v6942 ^ v6940)
  t140 = (v6944 * v6940)
  t141 = (v6955 >> 0x3c)
  t142 = (v6964 >> 0x20)
  t143 = (v6966 >> (zext<64>(extract<7:0>(v6957)) & 0x3f))
  t144 = (v6973 ^ v6951)
  t145 = (v6980 * v6940)
  t146 = (v6987 ^ v6645)
  t147 = (v7011 - v7009)
  t148 = (v7021 + v7013)
  t149 = (v5376 ^ v7072)
  t150 = (v7074 * v7072)
  t151 = (v7085 >> 0x3c)
  t152 = (v7094 >> 0x20)
  t153 = (v7096 >> (zext<64>(extract<7:0>(v7087)) & 0x3f))
  t154 = (v7103 ^ v7081)
  t155 = (v7110 * v7072)
  t156 = (v7117 ^ v5478)
  t157 = (v7183 - v7175)
  t158 = (v7193 + v7185)
  t159 = -(v7712)
  t160 = (v7759 - v7751)
  t161 = (v7775 - v7751)
  t162 = (v7802 + v7794)
  t163 = (v7844 - v7792)
  t164 = (v7911 + v7903)
  t165 = zext<?>(v7953)
  t166 = zext<?>(v7956)
  t167 = zext<?>(v7964)
  t168 = zext<?>(v7975)
  t169 = zext<?>(v7980)
  t170 = zext<?>(v7988)
  t171 = zext<?>(v7997)
  t172 = zext<?>(v8000)
  t173 = zext<?>(v8009)
  t174 = (v8017 >> 0x16)
  t175 = (v8026 >> 0x15)
  t176 = zext<?>(v8035)
  t177 = concat(0x0, ((v8052 == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((~(v8069) & ~(v8073)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v8094)
  t180 = zext<?>(v8105)
  t181 = zext<?>(v8110)
  t182 = zext<?>(v8118)
  t183 = zext<?>(v8127)
  t184 = zext<?>(v8136)
  t185 = (v8128 << 0x16)
  t186 = (v8010 | v8144)
  t187 = (v8158 >> 0x2c)
  t188 = (v7951 >> 0x2b)
  t189 = zext<?>(v8174)
  t190 = concat(0x0, ((v8191 == 1) ? 0x1 : 0x0))
  t191 = concat(0x0, ((v8211 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v8215)
  t193 = zext<?>(v8223)
  t194 = concat(0x0, (((~(v8240) & ~(v8244)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v8248)
  t196 = zext<?>(v8257)
  t197 = concat(0x0, ((v8278 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v8282)
  t199 = zext<?>(v8290)
  t200 = zext<?>(v8298)
  t201 = zext<?>(v8307)
  t202 = zext<?>(v8316)
  t203 = zext<?>(v8325)
  t204 = (v8326 << 0x2c)
  t205 = (v8151 & v8341)
  t206 = (v8343 | v8334)
  t207 = -(v8494)
  t208 = (v8549 - v8530)
  t209 = (v8559 + v8551)
  t210 = (v8631 * v8633)
  t211 = (v8673 - v8658)
  t212 = (v8781 * v8494)
  t213 = zext<?>(v8822)
  t214 = zext<?>(v8830)
  t215 = zext<?>(v8857)
  t216 = zext<?>(v8865)
  t217 = zext<?>(v8903)
  t218 = zext<?>(v8911)
  t219 = zext<?>(v8919)
  t220 = (v8924 * v8920)
  t221 = (v8948 - v8494)
  t222 = (v8964 * v8494)
  t223 = (v9012 - v9014)
  t224 = (v9024 + v9014)
  t225 = (v8650 - v9049)
  t226 = zext<?>(v9132)
  t227 = concat(extract<63:8>(v9133), (((v6899 == 0) ? 0x1 : 0x0) | ((v6795 == 0) ? 0x1 : 0x0)))
  t228 = (v9130 | v9144)
  t229 = (v9146 | v9135)
  t230 = (v9153 | v9160)
  t231 = concat(0x0, (((v6708 == 0) ? 0x1 : 0x0) | 0x1))
  t232 = concat(0x0, ((((v6708 == 0) ? 0x1 : 0x0) | 0x1) | (((v6899 == 0) ? 0x1 : 0x0) | ((v6795 == 0) ? 0x1 : 0x0))))
  t233 = concat(0x0, (((((v6708 == 0) ? 0x1 : 0x0) | 0x1) | (((v6899 == 0) ? 0x1 : 0x0) | ((v6795 == 0) ? 0x1 : 0x0))) & 0x63))
  t234 = zext<?>(v9277)
  t235 = (v9278 * v9122)
  t236 = (v9110 + v9280)
  t237 = (v9292 - v9284)
  t238 = (v8877 - v9284)
  t239 = (v9324 + v9316)
  t240 = (v9280 + v3612)
  t241 = (v9384 * v9377)
  t242 = (v9390 + v9386)
  t243 = (v9452 - v9444)
  t244 = (v9462 + v9454)
  t245 = zext<?>(v9849)
  t246 = (v9854 ^ v9852)
  t247 = (v9858 * v9852)
  t248 = (v9869 >> 0x3c)
  t249 = (v9878 >> 0x20)
  t250 = (v9880 >> (zext<64>(extract<7:0>(v9871)) & 0x3f))
  t251 = (v9887 ^ v9865)
  t252 = (v9905 ^ v9903)
  t253 = (v9909 * v9903)
  t254 = (v9920 >> 0x3c)
  t255 = (v9929 >> 0x20)
  t256 = (v9931 >> (zext<64>(extract<7:0>(v9922)) & 0x3f))
  t257 = (v9901 * v9852)
  t258 = (v9938 ^ v9916)
  t259 = (v9949 * v9903)
  t260 = (v9988 ^ v9945)
  t261 = (v10001 ^ v9992)
  t262 = concat(0x0, ((v10015 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v10030)
  t264 = (v10055 ^ v10040)
  t265 = (v10057 * v10040)
  t266 = (v10068 >> 0x3c)
  t267 = (v10077 >> 0x20)
  t268 = (v10079 >> (zext<64>(extract<7:0>(v10070)) & 0x3f))
  t269 = (v10086 ^ v10064)
  t270 = (v10093 * v10040)
  t271 = (v10100 ^ v9999)
  t272 = (v10124 ^ v10104)
  t273 = concat(0x0, ((v10138 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v10153)
  t275 = (v10165 ^ v10163)
  t276 = (v10167 * v10163)
  t277 = (v10178 >> 0x3c)
  t278 = (v10187 >> 0x20)
  t279 = (v10189 >> (zext<64>(extract<7:0>(v10180)) & 0x3f))
  t280 = (v10196 ^ v10174)
  t281 = (v10203 * v10163)
  t282 = zext<?>(v10216)
  t283 = (v10210 ^ v10111)
  t284 = (v10231 ^ v10224)
  t285 = concat(0x0, ((v10245 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v10293)
  t287 = (v9840 * v10294)
  t288 = (v10285 + v10312)
  t289 = (v11253 | v10010)
  t290 = (v11255 | v10240)
  t291 = concat(0x0, ((v11292 == 0) ? 0x1 : 0x0))
  t292 = (v11307 | v11262)
  t293 = (v11341 * v10881)
  t294 = (v11354 + v11348)
  t295 = (v11440 * v12030)
  t296 = (v12015 + v12037)
  t297 = (v12136 * v12041)
  t298 = (v12156 + v12164)
  t299 = (v12201 * v12041)
  t300 = (v12221 + v12231)
  t301 = (v12264 * v12229)
  t302 = (v12282 + v12290)
  t303 = (v12323 * v12229)
  t304 = (v12354 + v12375)
  t305 = (v12408 * v12362)
  t306 = (v12426 + v12434)
  t307 = (v13091 | v13058)
  t308 = (v13032 * v13098)
  t309 = (v13120 + v13116)
  t310 = (v13122 + v13144)
  t311 = (v18327 * v18351)
  t312 = (v18353 + v18343)
  t313 = (v18595 * v10881)
  t314 = (v18603 + v18597)
  t315 = (v18705 * v18749)
  t316 = (v18741 + v18751)
  t317 = zext<?>(v18902)
  t318 = zext<?>(v18910)
  t319 = zext<?>(v19135)
  t320 = zext<?>(v19148)
  t321 = zext<?>(v19157)
  t322 = (v19208 * v12229)
  t323 = (v19232 + v19216)
  t324 = (v19308 * v18749)
  t325 = (v19326 + v19334)
  t326 = (v19395 * v18749)
  t327 = (v19405 + v19413)
  t328 = concat(0x0, ((v19449 == 0) ? 0x1 : 0x0))
  t329 = (v19472 * v10881)
  t330 = (v19490 + v19474)
  t331 = (v19988 ^ v19986)
  t332 = (v19990 * v19986)
  t333 = (v20001 >> 0x3c)
  t334 = (v20010 >> 0x20)
  t335 = (v20012 >> (zext<64>(extract<7:0>(v20003)) & 0x3f))
  t336 = (v20019 ^ v19997)
  t337 = (v20026 * v19986)
  t338 = (v20033 ^ v9999)
  t339 = (v20285 - v19966)
  t340 = (v20287 - v20110)
  t341 = (v20314 + v20306)
  t342 = (v20348 + v20356)
  t343 = (v20673 + v20677)
  t344 = (v20684 - v20540)
  t345 = (v20717 - v20110)
  t346 = (v20751 + v20743)
  t347 = (v20868 - v20870)
  t348 = (v20923 + v20870)
  t349 = (v20983 + v20987)
  t350 = (v20987 * v20946)
  t351 = (v20991 + v21001)
  t352 = (v20952 + v21023)
  t353 = (v20989 - v21023)
  t354 = (v21049 - v21019)
  t355 = (v21251 * v21245)
  t356 = (v21289 - v21297)
  t357 = zext<?>(v21413)
  t358 = (v21552 * v21414)
  t359 = zext<?>(v21628)
  t360 = zext<?>(v21640)
  t361 = (v21740 * v21734)
  t362 = (v21781 - v21768)
  t363 = (v21797 + v21789)
  t364 = (v21807 - v21768)
  t365 = (v21839 - v21768)
  t366 = (v21871 + v21863)
  t367 = (v21954 - v21950)
  t368 = (v21964 + v21956)
  t369 = (v21980 + v21988)
  t370 = (v20709 - v21950)
  t371 = (v22030 + v22020)
  t372 = (v23924 * v22332)
  t373 = (v23937 ^ v23935)
  t374 = (v23939 * v23935)
  t375 = (v23950 >> 0x3c)
  t376 = (v23959 >> 0x20)
  t377 = extract<63:56>(v2048)
  t378 = extract<55:48>(v2048)
  t379 = extract<47:40>(v2048)
  t380 = extract<39:32>(v2048)
  t381 = extract<31:24>(v2048)
  t382 = extract<23:16>(v2048)
  t383 = extract<15:8>(v2048)
  t384 = extract<63:56>(v2050)
  t385 = extract<55:48>(v2050)
  t386 = extract<47:40>(v2050)
  t387 = extract<39:32>(v2050)
  t388 = extract<31:24>(v2050)
  t389 = extract<23:16>(v2050)
  t390 = extract<15:8>(v2050)
  t391 = extract<63:56>(v2054)
  t392 = extract<55:48>(v2054)
  t393 = extract<47:40>(v2054)
  t394 = extract<39:32>(v2054)
  t395 = extract<31:24>(v2054)
  t396 = extract<23:16>(v2054)
  t397 = extract<15:8>(v2054)
  t398 = extract<63:56>(v2058)
  t399 = extract<55:48>(v2058)
  t400 = extract<47:40>(v2058)
  t401 = extract<39:32>(v2058)
  t402 = extract<31:24>(v2058)
  t403 = extract<23:16>(v2058)
  t404 = extract<15:8>(v2058)
  t405 = extract<63:56>(v2056)
  t406 = extract<55:48>(v2056)
  t407 = extract<47:40>(v2056)
  t408 = extract<39:32>(v2056)
  t409 = extract<31:24>(v2056)
  t410 = extract<23:16>(v2056)
  t411 = extract<15:8>(v2056)
  t412 = extract<63:56>(v2051)
  t413 = extract<55:48>(v2051)
  t414 = extract<47:40>(v2051)
  t415 = extract<39:32>(v2051)
  t416 = extract<31:24>(v2051)
  t417 = extract<23:16>(v2051)
  t418 = extract<15:8>(v2051)
  t419 = extract<63:56>(v2053)
  t420 = extract<55:48>(v2053)
  t421 = extract<47:40>(v2053)
  t422 = extract<39:32>(v2053)
  t423 = extract<31:24>(v2053)
  t424 = extract<23:16>(v2053)
  t425 = extract<15:8>(v2053)
  t426 = extract<63:56>(v2055)
  t427 = extract<55:48>(v2055)
  t428 = extract<47:40>(v2055)
  t429 = extract<39:32>(v2055)
  t430 = extract<31:24>(v2055)
  t431 = extract<23:16>(v2055)
  t432 = extract<15:8>(v2055)
  t433 = extract<63:56>(v2057)
  t434 = extract<55:48>(v2057)
  t435 = extract<47:40>(v2057)
  t436 = extract<39:32>(v2057)
  t437 = extract<31:24>(v2057)
  t438 = extract<23:16>(v2057)
  t439 = extract<15:8>(v2057)
  t440 = extract<63:56>(v2403)
  t441 = extract<55:48>(v2403)
  t442 = extract<47:40>(v2403)
  t443 = extract<39:32>(v2403)
  t444 = extract<31:24>(v2403)
  t445 = extract<23:16>(v2403)
  t446 = extract<15:8>(v2403)
  t447 = extract<63:56>(v2059)
  t448 = extract<55:48>(v2059)
  t449 = extract<47:40>(v2059)
  t450 = extract<39:32>(v2059)
  t451 = extract<31:24>(v2059)
  t452 = extract<23:16>(v2059)
  t453 = extract<15:8>(v2059)
  t454 = extract<63:56>(v2049)
  t455 = extract<55:48>(v2049)
  t456 = extract<47:40>(v2049)
  t457 = extract<39:32>(v2049)
  t458 = extract<31:24>(v2049)
  t459 = extract<23:16>(v2049)
  t460 = extract<15:8>(v2049)
  t461 = extract<63:56>(v2999)
  t462 = extract<55:48>(v2999)
  t463 = extract<47:40>(v2999)
  t464 = extract<39:32>(v2999)
  t465 = extract<31:24>(v2999)
  t466 = extract<23:16>(v2999)
  t467 = extract<15:8>(v2999)
  t468 = extract<63:56>(v3029)
  t469 = extract<55:48>(v3029)
  t470 = extract<47:40>(v3029)
  t471 = extract<39:32>(v3029)
  t472 = extract<31:24>(v3029)
  t473 = extract<23:16>(v3029)
  t474 = extract<15:8>(v3029)
  t475 = extract<63:56>(v3061)
  t476 = extract<55:48>(v3061)
  t477 = extract<47:40>(v3061)
  t478 = extract<39:32>(v3061)
  t479 = extract<31:24>(v3061)
  t480 = extract<23:16>(v3061)
  t481 = extract<15:8>(v3061)
  t482 = extract<63:56>(v3074)
  t483 = extract<55:48>(v3074)
  t484 = extract<47:40>(v3074)
  t485 = extract<39:32>(v3074)
  t486 = extract<31:24>(v3074)
  t487 = extract<23:16>(v3074)
  t488 = extract<15:8>(v3074)
  t489 = extract<63:56>(v3087)
  t490 = extract<55:48>(v3087)
  t491 = extract<47:40>(v3087)
  t492 = extract<39:32>(v3087)
  t493 = extract<31:24>(v3087)
  t494 = extract<23:16>(v3087)
  t495 = extract<15:8>(v3087)
  t496 = extract<63:56>(v3100)
  t497 = extract<55:48>(v3100)
  t498 = extract<47:40>(v3100)
  t499 = extract<39:32>(v3100)
  t500 = extract<31:24>(v3100)
  t501 = extract<23:16>(v3100)
  t502 = extract<15:8>(v3100)
  t503 = extract<63:56>(v3126)
  t504 = extract<55:48>(v3126)
  t505 = extract<47:40>(v3126)
  t506 = extract<39:32>(v3126)
  t507 = extract<31:24>(v3126)
  t508 = extract<23:16>(v3126)
  t509 = extract<15:8>(v3126)
  t510 = extract<63:56>(v3152)
  t511 = extract<55:48>(v3152)
  t512 = extract<47:40>(v3152)
  t513 = extract<39:32>(v3152)
  t514 = extract<31:24>(v3152)
  t515 = extract<23:16>(v3152)
  t516 = extract<15:8>(v3152)
  t517 = (v4600 - v4589)
  t518 = (extract<31:0>(v4616) + zext<?>(v4625))
  t519 = (v4843 - v4589)
  t520 = (extract<31:0>(v4616) + zext<?>(v4859))
  t521 = (extract<31:0>(v3152) * 0x738bb1c5)
  t522 = (0xc2a99942 & v4897)
  t523 = extract<31:0>((v4818 + v4898))
  t524 = (v4912 - v4904)
  t525 = (v4919 - v4904)
  t526 = (v4912 & 0x7ff)
  t527 = (v4928 & 0x7ff)
  t528 = extract<63:56>(v4915)
  t529 = extract<55:48>(v4915)
  t530 = extract<47:40>(v4915)
  t531 = extract<39:32>(v4915)
  t532 = extract<31:24>(v4897)
  t533 = extract<23:16>(v4897)
  t534 = extract<15:8>(v4897)
  t535 = (v4897 >> 0xb)
  t536 = (0x185533 + v5001)
  t537 = (v4904 >> 0xa)
  t538 = (0x142 - extract<15:0>(v4952))
  t539 = (extract<15:0>(v4960) - extract<15:0>(v4952))
  t540 = (v5009 + extract<31:0>(v5043))
  t541 = (v5062 & 0x7ff)
  t542 = (v5062 - v5020)
  t543 = (v5081 - extract<31:0>(v5060))
  t544 = (0x7ff & v5090)
  t545 = (v5090 << 0xb)
  t546 = (v5107 | v4960)
  t547 = (v4897 >> 0x16)
  t548 = (v4904 >> 0x15)
  t549 = (0x533 - extract<15:0>(v5073))
  t550 = (v5001 + extract<31:0>(v5043))
  t551 = (v5165 & 0x7ff)
  t552 = (extract<31:0>(v5188) & extract<31:0>(v5043))
  t553 = (v5190 | extract<31:0>(v5163))
  t554 = (extract<15:0>(v5099) - extract<15:0>(v5073))
  t555 = (v5020 + extract<31:0>(v5060))
  t556 = -(v5223)
  t557 = (v5232 & 0x7ff)
  t558 = (extract<31:0>(v5255) & extract<31:0>(v5060))
  t559 = (v5257 | extract<31:0>(v5221))
  t560 = (v5265 + v5140)
  t561 = (v5132 + 0x30a)
  t562 = (v5282 + v5198)
  t563 = (v5291 - v5273)
  t564 = (v5300 << 0x16)
  t565 = (v5115 & 0x3fffff)
  t566 = (v5319 | v5309)
  t567 = extract<63:56>(v5478)
  t568 = extract<55:48>(v5478)
  t569 = extract<47:40>(v5478)
  t570 = extract<39:32>(v5478)
  t571 = extract<31:24>(v5478)
  t572 = extract<23:16>(v5478)
  t573 = extract<15:8>(v5478)
  t574 = (v5655 - v5662)
  t575 = (extract<31:0>(v5674) & extract<31:0>(v5602))
  t576 = extract<63:56>(v5677)
  t577 = extract<55:48>(v5677)
  t578 = extract<47:40>(v5677)
  t579 = extract<39:32>(v5677)
  t580 = extract<31:24>(v5676)
  t581 = extract<23:16>(v5676)
  t582 = extract<15:8>(v5676)
  t583 = extract<63:56>(v5699)
  t584 = extract<55:48>(v5699)
  t585 = extract<47:40>(v5699)
  t586 = extract<39:32>(v5699)
  t587 = extract<31:24>(v5699)
  t588 = extract<23:16>(v5699)
  t589 = extract<15:8>(v5699)
  t590 = extract<31:24>(v5327)
  t591 = extract<23:16>(v5327)
  t592 = extract<15:8>(v5327)
  t593 = (v6877 - v6884)
  t594 = extract<63:56>(v6991)
  t595 = extract<55:48>(v6991)
  t596 = extract<47:40>(v6991)
  t597 = extract<39:32>(v6991)
  t598 = extract<31:24>(v6991)
  t599 = extract<23:16>(v6991)
  t600 = extract<15:8>(v6991)
  t601 = extract<63:56>(v7121)
  t602 = extract<55:48>(v7121)
  t603 = extract<47:40>(v7121)
  t604 = extract<39:32>(v7121)
  t605 = extract<31:24>(v7121)
  t606 = extract<23:16>(v7121)
  t607 = extract<15:8>(v7121)
  t608 = extract<31:0>(v7951)
  t609 = (v7953 & 0x1d1779)
  t610 = (v7956 + v7956)
  t611 = extract<31:0>((v7951 + v7973))
  t612 = (v7975 & 0x3fffff)
  t613 = -(v7964)
  t614 = extract<31:0>((v7951 + v7989))
  t615 = (v7997 + 0x3d1779)
  t616 = (v8000 & 0x3fffff)
  t617 = (extract<31:0>(v8028) & 0x328311)
  t618 = (v7980 - 0x3d1779)
  t619 = (v8009 - v7980)
  t620 = (extract<31:0>(v8019) + extract<31:0>(v8058))
  t621 = extract<31:0>((v8095 + v8103))
  t622 = (v8105 & 0x3fffff)
  t623 = (v8105 - v8035)
  t624 = (v8118 - extract<31:0>(v8075))
  t625 = (0x3fffff & v8127)
  t626 = (extract<31:0>(v8167) & 0x58c8d)
  t627 = (v8110 - 0x394188)
  t628 = (v8094 & 0x3fffff)
  t629 = (extract<31:0>(v8213) & extract<31:0>(v8058))
  t630 = (v8215 | extract<31:0>(v8197))
  t631 = (v8136 - v8110)
  t632 = (v8035 + extract<31:0>(v8075))
  t633 = -(v8248)
  t634 = (v8257 & 0x3fffff)
  t635 = (extract<31:0>(v8280) & extract<31:0>(v8075))
  t636 = (v8282 | extract<31:0>(v8246))
  t637 = (v8290 + v8174)
  t638 = (v8223 + extract<31:0>(v8160))
  t639 = (v8307 - v8298)
  t640 = (v8316 + 0x2c646)
  t641 = extract<63:56>(v8350)
  t642 = extract<55:48>(v8350)
  t643 = extract<47:40>(v8350)
  t644 = extract<39:32>(v8350)
  t645 = extract<31:24>(v8350)
  t646 = extract<23:16>(v8350)
  t647 = extract<15:8>(v8350)
  t648 = extract<63:56>(v7943)
  t649 = extract<55:48>(v7943)
  t650 = extract<47:40>(v7943)
  t651 = extract<39:32>(v7943)
  t652 = extract<31:24>(v7943)
  t653 = extract<23:16>(v7943)
  t654 = extract<15:8>(v7943)
  t655 = extract<63:56>(v8658)
  t656 = extract<55:48>(v8658)
  t657 = extract<47:40>(v8658)
  t658 = extract<39:32>(v8658)
  t659 = extract<31:24>(v8658)
  t660 = extract<23:16>(v8658)
  t661 = extract<15:8>(v8658)
  t662 = (v4897 << 0x19)
  t663 = (v8822 ^ v4897)
  t664 = (v8830 >> 0x15)
  t665 = (v8857 ^ v8830)
  t666 = (v8865 << 0x11)
  t667 = (v8903 ^ v8865)
  t668 = extract<63:56>(v9028)
  t669 = extract<55:48>(v9028)
  t670 = extract<47:40>(v9028)
  t671 = extract<39:32>(v9028)
  t672 = extract<31:24>(v9028)
  t673 = extract<23:16>(v9028)
  t674 = extract<15:8>(v9028)
  t675 = extract<63:56>(v9089)
  t676 = extract<55:48>(v9089)
  t677 = extract<47:40>(v9089)
  t678 = extract<39:32>(v9089)
  t679 = extract<31:24>(v9089)
  t680 = extract<23:16>(v9089)
  t681 = extract<15:8>(v9089)
  t682 = extract<31:0>(v9130)
  t683 = (((((v6708 == 0) ? 0x1 : 0x0) | 0x1) | (((v6899 == 0) ? 0x1 : 0x0) | ((v6795 == 0) ? 0x1 : 0x0))) & 0x63)
  t684 = zext<?>(v9276)
  t685 = extract<63:56>(v9356)
  t686 = extract<55:48>(v9356)
  t687 = extract<47:40>(v9356)
  t688 = extract<39:32>(v9356)
  t689 = extract<31:24>(v9356)
  t690 = extract<23:16>(v9356)
  t691 = extract<15:8>(v9356)
  t692 = extract<63:56>(v9423)
  t693 = extract<55:48>(v9423)
  t694 = extract<47:40>(v9423)
  t695 = extract<39:32>(v9423)
  t696 = extract<31:24>(v9423)
  t697 = extract<23:16>(v9423)
  t698 = extract<15:8>(v9423)
  t699 = extract<63:56>(v9681)
  t700 = extract<55:48>(v9681)
  t701 = extract<47:40>(v9681)
  t702 = extract<39:32>(v9681)
  t703 = extract<31:24>(v9681)
  t704 = extract<23:16>(v9681)
  t705 = extract<15:8>(v9681)
  t706 = extract<63:56>(v9710)
  t707 = extract<55:48>(v9710)
  t708 = extract<47:40>(v9710)
  t709 = extract<39:32>(v9710)
  t710 = extract<31:24>(v9710)
  t711 = extract<23:16>(v9710)
  t712 = extract<15:8>(v9710)
  t713 = extract<7:0>(v9710)
  t714 = zext<?>(v9848)
  t715 = extract<63:56>(v10010)
  t716 = extract<55:48>(v10010)
  t717 = extract<47:40>(v10010)
  t718 = extract<39:32>(v10010)
  t719 = extract<31:24>(v10010)
  t720 = extract<23:16>(v10010)
  t721 = extract<15:8>(v10010)
  t722 = extract<31:0>(v10028)
  t723 = ((v10015 == 1) ? 0x1 : 0x0)
  t724 = extract<63:56>(v9907)
  t725 = extract<55:48>(v9907)
  t726 = extract<47:40>(v9907)
  t727 = extract<39:32>(v9907)
  t728 = extract<31:24>(v9849)
  t729 = extract<23:16>(v9849)
  t730 = extract<15:8>(v9849)
  t731 = extract<63:56>(v9999)
  t732 = extract<55:48>(v9999)
  t733 = extract<47:40>(v9999)
  t734 = extract<39:32>(v9999)
  t735 = extract<31:24>(v9999)
  t736 = extract<23:16>(v9999)
  t737 = extract<15:8>(v9999)
  t738 = extract<63:56>(v10133)
  t739 = extract<55:48>(v10133)
  t740 = extract<47:40>(v10133)
  t741 = extract<39:32>(v10133)
  t742 = extract<31:24>(v10133)
  t743 = extract<23:16>(v10133)
  t744 = extract<15:8>(v10133)
  t745 = extract<31:0>(v10151)
  t746 = (v10153 & v10030)
  t747 = extract<63:56>(v10240)
  t748 = extract<55:48>(v10240)
  t749 = extract<47:40>(v10240)
  t750 = extract<39:32>(v10240)
  t751 = extract<31:24>(v10240)
  t752 = extract<23:16>(v10240)
  t753 = extract<15:8>(v10240)
  t754 = (v10216 & extract<31:0>(v10260))
  t755 = extract<63:56>(v10294)
  t756 = extract<55:48>(v10294)
  t757 = extract<47:40>(v10294)
  t758 = extract<39:32>(v10294)
  t759 = extract<31:24>(v10293)
  t760 = extract<23:16>(v10293)
  t761 = extract<15:8>(v10293)
  t762 = extract<63:56>(v10368)
  t763 = extract<55:48>(v10368)
  t764 = extract<47:40>(v10368)
  t765 = extract<39:32>(v10368)
  t766 = extract<31:24>(v10368)
  t767 = extract<23:16>(v10368)
  t768 = extract<15:8>(v10368)
  t769 = extract<63:56>(v10381)
  t770 = extract<55:48>(v10381)
  t771 = extract<47:40>(v10381)
  t772 = extract<39:32>(v10381)
  t773 = extract<31:24>(v10381)
  t774 = extract<23:16>(v10381)
  t775 = extract<15:8>(v10381)
  t776 = extract<63:56>(v10407)
  t777 = extract<55:48>(v10407)
  t778 = extract<47:40>(v10407)
  t779 = extract<39:32>(v10407)
  t780 = extract<31:24>(v10407)
  t781 = extract<23:16>(v10407)
  t782 = extract<15:8>(v10407)
  t783 = extract<63:56>(v10420)
  t784 = extract<55:48>(v10420)
  t785 = extract<47:40>(v10420)
  t786 = extract<39:32>(v10420)
  t787 = extract<31:24>(v10420)
  t788 = extract<23:16>(v10420)
  t789 = extract<15:8>(v10420)
  t790 = extract<63:56>(v10459)
  t791 = extract<55:48>(v10459)
  t792 = extract<47:40>(v10459)
  t793 = extract<39:32>(v10459)
  t794 = extract<31:24>(v10459)
  t795 = extract<23:16>(v10459)
  t796 = extract<15:8>(v10459)
  t797 = extract<63:56>(v11287)
  t798 = extract<55:48>(v11287)
  t799 = extract<47:40>(v11287)
  t800 = extract<39:32>(v11287)
  t801 = extract<31:24>(v11287)
  t802 = extract<23:16>(v11287)
  t803 = extract<15:8>(v11287)
  t804 = extract<63:56>(v13098)
  t805 = extract<55:48>(v13098)
  t806 = extract<47:40>(v13098)
  t807 = extract<39:32>(v13098)
  t808 = extract<31:24>(v13098)
  t809 = extract<23:16>(v13098)
  t810 = extract<15:8>(v13098)
  t811 = (extract<31:0>(v18900) & extract<31:0>(v10028))
  t812 = (v18902 & extract<31:0>(v10151))
  t813 = (0x8015448 * v18910)
  t814 = (0x89c63786 + v19135)
  t815 = (v19148 + 0xe86954ce)
  t816 = extract<63:56>(v19417)
  t817 = extract<55:48>(v19417)
  t818 = extract<47:40>(v19417)
  t819 = extract<39:32>(v19417)
  t820 = extract<31:24>(v19417)
  t821 = extract<23:16>(v19417)
  t822 = extract<15:8>(v19417)
  t823 = extract<63:56>(v20287)
  t824 = extract<55:48>(v20287)
  t825 = extract<47:40>(v20287)
  t826 = extract<39:32>(v20287)
  t827 = extract<31:24>(v20287)
  t828 = extract<23:16>(v20287)
  t829 = extract<15:8>(v20287)
  t830 = extract<63:56>(v20927)
  t831 = extract<55:48>(v20927)
  t832 = extract<47:40>(v20927)
  t833 = extract<39:32>(v20927)
  t834 = extract<31:24>(v20927)
  t835 = extract<23:16>(v20927)
  t836 = extract<15:8>(v20927)
  t837 = extract<31:0>(v19417)
  t838 = extract<63:56>(v21431)
  t839 = extract<55:48>(v21431)
  t840 = extract<47:40>(v21431)
  t841 = extract<39:32>(v21431)
  t842 = extract<31:24>(v21431)
  t843 = extract<23:16>(v21431)
  t844 = extract<15:8>(v21431)
  t845 = extract<63:56>(v21143)
  t846 = extract<55:48>(v21143)
  t847 = extract<47:40>(v21143)
  t848 = extract<39:32>(v21143)
  t849 = extract<31:24>(v21143)
  t850 = extract<23:16>(v21143)
  t851 = extract<15:8>(v21143)
  t852 = extract<63:56>(v21350)
  t853 = extract<55:48>(v21350)
  t854 = extract<47:40>(v21350)
  t855 = extract<39:32>(v21350)
  t856 = extract<31:24>(v21350)
  t857 = extract<23:16>(v21350)
  t858 = extract<15:8>(v21350)
  t859 = (extract<31:0>(v21638) & extract<31:0>(v10151))
  t860 = extract<63:56>(v21919)
  t861 = extract<55:48>(v21919)
  t862 = extract<47:40>(v21919)
  t863 = extract<39:32>(v21919)
  t864 = extract<31:24>(v21919)
  t865 = extract<23:16>(v21919)
  t866 = extract<15:8>(v21919)
  t867 = extract<63:56>(v22279)
  t868 = extract<55:48>(v22279)
  t869 = extract<47:40>(v22279)
  t870 = extract<39:32>(v22279)
  t871 = extract<31:24>(v22279)
  t872 = extract<23:16>(v22279)
  t873 = extract<15:8>(v22279)
  t874 = extract<63:56>(v22319)
  t875 = extract<55:48>(v22319)
  t876 = extract<47:40>(v22319)
  t877 = extract<39:32>(v22319)
  t878 = extract<31:24>(v22319)
  t879 = extract<23:16>(v22319)
  t880 = extract<15:8>(v22319)
  t881 = extract<63:56>(v22332)
  t882 = extract<55:48>(v22332)
  t883 = extract<47:40>(v22332)
  t884 = extract<39:32>(v22332)
  t885 = extract<31:24>(v22332)
  t886 = extract<23:16>(v22332)
  t887 = extract<15:8>(v22332)
  t888 = extract<63:56>(v22536)
  t889 = extract<55:48>(v22536)
  t890 = extract<47:40>(v22536)
  t891 = extract<39:32>(v22536)
  t892 = extract<31:24>(v22536)
  t893 = extract<23:16>(v22536)
  t894 = extract<15:8>(v22536)
  t895 = extract<63:56>(v22574)
  t896 = extract<55:48>(v22574)
  t897 = extract<47:40>(v22574)
  t898 = extract<39:32>(v22574)
  t899 = extract<31:24>(v22574)
  t900 = extract<23:16>(v22574)
  t901 = extract<15:8>(v22574)
  t902 = extract<63:56>(v22613)
  t903 = extract<55:48>(v22613)
  t904 = extract<47:40>(v22613)
  t905 = extract<39:32>(v22613)
  t906 = extract<31:24>(v22613)
  t907 = extract<23:16>(v22613)
  t908 = extract<15:8>(v22613)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429c78aa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140961751: mov rbp, rsp
    rbp = v2770;

    // 0x14096175b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140961775: mov r15, rcx
    r15 = v2811;

    // 0x14096178a: mov rdi, rcx
    rdi = v2832;

    // 0x1409617aa: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1409617bf: or rdi, rcx
    rdi = v2834;

    // 0x1409617cc: mov rsi, rcx
    rsi = v2897;

    // 0x1409617df: imul rdx, rdi
    rdx = v2917;

    // 0x14096180b: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14096182d: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x140961835: add r8, rsi
    r8 = t1;

    // 0x140961843: add rsi, qword ptr [r12 + 0x150]
    rsi = t2;

    // 0x14096184f: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14096185a: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140961863: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14096186f: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14096187e: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14096188d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14096189c: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1409618b7: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1409618e2: mov rsi, rcx
    rsi = v2897;

    // 0x1409618f5: imul r8, rdi
    r8 = v3207;

    // 0x14096191b: mov rsi, rcx
    rsi = v2897;

    // 0x14096192e: imul r8, rdi
    r8 = v3277;

    // 0x140961954: mov rsi, rcx
    rsi = v2897;

    // 0x140961967: imul r8, rdi
    r8 = v3347;

    // 0x14096198d: mov rsi, rcx
    rsi = v2897;

    // 0x1409619a0: imul r8, rdi
    r8 = v3417;

    // 0x1409619c6: mov rdx, rcx
    rdx = v2897;

    // 0x1409619d9: imul r8, rdi
    r8 = v3487;

    // 0x140961a0d: mov r8, rcx
    r8 = v2897;

    // 0x140961a20: imul r10, rdi
    r10 = v3562;

    // 0x140961a59: mov r14, r10
    r14 = v3612;

    // 0x140961a70: mov r8, rcx
    r8 = v2897;

    // 0x140961a83: imul r10, rdi
    r10 = v3667;

    // 0x140961ab8: mov rbx, r9
    rbx = v2792;

    // 0x140961abb: mov r8, rcx
    r8 = v2897;

    // 0x140961ace: imul r10, rdi
    r10 = v3742;

    // 0x140961ad2: mov r9, r11
    r9 = v2877;

    // 0x140961ae8: mov r10, rcx
    r10 = v2897;

    // 0x140961afb: imul r11, rdi
    r11 = v3793;

    // 0x140961b57: sub rcx, rsi
    rcx = v3934;

    // 0x140961b6a: add rdx, rsi
    rdx = v3960;

    // 0x140961b72: add rdx, rax
    rdx = v3968;

    // 0x140961b82: mov r14, rbx
    r14 = v3728;

    // 0x140961b85: mov rcx, r13
    rcx = v2973;

    // 0x140961b88: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3113;

    // 0x140961b8f: sub rcx, r9
    rcx = v3999;

    // 0x140961bac: mov rsi, r9
    rsi = v4001;

    // 0x140961baf: xor rsi, r8
    rsi = v4029;

    // 0x140961bb6: mov rcx, rsi
    rcx = v4040;

    // 0x140961bbd: mov rax, rsi
    rax = v4040;

    // 0x140961bd4: mov rsi, r9
    rsi = v4001;

    // 0x140961bd7: mov r11, r9
    r11 = v4001;

    // 0x140961bda: xor r11, r10
    r11 = v4076;

    // 0x140961be1: mov rcx, r11
    rcx = v4089;

    // 0x140961be8: mov r9, r11
    r9 = v4089;

    // 0x140961c0a: mov r10, rsi
    r10 = v4078;

    // 0x140961c0d: mov rbx, rsi
    rbx = v4078;

    // 0x140961c10: xor r10, r8
    r10 = v4140;

    // 0x140961c17: mov rcx, r10
    rcx = v4153;

    // 0x140961c1e: mov r11, r10
    r11 = v4153;

    // 0x140961c50: mov rsi, rax
    rsi = v4222;

    // 0x140961c57: add rdi, rbx
    rdi = v4144;

    // 0x140961c67: mov r12, r14
    r12 = v3997;

    // 0x140961c83: or rsi, rcx
    rsi = v4184;

    // 0x140961c9a: xor rbx, r11
    rbx = v4301;

    // 0x140961ca1: mov rcx, rbx
    rcx = v4310;

    // 0x140961ca8: mov r15, rbx
    r15 = v4310;

    // 0x140961cf0: imul rax, rcx
    rax = v4412;

    // 0x140961cfb: mov rcx, rbx
    rcx = v4418;

    // 0x140961cfe: mov r15, r13
    r15 = v2973;

    // 0x140961d0a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2813;

    // 0x140961d1c: mov r9, r12
    r9 = v4252;

    // 0x140961d22: mov rdi, qword ptr [rbp - 8]
    rdi = v3754;

    // 0x140961d32: sub rdx, r10
    rdx = v4491;

    // 0x140961d4f: add r8, r10
    r8 = v4536;

    // 0x140961d52: mov r12, qword ptr [rbp - 0x10]
    r12 = v2864;

    // 0x140961d5a: add r8, r11
    r8 = v4544;

    // 0x140961d79: imul r13, qword ptr [rbp - 0x20]
    r13 = t3;

    // 0x140961d88: and r8, r13
    r8 = t4;

    // 0x140961d8b: lea r11, [rax + r13]
    r11 = v4583;

    // 0x140961d99: and r11, rdx
    r11 = t5;

    // 0x140961da0: mov r10, r13
    r10 = v4583;

    // 0x140961da3: shr r10, 0x23
    r10 = t6;

    // 0x140961daa: adc eax, r10d
    rax = t7;

    // 0x140961dad: shl rax, 0x23
    rax = t8;

    // 0x140961db1: sub r11, rbx
    r11 = t9;

    // 0x140961db4: add r11, rax
    r11 = t10;

    // 0x140961deb: imul r14, qword ptr [rbp - 0x60]
    r14 = v4693;

    // 0x140961dfd: sub rcx, rbx
    rcx = v4750;

    // 0x140961e13: add rax, rbx
    rax = v4784;

    // 0x140961e1a: add rax, rdi
    rax = v4792;

    // 0x140961e3e: add r13, rax
    r13 = v4583;

    // 0x140961e41: and r13, rdx
    r13 = t11;

    // 0x140961e4b: adc eax, r10d
    rax = t12;

    // 0x140961e4e: shl rax, 0x23
    rax = t13;

    // 0x140961e52: sub r13, rcx
    r13 = t14;

    // 0x140961e55: add r13, rax
    r13 = t15;

    // 0x140961e58: imul eax, dword ptr [rbp - 0xd0], 0x738bb1c5
    rax = t16;

    // 0x140961e64: and edx, eax
    rdx = t17;

    // 0x140961e66: lea r11d, [rsi + rax]
    r11 = t18;

    // 0x140961e6a: mov rcx, rax
    rcx = v4898;

    // 0x140961e6d: mov r15d, r11d
    r15 = t18;

    // 0x140961e70: sub r11d, edx
    r11 = t19;

    // 0x140961e73: sub r11d, edx
    r11 = t20;

    // 0x140961e85: and r15d, edi
    r15 = t21;

    // 0x140961e88: and r11d, edi
    r11 = t22;

    // 0x140961e97: mov r14d, ecx
    r14 = t16;

    // 0x140961e9a: mov rax, rcx
    rax = v4915;

    // 0x140961ea4: shr r14d, 0xb
    r14 = t23;

    // 0x140961ea8: add r12d, r14d
    r12 = t24;

    // 0x140961eab: mov r8d, edx
    r8 = t17;

    // 0x140961eae: shr r8d, 0xa
    r8 = t25;

    // 0x140961eb8: seta cl
    rcx = t26;

    // 0x140961ec2: seta r10b
    r10 = t27;

    // 0x140961ec6: add r12d, ecx
    r12 = t28;

    // 0x140961ec9: mov r15d, r12d
    r15 = t28;

    // 0x140961ecc: and r15d, edi
    r15 = t29;

    // 0x140961ecf: sub r12d, r8d
    r12 = t30;

    // 0x140961ed2: sub r12d, r10d
    r12 = t31;

    // 0x140961ed5: and edi, r12d
    rdi = t32;

    // 0x140961ed8: shl r12d, 0xb
    r12 = t33;

    // 0x140961edc: or r12d, r11d
    r12 = t34;

    // 0x140961ee2: mov r11d, eax
    r11 = t16;

    // 0x140961ee5: shr r11d, 0x16
    r11 = t35;

    // 0x140961ee9: shr edx, 0x15
    rdx = t36;

    // 0x140961ef2: seta al
    rax = t37;

    // 0x140961ef5: add r14d, ecx
    r14 = t38;

    // 0x140961f01: sete bl
    rbx = t39;

    // 0x140961f04: and ebx, ecx
    rbx = t40;

    // 0x140961f06: or ebx, eax
    rbx = t41;

    // 0x140961f0e: seta al
    rax = t42;

    // 0x140961f11: add r8d, r10d
    r8 = t43;

    // 0x140961f14: neg r8d
    r8 = t44;

    // 0x140961f20: sete cl
    rcx = t45;

    // 0x140961f23: and ecx, r10d
    rcx = t46;

    // 0x140961f26: or ecx, eax
    rcx = t47;

    // 0x140961f28: add ecx, edx
    rcx = t48;

    // 0x140961f2a: add r11d, esi
    r11 = t49;

    // 0x140961f2d: add r11d, ebx
    r11 = t50;

    // 0x140961f30: sub r11d, ecx
    r11 = t51;

    // 0x140961f33: shl r11d, 0x16
    r11 = t52;

    // 0x140961f3c: and r12d, eax
    r12 = t53;

    // 0x140961f3f: or r12d, r11d
    r12 = t54;

    // 0x140961f50: mov rdx, qword ptr [rbp - 8]
    rdx = v3754;

    // 0x140961f78: imul r8, qword ptr [rbp - 0x20]
    r8 = t55;

    // 0x140961f87: mov rsi, r8
    rsi = v5376;

    // 0x140961f8a: xor rsi, rax
    rsi = t56;

    // 0x140961f8d: imul rsi, rax
    rsi = t57;

    // 0x140961f91: mov rcx, rsi
    rcx = v5391;

    // 0x140961f94: shr rcx, 0x3c
    rcx = t58;

    // 0x140961f98: mov r11, rsi
    r11 = v5391;

    // 0x140961f9b: shr r11, 0x20
    r11 = t59;

    // 0x140961f9f: shr r11, cl
    r11 = t60;

    // 0x140961fa2: xor r11, rsi
    r11 = t61;

    // 0x140961faf: mov rbx, r8
    rbx = v5376;

    // 0x140961fb2: xor rbx, rsi
    rbx = t62;

    // 0x140961fb5: imul rbx, rsi
    rbx = t63;

    // 0x140961fb9: mov rcx, rbx
    rcx = v5438;

    // 0x140961fbc: shr rcx, 0x3c
    rcx = t64;

    // 0x140961fc0: mov rdi, rbx
    rdi = v5438;

    // 0x140961fc3: shr rdi, 0x20
    rdi = t65;

    // 0x140961fc7: shr rdi, cl
    rdi = t66;

    // 0x140961fca: imul r11, rax
    r11 = t67;

    // 0x140961fce: xor rdi, rbx
    rdi = t68;

    // 0x140961fd1: imul rdi, rsi
    rdi = t69;

    // 0x140961fd5: xor r11, rdi
    r11 = t70;

    // 0x140961fe2: mov rsi, r8
    rsi = v5376;

    // 0x140961fe5: xor rsi, rax
    rsi = t71;

    // 0x140961fe8: imul rsi, rax
    rsi = t72;

    // 0x140961fec: mov rcx, rsi
    rcx = v5500;

    // 0x140961fef: shr rcx, 0x3c
    rcx = t73;

    // 0x140961ff3: mov rbx, rsi
    rbx = v5500;

    // 0x140961ff6: shr rbx, 0x20
    rbx = t74;

    // 0x140961ffa: shr rbx, cl
    rbx = t75;

    // 0x140962007: xor rcx, r11
    rcx = t76;

    // 0x14096200a: xor rbx, rsi
    rbx = t77;

    // 0x14096200d: imul rbx, rax
    rbx = t78;

    // 0x140962011: xor rbx, rdi
    rbx = t79;

    // 0x140962022: xor rsi, rbx
    rsi = t80;

    // 0x140962025: mov rax, r9
    rax = v5346;

    // 0x140962034: or rsi, rcx
    rsi = t81;

    // 0x140962037: sete bl
    rbx = t82;

    // 0x140962044: mov r11, r8
    r11 = v5376;

    // 0x140962047: xor r11, rsi
    r11 = t83;

    // 0x14096204a: imul r11, rsi
    r11 = t84;

    // 0x14096204e: mov rcx, r11
    rcx = v5615;

    // 0x140962051: shr rcx, 0x3c
    rcx = t85;

    // 0x140962055: mov r14, r11
    r14 = v5615;

    // 0x140962058: shr r14, 0x20
    r14 = t86;

    // 0x14096205c: shr r14, cl
    r14 = t87;

    // 0x14096205f: xor r14, r11
    r14 = t88;

    // 0x140962062: imul r14, rsi
    r14 = t89;

    // 0x140962066: xor r14, rdi
    r14 = t90;

    // 0x14096207b: sete dil
    rdi = t91;

    // 0x14096207f: and edi, ebx
    rdi = t92;

    // 0x140962081: imul r15, rdi
    r15 = t93;

    // 0x140962089: add r15, rax
    r15 = t94;

    // 0x14096209a: mov r14, qword ptr [rbp - 0x50]
    r14 = v4456;

    // 0x1409620a1: mov r15, qword ptr [rbp - 8]
    r15 = v3754;

    // 0x1409620a5: mov rax, r9
    rax = v5346;

    // 0x1409620bb: mov r10, qword ptr [rbp - 0x60]
    r10 = v4394;

    // 0x1409620bf: mov rax, r10
    rax = v5759;

    // 0x1409620c2: imul rax, rsi
    rax = v5751;

    // 0x140962103: imul rdx, rdi
    rdx = t95;

    // 0x140962107: add rdx, rsi
    rdx = t96;

    // 0x14096210d: sub rdx, rax
    rdx = t97;

    // 0x140962113: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2813;

    // 0x14096211b: sub rdx, rcx
    rdx = v5849;

    // 0x14096211e: add r11, rcx
    r11 = v5857;

    // 0x140962121: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2864;

    // 0x140962129: add r11, rdx
    r11 = v5879;

    // 0x140962140: mov r11, r14
    r11 = v5720;

    // 0x140962143: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2999;

    // 0x140962147: sub rdx, rax
    rdx = t98;

    // 0x14096214e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3029;

    // 0x140962152: sub rcx, rax
    rcx = t99;

    // 0x140962155: sub rcx, rdx
    rcx = v5939;

    // 0x14096215f: add rax, rdx
    rax = v5955;

    // 0x140962173: add rdx, rcx
    rdx = v5973;

    // 0x140962187: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3113;

    // 0x14096218e: mov rdx, rsi
    rdx = v6006;

    // 0x140962191: xor rdx, rax
    rdx = v6004;

    // 0x140962198: mov rcx, rdx
    rcx = v6017;

    // 0x14096219f: mov rbx, rdx
    rbx = v6017;

    // 0x1409621b4: mov r15, rbx
    r15 = v6057;

    // 0x1409621c5: mov rdx, rsi
    rdx = v6006;

    // 0x1409621c8: mov r14, rsi
    r14 = v6006;

    // 0x1409621cb: xor rdx, rax
    rdx = v6077;

    // 0x1409621d2: mov rcx, rdx
    rcx = v6090;

    // 0x1409621d9: mov rsi, rdx
    rsi = v6090;

    // 0x1409621f0: mov rbx, r14
    rbx = v6081;

    // 0x1409621f3: xor rbx, r9
    rbx = v6126;

    // 0x1409621fa: mov rcx, rbx
    rcx = v6137;

    // 0x140962201: mov rdx, rbx
    rdx = v6137;

    // 0x140962208: shr rdx, cl
    rdx = v6152;

    // 0x140962223: mov r9, r14
    r9 = v6081;

    // 0x140962226: xor r9, rax
    r9 = v6188;

    // 0x14096222d: mov rcx, r9
    rcx = v6199;

    // 0x140962234: mov rbx, r9
    rbx = v6199;

    // 0x140962262: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5699;

    // 0x140962290: imul rsi, r10
    rsi = v6300;

    // 0x1409622af: mov rbx, r14
    rbx = v6081;

    // 0x1409622b2: mov r10, r14
    r10 = v6081;

    // 0x1409622b5: xor rbx, rax
    rbx = v6339;

    // 0x1409622bc: mov rcx, rbx
    rcx = v6352;

    // 0x1409622c3: mov r14, rbx
    r14 = v6352;

    // 0x1409622fc: mov r15, rax
    r15 = v6435;

    // 0x140962309: mov rbx, r10
    rbx = v6343;

    // 0x14096230c: xor rbx, rax
    rbx = v6439;

    // 0x140962313: mov rcx, rbx
    rcx = v6450;

    // 0x14096231a: mov r14, rbx
    r14 = v6450;

    // 0x140962353: mov r12, qword ptr [rbp - 0x80]
    r12 = v3126;

    // 0x140962357: mov rbx, r12
    rbx = v6539;

    // 0x14096235a: xor rbx, rax
    rbx = t100;

    // 0x14096235d: imul rbx, rax
    rbx = t101;

    // 0x140962361: mov rcx, rbx
    rcx = v6550;

    // 0x140962364: shr rcx, 0x3c
    rcx = t102;

    // 0x140962368: mov r9, rbx
    r9 = v6550;

    // 0x14096236b: shr r9, 0x20
    r9 = t103;

    // 0x14096236f: shr r9, cl
    r9 = t104;

    // 0x140962372: add rdx, rsi
    rdx = v6308;

    // 0x140962375: xor r9, rbx
    r9 = t105;

    // 0x140962378: imul r9, rax
    r9 = t106;

    // 0x140962386: mov rbx, r12
    rbx = v6539;

    // 0x140962389: xor rbx, rsi
    rbx = t107;

    // 0x14096238c: imul rbx, rsi
    rbx = t108;

    // 0x140962390: mov rcx, rbx
    rcx = v6609;

    // 0x140962393: shr rcx, 0x3c
    rcx = t109;

    // 0x140962397: mov rax, rbx
    rax = v6609;

    // 0x14096239a: shr rax, 0x20
    rax = t110;

    // 0x14096239e: shr rax, cl
    rax = t111;

    // 0x1409623a1: xor rax, rbx
    rax = t112;

    // 0x1409623a4: imul rax, rsi
    rax = t113;

    // 0x1409623ab: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2813;

    // 0x1409623c6: mov r10, rsi
    r10 = v6681;

    // 0x1409623c9: xor r9, rax
    r9 = t114;

    // 0x1409623d8: xor rbx, r9
    rbx = t115;

    // 0x1409623db: setne cl
    rcx = t116;

    // 0x1409623ec: mov r14, r12
    r14 = v6539;

    // 0x1409623ef: xor r14, r9
    r14 = t117;

    // 0x1409623f2: imul r14, r9
    r14 = t118;

    // 0x1409623f6: mov rcx, r14
    rcx = v6734;

    // 0x1409623f9: shr rcx, 0x3c
    rcx = t119;

    // 0x1409623fd: mov r15, r14
    r15 = v6734;

    // 0x140962400: shr r15, 0x20
    r15 = t120;

    // 0x140962404: shr r15, cl
    r15 = t121;

    // 0x140962407: xor r15, r14
    r15 = t122;

    // 0x14096240a: imul r15, r9
    r15 = t123;

    // 0x14096240e: xor r15, rax
    r15 = t124;

    // 0x14096241d: xor rcx, r15
    rcx = t125;

    // 0x140962420: setne sil
    rsi = t126;

    // 0x14096242b: or rcx, rbx
    rcx = t127;

    // 0x14096242e: sete bl
    rbx = t128;

    // 0x14096243b: mov r14, r12
    r14 = v6539;

    // 0x14096243e: xor r14, r9
    r14 = t129;

    // 0x140962441: imul r14, r9
    r14 = t130;

    // 0x140962445: mov rcx, r14
    rcx = v6830;

    // 0x140962448: shr rcx, 0x3c
    rcx = t131;

    // 0x14096244c: mov r15, r14
    r15 = v6830;

    // 0x14096244f: shr r15, 0x20
    r15 = t132;

    // 0x140962453: shr r15, cl
    r15 = t133;

    // 0x140962456: xor r15, r14
    r15 = t134;

    // 0x140962459: imul r15, r9
    r15 = t135;

    // 0x140962460: xor r15, rax
    r15 = t136;

    // 0x140962472: setne sil
    rsi = t137;

    // 0x140962482: sete sil
    rsi = t138;

    // 0x14096248c: mov rbx, rsi
    rbx = v6920;

    // 0x14096249d: mov rsi, r12
    rsi = v6539;

    // 0x1409624a0: xor rsi, r9
    rsi = t139;

    // 0x1409624a3: imul rsi, r9
    rsi = t140;

    // 0x1409624a7: mov rcx, rsi
    rcx = v6951;

    // 0x1409624aa: shr rcx, 0x3c
    rcx = t141;

    // 0x1409624ae: mov rdi, rsi
    rdi = v6951;

    // 0x1409624b1: shr rdi, 0x20
    rdi = t142;

    // 0x1409624b5: shr rdi, cl
    rdi = t143;

    // 0x1409624b8: xor rdi, rsi
    rdi = t144;

    // 0x1409624bb: imul rdi, r9
    rdi = t145;

    // 0x1409624bf: xor rdi, rax
    rdi = t146;

    // 0x1409624c9: lea r9, [rdx + r10]
    r9 = v6579;

    // 0x1409624cd: mov rax, rdi
    rax = v6991;

    // 0x1409624d0: sub rax, r9
    rax = t147;

    // 0x1409624dd: add r13, rax
    r13 = t148;

    // 0x1409624e4: add r10, r13
    r10 = v7031;

    // 0x1409624f8: sub rsi, r10
    rsi = v7054;

    // 0x140962508: xor r8, rbx
    r8 = t149;

    // 0x14096250b: imul r8, rbx
    r8 = t150;

    // 0x14096250f: mov rcx, r8
    rcx = v7081;

    // 0x140962512: shr rcx, 0x3c
    rcx = t151;

    // 0x140962516: mov rax, r8
    rax = v7081;

    // 0x140962519: shr rax, 0x20
    rax = t152;

    // 0x14096251d: shr rax, cl
    rax = t153;

    // 0x140962520: xor rax, r8
    rax = t154;

    // 0x140962523: imul rax, rbx
    rax = t155;

    // 0x140962527: xor rax, qword ptr [rbp - 0x68]
    rax = t156;

    // 0x14096252f: add r13, r9
    r13 = v7009;

    // 0x140962535: mov r15, qword ptr [rbp - 0x10]
    r15 = v2864;

    // 0x140962547: add r13, rsi
    r13 = v7139;

    // 0x14096254a: mov rcx, rax
    rcx = v7121;

    // 0x14096254d: sub rcx, r13
    rcx = t157;

    // 0x14096255a: add rdi, rcx
    rdi = t158;

    // 0x140962567: mov r12, qword ptr [rbp - 0x40]
    r12 = v4822;

    // 0x14096256b: mov rbx, r12
    rbx = v7205;

    // 0x14096256e: xor rbx, r9
    rbx = v7203;

    // 0x140962575: mov rcx, rbx
    rcx = v7216;

    // 0x14096257c: mov r8, rbx
    r8 = v7216;

    // 0x140962590: mov rax, r12
    rax = v7205;

    // 0x140962593: mov r11, r12
    r11 = v7205;

    // 0x140962596: xor rax, r14
    rax = v7245;

    // 0x14096259d: mov rcx, rax
    rcx = v7258;

    // 0x1409625a4: mov r12, rax
    r12 = v7258;

    // 0x1409625d6: mov rbx, r11
    rbx = v7249;

    // 0x1409625d9: xor rbx, r9
    rbx = v7325;

    // 0x1409625e0: mov rcx, rbx
    rcx = v7336;

    // 0x1409625e7: mov r14, rbx
    r14 = v7336;

    // 0x140962608: mov r9, qword ptr [rbp - 0x58]
    r9 = v5677;

    // 0x140962627: mov rbx, r11
    rbx = v7249;

    // 0x14096262a: xor rbx, r9
    rbx = v7425;

    // 0x140962631: mov rcx, rbx
    rcx = v7436;

    // 0x140962638: mov r14, rbx
    r14 = v7436;

    // 0x140962649: mov r12, qword ptr [rbp - 0x30]
    r12 = v6266;

    // 0x14096264d: mov r10, qword ptr [rbp - 0xe8]
    r10 = v6283;

    // 0x14096267f: mov r14, rcx
    r14 = v7523;

    // 0x14096268c: mov r9, r11
    r9 = v7249;

    // 0x14096268f: xor r9, rax
    r9 = v7532;

    // 0x140962696: mov rcx, r9
    rcx = v7543;

    // 0x14096269d: mov rbx, r9
    rbx = v7543;

    // 0x1409626b5: add r13, rdi
    r13 = v7175;

    // 0x1409626b8: mov rax, rbx
    rax = v7583;

    // 0x1409626d2: add rdx, qword ptr [rbp - 0xe0]
    rdx = v7629;

    // 0x1409626d9: add rdx, rsi
    rdx = v7637;

    // 0x1409626dc: add rdx, rdi
    rdx = v7645;

    // 0x1409626e7: mov r9, qword ptr [rbp - 0x50]
    r9 = v4456;

    // 0x1409626f4: mov rax, qword ptr [rbp - 0x28]
    rax = v4568;

    // 0x1409626fb: add rdx, r8
    rdx = v7653;

    // 0x1409626fe: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3061;

    // 0x140962702: sub rax, rdi
    rax = t159;

    // 0x140962708: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4372;

    // 0x14096270f: or rsi, qword ptr [rbp - 0x90]
    rsi = v4281;

    // 0x14096271a: or r13, qword ptr [rbp - 8]
    r13 = v6479;

    // 0x140962722: add rdi, rax
    rdi = v7712;

    // 0x14096272f: sub rsi, rdi
    rsi = t160;

    // 0x140962744: mov rcx, r9
    rcx = v7676;

    // 0x140962747: sub r8, rdi
    r8 = t161;

    // 0x14096274a: mov r10, rdi
    r10 = v7751;

    // 0x14096274d: sub r8, rsi
    r8 = v7784;

    // 0x14096275a: add rdi, r8
    rdi = t162;

    // 0x140962762: add rax, rsi
    rax = v7769;

    // 0x140962765: add rax, rdi
    rax = v7812;

    // 0x140962772: sub r8, rax
    r8 = v7832;

    // 0x140962782: sub r9, r10
    r9 = t163;

    // 0x140962785: add r10, rsi
    r10 = v7792;

    // 0x140962788: sub r9, rsi
    r9 = v7851;

    // 0x14096278b: add r10, rdi
    r10 = v7859;

    // 0x14096278e: sub r9, rdi
    r9 = v7867;

    // 0x140962796: add r10, r8
    r10 = v7875;

    // 0x140962799: sub r9, r8
    r9 = v7883;

    // 0x1409627a6: add r15, r9
    r15 = t164;

    // 0x1409627a9: or r14, qword ptr [rbp - 0x58]
    r14 = v7394;

    // 0x1409627b8: add r15, r10
    r15 = v7895;

    // 0x1409627bb: mov r12, qword ptr [rbp - 0x98]
    r12 = v3087;

    // 0x1409627c2: mov esi, r12d
    rsi = t165;

    // 0x1409627c5: and esi, 0x1d1779
    rsi = t166;

    // 0x1409627cb: add esi, esi
    rsi = t167;

    // 0x1409627d2: lea r9d, [r12 + rdi]
    r9 = t168;

    // 0x1409627db: and r9d, ecx
    r9 = t169;

    // 0x1409627de: neg esi
    rsi = t170;

    // 0x1409627e0: lea eax, [r12 + rsi]
    rax = t171;

    // 0x1409627e4: add eax, 0x3d1779
    rax = t172;

    // 0x1409627e9: and eax, ecx
    rax = t173;

    // 0x1409627eb: mov r8, r12
    r8 = v7951;

    // 0x1409627ee: shr r8, 0x16
    r8 = t174;

    // 0x1409627f2: mov rsi, r12
    rsi = v7951;

    // 0x1409627f5: shr rsi, 0x15
    rsi = t175;

    // 0x1409627f9: and esi, 0x328311
    rsi = t176;

    // 0x140962804: setb bl
    rbx = t177;

    // 0x14096280c: seta dil
    rdi = t178;

    // 0x14096281a: mov r10, qword ptr [rbp - 0x110]
    r10 = v5985;

    // 0x140962821: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5893;

    // 0x14096282c: add r8d, ebx
    r8 = t179;

    // 0x140962835: lea r9d, [r8 + r10]
    r9 = t180;

    // 0x140962839: mov r11d, r9d
    r11 = t180;

    // 0x14096283c: and r11d, ecx
    r11 = t181;

    // 0x14096283f: sub r9d, esi
    r9 = t182;

    // 0x140962842: sub r9d, edi
    r9 = t183;

    // 0x140962845: and ecx, r9d
    rcx = t184;

    // 0x140962848: shl r9, 0x16
    r9 = t185;

    // 0x14096284c: or rax, r9
    rax = t186;

    // 0x14096284f: mov r9, r12
    r9 = v7951;

    // 0x140962852: shr r9, 0x2c
    r9 = t187;

    // 0x140962856: shr r12, 0x2b
    r12 = t188;

    // 0x14096285a: and r12d, 0x58c8d
    r12 = t189;

    // 0x140962867: setb r14b
    r14 = t190;

    // 0x140962875: sete r10b
    r10 = t191;

    // 0x140962879: and r10d, ebx
    r10 = t192;

    // 0x14096287c: or r10d, r14d
    r10 = t193;

    // 0x140962884: seta bl
    rbx = t194;

    // 0x140962887: add esi, edi
    rsi = t195;

    // 0x140962889: neg esi
    rsi = t196;

    // 0x140962894: sete r8b
    r8 = t197;

    // 0x140962898: and r8d, edi
    r8 = t198;

    // 0x14096289b: or r8d, ebx
    r8 = t199;

    // 0x14096289e: add r8d, r12d
    r8 = t200;

    // 0x1409628a1: add r10d, r9d
    r10 = t201;

    // 0x1409628a4: sub r10d, r8d
    r10 = t202;

    // 0x1409628a7: add r10d, 0x2c646
    r10 = t203;

    // 0x1409628ae: shl r10, 0x2c
    r10 = t204;

    // 0x1409628bc: and rax, rsi
    rax = t205;

    // 0x1409628bf: or rax, r10
    rax = t206;

    // 0x1409628cc: mov rax, qword ptr [rbp - 0x100]
    rax = v6417;

    // 0x1409628f3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x140962905: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4568;

    // 0x140962909: mov rax, rdi
    rax = v8425;

    // 0x14096291c: mov rdx, rdi
    rdx = v8425;

    // 0x140962926: or rdx, rax
    rdx = v8478;

    // 0x140962929: mov rsi, rdx
    rsi = v8485;

    // 0x14096292c: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3152;

    // 0x140962933: mov rax, qword ptr [rbp - 0x40]
    rax = v4822;

    // 0x140962937: sub rax, r10
    rax = t207;

    // 0x14096293e: mov r14, rax
    r14 = v8506;

    // 0x14096294b: mov rax, qword ptr [rbp - 0x70]
    rax = v6057;

    // 0x140962952: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6653;

    // 0x14096295a: add rdx, rax
    rdx = v8514;

    // 0x140962961: mov rax, qword ptr [rbp - 0xf0]
    rax = v6991;

    // 0x140962968: sub rax, rdx
    rax = t208;

    // 0x140962975: add rdx, rax
    rdx = t209;

    // 0x140962978: mov rbx, rdx
    rbx = v8561;

    // 0x140962985: mov rax, qword ptr [rbp - 0x60]
    rax = v4394;

    // 0x140962989: imul r15, rax
    r15 = v8571;

    // 0x14096299f: mov r11, rdx
    r11 = v8589;

    // 0x1409629a9: or r9, rcx
    r9 = v8606;

    // 0x1409629ac: mov r13, r9
    r13 = v8613;

    // 0x1409629af: mov r8, qword ptr [rbp - 0x38]
    r8 = v6920;

    // 0x1409629b3: or r13, r8
    r13 = v8620;

    // 0x1409629c0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3100;

    // 0x1409629c7: imul rdi, rdx
    rdi = t210;

    // 0x1409629cf: sub rdx, rsi
    rdx = v8633;

    // 0x1409629d2: imul r9, rdx
    r9 = v8650;

    // 0x1409629dd: sub rdi, rsi
    rdi = v8635;

    // 0x1409629e0: sub rdi, r9
    rdi = t211;

    // 0x1409629e3: mov rsi, r8
    rsi = v8622;

    // 0x1409629f2: sub r15, r11
    r15 = v8575;

    // 0x140962a03: mov rax, rcx
    rax = v8524;

    // 0x140962a0e: sub r15, r8
    r15 = v8710;

    // 0x140962a26: mov rcx, rsi
    rcx = v8689;

    // 0x140962a29: or rcx, rax
    rcx = v8722;

    // 0x140962a36: imul r8, r10
    r8 = t212;

    // 0x140962a3a: sub r8, r14
    r8 = v8783;

    // 0x140962a41: mov rax, qword ptr [rbp - 0x50]
    rax = v4456;

    // 0x140962a4d: mov r9, qword ptr [rbp - 0x128]
    r9 = v4915;

    // 0x140962a54: mov esi, r9d
    rsi = t16;

    // 0x140962a57: shl esi, cl
    rsi = t213;

    // 0x140962a59: xor esi, r9d
    rsi = t214;

    // 0x140962a64: mov r12d, esi
    r12 = t214;

    // 0x140962a67: shr r12d, cl
    r12 = t215;

    // 0x140962a6a: xor r12d, esi
    r12 = t216;

    // 0x140962a77: mov rcx, rax
    rcx = v8799;

    // 0x140962a85: mov eax, r12d
    rax = t216;

    // 0x140962a88: shl eax, cl
    rax = t217;

    // 0x140962a8a: xor eax, r12d
    rax = t218;

    // 0x140962a8d: rol eax, 0x1c
    rax = t219;

    // 0x140962a9a: imul r9, rax
    r9 = t220;

    // 0x140962a9e: lea r12, [r14 + r10]
    r12 = v8494;

    // 0x140962aa2: add r12, r8
    r12 = v8930;

    // 0x140962aa5: add r8, r14
    r8 = v8510;

    // 0x140962aa8: sub r9, r8
    r9 = v8926;

    // 0x140962aab: sub r9, r10
    r9 = t221;

    // 0x140962ab8: imul rcx, r10
    rcx = t222;

    // 0x140962abc: sub rcx, r8
    rcx = v8966;

    // 0x140962abf: mov r14, qword ptr [rbp - 0x18]
    r14 = v7158;

    // 0x140962ac7: sub rcx, r9
    rcx = v8970;

    // 0x140962aca: mov r8, qword ptr [rbp - 0x90]
    r8 = v7921;

    // 0x140962ad5: or r8, r14
    r8 = v8978;

    // 0x140962ad8: or r13, r8
    r13 = v8624;

    // 0x140962adb: mov rax, qword ptr [rbp - 0x140]
    rax = v3074;

    // 0x140962ae2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8350;

    // 0x140962ae9: sub rax, rsi
    rax = t223;

    // 0x140962aec: imul rax, r13
    rax = v9016;

    // 0x140962af0: add rax, rsi
    rax = t224;

    // 0x140962af3: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2673;

    // 0x140962afe: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8658;

    // 0x140962b05: mov rax, qword ptr [rbp - 0x28]
    rax = v8492;

    // 0x140962b09: add rax, r10
    rax = v9049;

    // 0x140962b0c: sub rdx, r10
    rdx = t225;

    // 0x140962b0f: add rax, rdi
    rax = v9053;

    // 0x140962b12: sub rdx, rdi
    rdx = v9061;

    // 0x140962b19: add rdx, rax
    rdx = v9069;

    // 0x140962b23: mov rax, qword ptr [rbp - 0xa8]
    rax = v3113;

    // 0x140962b2a: mov r13, qword ptr [rbp - 0x138]
    r13 = v3592;

    // 0x140962b41: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6901;

    // 0x140962b48: mov eax, esi
    rax = t226;

    // 0x140962b4a: mov rdi, qword ptr [rbp - 0x120]
    rdi = v6797;

    // 0x140962b51: or al, dil
    rax = t227;

    // 0x140962b54: mov r10, qword ptr [rbp - 0x150]
    r10 = v2832;

    // 0x140962b5b: or rsi, r10
    rsi = t228;

    // 0x140962b5e: or rsi, rdi
    rsi = t229;

    // 0x140962b61: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6710;

    // 0x140962b65: or rsi, rdi
    rsi = t230;

    // 0x140962b6d: or dil, r10b
    rdi = t231;

    // 0x140962b70: mov r10, qword ptr [rbp - 0x10]
    r10 = v8695;

    // 0x140962b74: add r10, qword ptr [rbp - 0x70]
    r10 = v8530;

    // 0x140962b7c: or dil, al
    rdi = t232;

    // 0x140962b7f: and dil, bl
    rdi = t233;

    // 0x140962b93: sub r15, qword ptr [rbp - 0x20]
    r15 = v8739;

    // 0x140962baf: or bl, dil
    rbx = t233;

    // 0x140962bb2: movzx edi, bl
    rdi = t234;

    // 0x140962bb5: imul rdi, rdx
    rdi = t235;

    // 0x140962bb9: add r13, rdi
    r13 = t236;

    // 0x140962bc6: sub rdx, r13
    rdx = t237;

    // 0x140962bc9: sub r11, r13
    r11 = t238;

    // 0x140962bcc: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7394;

    // 0x140962bd4: sub r11, rdx
    r11 = v9302;

    // 0x140962be1: add r10, r11
    r10 = t239;

    // 0x140962be4: add rdi, qword ptr [rbp - 0x130]
    rdi = t240;

    // 0x140962beb: add rdi, rdx
    rdi = v9334;

    // 0x140962bee: mov r11, qword ptr [rbp - 0x68]
    r11 = v7530;

    // 0x140962bf6: add rdi, r10
    rdi = v9342;

    // 0x140962bf9: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2673;

    // 0x140962c07: or rsi, r8
    rsi = v9162;

    // 0x140962c14: imul rdx, rsi
    rdx = t241;

    // 0x140962c22: add rdi, rdx
    rdi = t242;

    // 0x140962c34: add r12, r9
    r12 = v8932;

    // 0x140962c37: add rcx, r12
    rcx = v9415;

    // 0x140962c41: mov r12, r10
    r12 = v9364;

    // 0x140962c44: add rax, qword ptr [rbp - 0x10]
    rax = v9187;

    // 0x140962c48: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7121;

    // 0x140962c4c: sub rdx, rax
    rdx = t243;

    // 0x140962c59: add rcx, rdx
    rcx = t244;

    // 0x140962c60: add rcx, rax
    rcx = v9444;

    // 0x140962c63: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7583;

    // 0x140962c8f: add rdx, rax
    rdx = v9514;

    // 0x140962ca3: imul rax, qword ptr [rbp - 0x60]
    rax = v9545;

    // 0x140962ca8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9252;

    // 0x140962cac: sub r15, rsi
    r15 = v9234;

    // 0x140962cc0: sub r15, rcx
    r15 = v9553;

    // 0x140962cc3: mov rdx, rcx
    rdx = v9571;

    // 0x140962cde: add rax, qword ptr [rbp - 8]
    rax = v9599;

    // 0x140962ce2: add rax, qword ptr [rbp - 0x40]
    rax = v9607;

    // 0x140962ce6: add rax, qword ptr [rbp - 0x20]
    rax = v9615;

    // 0x140962cea: add rax, rsi
    rax = v9623;

    // 0x140962ced: add rax, rdx
    rax = v9631;

    // 0x140962cf0: add rax, rcx
    rax = v9639;

    // 0x140962d0e: pop rbp
    rbp = v2057;

    // 0x14056c959: mov rbp, rsp
    rbp = v9686;

    // 0x14056c963: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14056c96b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v9356;

    // 0x14056c97a: mov rdi, qword ptr [r12 + 0x198]
    rdi = v9526;

    // 0x14056c9ba: mov rax, r15
    rax = v9708;

    // 0x14056c9d4: mov rbx, rdi
    rbx = v9723;

    // 0x14056c9eb: movzx eax, sil
    rax = t245;

    // 0x14056c9f9: mov rdi, rax
    rdi = v9850;

    // 0x14056c9fc: mov r8, rax
    r8 = v9850;

    // 0x14056c9ff: xor rdi, rsi
    rdi = t246;

    // 0x14056ca02: imul rdi, rsi
    rdi = t247;

    // 0x14056ca06: mov rcx, rdi
    rcx = v9865;

    // 0x14056ca09: shr rcx, 0x3c
    rcx = t248;

    // 0x14056ca0d: mov rax, rdi
    rax = v9865;

    // 0x14056ca10: shr rax, 0x20
    rax = t249;

    // 0x14056ca14: shr rax, cl
    rax = t250;

    // 0x14056ca17: xor rax, rdi
    rax = t251;

    // 0x14056ca1a: mov r9, rax
    r9 = v9894;

    // 0x14056ca27: mov rdi, r8
    rdi = v9856;

    // 0x14056ca2a: mov r10, r8
    r10 = v9856;

    // 0x14056ca2d: xor rdi, rax
    rdi = t252;

    // 0x14056ca30: imul rdi, rax
    rdi = t253;

    // 0x14056ca34: mov rcx, rdi
    rcx = v9916;

    // 0x14056ca37: shr rcx, 0x3c
    rcx = t254;

    // 0x14056ca3b: mov r8, rdi
    r8 = v9916;

    // 0x14056ca3e: shr r8, 0x20
    r8 = t255;

    // 0x14056ca42: shr r8, cl
    r8 = t256;

    // 0x14056ca45: imul r9, rsi
    r9 = t257;

    // 0x14056ca49: xor r8, rdi
    r8 = t258;

    // 0x14056ca59: mov rcx, r11
    rcx = v9785;

    // 0x14056ca63: mov rdi, rcx
    rdi = v9967;

    // 0x14056ca66: imul r8, rax
    r8 = t259;

    // 0x14056ca6a: xor r8, r9
    r8 = t260;

    // 0x14056ca6d: mov r11, r9
    r11 = v9945;

    // 0x14056ca7c: xor rax, r8
    rax = t261;

    // 0x14056ca83: sete cl
    rcx = t262;

    // 0x14056ca86: mov ebx, ecx
    rbx = t263;

    // 0x14056ca98: mov rax, r10
    rax = v9907;

    // 0x14056caa2: mov r9, r10
    r9 = v9907;

    // 0x14056caa5: xor r9, r8
    r9 = t264;

    // 0x14056caa8: imul r9, r8
    r9 = t265;

    // 0x14056caac: mov rcx, r9
    rcx = v10064;

    // 0x14056caaf: shr rcx, 0x3c
    rcx = t266;

    // 0x14056cab3: mov r10, r9
    r10 = v10064;

    // 0x14056cab6: shr r10, 0x20
    r10 = t267;

    // 0x14056caba: shr r10, cl
    r10 = t268;

    // 0x14056cabd: xor r10, r9
    r10 = t269;

    // 0x14056cac0: imul r10, r8
    r10 = t270;

    // 0x14056cac4: xor r10, r11
    r10 = t271;

    // 0x14056cac7: mov r14, r11
    r14 = v9999;

    // 0x14056cadd: xor r8, r10
    r8 = t272;

    // 0x14056cae7: sete cl
    rcx = t273;

    // 0x14056caea: mov r11d, ecx
    r11 = t274;

    // 0x14056cafd: mov r9, rax
    r9 = v10042;

    // 0x14056cb00: xor r9, r8
    r9 = t275;

    // 0x14056cb03: imul r9, r8
    r9 = t276;

    // 0x14056cb07: mov rcx, r9
    rcx = v10174;

    // 0x14056cb0a: shr rcx, 0x3c
    rcx = t277;

    // 0x14056cb0e: mov r10, r9
    r10 = v10174;

    // 0x14056cb11: shr r10, 0x20
    r10 = t278;

    // 0x14056cb15: shr r10, cl
    r10 = t279;

    // 0x14056cb18: xor r10, r9
    r10 = t280;

    // 0x14056cb1b: imul r10, r8
    r10 = t281;

    // 0x14056cb1f: mov eax, r11d
    rax = t274;

    // 0x14056cb22: and eax, ebx
    rax = t282;

    // 0x14056cb24: xor r10, r14
    r10 = t283;

    // 0x14056cb33: xor r8, r10
    r8 = t284;

    // 0x14056cb3a: sete cl
    rcx = t285;

    // 0x14056cb3d: mov r10, rcx
    r10 = v10258;

    // 0x14056cb47: mov rcx, rdi
    rcx = v9986;

    // 0x14056cb5a: and eax, r10d
    rax = t286;

    // 0x14056cb61: imul rdx, rax
    rdx = t287;

    // 0x14056cb65: add r9, rdx
    r9 = t288;

    // 0x14056cb6f: add rsi, r9
    rsi = v10328;

    // 0x14056cb79: mov rcx, qword ptr [r12]
    rcx = v8386;

    // 0x14056cb84: mov rax, qword ptr [r12 + 8]
    rax = v7943;

    // 0x14056cb90: mov rax, qword ptr [r12 + 0x30]
    rax = v9028;

    // 0x14056cb9c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14056cbab: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v9089;

    // 0x14056cbba: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14056cbe7: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9423;

    // 0x14056cc0e: mov r12, qword ptr [rbp - 0x40]
    r12 = v9723;

    // 0x14056cc15: mov rdx, rdi
    rdx = v9986;

    // 0x14056cc18: mov r8, rdi
    r8 = v9986;

    // 0x14056cc2c: mov r10, r15
    r10 = v10474;

    // 0x14056cc2f: xor r10, r9
    r10 = v10510;

    // 0x14056cc36: mov rcx, r10
    rcx = v10521;

    // 0x14056cc3d: mov rsi, r10
    rsi = v10521;

    // 0x14056cc54: mov r14, rax
    r14 = v10552;

    // 0x14056cc6f: mov r10, r15
    r10 = v10474;

    // 0x14056cc72: xor r10, r9
    r10 = v10584;

    // 0x14056cc79: mov rcx, r10
    rcx = v10595;

    // 0x14056cc80: mov rdx, r10
    rdx = v10595;

    // 0x14056ccab: mov r10, r15
    r10 = v10474;

    // 0x14056ccae: xor r10, rsi
    r10 = v10651;

    // 0x14056ccb5: mov rcx, r10
    rcx = v10662;

    // 0x14056ccbc: mov r11, r10
    r11 = v10662;

    // 0x14056ccdf: or rcx, r9
    rcx = v10644;

    // 0x14056ccf7: mov r10, r15
    r10 = v10474;

    // 0x14056ccfa: xor r10, r9
    r10 = v10745;

    // 0x14056cd01: mov rcx, r10
    rcx = v10756;

    // 0x14056cd08: mov r11, r10
    r11 = v10756;

    // 0x14056cd3a: mov rdi, rax
    rdi = v10827;

    // 0x14056cd4e: mov rcx, r8
    rcx = v10489;

    // 0x14056cd54: mov rdx, rax
    rdx = v10849;

    // 0x14056cd7c: mov r10, r15
    r10 = v10474;

    // 0x14056cd7f: xor r10, r9
    r10 = v10900;

    // 0x14056cd86: mov rcx, r10
    rcx = v10911;

    // 0x14056cd8d: mov rsi, r10
    rsi = v10911;

    // 0x14056cda4: mov r11, r15
    r11 = v10474;

    // 0x14056cda7: xor r11, r10
    r11 = v10947;

    // 0x14056cdae: mov rcx, r11
    rcx = v10958;

    // 0x14056cdb5: mov rax, r11
    rax = v10958;

    // 0x14056cdca: mov r9, rdi
    r9 = v10834;

    // 0x14056cdcd: imul r9, r14
    r9 = v10560;

    // 0x14056cdd1: mov r11, rdx
    r11 = v10866;

    // 0x14056cde1: mov rdx, rax
    rdx = v10998;

    // 0x14056ce04: mov rbx, r15
    rbx = v10474;

    // 0x14056ce0e: xor rbx, rsi
    rbx = v11063;

    // 0x14056ce15: mov rcx, rbx
    rcx = v11085;

    // 0x14056ce1c: mov r14, rbx
    r14 = v11085;

    // 0x14056ce56: xor r15, rsi
    r15 = v11168;

    // 0x14056ce5d: mov rcx, r15
    rcx = v11177;

    // 0x14056ce64: mov r14, r15
    r14 = v11177;

    // 0x14056ce77: mov rsi, rax
    rsi = v11217;

    // 0x14056ce98: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10133;

    // 0x14056ce9f: or rdi, qword ptr [rbp - 0x68]
    rdi = t289;

    // 0x14056ceab: or rdi, qword ptr [rbp - 0x20]
    rdi = t290;

    // 0x14056ceb6: setne al
    rax = t291;

    // 0x14056ceb9: mov rdi, rax
    rdi = v11305;

    // 0x14056ced4: or rdi, rsi
    rdi = t292;

    // 0x14056ced7: imul rdi, r8
    rdi = t293;

    // 0x14056cedb: mov r8, rax
    r8 = v11322;

    // 0x14056cee1: add r8, rdi
    r8 = t294;

    // 0x14056cee4: mov r15, qword ptr [rbp - 0x70]
    r15 = v9772;

    // 0x14056cef6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9708;

    // 0x14056cf18: mov r13, qword ptr [rbp - 0x40]
    r13 = v9723;

    // 0x14056cf1f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9986;

    // 0x14056cf33: or r10, r12
    r10 = v11047;

    // 0x14056cf40: mov r12, rdx
    r12 = v11457;

    // 0x14056cf45: or r10, rcx
    r10 = v11235;

    // 0x14056cf5c: mov r11, rax
    r11 = v11415;

    // 0x14056cf5f: xor r11, rdi
    r11 = v11494;

    // 0x14056cf66: mov rcx, r11
    rcx = v11505;

    // 0x14056cf6d: mov r10, r11
    r10 = v11505;

    // 0x14056cf88: mov rbx, rax
    rbx = v11415;

    // 0x14056cf8b: xor rbx, r11
    rbx = v11545;

    // 0x14056cf92: mov rcx, rbx
    rcx = v11556;

    // 0x14056cf99: mov rdi, rbx
    rdi = v11556;

    // 0x14056cfcf: mov rbx, rax
    rbx = v11415;

    // 0x14056cfd2: xor rbx, r10
    rbx = v11628;

    // 0x14056cfd9: mov rcx, rbx
    rcx = v11639;

    // 0x14056cfe0: mov r14, rbx
    r14 = v11639;

    // 0x14056d019: mov rbx, rax
    rbx = v11415;

    // 0x14056d01c: xor rbx, r11
    rbx = v11718;

    // 0x14056d023: mov rcx, rbx
    rcx = v11729;

    // 0x14056d02a: mov r14, rbx
    r14 = v11729;

    // 0x14056d0ea: or rdx, qword ptr [rbp - 0x20]
    rdx = v11305;

    // 0x14056d0ee: imul r8, rdx
    r8 = t295;

    // 0x14056d0f2: mov rbx, rdx
    rbx = v12030;

    // 0x14056d0f5: add rsi, r8
    rsi = t296;

    // 0x14056d124: mov rdx, r9
    rdx = v12092;

    // 0x14056d13b: mov r11, qword ptr [rbp - 0x38]
    r11 = v9986;

    // 0x14056d13f: mov r9, r11
    r9 = v12122;

    // 0x14056d152: mov r15, r12
    r15 = v11465;

    // 0x14056d165: imul r10, rbx
    r10 = t297;

    // 0x14056d169: add r9, r10
    r9 = t298;

    // 0x14056d179: mov rcx, r13
    rcx = v11419;

    // 0x14056d17c: mov r10, r11
    r10 = v12122;

    // 0x14056d17f: mov r12, r11
    r12 = v12122;

    // 0x14056d195: mov r13, r15
    r13 = v12144;

    // 0x14056d1a5: mov r15, rbx
    r15 = v12041;

    // 0x14056d1a8: imul r11, rbx
    r11 = t299;

    // 0x14056d1ac: add r10, r11
    r10 = t300;

    // 0x14056d1bc: mov r11, r12
    r11 = v12189;

    // 0x14056d1df: imul r14, r15
    r14 = t301;

    // 0x14056d1e3: add rbx, r14
    rbx = t302;

    // 0x14056d1f3: mov r11, r12
    r11 = v12189;

    // 0x14056d209: mov rax, r13
    rax = v12217;

    // 0x14056d220: mov r13, r15
    r13 = v12229;

    // 0x14056d22a: imul r14, r15
    r14 = t303;

    // 0x14056d22e: add r11, r14
    r11 = t304;

    // 0x14056d23e: mov r14, r12
    r14 = v12189;

    // 0x14056d261: imul r15, r13
    r15 = t305;

    // 0x14056d265: add r14, r15
    r14 = t306;

    // 0x14056d27c: mov r15, r12
    r15 = v12189;

    // 0x14056d28f: mov rax, qword ptr [rbp - 0x70]
    rax = v9772;

    // 0x14056d2b1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11415;

    // 0x14056d2b8: lea r12, [rcx + r15]
    r12 = v12508;

    // 0x14056d2d7: movq xmm1, rdx
    zmm1 = 0x0;

    // 0x14056d2dc: punpcklqdq xmm0, xmm1
    zmm0 = 0x87febd96ba3cdb4c;

    // 0x14056d30b: mov rdx, rcx
    rdx = v12510;

    // 0x14056d30e: mov rbx, rcx
    rbx = v12510;

    // 0x14056d311: xor rbx, r9
    rbx = v12624;

    // 0x14056d318: mov rcx, rbx
    rcx = v12637;

    // 0x14056d31f: mov r10, rbx
    r10 = v12637;

    // 0x14056d346: mov rbx, rdx
    rbx = v12626;

    // 0x14056d349: xor rbx, r11
    rbx = v12715;

    // 0x14056d350: mov rcx, rbx
    rcx = v12726;

    // 0x14056d357: mov r9, rbx
    r9 = v12726;

    // 0x14056d375: mov r14, rdx
    r14 = v12626;

    // 0x14056d378: xor r14, rbx
    r14 = v12773;

    // 0x14056d37f: mov rcx, r14
    rcx = v12784;

    // 0x14056d386: mov r11, r14
    r11 = v12784;

    // 0x14056d3b8: mov rbx, rdx
    rbx = v12626;

    // 0x14056d3bb: xor rbx, r10
    rbx = v12851;

    // 0x14056d3c2: mov rcx, rbx
    rcx = v12862;

    // 0x14056d3c9: mov r14, rbx
    r14 = v12862;

    // 0x14056d43b: mov r9, qword ptr [rbp - 0x38]
    r9 = v9986;

    // 0x14056d47c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11305;

    // 0x14056d480: or rsi, rdi
    rsi = v13089;

    // 0x14056d483: or rsi, r9
    rsi = t307;

    // 0x14056d48a: imul rdx, rsi
    rdx = t308;

    // 0x14056d498: add rsi, rdx
    rsi = t309;

    // 0x14056d49b: imul r8, rax
    r8 = v12478;

    // 0x14056d49f: mov rax, qword ptr [rbp - 0x88]
    rax = v12448;

    // 0x14056d4ac: add rsi, rcx
    rsi = t310;

    // 0x14056d4bb: add rax, rsi
    rax = v13168;

    // 0x14056d569: mov r11, rdi
    r11 = v13441;

    // 0x14056d58a: mov r13, r8
    r13 = v13201;

    // 0x14056d59a: mov r12, rsi
    r12 = v13432;

    // 0x14056d675: add rbx, rax
    rbx = v13858;

    // 0x14056d719: mov rcx, r8
    rcx = v14093;

    // 0x14056d836: mov rdi, qword ptr [rbp - 8]
    rdi = v14314;

    // 0x14056d8c3: mov r15, qword ptr [rbp - 0xd0]
    r15 = v14435;

    // 0x14056d8d1: mov rax, qword ptr [rbp - 0xe0]
    rax = v14093;

    // 0x14056d8db: mov rsi, qword ptr [rbp - 8]
    rsi = v14314;

    // 0x14056d8fd: mov r11, qword ptr [rbp - 0xd8]
    r11 = v14462;

    // 0x14056d9a5: mov rax, qword ptr [rbp - 0x80]
    rax = v14509;

    // 0x14056dae5: mov r9, qword ptr [rbp - 0x120]
    r9 = v13201;

    // 0x14056db45: mov rsi, r9
    rsi = v15630;

    // 0x14056db51: mov rcx, r9
    rcx = v15630;

    // 0x14056db6e: mov r15, r9
    r15 = v15630;

    // 0x14056dea0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v16530;

    // 0x14056dea9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v16416;

    // 0x14056e0e8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15612;

    // 0x14056e0f7: mov r8, qword ptr [rbp - 0xf8]
    r8 = v10474;

    // 0x14056e0fe: mov rcx, r8
    rcx = v18073;

    // 0x14056e10e: mov r11, qword ptr [rbp - 0xf0]
    r11 = v11415;

    // 0x14056e11c: mov rdi, r8
    rdi = v18073;

    // 0x14056e11f: mov rsi, r8
    rsi = v18073;

    // 0x14056e130: or rdi, rdx
    rdi = v18090;

    // 0x14056e13a: sub r8, rdi
    r8 = v18138;

    // 0x14056e13d: mov r13, qword ptr [rbp - 0x60]
    r13 = v12993;

    // 0x14056e141: imul r8, r13
    r8 = v18140;

    // 0x14056e154: mov r9, rsi
    r9 = v18099;

    // 0x14056e16e: mov rbx, qword ptr [rbp - 0x160]
    rbx = v11819;

    // 0x14056e17a: mov r15, rbx
    r15 = v18213;

    // 0x14056e184: or rcx, r9
    rcx = v18238;

    // 0x14056e1b4: or r9, rcx
    r9 = v18311;

    // 0x14056e1be: sub r10, r9
    r10 = v18325;

    // 0x14056e1c1: sub r9, rdi
    r9 = v18318;

    // 0x14056e1c7: mov r15, qword ptr [rbp - 0x20]
    r15 = v13098;

    // 0x14056e1cb: imul r10, r15
    r10 = t311;

    // 0x14056e1cf: add r10, r9
    r10 = t312;

    // 0x14056e1d2: mov rdx, r11
    rdx = v18086;

    // 0x14056e1e3: mov r11, qword ptr [rbp - 0x70]
    r11 = v9772;

    // 0x14056e214: mov rsi, qword ptr [rbp - 0x18]
    rsi = v15612;

    // 0x14056e236: mov rdx, qword ptr [rbp - 0x88]
    rdx = v13180;

    // 0x14056e241: lea rcx, [r8 + rdi]
    rcx = v18150;

    // 0x14056e245: mov rdx, rsi
    rdx = v18485;

    // 0x14056e257: mov rdi, qword ptr [rbp - 0x190]
    rdi = v10552;

    // 0x14056e25e: imul rdi, r13
    rdi = v18589;

    // 0x14056e262: mov rax, r15
    rax = v18351;

    // 0x14056e265: imul rax, qword ptr [rbp - 0x128]
    rax = t313;

    // 0x14056e26d: mov r8, qword ptr [rbp - 0x178]
    r8 = v11322;

    // 0x14056e277: add r8, rax
    r8 = t314;

    // 0x14056e284: mov r10, qword ptr [rbp - 0x40]
    r10 = v9723;

    // 0x14056e28b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10849;

    // 0x14056e2af: mov rax, rsi
    rax = v18630;

    // 0x14056e2c2: mov rax, qword ptr [rbp - 0x90]
    rax = v13058;

    // 0x14056e2c9: mov r14, qword ptr [rbp - 0x158]
    r14 = v13076;

    // 0x14056e2d0: or rax, r14
    rax = v18679;

    // 0x14056e2da: imul rcx, rax
    rcx = v18642;

    // 0x14056e2e8: mov r13, qword ptr [rbp - 0x180]
    r13 = v11388;

    // 0x14056e302: mov r12, qword ptr [rbp - 0x78]
    r12 = v10294;

    // 0x14056e306: imul rsi, r12
    rsi = t315;

    // 0x14056e30a: add rax, rsi
    rax = t316;

    // 0x14056e364: mov rsi, qword ptr [rbp - 0x138]
    rsi = v10258;

    // 0x14056e36b: and esi, dword ptr [rbp - 0x9c]
    rsi = t317;

    // 0x14056e371: and esi, dword ptr [rbp - 0xa0]
    rsi = t318;

    // 0x14056e40e: imul r8d, esi
    r8 = t319;

    // 0x14056e414: add edx, r8d
    rdx = t320;

    // 0x14056e417: add edx, 0xe86954ce
    rdx = t321;

    // 0x14056e434: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9986;

    // 0x14056e438: mov rcx, rdi
    rcx = v19194;

    // 0x14056e44b: imul rdx, qword ptr [rbp - 0x168]
    rdx = t322;

    // 0x14056e453: mov r9, qword ptr [rbp - 0x170]
    r9 = v12217;

    // 0x14056e46a: add rcx, rdx
    rcx = t323;

    // 0x14056e48e: imul rdx, qword ptr [rbp - 0x90]
    rdx = v19267;

    // 0x14056e4a3: mov rax, rdi
    rax = v19194;

    // 0x14056e4c9: imul r8, r12
    r8 = t324;

    // 0x14056e4cd: add rax, r8
    rax = t325;

    // 0x14056e4f5: mov rdx, rdi
    rdx = v19357;

    // 0x14056e515: imul r8, r12
    r8 = t326;

    // 0x14056e519: add rdx, r8
    rdx = t327;

    // 0x14056e524: mov r13, r11
    r13 = v18388;

    // 0x14056e529: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v11474;

    // 0x14056e530: or rdi, qword ptr [rbp - 0x98]
    rdi = v11287;

    // 0x14056e544: setne sil
    rsi = t328;

    // 0x14056e548: imul rsi, qword ptr [rbp - 0x128]
    rsi = t329;

    // 0x14056e550: mov rcx, r9
    rcx = v19220;

    // 0x14056e567: add r8, rsi
    r8 = t330;

    // 0x14056e56a: mov r12, r8
    r12 = v19498;

    // 0x14056e577: mov r10, r15
    r10 = v18767;

    // 0x14056e581: mov rcx, r10
    rcx = v19519;

    // 0x14056e588: mov rdi, r10
    rdi = v19519;

    // 0x14056e59c: mov rbx, r15
    rbx = v18767;

    // 0x14056e5a6: mov rcx, rbx
    rcx = v19559;

    // 0x14056e5ad: mov r8, rbx
    r8 = v19559;

    // 0x14056e5cf: mov r10, r15
    r10 = v18767;

    // 0x14056e5d9: mov rcx, r10
    rcx = v19621;

    // 0x14056e5e0: mov r11, r10
    r11 = v19621;

    // 0x14056e5e7: shr r11, cl
    r11 = v19636;

    // 0x14056e63b: mov r11, r15
    r11 = v18767;

    // 0x14056e645: mov rcx, r11
    rcx = v19757;

    // 0x14056e64c: mov rbx, r11
    rbx = v19757;

    // 0x14056e687: mov r10, r15
    r10 = v18767;

    // 0x14056e691: mov rcx, r10
    rcx = v19855;

    // 0x14056e698: mov rbx, r10
    rbx = v19855;

    // 0x14056e6c5: or rdx, rax
    rdx = v19928;

    // 0x14056e6c8: or r12, qword ptr [rbp - 0x60]
    r12 = v19744;

    // 0x14056e6cc: or r12, rdx
    r12 = v19937;

    // 0x14056e6d6: imul rsi, r12
    rsi = v19702;

    // 0x14056e6da: mov r11, rdi
    r11 = v19676;

    // 0x14056e6f7: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v9907;

    // 0x14056e6fe: xor rdi, rax
    rdi = t331;

    // 0x14056e701: imul rdi, rax
    rdi = t332;

    // 0x14056e705: mov rcx, rdi
    rcx = v19997;

    // 0x14056e708: shr rcx, 0x3c
    rcx = t333;

    // 0x14056e70c: mov r12, rdi
    r12 = v19997;

    // 0x14056e70f: shr r12, 0x20
    r12 = t334;

    // 0x14056e713: shr r12, cl
    r12 = t335;

    // 0x14056e716: xor r12, rdi
    r12 = t336;

    // 0x14056e719: imul r12, rax
    r12 = t337;

    // 0x14056e71d: xor r12, qword ptr [rbp - 0x1e8]
    r12 = t338;

    // 0x14056e724: mov rax, qword ptr [rbp - 0x40]
    rax = v9723;

    // 0x14056e72b: mov rdi, rax
    rdi = v20046;

    // 0x14056e73f: mov r10, r15
    r10 = v18767;

    // 0x14056e749: mov rcx, r10
    rcx = v20077;

    // 0x14056e750: mov r8, r10
    r8 = v20077;

    // 0x14056e75e: add rdx, rsi
    rdx = v19962;

    // 0x14056e772: mov r10, r15
    r10 = v18767;

    // 0x14056e77c: mov rcx, r10
    rcx = v20140;

    // 0x14056e783: mov rax, r10
    rax = v20140;

    // 0x14056e7a1: mov r10, r15
    r10 = v18767;

    // 0x14056e7ab: mov rcx, r10
    rcx = v20198;

    // 0x14056e7b2: mov rbx, r10
    rbx = v20198;

    // 0x14056e7b9: shr rbx, cl
    rbx = v20213;

    // 0x14056e7e0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10294;

    // 0x14056e7e4: mov r8, r13
    r8 = v19433;

    // 0x14056e7ee: mov r13, r12
    r13 = v20037;

    // 0x14056e7f1: sub r13, r11
    r13 = t339;

    // 0x14056e7fb: sub r13, rdx
    r13 = t340;

    // 0x14056e808: add rsi, r13
    rsi = t341;

    // 0x14056e80f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v11987;

    // 0x14056e819: sub r13, rsi
    r13 = v20306;

    // 0x14056e826: add r13, rdi
    r13 = t342;

    // 0x14056e833: mov r14, r15
    r14 = v18767;

    // 0x14056e847: mov rcx, r14
    rcx = v20390;

    // 0x14056e84e: mov r10, r14
    r10 = v20390;

    // 0x14056e878: mov r8, rdi
    r8 = v20461;

    // 0x14056e88c: mov rcx, r15
    rcx = v20474;

    // 0x14056e893: mov rdi, r15
    rdi = v20474;

    // 0x14056e8a3: mov r14, r8
    r14 = v20505;

    // 0x14056e8b3: mov r8, r11
    r8 = v19966;

    // 0x14056e8c0: sub rdi, rsi
    rdi = v20553;

    // 0x14056e8c3: sub rdi, r13
    rdi = v20561;

    // 0x14056e8ec: mov r10, qword ptr [rbp - 0xf8]
    r10 = v10474;

    // 0x14056e8f3: xor r10, rdi
    r10 = v20603;

    // 0x14056e8fa: mov rcx, r10
    rcx = v20614;

    // 0x14056e901: mov rbx, r10
    rbx = v20614;

    // 0x14056e912: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9723;

    // 0x14056e92b: add r12, rbx
    r12 = t343;

    // 0x14056e92e: mov rbx, r14
    rbx = v20512;

    // 0x14056e939: sub r12, r8
    r12 = t344;

    // 0x14056e93c: mov rcx, r12
    rcx = v20709;

    // 0x14056e93f: sub rcx, rdx
    rcx = t345;

    // 0x14056e942: sub rcx, rsi
    rcx = v20719;

    // 0x14056e945: sub rcx, r13
    rcx = v20727;

    // 0x14056e948: sub rcx, rax
    rcx = v20735;

    // 0x14056e955: add r10, rcx
    r10 = t346;

    // 0x14056e95f: add rdx, rsi
    rdx = v20761;

    // 0x14056e962: add rdx, r13
    rdx = v20769;

    // 0x14056e965: add rdx, rax
    rdx = v20777;

    // 0x14056e975: mov rcx, qword ptr [rbp - 0x78]
    rcx = v20267;

    // 0x14056e985: mov r14, rdx
    r14 = v20814;

    // 0x14056e988: add rax, r10
    rax = v20795;

    // 0x14056e999: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9742;

    // 0x14056e9a0: or rdx, rax
    rdx = v20859;

    // 0x14056e9a3: mov rsi, qword ptr [rbp - 0x200]
    rsi = v10368;

    // 0x14056e9aa: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v10420;

    // 0x14056e9b1: sub rsi, r10
    rsi = t347;

    // 0x14056e9b4: or rbx, qword ptr [rbp - 0x68]
    rbx = v20330;

    // 0x14056e9bc: or rdx, rcx
    rdx = v20861;

    // 0x14056e9bf: mov r15, rcx
    r15 = v20803;

    // 0x14056e9c2: or rdx, r14
    rdx = v20898;

    // 0x14056e9c5: mov r13, r14
    r13 = v20825;

    // 0x14056e9c8: or rdx, rbx
    rdx = v20907;

    // 0x14056e9cb: imul rdx, rsi
    rdx = v20872;

    // 0x14056e9cf: add rdx, r10
    rdx = t348;

    // 0x14056e9e3: mov rax, qword ptr [rbp - 0x18]
    rax = v18485;

    // 0x14056e9e7: mov rdx, rax
    rdx = v20948;

    // 0x14056e9f0: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v19824;

    // 0x14056ea13: mov r11, qword ptr [rbp - 0x208]
    r11 = v10381;

    // 0x14056ea1a: lea rbx, [rsi + r11]
    rbx = t349;

    // 0x14056ea1e: imul r11, r10
    r11 = t350;

    // 0x14056ea22: mov r10, rbx
    r10 = v20989;

    // 0x14056ea29: sub rsi, r10
    rsi = v20983;

    // 0x14056ea2c: add r11, rsi
    r11 = t351;

    // 0x14056ea2f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v12993;

    // 0x14056ea33: imul r11, rdi
    r11 = v21009;

    // 0x14056ea37: add r10, r11
    r10 = v21019;

    // 0x14056ea3a: add rdx, r10
    rdx = t352;

    // 0x14056ea3d: sub rbx, r10
    rbx = t353;

    // 0x14056ea40: mov r8, qword ptr [rbp - 0xf8]
    r8 = v10474;

    // 0x14056ea47: add rsi, r8
    rsi = v21001;

    // 0x14056ea4a: sub rsi, r11
    rsi = t354;

    // 0x14056ea4d: mov r10, rbx
    r10 = v21039;

    // 0x14056ea50: mov r14, qword ptr [rbp - 0xa8]
    r14 = v20046;

    // 0x14056ea5b: add rdx, r10
    rdx = v21031;

    // 0x14056ea5e: sub rsi, r10
    rsi = v21057;

    // 0x14056ea61: sub rbx, r10
    rbx = v21039;

    // 0x14056ea68: add rdx, rsi
    rdx = v21073;

    // 0x14056ea6b: sub rbx, rsi
    rbx = v21089;

    // 0x14056ea6e: mov rax, qword ptr [rbp - 0x20]
    rax = v20880;

    // 0x14056ea72: mov rsi, rax
    rsi = v21117;

    // 0x14056ea75: or rsi, r13
    rsi = v20914;

    // 0x14056ea83: add rbx, rdx
    rbx = v21101;

    // 0x14056ea86: mov r10, qword ptr [rbp - 0x120]
    r10 = v13201;

    // 0x14056ea8d: mov r11, qword ptr [rbp - 0x198]
    r11 = v13432;

    // 0x14056ea94: add r10, r11
    r10 = v21153;

    // 0x14056ea97: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v13441;

    // 0x14056ea9e: add rdx, rdx
    rdx = v21163;

    // 0x14056eaa1: mov rsi, r10
    rsi = v21155;

    // 0x14056eaa4: sub rsi, rdx
    rsi = v21173;

    // 0x14056eac6: or rsi, rdx
    rsi = v21225;

    // 0x14056eae5: mov r15, qword ptr [rbp - 0x220]
    r15 = v10407;

    // 0x14056eaec: lea rdx, [r10 + r15]
    rdx = v21251;

    // 0x14056eaf0: imul r15, r11
    r15 = t355;

    // 0x14056eaf4: add r15, r10
    r15 = v21255;

    // 0x14056eaf7: mov r10, rdx
    r10 = v21253;

    // 0x14056eafe: add rsi, r10
    rsi = v21269;

    // 0x14056eb01: sub r15, r10
    r15 = v21259;

    // 0x14056eb04: sub rdx, r10
    rdx = v21253;

    // 0x14056eb07: imul r15, rdi
    r15 = v21281;

    // 0x14056eb0b: add rsi, r15
    rsi = v21297;

    // 0x14056eb0e: sub rdx, r15
    rdx = t356;

    // 0x14056eb11: mov r11, rax
    r11 = v21117;

    // 0x14056eb14: mov rax, qword ptr [rbp - 0x78]
    rax = v20267;

    // 0x14056eb18: or r11, rax
    r11 = v21319;

    // 0x14056eb1b: mov rcx, r14
    rcx = v21067;

    // 0x14056eb1e: mov r10, r14
    r10 = v21067;

    // 0x14056eb21: or r10, r13
    r10 = v20914;

    // 0x14056eb24: or r10, r11
    r10 = v21321;

    // 0x14056eb2b: add rdx, rsi
    rdx = v21301;

    // 0x14056eb2e: mov r15, qword ptr [rbp - 0x240]
    r15 = v9710;

    // 0x14056eb35: sub r15, r8
    r15 = v21358;

    // 0x14056eb3a: mov r10, qword ptr [rbp - 0x210]
    r10 = v10805;

    // 0x14056eb41: or r10, qword ptr [rbp - 0x218]
    r10 = v10725;

    // 0x14056eb4c: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v12931;

    // 0x14056eb64: mov rdi, qword ptr [rbp - 0x90]
    rdi = v19661;

    // 0x14056eb72: mov r13d, dword ptr [rdi + r13]
    r13 = t357;

    // 0x14056eb76: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v9442;

    // 0x14056eb7d: mov r14, qword ptr [rbp - 0x38]
    r14 = v20827;

    // 0x14056eb84: mov r14, qword ptr [rbp - 0x100]
    r14 = v20927;

    // 0x14056ebad: mov r14, rcx
    r14 = v21328;

    // 0x14056ebb0: mov r10, r15
    r10 = v21360;

    // 0x14056ebc1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11415;

    // 0x14056ebcc: add r8, rsi
    r8 = v21500;

    // 0x14056ebcf: sub rdx, r8
    rdx = v21508;

    // 0x14056ebd6: add rsi, rdx
    rsi = v21528;

    // 0x14056ebd9: sub r10, rsi
    r10 = v21498;

    // 0x14056ebeb: imul rax, r13
    rax = t358;

    // 0x14056ebef: add rdx, r8
    rdx = v21512;

    // 0x14056ebf2: sub rax, rdx
    rax = v21554;

    // 0x14056ebf5: sub rax, r10
    rax = v21566;

    // 0x14056ebf8: add rdx, r10
    rdx = v21548;

    // 0x14056ebfb: mov r8, qword ptr [rbp - 0xc8]
    r8 = v20914;

    // 0x14056ec06: add rdx, rax
    rdx = v21592;

    // 0x14056ec09: mov rbx, qword ptr [rbp - 0x228]
    rbx = v10446;

    // 0x14056ec10: mov r13, qword ptr [rbp - 0x130]
    r13 = v12073;

    // 0x14056ec17: sub r13, rbx
    r13 = v21606;

    // 0x14056ec1a: mov r10, qword ptr [rbp - 0x230]
    r10 = v10433;

    // 0x14056ec21: mov r15, qword ptr [rbp - 0x1d0]
    r15 = v12092;

    // 0x14056ec28: sbb r15, r10
    r15 = v21618;

    // 0x14056ec2b: mov eax, dword ptr [rbp - 0x9c]
    rax = t359;

    // 0x14056ec34: mov rsi, qword ptr [rbp - 0x138]
    rsi = v10258;

    // 0x14056ec3b: and esi, dword ptr [rbp - 0xa0]
    rsi = t360;

    // 0x14056ec4d: mov rax, r13
    rax = v21608;

    // 0x14056ec54: add rax, rbx
    rax = v21604;

    // 0x14056ec8b: mov r15, qword ptr [rbp - 0x238]
    r15 = v10459;

    // 0x14056ec92: lea rax, [rsi + r15]
    rax = v21740;

    // 0x14056ec96: imul r15, r10
    r15 = t361;

    // 0x14056ec9e: sub rsi, r9
    rsi = v21730;

    // 0x14056eca1: add r15, rsi
    r15 = v21744;

    // 0x14056eca4: imul r15, qword ptr [rbp - 0x60]
    r15 = v21760;

    // 0x14056ecb7: add r10, rsi
    r10 = v21774;

    // 0x14056ecba: sub r10, r15
    r10 = t362;

    // 0x14056ecc7: add rbx, r10
    rbx = t363;

    // 0x14056ecca: sub rax, r9
    rax = v21742;

    // 0x14056eccd: sub rax, r15
    rax = t364;

    // 0x14056ecd4: sub rax, rbx
    rax = v21815;

    // 0x14056ecdb: add rsi, qword ptr [rbp - 8]
    rsi = v19357;

    // 0x14056ecdf: sub rsi, r15
    rsi = t365;

    // 0x14056ece2: sub rsi, rbx
    rsi = v21847;

    // 0x14056ece5: sub rsi, rax
    rsi = v21855;

    // 0x14056ecf2: add r10, rsi
    r10 = t366;

    // 0x14056ecf5: add r9, rcx
    r9 = v21736;

    // 0x14056ecf8: add r9, r15
    r9 = v21768;

    // 0x14056ecfb: add r9, rbx
    r9 = v21889;

    // 0x14056ecfe: add r9, rax
    r9 = v21897;

    // 0x14056ed01: mov r11, r8
    r11 = v21590;

    // 0x14056ed08: add r9, r10
    r9 = v21905;

    // 0x14056ed23: mov rcx, qword ptr [rbp - 0x98]
    rcx = v19944;

    // 0x14056ed2a: imul rax, rcx
    rax = v21940;

    // 0x14056ed2e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v20287;

    // 0x14056ed35: sub rsi, rax
    rsi = t367;

    // 0x14056ed42: add rdx, rsi
    rdx = t368;

    // 0x14056ed45: mov r10, qword ptr [rbp - 0x78]
    r10 = v20267;

    // 0x14056ed4d: sub rsi, rdx
    rsi = v21956;

    // 0x14056ed5a: add rsi, r8
    rsi = t369;

    // 0x14056ed5d: mov r9, qword ptr [rbp - 0x68]
    r9 = v20330;

    // 0x14056ed65: sub r12, rax
    r12 = t370;

    // 0x14056ed68: sub r12, rdx
    r12 = v22004;

    // 0x14056ed6b: sub r12, rsi
    r12 = v22012;

    // 0x14056ed6e: mov r8, rsi
    r8 = v22000;

    // 0x14056ed7b: add rsi, r12
    rsi = t371;

    // 0x14056ed85: add rax, rdx
    rax = v22040;

    // 0x14056ed88: add rax, r8
    rax = v22048;

    // 0x14056ed9c: add rdx, rsi
    rdx = v22066;

    // 0x14056edb0: imul rax, rcx
    rax = v22097;

    // 0x14056edbe: imul rsi, rcx
    rsi = v22103;

    // 0x14056edd3: sub rsi, rdx
    rsi = v22105;

    // 0x14056ede7: sub rsi, r8
    rsi = v22123;

    // 0x14056edea: mov rcx, r9
    rcx = v21998;

    // 0x14056edf1: sub rsi, rcx
    rsi = v22145;

    // 0x14056ee06: sub rsi, r9
    rsi = v22159;

    // 0x14056ee21: add rax, rdx
    rax = v22203;

    // 0x14056ee24: add rax, r8
    rax = v22211;

    // 0x14056ee27: add rax, rcx
    rax = v22219;

    // 0x14056ee2a: add rax, r9
    rax = v22227;

    // 0x14056ee2d: add rax, r10
    rax = v22235;

    // 0x14056ee41: mov r12, rdi
    r12 = v21416;

    // 0x14056ee4b: pop rbp
    rbp = v9681;

    // 0x141cd2445: mov rbp, rsp
    rbp = v22284;

    // 0x141cd2448: sub rsp, 0xf0
    rsp = 0x7fff001fed40;

    // 0x141cd244f: mov rax, qword ptr [r12]
    rax = v21418;

    // 0x141cd2457: mov rax, qword ptr [r12 + 8]
    rax = v21431;

    // 0x141cd2460: mov rax, qword ptr [r12 + 0x30]
    rax = v21143;

    // 0x141cd2469: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141cd2471: mov r9, qword ptr [r12 + 0x198]
    r9 = v22078;

    // 0x141cd24b9: imul rsi, rdx
    rsi = v22407;

    // 0x141cd2507: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141cd2517: add rax, r8
    rax = v22528;

    // 0x141cd251a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141cd2526: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v21350;

    // 0x141cd2535: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v21596;

    // 0x141cd2544: mov rcx, qword ptr [r12 + 0x128]
    rcx = v9400;

    // 0x141cd2553: mov rcx, qword ptr [r12 + 0x170]
    rcx = v21919;

    // 0x141cd2577: mov r8, rdi
    r8 = v22628;

    // 0x141cd257a: xor r8, rax
    r8 = v22630;

    // 0x141cd2581: mov rcx, r8
    rcx = v22641;

    // 0x141cd2588: mov rsi, r8
    rsi = v22641;

    // 0x141cd259f: mov r11, rdi
    r11 = v22628;

    // 0x141cd25a2: xor r11, r10
    r11 = v22677;

    // 0x141cd25a9: mov rcx, r11
    rcx = v22688;

    // 0x141cd25b0: mov r8, r11
    r8 = v22688;

    // 0x141cd25d2: mov r10, rdi
    r10 = v22628;

    // 0x141cd25d5: xor r10, rax
    r10 = v22739;

    // 0x141cd25dc: mov rcx, r10
    rcx = v22750;

    // 0x141cd25e3: mov r11, r10
    r11 = v22750;

    // 0x141cd263b: or r8, rcx
    r8 = v22781;

    // 0x141cd264b: mov r11, rdi
    r11 = v22628;

    // 0x141cd264e: xor r11, r8
    r11 = v22871;

    // 0x141cd2655: mov rcx, r11
    rcx = v22882;

    // 0x141cd265c: mov r14, r11
    r14 = v22882;

    // 0x141cd26bd: mov r12, rdi
    r12 = v22628;

    // 0x141cd26c0: xor r12, r11
    r12 = v22990;

    // 0x141cd26c7: mov rcx, r12
    rcx = v23012;

    // 0x141cd26ce: mov r10, r12
    r10 = v23012;

    // 0x141cd26e2: mov rbx, rdi
    rbx = v22628;

    // 0x141cd26e5: xor rbx, rdx
    rbx = v23041;

    // 0x141cd26ec: mov rcx, rbx
    rcx = v23052;

    // 0x141cd26f3: mov r9, rbx
    r9 = v23052;

    // 0x141cd2707: imul r9, rdx
    r9 = 0xa0dd3f78a46ad18a;

    // 0x141cd2725: mov r11, rdi
    r11 = v22628;

    // 0x141cd2728: xor r11, r10
    r11 = v23119;

    // 0x141cd272f: mov rcx, r11
    rcx = v23130;

    // 0x141cd2736: mov rbx, r11
    rbx = v23130;

    // 0x141cd2757: mov r12, qword ptr [rbp - 8]
    r12 = v22943;

    // 0x141cd275b: imul r8, r12
    r8 = v22970;

    // 0x141cd2762: or rcx, rdx
    rcx = v23112;

    // 0x141cd2773: mov rbx, rdi
    rbx = v22628;

    // 0x141cd2776: xor rbx, rdx
    rbx = v23208;

    // 0x141cd277d: mov rcx, rbx
    rcx = v23219;

    // 0x141cd2784: mov r10, rbx
    r10 = v23219;

    // 0x141cd2795: mov rcx, r9
    rcx = v23099;

    // 0x141cd27b3: imul r15, rcx
    r15 = v22982;

    // 0x141cd27b7: mov r11, rcx
    r11 = v23282;

    // 0x141cd27db: mov r15, qword ptr [rbp - 0x30]
    r15 = v22375;

    // 0x141cd27e3: sub rax, rcx
    rax = v23337;

    // 0x141cd27e6: add r13, rcx
    r13 = v23345;

    // 0x141cd27ee: add r13, rax
    r13 = v23367;

    // 0x141cd2802: mov r13, qword ptr [rbp - 0x20]
    r13 = v22347;

    // 0x141cd2837: imul rdx, r15
    rdx = v23428;

    // 0x141cd284f: mov rdx, rdi
    rdx = v22628;

    // 0x141cd2852: xor rdx, rax
    rdx = v23477;

    // 0x141cd2859: mov rcx, rdx
    rcx = v23488;

    // 0x141cd2860: mov r8, rdx
    r8 = v23488;

    // 0x141cd2874: mov rbx, r8
    rbx = v23528;

    // 0x141cd2885: mov rsi, rdi
    rsi = v22628;

    // 0x141cd2888: mov r8, rdi
    r8 = v22628;

    // 0x141cd288b: xor rsi, rdx
    rsi = v23548;

    // 0x141cd2892: mov rcx, rsi
    rcx = v23561;

    // 0x141cd2899: mov rax, rsi
    rax = v23561;

    // 0x141cd28c4: mov r10, r8
    r10 = v23552;

    // 0x141cd28c7: mov rsi, r8
    rsi = v23552;

    // 0x141cd28ca: xor rsi, rdx
    rsi = v23617;

    // 0x141cd28d1: mov rcx, rsi
    rcx = v23630;

    // 0x141cd28d8: mov r8, rsi
    r8 = v23630;

    // 0x141cd2906: imul rdx, r12
    rdx = v23688;

    // 0x141cd291d: mov r8, r10
    r8 = v23619;

    // 0x141cd2920: mov rbx, r10
    rbx = v23619;

    // 0x141cd2923: xor r8, rdi
    r8 = v23716;

    // 0x141cd292a: mov rcx, r8
    rcx = v23729;

    // 0x141cd2931: mov r10, r8
    r10 = v23729;

    // 0x141cd295c: mov r8, rcx
    r8 = v23790;

    // 0x141cd296d: mov rdi, rbx
    rdi = v23720;

    // 0x141cd2974: xor rdi, rsi
    rdi = v23810;

    // 0x141cd297b: mov rcx, rdi
    rcx = v23832;

    // 0x141cd2982: mov r10, rdi
    r10 = v23832;

    // 0x141cd2993: xor r10, rax
    r10 = 0x504162062df1c270;

    // 0x141cd299a: mov rax, r10
    rax = v23872;

    // 0x141cd29b1: add r14, rdx
    r14 = v23696;

    // 0x141cd29c1: imul rax, qword ptr [rbp - 0x68]
    rax = t372;

    // 0x141cd29c6: movabs rdi, 0x5774945b6e6caca9
    rdi = 0x5774945b6e6caca9;

    // 0x141cd29d0: mov rdx, rax
    rdx = v23931;

    // 0x141cd29d3: xor rdx, rdi
    rdx = t373;

    // 0x141cd29d6: imul rdx, rdi
    rdx = t374;

    // 0x141cd29da: mov rcx, rdx
    rcx = v23946;

    // 0x141cd29dd: shr rcx, 0x3c
    rcx = t375;

    // 0x141cd29e1: mov rsi, rdx
    rsi = v23946;

    // 0x141cd29e4: shr rsi, 0x20
    rsi = t376;

    // 0x14042d6a4: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x14042d6a9;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t384;
    *(uint8_t*)0x7fff001fee76 = t385;
    *(uint8_t*)0x7fff001fee75 = t386;
    *(uint8_t*)0x7fff001fee74 = t387;
    *(uint8_t*)0x7fff001fee73 = t388;
    *(uint8_t*)0x7fff001fee72 = t389;
    *(uint8_t*)0x7fff001fee71 = t390;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t391;
    *(uint8_t*)0x7fff001fee96 = t392;
    *(uint8_t*)0x7fff001fee95 = t393;
    *(uint8_t*)0x7fff001fee94 = t394;
    *(uint8_t*)0x7fff001fee93 = t395;
    *(uint8_t*)0x7fff001fee92 = t396;
    *(uint8_t*)0x7fff001fee91 = t397;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t398;
    *(uint8_t*)0x7fff001feece = t399;
    *(uint8_t*)0x7fff001feecd = t400;
    *(uint8_t*)0x7fff001feecc = t401;
    *(uint8_t*)0x7fff001feecb = t402;
    *(uint8_t*)0x7fff001feeca = t403;
    *(uint8_t*)0x7fff001feec9 = t404;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t405;
    *(uint8_t*)0x7fff001fee26 = t406;
    *(uint8_t*)0x7fff001fee25 = t407;
    *(uint8_t*)0x7fff001fee24 = t408;
    *(uint8_t*)0x7fff001fee23 = t409;
    *(uint8_t*)0x7fff001fee22 = t410;
    *(uint8_t*)0x7fff001fee21 = t411;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t412;
    *(uint8_t*)0x7fff001fef2e = t413;
    *(uint8_t*)0x7fff001fef2d = t414;
    *(uint8_t*)0x7fff001fef2c = t415;
    *(uint8_t*)0x7fff001fef2b = t416;
    *(uint8_t*)0x7fff001fef2a = t417;
    *(uint8_t*)0x7fff001fef29 = t418;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t419;
    *(uint8_t*)0x7fff001fef3e = t420;
    *(uint8_t*)0x7fff001fef3d = t421;
    *(uint8_t*)0x7fff001fef3c = t422;
    *(uint8_t*)0x7fff001fef3b = t423;
    *(uint8_t*)0x7fff001fef3a = t424;
    *(uint8_t*)0x7fff001fef39 = t425;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t426;
    *(uint8_t*)0x7fff001fef46 = t427;
    *(uint8_t*)0x7fff001fef45 = t428;
    *(uint8_t*)0x7fff001fef44 = t429;
    *(uint8_t*)0x7fff001fef43 = t430;
    *(uint8_t*)0x7fff001fef42 = t431;
    *(uint8_t*)0x7fff001fef41 = t432;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t433;
    *(uint8_t*)0x7fff001fef66 = t434;
    *(uint8_t*)0x7fff001fef65 = t435;
    *(uint8_t*)0x7fff001fef64 = t436;
    *(uint8_t*)0x7fff001fef63 = t437;
    *(uint8_t*)0x7fff001fef62 = t438;
    *(uint8_t*)0x7fff001fef61 = t439;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t440;
    *(uint8_t*)0x7fff001fef96 = t441;
    *(uint8_t*)0x7fff001fef95 = t442;
    *(uint8_t*)0x7fff001fef94 = t443;
    *(uint8_t*)0x7fff001fef93 = t444;
    *(uint8_t*)0x7fff001fef92 = t445;
    *(uint8_t*)0x7fff001fef91 = t446;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t447;
    *(uint8_t*)0x7fff001fef9e = t448;
    *(uint8_t*)0x7fff001fef9d = t449;
    *(uint8_t*)0x7fff001fef9c = t450;
    *(uint8_t*)0x7fff001fef9b = t451;
    *(uint8_t*)0x7fff001fef9a = t452;
    *(uint8_t*)0x7fff001fef99 = t453;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t454;
    *(uint8_t*)0x7fff001fefb6 = t455;
    *(uint8_t*)0x7fff001fefb5 = t456;
    *(uint8_t*)0x7fff001fefb4 = t457;
    *(uint8_t*)0x7fff001fefb3 = t458;
    *(uint8_t*)0x7fff001fefb2 = t459;
    *(uint8_t*)0x7fff001fefb1 = t460;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042d6b3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429c78bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429c78cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140961750: push rbp
    *(uint8_t*)0x7fff001fee37 = t433;
    *(uint8_t*)0x7fff001fee36 = t434;
    *(uint8_t*)0x7fff001fee35 = t435;
    *(uint8_t*)0x7fff001fee34 = t436;
    *(uint8_t*)0x7fff001fee33 = t437;
    *(uint8_t*)0x7fff001fee32 = t438;
    *(uint8_t*)0x7fff001fee31 = t439;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14096176f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa880790f3688de3e;

    // 0x140961784: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa880790f3688de3d;

    // 0x14096178d: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v2832;

    // 0x1409617a0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x66ba8cefec868b98;

    // 0x1409617a6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2864;

    // 0x140961838: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t461;
    *(uint8_t*)0x7fff001fedfe = t462;
    *(uint8_t*)0x7fff001fedfd = t463;
    *(uint8_t*)0x7fff001fedfc = t464;
    *(uint8_t*)0x7fff001fedfb = t465;
    *(uint8_t*)0x7fff001fedfa = t466;
    *(uint8_t*)0x7fff001fedf9 = t467;
    *(uint64_t*)0x7fff001fedf8 = v2999;

    // 0x14096183c: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14096184b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t468;
    *(uint8_t*)0x7fff001fedee = t469;
    *(uint8_t*)0x7fff001feded = t470;
    *(uint8_t*)0x7fff001fedec = t471;
    *(uint8_t*)0x7fff001fedeb = t472;
    *(uint8_t*)0x7fff001fedea = t473;
    *(uint8_t*)0x7fff001fede9 = t474;
    *(uint64_t*)0x7fff001fede8 = v3029;

    // 0x140961853: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3048;

    // 0x14096185f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t475;
    *(uint8_t*)0x7fff001fee16 = t476;
    *(uint8_t*)0x7fff001fee15 = t477;
    *(uint8_t*)0x7fff001fee14 = t478;
    *(uint8_t*)0x7fff001fee13 = t479;
    *(uint8_t*)0x7fff001fee12 = t480;
    *(uint8_t*)0x7fff001fee11 = t481;
    *(uint64_t*)0x7fff001fee10 = v3061;

    // 0x140961868: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t482;
    *(uint8_t*)0x7fff001fecf6 = t483;
    *(uint8_t*)0x7fff001fecf5 = t484;
    *(uint8_t*)0x7fff001fecf4 = t485;
    *(uint8_t*)0x7fff001fecf3 = t486;
    *(uint8_t*)0x7fff001fecf2 = t487;
    *(uint8_t*)0x7fff001fecf1 = t488;
    *(uint64_t*)0x7fff001fecf0 = v3074;

    // 0x140961877: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t489;
    *(uint8_t*)0x7fff001fed9e = t490;
    *(uint8_t*)0x7fff001fed9d = t491;
    *(uint8_t*)0x7fff001fed9c = t492;
    *(uint8_t*)0x7fff001fed9b = t493;
    *(uint8_t*)0x7fff001fed9a = t494;
    *(uint8_t*)0x7fff001fed99 = t495;
    *(uint64_t*)0x7fff001fed98 = v3087;

    // 0x140961886: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t496;
    *(uint8_t*)0x7fff001fed96 = t497;
    *(uint8_t*)0x7fff001fed95 = t498;
    *(uint8_t*)0x7fff001fed94 = t499;
    *(uint8_t*)0x7fff001fed93 = t500;
    *(uint8_t*)0x7fff001fed92 = t501;
    *(uint8_t*)0x7fff001fed91 = t502;
    *(uint64_t*)0x7fff001fed90 = v3100;

    // 0x140961895: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3113;

    // 0x1409618a4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t503;
    *(uint8_t*)0x7fff001fedb6 = t504;
    *(uint8_t*)0x7fff001fedb5 = t505;
    *(uint8_t*)0x7fff001fedb4 = t506;
    *(uint8_t*)0x7fff001fedb3 = t507;
    *(uint8_t*)0x7fff001fedb2 = t508;
    *(uint8_t*)0x7fff001fedb1 = t509;
    *(uint64_t*)0x7fff001fedb0 = v3126;

    // 0x1409618b0: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v3139;

    // 0x1409618bf: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t510;
    *(uint8_t*)0x7fff001fed66 = t511;
    *(uint8_t*)0x7fff001fed65 = t512;
    *(uint8_t*)0x7fff001fed64 = t513;
    *(uint8_t*)0x7fff001fed63 = t514;
    *(uint8_t*)0x7fff001fed62 = t515;
    *(uint8_t*)0x7fff001fed61 = t516;
    *(uint64_t*)0x7fff001fed60 = v3152;

    // 0x140961a37: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v3592;

    // 0x140961a55: mov qword ptr [r8 + rsi], r10
    *(uint64_t*)0x7fff001fed70 = v3612;

    // 0x140961a5c: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v3612;

    // 0x140961aa6: mov word ptr [r8 + rsi], bx
    *(uint16_t*)0x7fff001fed70 = 0x571a;

    // 0x140961b02: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3754;

    // 0x140961b26: mov qword ptr [r10 + r8], r14
    *(uint64_t*)0x7fff001fed70 = v3633;

    // 0x140961b2a: movdqu xmmword ptr [rdi + rsi], xmm0
    *(uint128_t*)0x7fff001fed70 = 0xffffffffffffffff831ef732c2a99942;

    // 0x140961b4c: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2813;

    // 0x140961c3f: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4129;

    // 0x140961c86: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4281;

    // 0x140961cbc: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v4235;

    // 0x140961cd7: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4372;

    // 0x140961ce8: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4394;

    // 0x140961d45: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v2973;

    // 0x140961d6b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4568;

    // 0x140961da7: cmp r11, r8
    *(bytes<0>*)<sym> = t517;

    // 0x140961daa: adc eax, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x140961dc1: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4456;

    // 0x140961e3a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4822;

    // 0x140961e48: cmp r13, r8
    *(bytes<0>*)<sym> = t519;

    // 0x140961e4b: adc eax, r10d
    *(bytes<0>*)<sym> = t520;

    // 0x140961e58: imul eax, dword ptr [rbp - 0xd0], 0x738bb1c5
    *(bytes<0>*)<sym> = t521;

    // 0x140961e64: and edx, eax
    *(bytes<0>*)<sym> = t522;

    // 0x140961e66: lea r11d, [rsi + rax]
    *(bytes<0>*)<sym> = t523;

    // 0x140961e70: sub r11d, edx
    *(bytes<0>*)<sym> = t524;

    // 0x140961e73: sub r11d, edx
    *(bytes<0>*)<sym> = t525;

    // 0x140961e85: and r15d, edi
    *(bytes<0>*)<sym> = t526;

    // 0x140961e88: and r11d, edi
    *(bytes<0>*)<sym> = t527;

    // 0x140961e9d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t528;
    *(uint8_t*)0x7fff001fed0e = t529;
    *(uint8_t*)0x7fff001fed0d = t530;
    *(uint8_t*)0x7fff001fed0c = t531;
    *(uint8_t*)0x7fff001fed0b = t532;
    *(uint8_t*)0x7fff001fed0a = t533;
    *(uint8_t*)0x7fff001fed09 = t534;
    *(uint64_t*)0x7fff001fed08 = v4915;

    // 0x140961ea4: shr r14d, 0xb
    *(bytes<0>*)<sym> = t535;

    // 0x140961ea8: add r12d, r14d
    *(bytes<0>*)<sym> = t536;

    // 0x140961eae: shr r8d, 0xa
    *(bytes<0>*)<sym> = t537;

    // 0x140961eb4: cmp r10w, r15w
    *(bytes<0>*)<sym> = t538;

    // 0x140961ebe: cmp r11w, r15w
    *(bytes<0>*)<sym> = t539;

    // 0x140961ec6: add r12d, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x140961ecc: and r15d, edi
    *(bytes<0>*)<sym> = t541;

    // 0x140961ecf: sub r12d, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x140961ed2: sub r12d, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x140961ed5: and edi, r12d
    *(bytes<0>*)<sym> = t544;

    // 0x140961ed8: shl r12d, 0xb
    *(bytes<0>*)<sym> = t545;

    // 0x140961edc: or r12d, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x140961ee5: shr r11d, 0x16
    *(bytes<0>*)<sym> = t547;

    // 0x140961ee9: shr edx, 0x15
    *(bytes<0>*)<sym> = t548;

    // 0x140961eee: cmp bx, r15w
    *(bytes<0>*)<sym> = t549;

    // 0x140961ef5: add r14d, ecx
    *(bytes<0>*)<sym> = t550;

    // 0x140961efa: test r14d, 0x7ff
    *(bytes<0>*)<sym> = t551;

    // 0x140961f04: and ebx, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x140961f06: or ebx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x140961f0a: cmp di, r15w
    *(bytes<0>*)<sym> = t554;

    // 0x140961f11: add r8d, r10d
    *(bytes<0>*)<sym> = t555;

    // 0x140961f14: neg r8d
    *(bytes<0>*)<sym> = t556;

    // 0x140961f19: test r8d, 0x7ff
    *(bytes<0>*)<sym> = t557;

    // 0x140961f23: and ecx, r10d
    *(bytes<0>*)<sym> = t558;

    // 0x140961f26: or ecx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x140961f28: add ecx, edx
    *(bytes<0>*)<sym> = t560;

    // 0x140961f2a: add r11d, esi
    *(bytes<0>*)<sym> = t561;

    // 0x140961f2d: add r11d, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x140961f30: sub r11d, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x140961f33: shl r11d, 0x16
    *(bytes<0>*)<sym> = t564;

    // 0x140961f3c: and r12d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x140961f3f: or r12d, r11d
    *(bytes<0>*)<sym> = t566;

    // 0x140962014: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t567;
    *(uint8_t*)0x7fff001fedce = t568;
    *(uint8_t*)0x7fff001fedcd = t569;
    *(uint8_t*)0x7fff001fedcc = t570;
    *(uint8_t*)0x7fff001fedcb = t571;
    *(uint8_t*)0x7fff001fedca = t572;
    *(uint8_t*)0x7fff001fedc9 = t573;
    *(uint64_t*)0x7fff001fedc8 = v5478;

    // 0x140962073: cmp r14, rcx
    *(bytes<0>*)<sym> = t574;

    // 0x14096207f: and edi, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x140962085: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t576;
    *(uint8_t*)0x7fff001fedde = t577;
    *(uint8_t*)0x7fff001feddd = t578;
    *(uint8_t*)0x7fff001feddc = t579;
    *(uint8_t*)0x7fff001feddb = t580;
    *(uint8_t*)0x7fff001fedda = t581;
    *(uint8_t*)0x7fff001fedd9 = t582;
    *(uint64_t*)0x7fff001fedd8 = v5677;

    // 0x14096208c: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t583;
    *(uint8_t*)0x7fff001fee06 = t584;
    *(uint8_t*)0x7fff001fee05 = t585;
    *(uint8_t*)0x7fff001fee04 = t586;
    *(uint8_t*)0x7fff001fee03 = t587;
    *(uint8_t*)0x7fff001fee02 = t588;
    *(uint8_t*)0x7fff001fee01 = t589;
    *(uint64_t*)0x7fff001fee00 = v5699;

    // 0x14096212c: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v5893;

    // 0x140962176: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v5985;

    // 0x1409621b7: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v6057;

    // 0x14096226a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6266;

    // 0x14096227c: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v6283;

    // 0x14096229a: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v6319;

    // 0x1409622d4: mov dword ptr [r13 + rcx], r12d
    *(uint8_t*)0x7fff001fed73 = t590;
    *(uint8_t*)0x7fff001fed72 = t591;
    *(uint8_t*)0x7fff001fed71 = t592;
    *(uint32_t*)0x7fff001fed70 = v5327;

    // 0x1409622f2: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6417;

    // 0x140962327: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v6479;

    // 0x1409623b1: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6653;

    // 0x1409623de: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6710;

    // 0x140962424: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v6797;

    // 0x14096246f: cmp r15, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x140962476: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v6901;

    // 0x14096248f: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6920;

    // 0x1409624c2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t594;
    *(uint8_t*)0x7fff001fed46 = t595;
    *(uint8_t*)0x7fff001fed45 = t596;
    *(uint8_t*)0x7fff001fed44 = t597;
    *(uint8_t*)0x7fff001fed43 = t598;
    *(uint8_t*)0x7fff001fed42 = t599;
    *(uint8_t*)0x7fff001fed41 = t600;
    *(uint64_t*)0x7fff001fed40 = v6991;

    // 0x1409624e7: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v7035;

    // 0x14096252b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t601;
    *(uint8_t*)0x7fff001fedb6 = t602;
    *(uint8_t*)0x7fff001fedb5 = t603;
    *(uint8_t*)0x7fff001fedb4 = t604;
    *(uint8_t*)0x7fff001fedb3 = t605;
    *(uint8_t*)0x7fff001fedb2 = t606;
    *(uint8_t*)0x7fff001fedb1 = t607;
    *(uint64_t*)0x7fff001fedb0 = v7121;

    // 0x14096253f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7158;

    // 0x14096260f: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v7394;

    // 0x140962654: mov qword ptr [r12 + rcx], r10
    *(uint64_t*)0x7fff001fed70 = v7469;

    // 0x14096266f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x148875de005d3c27;

    // 0x1409626b1: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v7583;

    // 0x1409626e3: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v7530;

    // 0x1409627ad: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v7921;

    // 0x1409627c2: mov esi, r12d
    *(bytes<0>*)<sym> = t608;

    // 0x1409627c5: and esi, 0x1d1779
    *(bytes<0>*)<sym> = t609;

    // 0x1409627cb: add esi, esi
    *(bytes<0>*)<sym> = t610;

    // 0x1409627d2: lea r9d, [r12 + rdi]
    *(bytes<0>*)<sym> = t611;

    // 0x1409627db: and r9d, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x1409627de: neg esi
    *(bytes<0>*)<sym> = t613;

    // 0x1409627e0: lea eax, [r12 + rsi]
    *(bytes<0>*)<sym> = t614;

    // 0x1409627e4: add eax, 0x3d1779
    *(bytes<0>*)<sym> = t615;

    // 0x1409627e9: and eax, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x1409627f9: and esi, 0x328311
    *(bytes<0>*)<sym> = t617;

    // 0x140962801: cmp r9d, edi
    *(bytes<0>*)<sym> = t618;

    // 0x140962809: cmp eax, r9d
    *(bytes<0>*)<sym> = t619;

    // 0x140962828: mov qword ptr [r9 + r11], r10
    *(uint64_t*)0x7fff001fecd8 = v8079;

    // 0x14096282c: add r8d, ebx
    *(bytes<0>*)<sym> = t620;

    // 0x140962835: lea r9d, [r8 + r10]
    *(bytes<0>*)<sym> = t621;

    // 0x14096283c: and r11d, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x14096283f: sub r9d, esi
    *(bytes<0>*)<sym> = t623;

    // 0x140962842: sub r9d, edi
    *(bytes<0>*)<sym> = t624;

    // 0x140962845: and ecx, r9d
    *(bytes<0>*)<sym> = t625;

    // 0x14096285a: and r12d, 0x58c8d
    *(bytes<0>*)<sym> = t626;

    // 0x140962864: cmp r11d, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x14096286e: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t628;

    // 0x140962879: and r10d, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x14096287c: or r10d, r14d
    *(bytes<0>*)<sym> = t630;

    // 0x140962881: cmp ecx, r11d
    *(bytes<0>*)<sym> = t631;

    // 0x140962887: add esi, edi
    *(bytes<0>*)<sym> = t632;

    // 0x140962889: neg esi
    *(bytes<0>*)<sym> = t633;

    // 0x14096288e: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t634;

    // 0x140962898: and r8d, edi
    *(bytes<0>*)<sym> = t635;

    // 0x14096289b: or r8d, ebx
    *(bytes<0>*)<sym> = t636;

    // 0x14096289e: add r8d, r12d
    *(bytes<0>*)<sym> = t637;

    // 0x1409628a1: add r10d, r9d
    *(bytes<0>*)<sym> = t638;

    // 0x1409628a4: sub r10d, r8d
    *(bytes<0>*)<sym> = t639;

    // 0x1409628a7: add r10d, 0x2c646
    *(bytes<0>*)<sym> = t640;

    // 0x1409628c2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t641;
    *(uint8_t*)0x7fff001fedae = t642;
    *(uint8_t*)0x7fff001fedad = t643;
    *(uint8_t*)0x7fff001fedac = t644;
    *(uint8_t*)0x7fff001fedab = t645;
    *(uint8_t*)0x7fff001fedaa = t646;
    *(uint8_t*)0x7fff001feda9 = t647;
    *(uint64_t*)0x7fff001feda8 = v8350;

    // 0x1409628ec: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v8386;

    // 0x1409628fa: mov qword ptr [rcx], rax
    *(uint64_t*)0x7fff001fee40 = v8386;

    // 0x1409628fd: mov qword ptr [rcx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t648;
    *(uint8_t*)0x7fff001fee4e = t649;
    *(uint8_t*)0x7fff001fee4d = t650;
    *(uint8_t*)0x7fff001fee4c = t651;
    *(uint8_t*)0x7fff001fee4b = t652;
    *(uint8_t*)0x7fff001fee4a = t653;
    *(uint8_t*)0x7fff001fee49 = t654;
    *(uint64_t*)0x7fff001fee48 = v7943;

    // 0x14096295d: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v8530;

    // 0x1409629a2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v8589;

    // 0x1409629cb: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8492;

    // 0x1409629d6: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t655;
    *(uint8_t*)0x7fff001fed96 = t656;
    *(uint8_t*)0x7fff001fed95 = t657;
    *(uint8_t*)0x7fff001fed94 = t658;
    *(uint8_t*)0x7fff001fed93 = t659;
    *(uint8_t*)0x7fff001fed92 = t660;
    *(uint8_t*)0x7fff001fed91 = t661;
    *(uint64_t*)0x7fff001fed90 = v8658;

    // 0x1409629ee: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8695;

    // 0x140962a0a: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v8724;

    // 0x140962a22: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8757;

    // 0x140962a57: shl esi, cl
    *(bytes<0>*)<sym> = t662;

    // 0x140962a59: xor esi, r9d
    *(bytes<0>*)<sym> = t663;

    // 0x140962a67: shr r12d, cl
    *(bytes<0>*)<sym> = t664;

    // 0x140962a6a: xor r12d, esi
    *(bytes<0>*)<sym> = t665;

    // 0x140962a88: shl eax, cl
    *(bytes<0>*)<sym> = t666;

    // 0x140962a8a: xor eax, r12d
    *(bytes<0>*)<sym> = t667;

    // 0x140962afa: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t668;
    *(uint8_t*)0x7fff001fee76 = t669;
    *(uint8_t*)0x7fff001fee75 = t670;
    *(uint8_t*)0x7fff001fee74 = t671;
    *(uint8_t*)0x7fff001fee73 = t672;
    *(uint8_t*)0x7fff001fee72 = t673;
    *(uint8_t*)0x7fff001fee71 = t674;
    *(uint64_t*)0x7fff001fee70 = v9028;

    // 0x140962b1c: mov qword ptr [rsi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t675;
    *(uint8_t*)0x7fff001fef2e = t676;
    *(uint8_t*)0x7fff001fef2d = t677;
    *(uint8_t*)0x7fff001fef2c = t678;
    *(uint8_t*)0x7fff001fef2b = t679;
    *(uint8_t*)0x7fff001fef2a = t680;
    *(uint8_t*)0x7fff001fef29 = t681;
    *(uint64_t*)0x7fff001fef28 = v9089;

    // 0x140962b48: mov eax, esi
    *(bytes<0>*)<sym> = t682;

    // 0x140962b78: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v9187;

    // 0x140962ba8: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v9252;

    // 0x140962bb2: movzx edi, bl
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x140962c00: mov qword ptr [r10 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t685;
    *(uint8_t*)0x7fff001fef36 = t686;
    *(uint8_t*)0x7fff001fef35 = t687;
    *(uint8_t*)0x7fff001fef34 = t688;
    *(uint8_t*)0x7fff001fef33 = t689;
    *(uint8_t*)0x7fff001fef32 = t690;
    *(uint8_t*)0x7fff001fef31 = t691;
    *(uint64_t*)0x7fff001fef30 = v9356;

    // 0x140962c2d: mov qword ptr [r10 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9400;

    // 0x140962c3a: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t692;
    *(uint8_t*)0x7fff001fefb6 = t693;
    *(uint8_t*)0x7fff001fefb5 = t694;
    *(uint8_t*)0x7fff001fefb4 = t695;
    *(uint8_t*)0x7fff001fefb3 = t696;
    *(uint8_t*)0x7fff001fefb2 = t697;
    *(uint8_t*)0x7fff001fefb1 = t698;
    *(uint64_t*)0x7fff001fefb0 = v9423;

    // 0x140962c92: mov qword ptr [r10 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9526;

    // 0x14056c958: push rbp
    *(uint8_t*)0x7fff001fee37 = t699;
    *(uint8_t*)0x7fff001fee36 = t700;
    *(uint8_t*)0x7fff001fee35 = t701;
    *(uint8_t*)0x7fff001fee34 = t702;
    *(uint8_t*)0x7fff001fee33 = t703;
    *(uint8_t*)0x7fff001fee32 = t704;
    *(uint8_t*)0x7fff001fee31 = t705;
    *(uint64_t*)0x7fff001fee30 = v9681;

    // 0x14056c973: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = t706;
    *(uint8_t*)0x7fff001febf6 = t707;
    *(uint8_t*)0x7fff001febf5 = t708;
    *(uint8_t*)0x7fff001febf4 = t709;
    *(uint8_t*)0x7fff001febf3 = t710;
    *(uint8_t*)0x7fff001febf2 = t711;
    *(uint8_t*)0x7fff001febf1 = t712;
    *(uint64_t*)0x7fff001febf0 = v9710;

    // 0x14056c98e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf7ea6621d6a09c73;

    // 0x14056c994: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v9742;

    // 0x14056c9a8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf7ea6621d6a09c74;

    // 0x14056c9af: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v9772;

    // 0x14056c9c0: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x4;
    *(uint64_t*)0x7fff001fec58 = v9789;

    // 0x14056c9d7: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v9723;

    // 0x14056c9eb: movzx eax, sil
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x14056ca5f: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v9708;

    // 0x14056ca7f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t715;
    *(uint8_t*)0x7fff001fedce = t716;
    *(uint8_t*)0x7fff001fedcd = t717;
    *(uint8_t*)0x7fff001fedcc = t718;
    *(uint8_t*)0x7fff001fedcb = t719;
    *(uint8_t*)0x7fff001fedca = t720;
    *(uint8_t*)0x7fff001fedc9 = t721;
    *(uint64_t*)0x7fff001fedc8 = v10010;

    // 0x14056ca86: mov ebx, ecx
    *(bytes<0>*)<sym> = t722;

    // 0x14056ca88: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t723;
    *(uint32_t*)0x7fff001fed94 = t722;

    // 0x14056ca9b: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = t724;
    *(uint8_t*)0x7fff001fec46 = t725;
    *(uint8_t*)0x7fff001fec45 = t726;
    *(uint8_t*)0x7fff001fec44 = t727;
    *(uint8_t*)0x7fff001fec43 = t728;
    *(uint8_t*)0x7fff001fec42 = t729;
    *(uint8_t*)0x7fff001fec41 = t730;
    *(uint64_t*)0x7fff001fec40 = v9907;

    // 0x14056caca: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = t731;
    *(uint8_t*)0x7fff001fec4e = t732;
    *(uint8_t*)0x7fff001fec4d = t733;
    *(uint8_t*)0x7fff001fec4c = t734;
    *(uint8_t*)0x7fff001fec4b = t735;
    *(uint8_t*)0x7fff001fec4a = t736;
    *(uint8_t*)0x7fff001fec49 = t737;
    *(uint64_t*)0x7fff001fec48 = v9999;

    // 0x14056cae0: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t738;
    *(uint8_t*)0x7fff001fed9e = t739;
    *(uint8_t*)0x7fff001fed9d = t740;
    *(uint8_t*)0x7fff001fed9c = t741;
    *(uint8_t*)0x7fff001fed9b = t742;
    *(uint8_t*)0x7fff001fed9a = t743;
    *(uint8_t*)0x7fff001fed99 = t744;
    *(uint64_t*)0x7fff001fed98 = v10133;

    // 0x14056caea: mov r11d, ecx
    *(bytes<0>*)<sym> = t745;

    // 0x14056caed: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = t745;

    // 0x14056cb22: and eax, ebx
    *(bytes<0>*)<sym> = t746;

    // 0x14056cb36: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t747;
    *(uint8_t*)0x7fff001fee16 = t748;
    *(uint8_t*)0x7fff001fee15 = t749;
    *(uint8_t*)0x7fff001fee14 = t750;
    *(uint8_t*)0x7fff001fee13 = t751;
    *(uint8_t*)0x7fff001fee12 = t752;
    *(uint8_t*)0x7fff001fee11 = t753;
    *(uint64_t*)0x7fff001fee10 = v10240;

    // 0x14056cb40: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10258;

    // 0x14056cb5a: and eax, r10d
    *(bytes<0>*)<sym> = t754;

    // 0x14056cb5d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t755;
    *(uint8_t*)0x7fff001fedbe = t756;
    *(uint8_t*)0x7fff001fedbd = t757;
    *(uint8_t*)0x7fff001fedbc = t758;
    *(uint8_t*)0x7fff001fedbb = t759;
    *(uint8_t*)0x7fff001fedba = t760;
    *(uint8_t*)0x7fff001fedb9 = t761;
    *(uint64_t*)0x7fff001fedb8 = v10294;

    // 0x14056cb72: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xee;
    *(uint64_t*)0x7fff001fec68 = v9442;

    // 0x14056cb7d: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v10355;

    // 0x14056cb89: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = t762;
    *(uint8_t*)0x7fff001fec36 = t763;
    *(uint8_t*)0x7fff001fec35 = t764;
    *(uint8_t*)0x7fff001fec34 = t765;
    *(uint8_t*)0x7fff001fec33 = t766;
    *(uint8_t*)0x7fff001fec32 = t767;
    *(uint8_t*)0x7fff001fec31 = t768;
    *(uint64_t*)0x7fff001fec30 = v10368;

    // 0x14056cb95: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t769;
    *(uint8_t*)0x7fff001fec2e = t770;
    *(uint8_t*)0x7fff001fec2d = t771;
    *(uint8_t*)0x7fff001fec2c = t772;
    *(uint8_t*)0x7fff001fec2b = t773;
    *(uint8_t*)0x7fff001fec2a = t774;
    *(uint8_t*)0x7fff001fec29 = t775;
    *(uint64_t*)0x7fff001fec28 = v10381;

    // 0x14056cba4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v10394;

    // 0x14056cbb3: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t776;
    *(uint8_t*)0x7fff001fec16 = t777;
    *(uint8_t*)0x7fff001fec15 = t778;
    *(uint8_t*)0x7fff001fec14 = t779;
    *(uint8_t*)0x7fff001fec13 = t780;
    *(uint8_t*)0x7fff001fec12 = t781;
    *(uint8_t*)0x7fff001fec11 = t782;
    *(uint64_t*)0x7fff001fec10 = v10407;

    // 0x14056cbc2: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t783;
    *(uint8_t*)0x7fff001fec3e = t784;
    *(uint8_t*)0x7fff001fec3d = t785;
    *(uint8_t*)0x7fff001fec3c = t786;
    *(uint8_t*)0x7fff001fec3b = t787;
    *(uint8_t*)0x7fff001fec3a = t788;
    *(uint8_t*)0x7fff001fec39 = t789;
    *(uint64_t*)0x7fff001fec38 = v10420;

    // 0x14056cbd1: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v10433;

    // 0x14056cbe0: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10446;

    // 0x14056cbef: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t790;
    *(uint8_t*)0x7fff001febfe = t791;
    *(uint8_t*)0x7fff001febfd = t792;
    *(uint8_t*)0x7fff001febfc = t793;
    *(uint8_t*)0x7fff001febfb = t794;
    *(uint8_t*)0x7fff001febfa = t795;
    *(uint8_t*)0x7fff001febf9 = t796;
    *(uint64_t*)0x7fff001febf8 = v10459;

    // 0x14056cc1b: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v9986;

    // 0x14056cc57: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0xff;
    *(uint8_t*)0x7fff001feca6 = 0xff;
    *(uint8_t*)0x7fff001feca5 = 0xff;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0xff;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xfb;
    *(uint64_t*)0x7fff001feca0 = v10552;

    // 0x14056cce2: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v10725;

    // 0x14056cd29: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v10805;

    // 0x14056cd3d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10827;

    // 0x14056cd57: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v10849;

    // 0x14056cd6b: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x87;
    *(uint8_t*)0x7fff001fed0e = 0xfd;
    *(uint8_t*)0x7fff001fed0d = 0x3e;
    *(uint8_t*)0x7fff001fed0c = 0x67;
    *(uint8_t*)0x7fff001fed0b = 0x3a;
    *(uint8_t*)0x7fff001fed0a = 0xc5;
    *(uint8_t*)0x7fff001fed09 = 0x16;
    *(uint64_t*)0x7fff001fed08 = v10881;

    // 0x14056cdd7: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = 0xd4;
    *(uint8_t*)0x7fff001fecae = 0x98;
    *(uint8_t*)0x7fff001fecad = 0x2f;
    *(uint8_t*)0x7fff001fecac = 0xe1;
    *(uint8_t*)0x7fff001fecab = 0xde;
    *(uint8_t*)0x7fff001fecaa = 0x3a;
    *(uint8_t*)0x7fff001feca9 = 0x7d;
    *(uint64_t*)0x7fff001feca8 = v10480;

    // 0x14056cdf7: mov dword ptr [rbp - 0x54], edi
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x14056ce07: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10474;

    // 0x14056ce30: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x5e;
    *(uint8_t*)0x7fff001fec56 = 0x31;
    *(uint8_t*)0x7fff001fec55 = 0xe1;
    *(uint8_t*)0x7fff001fec54 = 0xad;
    *(uint8_t*)0x7fff001fec53 = 0x93;
    *(uint8_t*)0x7fff001fec52 = 0x55;
    *(uint8_t*)0x7fff001fec51 = 0x16;
    *(uint64_t*)0x7fff001fec50 = v10998;

    // 0x14056ce92: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x14056cea5: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v11262;

    // 0x14056ceaf: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t797;
    *(uint8_t*)0x7fff001fed9e = t798;
    *(uint8_t*)0x7fff001fed9d = t799;
    *(uint8_t*)0x7fff001fed9c = t800;
    *(uint8_t*)0x7fff001fed9b = t801;
    *(uint8_t*)0x7fff001fed9a = t802;
    *(uint8_t*)0x7fff001fed99 = t803;
    *(uint64_t*)0x7fff001fed98 = v11287;

    // 0x14056cebc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11305;

    // 0x14056cecd: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x78;
    *(uint8_t*)0x7fff001fecbe = 0x2;
    *(uint8_t*)0x7fff001fecbd = 0xc1;
    *(uint8_t*)0x7fff001fecbc = 0x98;
    *(uint8_t*)0x7fff001fecbb = 0xc5;
    *(uint8_t*)0x7fff001fecba = 0x3a;
    *(uint8_t*)0x7fff001fecb9 = 0xe5;
    *(uint64_t*)0x7fff001fecb8 = v11322;

    // 0x14056cf00: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xf0;
    *(uint64_t*)0x7fff001fecb0 = v11388;

    // 0x14056cf48: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v11474;

    // 0x14056cfbf: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x14056d006: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14056d050: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14056d063: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11819;

    // 0x14056d06c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11415;

    // 0x14056d078: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056d0b1: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056d0b8: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056d0d4: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v11987;

    // 0x14056d119: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x87;
    *(uint8_t*)0x7fff001fed06 = 0xfe;
    *(uint8_t*)0x7fff001fed05 = 0xbd;
    *(uint8_t*)0x7fff001fed04 = 0x96;
    *(uint8_t*)0x7fff001fed03 = 0xba;
    *(uint8_t*)0x7fff001fed02 = 0x3c;
    *(uint8_t*)0x7fff001fed01 = 0xdb;
    *(uint64_t*)0x7fff001fed00 = v12073;

    // 0x14056d127: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v12092;

    // 0x14056d20c: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3;
    *(uint64_t*)0x7fff001fecc0 = v12217;

    // 0x14056d223: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12229;

    // 0x14056d275: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v12448;

    // 0x14056d2cc: cmp r12, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056d39d: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0xa4;
    *(uint8_t*)0x7fff001fec7e = 0x55;
    *(uint8_t*)0x7fff001fec7d = 0xa9;
    *(uint8_t*)0x7fff001fec7c = 0x54;
    *(uint8_t*)0x7fff001fec7b = 0x1a;
    *(uint8_t*)0x7fff001fec7a = 0x57;
    *(uint8_t*)0x7fff001fec79 = 0xbf;
    *(uint64_t*)0x7fff001fec78 = v12815;

    // 0x14056d3e0: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x4a;
    *(uint8_t*)0x7fff001fec76 = 0x13;
    *(uint8_t*)0x7fff001fec75 = 0xd0;
    *(uint8_t*)0x7fff001fec74 = 0x99;
    *(uint8_t*)0x7fff001fec73 = 0x81;
    *(uint8_t*)0x7fff001fec72 = 0xf9;
    *(uint8_t*)0x7fff001fec71 = 0xb1;
    *(uint64_t*)0x7fff001fec70 = v12893;

    // 0x14056d3fe: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0xf1;
    *(uint8_t*)0x7fff001fec86 = 0x2b;
    *(uint8_t*)0x7fff001fec85 = 0x16;
    *(uint8_t*)0x7fff001fec84 = 0x9e;
    *(uint8_t*)0x7fff001fec83 = 0xe7;
    *(uint8_t*)0x7fff001fec82 = 0x6a;
    *(uint8_t*)0x7fff001fec81 = 0xfb;
    *(uint64_t*)0x7fff001fec80 = v12931;

    // 0x14056d40c: mov dword ptr [rbp - 0x118], r13d
    *(uint8_t*)0x7fff001fed1b = 0x7;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint32_t*)0x7fff001fed18 = 0x7ffffff;

    // 0x14056d429: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v12993;

    // 0x14056d46a: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v13058;

    // 0x14056d475: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13076;

    // 0x14056d486: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t804;
    *(uint8_t*)0x7fff001fee16 = t805;
    *(uint8_t*)0x7fff001fee15 = t806;
    *(uint8_t*)0x7fff001fee14 = t807;
    *(uint8_t*)0x7fff001fee13 = t808;
    *(uint8_t*)0x7fff001fee12 = t809;
    *(uint8_t*)0x7fff001fee11 = t810;
    *(uint64_t*)0x7fff001fee10 = v13098;

    // 0x14056d4be: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v13180;

    // 0x14056d4e6: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfa;

    // 0x14056d4ec: cmp sil, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x14056d4fa: cmp sil, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14056d4ff: mov dword ptr [rbp - 0xe8], esi
    *(uint32_t*)0x7fff001fed48 = 0x2;

    // 0x14056d51f: cmp sil, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x14056d527: test dl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14056d532: cmp bl, sil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x14056d53c: cmp r9b, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x14056d56c: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v13441;

    // 0x14056d58d: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13201;

    // 0x14056d59d: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v13432;

    // 0x14056d5b8: cmp di, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056d5c2: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056d5fd: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056d608: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056d619: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056d625: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056d6cf: cmp r10w, di
    *(bytes<0>*)<sym> = 0x3027;

    // 0x14056d71c: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v14093;

    // 0x14056d742: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x2000;

    // 0x14056d74d: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x4000;

    // 0x14056d766: cmp di, r15w
    *(bytes<0>*)<sym> = 0x1813;

    // 0x14056d775: cmp r12w, dx
    *(bytes<0>*)<sym> = 0x4c36;

    // 0x14056d7a7: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v14314;

    // 0x14056d7de: and dword ptr [rbp - 0x18], r9d
    *(uint32_t*)0x7fff001fee18 = 0x6f87;

    // 0x14056d7e8: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v14435;

    // 0x14056d7fa: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v14462;

    // 0x14056d80e: cmp di, ax
    *(bytes<0>*)<sym> = 0x2fd9;

    // 0x14056d815: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14509;

    // 0x14056d85a: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x4c0a;

    // 0x14056d870: cmp r11w, cx
    *(bytes<0>*)<sym> = 0x33f6;

    // 0x14056d87a: test r10d, 0x7fff
    *(bytes<0>*)<sym> = 0x67ff;

    // 0x14056d88c: cmp r12w, cx
    *(bytes<0>*)<sym> = 0xe7ff;

    // 0x14056d8ca: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x5fc0;

    // 0x14056d921: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x3c00;

    // 0x14056d993: cmp dword ptr [rbp - 0xc], 0x33ca
    *(bytes<0>*)<sym> = 0x40;

    // 0x14056d9b5: cmp r10w, dx
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x14056d9c3: test si, si
    *(bytes<0>*)<sym> = 0x1;

    // 0x14056d9cd: cmp bx, dx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x14056d9f0: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x3f;

    // 0x14056d9f7: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x38;

    // 0x14056da56: cmp si, dx
    *(bytes<0>*)<sym> = 0xce25;

    // 0x14056da7d: cmp dx, r8w
    *(bytes<0>*)<sym> = 0xf6d7;

    // 0x14056daca: cmp si, cx
    *(bytes<0>*)<sym> = 0x1000;

    // 0x14056dae1: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v15612;

    // 0x14056dafc: cmp dil, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056db1f: cmp sil, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x14056db27: test al, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x14056db32: cmp bl, sil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x14056db89: cmp dx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056db92: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056dbcb: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056dbd5: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056dbe5: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056dbf1: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056dc36: mov dword ptr [rbp - 0x4c], eax
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x14056dc42: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14056dc53: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14056dc6c: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14056dc76: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x14056dcb3: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056dccb: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056dcd8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v16416;

    // 0x14056dd28: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v16530;

    // 0x14056dd64: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x10d9;

    // 0x14056dd77: mov dword ptr [rbp - 0xd0], esi
    *(uint32_t*)0x7fff001fed60 = 0xf87;

    // 0x14056dd8c: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0xe0;

    // 0x14056dd9a: mov dword ptr [rbp - 0x44], eax
    *(uint32_t*)0x7fff001fedec = 0xe0;

    // 0x14056dda2: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0x60;

    // 0x14056dda9: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x14056ddb5: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x14056ddbb: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056ddcc: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056dde9: mov dword ptr [rbp - 0xc], eax
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x14056de17: cmp dword ptr [rbp - 0x50], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056de20: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056de6b: cmp r10w, cx
    *(bytes<0>*)<sym> = 0xf027;

    // 0x14056de76: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x2;

    // 0x14056decf: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x14056deef: cmp si, word ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056df71: test dx, dx
    *(bytes<0>*)<sym> = 0x2;

    // 0x14056df80: cmp word ptr [rbp - 8], bx
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x14056df8d: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x1;

    // 0x14056df98: cmp r9w, bx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x14056dfbf: cmp si, r9w
    *(bytes<0>*)<sym> = 0x1870;

    // 0x14056dfc6: cmp si, r11w
    *(bytes<0>*)<sym> = 0xe0;

    // 0x14056dffa: mov dword ptr [rbp - 8], esi
    *(uint32_t*)0x7fff001fee28 = 0x3c47;

    // 0x14056e057: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0xe25;

    // 0x14056e0a5: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x3fcc000;

    // 0x14056e0b1: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfa1ec000;

    // 0x14056e0c2: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0xfb5a;

    // 0x14056e126: cmp rdx, rcx
    *(bytes<0>*)<sym> = v18090;

    // 0x14056e169: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056e18b: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056e191: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056e1f9: cmp dl, r9b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x14056e1ff: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x3;

    // 0x14056e21a: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056e248: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v18485;

    // 0x14056e2d3: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v18683;

    // 0x14056e32c: cmp dx, 1
    *(bytes<0>*)<sym> = 0x4cc7;

    // 0x14056e345: cmp si, 1
    *(bytes<0>*)<sym> = 0x5fd7;

    // 0x14056e36b: and esi, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t811;

    // 0x14056e371: and esi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t812;

    // 0x14056e389: cmp r9w, 1
    *(bytes<0>*)<sym> = 0xcc7;

    // 0x14056e3a6: cmp bx, 1
    *(bytes<0>*)<sym> = 0x1ce9;

    // 0x14056e40e: imul r8d, esi
    *(bytes<0>*)<sym> = t813;

    // 0x14056e414: add edx, r8d
    *(bytes<0>*)<sym> = t814;

    // 0x14056e417: add edx, 0xe86954ce
    *(bytes<0>*)<sym> = t815;

    // 0x14056e423: mov dword ptr [rax + r13], edx
    *(uint8_t*)0x7fff001febe3 = 0xcb;
    *(uint8_t*)0x7fff001febe2 = 0x8c;
    *(uint8_t*)0x7fff001febe1 = 0x4c;
    *(uint8_t*)0x7fff001febe0 = 0xc8;
    *(uint32_t*)0x7fff001febe0 = 0xcb8c4cc8;

    // 0x14056e4ea: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v19357;

    // 0x14056e53e: movdqu xmmword ptr [rcx + r14], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x87febd96ba3cdb4c;

    // 0x14056e5f5: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19661;

    // 0x14056e5ff: add qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x9c;
    *(uint8_t*)0x7fff001fed2e = 0xce;
    *(uint8_t*)0x7fff001fed2d = 0x6e;
    *(uint8_t*)0x7fff001fed2c = 0x7d;
    *(uint8_t*)0x7fff001fed2b = 0x5b;
    *(uint8_t*)0x7fff001fed2a = 0xdf;
    *(uint8_t*)0x7fff001fed29 = 0x73;
    *(uint64_t*)0x7fff001fed28 = 0x9cce6e7d5bdf7300;

    // 0x14056e626: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v19726;

    // 0x14056e656: mov qword ptr [rax + r14], rdx
    *(uint8_t*)0x7fff001fece7 = t816;
    *(uint8_t*)0x7fff001fece6 = t817;
    *(uint8_t*)0x7fff001fece5 = t818;
    *(uint8_t*)0x7fff001fece4 = t819;
    *(uint8_t*)0x7fff001fece3 = t820;
    *(uint8_t*)0x7fff001fece2 = t821;
    *(uint8_t*)0x7fff001fece1 = t822;
    *(uint64_t*)0x7fff001fece0 = v19417;

    // 0x14056e673: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x1f;
    *(uint8_t*)0x7fff001fed86 = 0x20;
    *(uint8_t*)0x7fff001fed85 = 0xf5;
    *(uint8_t*)0x7fff001fed84 = 0xdf;
    *(uint8_t*)0x7fff001fed83 = 0x83;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0x37;
    *(uint64_t*)0x7fff001fed80 = v19824;

    // 0x14056e6bb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe4e2ff070513605a;

    // 0x14056e6cf: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19944;

    // 0x14056e72e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v20046;

    // 0x14056e7ea: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v20267;

    // 0x14056e7f4: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t823;
    *(uint8_t*)0x7fff001fedae = t824;
    *(uint8_t*)0x7fff001fedad = t825;
    *(uint8_t*)0x7fff001fedac = t826;
    *(uint8_t*)0x7fff001fedab = t827;
    *(uint8_t*)0x7fff001fedaa = t828;
    *(uint8_t*)0x7fff001feda9 = t829;
    *(uint64_t*)0x7fff001feda8 = v20287;

    // 0x14056e815: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v20330;

    // 0x14056e871: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa6cccaeae74d31c9;

    // 0x14056e8b6: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v19966;

    // 0x14056e8de: mov dword ptr [rbp - 0x24], r11d
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x14056e931: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v20512;

    // 0x14056e98b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v20827;

    // 0x14056e9b8: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v20880;

    // 0x14056e9d2: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t830;
    *(uint8_t*)0x7fff001fed36 = t831;
    *(uint8_t*)0x7fff001fed35 = t832;
    *(uint8_t*)0x7fff001fed34 = t833;
    *(uint8_t*)0x7fff001fed33 = t834;
    *(uint8_t*)0x7fff001fed32 = t835;
    *(uint8_t*)0x7fff001fed31 = t836;
    *(uint64_t*)0x7fff001fed30 = v20927;

    // 0x14056ea78: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v20914;

    // 0x14056eaa9: cmp r11, r10
    *(bytes<0>*)<sym> = v21153;

    // 0x14056eaaf: cmp r10, rsi
    *(bytes<0>*)<sym> = v21155;

    // 0x14056eb72: mov r13d, dword ptr [rdi + r13]
    *(bytes<0>*)<sym> = t837;

    // 0x14056eb81: mov qword ptr [rdi], r14
    *(uint8_t*)0x7fff001fee47 = 0x5f;
    *(uint8_t*)0x7fff001fee46 = 0xf2;
    *(uint8_t*)0x7fff001fee45 = 0x60;
    *(uint8_t*)0x7fff001fee44 = 0x46;
    *(uint8_t*)0x7fff001fee43 = 0xfc;
    *(uint8_t*)0x7fff001fee42 = 0x4f;
    *(uint8_t*)0x7fff001fee41 = 0x16;
    *(uint64_t*)0x7fff001fee40 = v21418;

    // 0x14056eb8b: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t838;
    *(uint8_t*)0x7fff001fee4e = t839;
    *(uint8_t*)0x7fff001fee4d = t840;
    *(uint8_t*)0x7fff001fee4c = t841;
    *(uint8_t*)0x7fff001fee4b = t842;
    *(uint8_t*)0x7fff001fee4a = t843;
    *(uint8_t*)0x7fff001fee49 = t844;
    *(uint64_t*)0x7fff001fee48 = v21431;

    // 0x14056eb8f: mov qword ptr [rdi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t845;
    *(uint8_t*)0x7fff001fee76 = t846;
    *(uint8_t*)0x7fff001fee75 = t847;
    *(uint8_t*)0x7fff001fee74 = t848;
    *(uint8_t*)0x7fff001fee73 = t849;
    *(uint8_t*)0x7fff001fee72 = t850;
    *(uint8_t*)0x7fff001fee71 = t851;
    *(uint64_t*)0x7fff001fee70 = v21143;

    // 0x14056eb93: mov qword ptr [rdi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t852;
    *(uint8_t*)0x7fff001fef2e = t853;
    *(uint8_t*)0x7fff001fef2d = t854;
    *(uint8_t*)0x7fff001fef2c = t855;
    *(uint8_t*)0x7fff001fef2b = t856;
    *(uint8_t*)0x7fff001fef2a = t857;
    *(uint8_t*)0x7fff001fef29 = t858;
    *(uint64_t*)0x7fff001fef28 = v21350;

    // 0x14056ec2b: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t722;

    // 0x14056ec3b: and esi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t859;

    // 0x14056ec5a: mov qword ptr [rdi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v21596;

    // 0x14056ec61: mov qword ptr [rdi + 0x168], r15
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v21687;

    // 0x14056ec68: mov qword ptr [rdi + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v21679;

    // 0x14056ed0b: mov qword ptr [rdi + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t860;
    *(uint8_t*)0x7fff001fefb6 = t861;
    *(uint8_t*)0x7fff001fefb5 = t862;
    *(uint8_t*)0x7fff001fefb4 = t863;
    *(uint8_t*)0x7fff001fefb3 = t864;
    *(uint8_t*)0x7fff001fefb2 = t865;
    *(uint8_t*)0x7fff001fefb1 = t866;
    *(uint64_t*)0x7fff001fefb0 = v21919;

    // 0x14056ed9f: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa6;
    *(uint8_t*)0x7fff001fefde = 0x69;
    *(uint8_t*)0x7fff001fefdd = 0x86;
    *(uint8_t*)0x7fff001fefdc = 0x54;
    *(uint8_t*)0x7fff001fefdb = 0x9a;
    *(uint8_t*)0x7fff001fefda = 0x7e;
    *(uint8_t*)0x7fff001fefd9 = 0x5b;
    *(uint64_t*)0x7fff001fefd8 = v22078;

    // 0x141cd2444: push rbp
    *(uint8_t*)0x7fff001fee37 = t867;
    *(uint8_t*)0x7fff001fee36 = t868;
    *(uint8_t*)0x7fff001fee35 = t869;
    *(uint8_t*)0x7fff001fee34 = t870;
    *(uint8_t*)0x7fff001fee33 = t871;
    *(uint8_t*)0x7fff001fee32 = t872;
    *(uint8_t*)0x7fff001fee31 = t873;
    *(uint64_t*)0x7fff001fee30 = v22279;

    // 0x141cd2453: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x5f;
    *(uint8_t*)0x7fff001fedbe = 0xf2;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x46;
    *(uint8_t*)0x7fff001fedbb = 0xfc;
    *(uint8_t*)0x7fff001fedba = 0x4f;
    *(uint8_t*)0x7fff001fedb9 = 0x16;
    *(uint64_t*)0x7fff001fedb8 = v22306;

    // 0x141cd245c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t874;
    *(uint8_t*)0x7fff001fedd6 = t875;
    *(uint8_t*)0x7fff001fedd5 = t876;
    *(uint8_t*)0x7fff001fedd4 = t877;
    *(uint8_t*)0x7fff001fedd3 = t878;
    *(uint8_t*)0x7fff001fedd2 = t879;
    *(uint8_t*)0x7fff001fedd1 = t880;
    *(uint64_t*)0x7fff001fedd0 = v22319;

    // 0x141cd2465: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t881;
    *(uint8_t*)0x7fff001fedce = t882;
    *(uint8_t*)0x7fff001fedcd = t883;
    *(uint8_t*)0x7fff001fedcc = t884;
    *(uint8_t*)0x7fff001fedcb = t885;
    *(uint8_t*)0x7fff001fedca = t886;
    *(uint8_t*)0x7fff001fedc9 = t887;
    *(uint64_t*)0x7fff001fedc8 = v22332;

    // 0x141cd2492: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x27227020f7dfe198;

    // 0x141cd2498: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22375;

    // 0x141cd24c9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe50058351cbeffd6;

    // 0x141cd24cf: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22436;

    // 0x141cd24dd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v22451;

    // 0x141cd24f9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v22496;

    // 0x141cd2500: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v22345;

    // 0x141cd250f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t888;
    *(uint8_t*)0x7fff001fedee = t889;
    *(uint8_t*)0x7fff001feded = t890;
    *(uint8_t*)0x7fff001fedec = t891;
    *(uint8_t*)0x7fff001fedeb = t892;
    *(uint8_t*)0x7fff001fedea = t893;
    *(uint8_t*)0x7fff001fede9 = t894;
    *(uint64_t*)0x7fff001fede8 = v22536;

    // 0x141cd2522: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v22561;

    // 0x141cd252e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t895;
    *(uint8_t*)0x7fff001fed66 = t896;
    *(uint8_t*)0x7fff001fed65 = t897;
    *(uint8_t*)0x7fff001fed64 = t898;
    *(uint8_t*)0x7fff001fed63 = t899;
    *(uint8_t*)0x7fff001fed62 = t900;
    *(uint8_t*)0x7fff001fed61 = t901;
    *(uint64_t*)0x7fff001fed60 = v22574;

    // 0x141cd253d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v22587;

    // 0x141cd254c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22600;

    // 0x141cd255b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t902;
    *(uint8_t*)0x7fff001fedde = t903;
    *(uint8_t*)0x7fff001feddd = t904;
    *(uint8_t*)0x7fff001feddc = t905;
    *(uint8_t*)0x7fff001feddb = t906;
    *(uint8_t*)0x7fff001fedda = t907;
    *(uint8_t*)0x7fff001fedd9 = t908;
    *(uint64_t*)0x7fff001fedd8 = v22613;

    // 0x141cd261b: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xa6;
    *(uint8_t*)0x7fff001fee16 = 0x69;
    *(uint8_t*)0x7fff001fee15 = 0x86;
    *(uint8_t*)0x7fff001fee14 = 0x54;
    *(uint8_t*)0x7fff001fee13 = 0x9a;
    *(uint8_t*)0x7fff001fee12 = 0x7e;
    *(uint8_t*)0x7fff001fee11 = 0x5b;
    *(uint64_t*)0x7fff001fee10 = v22347;

    // 0x141cd267a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd2687: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22943;

    // 0x141cd26b6: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v22269;

    // 0x141cd27a5: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd27f1: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x1b;
    *(uint8_t*)0x7fff001fed76 = 0xb3;
    *(uint8_t*)0x7fff001fed75 = 0x74;
    *(uint8_t*)0x7fff001fed74 = 0xe2;
    *(uint8_t*)0x7fff001fed73 = 0x54;
    *(uint8_t*)0x7fff001fed72 = 0x6f;
    *(uint8_t*)0x7fff001fed71 = 0xf2;
    *(uint64_t*)0x7fff001fed70 = v23379;

    // 0x141cd283e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x1b;
    *(uint8_t*)0x7fff001fed79 = 0xd;
    *(uint64_t*)0x7fff001fed78 = v23458;

    // 0x141cd2877: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x9;
    *(uint8_t*)0x7fff001fee1e = 0xd4;
    *(uint8_t*)0x7fff001fee1d = 0x97;
    *(uint8_t*)0x7fff001fee1c = 0x75;
    *(uint8_t*)0x7fff001fee1b = 0x8a;
    *(uint8_t*)0x7fff001fee1a = 0x71;
    *(uint8_t*)0x7fff001fee19 = 0xfd;
    *(uint64_t*)0x7fff001fee18 = v23528;

    // 0x141cd294f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbf7b6bc2cef7c961;

    // 0x141cd295f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23790;

    // 0x141cd2970: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v23720;

    // 0x141cd2996: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x50;
    *(uint8_t*)0x7fff001fedfe = 0x41;
    *(uint8_t*)0x7fff001fedfd = 0x62;
    *(uint8_t*)0x7fff001fedfc = 0x6;
    *(uint8_t*)0x7fff001fedfb = 0x2d;
    *(uint8_t*)0x7fff001fedfa = 0xf1;
    *(uint8_t*)0x7fff001fedf9 = 0xc2;
    *(uint64_t*)0x7fff001fedf8 = v23872;
```
