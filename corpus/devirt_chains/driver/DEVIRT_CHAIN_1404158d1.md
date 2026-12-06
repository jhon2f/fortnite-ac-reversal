# Devirtualized pseudocode — chain driver_1404158d1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404158d1` |
| seed | `0xe9f59f7a87d022ef` |
| insns_emulated | `4000` |
| expected_insns | `1517` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1417 |
| raw mem_writes | 6320 |
| stmts after lifting | 2975 |
| constant-only writes before fold | 1477 |
| constant-only writes after fold  | 1477 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 861 |
| CSE duplicate RHS avoided | 95 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.09 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff030
   rcx = 0x0
   rdx = 0x100000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12ec
```

## CSE common sub-expressions

```
    t1 = (v3796 - v2861)
    t2 = (v3804 - v3704)
    t3 = (v3812 + v3778)
    t4 = (v4870 - v4872)
    t5 = (v4874 >> 0x3f)
    t6 = (v4909 + v4872)
    t7 = (v4911 + v4891)
    t8 = (v4921 >> 0x3f)
    t9 = zext<?>(v4936)
   t10 = concat(extract<63:8>(v4937), (extract<7:0>(v4882) & extract<7:0>(v4929)))
   t11 = concat(extract<63:8>(v4937), ((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)))
   t12 = (v4955 ^ v4953)
   t13 = (v4957 * v4953)
   t14 = (v4968 >> 0x3c)
   t15 = (v4977 >> 0x20)
   t16 = (v4979 >> (zext<64>(extract<7:0>(v4970)) & 0x3f))
   t17 = (v4986 ^ v4964)
   t18 = (v4872 ^ v5000)
   t19 = (v5002 * v5000)
   t20 = (v5013 >> 0x3c)
   t21 = (v5022 >> 0x20)
   t22 = (v5024 >> (zext<64>(extract<7:0>(v5015)) & 0x3f))
   t23 = (v4993 * v4953)
   t24 = (v5031 ^ v5009)
   t25 = (v5042 * v5000)
   t26 = (v5049 ^ v5038)
   t27 = (v5062 ^ v5060)
   t28 = (v5066 * v5060)
   t29 = (v5077 >> 0x3c)
   t30 = (v5086 >> 0x20)
   t31 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
   t32 = (v5102 ^ v5053)
   t33 = (v5095 ^ v5073)
   t34 = (v5111 * v5060)
   t35 = (v5118 ^ v5038)
   t36 = (v5129 ^ v5122)
   t37 = (v5131 | v5104)
   t38 = (v5147 ^ v5145)
   t39 = (v5149 * v5145)
   t40 = (v5160 >> 0x3c)
   t41 = (v5169 >> 0x20)
   t42 = (v5171 >> (zext<64>(extract<7:0>(v5162)) & 0x3f))
   t43 = (v5178 ^ v5156)
   t44 = (v5185 * v5145)
   t45 = (v5192 ^ v5038)
   t46 = (v5203 ^ v5196)
   t47 = concat(extract<63:8>(v4937), (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1))
   t48 = (v5205 | v5138)
   t49 = concat(0xa672d71cdbfaaa, ((v5248 == 0) ? 0x1 : 0x0))
   t50 = concat(0xa672d71cdbfaaa, (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1)))
   t51 = concat(extract<63:8>(v4929), (extract<7:0>(v4929) & (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1))))
   t52 = concat(extract<63:8>(v4929), ((extract<7:0>(v4929) & (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1))) ^ (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1))))
   t53 = zext<?>(v5332)
   t54 = (v4862 * v5333)
   t55 = (v5302 + v5335)
   t56 = (v5449 * v5333)
   t57 = (v5519 + v5538)
   t58 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
   t59 = (v5670 * v5333)
   t60 = (v5700 + v5708)
   t61 = (v5366 - v5556)
   t62 = (v5770 + v5797)
   t63 = (v5789 + v5817)
   t64 = (v5835 + v5817)
   t65 = (v5878 + v5870)
   t66 = (v5913 ^ v5911)
   t67 = (v5917 * v5911)
   t68 = (v5928 >> 0x3c)
   t69 = (v5937 >> 0x20)
   t70 = (v5939 >> (zext<64>(extract<7:0>(v5930)) & 0x3f))
   t71 = (v5955 ^ v5953)
   t72 = (v5957 * v5953)
   t73 = (v5968 >> 0x3c)
   t74 = (v5977 >> 0x20)
   t75 = (v5979 >> (zext<64>(extract<7:0>(v5970)) & 0x3f))
   t76 = (v5946 ^ v5924)
   t77 = (v5993 * v5911)
   t78 = (v5986 ^ v5964)
   t79 = (v6004 * v5953)
   t80 = (v6011 ^ v6000)
   t81 = (v6022 + v6015)
   t82 = (v6034 ^ v6032)
   t83 = (v6036 * v6032)
   t84 = (v6047 >> 0x3c)
   t85 = (v6056 >> 0x20)
   t86 = (v6058 >> (zext<64>(extract<7:0>(v6049)) & 0x3f))
   t87 = (v6065 ^ v6043)
   t88 = (v6072 * v6032)
   t89 = (v6079 ^ v6000)
   t90 = (v6090 ^ v6083)
   t91 = (v6101 ^ v6099)
   t92 = (v6103 * v6099)
   t93 = (v6114 >> 0x3c)
   t94 = (v6123 >> 0x20)
   t95 = (v6125 >> (zext<64>(extract<7:0>(v6116)) & 0x3f))
   t96 = (v6132 ^ v6110)
   t97 = (v6139 * v6099)
   t98 = (v6146 ^ v6000)
   t99 = (v6157 ^ v6150)
  t100 = (v6159 | v6092)
  t101 = concat(0x0, ((v6178 == 1) ? 0x1 : 0x0))
  t102 = (v6184 ^ v6182)
  t103 = (v6186 * v6182)
  t104 = (v6197 >> 0x3c)
  t105 = (v6206 >> 0x20)
  t106 = (v6208 >> (zext<64>(extract<7:0>(v6199)) & 0x3f))
  t107 = (v6215 ^ v6193)
  t108 = (v6222 * v6182)
  t109 = (v6229 ^ v6000)
  t110 = concat(0x0, ((v6255 == 1) ? 0x1 : 0x0))
  t111 = (v6263 ^ v6261)
  t112 = (v6265 * v6261)
  t113 = (v6276 >> 0x3c)
  t114 = (v6285 >> 0x20)
  t115 = (v6287 >> (zext<64>(extract<7:0>(v6278)) & 0x3f))
  t116 = zext<?>(v6301)
  t117 = (v6294 ^ v6272)
  t118 = (v6322 * v6261)
  t119 = (v6335 ^ v6333)
  t120 = (v6337 * v6333)
  t121 = (v6348 >> 0x3c)
  t122 = (v6357 >> 0x20)
  t123 = (v6359 >> (zext<64>(extract<7:0>(v6350)) & 0x3f))
  t124 = (v6366 ^ v6344)
  t125 = (v6373 * v6333)
  t126 = (v6329 ^ v6380)
  t127 = (v6393 ^ v6391)
  t128 = (v6395 * v6391)
  t129 = (v6406 >> 0x3c)
  t130 = (v6415 >> 0x20)
  t131 = (v6417 >> (zext<64>(extract<7:0>(v6408)) & 0x3f))
  t132 = (v6431 ^ v6384)
  t133 = (v6424 ^ v6402)
  t134 = (v6440 * v6391)
  t135 = (v6447 ^ v6380)
  t136 = (v6458 ^ v6451)
  t137 = (v6024 * v6309)
  t138 = (v6508 - v6469)
  t139 = (v6467 | v6433)
  t140 = concat(0x617ddb90be75de, ((v6527 == 1) ? 0x1 : 0x0))
  t141 = (v6544 ^ v6542)
  t142 = (v6559 * v6542)
  t143 = (v6570 >> 0x3c)
  t144 = (v6579 >> 0x20)
  t145 = (v6581 >> (zext<64>(extract<7:0>(v6572)) & 0x3f))
  t146 = (v6588 ^ v6566)
  t147 = (v6595 * v6542)
  t148 = (v6602 ^ v6380)
  t149 = (v6620 ^ v6613)
  t150 = concat(0x0, ((v6634 == 1) ? 0x1 : 0x0))
  t151 = (v6653 ^ v6651)
  t152 = (v6655 * v6651)
  t153 = (v6666 >> 0x3c)
  t154 = (v6675 >> 0x20)
  t155 = (v6677 >> (zext<64>(extract<7:0>(v6668)) & 0x3f))
  t156 = (v6684 ^ v6662)
  t157 = (v6711 * v6651)
  t158 = (v6718 ^ v6380)
  t159 = (v6722 - v6729)
  t160 = (v6745 + v6737)
  t161 = (v6965 - v6759)
  t162 = (v7147 - v6759)
  t163 = (v7170 + v7162)
  t164 = (v7475 - v7467)
  t165 = (v7537 - v7529)
  t166 = (v6759 + v2792)
  t167 = (v7579 + v7571)
  t168 = (v7625 - v7627)
  t169 = (v7639 * v7629)
  t170 = (v7627 + v7641)
  t171 = (v7686 - v7693)
  t172 = (v7645 - v7750)
  t173 = (v7743 - v7693)
  t174 = (v7791 - v7693)
  t175 = (v7945 - v7927)
  t176 = (v7947 + v7955)
  t177 = (v7957 * v7637)
  t178 = (v7927 + v7959)
  t179 = (v7971 - v7963)
  t180 = (v7973 + v7955)
  t181 = zext<?>(v7999)
  t182 = zext<?>(v8002)
  t183 = zext<?>(v8010)
  t184 = zext<?>(v8013)
  t185 = zext<?>(v8021)
  t186 = zext<?>(v8030)
  t187 = zext<?>(v8033)
  t188 = zext<?>(v8041)
  t189 = zext<?>(v8050)
  t190 = zext<?>(v8053)
  t191 = zext<?>(v8062)
  t192 = (v8070 >> 0x16)
  t193 = zext<?>(v8079)
  t194 = zext<?>(v8082)
  t195 = (v8090 >> 0x15)
  t196 = zext<?>(v8099)
  t197 = concat(0x0, (((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v8132)
  t199 = zext<?>(v8143)
  t200 = zext<?>(v8152)
  t201 = (v8153 << 0x16)
  t202 = (v8063 | v8163)
  t203 = zext<?>(v8177)
  t204 = (v8185 >> 0x2c)
  t205 = (v7997 >> 0x2b)
  t206 = zext<?>(v8201)
  t207 = zext<?>(v8209)
  t208 = zext<?>(v8224)
  t209 = concat(0x0, ((v8231 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v8235)
  t211 = concat(0x0, (((~(v8252) & ~(v8256)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v8260)
  t213 = zext<?>(v8268)
  t214 = zext<?>(v8284)
  t215 = zext<?>(v8293)
  t216 = zext<?>(v8302)
  t217 = (v8303 << 0x2c)
  t218 = (v8170 & v8318)
  t219 = (v8320 | v8311)
  t220 = (v8370 - v7959)
  t221 = (v7947 - v8394)
  t222 = (v8424 + v8345)
  t223 = concat(extract<63:8>(v8269), 0x1)
  t224 = (v8585 | v6522)
  t225 = concat(extract<63:8>(v8587), ((v8592 == 0) ? 0x1 : 0x0))
  t226 = concat(extract<63:8>(v8587), (((v8592 == 0) ? 0x1 : 0x0) | 0x1))
  t227 = concat(extract<63:8>(v8587), ((((v8592 == 0) ? 0x1 : 0x0) | 0x1) & 0xc5))
  t228 = zext<?>(v8657)
  t229 = (v8660 * v8557)
  t230 = (v8667 + v8553)
  t231 = (v8679 - v8681)
  t232 = (v8698 + v8681)
  t233 = (v8734 - v8349)
  t234 = zext<?>(v8761)
  t235 = zext<?>(v8769)
  t236 = zext<?>(v8776)
  t237 = (v8785 - v8787)
  t238 = (v8797 + v8787)
  t239 = (v8820 + v8736)
  t240 = (v8822 * v6302)
  t241 = zext<?>(v8845)
  t242 = zext<?>(v8850)
  t243 = zext<?>(v8858)
  t244 = zext<?>(v8866)
  t245 = (v8885 >> 0x1c)
  t246 = zext<?>(v8894)
  t247 = zext<?>(v8897)
  t248 = zext<?>(v8905)
  t249 = zext<?>(v8908)
  t250 = concat(0x0, (((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0))
  t251 = concat(0x0, (((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v8950)
  t253 = zext<?>(v8961)
  t254 = zext<?>(v8969)
  t255 = zext<?>(v8978)
  t256 = zext<?>(v8987)
  t257 = (v8979 << 0x1c)
  t258 = (v8867 | v8995)
  t259 = (v9009 >> 0x38)
  t260 = concat(0x0, (0xa6 | extract<7:0>(v9011)))
  t261 = concat(extract<63:8>(v8898), (((~(v9038) & ~(v9042)) == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v9046)
  t263 = concat(extract<63:8>(v9047), ((v9060 == 1) ? 0x1 : 0x0))
  t264 = concat(0x0, ((((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0) & ((v9060 == 1) ? 0x1 : 0x0)))
  t265 = concat(0x0, (((((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0) & ((v9060 == 1) ? 0x1 : 0x0)) | (((~(v9038) & ~(v9042)) == 1) ? 0x1 : 0x0)))
  t266 = concat(extract<63:8>(v8962), (((~(v9080) & ~(v9084)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v9088)
  t268 = zext<?>(v9097)
  t269 = concat(extract<63:8>(v9098), ((v9111 == 1) ? 0x1 : 0x0))
  t270 = concat(0x0, (0xa6 + extract<7:0>(v9011)))
  t271 = concat(0x0, ((0xa6 + extract<7:0>(v9011)) + (((((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0) & ((v9060 == 1) ? 0x1 : 0x0)) | (((~(v9038) & ~(v9042)) == 1) ? 0x1 : 0x0))))
  t272 = concat(0x0, ((((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0) & ((v9111 == 1) ? 0x1 : 0x0)))
  t273 = concat(0x0, (((((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0) & ((v9111 == 1) ? 0x1 : 0x0)) | (((~(v9080) & ~(v9084)) == 1) ? 0x1 : 0x0)))
  t274 = concat(0x0, ((((((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0) & ((v9111 == 1) ? 0x1 : 0x0)) | (((~(v9080) & ~(v9084)) == 1) ? 0x1 : 0x0)) + (0xa6 | extract<7:0>(v9011))))
  t275 = concat(0x0, (((0xa6 + extract<7:0>(v9011)) + (((((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0) & ((v9060 == 1) ? 0x1 : 0x0)) | (((~(v9038) & ~(v9042)) == 1) ? 0x1 : 0x0))) - ((((((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0) & ((v9111 == 1) ? 0x1 : 0x0)) | (((~(v9080) & ~(v9084)) == 1) ? 0x1 : 0x0)) + (0xa6 | extract<7:0>(v9011)))))
  t276 = (v9002 & v9161)
  t277 = zext<?>(v9171)
  t278 = (v9172 << 0x38)
  t279 = (v9181 - v8830)
  t280 = (v9189 + v9174)
  t281 = (v9558 - v9566)
  t282 = (v9596 - v9588)
  t283 = (v9606 + v9614)
  t284 = (v9624 | v9626)
  t285 = (v9231 + v9626)
  t286 = (v9635 - v9628)
  t287 = (v9637 & v9653)
  t288 = (v9626 >> 0x28)
  t289 = zext<?>(v9687)
  t290 = zext<?>(v9703)
  t291 = (v9639 & v9653)
  t292 = zext<?>(v9727)
  t293 = (v9728 << 0x28)
  t294 = (v9751 + v9759)
  t295 = (v9766 - v8830)
  t296 = (v9923 * v9925)
  t297 = (v9925 - v9905)
  t298 = (v9931 + v9939)
  t299 = (v9941 * v9943)
  t300 = (v9960 * v9943)
  t301 = (v9966 * v9943)
  t302 = (v9943 * v9895)
  t303 = (v9978 - v9972)
  t304 = (v9986 + v9893)
  t305 = (v10002 + v9972)
  t306 = (v10012 - v10004)
  t307 = (v10036 + v10034)
  t308 = (v10048 - v9883)
  t309 = (v10050 + v4891)
  t310 = (v9895 - v10070)
  t311 = (v10058 - v9972)
  t312 = (v10124 + v10116)
  t313 = (v10134 * v10046)
  t314 = (v10136 - v9883)
  t315 = (v10140 - v9972)
  t316 = (v10194 + v10186)
  t317 = (v10204 + v10070)
  t318 = (v10267 - v10265)
  t319 = (v10348 * v10350)
  t320 = (v10379 - v10381)
  t321 = (v10393 + v10381)
  t322 = (v10427 - v10420)
  t323 = (v10437 + v10429)
  t324 = (v10453 + v10447)
  t325 = (v10489 + v10491)
  t326 = (v10495 - v10493)
  t327 = (v10497 + v9939)
  t328 = (v9931 + v10511)
  t329 = (v10497 + v10511)
  t330 = (v9927 + v10511)
  t331 = (v10535 - v10489)
  t332 = (v10519 - v10491)
  t333 = (v10543 - v10491)
  t334 = (v10625 + v10617)
  t335 = (v10681 + v9968)
  t336 = (v10703 + v10695)
  t337 = (v10732 + v10724)
  t338 = (v10754 + v10746)
  t339 = (v10776 + v10768)
  t340 = (v9962 + v3034)
  t341 = (v10838 + v10830)
  t342 = (v10840 + v7606)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2054)
  t358 = extract<55:48>(v2054)
  t359 = extract<47:40>(v2054)
  t360 = extract<39:32>(v2054)
  t361 = extract<31:24>(v2054)
  t362 = extract<23:16>(v2054)
  t363 = extract<15:8>(v2054)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2056)
  t372 = extract<55:48>(v2056)
  t373 = extract<47:40>(v2056)
  t374 = extract<39:32>(v2056)
  t375 = extract<31:24>(v2056)
  t376 = extract<23:16>(v2056)
  t377 = extract<15:8>(v2056)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2053)
  t386 = extract<55:48>(v2053)
  t387 = extract<47:40>(v2053)
  t388 = extract<39:32>(v2053)
  t389 = extract<31:24>(v2053)
  t390 = extract<23:16>(v2053)
  t391 = extract<15:8>(v2053)
  t392 = extract<63:56>(v2055)
  t393 = extract<55:48>(v2055)
  t394 = extract<47:40>(v2055)
  t395 = extract<39:32>(v2055)
  t396 = extract<31:24>(v2055)
  t397 = extract<23:16>(v2055)
  t398 = extract<15:8>(v2055)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v2403)
  t407 = extract<55:48>(v2403)
  t408 = extract<47:40>(v2403)
  t409 = extract<39:32>(v2403)
  t410 = extract<31:24>(v2403)
  t411 = extract<23:16>(v2403)
  t412 = extract<15:8>(v2403)
  t413 = extract<63:56>(v2059)
  t414 = extract<55:48>(v2059)
  t415 = extract<47:40>(v2059)
  t416 = extract<39:32>(v2059)
  t417 = extract<31:24>(v2059)
  t418 = extract<23:16>(v2059)
  t419 = extract<15:8>(v2059)
  t420 = extract<63:56>(v2049)
  t421 = extract<55:48>(v2049)
  t422 = extract<47:40>(v2049)
  t423 = extract<39:32>(v2049)
  t424 = extract<31:24>(v2049)
  t425 = extract<23:16>(v2049)
  t426 = extract<15:8>(v2049)
  t427 = extract<63:56>(v2805)
  t428 = extract<55:48>(v2805)
  t429 = extract<47:40>(v2805)
  t430 = extract<39:32>(v2805)
  t431 = extract<31:24>(v2805)
  t432 = extract<23:16>(v2805)
  t433 = extract<15:8>(v2805)
  t434 = extract<63:56>(v2982)
  t435 = extract<55:48>(v2982)
  t436 = extract<47:40>(v2982)
  t437 = extract<39:32>(v2982)
  t438 = extract<31:24>(v2982)
  t439 = extract<23:16>(v2982)
  t440 = extract<15:8>(v2982)
  t441 = extract<63:56>(v3008)
  t442 = extract<55:48>(v3008)
  t443 = extract<47:40>(v3008)
  t444 = extract<39:32>(v3008)
  t445 = extract<31:24>(v3008)
  t446 = extract<23:16>(v3008)
  t447 = extract<15:8>(v3008)
  t448 = extract<63:56>(v3021)
  t449 = extract<55:48>(v3021)
  t450 = extract<47:40>(v3021)
  t451 = extract<39:32>(v3021)
  t452 = extract<31:24>(v3021)
  t453 = extract<23:16>(v3021)
  t454 = extract<15:8>(v3021)
  t455 = extract<63:56>(v3047)
  t456 = extract<55:48>(v3047)
  t457 = extract<47:40>(v3047)
  t458 = extract<39:32>(v3047)
  t459 = extract<31:24>(v3047)
  t460 = extract<23:16>(v3047)
  t461 = extract<15:8>(v3047)
  t462 = extract<63:56>(v3073)
  t463 = extract<55:48>(v3073)
  t464 = extract<47:40>(v3073)
  t465 = extract<39:32>(v3073)
  t466 = extract<31:24>(v3073)
  t467 = extract<23:16>(v3073)
  t468 = extract<15:8>(v3073)
  t469 = extract<63:56>(v3086)
  t470 = extract<55:48>(v3086)
  t471 = extract<47:40>(v3086)
  t472 = extract<39:32>(v3086)
  t473 = extract<31:24>(v3086)
  t474 = extract<23:16>(v3086)
  t475 = extract<15:8>(v3086)
  t476 = extract<63:56>(v3099)
  t477 = extract<55:48>(v3099)
  t478 = extract<47:40>(v3099)
  t479 = extract<39:32>(v3099)
  t480 = extract<31:24>(v3099)
  t481 = extract<23:16>(v3099)
  t482 = extract<15:8>(v3099)
  t483 = extract<63:56>(v3112)
  t484 = extract<55:48>(v3112)
  t485 = extract<47:40>(v3112)
  t486 = extract<39:32>(v3112)
  t487 = extract<31:24>(v3112)
  t488 = extract<23:16>(v3112)
  t489 = extract<15:8>(v3112)
  t490 = extract<63:56>(v3125)
  t491 = extract<55:48>(v3125)
  t492 = extract<47:40>(v3125)
  t493 = extract<39:32>(v3125)
  t494 = extract<31:24>(v3125)
  t495 = extract<23:16>(v3125)
  t496 = extract<15:8>(v3125)
  t497 = extract<31:0>(v4882)
  t498 = ((extract<7:0>(v4929) & (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1))) ^ (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1)))
  t499 = zext<?>(v5331)
  t500 = extract<63:56>(v5333)
  t501 = extract<55:48>(v5333)
  t502 = extract<47:40>(v5333)
  t503 = extract<39:32>(v5333)
  t504 = extract<31:24>(v5332)
  t505 = extract<23:16>(v5332)
  t506 = extract<15:8>(v5332)
  t507 = (v6233 - v6240)
  t508 = (extract<31:0>(v6259) & extract<31:0>(v6180))
  t509 = extract<63:56>(v6302)
  t510 = extract<55:48>(v6302)
  t511 = extract<47:40>(v6302)
  t512 = extract<39:32>(v6302)
  t513 = extract<31:24>(v6301)
  t514 = extract<23:16>(v6301)
  t515 = extract<15:8>(v6301)
  t516 = extract<63:56>(v6522)
  t517 = extract<55:48>(v6522)
  t518 = extract<47:40>(v6522)
  t519 = extract<39:32>(v6522)
  t520 = extract<31:24>(v6522)
  t521 = extract<23:16>(v6522)
  t522 = extract<15:8>(v6522)
  t523 = extract<63:56>(v6629)
  t524 = extract<55:48>(v6629)
  t525 = extract<47:40>(v6629)
  t526 = extract<39:32>(v6629)
  t527 = extract<31:24>(v6629)
  t528 = extract<23:16>(v6629)
  t529 = extract<15:8>(v6629)
  t530 = extract<63:56>(v7606)
  t531 = extract<55:48>(v7606)
  t532 = extract<47:40>(v7606)
  t533 = extract<39:32>(v7606)
  t534 = extract<31:24>(v7606)
  t535 = extract<23:16>(v7606)
  t536 = extract<15:8>(v7606)
  t537 = extract<63:56>(v7629)
  t538 = extract<55:48>(v7629)
  t539 = extract<47:40>(v7629)
  t540 = extract<39:32>(v7629)
  t541 = extract<31:24>(v7629)
  t542 = extract<23:16>(v7629)
  t543 = extract<15:8>(v7629)
  t544 = extract<63:56>(v7906)
  t545 = extract<55:48>(v7906)
  t546 = extract<47:40>(v7906)
  t547 = extract<39:32>(v7906)
  t548 = extract<31:24>(v7906)
  t549 = extract<23:16>(v7906)
  t550 = extract<15:8>(v7906)
  t551 = extract<31:0>(v7997)
  t552 = (v7999 & 0x3fffff)
  t553 = (v8010 & 0x1f1604)
  t554 = (v8013 + v8013)
  t555 = extract<31:0>((0x3f1604 + v7997))
  t556 = (v8030 & 0x3fffff)
  t557 = -(v8021)
  t558 = extract<31:0>((v7997 + v8042))
  t559 = (v8050 + 0x3f1604)
  t560 = (v8053 & 0x3fffff)
  t561 = extract<31:0>(v8072)
  t562 = (v8079 & 0x3fffff)
  t563 = (extract<31:0>(v8092) & 0xde5db)
  t564 = (v8062 - v8033)
  t565 = (v8033 - v8002)
  t566 = ((extract<31:0>(v8072) + 0x6f2ed) + zext<?>(v8126))
  t567 = (v8132 - v8099)
  t568 = (v8143 - extract<31:0>(v8122))
  t569 = (v8152 & 0x3fffff)
  t570 = (extract<31:0>(v8194) & 0x92860)
  t571 = (v8132 & 0x3fffff)
  t572 = (v8099 + extract<31:0>(v8122))
  t573 = (extract<31:0>(v8233) & extract<31:0>(v8122))
  t574 = (v8177 - v8209)
  t575 = (extract<31:0>(v8258) | v8235)
  t576 = (v8260 | v8201)
  t577 = (v8209 - v8082)
  t578 = (extract<31:0>(v8187) + zext<?>(v8278))
  t579 = (v8284 - v8268)
  t580 = (v8293 + 0x49430)
  t581 = extract<63:56>(v8327)
  t582 = extract<55:48>(v8327)
  t583 = extract<47:40>(v8327)
  t584 = extract<39:32>(v8327)
  t585 = extract<31:24>(v8327)
  t586 = extract<23:16>(v8327)
  t587 = extract<15:8>(v8327)
  t588 = extract<63:56>(v8534)
  t589 = extract<55:48>(v8534)
  t590 = extract<47:40>(v8534)
  t591 = extract<39:32>(v8534)
  t592 = extract<31:24>(v8534)
  t593 = extract<23:16>(v8534)
  t594 = extract<15:8>(v8534)
  t595 = ((((v8592 == 0) ? 0x1 : 0x0) | 0x1) & 0xc5)
  t596 = zext<?>(v8656)
  t597 = extract<63:56>(v8715)
  t598 = extract<55:48>(v8715)
  t599 = extract<47:40>(v8715)
  t600 = extract<39:32>(v8715)
  t601 = extract<31:24>(v8715)
  t602 = extract<23:16>(v8715)
  t603 = extract<15:8>(v8715)
  t604 = extract<63:56>(v8736)
  t605 = extract<55:48>(v8736)
  t606 = extract<47:40>(v8736)
  t607 = extract<39:32>(v8736)
  t608 = extract<31:24>(v8736)
  t609 = extract<23:16>(v8736)
  t610 = extract<15:8>(v8736)
  t611 = (0xdbfaaae2 | extract<31:0>(v8759))
  t612 = extract<31:0>((v8755 + v8759))
  t613 = (v8769 - v8761)
  t614 = extract<63:56>(v8801)
  t615 = extract<55:48>(v8801)
  t616 = extract<47:40>(v8801)
  t617 = extract<39:32>(v8801)
  t618 = extract<31:24>(v8801)
  t619 = extract<23:16>(v8801)
  t620 = extract<15:8>(v8801)
  t621 = extract<63:56>(v8830)
  t622 = extract<55:48>(v8830)
  t623 = extract<47:40>(v8830)
  t624 = extract<39:32>(v8830)
  t625 = extract<31:24>(v8830)
  t626 = extract<23:16>(v8830)
  t627 = extract<15:8>(v8830)
  t628 = extract<31:0>(v8772)
  t629 = (v8845 & 0xfffffff)
  t630 = (v8769 & 0xfffffff)
  t631 = (v8776 & 0xfffffff)
  t632 = extract<31:0>(v8887)
  t633 = (v8894 & 0xfffffff)
  t634 = extract<31:0>((v8878 + v8887))
  t635 = (extract<31:0>(v8887) | 0x672d71cd)
  t636 = (v8850 - v8858)
  t637 = (v8866 - v8858)
  t638 = (v8905 + extract<31:0>(v8931))
  t639 = (v8950 & 0xfffffff)
  t640 = (v8950 - v8908)
  t641 = (v8969 - extract<31:0>(v8948))
  t642 = (0xfffffff & v8978)
  t643 = (v8897 - v8961)
  t644 = (0x672d71cd + extract<31:0>(v8931))
  t645 = (v9046 & 0xfffffff)
  t646 = (v8987 - v8961)
  t647 = (v8908 + extract<31:0>(v8948))
  t648 = -(v9088)
  t649 = (v9097 & 0xfffffff)
  t650 = (((0xa6 + extract<7:0>(v9011)) + (((((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0) & ((v9060 == 1) ? 0x1 : 0x0)) | (((~(v9038) & ~(v9042)) == 1) ? 0x1 : 0x0))) - ((((((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0) & ((v9111 == 1) ? 0x1 : 0x0)) | (((~(v9080) & ~(v9084)) == 1) ? 0x1 : 0x0)) + (0xa6 | extract<7:0>(v9011))))
  t651 = zext<?>(v9170)
  t652 = extract<63:56>(v9426)
  t653 = extract<55:48>(v9426)
  t654 = extract<47:40>(v9426)
  t655 = extract<39:32>(v9426)
  t656 = extract<31:24>(v9426)
  t657 = extract<23:16>(v9426)
  t658 = extract<15:8>(v9426)
  t659 = extract<63:56>(v9439)
  t660 = extract<55:48>(v9439)
  t661 = extract<47:40>(v9439)
  t662 = extract<39:32>(v9439)
  t663 = extract<31:24>(v9439)
  t664 = extract<23:16>(v9439)
  t665 = extract<15:8>(v9439)
  t666 = extract<63:56>(v9452)
  t667 = extract<55:48>(v9452)
  t668 = extract<47:40>(v9452)
  t669 = extract<39:32>(v9452)
  t670 = extract<31:24>(v9452)
  t671 = extract<23:16>(v9452)
  t672 = extract<15:8>(v9452)
  t673 = extract<63:56>(v8671)
  t674 = extract<55:48>(v8671)
  t675 = extract<47:40>(v8671)
  t676 = extract<39:32>(v8671)
  t677 = extract<31:24>(v8671)
  t678 = extract<23:16>(v8671)
  t679 = extract<15:8>(v8671)
  t680 = extract<63:56>(v9476)
  t681 = extract<55:48>(v9476)
  t682 = extract<47:40>(v9476)
  t683 = extract<39:32>(v9476)
  t684 = extract<31:24>(v9476)
  t685 = extract<23:16>(v9476)
  t686 = extract<15:8>(v9476)
  t687 = (0xa672d7 | extract<31:0>(v9678))
  t688 = (v9664 - v9657)
  t689 = ((0xa672d7 + extract<31:0>(v9678)) + zext<?>(v9697))
  t690 = (v9664 - v9712)
  t691 = (v9703 - (v9687 + zext<?>(v9721)))
  t692 = extract<63:56>(v9738)
  t693 = extract<55:48>(v9738)
  t694 = extract<47:40>(v9738)
  t695 = extract<39:32>(v9738)
  t696 = extract<31:24>(v9738)
  t697 = extract<23:16>(v9738)
  t698 = extract<15:8>(v9738)
  t699 = extract<63:56>(v9862)
  t700 = extract<55:48>(v9862)
  t701 = extract<47:40>(v9862)
  t702 = extract<39:32>(v9862)
  t703 = extract<31:24>(v9862)
  t704 = extract<23:16>(v9862)
  t705 = extract<15:8>(v9862)
  t706 = extract<63:56>(v9945)
  t707 = extract<55:48>(v9945)
  t708 = extract<47:40>(v9945)
  t709 = extract<39:32>(v9945)
  t710 = extract<31:24>(v9945)
  t711 = extract<23:16>(v9945)
  t712 = extract<15:8>(v9945)
  t713 = extract<63:56>(v10244)
  t714 = extract<55:48>(v10244)
  t715 = extract<47:40>(v10244)
  t716 = extract<39:32>(v10244)
  t717 = extract<31:24>(v10244)
  t718 = extract<23:16>(v10244)
  t719 = extract<15:8>(v10244)
  t720 = extract<63:56>(v10327)
  t721 = extract<55:48>(v10327)
  t722 = extract<47:40>(v10327)
  t723 = extract<39:32>(v10327)
  t724 = extract<31:24>(v10327)
  t725 = extract<23:16>(v10327)
  t726 = extract<15:8>(v10327)
  t727 = extract<63:56>(v10360)
  t728 = extract<55:48>(v10360)
  t729 = extract<47:40>(v10360)
  t730 = extract<39:32>(v10360)
  t731 = extract<31:24>(v10360)
  t732 = extract<23:16>(v10360)
  t733 = extract<15:8>(v10360)
  t734 = extract<63:56>(v10397)
  t735 = extract<55:48>(v10397)
  t736 = extract<47:40>(v10397)
  t737 = extract<39:32>(v10397)
  t738 = extract<31:24>(v10397)
  t739 = extract<23:16>(v10397)
  t740 = extract<15:8>(v10397)
  t741 = extract<63:56>(v10461)
  t742 = extract<55:48>(v10461)
  t743 = extract<47:40>(v10461)
  t744 = extract<39:32>(v10461)
  t745 = extract<31:24>(v10461)
  t746 = extract<23:16>(v10461)
  t747 = extract<15:8>(v10461)
  t748 = extract<63:56>(v10641)
  t749 = extract<55:48>(v10641)
  t750 = extract<47:40>(v10641)
  t751 = extract<39:32>(v10641)
  t752 = extract<31:24>(v10641)
  t753 = extract<23:16>(v10641)
  t754 = extract<15:8>(v10641)
  t755 = extract<7:0>(v10916)
  t756 = (0x2 * extract<7:0>(v10916))
  t757 = (0x3 * extract<7:0>(v10916))
  t758 = (0x4 * extract<7:0>(v10916))
  t759 = (0x5 * extract<7:0>(v10916))
  t760 = (0x6 * extract<7:0>(v10916))
  t761 = (0x7 * extract<7:0>(v10916))
  t762 = (0x8 * extract<7:0>(v10916))
  t763 = (0x9 * extract<7:0>(v10916))
  t764 = (0xa * extract<7:0>(v10916))
  t765 = (0xb * extract<7:0>(v10916))
  t766 = (0xc * extract<7:0>(v10916))
  t767 = (0xd * extract<7:0>(v10916))
  t768 = (0xe * extract<7:0>(v10916))
  t769 = (0xf * extract<7:0>(v10916))
  t770 = (0x10 * extract<7:0>(v10916))
  t771 = (0x11 * extract<7:0>(v10916))
  t772 = (0x12 * extract<7:0>(v10916))
  t773 = (0x13 * extract<7:0>(v10916))
  t774 = (0x14 * extract<7:0>(v10916))
  t775 = (0x15 * extract<7:0>(v10916))
  t776 = (0x16 * extract<7:0>(v10916))
  t777 = (0x17 * extract<7:0>(v10916))
  t778 = (0x18 * extract<7:0>(v10916))
  t779 = (0x19 * extract<7:0>(v10916))
  t780 = (0x1a * extract<7:0>(v10916))
  t781 = (0x1b * extract<7:0>(v10916))
  t782 = (0x1c * extract<7:0>(v10916))
  t783 = (0x1d * extract<7:0>(v10916))
  t784 = (0x1e * extract<7:0>(v10916))
  t785 = (0x1f * extract<7:0>(v10916))
  t786 = (0x20 * extract<7:0>(v10916))
  t787 = (0x21 * extract<7:0>(v10916))
  t788 = (0x22 * extract<7:0>(v10916))
  t789 = (0x23 * extract<7:0>(v10916))
  t790 = (0x24 * extract<7:0>(v10916))
  t791 = (0x25 * extract<7:0>(v10916))
  t792 = (0x26 * extract<7:0>(v10916))
  t793 = (0x27 * extract<7:0>(v10916))
  t794 = (0x28 * extract<7:0>(v10916))
  t795 = (0x29 * extract<7:0>(v10916))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a3c565: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416ad5a3: mov rbp, rsp
    rbp = v2770;

    // 0x1416ad5ad: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1416ad5b8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1416ad5c4: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1416ad5eb: mov rdi, rdx
    rdi = v2846;

    // 0x1416ad5f2: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1416ad622: mov rsi, rdx
    rsi = v2910;

    // 0x1416ad636: mov rcx, r8
    rcx = v2927;

    // 0x1416ad649: or rsi, rdi
    rsi = v2912;

    // 0x1416ad64c: imul rdx, rsi
    rdx = v2947;

    // 0x1416ad656: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1416ad668: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x1416ad674: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x1416ad683: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1416ad692: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1416ad69e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1416ad6aa: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1416ad6b9: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x1416ad6c8: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x1416ad6d7: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x1416ad6e6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1416ad710: mov rcx, r8
    rcx = v2927;

    // 0x1416ad723: imul rdx, rsi
    rdx = v3172;

    // 0x1416ad748: mov r13, r8
    r13 = v2927;

    // 0x1416ad74f: mov rcx, r8
    rcx = v2927;

    // 0x1416ad762: imul rdx, rsi
    rdx = v3247;

    // 0x1416ad787: mov rcx, r8
    rcx = v2927;

    // 0x1416ad79a: imul rdx, rsi
    rdx = v3309;

    // 0x1416ad7bf: mov rcx, r8
    rcx = v2927;

    // 0x1416ad7d2: imul rdx, rsi
    rdx = v3371;

    // 0x1416ad7f7: mov rcx, r8
    rcx = v2927;

    // 0x1416ad80a: imul rdx, rsi
    rdx = v3433;

    // 0x1416ad82f: mov rcx, r8
    rcx = v2927;

    // 0x1416ad842: imul rdx, rsi
    rdx = v3495;

    // 0x1416ad867: mov rcx, r8
    rcx = v2927;

    // 0x1416ad86d: mov r10, rax
    r10 = v3538;

    // 0x1416ad8b2: mov r8, qword ptr [rbp - 0x98]
    r8 = v3034;

    // 0x1416ad8cc: imul rax, rsi
    rax = v3570;

    // 0x1416ad8d0: imul rdi, rsi
    rdi = v3628;

    // 0x1416ad8ee: mov r8, rdx
    r8 = v3681;

    // 0x1416ad922: mov rdi, r9
    rdi = v2818;

    // 0x1416ad931: mov rax, r13
    rax = v3222;

    // 0x1416ad944: mov rdx, rax
    rdx = v3780;

    // 0x1416ad94b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2982;

    // 0x1416ad94f: sub rsi, rdx
    rsi = v3794;

    // 0x1416ad952: sub rsi, r11
    rsi = t1;

    // 0x1416ad955: sub rsi, r10
    rsi = t2;

    // 0x1416ad958: add rsi, rcx
    rsi = t3;

    // 0x1416ad95b: sub rax, rdx
    rax = v3780;

    // 0x1416ad965: add r10, rdx
    r10 = v3836;

    // 0x1416ad968: mov r9, qword ptr [rbp - 0x18]
    r9 = v2880;

    // 0x1416ad970: sub rax, rsi
    rax = v3828;

    // 0x1416ad973: add r10, rsi
    r10 = v3855;

    // 0x1416ad97b: add r10, rax
    r10 = v3877;

    // 0x1416ad9c6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3060;

    // 0x1416ad9ca: mov rdx, rdi
    rdx = v3970;

    // 0x1416ad9e5: mov rax, r12
    rax = v4006;

    // 0x1416ad9f3: mov r14, r8
    r14 = v4019;

    // 0x1416ada05: add r14, rcx
    r14 = v4032;

    // 0x1416ada08: mov rcx, r14
    rcx = v4047;

    // 0x1416ada0b: add r14, rax
    r14 = v4012;

    // 0x1416ada26: add rbx, rax
    rbx = v4071;

    // 0x1416ada6b: mov rax, r15
    rax = v4118;

    // 0x1416adab4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3060;

    // 0x1416adae4: mov rdx, r15
    rdx = v4118;

    // 0x1416adaed: mov r8, qword ptr [rbp - 0x70]
    r8 = v4100;

    // 0x1416adb0e: mov r12, qword ptr [rbp - 0x28]
    r12 = v3652;

    // 0x1416adb12: mov r13, qword ptr [rbp - 0x80]
    r13 = v3681;

    // 0x1416adb94: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3742;

    // 0x1416adb9e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2927;

    // 0x1416adbbf: mov rdx, rsi
    rdx = v4684;

    // 0x1416adbc8: imul rdx, rcx
    rdx = v4688;

    // 0x1416adbd0: imul rax, rcx
    rax = v4667;

    // 0x1416adbe8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3034;

    // 0x1416adbef: mov r14, rdx
    r14 = v4742;

    // 0x1416adc0a: add rsi, rcx
    rsi = v4684;

    // 0x1416adc11: sub r14, rcx
    r14 = v4746;

    // 0x1416adc5e: mov rax, qword ptr [rbp - 0x90]
    rax = v3073;

    // 0x1416adc65: sub rcx, rax
    rcx = t4;

    // 0x1416adc68: shr rcx, 0x3f
    rcx = t5;

    // 0x1416adc8a: add rdx, rax
    rdx = t6;

    // 0x1416adc8d: mov rdi, rax
    rdi = v4872;

    // 0x1416adc90: add rdx, rsi
    rdx = t7;

    // 0x1416adc93: shr rdx, 0x3f
    rdx = t8;

    // 0x1416adc97: mov ebx, ecx
    rbx = t9;

    // 0x1416adc99: and bl, dl
    rbx = t10;

    // 0x1416adc9b: xor bl, cl
    rbx = t11;

    // 0x1416adca7: mov r11, rax
    r11 = v4872;

    // 0x1416adcaa: xor r11, r10
    r11 = t12;

    // 0x1416adcad: imul r11, r10
    r11 = t13;

    // 0x1416adcb1: mov rcx, r11
    rcx = v4964;

    // 0x1416adcb4: shr rcx, 0x3c
    rcx = t14;

    // 0x1416adcb8: mov rsi, r11
    rsi = v4964;

    // 0x1416adcbb: shr rsi, 0x20
    rsi = t15;

    // 0x1416adcbf: shr rsi, cl
    rsi = t16;

    // 0x1416adcc2: xor rsi, r11
    rsi = t17;

    // 0x1416adccf: xor rax, r8
    rax = t18;

    // 0x1416adcd2: imul rax, r8
    rax = t19;

    // 0x1416adcd6: mov rcx, rax
    rcx = v5009;

    // 0x1416adcd9: shr rcx, 0x3c
    rcx = t20;

    // 0x1416adcdd: mov r11, rax
    r11 = v5009;

    // 0x1416adce0: shr r11, 0x20
    r11 = t21;

    // 0x1416adce4: shr r11, cl
    r11 = t22;

    // 0x1416adce7: imul rsi, r10
    rsi = t23;

    // 0x1416adceb: xor r11, rax
    r11 = t24;

    // 0x1416adcee: imul r11, r8
    r11 = t25;

    // 0x1416adcf2: xor r11, rsi
    r11 = t26;

    // 0x1416adcff: mov r10, rdi
    r10 = v4919;

    // 0x1416add02: mov r8, rdi
    r8 = v4919;

    // 0x1416add05: xor r10, rax
    r10 = t27;

    // 0x1416add08: imul r10, rax
    r10 = t28;

    // 0x1416add0c: mov rcx, r10
    rcx = v5073;

    // 0x1416add0f: shr rcx, 0x3c
    rcx = t29;

    // 0x1416add13: mov rdi, r10
    rdi = v5073;

    // 0x1416add16: shr rdi, 0x20
    rdi = t30;

    // 0x1416add1a: shr rdi, cl
    rdi = t31;

    // 0x1416add27: xor rcx, r11
    rcx = t32;

    // 0x1416add2a: xor rdi, r10
    rdi = t33;

    // 0x1416add2d: imul rdi, rax
    rdi = t34;

    // 0x1416add31: xor rdi, rsi
    rdi = t35;

    // 0x1416add3e: xor r10, rdi
    r10 = t36;

    // 0x1416add41: or r10, rcx
    r10 = t37;

    // 0x1416add4e: mov rdi, r8
    rdi = v5064;

    // 0x1416add51: xor rdi, rax
    rdi = t38;

    // 0x1416add54: imul rdi, rax
    rdi = t39;

    // 0x1416add58: mov rcx, rdi
    rcx = v5156;

    // 0x1416add5b: shr rcx, 0x3c
    rcx = t40;

    // 0x1416add5f: mov r11, rdi
    r11 = v5156;

    // 0x1416add62: shr r11, 0x20
    r11 = t41;

    // 0x1416add66: shr r11, cl
    r11 = t42;

    // 0x1416add69: xor r11, rdi
    r11 = t43;

    // 0x1416add6c: imul r11, rax
    r11 = t44;

    // 0x1416add70: xor r11, rsi
    r11 = t45;

    // 0x1416add7d: xor rax, r11
    rax = t46;

    // 0x1416add83: mov r11, qword ptr [rbp - 0x18]
    r11 = v2880;

    // 0x1416add8b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4776;

    // 0x1416add8f: add rsi, r15
    rsi = v5226;

    // 0x1416add92: xor bl, 1
    rbx = t47;

    // 0x1416add95: or rax, r10
    rax = t48;

    // 0x1416add98: mov rax, qword ptr [rbp - 0x80]
    rax = v4626;

    // 0x1416add9c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4698;

    // 0x1416adda0: mov rax, qword ptr [rcx + rax]
    rax = v4448;

    // 0x1416addb5: mov rax, qword ptr [rax + r9]
    rax = v4448;

    // 0x1416addc0: setne al
    rax = t49;

    // 0x1416addc6: sub r12, r15
    r12 = v5284;

    // 0x1416addd6: and al, bl
    rax = t50;

    // 0x1416addd8: and dl, al
    rdx = t51;

    // 0x1416addda: xor dl, al
    rdx = t52;

    // 0x1416adddc: movzx r9d, dl
    r9 = t53;

    // 0x1416adde0: imul r13, r9
    r13 = t54;

    // 0x1416adde4: add rcx, r13
    rcx = t55;

    // 0x1416adde7: mov r14, qword ptr [rbp - 0x10]
    r14 = v2846;

    // 0x1416addef: mov rax, qword ptr [rcx + rsi]
    rax = v4448;

    // 0x1416addfa: mov r15, qword ptr [rbp - 0x98]
    r15 = v3034;

    // 0x1416ade01: mov rcx, r15
    rcx = v5366;

    // 0x1416ade04: mov r10, qword ptr [rbp - 0x68]
    r10 = v2995;

    // 0x1416ade15: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3742;

    // 0x1416ade56: mov r8, qword ptr [rbp - 0x30]
    r8 = v4833;

    // 0x1416ade6a: mov r8, qword ptr [rbp - 0x50]
    r8 = v3744;

    // 0x1416ade72: sub rcx, rax
    rcx = v5372;

    // 0x1416ade7b: add rax, r10
    rax = v5370;

    // 0x1416ade7e: mov r12, r11
    r12 = v5220;

    // 0x1416ade85: add rax, rsi
    rax = v5487;

    // 0x1416ade88: sub rdx, rsi
    rdx = v5479;

    // 0x1416ade9c: imul rdi, r9
    rdi = t56;

    // 0x1416adea0: add rcx, rdi
    rcx = t57;

    // 0x1416adea7: mov r10, r14
    r10 = v5347;

    // 0x1416adeaa: mov rdi, qword ptr [rcx + rax]
    rdi = t58;

    // 0x1416adedc: mov r14, r8
    r14 = v5457;

    // 0x1416adedf: add rdx, rax
    rdx = v5560;

    // 0x1416adef2: mov r8, rdx
    r8 = v5600;

    // 0x1416adf0f: mov r13, qword ptr [rbp - 0x20]
    r13 = v2861;

    // 0x1416adf20: mov rsi, rdx
    rsi = v5658;

    // 0x1416adf37: sub rcx, rax
    rcx = v5682;

    // 0x1416adf47: imul rdx, r9
    rdx = t59;

    // 0x1416adf4b: add rsi, rdx
    rsi = t60;

    // 0x1416adf51: add r8, rax
    r8 = v5720;

    // 0x1416adf58: add r8, rsi
    r8 = v5728;

    // 0x1416adf96: sub r15, rdi
    r15 = t61;

    // 0x1416adf99: add rax, r15
    rax = t62;

    // 0x1416adfa0: sub r15, rax
    r15 = v5797;

    // 0x1416adfa3: add rdx, r15
    rdx = t63;

    // 0x1416adfb3: add rsi, r15
    rsi = t64;

    // 0x1416adfb6: add rax, rdi
    rax = v5556;

    // 0x1416adfbd: add rax, rdx
    rax = v5850;

    // 0x1416adfc0: sub rsi, rdx
    rsi = v5842;

    // 0x1416adfcd: add rdx, rsi
    rdx = t65;

    // 0x1416adfd4: add rdx, rax
    rdx = v5862;

    // 0x1416adfe8: mov rsi, rdi
    rsi = v5556;

    // 0x1416adfeb: mov r10, rdi
    r10 = v5556;

    // 0x1416adfee: xor rsi, rax
    rsi = t66;

    // 0x1416adff1: imul rsi, rax
    rsi = t67;

    // 0x1416adff5: mov rcx, rsi
    rcx = v5924;

    // 0x1416adff8: shr rcx, 0x3c
    rcx = t68;

    // 0x1416adffc: mov rdx, rsi
    rdx = v5924;

    // 0x1416adfff: shr rdx, 0x20
    rdx = t69;

    // 0x1416ae003: shr rdx, cl
    rdx = t70;

    // 0x1416ae010: mov r8, r10
    r8 = v5915;

    // 0x1416ae013: xor r8, rdi
    r8 = t71;

    // 0x1416ae016: imul r8, rdi
    r8 = t72;

    // 0x1416ae01a: mov rcx, r8
    rcx = v5964;

    // 0x1416ae01d: shr rcx, 0x3c
    rcx = t73;

    // 0x1416ae021: mov r9, r8
    r9 = v5964;

    // 0x1416ae024: shr r9, 0x20
    r9 = t74;

    // 0x1416ae028: shr r9, cl
    r9 = t75;

    // 0x1416ae02b: xor rdx, rsi
    rdx = t76;

    // 0x1416ae02e: imul rdx, rax
    rdx = t77;

    // 0x1416ae032: xor r9, r8
    r9 = t78;

    // 0x1416ae035: imul r9, rdi
    r9 = t79;

    // 0x1416ae039: xor r9, rdx
    r9 = t80;

    // 0x1416ae046: add rax, r9
    rax = t81;

    // 0x1416ae053: mov rdi, r10
    rdi = v5915;

    // 0x1416ae056: xor rdi, rsi
    rdi = t82;

    // 0x1416ae059: imul rdi, rsi
    rdi = t83;

    // 0x1416ae05d: mov rcx, rdi
    rcx = v6043;

    // 0x1416ae060: shr rcx, 0x3c
    rcx = t84;

    // 0x1416ae064: mov r8, rdi
    r8 = v6043;

    // 0x1416ae067: shr r8, 0x20
    r8 = t85;

    // 0x1416ae06b: shr r8, cl
    r8 = t86;

    // 0x1416ae06e: xor r8, rdi
    r8 = t87;

    // 0x1416ae071: imul r8, rsi
    r8 = t88;

    // 0x1416ae075: xor r8, rdx
    r8 = t89;

    // 0x1416ae082: xor rdi, r8
    rdi = t90;

    // 0x1416ae08f: mov r8, r10
    r8 = v5915;

    // 0x1416ae092: xor r8, rsi
    r8 = t91;

    // 0x1416ae095: imul r8, rsi
    r8 = t92;

    // 0x1416ae099: mov rcx, r8
    rcx = v6110;

    // 0x1416ae09c: shr rcx, 0x3c
    rcx = t93;

    // 0x1416ae0a0: mov r9, r8
    r9 = v6110;

    // 0x1416ae0a3: shr r9, 0x20
    r9 = t94;

    // 0x1416ae0a7: shr r9, cl
    r9 = t95;

    // 0x1416ae0aa: xor r9, r8
    r9 = t96;

    // 0x1416ae0ad: imul r9, rsi
    r9 = t97;

    // 0x1416ae0b1: xor r9, rdx
    r9 = t98;

    // 0x1416ae0be: xor rcx, r9
    rcx = t99;

    // 0x1416ae0c3: or rcx, rdi
    rcx = t100;

    // 0x1416ae0c6: sete sil
    rsi = t101;

    // 0x1416ae0d4: mov r8, r10
    r8 = v5915;

    // 0x1416ae0d7: xor r8, rdi
    r8 = t102;

    // 0x1416ae0da: imul r8, rdi
    r8 = t103;

    // 0x1416ae0de: mov rcx, r8
    rcx = v6193;

    // 0x1416ae0e1: shr rcx, 0x3c
    rcx = t104;

    // 0x1416ae0e5: mov r9, r8
    r9 = v6193;

    // 0x1416ae0e8: shr r9, 0x20
    r9 = t105;

    // 0x1416ae0ec: shr r9, cl
    r9 = t106;

    // 0x1416ae0ef: xor r9, r8
    r9 = t107;

    // 0x1416ae0f2: imul r9, rdi
    r9 = t108;

    // 0x1416ae0f6: xor r9, rdx
    r9 = t109;

    // 0x1416ae108: sete dl
    rdx = t110;

    // 0x1416ae10b: mov r9, rdx
    r9 = v6257;

    // 0x1416ae118: mov r8, r10
    r8 = v5915;

    // 0x1416ae11b: xor r8, rdx
    r8 = t111;

    // 0x1416ae11e: imul r8, rdx
    r8 = t112;

    // 0x1416ae122: mov rcx, r8
    rcx = v6272;

    // 0x1416ae125: shr rcx, 0x3c
    rcx = t113;

    // 0x1416ae129: mov rdi, r8
    rdi = v6272;

    // 0x1416ae12c: shr rdi, 0x20
    rdi = t114;

    // 0x1416ae130: shr rdi, cl
    rdi = t115;

    // 0x1416ae133: and r9d, esi
    r9 = t116;

    // 0x1416ae136: mov r11, r9
    r11 = v6302;

    // 0x1416ae13d: xor rdi, r8
    rdi = t117;

    // 0x1416ae140: imul rdi, rdx
    rdi = t118;

    // 0x1416ae14e: mov r8, r10
    r8 = v5915;

    // 0x1416ae151: xor r8, rsi
    r8 = t119;

    // 0x1416ae154: imul r8, rsi
    r8 = t120;

    // 0x1416ae158: mov rcx, r8
    rcx = v6344;

    // 0x1416ae15b: shr rcx, 0x3c
    rcx = t121;

    // 0x1416ae15f: mov rdx, r8
    rdx = v6344;

    // 0x1416ae162: shr rdx, 0x20
    rdx = t122;

    // 0x1416ae166: shr rdx, cl
    rdx = t123;

    // 0x1416ae169: xor rdx, r8
    rdx = t124;

    // 0x1416ae16c: imul rdx, rsi
    rdx = t125;

    // 0x1416ae170: xor rdi, rdx
    rdi = t126;

    // 0x1416ae17d: mov r8, r10
    r8 = v5915;

    // 0x1416ae180: xor r8, rsi
    r8 = t127;

    // 0x1416ae183: imul r8, rsi
    r8 = t128;

    // 0x1416ae187: mov rcx, r8
    rcx = v6402;

    // 0x1416ae18a: shr rcx, 0x3c
    rcx = t129;

    // 0x1416ae18e: mov r9, r8
    r9 = v6402;

    // 0x1416ae191: shr r9, 0x20
    r9 = t130;

    // 0x1416ae195: shr r9, cl
    r9 = t131;

    // 0x1416ae1a2: xor rcx, rdi
    rcx = t132;

    // 0x1416ae1a5: xor r9, r8
    r9 = t133;

    // 0x1416ae1a8: imul r9, rsi
    r9 = t134;

    // 0x1416ae1ac: xor r9, rdx
    r9 = t135;

    // 0x1416ae1b9: xor rsi, r9
    rsi = t136;

    // 0x1416ae1bc: mov r8, rsi
    r8 = v6460;

    // 0x1416ae1bf: imul rax, r11
    rax = t137;

    // 0x1416ae1c3: mov rsi, rbx
    rsi = v5382;

    // 0x1416ae1ce: mov r13, rsi
    r13 = v6473;

    // 0x1416ae1e2: sub rsi, rax
    rsi = t138;

    // 0x1416ae1e9: or r8, rcx
    r8 = t139;

    // 0x1416ae1f3: sete bl
    rbx = t140;

    // 0x1416ae200: mov r8, r10
    r8 = v5915;

    // 0x1416ae203: mov r11, r10
    r11 = v5915;

    // 0x1416ae20d: xor r8, rdi
    r8 = t141;

    // 0x1416ae210: imul r8, rdi
    r8 = t142;

    // 0x1416ae214: mov rcx, r8
    rcx = v6566;

    // 0x1416ae217: shr rcx, 0x3c
    rcx = t143;

    // 0x1416ae21b: mov r9, r8
    r9 = v6566;

    // 0x1416ae21e: shr r9, 0x20
    r9 = t144;

    // 0x1416ae222: shr r9, cl
    r9 = t145;

    // 0x1416ae225: xor r9, r8
    r9 = t146;

    // 0x1416ae228: imul r9, rdi
    r9 = t147;

    // 0x1416ae22f: xor r9, rdx
    r9 = t148;

    // 0x1416ae23e: xor rdi, r9
    rdi = t149;

    // 0x1416ae248: sete cl
    rcx = t150;

    // 0x1416ae24b: mov r10, rcx
    r10 = v6647;

    // 0x1416ae258: mov r8, r11
    r8 = v6546;

    // 0x1416ae25b: xor r8, rdi
    r8 = t151;

    // 0x1416ae25e: imul r8, rdi
    r8 = t152;

    // 0x1416ae262: mov rcx, r8
    rcx = v6662;

    // 0x1416ae265: shr rcx, 0x3c
    rcx = t153;

    // 0x1416ae269: mov r9, r8
    r9 = v6662;

    // 0x1416ae26c: shr r9, 0x20
    r9 = t154;

    // 0x1416ae270: shr r9, cl
    r9 = t155;

    // 0x1416ae27e: xor r9, r8
    r9 = t156;

    // 0x1416ae281: imul r9, rdi
    r9 = t157;

    // 0x1416ae285: xor r9, rdx
    r9 = t158;

    // 0x1416ae288: add rsi, rax
    rsi = v6469;

    // 0x1416ae28b: sub r9, rsi
    r9 = t159;

    // 0x1416ae298: add rax, r9
    rax = t160;

    // 0x1416ae29f: add rax, rsi
    rax = v6729;

    // 0x1416ae2ac: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5353;

    // 0x1416ae2b3: mov rdx, r15
    rdx = v6769;

    // 0x1416ae2bd: mov rcx, rdx
    rcx = v6780;

    // 0x1416ae2c4: mov rsi, rdx
    rsi = v6780;

    // 0x1416ae2db: mov r9, r15
    r9 = v6769;

    // 0x1416ae2e5: mov rcx, r9
    rcx = v6827;

    // 0x1416ae2ec: mov rdx, r9
    rdx = v6827;

    // 0x1416ae30e: mov r8, r15
    r8 = v6769;

    // 0x1416ae318: mov rcx, r8
    rcx = v6889;

    // 0x1416ae31f: mov r9, r8
    r9 = v6889;

    // 0x1416ae350: mov r8, r12
    r8 = v5495;

    // 0x1416ae360: sub r14, rax
    r14 = t161;

    // 0x1416ae381: mov r8, r15
    r8 = v6769;

    // 0x1416ae38b: mov rcx, r8
    rcx = v7019;

    // 0x1416ae392: mov r9, r8
    r9 = v7019;

    // 0x1416ae3c3: mov r8, r15
    r8 = v6769;

    // 0x1416ae3cd: mov rcx, r8
    rcx = v7096;

    // 0x1416ae3d4: mov r9, r8
    r9 = v7096;

    // 0x1416ae3e3: mov r12, rsi
    r12 = v7127;

    // 0x1416ae3f0: sub r9, rax
    r9 = t162;

    // 0x1416ae3f3: sub r9, r14
    r9 = v7154;

    // 0x1416ae400: add rdx, r9
    rdx = t163;

    // 0x1416ae40d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3060;

    // 0x1416ae411: mov r9, rsi
    r9 = v7182;

    // 0x1416ae414: xor r9, r8
    r9 = v7180;

    // 0x1416ae41b: mov rcx, r9
    rcx = v7193;

    // 0x1416ae422: mov rdi, r9
    rdi = v7193;

    // 0x1416ae436: mov r11, rsi
    r11 = v7182;

    // 0x1416ae439: xor r11, r10
    r11 = v7222;

    // 0x1416ae440: mov rcx, r11
    rcx = v7233;

    // 0x1416ae447: mov rbx, r11
    rbx = v7233;

    // 0x1416ae479: mov r10, rsi
    r10 = v7182;

    // 0x1416ae47c: xor r10, r9
    r10 = v7300;

    // 0x1416ae483: mov rcx, r10
    rcx = v7311;

    // 0x1416ae48a: mov r11, r10
    r11 = v7311;

    // 0x1416ae4b5: xor rsi, r10
    rsi = v7367;

    // 0x1416ae4bc: mov rcx, rsi
    rcx = v7376;

    // 0x1416ae4c3: mov rbx, rsi
    rbx = v7376;

    // 0x1416ae4f2: mov r10, qword ptr [rbp - 0x10]
    r10 = v2846;

    // 0x1416ae4f9: lea rdi, [rax + r14]
    rdi = v6759;

    // 0x1416ae4fd: add rdi, rdx
    rdi = v7465;

    // 0x1416ae50a: sub r8, rdi
    r8 = t164;

    // 0x1416ae528: mov r9, rcx
    r9 = v7520;

    // 0x1416ae52b: add rdi, r8
    rdi = v7467;

    // 0x1416ae538: sub rcx, rdi
    rcx = t165;

    // 0x1416ae53b: add rax, qword ptr [rbp - 0xe8]
    rax = t166;

    // 0x1416ae542: add rax, r14
    rax = v7547;

    // 0x1416ae545: add rax, rdx
    rax = v7555;

    // 0x1416ae548: add rax, r8
    rax = v7563;

    // 0x1416ae555: add rdx, rax
    rdx = t167;

    // 0x1416ae55c: mov r10, r9
    r10 = v7527;

    // 0x1416ae563: add rdx, rcx
    rdx = v7581;

    // 0x1416ae56a: mov rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x1416ae571: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3073;

    // 0x1416ae578: sub rax, rdx
    rax = t168;

    // 0x1416ae57b: mov r8, qword ptr [rbp - 0x30]
    r8 = v6302;

    // 0x1416ae57f: mov rdi, r8
    rdi = v7637;

    // 0x1416ae582: imul rdi, rax
    rdi = t169;

    // 0x1416ae586: mov r9, rax
    r9 = v7629;

    // 0x1416ae590: mov r14, qword ptr [rbp - 0x70]
    r14 = v6693;

    // 0x1416ae594: or r14, qword ptr [rbp - 0x48]
    r14 = v6490;

    // 0x1416ae5a1: mov rax, r15
    rax = v6769;

    // 0x1416ae5a7: add rdx, rdi
    rdx = t170;

    // 0x1416ae5aa: sub rax, rdx
    rax = t171;

    // 0x1416ae5be: mov rsi, r15
    rsi = v6769;

    // 0x1416ae5c4: add rdi, rax
    rdi = v7641;

    // 0x1416ae5c7: sub r9, rdi
    r9 = t172;

    // 0x1416ae5ca: sub rsi, rdx
    rsi = t173;

    // 0x1416ae5d9: sub r15, rdx
    r15 = t174;

    // 0x1416ae5dc: lea rcx, [rdx + rax]
    rcx = v7693;

    // 0x1416ae5e0: sub rsi, rax
    rsi = v7766;

    // 0x1416ae5e3: sub r15, rax
    r15 = v7798;

    // 0x1416ae5eb: add rcx, rsi
    rcx = v7806;

    // 0x1416ae5ee: sub r9, rsi
    r9 = v7758;

    // 0x1416ae5f1: sub r15, rsi
    r15 = v7816;

    // 0x1416ae5f4: mov rax, r9
    rax = v7836;

    // 0x1416ae5fb: add rcx, rax
    rcx = v7828;

    // 0x1416ae5fe: sub r15, rax
    r15 = v7844;

    // 0x1416ae601: sub r9, rax
    r9 = v7836;

    // 0x1416ae608: add rcx, r15
    rcx = v7858;

    // 0x1416ae60b: sub r9, r15
    r9 = v7874;

    // 0x1416ae612: add r9, rcx
    r9 = v7886;

    // 0x1416ae630: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2982;

    // 0x1416ae634: sub rdx, rcx
    rdx = t175;

    // 0x1416ae641: lea rsi, [rdx + rax]
    rsi = t176;

    // 0x1416ae645: imul rsi, r8
    rsi = t177;

    // 0x1416ae649: add rcx, rsi
    rcx = t178;

    // 0x1416ae64c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3099;

    // 0x1416ae653: sub r8, rcx
    r8 = t179;

    // 0x1416ae656: add r8, rax
    r8 = t180;

    // 0x1416ae659: mov r11, r14
    r11 = v7660;

    // 0x1416ae666: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3125;

    // 0x1416ae66d: mov edi, r12d
    rdi = t181;

    // 0x1416ae670: and edi, r13d
    rdi = t182;

    // 0x1416ae673: mov ecx, r12d
    rcx = t183;

    // 0x1416ae676: and ecx, 0x1f1604
    rcx = t184;

    // 0x1416ae67c: add ecx, ecx
    rcx = t185;

    // 0x1416ae67e: lea r10d, [r12 + 0x3f1604]
    r10 = t186;

    // 0x1416ae686: and r10d, r13d
    r10 = t187;

    // 0x1416ae689: neg ecx
    rcx = t188;

    // 0x1416ae68b: lea eax, [r12 + rcx]
    rax = t189;

    // 0x1416ae68f: add eax, 0x3f1604
    rax = t190;

    // 0x1416ae694: and eax, r13d
    rax = t191;

    // 0x1416ae697: mov rcx, r12
    rcx = v7997;

    // 0x1416ae69a: shr rcx, 0x16
    rcx = t192;

    // 0x1416ae69e: mov r9d, ecx
    r9 = t193;

    // 0x1416ae6a1: and r9d, r13d
    r9 = t194;

    // 0x1416ae6a4: mov rbx, r12
    rbx = v7997;

    // 0x1416ae6a7: shr rbx, 0x15
    rbx = t195;

    // 0x1416ae6ab: and ebx, 0xde5db
    rbx = t196;

    // 0x1416ae6b7: seta r14b
    r14 = t197;

    // 0x1416ae6be: adc ecx, 0x6f2ed
    rcx = t198;

    // 0x1416ae6c4: mov edi, ecx
    rdi = t198;

    // 0x1416ae6c6: sub edi, ebx
    rdi = t199;

    // 0x1416ae6c8: sub edi, r14d
    rdi = t200;

    // 0x1416ae6cb: mov r15d, edi
    r15 = t200;

    // 0x1416ae6ce: shl rdi, 0x16
    rdi = t201;

    // 0x1416ae6d2: or rax, rdi
    rax = t202;

    // 0x1416ae6d5: and r15d, r13d
    r15 = t203;

    // 0x1416ae6d8: mov r10, r12
    r10 = v7997;

    // 0x1416ae6db: shr r10, 0x2c
    r10 = t204;

    // 0x1416ae6df: shr r12, 0x2b
    r12 = t205;

    // 0x1416ae6e3: and r12d, 0x92860
    r12 = t206;

    // 0x1416ae6ea: and ecx, r13d
    rcx = t207;

    // 0x1416ae6f0: add ebx, r14d
    rbx = t208;

    // 0x1416ae6f3: sete r13b
    r13 = t209;

    // 0x1416ae6f7: and r13d, r14d
    r13 = t210;

    // 0x1416ae6ff: seta bl
    rbx = t211;

    // 0x1416ae702: or ebx, r13d
    rbx = t212;

    // 0x1416ae705: or ebx, r12d
    rbx = t213;

    // 0x1416ae70b: adc r10d, 0
    r10 = t214;

    // 0x1416ae70f: sub r10d, ebx
    r10 = t215;

    // 0x1416ae712: add r10d, 0x49430
    r10 = t216;

    // 0x1416ae719: shl r10, 0x2c
    r10 = t217;

    // 0x1416ae727: and rax, rcx
    rax = t218;

    // 0x1416ae72a: or rax, r10
    rax = t219;

    // 0x1416ae73e: mov rcx, rdi
    rcx = v8345;

    // 0x1416ae741: mov r14, qword ptr [rbp - 0xf8]
    r14 = v7927;

    // 0x1416ae752: add rcx, rax
    rcx = v8327;

    // 0x1416ae755: sub rcx, rsi
    rcx = t220;

    // 0x1416ae758: sub rcx, r11
    rcx = v8378;

    // 0x1416ae75b: add rsi, r11
    rsi = v7959;

    // 0x1416ae75e: sub r8, r11
    r8 = v7981;

    // 0x1416ae761: mov r11, qword ptr [rbp - 0x20]
    r11 = v6975;

    // 0x1416ae769: sub rdx, rsi
    rdx = t221;

    // 0x1416ae76c: sub rdx, rcx
    rdx = v8416;

    // 0x1416ae76f: sub r8, rcx
    r8 = v8402;

    // 0x1416ae77f: add rsi, r13
    rsi = v8394;

    // 0x1416ae782: add rsi, rcx
    rsi = v8450;

    // 0x1416ae785: add rdx, rdi
    rdx = t222;

    // 0x1416ae788: mov rcx, rdx
    rcx = v8466;

    // 0x1416ae78b: mov r12, qword ptr [rbp - 0x18]
    r12 = v7134;

    // 0x1416ae793: sub r8, rcx
    r8 = v8432;

    // 0x1416ae796: sub rdx, rcx
    rdx = v8466;

    // 0x1416ae799: add rsi, rcx
    rsi = v8458;

    // 0x1416ae79c: mov r9, qword ptr [rbp - 0x28]
    r9 = v7485;

    // 0x1416ae7a4: sub rdx, r8
    rdx = v8490;

    // 0x1416ae7a7: add rsi, r8
    rsi = v8498;

    // 0x1416ae7aa: mov r15, qword ptr [rbp - 0x10]
    r15 = v7527;

    // 0x1416ae7b2: add rsi, rdx
    rsi = v8520;

    // 0x1416ae7bc: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5269;

    // 0x1416ae7c3: mov r8, qword ptr [rbp - 0x68]
    r8 = v2995;

    // 0x1416ae7d3: mov bl, byte ptr [rbp - 0x78]
    rbx = t223;

    // 0x1416ae7d8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6629;

    // 0x1416ae7df: or rcx, qword ptr [rbp - 0x118]
    rcx = t224;

    // 0x1416ae7e6: setne cl
    rcx = t225;

    // 0x1416ae7e9: or cl, bl
    rcx = t226;

    // 0x1416ae7eb: and cl, dl
    rcx = t227;

    // 0x1416ae7ed: or rax, qword ptr [rbp - 0x150]
    rax = v2910;

    // 0x1416ae7f4: or r15, r9
    r15 = v8506;

    // 0x1416ae7f7: or rax, r15
    rax = v8610;

    // 0x1416ae7fa: or r15, r12
    r15 = v8476;

    // 0x1416ae801: or r15, r11
    r15 = v8410;

    // 0x1416ae804: movzx ecx, cl
    rcx = t228;

    // 0x1416ae807: or r15, rcx
    r15 = v8658;

    // 0x1416ae80a: imul r15, r8
    r15 = t229;

    // 0x1416ae80e: add r15, rdi
    r15 = t230;

    // 0x1416ae811: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3008;

    // 0x1416ae818: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2982;

    // 0x1416ae81c: sub rcx, rdx
    rcx = t231;

    // 0x1416ae81f: or rax, r12
    rax = v8624;

    // 0x1416ae822: imul rcx, rax
    rcx = v8683;

    // 0x1416ae826: mov r8, rax
    r8 = v8691;

    // 0x1416ae82d: add rcx, rdx
    rcx = t232;

    // 0x1416ae837: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3047;

    // 0x1416ae83b: sub rsi, r14
    rsi = t233;

    // 0x1416ae842: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5353;

    // 0x1416ae84c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3112;

    // 0x1416ae853: or eax, ecx
    rax = t234;

    // 0x1416ae855: lea edi, [r12 + rcx]
    rdi = t235;

    // 0x1416ae859: mov r9, rcx
    r9 = v8759;

    // 0x1416ae85c: mov edx, edi
    rdx = t235;

    // 0x1416ae85e: sub edi, eax
    rdi = t236;

    // 0x1416ae860: mov rax, qword ptr [rbp - 0xc8]
    rax = v3021;

    // 0x1416ae867: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3125;

    // 0x1416ae86e: sub rax, rcx
    rax = t237;

    // 0x1416ae871: imul rax, r8
    rax = v8789;

    // 0x1416ae875: add rax, rcx
    rax = t238;

    // 0x1416ae889: add rax, rsi
    rax = t239;

    // 0x1416ae88c: imul rax, qword ptr [rbp - 0x30]
    rax = t240;

    // 0x1416ae895: mov ecx, r9d
    rcx = t241;

    // 0x1416ae89d: and ecx, eax
    rcx = t242;

    // 0x1416ae89f: and edx, eax
    rdx = t243;

    // 0x1416ae8a1: and edi, eax
    rdi = t244;

    // 0x1416ae8a9: mov rbx, r12
    rbx = v8755;

    // 0x1416ae8b0: mov rax, r9
    rax = v8772;

    // 0x1416ae8b3: shr rax, 0x1c
    rax = t245;

    // 0x1416ae8b7: mov r11d, eax
    r11 = t246;

    // 0x1416ae8ba: and r11d, r8d
    r11 = t247;

    // 0x1416ae8bd: lea esi, [rbx + rax]
    rsi = t248;

    // 0x1416ae8c0: or eax, ebx
    rax = t249;

    // 0x1416ae8c7: seta r10b
    r10 = t250;

    // 0x1416ae8cf: seta cl
    rcx = t251;

    // 0x1416ae8d2: add esi, r10d
    rsi = t252;

    // 0x1416ae8d5: mov edx, esi
    rdx = t252;

    // 0x1416ae8d7: and edx, r8d
    rdx = t253;

    // 0x1416ae8da: sub esi, eax
    rsi = t254;

    // 0x1416ae8dc: sub esi, ecx
    rsi = t255;

    // 0x1416ae8de: and r8d, esi
    r8 = t256;

    // 0x1416ae8e1: shl rsi, 0x1c
    rsi = t257;

    // 0x1416ae8e5: or rdi, rsi
    rdi = t258;

    // 0x1416ae8e8: mov rsi, r9
    rsi = v8772;

    // 0x1416ae8eb: shr rsi, 0x38
    rsi = t259;

    // 0x1416ae8ef: mov r14, r12
    r14 = v8755;

    // 0x1416ae8f9: or r9b, sil
    r9 = t260;

    // 0x1416ae8ff: seta r11b
    r11 = t261;

    // 0x1416ae903: add ebx, r10d
    rbx = t262;

    // 0x1416ae90c: sete bl
    rbx = t263;

    // 0x1416ae90f: and r10b, bl
    r10 = t264;

    // 0x1416ae912: or r10b, r11b
    r10 = t265;

    // 0x1416ae918: seta dl
    rdx = t266;

    // 0x1416ae91b: add eax, ecx
    rax = t267;

    // 0x1416ae91d: neg eax
    rax = t268;

    // 0x1416ae924: sete al
    rax = t269;

    // 0x1416ae927: add r14b, sil
    r14 = t270;

    // 0x1416ae92a: add r14b, r10b
    r14 = t271;

    // 0x1416ae92d: and cl, al
    rcx = t272;

    // 0x1416ae92f: or cl, dl
    rcx = t273;

    // 0x1416ae931: add cl, r9b
    rcx = t274;

    // 0x1416ae934: sub r14b, cl
    r14 = t275;

    // 0x1416ae941: and rdi, rax
    rdi = t276;

    // 0x1416ae944: movzx eax, r14b
    rax = t277;

    // 0x1416ae948: shl rax, 0x38
    rax = t278;

    // 0x1416ae94c: add rdi, qword ptr [rbp - 0xd0]
    rdi = v9163;

    // 0x1416ae953: sub rdi, qword ptr [rbp - 0x38]
    rdi = t279;

    // 0x1416ae957: add rdi, rax
    rdi = t280;

    // 0x1416ae969: mov rcx, r12
    rcx = v8755;

    // 0x1416ae975: mov r14, r12
    r14 = v8755;

    // 0x1416ae99a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5740;

    // 0x1416ae9a1: mov r8, qword ptr [rbp - 0x130]
    r8 = v5892;

    // 0x1416ae9c8: mov rdx, r14
    rdx = v9231;

    // 0x1416ae9fd: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2673;

    // 0x1416aea04: mov r8, qword ptr [rbp - 0x40]
    r8 = v7606;

    // 0x1416aea0b: mov r8, qword ptr [rbp - 0x108]
    r8 = v7906;

    // 0x1416aea16: mov r8, qword ptr [rbp - 0x100]
    r8 = v8534;

    // 0x1416aea25: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8715;

    // 0x1416aea54: mov r15, qword ptr [rbp - 0xd0]
    r15 = v8351;

    // 0x1416aea5b: add r12, r15
    r12 = v9526;

    // 0x1416aea61: mov rax, qword ptr [rbp - 0x38]
    rax = v8830;

    // 0x1416aea65: sub r12, rax
    r12 = t281;

    // 0x1416aea68: sub r12, rdi
    r12 = v9568;

    // 0x1416aea70: add rax, rdi
    rax = v9566;

    // 0x1416aea73: mov r11, qword ptr [rbp - 0x60]
    r11 = v8736;

    // 0x1416aea77: sub r11, rax
    r11 = t282;

    // 0x1416aea7a: sub r11, r12
    r11 = v9598;

    // 0x1416aea87: add r11, rcx
    r11 = t283;

    // 0x1416aea8a: mov rcx, r14
    rcx = v9231;

    // 0x1416aea8d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3112;

    // 0x1416aea94: or rcx, r10
    rcx = t284;

    // 0x1416aea97: lea rdx, [r14 + r10]
    rdx = t285;

    // 0x1416aea9b: mov rsi, rdx
    rsi = v9635;

    // 0x1416aea9e: sub rdx, rcx
    rdx = t286;

    // 0x1416aeaa1: mov rcx, r11
    rcx = v9616;

    // 0x1416aeab3: mov r9, r14
    r9 = v9231;

    // 0x1416aeab9: and rsi, r8
    rsi = t287;

    // 0x1416aeac0: shr r10, 0x28
    r10 = t288;

    // 0x1416aeac7: or ebx, r10d
    rbx = t289;

    // 0x1416aeacd: adc r14d, r10d
    r14 = t290;

    // 0x1416aead0: and rdx, r8
    rdx = t291;

    // 0x1416aead6: sbb r14d, ebx
    r14 = t292;

    // 0x1416aead9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2673;

    // 0x1416aeae0: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8801;

    // 0x1416aeaee: add rdx, r15
    rdx = v9712;

    // 0x1416aeaf1: shl r14, 0x28
    r14 = t293;

    // 0x1416aeaf5: add rdx, r14
    rdx = t294;

    // 0x1416aeaf8: sub rdx, qword ptr [rbp - 0x38]
    rdx = t295;

    // 0x1416aeafc: sub rdx, rdi
    rdx = v9774;

    // 0x1416aeaff: add r13, rax
    r13 = v9588;

    // 0x1416aeb02: sub rdx, r12
    rdx = v9782;

    // 0x1416aeb05: add r13, r12
    r13 = v9790;

    // 0x1416aeb08: sub rdx, rcx
    rdx = v9798;

    // 0x1416aeb0b: sub r11, rcx
    r11 = v9616;

    // 0x1416aeb0e: add r13, rcx
    r13 = v9806;

    // 0x1416aeb16: sub r11, rdx
    r11 = v9822;

    // 0x1416aeb19: add r13, rdx
    r13 = v9830;

    // 0x1416aeb21: add r13, r11
    r13 = v9850;

    // 0x1416aeb2b: mov r12, qword ptr [rbp - 0x58]
    r12 = v3060;

    // 0x1416aeb2f: mov r13, qword ptr [rbp - 0x160]
    r13 = v3937;

    // 0x1416aeb65: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3125;

    // 0x1416aeb6c: imul rsi, r9
    rsi = t296;

    // 0x1416aeb70: sub r9, rcx
    r9 = t297;

    // 0x1416aeb7d: lea rcx, [r9 + r14]
    rcx = t298;

    // 0x1416aeb81: mov r8, qword ptr [rbp - 0x30]
    r8 = v6302;

    // 0x1416aeb85: imul rcx, r8
    rcx = t299;

    // 0x1416aeb97: imul r11, r8
    r11 = t300;

    // 0x1416aeba5: imul rdi, r8
    rdi = t301;

    // 0x1416aeba9: imul r8, r12
    r8 = t302;

    // 0x1416aebad: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4626;

    // 0x1416aebb4: sub rdx, r8
    rdx = t303;

    // 0x1416aebb7: add rdx, rax
    rdx = t304;

    // 0x1416aebba: mov r10, qword ptr [rbp - 0x170]
    r10 = v3910;

    // 0x1416aebc1: add r10, r8
    r10 = t305;

    // 0x1416aebc4: mov rax, qword ptr [rbp - 0x178]
    rax = v3538;

    // 0x1416aebcb: sub rax, r10
    rax = t306;

    // 0x1416aebd3: sub rax, rdx
    rax = v10014;

    // 0x1416aebd6: mov r10, rax
    r10 = v10026;

    // 0x1416aebe3: add rax, r10
    rax = t307;

    // 0x1416aebe6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3073;

    // 0x1416aebed: mov r10, rcx
    r10 = v10046;

    // 0x1416aebf0: sub r10, r13
    r10 = t308;

    // 0x1416aebf3: add r10, qword ptr [rbp - 0x158]
    r10 = t309;

    // 0x1416aebff: lea rbx, [r8 + rdx]
    rbx = v9972;

    // 0x1416aec03: sub r12, rbx
    r12 = t310;

    // 0x1416aec06: sub r12, rax
    r12 = v10072;

    // 0x1416aec0e: sub r10, r8
    r10 = t311;

    // 0x1416aec11: sub r10, rdx
    r10 = v10092;

    // 0x1416aec14: sub r10, rax
    r10 = v10100;

    // 0x1416aec17: sub r10, r12
    r10 = v10108;

    // 0x1416aec24: add r15, r10
    r15 = t312;

    // 0x1416aec31: imul r10, rcx
    r10 = t313;

    // 0x1416aec35: sub r10, r13
    r10 = t314;

    // 0x1416aec38: sub r10, r8
    r10 = t315;

    // 0x1416aec3b: sub r10, rdx
    r10 = v10148;

    // 0x1416aec3e: mov r13, qword ptr [rbp - 0x28]
    r13 = v7485;

    // 0x1416aec46: sub r10, rax
    r10 = v10156;

    // 0x1416aec49: sub r10, r12
    r10 = v10170;

    // 0x1416aec4c: sub r10, r15
    r10 = v10178;

    // 0x1416aec59: add r8, r10
    r8 = t316;

    // 0x1416aec5c: mov r10, qword ptr [rbp - 0x168]
    r10 = v4071;

    // 0x1416aec63: add r10, rbx
    r10 = t317;

    // 0x1416aec66: add r10, rax
    r10 = v10206;

    // 0x1416aec69: add r10, r12
    r10 = v10214;

    // 0x1416aec6c: add r10, r15
    r10 = v10222;

    // 0x1416aec6f: mov r15, qword ptr [rbp - 0x10]
    r15 = v7527;

    // 0x1416aec77: add r10, r8
    r10 = v10230;

    // 0x1416aec7a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x1416aec88: mov r8, qword ptr [rbp - 0x90]
    r8 = v3073;

    // 0x1416aec8f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5254;

    // 0x1416aec96: sub rdx, r8
    rdx = t318;

    // 0x1416aec99: mov r12, qword ptr [rbp - 0x50]
    r12 = v7660;

    // 0x1416aeca1: mov rax, qword ptr [rbp - 0xa0]
    rax = v7629;

    // 0x1416aeca8: sub rax, rdx
    rax = v10283;

    // 0x1416aecab: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6975;

    // 0x1416aecb3: add rax, rdx
    rax = v10279;

    // 0x1416aecb6: add r8, rax
    r8 = v10265;

    // 0x1416aecc1: add rax, r8
    rax = v10307;

    // 0x1416aecc4: mov r10, rcx
    r10 = v10252;

    // 0x1416aecd8: mov r8, qword ptr [rbp - 0x180]
    r8 = v3086;

    // 0x1416aecdf: imul rax, r8
    rax = t319;

    // 0x1416aece7: add rax, r8
    rax = v10350;

    // 0x1416aecf1: mov rax, qword ptr [rbp - 0xe0]
    rax = v3099;

    // 0x1416aecf8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8327;

    // 0x1416aecff: sub rax, rcx
    rax = t320;

    // 0x1416aed02: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8691;

    // 0x1416aed06: imul rax, rdx
    rax = v10383;

    // 0x1416aed0a: add rax, rcx
    rax = t321;

    // 0x1416aed14: mov r15, r10
    r15 = v10335;

    // 0x1416aed28: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3112;

    // 0x1416aed2f: sub rcx, rax
    rcx = t322;

    // 0x1416aed3c: add r8, rcx
    r8 = t323;

    // 0x1416aed3f: imul r8, rdx
    r8 = v10439;

    // 0x1416aed50: add r10, r8
    r10 = t324;

    // 0x1416aed5a: or r12, rbx
    r12 = v10293;

    // 0x1416aed5d: mov r10, rbx
    r10 = v10293;

    // 0x1416aed60: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9905;

    // 0x1416aed64: mov rbx, qword ptr [rbp - 0x60]
    rbx = v9945;

    // 0x1416aed68: lea rax, [rcx + rbx]
    rax = t325;

    // 0x1416aed6c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5915;

    // 0x1416aed73: sub rdx, rax
    rdx = t326;

    // 0x1416aed76: lea r8, [rdx + r14]
    r8 = t327;

    // 0x1416aed7e: sub r14, r8
    r14 = v9939;

    // 0x1416aed81: add r9, r14
    r9 = t328;

    // 0x1416aed84: add rdx, r14
    rdx = t329;

    // 0x1416aed87: add rsi, r14
    rsi = t330;

    // 0x1416aed8a: sub rsi, rcx
    rsi = t331;

    // 0x1416aed8d: sub r9, rbx
    r9 = t332;

    // 0x1416aed90: sub rsi, rbx
    rsi = t333;

    // 0x1416aed93: add r8, rax
    r8 = v10493;

    // 0x1416aed96: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7134;

    // 0x1416aed9e: sub rdx, r9
    rdx = v10527;

    // 0x1416aeda1: sub rsi, r9
    rsi = v10559;

    // 0x1416aeda4: add r8, r9
    r8 = v10567;

    // 0x1416aedab: sub rsi, rdx
    rsi = v10589;

    // 0x1416aedae: add r8, rdx
    r8 = v10597;

    // 0x1416aedbb: add rax, r8
    rax = t334;

    // 0x1416aedbe: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7527;

    // 0x1416aedc6: add rax, rsi
    rax = v10627;

    // 0x1416aedf2: add rax, rdi
    rax = t335;

    // 0x1416aedfa: sub rdi, rax
    rdi = v9968;

    // 0x1416aee07: add rdx, rdi
    rdx = t336;

    // 0x1416aee0f: or rcx, r10
    rcx = v10487;

    // 0x1416aee12: sub rdi, rdx
    rdi = v10695;

    // 0x1416aee1f: add rsi, rdi
    rsi = t337;

    // 0x1416aee26: sub rdi, rsi
    rdi = v10724;

    // 0x1416aee33: add r8, rdi
    r8 = t338;

    // 0x1416aee3a: sub rdi, r8
    rdi = v10746;

    // 0x1416aee47: add r9, rdi
    r9 = t339;

    // 0x1416aee4e: add r11, qword ptr [rbp - 0x98]
    r11 = t340;

    // 0x1416aee55: add r11, rax
    r11 = v10790;

    // 0x1416aee58: add r11, rdx
    r11 = v10798;

    // 0x1416aee5b: add r11, rsi
    r11 = v10806;

    // 0x1416aee5e: add r11, r8
    r11 = v10814;

    // 0x1416aee61: add r11, r9
    r11 = v10822;

    // 0x1416aee6e: add rax, r11
    rax = t341;

    // 0x1416aee71: add rax, qword ptr [rbp - 0x40]
    rax = t342;

    // 0x1416aee75: mov r12, r15
    r12 = v10416;

    // 0x1416aee7f: pop rbp
    rbp = v2057;

    // 0x14049af61: mov rsp, r12
    rsp = v10856;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9439;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9452;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8671;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9476;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9738;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9862;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10244;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10327;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10360;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10397;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10461;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10641;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049af71: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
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
    *(uint8_t*)0x7fff001fee77 = t350;
    *(uint8_t*)0x7fff001fee76 = t351;
    *(uint8_t*)0x7fff001fee75 = t352;
    *(uint8_t*)0x7fff001fee74 = t353;
    *(uint8_t*)0x7fff001fee73 = t354;
    *(uint8_t*)0x7fff001fee72 = t355;
    *(uint8_t*)0x7fff001fee71 = t356;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t357;
    *(uint8_t*)0x7fff001fee96 = t358;
    *(uint8_t*)0x7fff001fee95 = t359;
    *(uint8_t*)0x7fff001fee94 = t360;
    *(uint8_t*)0x7fff001fee93 = t361;
    *(uint8_t*)0x7fff001fee92 = t362;
    *(uint8_t*)0x7fff001fee91 = t363;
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
    *(uint8_t*)0x7fff001feecf = t364;
    *(uint8_t*)0x7fff001feece = t365;
    *(uint8_t*)0x7fff001feecd = t366;
    *(uint8_t*)0x7fff001feecc = t367;
    *(uint8_t*)0x7fff001feecb = t368;
    *(uint8_t*)0x7fff001feeca = t369;
    *(uint8_t*)0x7fff001feec9 = t370;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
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
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t385;
    *(uint8_t*)0x7fff001fef3e = t386;
    *(uint8_t*)0x7fff001fef3d = t387;
    *(uint8_t*)0x7fff001fef3c = t388;
    *(uint8_t*)0x7fff001fef3b = t389;
    *(uint8_t*)0x7fff001fef3a = t390;
    *(uint8_t*)0x7fff001fef39 = t391;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t392;
    *(uint8_t*)0x7fff001fef46 = t393;
    *(uint8_t*)0x7fff001fef45 = t394;
    *(uint8_t*)0x7fff001fef44 = t395;
    *(uint8_t*)0x7fff001fef43 = t396;
    *(uint8_t*)0x7fff001fef42 = t397;
    *(uint8_t*)0x7fff001fef41 = t398;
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
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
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

    // 0x1404158e8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a3c576: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a3c587: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416ad5a2: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416ad5b1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x1;
    *(uint8_t*)0x7fff001fed4e = 0x5d;
    *(uint8_t*)0x7fff001fed4d = 0x76;
    *(uint8_t*)0x7fff001fed4c = 0x6c;
    *(uint8_t*)0x7fff001fed4b = 0x18;
    *(uint8_t*)0x7fff001fed4a = 0xb8;
    *(uint8_t*)0x7fff001fed49 = 0xe2;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1416ad5bd: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t427;
    *(uint8_t*)0x7fff001fed96 = t428;
    *(uint8_t*)0x7fff001fed95 = t429;
    *(uint8_t*)0x7fff001fed94 = t430;
    *(uint8_t*)0x7fff001fed93 = t431;
    *(uint8_t*)0x7fff001fed92 = t432;
    *(uint8_t*)0x7fff001fed91 = t433;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1416ad5e5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x765a06724da7ab54;

    // 0x1416ad5ee: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x1416ad606: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xaf1fa0f408b59fc4;

    // 0x1416ad60c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x1416ad61c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xaf1fa0f408b59fc3;

    // 0x1416ad625: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2910;

    // 0x1416ad65b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t434;
    *(uint8_t*)0x7fff001fedfe = t435;
    *(uint8_t*)0x7fff001fedfd = t436;
    *(uint8_t*)0x7fff001fedfc = t437;
    *(uint8_t*)0x7fff001fedfb = t438;
    *(uint8_t*)0x7fff001fedfa = t439;
    *(uint8_t*)0x7fff001fedf9 = t440;
    *(uint64_t*)0x7fff001fedf8 = v2982;

    // 0x1416ad664: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2995;

    // 0x1416ad66d: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t441;
    *(uint8_t*)0x7fff001fed7e = t442;
    *(uint8_t*)0x7fff001fed7d = t443;
    *(uint8_t*)0x7fff001fed7c = t444;
    *(uint8_t*)0x7fff001fed7b = t445;
    *(uint8_t*)0x7fff001fed7a = t446;
    *(uint8_t*)0x7fff001fed79 = t447;
    *(uint64_t*)0x7fff001fed78 = v3008;

    // 0x1416ad67c: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t448;
    *(uint8_t*)0x7fff001fed6e = t449;
    *(uint8_t*)0x7fff001fed6d = t450;
    *(uint8_t*)0x7fff001fed6c = t451;
    *(uint8_t*)0x7fff001fed6b = t452;
    *(uint8_t*)0x7fff001fed6a = t453;
    *(uint8_t*)0x7fff001fed69 = t454;
    *(uint64_t*)0x7fff001fed68 = v3021;

    // 0x1416ad68b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3034;

    // 0x1416ad69a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t455;
    *(uint8_t*)0x7fff001fedd6 = t456;
    *(uint8_t*)0x7fff001fedd5 = t457;
    *(uint8_t*)0x7fff001fedd4 = t458;
    *(uint8_t*)0x7fff001fedd3 = t459;
    *(uint8_t*)0x7fff001fedd2 = t460;
    *(uint8_t*)0x7fff001fedd1 = t461;
    *(uint64_t*)0x7fff001fedd0 = v3047;

    // 0x1416ad6a6: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3060;

    // 0x1416ad6b2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t462;
    *(uint8_t*)0x7fff001feda6 = t463;
    *(uint8_t*)0x7fff001feda5 = t464;
    *(uint8_t*)0x7fff001feda4 = t465;
    *(uint8_t*)0x7fff001feda3 = t466;
    *(uint8_t*)0x7fff001feda2 = t467;
    *(uint8_t*)0x7fff001feda1 = t468;
    *(uint64_t*)0x7fff001feda0 = v3073;

    // 0x1416ad6c1: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = t469;
    *(uint8_t*)0x7fff001fecb6 = t470;
    *(uint8_t*)0x7fff001fecb5 = t471;
    *(uint8_t*)0x7fff001fecb4 = t472;
    *(uint8_t*)0x7fff001fecb3 = t473;
    *(uint8_t*)0x7fff001fecb2 = t474;
    *(uint8_t*)0x7fff001fecb1 = t475;
    *(uint64_t*)0x7fff001fecb0 = v3086;

    // 0x1416ad6d0: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t476;
    *(uint8_t*)0x7fff001fed56 = t477;
    *(uint8_t*)0x7fff001fed55 = t478;
    *(uint8_t*)0x7fff001fed54 = t479;
    *(uint8_t*)0x7fff001fed53 = t480;
    *(uint8_t*)0x7fff001fed52 = t481;
    *(uint8_t*)0x7fff001fed51 = t482;
    *(uint64_t*)0x7fff001fed50 = v3099;

    // 0x1416ad6df: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t483;
    *(uint8_t*)0x7fff001fed86 = t484;
    *(uint8_t*)0x7fff001fed85 = t485;
    *(uint8_t*)0x7fff001fed84 = t486;
    *(uint8_t*)0x7fff001fed83 = t487;
    *(uint8_t*)0x7fff001fed82 = t488;
    *(uint8_t*)0x7fff001fed81 = t489;
    *(uint64_t*)0x7fff001fed80 = v3112;

    // 0x1416ad6ee: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t490;
    *(uint8_t*)0x7fff001fed8e = t491;
    *(uint8_t*)0x7fff001fed8d = t492;
    *(uint8_t*)0x7fff001fed8c = t493;
    *(uint8_t*)0x7fff001fed8b = t494;
    *(uint8_t*)0x7fff001fed8a = t495;
    *(uint8_t*)0x7fff001fed89 = t496;
    *(uint64_t*)0x7fff001fed88 = v3125;

    // 0x1416ad6ff: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed47 = t462;
    *(uint8_t*)0x7fff001fed46 = t463;
    *(uint8_t*)0x7fff001fed45 = t464;
    *(uint8_t*)0x7fff001fed44 = t465;
    *(uint8_t*)0x7fff001fed43 = t466;
    *(uint8_t*)0x7fff001fed42 = t467;
    *(uint8_t*)0x7fff001fed41 = t468;
    *(uint64_t*)0x7fff001fed40 = v3073;

    // 0x1416ad737: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fed47 = t441;
    *(uint8_t*)0x7fff001fed46 = t442;
    *(uint8_t*)0x7fff001fed45 = t443;
    *(uint8_t*)0x7fff001fed44 = t444;
    *(uint8_t*)0x7fff001fed43 = t445;
    *(uint8_t*)0x7fff001fed42 = t446;
    *(uint8_t*)0x7fff001fed41 = t447;
    *(uint64_t*)0x7fff001fed40 = v3008;

    // 0x1416ad74b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2927;

    // 0x1416ad776: mov qword ptr [rcx + rax], rdi
    *(uint64_t*)0x7fff001fed40 = v2995;

    // 0x1416ad7ae: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fed47 = t448;
    *(uint8_t*)0x7fff001fed46 = t449;
    *(uint8_t*)0x7fff001fed45 = t450;
    *(uint8_t*)0x7fff001fed44 = t451;
    *(uint8_t*)0x7fff001fed43 = t452;
    *(uint8_t*)0x7fff001fed42 = t453;
    *(uint8_t*)0x7fff001fed41 = t454;
    *(uint64_t*)0x7fff001fed40 = v3021;

    // 0x1416ad7e6: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fed47 = t483;
    *(uint8_t*)0x7fff001fed46 = t484;
    *(uint8_t*)0x7fff001fed45 = t485;
    *(uint8_t*)0x7fff001fed44 = t486;
    *(uint8_t*)0x7fff001fed43 = t487;
    *(uint8_t*)0x7fff001fed42 = t488;
    *(uint8_t*)0x7fff001fed41 = t489;
    *(uint64_t*)0x7fff001fed40 = v3112;

    // 0x1416ad81e: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fed47 = t469;
    *(uint8_t*)0x7fff001fed46 = t470;
    *(uint8_t*)0x7fff001fed45 = t471;
    *(uint8_t*)0x7fff001fed44 = t472;
    *(uint8_t*)0x7fff001fed43 = t473;
    *(uint8_t*)0x7fff001fed42 = t474;
    *(uint8_t*)0x7fff001fed41 = t475;
    *(uint64_t*)0x7fff001fed40 = v3086;

    // 0x1416ad856: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fed47 = t476;
    *(uint8_t*)0x7fff001fed46 = t477;
    *(uint8_t*)0x7fff001fed45 = t478;
    *(uint8_t*)0x7fff001fed44 = t479;
    *(uint8_t*)0x7fff001fed43 = t480;
    *(uint8_t*)0x7fff001fed42 = t481;
    *(uint8_t*)0x7fff001fed41 = t482;
    *(uint64_t*)0x7fff001fed40 = v3099;

    // 0x1416ad870: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x3f;
    *(uint8_t*)0x7fff001fecbe = 0x90;
    *(uint8_t*)0x7fff001fecbd = 0xa8;
    *(uint8_t*)0x7fff001fecbc = 0x1c;
    *(uint8_t*)0x7fff001fecbb = 0xe;
    *(uint8_t*)0x7fff001fecba = 0x34;
    *(uint8_t*)0x7fff001fecb9 = 0x49;
    *(uint64_t*)0x7fff001fecb8 = v3538;

    // 0x1416ad8da: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3652;

    // 0x1416ad8f1: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3681;

    // 0x1416ad90c: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe0ce636e3ab19e39;

    // 0x1416ad91f: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe0ce636e3ab19e3a;

    // 0x1416ad929: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3744;

    // 0x1416ad92d: mov qword ptr [rax + r8], rcx
    *(uint64_t*)0x7fff001fed40 = v3589;

    // 0x1416ad961: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2861;

    // 0x1416ad988: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x61;
    *(uint8_t*)0x7fff001fedae = 0x7d;
    *(uint8_t*)0x7fff001fedad = 0xdb;
    *(uint8_t*)0x7fff001fedac = 0x90;
    *(uint8_t*)0x7fff001fedab = 0xbe;
    *(uint8_t*)0x7fff001fedaa = 0x75;
    *(uint8_t*)0x7fff001feda9 = 0xde;
    *(uint64_t*)0x7fff001feda8 = v3742;

    // 0x1416ad992: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x83;
    *(uint8_t*)0x7fff001fecc6 = 0x73;
    *(uint8_t*)0x7fff001fecc5 = 0xb4;
    *(uint8_t*)0x7fff001fecc4 = 0xec;
    *(uint8_t*)0x7fff001fecc3 = 0xf8;
    *(uint8_t*)0x7fff001fecc2 = 0xdd;
    *(uint8_t*)0x7fff001fecc1 = 0x4d;
    *(uint64_t*)0x7fff001fecc0 = v3910;

    // 0x1416ad9ad: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x83;
    *(uint8_t*)0x7fff001fecd6 = 0x74;
    *(uint8_t*)0x7fff001fecd5 = 0x34;
    *(uint8_t*)0x7fff001fecd4 = 0xeb;
    *(uint8_t*)0x7fff001fecd3 = 0xf8;
    *(uint8_t*)0x7fff001fecd2 = 0xfd;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v3937;

    // 0x1416ad9d7: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1416ada01: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4032;

    // 0x1416ada1f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf0;
    *(uint64_t*)0x7fff001fecc8 = v4071;

    // 0x1416ada36: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4100;

    // 0x1416ada7d: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1416ada8d: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ada94: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xa765797;

    // 0x1416adaf1: cmp qword ptr [rbp - 0x40], r8
    *(bytes<0>*)<sym> = v4032;

    // 0x1416adafd: cmp r8, r15
    *(bytes<0>*)<sym> = v4407;

    // 0x1416adb16: mov qword ptr [r8 + r12], r13
    *(uint8_t*)0x7fff001fed47 = 0xa6;
    *(uint8_t*)0x7fff001fed46 = 0x72;
    *(uint8_t*)0x7fff001fed45 = 0xd7;
    *(uint8_t*)0x7fff001fed44 = 0x1c;
    *(uint8_t*)0x7fff001fed43 = 0xdb;
    *(uint8_t*)0x7fff001fed42 = 0xfa;
    *(uint8_t*)0x7fff001fed41 = 0xaa;
    *(uint64_t*)0x7fff001fed40 = v4448;

    // 0x1416adb38: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416adb46: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416adb57: mov qword ptr [r8 + r10], rbx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4090;

    // 0x1416adb63: cmp eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xb235ed1;

    // 0x1416adb86: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xad;
    *(uint8_t*)0x7fff001fedb6 = 0xb2;
    *(uint8_t*)0x7fff001fedb5 = 0x35;
    *(uint8_t*)0x7fff001fedb4 = 0xed;
    *(uint8_t*)0x7fff001fedb3 = 0x1a;
    *(uint8_t*)0x7fff001fedb2 = 0x76;
    *(uint8_t*)0x7fff001fedb1 = 0x57;
    *(uint64_t*)0x7fff001fedb0 = v4626;

    // 0x1416adbcc: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4698;

    // 0x1416adc0d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4776;

    // 0x1416adc45: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4833;

    // 0x1416adc79: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x39;
    *(uint8_t*)0x7fff001fecde = 0x60;
    *(uint8_t*)0x7fff001fecdd = 0xc1;
    *(uint8_t*)0x7fff001fecdc = 0x2;
    *(uint8_t*)0x7fff001fecdb = 0x20;
    *(uint8_t*)0x7fff001fecda = 0xf3;
    *(uint8_t*)0x7fff001fecd9 = 0xb1;
    *(uint64_t*)0x7fff001fecd8 = v4891;

    // 0x1416adc97: mov ebx, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x1416adda4: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xa6;
    *(uint8_t*)0x7fff001fecee = 0x72;
    *(uint8_t*)0x7fff001feced = 0xd7;
    *(uint8_t*)0x7fff001fecec = 0x1c;
    *(uint8_t*)0x7fff001feceb = 0xdb;
    *(uint8_t*)0x7fff001fecea = 0xfa;
    *(uint8_t*)0x7fff001fece9 = 0xaa;
    *(uint64_t*)0x7fff001fece8 = v5254;

    // 0x1416addb9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xa6;
    *(uint8_t*)0x7fff001fed0e = 0x72;
    *(uint8_t*)0x7fff001fed0d = 0xd7;
    *(uint8_t*)0x7fff001fed0c = 0x1c;
    *(uint8_t*)0x7fff001fed0b = 0xdb;
    *(uint8_t*)0x7fff001fed0a = 0xfa;
    *(uint8_t*)0x7fff001fed09 = 0xaa;
    *(uint64_t*)0x7fff001fed08 = v5269;

    // 0x1416adddc: movzx r9d, dl
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x1416addf3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xa6;
    *(uint8_t*)0x7fff001fed5e = 0x72;
    *(uint8_t*)0x7fff001fed5d = 0xd7;
    *(uint8_t*)0x7fff001fed5c = 0x1c;
    *(uint8_t*)0x7fff001fed5b = 0xdb;
    *(uint8_t*)0x7fff001fed5a = 0xfa;
    *(uint8_t*)0x7fff001fed59 = 0xaa;
    *(uint64_t*)0x7fff001fed58 = v5353;

    // 0x1416ade98: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t500;
    *(uint8_t*)0x7fff001fedf6 = t501;
    *(uint8_t*)0x7fff001fedf5 = t502;
    *(uint8_t*)0x7fff001fedf4 = t503;
    *(uint8_t*)0x7fff001fedf3 = t504;
    *(uint8_t*)0x7fff001fedf2 = t505;
    *(uint8_t*)0x7fff001fedf1 = t506;
    *(uint64_t*)0x7fff001fedf0 = v5333;

    // 0x1416adf5b: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x7b;
    *(uint8_t*)0x7fff001fecfe = 0xa6;
    *(uint8_t*)0x7fff001fecfd = 0xd9;
    *(uint8_t*)0x7fff001fecfc = 0xca;
    *(uint8_t*)0x7fff001fecfb = 0xa1;
    *(uint8_t*)0x7fff001fecfa = 0xa6;
    *(uint8_t*)0x7fff001fecf9 = 0x10;
    *(uint64_t*)0x7fff001fecf8 = v5740;

    // 0x1416adfd7: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = v1039;
    *(uint8_t*)0x7fff001fed06 = v1037;
    *(uint8_t*)0x7fff001fed05 = v1035;
    *(uint8_t*)0x7fff001fed04 = v1033;
    *(uint8_t*)0x7fff001fed03 = v1031;
    *(uint8_t*)0x7fff001fed02 = v1029;
    *(uint8_t*)0x7fff001fed01 = v1027;
    *(uint64_t*)0x7fff001fed00 = v5892;

    // 0x1416ae105: cmp r9, rcx
    *(bytes<0>*)<sym> = t507;

    // 0x1416ae133: and r9d, esi
    *(bytes<0>*)<sym> = t508;

    // 0x1416ae139: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t509;
    *(uint8_t*)0x7fff001fee06 = t510;
    *(uint8_t*)0x7fff001fee05 = t511;
    *(uint8_t*)0x7fff001fee04 = t512;
    *(uint8_t*)0x7fff001fee03 = t513;
    *(uint8_t*)0x7fff001fee02 = t514;
    *(uint8_t*)0x7fff001fee01 = t515;
    *(uint64_t*)0x7fff001fee00 = v6302;

    // 0x1416ae1c9: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xc4;

    // 0x1416ae1d4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6490;

    // 0x1416ae1ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t516;
    *(uint8_t*)0x7fff001fed1e = t517;
    *(uint8_t*)0x7fff001fed1d = t518;
    *(uint8_t*)0x7fff001fed1c = t519;
    *(uint8_t*)0x7fff001fed1b = t520;
    *(uint8_t*)0x7fff001fed1a = t521;
    *(uint8_t*)0x7fff001fed19 = t522;
    *(uint64_t*)0x7fff001fed18 = v6522;

    // 0x1416ae206: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = v1039;
    *(uint8_t*)0x7fff001fecf6 = v1037;
    *(uint8_t*)0x7fff001fecf5 = v1035;
    *(uint8_t*)0x7fff001fecf4 = v1033;
    *(uint8_t*)0x7fff001fecf3 = v1031;
    *(uint8_t*)0x7fff001fecf2 = v1029;
    *(uint8_t*)0x7fff001fecf1 = v1027;
    *(uint64_t*)0x7fff001fecf0 = v5915;

    // 0x1416ae241: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t523;
    *(uint8_t*)0x7fff001fed26 = t524;
    *(uint8_t*)0x7fff001fed25 = t525;
    *(uint8_t*)0x7fff001fed24 = t526;
    *(uint8_t*)0x7fff001fed23 = t527;
    *(uint8_t*)0x7fff001fed22 = t528;
    *(uint8_t*)0x7fff001fed21 = t529;
    *(uint64_t*)0x7fff001fed20 = v6629;

    // 0x1416ae27a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6693;

    // 0x1416ae366: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6975;

    // 0x1416ae3b2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2ca1f4d3616d7759;

    // 0x1416ae4eb: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7134;

    // 0x1416ae515: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7485;

    // 0x1416ae55f: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7527;

    // 0x1416ae566: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t530;
    *(uint8_t*)0x7fff001fedf6 = t531;
    *(uint8_t*)0x7fff001fedf5 = t532;
    *(uint8_t*)0x7fff001fedf4 = t533;
    *(uint8_t*)0x7fff001fedf3 = t534;
    *(uint8_t*)0x7fff001fedf2 = t535;
    *(uint8_t*)0x7fff001fedf1 = t536;
    *(uint64_t*)0x7fff001fedf0 = v7606;

    // 0x1416ae589: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t537;
    *(uint8_t*)0x7fff001fed96 = t538;
    *(uint8_t*)0x7fff001fed95 = t539;
    *(uint8_t*)0x7fff001fed94 = t540;
    *(uint8_t*)0x7fff001fed93 = t541;
    *(uint8_t*)0x7fff001fed92 = t542;
    *(uint8_t*)0x7fff001fed91 = t543;
    *(uint64_t*)0x7fff001fed90 = v7629;

    // 0x1416ae5b1: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7660;

    // 0x1416ae615: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t544;
    *(uint8_t*)0x7fff001fed2e = t545;
    *(uint8_t*)0x7fff001fed2d = t546;
    *(uint8_t*)0x7fff001fed2c = t547;
    *(uint8_t*)0x7fff001fed2b = t548;
    *(uint8_t*)0x7fff001fed2a = t549;
    *(uint8_t*)0x7fff001fed29 = t550;
    *(uint64_t*)0x7fff001fed28 = v7906;

    // 0x1416ae629: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xa9;
    *(uint8_t*)0x7fff001fed3e = 0x3d;
    *(uint8_t*)0x7fff001fed3d = 0xe;
    *(uint8_t*)0x7fff001fed3c = 0xd1;
    *(uint8_t*)0x7fff001fed3b = 0x6c;
    *(uint8_t*)0x7fff001fed3a = 0x1a;
    *(uint8_t*)0x7fff001fed39 = 0x90;
    *(uint64_t*)0x7fff001fed38 = v7927;

    // 0x1416ae66d: mov edi, r12d
    *(bytes<0>*)<sym> = t551;

    // 0x1416ae670: and edi, r13d
    *(bytes<0>*)<sym> = t552;

    // 0x1416ae673: mov ecx, r12d
    *(bytes<0>*)<sym> = t551;

    // 0x1416ae676: and ecx, 0x1f1604
    *(bytes<0>*)<sym> = t553;

    // 0x1416ae67c: add ecx, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x1416ae67e: lea r10d, [r12 + 0x3f1604]
    *(bytes<0>*)<sym> = t555;

    // 0x1416ae686: and r10d, r13d
    *(bytes<0>*)<sym> = t556;

    // 0x1416ae689: neg ecx
    *(bytes<0>*)<sym> = t557;

    // 0x1416ae68b: lea eax, [r12 + rcx]
    *(bytes<0>*)<sym> = t558;

    // 0x1416ae68f: add eax, 0x3f1604
    *(bytes<0>*)<sym> = t559;

    // 0x1416ae694: and eax, r13d
    *(bytes<0>*)<sym> = t560;

    // 0x1416ae69e: mov r9d, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1416ae6a1: and r9d, r13d
    *(bytes<0>*)<sym> = t562;

    // 0x1416ae6ab: and ebx, 0xde5db
    *(bytes<0>*)<sym> = t563;

    // 0x1416ae6b4: cmp eax, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x1416ae6bb: cmp r10d, edi
    *(bytes<0>*)<sym> = t565;

    // 0x1416ae6be: adc ecx, 0x6f2ed
    *(bytes<0>*)<sym> = t566;

    // 0x1416ae6c6: sub edi, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x1416ae6c8: sub edi, r14d
    *(bytes<0>*)<sym> = t568;

    // 0x1416ae6d5: and r15d, r13d
    *(bytes<0>*)<sym> = t569;

    // 0x1416ae6e3: and r12d, 0x92860
    *(bytes<0>*)<sym> = t570;

    // 0x1416ae6ea: and ecx, r13d
    *(bytes<0>*)<sym> = t571;

    // 0x1416ae6f0: add ebx, r14d
    *(bytes<0>*)<sym> = t572;

    // 0x1416ae6f7: and r13d, r14d
    *(bytes<0>*)<sym> = t573;

    // 0x1416ae6fc: cmp r15d, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x1416ae702: or ebx, r13d
    *(bytes<0>*)<sym> = t575;

    // 0x1416ae705: or ebx, r12d
    *(bytes<0>*)<sym> = t576;

    // 0x1416ae708: cmp ecx, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x1416ae70b: adc r10d, 0
    *(bytes<0>*)<sym> = t578;

    // 0x1416ae70f: sub r10d, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x1416ae712: add r10d, 0x49430
    *(bytes<0>*)<sym> = t580;

    // 0x1416ae72d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t581;
    *(uint8_t*)0x7fff001fed16 = t582;
    *(uint8_t*)0x7fff001fed15 = t583;
    *(uint8_t*)0x7fff001fed14 = t584;
    *(uint8_t*)0x7fff001fed13 = t585;
    *(uint8_t*)0x7fff001fed12 = t586;
    *(uint8_t*)0x7fff001fed11 = t587;
    *(uint64_t*)0x7fff001fed10 = v8327;

    // 0x1416ae74b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8351;

    // 0x1416ae7b5: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t588;
    *(uint8_t*)0x7fff001fed36 = t589;
    *(uint8_t*)0x7fff001fed35 = t590;
    *(uint8_t*)0x7fff001fed34 = t591;
    *(uint8_t*)0x7fff001fed33 = t592;
    *(uint8_t*)0x7fff001fed32 = t593;
    *(uint8_t*)0x7fff001fed31 = t594;
    *(uint64_t*)0x7fff001fed30 = v8534;

    // 0x1416ae7fd: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8631;

    // 0x1416ae804: movzx ecx, cl
    *(bytes<0>*)<sym> = t595;
    *(bytes<0>*)<sym> = t596;

    // 0x1416ae829: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8691;

    // 0x1416ae830: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t597;
    *(uint8_t*)0x7fff001fed7e = t598;
    *(uint8_t*)0x7fff001fed7d = t599;
    *(uint8_t*)0x7fff001fed7c = t600;
    *(uint8_t*)0x7fff001fed7b = t601;
    *(uint8_t*)0x7fff001fed7a = t602;
    *(uint8_t*)0x7fff001fed79 = t603;
    *(uint64_t*)0x7fff001fed78 = v8715;

    // 0x1416ae83e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t604;
    *(uint8_t*)0x7fff001fedd6 = t605;
    *(uint8_t*)0x7fff001fedd5 = t606;
    *(uint8_t*)0x7fff001fedd4 = t607;
    *(uint8_t*)0x7fff001fedd3 = t608;
    *(uint8_t*)0x7fff001fedd2 = t609;
    *(uint8_t*)0x7fff001fedd1 = t610;
    *(uint64_t*)0x7fff001fedd0 = v8736;

    // 0x1416ae853: or eax, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x1416ae855: lea edi, [r12 + rcx]
    *(bytes<0>*)<sym> = t612;

    // 0x1416ae85e: sub edi, eax
    *(bytes<0>*)<sym> = t613;

    // 0x1416ae878: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t614;
    *(uint8_t*)0x7fff001fed6e = t615;
    *(uint8_t*)0x7fff001fed6d = t616;
    *(uint8_t*)0x7fff001fed6c = t617;
    *(uint8_t*)0x7fff001fed6b = t618;
    *(uint8_t*)0x7fff001fed6a = t619;
    *(uint8_t*)0x7fff001fed69 = t620;
    *(uint64_t*)0x7fff001fed68 = v8801;

    // 0x1416ae891: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t621;
    *(uint8_t*)0x7fff001fedfe = t622;
    *(uint8_t*)0x7fff001fedfd = t623;
    *(uint8_t*)0x7fff001fedfc = t624;
    *(uint8_t*)0x7fff001fedfb = t625;
    *(uint8_t*)0x7fff001fedfa = t626;
    *(uint8_t*)0x7fff001fedf9 = t627;
    *(uint64_t*)0x7fff001fedf8 = v8830;

    // 0x1416ae895: mov ecx, r9d
    *(bytes<0>*)<sym> = t628;

    // 0x1416ae89d: and ecx, eax
    *(bytes<0>*)<sym> = t629;

    // 0x1416ae89f: and edx, eax
    *(bytes<0>*)<sym> = t630;

    // 0x1416ae8a1: and edi, eax
    *(bytes<0>*)<sym> = t631;

    // 0x1416ae8b7: mov r11d, eax
    *(bytes<0>*)<sym> = t632;

    // 0x1416ae8ba: and r11d, r8d
    *(bytes<0>*)<sym> = t633;

    // 0x1416ae8bd: lea esi, [rbx + rax]
    *(bytes<0>*)<sym> = t634;

    // 0x1416ae8c0: or eax, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x1416ae8c5: cmp ecx, edx
    *(bytes<0>*)<sym> = t636;

    // 0x1416ae8cd: cmp edi, edx
    *(bytes<0>*)<sym> = t637;

    // 0x1416ae8d2: add esi, r10d
    *(bytes<0>*)<sym> = t638;

    // 0x1416ae8d7: and edx, r8d
    *(bytes<0>*)<sym> = t639;

    // 0x1416ae8da: sub esi, eax
    *(bytes<0>*)<sym> = t640;

    // 0x1416ae8dc: sub esi, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x1416ae8de: and r8d, esi
    *(bytes<0>*)<sym> = t642;

    // 0x1416ae8fc: cmp r11d, edx
    *(bytes<0>*)<sym> = t643;

    // 0x1416ae903: add ebx, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x1416ae906: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = t645;

    // 0x1416ae915: cmp r8d, edx
    *(bytes<0>*)<sym> = t646;

    // 0x1416ae91b: add eax, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x1416ae91d: neg eax
    *(bytes<0>*)<sym> = t648;

    // 0x1416ae91f: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t649;

    // 0x1416ae944: movzx eax, r14b
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x1416ae97d: cmp esi, eax
    *(bytes<0>*)<sym> = 0xfffaaae2;

    // 0x1416ae98b: cmp edx, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1416ae9a8: mov qword ptr [rdx + rsi], r8
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v9280;

    // 0x1416ae9d7: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x1c7370;

    // 0x1416ae9f1: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xffdc7370;

    // 0x1416ae9fa: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aea08: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t652;
    *(uint8_t*)0x7fff001fee46 = t653;
    *(uint8_t*)0x7fff001fee45 = t654;
    *(uint8_t*)0x7fff001fee44 = t655;
    *(uint8_t*)0x7fff001fee43 = t656;
    *(uint8_t*)0x7fff001fee42 = t657;
    *(uint8_t*)0x7fff001fee41 = t658;
    *(uint64_t*)0x7fff001fee40 = v9426;

    // 0x1416aea12: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t659;
    *(uint8_t*)0x7fff001fee4e = t660;
    *(uint8_t*)0x7fff001fee4d = t661;
    *(uint8_t*)0x7fff001fee4c = t662;
    *(uint8_t*)0x7fff001fee4b = t663;
    *(uint8_t*)0x7fff001fee4a = t664;
    *(uint8_t*)0x7fff001fee49 = t665;
    *(uint64_t*)0x7fff001fee48 = v9439;

    // 0x1416aea1d: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t666;
    *(uint8_t*)0x7fff001fee76 = t667;
    *(uint8_t*)0x7fff001fee75 = t668;
    *(uint8_t*)0x7fff001fee74 = t669;
    *(uint8_t*)0x7fff001fee73 = t670;
    *(uint8_t*)0x7fff001fee72 = t671;
    *(uint8_t*)0x7fff001fee71 = t672;
    *(uint64_t*)0x7fff001fee70 = v9452;

    // 0x1416aea21: mov qword ptr [rsi + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t673;
    *(uint8_t*)0x7fff001fee8e = t674;
    *(uint8_t*)0x7fff001fee8d = t675;
    *(uint8_t*)0x7fff001fee8c = t676;
    *(uint8_t*)0x7fff001fee8b = t677;
    *(uint8_t*)0x7fff001fee8a = t678;
    *(uint8_t*)0x7fff001fee89 = t679;
    *(uint64_t*)0x7fff001fee88 = v8671;

    // 0x1416aea2c: mov qword ptr [rsi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t680;
    *(uint8_t*)0x7fff001fee96 = t681;
    *(uint8_t*)0x7fff001fee95 = t682;
    *(uint8_t*)0x7fff001fee94 = t683;
    *(uint8_t*)0x7fff001fee93 = t684;
    *(uint8_t*)0x7fff001fee92 = t685;
    *(uint8_t*)0x7fff001fee91 = t686;
    *(uint64_t*)0x7fff001fee90 = v9476;

    // 0x1416aeac7: or ebx, r10d
    *(bytes<0>*)<sym> = t687;

    // 0x1416aeaca: cmp rsi, r9
    *(bytes<0>*)<sym> = t688;

    // 0x1416aeacd: adc r14d, r10d
    *(bytes<0>*)<sym> = t689;

    // 0x1416aead3: cmp rsi, rdx
    *(bytes<0>*)<sym> = t690;

    // 0x1416aead6: sbb r14d, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x1416aeae7: mov qword ptr [rsi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t692;
    *(uint8_t*)0x7fff001feece = t693;
    *(uint8_t*)0x7fff001feecd = t694;
    *(uint8_t*)0x7fff001feecc = t695;
    *(uint8_t*)0x7fff001feecb = t696;
    *(uint8_t*)0x7fff001feeca = t697;
    *(uint8_t*)0x7fff001feec9 = t698;
    *(uint64_t*)0x7fff001feec8 = v9738;

    // 0x1416aeb24: mov qword ptr [rsi + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t699;
    *(uint8_t*)0x7fff001fef2e = t700;
    *(uint8_t*)0x7fff001fef2d = t701;
    *(uint8_t*)0x7fff001fef2c = t702;
    *(uint8_t*)0x7fff001fef2b = t703;
    *(uint8_t*)0x7fff001fef2a = t704;
    *(uint8_t*)0x7fff001fef29 = t705;
    *(uint64_t*)0x7fff001fef28 = v9862;

    // 0x1416aeb57: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x2f;
    *(uint8_t*)0x7fff001fedde = 0xda;
    *(uint8_t*)0x7fff001feddd = 0xe3;
    *(uint8_t*)0x7fff001feddc = 0xb0;
    *(uint8_t*)0x7fff001feddb = 0x14;
    *(uint8_t*)0x7fff001fedda = 0x4b;
    *(uint8_t*)0x7fff001fedd9 = 0x9e;
    *(uint64_t*)0x7fff001fedd8 = v9905;

    // 0x1416aeb89: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t706;
    *(uint8_t*)0x7fff001fedd6 = t707;
    *(uint8_t*)0x7fff001fedd5 = t708;
    *(uint8_t*)0x7fff001fedd4 = t709;
    *(uint8_t*)0x7fff001fedd3 = t710;
    *(uint8_t*)0x7fff001fedd2 = t711;
    *(uint8_t*)0x7fff001fedd1 = t712;
    *(uint64_t*)0x7fff001fedd0 = v9945;

    // 0x1416aec81: mov qword ptr [rcx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t713;
    *(uint8_t*)0x7fff001fef36 = t714;
    *(uint8_t*)0x7fff001fef35 = t715;
    *(uint8_t*)0x7fff001fef34 = t716;
    *(uint8_t*)0x7fff001fef33 = t717;
    *(uint8_t*)0x7fff001fef32 = t718;
    *(uint8_t*)0x7fff001fef31 = t719;
    *(uint64_t*)0x7fff001fef30 = v10244;

    // 0x1416aecc7: mov qword ptr [rcx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t720;
    *(uint8_t*)0x7fff001fef46 = t721;
    *(uint8_t*)0x7fff001fef45 = t722;
    *(uint8_t*)0x7fff001fef44 = t723;
    *(uint8_t*)0x7fff001fef43 = t724;
    *(uint8_t*)0x7fff001fef42 = t725;
    *(uint8_t*)0x7fff001fef41 = t726;
    *(uint64_t*)0x7fff001fef40 = v10327;

    // 0x1416aecea: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t727;
    *(uint8_t*)0x7fff001fef66 = t728;
    *(uint8_t*)0x7fff001fef65 = t729;
    *(uint8_t*)0x7fff001fef64 = t730;
    *(uint8_t*)0x7fff001fef63 = t731;
    *(uint8_t*)0x7fff001fef62 = t732;
    *(uint8_t*)0x7fff001fef61 = t733;
    *(uint64_t*)0x7fff001fef60 = v10360;

    // 0x1416aed0d: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t734;
    *(uint8_t*)0x7fff001fef96 = t735;
    *(uint8_t*)0x7fff001fef95 = t736;
    *(uint8_t*)0x7fff001fef94 = t737;
    *(uint8_t*)0x7fff001fef93 = t738;
    *(uint8_t*)0x7fff001fef92 = t739;
    *(uint8_t*)0x7fff001fef91 = t740;
    *(uint64_t*)0x7fff001fef90 = v10397;

    // 0x1416aed53: mov qword ptr [r15 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t741;
    *(uint8_t*)0x7fff001fef9e = t742;
    *(uint8_t*)0x7fff001fef9d = t743;
    *(uint8_t*)0x7fff001fef9c = t744;
    *(uint8_t*)0x7fff001fef9b = t745;
    *(uint8_t*)0x7fff001fef9a = t746;
    *(uint8_t*)0x7fff001fef99 = t747;
    *(uint64_t*)0x7fff001fef98 = v10461;

    // 0x1416aedc9: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t748;
    *(uint8_t*)0x7fff001fefb6 = t749;
    *(uint8_t*)0x7fff001fefb5 = t750;
    *(uint8_t*)0x7fff001fefb4 = t751;
    *(uint8_t*)0x7fff001fefb3 = t752;
    *(uint8_t*)0x7fff001fefb2 = t753;
    *(uint8_t*)0x7fff001fefb1 = t754;
    *(uint64_t*)0x7fff001fefb0 = v10641;

    // 0x1416aede1: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xe5;
    *(uint8_t*)0x7fff001fefde = 0xde;
    *(uint8_t*)0x7fff001fefdd = 0xc6;
    *(uint8_t*)0x7fff001fefdc = 0x19;
    *(uint8_t*)0x7fff001fefdb = 0x65;
    *(uint8_t*)0x7fff001fefda = 0x8b;
    *(uint8_t*)0x7fff001fefd9 = 0xb;
    *(uint64_t*)0x7fff001fefd8 = v10662;

    // 0x14049af64: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x14049af69;

    // 0x14049af71: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x14049af75;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t755;
    *(uint8_t*)0x7fff001ff030 = t755;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t756;
    *(uint8_t*)0x7fff001ff030 = t756;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t757;
    *(uint8_t*)0x7fff001ff030 = t757;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t758;
    *(uint8_t*)0x7fff001ff030 = t758;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t759;
    *(uint8_t*)0x7fff001ff030 = t759;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t760;
    *(uint8_t*)0x7fff001ff030 = t760;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t761;
    *(uint8_t*)0x7fff001ff030 = t761;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t762;
    *(uint8_t*)0x7fff001ff030 = t762;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t763;
    *(uint8_t*)0x7fff001ff030 = t763;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t764;
    *(uint8_t*)0x7fff001ff030 = t764;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t765;
    *(uint8_t*)0x7fff001ff030 = t765;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t766;
    *(uint8_t*)0x7fff001ff030 = t766;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t767;
    *(uint8_t*)0x7fff001ff030 = t767;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t768;
    *(uint8_t*)0x7fff001ff030 = t768;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t769;
    *(uint8_t*)0x7fff001ff030 = t769;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t770;
    *(uint8_t*)0x7fff001ff030 = t770;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t771;
    *(uint8_t*)0x7fff001ff030 = t771;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t772;
    *(uint8_t*)0x7fff001ff030 = t772;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t773;
    *(uint8_t*)0x7fff001ff030 = t773;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t774;
    *(uint8_t*)0x7fff001ff030 = t774;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t775;
    *(uint8_t*)0x7fff001ff030 = t775;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t776;
    *(uint8_t*)0x7fff001ff030 = t776;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t777;
    *(uint8_t*)0x7fff001ff030 = t777;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t778;
    *(uint8_t*)0x7fff001ff030 = t778;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t779;
    *(uint8_t*)0x7fff001ff030 = t779;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t780;
    *(uint8_t*)0x7fff001ff030 = t780;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t781;
    *(uint8_t*)0x7fff001ff030 = t781;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t782;
    *(uint8_t*)0x7fff001ff030 = t782;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t783;
    *(uint8_t*)0x7fff001ff030 = t783;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t784;
    *(uint8_t*)0x7fff001ff030 = t784;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t785;
    *(uint8_t*)0x7fff001ff030 = t785;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t786;
    *(uint8_t*)0x7fff001ff030 = t786;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t787;
    *(uint8_t*)0x7fff001ff030 = t787;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t788;
    *(uint8_t*)0x7fff001ff030 = t788;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t789;
    *(uint8_t*)0x7fff001ff030 = t789;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t790;
    *(uint8_t*)0x7fff001ff030 = t790;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t791;
    *(uint8_t*)0x7fff001ff030 = t791;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t792;
    *(uint8_t*)0x7fff001ff030 = t792;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t793;
    *(uint8_t*)0x7fff001ff030 = t793;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t794;
    *(uint8_t*)0x7fff001ff030 = t794;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff030 = t795;
    *(uint8_t*)0x7fff001ff030 = t795;
```
