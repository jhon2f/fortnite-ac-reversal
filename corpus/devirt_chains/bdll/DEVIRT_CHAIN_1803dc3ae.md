# Devirtualized pseudocode — chain bdll_1803dc3ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dc3ae` |
| seed | `0x134a1ae72c973d9` |
| insns_emulated | `4000` |
| expected_insns | `1328` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2c4cf186f74db5ac` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1292 |
| raw mem_writes | 6587 |
| stmts after lifting | 2859 |
| constant-only writes before fold | 1492 |
| constant-only writes after fold  | 1492 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 852 |
| CSE duplicate RHS avoided | 97 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xcc8ce18aae32d504
   rcx = 0x0
   rdx = 0x0
   r12 = 0x92051a93c353636b
   r13 = 0x1f975
   rsp = 0x7fff001fef98
   rip = 0x2c4cf186f74db5ae
```

## CSE common sub-expressions

```
    t1 = (v3464 >> 0x24)
    t2 = (0xc + v3462)
    t3 = (v3473 & v3475)
    t4 = zext<?>(v3492)
    t5 = (v3493 << 0x24)
    t6 = (v3514 | v3477)
    t7 = (v3528 - v3521)
    t8 = (v3659 - v3521)
    t9 = (v4881 - v4883)
   t10 = (v4885 + v4874)
   t11 = (v4901 + v4893)
   t12 = (v4933 - v4931)
   t13 = (v4935 - v4913)
   t14 = (v4951 + v4943)
   t15 = (v4978 >> 0x3a)
   t16 = (v5004 >> 0x1d)
   t17 = zext<?>(v5043)
   t18 = zext<?>(v5067)
   t19 = concat(0x0, (((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v5108)
   t21 = zext<?>(v5137)
   t22 = zext<?>(v5145)
   t23 = zext<?>(v5154)
   t24 = zext<?>(v5172)
   t25 = zext<?>(v5181)
   t26 = concat(0x1fffff, (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0))
   t27 = concat(extract<63:8>(v5109), ((v5221 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, ((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)))
   t29 = concat(0x0, (((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)))
   t30 = concat(0x0, ((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)))
   t31 = zext<?>(v5288)
   t32 = concat(extract<63:8>(v5289), (((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)))
   t33 = (v5310 * v5006)
   t34 = (v5333 >> 0x3a)
   t35 = concat(extract<63:8>(v5289), ((((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)) & 0x20))
   t36 = concat(extract<63:8>(v5289), (((((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)) & 0x20) >> 0x5))
   t37 = (v5377 >> 0x1d)
   t38 = zext<?>(v5386)
   t39 = zext<?>(v5404)
   t40 = zext<?>(v5412)
   t41 = zext<?>(v5415)
   t42 = zext<?>(v5423)
   t43 = zext<?>(v5432)
   t44 = zext<?>(v5487)
   t45 = zext<?>(v5501)
   t46 = (v5127 << 0x1d)
   t47 = (v5068 | v5537)
   t48 = zext<?>(v5552)
   t49 = (v5553 << 0x3a)
   t50 = (v5544 & v5562)
   t51 = (v5564 | v5555)
   t52 = (v5580 ^ v5578)
   t53 = (v5582 * v5578)
   t54 = (v5593 >> 0x3c)
   t55 = (v5602 >> 0x20)
   t56 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
   t57 = (v5611 ^ v5589)
   t58 = (v5618 * v5578)
   t59 = (v5631 ^ v5629)
   t60 = (v5633 * v5629)
   t61 = (v5644 >> 0x3c)
   t62 = (v5653 >> 0x20)
   t63 = (v5655 >> (zext<64>(extract<7:0>(v5646)) & 0x3f))
   t64 = (v5662 ^ v5640)
   t65 = (v5669 * v5629)
   t66 = (v5676 ^ v5625)
   t67 = (v5689 ^ v5687)
   t68 = (v5691 * v5687)
   t69 = (v5702 >> 0x3c)
   t70 = (v5711 >> 0x20)
   t71 = (v5713 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
   t72 = (v5727 ^ v5680)
   t73 = (v5720 ^ v5698)
   t74 = (v5736 * v5687)
   t75 = (v5743 ^ v5625)
   t76 = (v5571 ^ v5754)
   t77 = (v5756 * v5754)
   t78 = (v5767 >> 0x3c)
   t79 = (v5776 >> 0x20)
   t80 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
   t81 = (v5792 ^ v5747)
   t82 = (v5794 | v5729)
   t83 = (v5785 ^ v5763)
   t84 = (v5808 * v5754)
   t85 = (v5815 ^ v5625)
   t86 = (v5826 ^ v5819)
   t87 = concat(0x0, (((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5860)
   t89 = concat(extract<63:8>(v5870), (extract<7:0>((v5842 + v5350)) & 0x20))
   t90 = concat(extract<63:8>(v5870), ((extract<7:0>((v5842 + v5350)) & 0x20) >> 0x5))
   t91 = zext<?>(v5886)
   t92 = concat(extract<63:8>(v5887), (((extract<7:0>((v5842 + v5350)) & 0x20) >> 0x5) & (((((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)) & 0x20) >> 0x5)))
   t93 = concat(extract<63:8>(v5887), ((((extract<7:0>((v5842 + v5350)) & 0x20) >> 0x5) & (((((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)) & 0x20) >> 0x5)) ^ (((((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)) & 0x20) >> 0x5)))
   t94 = (v5828 | v5801)
   t95 = concat(extract<63:8>(v5801), ((v5908 == 0) ? 0x1 : 0x0))
   t96 = (v5006 - v5912)
   t97 = (v5914 + v4913)
   t98 = (v5930 + v5922)
   t99 = concat(extract<63:8>(v5887), ~(((((extract<7:0>((v5842 + v5350)) & 0x20) >> 0x5) & (((((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)) & 0x20) >> 0x5)) ^ (((((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)) & 0x20) >> 0x5))))
  t100 = concat(extract<63:8>(v5801), (((v5908 == 0) ? 0x1 : 0x0) & ~(((((extract<7:0>((v5842 + v5350)) & 0x20) >> 0x5) & (((((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)) & 0x20) >> 0x5)) ^ (((((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)) & 0x20) >> 0x5)))))
  t101 = concat(extract<63:8>(v5870), (((extract<7:0>((v5842 + v5350)) & 0x20) >> 0x5) & (((v5908 == 0) ? 0x1 : 0x0) & ~(((((extract<7:0>((v5842 + v5350)) & 0x20) >> 0x5) & (((((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)) & 0x20) >> 0x5)) ^ (((((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996)) + zext<?>(v5282)) & 0x20) >> 0x5))))))
  t102 = zext<?>(v6006)
  t103 = (v6009 * v6007)
  t104 = (v5932 + v6011)
  t105 = concat(extract<63:8>(v6672), (v6005 & 0x1))
  t106 = zext<?>(v6695)
  t107 = (v6696 | v6681)
  t108 = (v6655 * v6709)
  t109 = (v7027 - v6727)
  t110 = (v7043 + v7035)
  t111 = (v7053 + v6727)
  t112 = (v7069 + v7061)
  t113 = (v7165 - v7163)
  t114 = (v7226 & v7222)
  t115 = (v7228 + v7228)
  t116 = (v7222 + v7224)
  t117 = (v7243 - v7235)
  t118 = (v7261 & v7263)
  t119 = (v7251 & v7263)
  t120 = (v7253 & v7263)
  t121 = (v7297 | v7184)
  t122 = (v7288 | v7299)
  t123 = (v7335 * v7317)
  t124 = (v7337 + v7163)
  t125 = (v7360 >> 0x24)
  t126 = (v7369 >> 0x23)
  t127 = zext<?>(v7378)
  t128 = concat(0x0, (((~(v7395) & ~(v7399)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v7403)
  t130 = zext<?>(v7423)
  t131 = zext<?>(v7432)
  t132 = zext<?>(v7441)
  t133 = (v7442 << 0x24)
  t134 = (v7279 - v7224)
  t135 = (v7457 + v7450)
  t136 = zext<?>(v7721)
  t137 = -(v7758)
  t138 = zext<?>(v7799)
  t139 = (v7800 - v7758)
  t140 = (v7758 + v7776)
  t141 = (v7807 - v7776)
  t142 = (v7823 * v7295)
  t143 = (v7815 + v7839)
  t144 = (v7831 + v7839)
  t145 = -(v7851)
  t146 = (v7881 - v7883)
  t147 = (v7903 - v7883)
  t148 = -(v7913)
  t149 = (v7948 ^ v3008)
  t150 = (v7987 + v8009)
  t151 = (v8024 * v6709)
  t152 = (v8001 + v8040)
  t153 = -(v8040)
  t154 = (v8091 * v8093)
  t155 = (v8101 * v8099)
  t156 = (v8083 + v8103)
  t157 = zext<?>(v8119)
  t158 = zext<?>(v8139)
  t159 = zext<?>(v8148)
  t160 = (v8140 << 0x1d)
  t161 = (v8120 | v8156)
  t162 = concat(0x0, (((((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0) + v5360) + zext<?>(v8172)))
  t163 = zext<?>(v8239)
  t164 = (v8240 << 0x3a)
  t165 = (v8163 & v8249)
  t166 = (v8251 + v8242)
  t167 = (v8266 << 0x1d)
  t168 = (v8275 | v8268)
  t169 = (v8277 & v8249)
  t170 = zext<?>(v8291)
  t171 = (v8292 << 0x3a)
  t172 = (v8284 + v8294)
  t173 = (v8258 + v8309)
  t174 = (v8301 + v8309)
  t175 = (v8325 - v8335)
  t176 = (v8095 + v8339)
  t177 = (v8363 * v8093)
  t178 = (v8370 - v8339)
  t179 = (v8347 * v6696)
  t180 = (v8355 + v8382)
  t181 = (v8374 - v8382)
  t182 = (v8427 - v8425)
  t183 = (v7901 - v8425)
  t184 = (v8542 - v8544)
  t185 = -(v8586)
  t186 = (v8544 >> 0x9)
  t187 = (v8611 - v3008)
  t188 = (v8644 * v8540)
  t189 = (v8658 + v8600)
  t190 = (v8600 - v8586)
  t191 = (v8684 - v8607)
  t192 = (v8607 + v8586)
  t193 = (v8692 * v8716)
  t194 = (v8700 + v8718)
  t195 = (v8708 + v8718)
  t196 = -(v8722)
  t197 = (v8806 | v8716)
  t198 = (v8822 * v8789)
  t199 = (v8837 + v8833)
  t200 = (v8866 * v8540)
  t201 = (v8676 - v8889)
  t202 = (v8893 * v8716)
  t203 = (v8540 * v8642)
  t204 = -(v8889)
  t205 = (v8909 + v8905)
  t206 = (v8889 + v8881)
  t207 = (v8917 - v8901)
  t208 = (v8925 + v8901)
  t209 = zext<?>(v8972)
  t210 = (v8975 - v8973)
  t211 = (v8977 * v7317)
  t212 = (v8985 + v8973)
  t213 = (v8009 - v9010)
  t214 = (v9022 * v9030)
  t215 = (v9010 + v9036)
  t216 = -(v9036)
  t217 = (v9216 * v9030)
  t218 = (v9208 + v9232)
  t219 = (v9224 - v9232)
  t220 = zext<?>(v9405)
  t221 = zext<?>(v9413)
  t222 = zext<?>(v9421)
  t223 = (v9298 * v9422)
  t224 = (v9422 * v9290)
  t225 = extract<127:64>((zext<?>(v9422) * 0x848d150de2340696))
  t226 = (v9434 + v9429)
  t227 = (v9433 + v4675)
  t228 = (v9438 + zext<?>(v9448))
  t229 = (v9597 * v9236)
  t230 = -(v9605)
  t231 = (v9617 + v9609)
  t232 = (v9639 + v9605)
  t233 = (v9663 + v9655)
  t234 = (v9665 + v7105)
  t235 = zext<?>(v9765)
  t236 = (v9884 * v9882)
  t237 = (v9890 >> 0x20)
  t238 = (v9899 >> 0x3c)
  t239 = zext<?>(v9910)
  t240 = (v9908 >> (zext<64>(extract<7:0>(v9901)) & 0x3f))
  t241 = (v9913 ^ v9886)
  t242 = (v9920 * v9882)
  t243 = (v9927 ^ v9880)
  t244 = (v9878 << 0x9)
  t245 = (v9938 | v9713)
  t246 = zext<?>(v9953)
  t247 = (v9892 >> (zext<64>(extract<7:0>(v9901)) & 0x3f))
  t248 = (v9886 ^ v9956)
  t249 = (v9963 * v9882)
  t250 = (v9970 ^ v9880)
  t251 = (v9981 * v9931)
  t252 = -(v9983)
  t253 = (v9999 * v9931)
  t254 = -(v10001)
  t255 = (v10017 * v9931)
  t256 = -(v10019)
  t257 = (v10035 * v9931)
  t258 = -(v10037)
  t259 = (v10053 * v9974)
  t260 = (v10059 ^ v9880)
  t261 = (v10061 ^ v10055)
  t262 = (v10075 * v9931)
  t263 = (v10081 - v10077)
  t264 = extract<63:56>(v2059)
  t265 = extract<55:48>(v2059)
  t266 = extract<47:40>(v2059)
  t267 = extract<39:32>(v2059)
  t268 = extract<31:24>(v2059)
  t269 = extract<23:16>(v2059)
  t270 = extract<15:8>(v2059)
  t271 = extract<63:56>(v2050)
  t272 = extract<55:48>(v2050)
  t273 = extract<47:40>(v2050)
  t274 = extract<39:32>(v2050)
  t275 = extract<31:24>(v2050)
  t276 = extract<23:16>(v2050)
  t277 = extract<15:8>(v2050)
  t278 = extract<63:56>(v2056)
  t279 = extract<55:48>(v2056)
  t280 = extract<47:40>(v2056)
  t281 = extract<39:32>(v2056)
  t282 = extract<31:24>(v2056)
  t283 = extract<23:16>(v2056)
  t284 = extract<15:8>(v2056)
  t285 = extract<63:56>(v2048)
  t286 = extract<55:48>(v2048)
  t287 = extract<47:40>(v2048)
  t288 = extract<39:32>(v2048)
  t289 = extract<31:24>(v2048)
  t290 = extract<23:16>(v2048)
  t291 = extract<15:8>(v2048)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<63:56>(v2055)
  t300 = extract<55:48>(v2055)
  t301 = extract<47:40>(v2055)
  t302 = extract<39:32>(v2055)
  t303 = extract<31:24>(v2055)
  t304 = extract<23:16>(v2055)
  t305 = extract<15:8>(v2055)
  t306 = extract<63:56>(v2054)
  t307 = extract<55:48>(v2054)
  t308 = extract<47:40>(v2054)
  t309 = extract<39:32>(v2054)
  t310 = extract<31:24>(v2054)
  t311 = extract<23:16>(v2054)
  t312 = extract<15:8>(v2054)
  t313 = extract<63:56>(v2051)
  t314 = extract<55:48>(v2051)
  t315 = extract<47:40>(v2051)
  t316 = extract<39:32>(v2051)
  t317 = extract<31:24>(v2051)
  t318 = extract<23:16>(v2051)
  t319 = extract<15:8>(v2051)
  t320 = extract<63:56>(v2247)
  t321 = extract<55:48>(v2247)
  t322 = extract<47:40>(v2247)
  t323 = extract<39:32>(v2247)
  t324 = extract<31:24>(v2247)
  t325 = extract<23:16>(v2247)
  t326 = extract<15:8>(v2247)
  t327 = extract<63:56>(v2058)
  t328 = extract<55:48>(v2058)
  t329 = extract<47:40>(v2058)
  t330 = extract<39:32>(v2058)
  t331 = extract<31:24>(v2058)
  t332 = extract<23:16>(v2058)
  t333 = extract<15:8>(v2058)
  t334 = extract<63:56>(v2053)
  t335 = extract<55:48>(v2053)
  t336 = extract<47:40>(v2053)
  t337 = extract<39:32>(v2053)
  t338 = extract<31:24>(v2053)
  t339 = extract<23:16>(v2053)
  t340 = extract<15:8>(v2053)
  t341 = extract<63:56>(v2057)
  t342 = extract<55:48>(v2057)
  t343 = extract<47:40>(v2057)
  t344 = extract<39:32>(v2057)
  t345 = extract<31:24>(v2057)
  t346 = extract<23:16>(v2057)
  t347 = extract<15:8>(v2057)
  t348 = extract<63:56>(v2805)
  t349 = extract<55:48>(v2805)
  t350 = extract<47:40>(v2805)
  t351 = extract<39:32>(v2805)
  t352 = extract<31:24>(v2805)
  t353 = extract<23:16>(v2805)
  t354 = extract<15:8>(v2805)
  t355 = extract<63:56>(v2818)
  t356 = extract<55:48>(v2818)
  t357 = extract<47:40>(v2818)
  t358 = extract<39:32>(v2818)
  t359 = extract<31:24>(v2818)
  t360 = extract<23:16>(v2818)
  t361 = extract<15:8>(v2818)
  t362 = extract<63:56>(v2910)
  t363 = extract<55:48>(v2910)
  t364 = extract<47:40>(v2910)
  t365 = extract<39:32>(v2910)
  t366 = extract<31:24>(v2910)
  t367 = extract<23:16>(v2910)
  t368 = extract<15:8>(v2910)
  t369 = extract<63:56>(v2943)
  t370 = extract<55:48>(v2943)
  t371 = extract<47:40>(v2943)
  t372 = extract<39:32>(v2943)
  t373 = extract<31:24>(v2943)
  t374 = extract<23:16>(v2943)
  t375 = extract<15:8>(v2943)
  t376 = extract<63:56>(v2956)
  t377 = extract<55:48>(v2956)
  t378 = extract<47:40>(v2956)
  t379 = extract<39:32>(v2956)
  t380 = extract<31:24>(v2956)
  t381 = extract<23:16>(v2956)
  t382 = extract<15:8>(v2956)
  t383 = extract<63:56>(v2969)
  t384 = extract<55:48>(v2969)
  t385 = extract<47:40>(v2969)
  t386 = extract<39:32>(v2969)
  t387 = extract<31:24>(v2969)
  t388 = extract<23:16>(v2969)
  t389 = extract<15:8>(v2969)
  t390 = extract<63:56>(v2982)
  t391 = extract<55:48>(v2982)
  t392 = extract<47:40>(v2982)
  t393 = extract<39:32>(v2982)
  t394 = extract<31:24>(v2982)
  t395 = extract<23:16>(v2982)
  t396 = extract<15:8>(v2982)
  t397 = extract<63:56>(v2995)
  t398 = extract<55:48>(v2995)
  t399 = extract<47:40>(v2995)
  t400 = extract<39:32>(v2995)
  t401 = extract<31:24>(v2995)
  t402 = extract<23:16>(v2995)
  t403 = extract<15:8>(v2995)
  t404 = extract<63:56>(v3008)
  t405 = extract<55:48>(v3008)
  t406 = extract<47:40>(v3008)
  t407 = extract<39:32>(v3008)
  t408 = extract<31:24>(v3008)
  t409 = extract<23:16>(v3008)
  t410 = extract<15:8>(v3008)
  t411 = (v3477 - 0xc)
  t412 = (extract<31:0>(v3466) + zext<?>(v3486))
  t413 = extract<63:56>(v4953)
  t414 = extract<55:48>(v4953)
  t415 = extract<47:40>(v4953)
  t416 = extract<39:32>(v4953)
  t417 = extract<31:24>(v4953)
  t418 = extract<23:16>(v4953)
  t419 = extract<15:8>(v4953)
  t420 = extract<31:0>(v5006)
  t421 = (v5043 & 0x1fffffff)
  t422 = -(v5067)
  t423 = (extract<31:0>(v5008) + extract<31:0>(v5090))
  t424 = (v5108 & 0x1fffffff)
  t425 = (v5043 + 0x1000)
  t426 = (v5145 & 0x1fffffff)
  t427 = (v5154 - v5067)
  t428 = (v5108 + zext<?>(v5164))
  t429 = (v5172 & 0x1fffffff)
  t430 = -(v5137)
  t431 = (v5181 - v5137)
  t432 = extract<31:0>(v5272)
  t433 = extract<63:56>(v5318)
  t434 = extract<55:48>(v5318)
  t435 = extract<47:40>(v5318)
  t436 = extract<39:32>(v5318)
  t437 = extract<31:24>(v5318)
  t438 = extract<23:16>(v5318)
  t439 = extract<15:8>(v5318)
  t440 = extract<63:56>(v5342)
  t441 = extract<55:48>(v5342)
  t442 = extract<47:40>(v5342)
  t443 = extract<39:32>(v5342)
  t444 = extract<31:24>(v5342)
  t445 = extract<23:16>(v5342)
  t446 = extract<15:8>(v5342)
  t447 = extract<31:0>(v5379)
  t448 = extract<63:56>(v5379)
  t449 = extract<55:48>(v5379)
  t450 = extract<47:40>(v5379)
  t451 = extract<39:32>(v5379)
  t452 = extract<31:24>(v5379)
  t453 = extract<23:16>(v5379)
  t454 = extract<15:8>(v5379)
  t455 = (v5386 & 0x1fffffff)
  t456 = extract<31:0>(v5318)
  t457 = (v5412 & 0x1fffffff)
  t458 = (v5423 & 0x1fffffff)
  t459 = extract<63:56>(v5433)
  t460 = extract<55:48>(v5433)
  t461 = extract<47:40>(v5433)
  t462 = extract<39:32>(v5433)
  t463 = extract<31:24>(v5432)
  t464 = extract<23:16>(v5432)
  t465 = extract<15:8>(v5432)
  t466 = extract<31:0>(v5389)
  t467 = extract<63:56>(v5488)
  t468 = extract<55:48>(v5488)
  t469 = extract<47:40>(v5488)
  t470 = extract<39:32>(v5488)
  t471 = extract<31:24>(v5389)
  t472 = extract<23:16>(v5389)
  t473 = extract<15:8>(v5389)
  t474 = (v5487 & 0x1fffffff)
  t475 = extract<31:24>(v5501)
  t476 = extract<23:16>(v5501)
  t477 = extract<15:8>(v5501)
  t478 = extract<7:0>(v5501)
  t479 = (v5404 - v5501)
  t480 = (((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0)
  t481 = ((((((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4996))
  t482 = zext<?>(v5551)
  t483 = extract<31:0>((v5842 + v5350))
  t484 = extract<31:24>((v5842 + v5350))
  t485 = extract<23:16>((v5842 + v5350))
  t486 = extract<15:8>((v5842 + v5350))
  t487 = extract<7:0>((v5842 + v5350))
  t488 = extract<31:0>(v5879)
  t489 = zext<?>(v6005)
  t490 = extract<63:56>(v6007)
  t491 = extract<55:48>(v6007)
  t492 = extract<47:40>(v6007)
  t493 = extract<39:32>(v6007)
  t494 = extract<31:24>(v6006)
  t495 = extract<23:16>(v6006)
  t496 = extract<15:8>(v6006)
  t497 = (v6005 & 0x1)
  t498 = zext<?>(v6694)
  t499 = extract<63:56>(v6696)
  t500 = extract<55:48>(v6696)
  t501 = extract<47:40>(v6696)
  t502 = extract<39:32>(v6696)
  t503 = extract<31:24>(v6695)
  t504 = extract<23:16>(v6695)
  t505 = extract<15:8>(v6695)
  t506 = extract<63:56>(v6709)
  t507 = extract<55:48>(v6709)
  t508 = extract<47:40>(v6709)
  t509 = extract<39:32>(v6709)
  t510 = extract<31:24>(v6709)
  t511 = extract<23:16>(v6709)
  t512 = extract<15:8>(v6709)
  t513 = extract<63:56>(v7105)
  t514 = extract<55:48>(v7105)
  t515 = extract<47:40>(v7105)
  t516 = extract<39:32>(v7105)
  t517 = extract<31:24>(v7105)
  t518 = extract<23:16>(v7105)
  t519 = extract<15:8>(v7105)
  t520 = extract<63:56>(v7299)
  t521 = extract<55:48>(v7299)
  t522 = extract<47:40>(v7299)
  t523 = extract<39:32>(v7299)
  t524 = extract<31:24>(v7299)
  t525 = extract<23:16>(v7299)
  t526 = extract<15:8>(v7299)
  t527 = extract<63:56>(v7317)
  t528 = extract<55:48>(v7317)
  t529 = extract<47:40>(v7317)
  t530 = extract<39:32>(v7317)
  t531 = extract<31:24>(v7317)
  t532 = extract<23:16>(v7317)
  t533 = extract<15:8>(v7317)
  t534 = extract<63:56>(v7341)
  t535 = extract<55:48>(v7341)
  t536 = extract<47:40>(v7341)
  t537 = extract<39:32>(v7341)
  t538 = extract<31:24>(v7341)
  t539 = extract<23:16>(v7341)
  t540 = extract<15:8>(v7341)
  t541 = (extract<31:0>(v7371) & 0xcc4d718)
  t542 = (v7279 - v7272)
  t543 = (extract<31:0>(v7401) | v7378)
  t544 = (v7272 - v7265)
  t545 = (extract<31:0>(v7362) + zext<?>(v7413))
  t546 = (v7423 - v7403)
  t547 = (v7432 + 0x6626b8c)
  t548 = extract<31:0>((0x27 + v7717))
  t549 = (0x1ff & extract<31:0>(v2969))
  t550 = (v7721 & 0x1fffffff)
  t551 = (v8119 - v5432)
  t552 = (extract<31:0>(v5379) + zext<?>(v8131))
  t553 = (0x1fffffff & v8139)
  t554 = (v8148 - v5501)
  t555 = extract<63:56>(v8180)
  t556 = extract<55:48>(v8180)
  t557 = extract<47:40>(v8180)
  t558 = extract<39:32>(v8180)
  t559 = extract<31:24>(v8180)
  t560 = extract<23:16>(v8180)
  t561 = extract<15:8>(v8180)
  t562 = extract<63:56>(v8193)
  t563 = extract<55:48>(v8193)
  t564 = extract<47:40>(v8193)
  t565 = extract<39:32>(v8193)
  t566 = extract<31:24>(v8193)
  t567 = extract<23:16>(v8193)
  t568 = extract<15:8>(v8193)
  t569 = extract<63:56>(v7873)
  t570 = extract<55:48>(v7873)
  t571 = extract<47:40>(v7873)
  t572 = extract<39:32>(v7873)
  t573 = extract<31:24>(v7873)
  t574 = extract<23:16>(v7873)
  t575 = extract<15:8>(v7873)
  t576 = extract<63:56>(v8064)
  t577 = extract<55:48>(v8064)
  t578 = extract<47:40>(v8064)
  t579 = extract<39:32>(v8064)
  t580 = extract<31:24>(v8064)
  t581 = extract<23:16>(v8064)
  t582 = extract<15:8>(v8064)
  t583 = (((((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0) + v5360) + zext<?>(v8172))
  t584 = zext<?>(v8238)
  t585 = zext<?>(v5867)
  t586 = extract<63:56>(v8406)
  t587 = extract<55:48>(v8406)
  t588 = extract<47:40>(v8406)
  t589 = extract<39:32>(v8406)
  t590 = extract<31:24>(v8406)
  t591 = extract<23:16>(v8406)
  t592 = extract<15:8>(v8406)
  t593 = extract<63:56>(v8521)
  t594 = extract<55:48>(v8521)
  t595 = extract<47:40>(v8521)
  t596 = extract<39:32>(v8521)
  t597 = extract<31:24>(v8521)
  t598 = extract<23:16>(v8521)
  t599 = extract<15:8>(v8521)
  t600 = extract<63:56>(v8752)
  t601 = extract<55:48>(v8752)
  t602 = extract<47:40>(v8752)
  t603 = extract<39:32>(v8752)
  t604 = extract<31:24>(v8752)
  t605 = extract<23:16>(v8752)
  t606 = extract<15:8>(v8752)
  t607 = extract<63:56>(v8845)
  t608 = extract<55:48>(v8845)
  t609 = extract<47:40>(v8845)
  t610 = extract<39:32>(v8845)
  t611 = extract<31:24>(v8845)
  t612 = extract<23:16>(v8845)
  t613 = extract<15:8>(v8845)
  t614 = extract<63:56>(v8953)
  t615 = extract<55:48>(v8953)
  t616 = extract<47:40>(v8953)
  t617 = extract<39:32>(v8953)
  t618 = extract<31:24>(v8953)
  t619 = extract<23:16>(v8953)
  t620 = extract<15:8>(v8953)
  t621 = extract<31:0>(v2943)
  t622 = extract<63:56>(v8989)
  t623 = extract<55:48>(v8989)
  t624 = extract<47:40>(v8989)
  t625 = extract<39:32>(v8989)
  t626 = extract<31:24>(v8989)
  t627 = extract<23:16>(v8989)
  t628 = extract<15:8>(v8989)
  t629 = extract<63:56>(v9066)
  t630 = extract<55:48>(v9066)
  t631 = extract<47:40>(v9066)
  t632 = extract<39:32>(v9066)
  t633 = extract<31:24>(v9066)
  t634 = extract<23:16>(v9066)
  t635 = extract<15:8>(v9066)
  t636 = (v6006 & 0x1)
  t637 = (v9405 | 0x1)
  t638 = (v9413 | 0x1)
  t639 = extract<63:56>(v9258)
  t640 = extract<55:48>(v9258)
  t641 = extract<47:40>(v9258)
  t642 = extract<39:32>(v9258)
  t643 = extract<31:24>(v9258)
  t644 = extract<23:16>(v9258)
  t645 = extract<15:8>(v9258)
  t646 = extract<63:56>(v9454)
  t647 = extract<55:48>(v9454)
  t648 = extract<47:40>(v9454)
  t649 = extract<39:32>(v9454)
  t650 = extract<31:24>(v9454)
  t651 = extract<23:16>(v9454)
  t652 = extract<15:8>(v9454)
  t653 = extract<63:56>(v9446)
  t654 = extract<55:48>(v9446)
  t655 = extract<47:40>(v9446)
  t656 = extract<39:32>(v9446)
  t657 = extract<31:24>(v9446)
  t658 = extract<23:16>(v9446)
  t659 = extract<15:8>(v9446)
  t660 = concat(v9474, v9475, v9476, v9477, v9478, v9479, v9480, v9481, v9485, v9486, v9487, v9488, v9489, v9490, v9491, v9492)
  t661 = extract<63:56>(v9729)
  t662 = extract<55:48>(v9729)
  t663 = extract<47:40>(v9729)
  t664 = extract<39:32>(v9729)
  t665 = extract<31:24>(v9729)
  t666 = extract<23:16>(v9729)
  t667 = extract<15:8>(v9729)
  t668 = extract<63:56>(v9733)
  t669 = extract<55:48>(v9733)
  t670 = extract<47:40>(v9733)
  t671 = extract<39:32>(v9733)
  t672 = extract<31:24>(v9733)
  t673 = extract<23:16>(v9733)
  t674 = extract<15:8>(v9733)
  t675 = extract<63:56>(v9753)
  t676 = extract<55:48>(v9753)
  t677 = extract<47:40>(v9753)
  t678 = extract<39:32>(v9753)
  t679 = extract<31:24>(v9753)
  t680 = extract<23:16>(v9753)
  t681 = extract<15:8>(v9753)
  t682 = extract<63:56>(v9749)
  t683 = extract<55:48>(v9749)
  t684 = extract<47:40>(v9749)
  t685 = extract<39:32>(v9749)
  t686 = extract<31:24>(v9749)
  t687 = extract<23:16>(v9749)
  t688 = extract<15:8>(v9749)
  t689 = extract<63:56>(v9707)
  t690 = extract<55:48>(v9707)
  t691 = extract<47:40>(v9707)
  t692 = extract<39:32>(v9707)
  t693 = extract<31:24>(v9707)
  t694 = extract<23:16>(v9707)
  t695 = extract<15:8>(v9707)
  t696 = extract<63:56>(v9741)
  t697 = extract<55:48>(v9741)
  t698 = extract<47:40>(v9741)
  t699 = extract<39:32>(v9741)
  t700 = extract<31:24>(v9741)
  t701 = extract<23:16>(v9741)
  t702 = extract<15:8>(v9741)
  t703 = extract<31:0>(v9901)
  t704 = extract<7:0>(v10077)
  t705 = (0x2 * extract<7:0>(v10077))
  t706 = (0x3 * extract<7:0>(v10077))
  t707 = (0x4 * extract<7:0>(v10077))
  t708 = (0x5 * extract<7:0>(v10077))
  t709 = (0x6 * extract<7:0>(v10077))
  t710 = (0x7 * extract<7:0>(v10077))
  t711 = (0x8 * extract<7:0>(v10077))
  t712 = (0x9 * extract<7:0>(v10077))
  t713 = (0xa * extract<7:0>(v10077))
  t714 = (0xb * extract<7:0>(v10077))
  t715 = (0xc * extract<7:0>(v10077))
  t716 = (0xd * extract<7:0>(v10077))
  t717 = (0xe * extract<7:0>(v10077))
  t718 = (0xf * extract<7:0>(v10077))
  t719 = (0x10 * extract<7:0>(v10077))
  t720 = (0x11 * extract<7:0>(v10077))
  t721 = (0x12 * extract<7:0>(v10077))
  t722 = (0x13 * extract<7:0>(v10077))
  t723 = (0x14 * extract<7:0>(v10077))
  t724 = (0x15 * extract<7:0>(v10077))
  t725 = (0x16 * extract<7:0>(v10077))
  t726 = (0x17 * extract<7:0>(v10077))
  t727 = (0x18 * extract<7:0>(v10077))
  t728 = (0x19 * extract<7:0>(v10077))
  t729 = (0x1a * extract<7:0>(v10077))
  t730 = (0x1b * extract<7:0>(v10077))
  t731 = (0x1c * extract<7:0>(v10077))
  t732 = (0x1d * extract<7:0>(v10077))
  t733 = (0x1e * extract<7:0>(v10077))
  t734 = (0x1f * extract<7:0>(v10077))
  t735 = (0x20 * extract<7:0>(v10077))
  t736 = (0x21 * extract<7:0>(v10077))
  t737 = (0x22 * extract<7:0>(v10077))
  t738 = (0x23 * extract<7:0>(v10077))
  t739 = (0x24 * extract<7:0>(v10077))
  t740 = (0x25 * extract<7:0>(v10077))
  t741 = (0x26 * extract<7:0>(v10077))
  t742 = (0x27 * extract<7:0>(v10077))
  t743 = (0x28 * extract<7:0>(v10077))
  t744 = (0x29 * extract<7:0>(v10077))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b49fe6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b6ede6: mov rbp, rsp
    rbp = v2770;

    // 0x180b6edf0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b6edfb: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180b6ee04: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b6ee0d: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x180b6ee19: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180b6ee21: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180b6ee50: mov rax, rdx
    rax = v2876;

    // 0x180b6ee53: mov rbx, rdx
    rbx = v2876;

    // 0x180b6ee59: mov rdx, rax
    rdx = v2882;

    // 0x180b6ee6c: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180b6ee75: imul rsi, rdi
    rsi = v2902;

    // 0x180b6ee7f: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180b6ee8e: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180b6ee9d: mov r15, qword ptr [r12 + 0xb8]
    r15 = v2054;

    // 0x180b6eea9: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180b6eeb8: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x180b6eec7: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x180b6eed6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180b6ef1e: mov rdx, rax
    rdx = v2882;

    // 0x180b6ef31: imul rsi, rdi
    rsi = v3094;

    // 0x180b6ef56: mov rdx, rax
    rdx = v2882;

    // 0x180b6ef69: imul rsi, rdi
    rsi = v3156;

    // 0x180b6ef8e: mov rdx, rax
    rdx = v2882;

    // 0x180b6efa1: imul rsi, rdi
    rsi = v3218;

    // 0x180b6efc6: mov rdx, rax
    rdx = v2882;

    // 0x180b6efd9: imul rsi, rdi
    rsi = v3280;

    // 0x180b6f03c: mov r15, rdi
    r15 = v2874;

    // 0x180b6f03f: imul rdx, rdi
    rdx = v3340;

    // 0x180b6f057: mov rdx, rbx
    rdx = v2880;

    // 0x180b6f06a: imul rsi, rdi
    rsi = v3442;

    // 0x180b6f071: mov r10, qword ptr [rbp - 0x78]
    r10 = v2910;

    // 0x180b6f075: mov rdx, r10
    rdx = v3462;

    // 0x180b6f078: shr rdx, 0x24
    rdx = t1;

    // 0x180b6f07c: lea rcx, [r10 + 0xc]
    rcx = t2;

    // 0x180b6f08a: and rcx, rdi
    rcx = t3;

    // 0x180b6f091: adc edx, 0
    rdx = t4;

    // 0x180b6f0a2: shl rdx, 0x24
    rdx = t5;

    // 0x180b6f0a6: or rdx, rcx
    rdx = t6;

    // 0x180b6f0a9: mov rsi, rbx
    rsi = v2880;

    // 0x180b6f0ac: sub rsi, rdx
    rsi = t7;

    // 0x180b6f0af: mov rax, r15
    rax = v3396;

    // 0x180b6f0b6: imul rax, rsi
    rax = v3530;

    // 0x180b6f0c8: mov r8, r13
    r8 = v3555;

    // 0x180b6f0d2: mov rcx, r8
    rcx = v3568;

    // 0x180b6f0d9: mov rdi, r8
    rdi = v3568;

    // 0x180b6f0ed: mov r10, r13
    r10 = v3555;

    // 0x180b6f0f7: mov rcx, r10
    rcx = v3608;

    // 0x180b6f0fe: mov r11, r10
    r11 = v3608;

    // 0x180b6f11d: sub r8, rdx
    r8 = t8;

    // 0x180b6f13e: mov r11, r13
    r11 = v3555;

    // 0x180b6f148: mov rcx, r11
    rcx = v3700;

    // 0x180b6f14f: mov rbx, r11
    rbx = v3700;

    // 0x180b6f18a: mov r10, r13
    r10 = v3555;

    // 0x180b6f194: mov rcx, r10
    rcx = v3798;

    // 0x180b6f19b: mov r11, r10
    r11 = v3798;

    // 0x180b6f1d2: add rdx, r8
    rdx = v3521;

    // 0x180b6f1d5: sub rsi, r8
    rsi = v3530;

    // 0x180b6f1d8: imul rsi, r15
    rsi = v3893;

    // 0x180b6f1e9: mov rdx, rcx
    rdx = v3905;

    // 0x180b6f1ec: mov rdi, rcx
    rdi = v3905;

    // 0x180b6f1f6: mov rcx, rdx
    rcx = v3920;

    // 0x180b6f1fd: mov rsi, rdx
    rsi = v3920;

    // 0x180b6f204: shr rsi, cl
    rsi = v3935;

    // 0x180b6f214: mov rdx, rdi
    rdx = v3911;

    // 0x180b6f217: mov r10, rdi
    r10 = v3911;

    // 0x180b6f221: mov rcx, r10
    rcx = v3969;

    // 0x180b6f228: mov rax, r10
    rax = v3969;

    // 0x180b6f24a: mov r9, rdi
    r9 = v3911;

    // 0x180b6f25b: mov rcx, r9
    rcx = v4042;

    // 0x180b6f262: mov r10, r9
    r10 = v4042;

    // 0x180b6f283: mov rdi, rax
    rdi = v4009;

    // 0x180b6f297: mov rsi, r14
    rsi = v2844;

    // 0x180b6f2ba: mov r9, rdx
    r9 = v3958;

    // 0x180b6f2c4: mov rcx, r9
    rcx = v4170;

    // 0x180b6f2cb: mov r10, r9
    r10 = v4170;

    // 0x180b6f2f5: mov rdx, rcx
    rdx = v4244;

    // 0x180b6f309: mov r10, r13
    r10 = v3555;

    // 0x180b6f313: mov rcx, r10
    rcx = v4270;

    // 0x180b6f31a: mov r8, r10
    r8 = v4270;

    // 0x180b6f326: mov rax, rdx
    rax = v4299;

    // 0x180b6f345: mov rcx, r13
    rcx = v4339;

    // 0x180b6f34c: mov r11, r13
    r11 = v4339;

    // 0x180b6f37a: mov rdx, r14
    rdx = v2844;

    // 0x180b6f37d: mov r8, r14
    r8 = v2844;

    // 0x180b6f384: mov r15, r10
    r15 = v4397;

    // 0x180b6f396: mov r8, r10
    r8 = v4397;

    // 0x180b6f3bd: mov rax, rdx
    rax = v4405;

    // 0x180b6f3f2: mov r8, r9
    r8 = v4553;

    // 0x180b6f3f5: sub r8, r14
    r8 = v4561;

    // 0x180b6f3f8: add r14, rdx
    r14 = v4551;

    // 0x180b6f402: mov r12, rcx
    r12 = v4531;

    // 0x180b6f408: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3863;

    // 0x180b6f410: add r14, r12
    r14 = v4571;

    // 0x180b6f413: sub r8, r12
    r8 = v4563;

    // 0x180b6f41d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3396;

    // 0x180b6f421: imul r8, rdi
    r8 = v4614;

    // 0x180b6f42f: mov r13, qword ptr [rbp - 0x20]
    r13 = v2846;

    // 0x180b6f49d: sub r10, rsi
    r10 = v4784;

    // 0x180b6f4a3: sub r9, rsi
    r9 = v4553;

    // 0x180b6f4a6: lea rcx, [rsi + r11]
    rcx = v4782;

    // 0x180b6f4ae: add rcx, r10
    rcx = v4816;

    // 0x180b6f4b1: sub r9, r10
    r9 = v4808;

    // 0x180b6f4ce: imul r9, rdi
    r9 = v4830;

    // 0x180b6f4e3: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2956;

    // 0x180b6f4f1: sub rsi, rax
    rsi = t9;

    // 0x180b6f4f4: add rsi, rcx
    rsi = t10;

    // 0x180b6f501: add rcx, rsi
    rcx = t11;

    // 0x180b6f515: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2969;

    // 0x180b6f519: mov rsi, r11
    rsi = v4782;

    // 0x180b6f51c: sub rsi, rdx
    rsi = t12;

    // 0x180b6f51f: sub rsi, r8
    rsi = t13;

    // 0x180b6f52c: add r8, rsi
    r8 = t14;

    // 0x180b6f533: imul rcx, rdi
    rcx = v4903;

    // 0x180b6f53b: mov rsi, rdx
    rsi = v4931;

    // 0x180b6f53e: shr rsi, 0x3a
    rsi = t15;

    // 0x180b6f542: mov r11, r10
    r11 = v4976;

    // 0x180b6f549: sub sil, r11b
    rsi = v4980;

    // 0x180b6f54c: mov r8, rdx
    r8 = v4931;

    // 0x180b6f54f: mov rdi, rdx
    rdi = v4931;

    // 0x180b6f552: shr r8, 0x1d
    r8 = t16;

    // 0x180b6f556: mov r15, r10
    r15 = v4976;

    // 0x180b6f56b: mov r13d, edi
    r13 = t17;

    // 0x180b6f56e: sub r13d, r10d
    r13 = t17;

    // 0x180b6f578: mov edx, r13d
    rdx = t17;

    // 0x180b6f57b: and edx, ebx
    rdx = t18;

    // 0x180b6f582: seta cl
    rcx = t19;

    // 0x180b6f58f: add r8d, ecx
    r8 = t20;

    // 0x180b6f592: mov r9d, r8d
    r9 = t20;

    // 0x180b6f595: sub r9d, r15d
    r9 = t20;

    // 0x180b6f598: sub r9d, r14d
    r9 = t20;

    // 0x180b6f59b: mov r12d, r9d
    r12 = t20;

    // 0x180b6f59e: and r12d, ebx
    r12 = t21;

    // 0x180b6f5a1: add r13d, 0x1000
    r13 = t22;

    // 0x180b6f5a8: and r13d, ebx
    r13 = t23;

    // 0x180b6f5ae: mov r13d, r9d
    r13 = t20;

    // 0x180b6f5b1: adc r13d, 0
    r13 = t24;

    // 0x180b6f5b5: and r13d, ebx
    r13 = t25;

    // 0x180b6f5c3: seta bl
    rbx = t26;

    // 0x180b6f5cd: sete r8b
    r8 = t27;

    // 0x180b6f5d1: and cl, r8b
    rcx = t28;

    // 0x180b6f5d4: or cl, bl
    rcx = t29;

    // 0x180b6f5de: add cl, sil
    rcx = t30;

    // 0x180b6f5e7: sub cl, r14b
    rcx = t30;

    // 0x180b6f5ed: mov r14d, ecx
    r14 = t31;

    // 0x180b6f5f0: adc r14b, 0
    r14 = t32;

    // 0x180b6f60f: imul r8, rdi
    r8 = t33;

    // 0x180b6f617: mov rax, r8
    rax = v5318;

    // 0x180b6f61a: shr rax, 0x3a
    rax = t34;

    // 0x180b6f61e: add al, r11b
    rax = v5335;

    // 0x180b6f621: mov r11, rax
    r11 = v5342;

    // 0x180b6f62b: and r14b, 0x20
    r14 = t35;

    // 0x180b6f62f: shr r14b, 5
    r14 = t36;

    // 0x180b6f633: mov rsi, r8
    rsi = v5318;

    // 0x180b6f636: shr rsi, 0x1d
    rsi = t37;

    // 0x180b6f63a: mov eax, esi
    rax = t38;

    // 0x180b6f63c: mov r12, rsi
    r12 = v5379;

    // 0x180b6f64b: and eax, ebx
    rax = t39;

    // 0x180b6f64d: mov esi, r8d
    rsi = t40;

    // 0x180b6f650: and esi, ebx
    rsi = t41;

    // 0x180b6f652: add r8d, r10d
    r8 = t42;

    // 0x180b6f655: and r8d, ebx
    r8 = t43;

    // 0x180b6f673: lea esi, [r15 + r12]
    rsi = t44;

    // 0x180b6f67e: and esi, ebx
    rsi = t45;

    // 0x180b6f697: shl r9, 0x1d
    r9 = t46;

    // 0x180b6f69b: or rdx, r9
    rdx = t47;

    // 0x180b6f69e: movzx eax, cl
    rax = t48;

    // 0x180b6f6a1: shl rax, 0x3a
    rax = t49;

    // 0x180b6f6af: and rdx, rcx
    rdx = t50;

    // 0x180b6f6b2: or rdx, rax
    rdx = t51;

    // 0x180b6f6bf: mov rsi, rdx
    rsi = v5571;

    // 0x180b6f6c2: xor rsi, rax
    rsi = t52;

    // 0x180b6f6c5: imul rsi, rax
    rsi = t53;

    // 0x180b6f6c9: mov rcx, rsi
    rcx = v5589;

    // 0x180b6f6cc: shr rcx, 0x3c
    rcx = t54;

    // 0x180b6f6d0: mov r12, rsi
    r12 = v5589;

    // 0x180b6f6d3: shr r12, 0x20
    r12 = t55;

    // 0x180b6f6d7: shr r12, cl
    r12 = t56;

    // 0x180b6f6da: xor r12, rsi
    r12 = t57;

    // 0x180b6f6dd: imul r12, rax
    r12 = t58;

    // 0x180b6f6eb: mov rax, rdx
    rax = v5571;

    // 0x180b6f6ee: xor rax, r9
    rax = t59;

    // 0x180b6f6f1: imul rax, r9
    rax = t60;

    // 0x180b6f6f5: mov rcx, rax
    rcx = v5640;

    // 0x180b6f6f8: shr rcx, 0x3c
    rcx = t61;

    // 0x180b6f6fc: mov rbx, rax
    rbx = v5640;

    // 0x180b6f6ff: shr rbx, 0x20
    rbx = t62;

    // 0x180b6f703: shr rbx, cl
    rbx = t63;

    // 0x180b6f706: xor rbx, rax
    rbx = t64;

    // 0x180b6f709: imul rbx, r9
    rbx = t65;

    // 0x180b6f70d: xor rbx, r12
    rbx = t66;

    // 0x180b6f71a: mov rsi, rdx
    rsi = v5571;

    // 0x180b6f71d: xor rsi, rax
    rsi = t67;

    // 0x180b6f720: imul rsi, rax
    rsi = t68;

    // 0x180b6f724: mov rcx, rsi
    rcx = v5698;

    // 0x180b6f727: shr rcx, 0x3c
    rcx = t69;

    // 0x180b6f72b: mov r8, rsi
    r8 = v5698;

    // 0x180b6f72e: shr r8, 0x20
    r8 = t70;

    // 0x180b6f732: shr r8, cl
    r8 = t71;

    // 0x180b6f73f: xor r13, rbx
    r13 = t72;

    // 0x180b6f742: xor r8, rsi
    r8 = t73;

    // 0x180b6f745: imul r8, rax
    r8 = t74;

    // 0x180b6f749: xor r8, r12
    r8 = t75;

    // 0x180b6f756: xor rdx, rax
    rdx = t76;

    // 0x180b6f759: imul rdx, rax
    rdx = t77;

    // 0x180b6f75d: mov rcx, rdx
    rcx = v5763;

    // 0x180b6f760: shr rcx, 0x3c
    rcx = t78;

    // 0x180b6f764: mov rsi, rdx
    rsi = v5763;

    // 0x180b6f767: shr rsi, 0x20
    rsi = t79;

    // 0x180b6f76b: shr rsi, cl
    rsi = t80;

    // 0x180b6f778: xor rcx, r8
    rcx = t81;

    // 0x180b6f77b: or rcx, r13
    rcx = t82;

    // 0x180b6f77e: xor rsi, rdx
    rsi = t83;

    // 0x180b6f781: imul rsi, rax
    rsi = t84;

    // 0x180b6f785: xor rsi, r12
    rsi = t85;

    // 0x180b6f792: xor rax, rsi
    rax = t86;

    // 0x180b6f798: or r10b, byte ptr [rbp - 1]
    r10 = t87;

    // 0x180b6f7a3: lea edx, [r10 + r11]
    rdx = t88;

    // 0x180b6f7ad: mov ebx, edx
    rbx = t88;

    // 0x180b6f7af: and bl, 0x20
    rbx = t89;

    // 0x180b6f7b2: shr bl, 5
    rbx = t90;

    // 0x180b6f7b5: mov edx, ebx
    rdx = t91;

    // 0x180b6f7b7: and dl, r14b
    rdx = t92;

    // 0x180b6f7ba: xor dl, r14b
    rdx = t93;

    // 0x180b6f7bd: or rax, rcx
    rax = t94;

    // 0x180b6f7c0: setne cl
    rcx = t95;

    // 0x180b6f7ca: sub rdi, rax
    rdi = t96;

    // 0x180b6f7cd: add rdi, qword ptr [rbp - 0x28]
    rdi = t97;

    // 0x180b6f7db: add r13, rdi
    r13 = t98;

    // 0x180b6f7de: not dl
    rdx = t99;

    // 0x180b6f7e0: and cl, dl
    rcx = t100;

    // 0x180b6f7e2: and bl, cl
    rbx = t101;

    // 0x180b6f7f0: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3555;

    // 0x180b6f7f7: mov rsi, r11
    rsi = v5965;

    // 0x180b6f801: mov rcx, rsi
    rcx = v5976;

    // 0x180b6f808: mov r8, rsi
    r8 = v5976;

    // 0x180b6f812: movzx ecx, bl
    rcx = t102;

    // 0x180b6f815: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4953;

    // 0x180b6f819: imul rdi, rcx
    rdi = t103;

    // 0x180b6f81d: mov rax, rcx
    rax = v6007;

    // 0x180b6f827: add r13, rdi
    r13 = t104;

    // 0x180b6f83b: mov rsi, r11
    rsi = v5965;

    // 0x180b6f83e: mov rdi, r11
    rdi = v5965;

    // 0x180b6f848: mov rcx, rsi
    rcx = v6060;

    // 0x180b6f84f: mov r10, rsi
    r10 = v6060;

    // 0x180b6f874: mov rcx, r11
    rcx = v6116;

    // 0x180b6f87b: mov rbx, r11
    rbx = v6116;

    // 0x180b6f899: mov r12, qword ptr [rbp - 0x68]
    r12 = v3396;

    // 0x180b6f89d: imul r13, r12
    r13 = v6028;

    // 0x180b6f8bf: mov r11, rdi
    r11 = v6051;

    // 0x180b6f8c9: mov rcx, r11
    rcx = v6203;

    // 0x180b6f8d0: mov rbx, r11
    rbx = v6203;

    // 0x180b6f8fd: mov rdx, rdi
    rdx = v6051;

    // 0x180b6f900: mov r11, rdi
    r11 = v6051;

    // 0x180b6f90a: mov rcx, rdx
    rcx = v6290;

    // 0x180b6f911: mov r8, rdx
    r8 = v6290;

    // 0x180b6f940: mov rsi, rcx
    rsi = v6355;

    // 0x180b6f951: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3911;

    // 0x180b6f95f: mov rcx, r8
    rcx = v6386;

    // 0x180b6f966: mov r9, r8
    r9 = v6386;

    // 0x180b6f97f: sub r9, r14
    r9 = v6426;

    // 0x180b6f98c: mov r10, r11
    r10 = v6281;

    // 0x180b6f996: mov rcx, r10
    rcx = v6456;

    // 0x180b6f99d: mov r8, r10
    r8 = v6456;

    // 0x180b6f9c4: add rsi, r14
    rsi = v6433;

    // 0x180b6f9c7: sub r8, rsi
    r8 = v6506;

    // 0x180b6f9d4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3021;

    // 0x180b6f9db: mov r9, rdx
    r9 = v6535;

    // 0x180b6f9de: xor r9, rdi
    r9 = v6533;

    // 0x180b6f9e5: mov rcx, r9
    rcx = v6546;

    // 0x180b6f9ec: mov r11, r9
    r11 = v6546;

    // 0x180b6fa14: mov r8, rdx
    r8 = v6535;

    // 0x180b6fa17: xor r8, rdi
    r8 = v6596;

    // 0x180b6fa1e: mov rcx, r8
    rcx = v6607;

    // 0x180b6fa25: mov r10, r8
    r10 = v6607;

    // 0x180b6fa49: sub r9, rdi
    r9 = v6653;

    // 0x180b6fa52: mov ebx, eax
    rbx = t102;

    // 0x180b6fa54: and bl, r12b
    rbx = t105;

    // 0x180b6fa5e: movzx eax, bl
    rax = t106;

    // 0x180b6fa65: or rax, rcx
    rax = t107;

    // 0x180b6fa6f: imul r9, rax
    r9 = t108;

    // 0x180b6fa98: mov r11, rdx
    r11 = v6535;

    // 0x180b6fa9b: xor r11, r8
    r11 = v6764;

    // 0x180b6faa2: mov rcx, r11
    rcx = v6775;

    // 0x180b6faa9: mov rbx, r11
    rbx = v6775;

    // 0x180b6fae2: mov r11, rdx
    r11 = v6535;

    // 0x180b6fae5: xor r11, rbx
    r11 = v6848;

    // 0x180b6faec: mov rcx, r11
    rcx = v6859;

    // 0x180b6faf3: mov r14, r11
    r14 = v6859;

    // 0x180b6fb34: xor rdx, r8
    rdx = v6950;

    // 0x180b6fb3b: mov rcx, rdx
    rcx = v6959;

    // 0x180b6fb42: mov rax, rdx
    rax = v6959;

    // 0x180b6fb5d: mov rcx, rax
    rcx = v6999;

    // 0x180b6fb60: sub rcx, rsi
    rcx = v7017;

    // 0x180b6fb63: sub rcx, r15
    rcx = v7019;

    // 0x180b6fb66: sub rcx, r9
    rcx = t109;

    // 0x180b6fb73: add rdx, rcx
    rdx = t110;

    // 0x180b6fb76: add rdi, qword ptr [rbp - 0xf8]
    rdi = v2792;

    // 0x180b6fb7d: add rdi, r9
    rdi = t111;

    // 0x180b6fb8a: add rax, rdi
    rax = t112;

    // 0x180b6fb97: mov rsi, rcx
    rsi = v7081;

    // 0x180b6fb9e: add rax, rdx
    rax = v7071;

    // 0x180b6fbbc: mov r9, qword ptr [rbp - 0x78]
    r9 = v2910;

    // 0x180b6fbc0: mov r10, qword ptr [rbp - 0x80]
    r10 = v2805;

    // 0x180b6fbc4: sub r10, r9
    r10 = t113;

    // 0x180b6fbc7: mov rax, rsi
    rax = v7092;

    // 0x180b6fbca: or rax, qword ptr [rbp - 0x10]
    rax = v6681;

    // 0x180b6fbce: mov rbx, rax
    rbx = v7177;

    // 0x180b6fbda: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4226;

    // 0x180b6fbf5: mov r15, qword ptr [rbp - 0x50]
    r15 = v2818;

    // 0x180b6fbf9: mov rdi, r15
    rdi = v7224;

    // 0x180b6fbfc: and rdi, rsi
    rdi = t114;

    // 0x180b6fbff: add rdi, rdi
    rdi = t115;

    // 0x180b6fc02: add rsi, r15
    rsi = t116;

    // 0x180b6fc05: mov rdx, rsi
    rdx = v7243;

    // 0x180b6fc08: sub rsi, rdi
    rsi = t117;

    // 0x180b6fc0b: mov rdi, r15
    rdi = v7224;

    // 0x180b6fc18: and rdi, r8
    rdi = t118;

    // 0x180b6fc1b: and rdx, r8
    rdx = t119;

    // 0x180b6fc1e: and rsi, r8
    rsi = t120;

    // 0x180b6fc28: mov r11, qword ptr [rbp - 0x30]
    r11 = v6696;

    // 0x180b6fc2c: mov rax, r11
    rax = v7295;

    // 0x180b6fc2f: or rax, rbx
    rax = t121;

    // 0x180b6fc39: or r8, rax
    r8 = t122;

    // 0x180b6fc43: mov rax, r10
    rax = v7167;

    // 0x180b6fc46: imul rax, r8
    rax = t123;

    // 0x180b6fc4a: add rax, r9
    rax = t124;

    // 0x180b6fc51: mov rcx, r15
    rcx = v7224;

    // 0x180b6fc54: shr rcx, 0x24
    rcx = t125;

    // 0x180b6fc58: mov r8, r15
    r8 = v7224;

    // 0x180b6fc5b: shr r8, 0x23
    r8 = t126;

    // 0x180b6fc5f: and r8d, 0xcc4d718
    r8 = t127;

    // 0x180b6fc6b: seta bl
    rbx = t128;

    // 0x180b6fc6e: or ebx, r8d
    rbx = t129;

    // 0x180b6fc80: adc ecx, 0
    rcx = t130;

    // 0x180b6fc83: sub ecx, ebx
    rcx = t131;

    // 0x180b6fc85: add ecx, 0x6626b8c
    rcx = t132;

    // 0x180b6fc8b: shl rcx, 0x24
    rcx = t133;

    // 0x180b6fc8f: sub rsi, r15
    rsi = t134;

    // 0x180b6fc92: add rsi, rcx
    rsi = t135;

    // 0x180b6fc95: mov r14, qword ptr [rbp - 0x40]
    r14 = v4299;

    // 0x180b6fc99: mov rax, r14
    rax = v7473;

    // 0x180b6fc9c: mov r13, qword ptr [rbp - 0x38]
    r13 = v3863;

    // 0x180b6fca0: or rax, r13
    rax = v7477;

    // 0x180b6fca7: mov r10, qword ptr [rbp - 0x18]
    r10 = v6355;

    // 0x180b6fcab: or rax, r10
    rax = v7497;

    // 0x180b6fcfd: mov r8, rdx
    r8 = v7632;

    // 0x180b6fd04: or rcx, r8
    rcx = v7642;

    // 0x180b6fd26: mov rax, qword ptr [rbp - 0x58]
    rax = v5318;

    // 0x180b6fd2a: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4976;

    // 0x180b6fd31: lea edx, [rdx + rax + 0x27]
    rdx = t136;

    // 0x180b6fd51: lea rdi, [rsi + r15]
    rdi = v7224;

    // 0x180b6fd55: sub rcx, rdi
    rcx = t137;

    // 0x180b6fd58: add rcx, rax
    rcx = v7760;

    // 0x180b6fd5b: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7768;

    // 0x180b6fd60: mov r15, qword ptr [rbp - 0x20]
    r15 = v2846;

    // 0x180b6fd71: and eax, dword ptr [rbp - 0x70]
    rax = t138;

    // 0x180b6fd74: sub rax, rdi
    rax = t139;

    // 0x180b6fd77: add rdi, rcx
    rdi = t140;

    // 0x180b6fd7a: sub rax, rcx
    rax = t141;

    // 0x180b6fd7d: add rcx, rsi
    rcx = v7776;

    // 0x180b6fd80: imul rax, r11
    rax = t142;

    // 0x180b6fd84: add rdi, rax
    rdi = t143;

    // 0x180b6fd87: add rcx, rax
    rcx = t144;

    // 0x180b6fd8a: neg rcx
    rcx = t145;

    // 0x180b6fd8d: mov r11, qword ptr [rbp - 0x28]
    r11 = v7081;

    // 0x180b6fd95: add rcx, rdi
    rcx = v7843;

    // 0x180b6fd98: mov rax, qword ptr [rbp - 0xd0]
    rax = v4531;

    // 0x180b6fd9f: mov r9, qword ptr [rbp - 0x78]
    r9 = v2910;

    // 0x180b6fda3: sub rax, r9
    rax = t146;

    // 0x180b6fda6: mov rsi, rax
    rsi = v7885;

    // 0x180b6fdad: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4405;

    // 0x180b6fdb8: mov rdi, r8
    rdi = v7901;

    // 0x180b6fdbb: sub rdi, r9
    rdi = t147;

    // 0x180b6fdbe: mov r10, r9
    r10 = v7883;

    // 0x180b6fdc1: sub rdi, rsi
    rdi = v7905;

    // 0x180b6fdc8: add rdi, rsi
    rdi = v7895;

    // 0x180b6fdd8: mov r14, r15
    r14 = v7780;

    // 0x180b6fdec: sub rax, rdi
    rax = v7885;

    // 0x180b6fdef: lea rsi, [rdi + r9]
    rsi = v7883;

    // 0x180b6fdf6: mov r9, rdi
    r9 = v7977;

    // 0x180b6fdf9: sub r9, r10
    r9 = t148;

    // 0x180b6fdfc: mov r10, r13
    r10 = v7477;

    // 0x180b6fe03: add rsi, rax
    rsi = v7975;

    // 0x180b6fe06: xor r15, qword ptr [rbp - 0x88]
    r15 = t149;

    // 0x180b6fe0d: add r9, r15
    r9 = t150;

    // 0x180b6fe10: sub r9, rax
    r9 = v8016;

    // 0x180b6fe13: sub rdi, rax
    rdi = v7977;

    // 0x180b6fe16: imul r9, qword ptr [rbp - 0xa8]
    r9 = t151;

    // 0x180b6fe1e: add rsi, r9
    rsi = t152;

    // 0x180b6fe21: sub rdi, r9
    rdi = t153;

    // 0x180b6fe28: add rdi, rsi
    rdi = v8044;

    // 0x180b6fe4f: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2943;

    // 0x180b6fe56: imul r9, rbx
    r9 = t154;

    // 0x180b6fe64: mov rsi, rbx
    rsi = v8093;

    // 0x180b6fe67: imul rsi, rax
    rsi = t155;

    // 0x180b6fe6b: add r13, rsi
    r13 = t156;

    // 0x180b6fe73: and edx, r12d
    rdx = t157;

    // 0x180b6fe76: mov r11, qword ptr [rbp - 0x180]
    r11 = v5433;

    // 0x180b6fe80: mov r14, qword ptr [rbp - 0x170]
    r14 = v5468;

    // 0x180b6fe87: adc r14d, dword ptr [rbp - 0x178]
    r14 = t158;

    // 0x180b6fe8e: and r12d, r14d
    r12 = t159;

    // 0x180b6fe91: shl r14, 0x1d
    r14 = t160;

    // 0x180b6fe95: or rdx, r14
    rdx = t161;

    // 0x180b6fe9f: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x180b6fea6: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7105;

    // 0x180b6feb1: mov r14, qword ptr [rbp - 0x80]
    r14 = v7341;

    // 0x180b6febf: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5842;

    // 0x180b6fec6: adc cl, byte ptr [rbp - 0x150]
    rcx = t162;

    // 0x180b6fed1: movzx ecx, cl
    rcx = t163;

    // 0x180b6fed4: shl rcx, 0x3a
    rcx = t164;

    // 0x180b6fee2: and rdx, r14
    rdx = t165;

    // 0x180b6fee5: add rdx, rcx
    rdx = t166;

    // 0x180b6fee8: mov rcx, qword ptr [rbp - 0x188]
    rcx = v5488;

    // 0x180b6feef: shl rcx, 0x1d
    rcx = t167;

    // 0x180b6fef3: mov rdi, r11
    rdi = v8127;

    // 0x180b6fef6: or rdi, rcx
    rdi = t168;

    // 0x180b6fef9: and rdi, r14
    rdi = t169;

    // 0x180b6fefc: movzx ecx, byte ptr [rbp - 0x94]
    rcx = t170;

    // 0x180b6ff03: shl rcx, 0x3a
    rcx = t171;

    // 0x180b6ff07: add rdi, rcx
    rdi = t172;

    // 0x180b6ff0a: sub rsi, r13
    rsi = v8103;

    // 0x180b6ff0d: add rdx, rsi
    rdx = t173;

    // 0x180b6ff10: add rdi, rsi
    rdi = t174;

    // 0x180b6ff13: mov r11, qword ptr [rbp - 0x10]
    r11 = v6681;

    // 0x180b6ff17: imul rdx, r11
    rdx = v8317;

    // 0x180b6ff1b: add r13, rdx
    r13 = v8335;

    // 0x180b6ff1e: sub rdi, rdx
    rdi = t175;

    // 0x180b6ff21: add r9, r13
    r9 = t176;

    // 0x180b6ff27: imul rax, rbx
    rax = t177;

    // 0x180b6ff2b: sub rax, r13
    rax = t178;

    // 0x180b6ff2e: imul rdi, qword ptr [rbp - 0x30]
    rdi = t179;

    // 0x180b6ff33: add r9, rdi
    r9 = t180;

    // 0x180b6ff36: sub rax, rdi
    rax = t181;

    // 0x180b6ff3e: add rax, r9
    rax = v8386;

    // 0x180b6ff49: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2956;

    // 0x180b6ff50: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4531;

    // 0x180b6ff57: sub rdx, rcx
    rdx = t182;

    // 0x180b6ff5a: mov rax, rdx
    rax = v8429;

    // 0x180b6ff62: sub r8, rcx
    r8 = t183;

    // 0x180b6ff65: sub r8, rax
    r8 = v8443;

    // 0x180b6ff6d: add r8, rax
    r8 = v8439;

    // 0x180b6ff70: add rcx, r8
    rcx = v8425;

    // 0x180b6ff73: mov rax, rdx
    rax = v8429;

    // 0x180b6ff76: sub rax, r8
    rax = v8479;

    // 0x180b6ff7d: add rcx, rax
    rcx = v8471;

    // 0x180b6ff80: add rax, r8
    rax = v8463;

    // 0x180b6ff8e: add rax, rcx
    rax = v8493;

    // 0x180b6ff99: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v2982;

    // 0x180b6ffa0: mov rax, r14
    rax = v8540;

    // 0x180b6ffa3: mov r13, qword ptr [rbp - 0x70]
    r13 = v2969;

    // 0x180b6ffa7: sub rax, r13
    rax = t184;

    // 0x180b6ffaa: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2846;

    // 0x180b6ffb4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v7421;

    // 0x180b6ffbe: mov r9, qword ptr [rbp - 0x48]
    r9 = v7499;

    // 0x180b6ffc6: lea rdx, [rax + r13]
    rdx = v8544;

    // 0x180b6ffca: mov r8, rdi
    r8 = v8573;

    // 0x180b6ffcd: mov r10, rdi
    r10 = v8573;

    // 0x180b6ffd0: sub r8, rdx
    r8 = t185;

    // 0x180b6ffd3: shr r13, cl
    r13 = t186;

    // 0x180b6ffd6: imul r8, r11
    r8 = v8592;

    // 0x180b6ffda: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2818;

    // 0x180b6ffde: sub rdi, qword ptr [rbp - 0x88]
    rdi = t187;

    // 0x180b6ffe5: mov rcx, r9
    rcx = v8580;

    // 0x180b70003: imul rsi, r14
    rsi = t188;

    // 0x180b70011: mov r9, rcx
    r9 = v8638;

    // 0x180b70018: add rsi, rcx
    rsi = v8646;

    // 0x180b7001b: mov r11, r10
    r11 = v8590;

    // 0x180b7001e: add r11, rsi
    r11 = v8658;

    // 0x180b70021: add rsi, r13
    rsi = t189;

    // 0x180b70024: sub r13, rdx
    r13 = t190;

    // 0x180b70027: sub r13, r8
    r13 = t191;

    // 0x180b7002a: add rax, r8
    rax = v8607;

    // 0x180b7002d: add r8, rdx
    r8 = t192;

    // 0x180b70030: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6696;

    // 0x180b70034: imul r13, rdi
    r13 = t193;

    // 0x180b70038: add rax, r13
    rax = t194;

    // 0x180b7003b: add r8, r13
    r8 = t195;

    // 0x180b7003e: neg rax
    rax = t196;

    // 0x180b70041: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7081;

    // 0x180b70049: add r8, rax
    r8 = v8730;

    // 0x180b7004c: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2673;

    // 0x180b70064: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4405;

    // 0x180b7008a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v7177;

    // 0x180b70091: or rdx, qword ptr [rbp - 0x38]
    rdx = v8797;

    // 0x180b70095: or rdx, qword ptr [rbp - 0x18]
    rdx = v8799;

    // 0x180b70099: or rdx, rdi
    rdx = t197;

    // 0x180b7009c: mov r13, qword ptr [rbp - 0x40]
    r13 = v4299;

    // 0x180b700a0: or rdx, r13
    rdx = v8813;

    // 0x180b700a3: imul rdx, r8
    rdx = t198;

    // 0x180b700a7: mov r8, rdx
    r8 = v8829;

    // 0x180b700b7: add rdx, r8
    rdx = t199;

    // 0x180b700ce: imul rax, r14
    rax = t200;

    // 0x180b700d6: add r9, rax
    r9 = v8873;

    // 0x180b700d9: imul r11, qword ptr [rbp - 0x10]
    r11 = v8668;

    // 0x180b700de: sub rsi, r11
    rsi = t201;

    // 0x180b700e1: imul rsi, rdi
    rsi = t202;

    // 0x180b700e5: imul r14, r12
    r14 = t203;

    // 0x180b700e9: sub rcx, r11
    rcx = t204;

    // 0x180b700ec: add rcx, r14
    rcx = t205;

    // 0x180b700ef: add r11, r9
    r11 = t206;

    // 0x180b700f2: sub rcx, rsi
    rcx = t207;

    // 0x180b700f5: add r11, rsi
    r11 = t208;

    // 0x180b700fc: add r11, rcx
    r11 = v8941;

    // 0x180b70106: mov eax, dword ptr [rbp - 0xe8]
    rax = t209;

    // 0x180b7010c: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v2995;

    // 0x180b70113: sub rcx, rax
    rcx = t210;

    // 0x180b70116: imul rcx, qword ptr [rbp - 0x140]
    rcx = t211;

    // 0x180b7011e: add rcx, rax
    rcx = t212;

    // 0x180b70128: mov r12, r10
    r12 = v8760;

    // 0x180b7012b: mov rax, qword ptr [rbp - 0x88]
    rax = v3008;

    // 0x180b70132: sub r15, rax
    r15 = t213;

    // 0x180b70135: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8623;

    // 0x180b70139: sub r15, rcx
    r15 = v9012;

    // 0x180b7013c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6709;

    // 0x180b70143: imul r15, r8
    r15 = t214;

    // 0x180b70147: add r15, rcx
    r15 = v9032;

    // 0x180b7014a: add rax, r15
    rax = t215;

    // 0x180b7014d: neg r15
    r15 = t216;

    // 0x180b70154: mov r14, rbx
    r14 = v8746;

    // 0x180b70157: add r15, rax
    r15 = v9044;

    // 0x180b7016b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3911;

    // 0x180b70180: mov rcx, rsi
    rcx = v9087;

    // 0x180b7018e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3555;

    // 0x180b70198: mov r9, qword ptr [rbp - 0x18]
    r9 = v6355;

    // 0x180b7019c: mov rsi, r9
    rsi = v9122;

    // 0x180b701a3: sub rdx, rsi
    rdx = v9108;

    // 0x180b701aa: add rdx, rsi
    rdx = v9126;

    // 0x180b701ad: sub rdi, rdx
    rdi = v9114;

    // 0x180b701b5: add rax, rdx
    rax = v9089;

    // 0x180b701b8: mov r10, qword ptr [rbp - 0x58]
    r10 = v7948;

    // 0x180b701bc: sub r10, rdx
    r10 = v9170;

    // 0x180b701bf: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3021;

    // 0x180b701c6: sub rsi, rdx
    rsi = v9180;

    // 0x180b701c9: mov rdx, r10
    rdx = v9172;

    // 0x180b701cf: add rsi, rcx
    rsi = v9097;

    // 0x180b701d2: add rax, rdi
    rax = v9162;

    // 0x180b701d5: sub rdx, rdi
    rdx = v9192;

    // 0x180b701d8: sub rsi, rdi
    rsi = v9200;

    // 0x180b701db: imul rdx, r8
    rdx = t217;

    // 0x180b701df: mov r10, r8
    r10 = v9030;

    // 0x180b701e2: add rax, rdx
    rax = t218;

    // 0x180b701e5: sub rsi, rdx
    rsi = t219;

    // 0x180b701ec: add rsi, rax
    rsi = v9238;

    // 0x180b701ef: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3047;

    // 0x180b70207: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3034;

    // 0x180b7022d: mov rax, qword ptr [rbp - 0x68]
    rax = v3396;

    // 0x180b7023b: mov r8, qword ptr [rbp - 0x20]
    r8 = v2846;

    // 0x180b70242: mov rdx, rax
    rdx = v9315;

    // 0x180b7026a: mov rax, qword ptr [rbp - 0x168]
    rax = v6007;

    // 0x180b70271: and eax, edx
    rax = t220;

    // 0x180b70273: or eax, r8d
    rax = t221;

    // 0x180b70276: or eax, ebx
    rax = t222;

    // 0x180b70278: imul rdi, rax
    rdi = t223;

    // 0x180b7027c: mul rcx
    rax = t224;
    rdx = t225;

    // 0x180b7027f: add rdx, rdi
    rdx = t226;

    // 0x180b70282: add rax, qword ptr [rbp - 0x198]
    rax = t227;

    // 0x180b70289: adc rdx, qword ptr [rbp - 0x1a0]
    rdx = t228;

    // 0x180b702b2: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2792;

    // 0x180b702d1: add rcx, rax
    rcx = v9519;

    // 0x180b70317: add rdx, rcx
    rdx = v9573;

    // 0x180b7031f: sub rcx, rdx
    rcx = v9569;

    // 0x180b7032c: add rsi, rcx
    rsi = v9595;

    // 0x180b7032f: imul rsi, r10
    rsi = t229;

    // 0x180b70333: sub rcx, rsi
    rcx = t230;

    // 0x180b70340: add rdi, rcx
    rdi = t231;

    // 0x180b70347: add rax, qword ptr [rbp - 0x1c8]
    rax = v2831;

    // 0x180b7034e: add rax, rdx
    rax = v9631;

    // 0x180b70351: add rax, rsi
    rax = t232;

    // 0x180b70354: add rax, rdi
    rax = v9647;

    // 0x180b70361: add rcx, rax
    rcx = t233;

    // 0x180b70364: add rcx, qword ptr [rbp - 0xb0]
    rcx = t234;

    // 0x180b70372: pop rbp
    rbp = v2057;

    // 0x1803dae69: mov rsp, r12
    rsp = v9008;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8193;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7873;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8064;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8406;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8521;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8752;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8953;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8989;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9066;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9258;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t235;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v9735;

    // 0x180185f4a: mov rdi, rcx
    rdi = v9721;

    // 0x180185f57: mov r15, rcx
    r15 = v9721;

    // 0x180185f5a: imul r15, r14
    r15 = t236;

    // 0x180185f5e: mov r13, r15
    r13 = v9886;

    // 0x180185f61: shr r13, 0x20
    r13 = t237;

    // 0x180185f65: mov rbx, r15
    rbx = v9886;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t238;

    // 0x180185f6c: mov r12, r13
    r12 = v9892;

    // 0x180185f6f: mov ecx, ebx
    rcx = t239;

    // 0x180185f71: shr r12, cl
    r12 = t240;

    // 0x180185f74: xor r12, r15
    r12 = t241;

    // 0x180185f77: imul r12, r14
    r12 = t242;

    // 0x180185f7b: xor r12, rdi
    r12 = t243;

    // 0x180185f7e: shl rsi, 9
    rsi = t244;

    // 0x180185f82: or rsi, r8
    rsi = t245;

    // 0x180185f97: mov ecx, ebx
    rcx = t246;

    // 0x180185f99: shr r13, cl
    r13 = t247;

    // 0x180185f9c: xor r15, r13
    r15 = t248;

    // 0x180185f9f: imul r15, r14
    r15 = t249;

    // 0x180185fa3: xor r15, rdi
    r15 = t250;

    // 0x180185fb0: imul rax, r12
    rax = t251;

    // 0x180185fbb: neg rax
    rax = t252;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t253;

    // 0x180185fd7: neg rax
    rax = t254;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t255;

    // 0x180185ff3: neg rax
    rax = t256;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t257;

    // 0x18018600f: neg rax
    rax = t258;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t259;

    // 0x18018602e: xor r8, rdi
    r8 = t260;

    // 0x180186031: xor r8, rax
    r8 = t261;

    // 0x18018603e: imul rax, r12
    rax = t262;

    // 0x180186049: sub r9, rax
    r9 = t263;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t271;
    *(uint8_t*)0x7fff001fee7e = t272;
    *(uint8_t*)0x7fff001fee7d = t273;
    *(uint8_t*)0x7fff001fee7c = t274;
    *(uint8_t*)0x7fff001fee7b = t275;
    *(uint8_t*)0x7fff001fee7a = t276;
    *(uint8_t*)0x7fff001fee79 = t277;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t285;
    *(uint8_t*)0x7fff001feebe = t286;
    *(uint8_t*)0x7fff001feebd = t287;
    *(uint8_t*)0x7fff001feebc = t288;
    *(uint8_t*)0x7fff001feebb = t289;
    *(uint8_t*)0x7fff001feeba = t290;
    *(uint8_t*)0x7fff001feeb9 = t291;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t292;
    *(uint8_t*)0x7fff001feec6 = t293;
    *(uint8_t*)0x7fff001feec5 = t294;
    *(uint8_t*)0x7fff001feec4 = t295;
    *(uint8_t*)0x7fff001feec3 = t296;
    *(uint8_t*)0x7fff001feec2 = t297;
    *(uint8_t*)0x7fff001feec1 = t298;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t299;
    *(uint8_t*)0x7fff001feee6 = t300;
    *(uint8_t*)0x7fff001feee5 = t301;
    *(uint8_t*)0x7fff001feee4 = t302;
    *(uint8_t*)0x7fff001feee3 = t303;
    *(uint8_t*)0x7fff001feee2 = t304;
    *(uint8_t*)0x7fff001feee1 = t305;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t306;
    *(uint8_t*)0x7fff001feefe = t307;
    *(uint8_t*)0x7fff001feefd = t308;
    *(uint8_t*)0x7fff001feefc = t309;
    *(uint8_t*)0x7fff001feefb = t310;
    *(uint8_t*)0x7fff001feefa = t311;
    *(uint8_t*)0x7fff001feef9 = t312;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t313;
    *(uint8_t*)0x7fff001fef0e = t314;
    *(uint8_t*)0x7fff001fef0d = t315;
    *(uint8_t*)0x7fff001fef0c = t316;
    *(uint8_t*)0x7fff001fef0b = t317;
    *(uint8_t*)0x7fff001fef0a = t318;
    *(uint8_t*)0x7fff001fef09 = t319;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t320;
    *(uint8_t*)0x7fff001fef36 = t321;
    *(uint8_t*)0x7fff001fef35 = t322;
    *(uint8_t*)0x7fff001fef34 = t323;
    *(uint8_t*)0x7fff001fef33 = t324;
    *(uint8_t*)0x7fff001fef32 = t325;
    *(uint8_t*)0x7fff001fef31 = t326;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t327;
    *(uint8_t*)0x7fff001fef66 = t328;
    *(uint8_t*)0x7fff001fef65 = t329;
    *(uint8_t*)0x7fff001fef64 = t330;
    *(uint8_t*)0x7fff001fef63 = t331;
    *(uint8_t*)0x7fff001fef62 = t332;
    *(uint8_t*)0x7fff001fef61 = t333;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t334;
    *(uint8_t*)0x7fff001fef7e = t335;
    *(uint8_t*)0x7fff001fef7d = t336;
    *(uint8_t*)0x7fff001fef7c = t337;
    *(uint8_t*)0x7fff001fef7b = t338;
    *(uint8_t*)0x7fff001fef7a = t339;
    *(uint8_t*)0x7fff001fef79 = t340;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t341;
    *(uint8_t*)0x7fff001fefbe = t342;
    *(uint8_t*)0x7fff001fefbd = t343;
    *(uint8_t*)0x7fff001fefbc = t344;
    *(uint8_t*)0x7fff001fefbb = t345;
    *(uint8_t*)0x7fff001fefba = t346;
    *(uint8_t*)0x7fff001fefb9 = t347;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dc3c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b49ff7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b4a008: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b6ede5: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b6edf4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xb5;
    *(uint8_t*)0x7fff001fed3e = 0x29;
    *(uint8_t*)0x7fff001fed3d = 0x80;
    *(uint8_t*)0x7fff001fed3c = 0xa1;
    *(uint8_t*)0x7fff001fed3b = 0x42;
    *(uint8_t*)0x7fff001fed3a = 0xf0;
    *(uint8_t*)0x7fff001fed39 = 0x13;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x180b6ee00: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t348;
    *(uint8_t*)0x7fff001fedb6 = t349;
    *(uint8_t*)0x7fff001fedb5 = t350;
    *(uint8_t*)0x7fff001fedb4 = t351;
    *(uint8_t*)0x7fff001fedb3 = t352;
    *(uint8_t*)0x7fff001fedb2 = t353;
    *(uint8_t*)0x7fff001fedb1 = t354;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x180b6ee09: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t355;
    *(uint8_t*)0x7fff001fede6 = t356;
    *(uint8_t*)0x7fff001fede5 = t357;
    *(uint8_t*)0x7fff001fede4 = t358;
    *(uint8_t*)0x7fff001fede3 = t359;
    *(uint8_t*)0x7fff001fede2 = t360;
    *(uint8_t*)0x7fff001fede1 = t361;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x180b6ee12: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x7f;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xb6;
    *(uint64_t*)0x7fff001fec68 = v2831;

    // 0x180b6ee42: cmp r13, rax
    *(bytes<0>*)<sym> = 0x24005e02da2b2cb8;

    // 0x180b6ee71: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t362;
    *(uint8_t*)0x7fff001fedbe = t363;
    *(uint8_t*)0x7fff001fedbd = t364;
    *(uint8_t*)0x7fff001fedbc = t365;
    *(uint8_t*)0x7fff001fedbb = t366;
    *(uint8_t*)0x7fff001fedba = t367;
    *(uint8_t*)0x7fff001fedb9 = t368;
    *(uint64_t*)0x7fff001fedb8 = v2910;

    // 0x180b6ee87: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t369;
    *(uint8_t*)0x7fff001fed4e = t370;
    *(uint8_t*)0x7fff001fed4d = t371;
    *(uint8_t*)0x7fff001fed4c = t372;
    *(uint8_t*)0x7fff001fed4b = t373;
    *(uint8_t*)0x7fff001fed4a = t374;
    *(uint8_t*)0x7fff001fed49 = t375;
    *(uint64_t*)0x7fff001fed48 = v2943;

    // 0x180b6ee96: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t376;
    *(uint8_t*)0x7fff001fed46 = t377;
    *(uint8_t*)0x7fff001fed45 = t378;
    *(uint8_t*)0x7fff001fed44 = t379;
    *(uint8_t*)0x7fff001fed43 = t380;
    *(uint8_t*)0x7fff001fed42 = t381;
    *(uint8_t*)0x7fff001fed41 = t382;
    *(uint64_t*)0x7fff001fed40 = v2956;

    // 0x180b6eea5: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t383;
    *(uint8_t*)0x7fff001fedc6 = t384;
    *(uint8_t*)0x7fff001fedc5 = t385;
    *(uint8_t*)0x7fff001fedc4 = t386;
    *(uint8_t*)0x7fff001fedc3 = t387;
    *(uint8_t*)0x7fff001fedc2 = t388;
    *(uint8_t*)0x7fff001fedc1 = t389;
    *(uint64_t*)0x7fff001fedc0 = v2969;

    // 0x180b6eeb1: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t390;
    *(uint8_t*)0x7fff001fec8e = t391;
    *(uint8_t*)0x7fff001fec8d = t392;
    *(uint8_t*)0x7fff001fec8c = t393;
    *(uint8_t*)0x7fff001fec8b = t394;
    *(uint8_t*)0x7fff001fec8a = t395;
    *(uint8_t*)0x7fff001fec89 = t396;
    *(uint64_t*)0x7fff001fec88 = v2982;

    // 0x180b6eec0: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = t397;
    *(uint8_t*)0x7fff001fec86 = t398;
    *(uint8_t*)0x7fff001fec85 = t399;
    *(uint8_t*)0x7fff001fec84 = t400;
    *(uint8_t*)0x7fff001fec83 = t401;
    *(uint8_t*)0x7fff001fec82 = t402;
    *(uint8_t*)0x7fff001fec81 = t403;
    *(uint64_t*)0x7fff001fec80 = v2995;

    // 0x180b6eecf: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t404;
    *(uint8_t*)0x7fff001fedae = t405;
    *(uint8_t*)0x7fff001fedad = t406;
    *(uint8_t*)0x7fff001fedac = t407;
    *(uint8_t*)0x7fff001fedab = t408;
    *(uint8_t*)0x7fff001fedaa = t409;
    *(uint8_t*)0x7fff001feda9 = t410;
    *(uint64_t*)0x7fff001feda8 = v3008;

    // 0x180b6eede: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3021;

    // 0x180b6eeed: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3034;

    // 0x180b6eefc: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3047;

    // 0x180b6ef0d: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed27 = t376;
    *(uint8_t*)0x7fff001fed26 = t377;
    *(uint8_t*)0x7fff001fed25 = t378;
    *(uint8_t*)0x7fff001fed24 = t379;
    *(uint8_t*)0x7fff001fed23 = t380;
    *(uint8_t*)0x7fff001fed22 = t381;
    *(uint8_t*)0x7fff001fed21 = t382;
    *(uint64_t*)0x7fff001fed20 = v2956;

    // 0x180b6ef45: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fed27 = t383;
    *(uint8_t*)0x7fff001fed26 = t384;
    *(uint8_t*)0x7fff001fed25 = t385;
    *(uint8_t*)0x7fff001fed24 = t386;
    *(uint8_t*)0x7fff001fed23 = t387;
    *(uint8_t*)0x7fff001fed22 = t388;
    *(uint8_t*)0x7fff001fed21 = t389;
    *(uint64_t*)0x7fff001fed20 = v2969;

    // 0x180b6ef7d: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fed27 = t404;
    *(uint8_t*)0x7fff001fed26 = t405;
    *(uint8_t*)0x7fff001fed25 = t406;
    *(uint8_t*)0x7fff001fed24 = t407;
    *(uint8_t*)0x7fff001fed23 = t408;
    *(uint8_t*)0x7fff001fed22 = t409;
    *(uint8_t*)0x7fff001fed21 = t410;
    *(uint64_t*)0x7fff001fed20 = v3008;

    // 0x180b6efb5: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001fed27 = t348;
    *(uint8_t*)0x7fff001fed26 = t349;
    *(uint8_t*)0x7fff001fed25 = t350;
    *(uint8_t*)0x7fff001fed24 = t351;
    *(uint8_t*)0x7fff001fed23 = t352;
    *(uint8_t*)0x7fff001fed22 = t353;
    *(uint8_t*)0x7fff001fed21 = t354;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x180b6efed: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001fed27 = t397;
    *(uint8_t*)0x7fff001fed26 = t398;
    *(uint8_t*)0x7fff001fed25 = t399;
    *(uint8_t*)0x7fff001fed24 = t400;
    *(uint8_t*)0x7fff001fed23 = t401;
    *(uint8_t*)0x7fff001fed22 = t402;
    *(uint8_t*)0x7fff001fed21 = t403;
    *(uint64_t*)0x7fff001fed20 = v2995;

    // 0x180b6f02b: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0xfb;
    *(uint8_t*)0x7fff001fee16 = 0x96;
    *(uint8_t*)0x7fff001fee15 = 0x35;
    *(uint8_t*)0x7fff001fee14 = 0xd7;
    *(uint8_t*)0x7fff001fee13 = 0x55;
    *(uint8_t*)0x7fff001fee12 = 0xaf;
    *(uint8_t*)0x7fff001fee11 = 0x5e;
    *(uint64_t*)0x7fff001fee10 = v2846;

    // 0x180b6f043: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed20 = v3388;

    // 0x180b6f08d: cmp rcx, 0xc
    *(bytes<0>*)<sym> = t411;

    // 0x180b6f091: adc edx, 0
    *(bytes<0>*)<sym> = t412;

    // 0x180b6f09e: mov qword ptr [rdi + rsi], rax
    *(uint64_t*)0x7fff001fed20 = v3358;

    // 0x180b6f0b2: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3396;

    // 0x180b6f130: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x180b6f163: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3644;

    // 0x180b6f174: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x180b6f1b9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7f377500c78b67c4;

    // 0x180b6f1c4: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180b6f1ca: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3863;

    // 0x180b6f24d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x5e;
    *(uint8_t*)0x7fff001fed52 = 0x6b;
    *(uint8_t*)0x7fff001fed51 = 0xe9;
    *(uint64_t*)0x7fff001fed50 = v3911;

    // 0x180b6f286: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4009;

    // 0x180b6f2a9: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4139;

    // 0x180b6f2ee: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4226;

    // 0x180b6f302: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x5e;
    *(uint8_t*)0x7fff001fed7a = 0x6b;
    *(uint8_t*)0x7fff001fed79 = 0xe9;
    *(uint64_t*)0x7fff001fed78 = v3555;

    // 0x180b6f329: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4299;

    // 0x180b6f3af: cmp r8, r11
    *(bytes<0>*)<sym> = 0xfffffff0ffe01000;

    // 0x180b6f3c0: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v4405;

    // 0x180b6f3ca: cmp r8, 0x50
    *(bytes<0>*)<sym> = 0xfa2e732d1;

    // 0x180b6f3da: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x76;
    *(uint8_t*)0x7fff001fed66 = 0x6d;
    *(uint8_t*)0x7fff001fed65 = 0x82;
    *(uint8_t*)0x7fff001fed64 = 0xdf;
    *(uint8_t*)0x7fff001fed63 = 0xa2;
    *(uint8_t*)0x7fff001fed62 = 0xe7;
    *(uint8_t*)0x7fff001fed61 = 0x33;
    *(uint64_t*)0x7fff001fed60 = v4531;

    // 0x180b6f3fb: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x180b6f436: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0xd1;
    *(uint8_t*)0x7fff001feca6 = 0xf8;
    *(uint8_t*)0x7fff001feca5 = 0xb3;
    *(uint8_t*)0x7fff001feca4 = 0x64;
    *(uint8_t*)0x7fff001feca3 = 0xc1;
    *(uint8_t*)0x7fff001feca2 = 0x38;
    *(uint8_t*)0x7fff001feca1 = 0x62;
    *(uint64_t*)0x7fff001feca0 = v4648;

    // 0x180b6f44d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x7b;
    *(uint8_t*)0x7fff001fec9e = 0x72;
    *(uint8_t*)0x7fff001fec9d = 0xea;
    *(uint8_t*)0x7fff001fec9c = 0xf2;
    *(uint8_t*)0x7fff001fec9b = 0x1d;
    *(uint8_t*)0x7fff001fec9a = 0xcb;
    *(uint8_t*)0x7fff001fec99 = 0xf9;
    *(uint64_t*)0x7fff001fec98 = v4675;

    // 0x180b6f458: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4694;

    // 0x180b6f475: cmp r10, r11
    *(bytes<0>*)<sym> = 0x60;

    // 0x180b6f489: movdqu xmmword ptr [r8 + r14], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7b72eaf21dcbf96a;

    // 0x180b6f4d2: mov qword ptr [r9 + rcx], r8
    *(uint8_t*)0x7fff001fed27 = 0x78;
    *(uint8_t*)0x7fff001fed26 = 0xcc;
    *(uint8_t*)0x7fff001fed25 = 0xa9;
    *(uint8_t*)0x7fff001fed24 = 0x16;
    *(uint8_t*)0x7fff001fed23 = 0x61;
    *(uint8_t*)0x7fff001fed22 = 0xac;
    *(uint8_t*)0x7fff001fed21 = 0x9;
    *(uint64_t*)0x7fff001fed20 = v4849;

    // 0x180b6f511: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4913;

    // 0x180b6f52f: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t413;
    *(uint8_t*)0x7fff001fee1e = t414;
    *(uint8_t*)0x7fff001fee1d = t415;
    *(uint8_t*)0x7fff001fee1c = t416;
    *(uint8_t*)0x7fff001fee1b = t417;
    *(uint8_t*)0x7fff001fee1a = t418;
    *(uint8_t*)0x7fff001fee19 = t419;
    *(uint64_t*)0x7fff001fee18 = v4953;

    // 0x180b6f56b: mov r13d, edi
    *(bytes<0>*)<sym> = t420;

    // 0x180b6f571: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4976;

    // 0x180b6f57b: and edx, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x180b6f57f: cmp r9d, edx
    *(bytes<0>*)<sym> = t422;

    // 0x180b6f588: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b6f58f: add r8d, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x180b6f59e: and r12d, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x180b6f5a1: add r13d, 0x1000
    *(bytes<0>*)<sym> = t425;

    // 0x180b6f5a8: and r13d, ebx
    *(bytes<0>*)<sym> = t426;

    // 0x180b6f5ab: cmp r13d, edx
    *(bytes<0>*)<sym> = t427;

    // 0x180b6f5b1: adc r13d, 0
    *(bytes<0>*)<sym> = t428;

    // 0x180b6f5b5: and r13d, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x180b6f5c0: cmp eax, r12d
    *(bytes<0>*)<sym> = t430;

    // 0x180b6f5c6: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t424;

    // 0x180b6f5d6: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b6f5ea: cmp r13d, r12d
    *(bytes<0>*)<sym> = t431;

    // 0x180b6f5ed: mov r14d, ecx
    *(bytes<0>*)<sym> = t432;

    // 0x180b6f613: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t433;
    *(uint8_t*)0x7fff001fedde = t434;
    *(uint8_t*)0x7fff001feddd = t435;
    *(uint8_t*)0x7fff001feddc = t436;
    *(uint8_t*)0x7fff001feddb = t437;
    *(uint8_t*)0x7fff001fedda = t438;
    *(uint8_t*)0x7fff001fedd9 = t439;
    *(uint64_t*)0x7fff001fedd8 = v5318;

    // 0x180b6f624: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t440;
    *(uint8_t*)0x7fff001fece6 = t441;
    *(uint8_t*)0x7fff001fece5 = t442;
    *(uint8_t*)0x7fff001fece4 = t443;
    *(uint8_t*)0x7fff001fece3 = t444;
    *(uint8_t*)0x7fff001fece2 = t445;
    *(uint8_t*)0x7fff001fece1 = t446;
    *(uint64_t*)0x7fff001fece0 = v5342;

    // 0x180b6f63a: mov eax, esi
    *(bytes<0>*)<sym> = t447;

    // 0x180b6f63f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t448;
    *(uint8_t*)0x7fff001fecbe = t449;
    *(uint8_t*)0x7fff001fecbd = t450;
    *(uint8_t*)0x7fff001fecbc = t451;
    *(uint8_t*)0x7fff001fecbb = t452;
    *(uint8_t*)0x7fff001fecba = t453;
    *(uint8_t*)0x7fff001fecb9 = t454;
    *(uint64_t*)0x7fff001fecb8 = v5379;

    // 0x180b6f64b: and eax, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x180b6f64d: mov esi, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x180b6f650: and esi, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x180b6f652: add r8d, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x180b6f655: and r8d, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x180b6f658: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t459;
    *(uint8_t*)0x7fff001fecb6 = t460;
    *(uint8_t*)0x7fff001fecb5 = t461;
    *(uint8_t*)0x7fff001fecb4 = t462;
    *(uint8_t*)0x7fff001fecb3 = t463;
    *(uint8_t*)0x7fff001fecb2 = t464;
    *(uint8_t*)0x7fff001fecb1 = t465;
    *(uint64_t*)0x7fff001fecb0 = v5433;

    // 0x180b6f662: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b6f66c: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5468;

    // 0x180b6f673: lea esi, [r15 + r12]
    *(bytes<0>*)<sym> = t466;

    // 0x180b6f677: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t467;
    *(uint8_t*)0x7fff001fecae = t468;
    *(uint8_t*)0x7fff001fecad = t469;
    *(uint8_t*)0x7fff001fecac = t470;
    *(uint8_t*)0x7fff001fecab = t471;
    *(uint8_t*)0x7fff001fecaa = t472;
    *(uint8_t*)0x7fff001feca9 = t473;
    *(uint64_t*)0x7fff001feca8 = v5488;

    // 0x180b6f67e: and esi, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x180b6f680: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = t475;
    *(uint8_t*)0x7fff001fed92 = t476;
    *(uint8_t*)0x7fff001fed91 = t477;
    *(uint8_t*)0x7fff001fed90 = t478;
    *(uint32_t*)0x7fff001fed90 = v5501;

    // 0x180b6f686: cmp eax, esi
    *(bytes<0>*)<sym> = t479;

    // 0x180b6f688: seta byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t480;
    *(uint8_t*)0x7fff001fee2f = t480;

    // 0x180b6f68c: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b6f69e: movzx eax, cl
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x180b6f79c: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5842;

    // 0x180b6f7a3: lea edx, [r10 + r11]
    *(bytes<0>*)<sym> = t483;

    // 0x180b6f7a7: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = t484;
    *(uint8_t*)0x7fff001fed9e = t485;
    *(uint8_t*)0x7fff001fed9d = t486;
    *(uint8_t*)0x7fff001fed9c = t487;
    *(uint32_t*)0x7fff001fed9c = v5860;

    // 0x180b6f7b5: mov edx, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x180b6f812: movzx ecx, bl
    *(bytes<0>*)<sym> = t489;

    // 0x180b6f820: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t490;
    *(uint8_t*)0x7fff001fecce = t491;
    *(uint8_t*)0x7fff001feccd = t492;
    *(uint8_t*)0x7fff001feccc = t493;
    *(uint8_t*)0x7fff001feccb = t494;
    *(uint8_t*)0x7fff001fecca = t495;
    *(uint8_t*)0x7fff001fecc9 = t496;
    *(uint64_t*)0x7fff001fecc8 = v6007;

    // 0x180b6f8b1: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180b6f8f1: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180b6f92f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc62814f6748294f0;

    // 0x180b6f93a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180b6f943: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6355;

    // 0x180b6fa5a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6681;

    // 0x180b6fa5e: movzx eax, bl
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x180b6fa61: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t499;
    *(uint8_t*)0x7fff001fee06 = t500;
    *(uint8_t*)0x7fff001fee05 = t501;
    *(uint8_t*)0x7fff001fee04 = t502;
    *(uint8_t*)0x7fff001fee03 = t503;
    *(uint8_t*)0x7fff001fee02 = t504;
    *(uint8_t*)0x7fff001fee01 = t505;
    *(uint64_t*)0x7fff001fee00 = v6696;

    // 0x180b6fa68: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t506;
    *(uint8_t*)0x7fff001fed8e = t507;
    *(uint8_t*)0x7fff001fed8d = t508;
    *(uint8_t*)0x7fff001fed8c = t509;
    *(uint8_t*)0x7fff001fed8b = t510;
    *(uint8_t*)0x7fff001fed8a = t511;
    *(uint8_t*)0x7fff001fed89 = t512;
    *(uint64_t*)0x7fff001fed88 = v6709;

    // 0x180b6fa82: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x85526cf6c1b79a8f;

    // 0x180b6fa88: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x180b6faca: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdf5c28bfe62dfc46;

    // 0x180b6fad1: mov dword ptr [rbp - 0x98], r8d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180b6fb1b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x12f98069f3d06b7c;

    // 0x180b6fb24: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180b6fb56: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x68;
    *(uint8_t*)0x7fff001fecde = 0x58;
    *(uint8_t*)0x7fff001fecdd = 0x87;
    *(uint8_t*)0x7fff001fecdc = 0xf1;
    *(uint8_t*)0x7fff001fecdb = 0x7b;
    *(uint8_t*)0x7fff001fecda = 0xec;
    *(uint8_t*)0x7fff001fecd9 = 0x7a;
    *(uint64_t*)0x7fff001fecd8 = v6999;

    // 0x180b6fb9a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7081;

    // 0x180b6fba1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t513;
    *(uint8_t*)0x7fff001fed86 = t514;
    *(uint8_t*)0x7fff001fed85 = t515;
    *(uint8_t*)0x7fff001fed84 = t516;
    *(uint8_t*)0x7fff001fed83 = t517;
    *(uint8_t*)0x7fff001fed82 = t518;
    *(uint8_t*)0x7fff001fed81 = t519;
    *(uint64_t*)0x7fff001fed80 = v7105;

    // 0x180b6fbd1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7177;

    // 0x180b6fbe5: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x180b6fc32: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t520;
    *(uint8_t*)0x7fff001fed06 = t521;
    *(uint8_t*)0x7fff001fed05 = t522;
    *(uint8_t*)0x7fff001fed04 = t523;
    *(uint8_t*)0x7fff001fed03 = t524;
    *(uint8_t*)0x7fff001fed02 = t525;
    *(uint8_t*)0x7fff001fed01 = t526;
    *(uint64_t*)0x7fff001fed00 = v7299;

    // 0x180b6fc3c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t527;
    *(uint8_t*)0x7fff001fecf6 = t528;
    *(uint8_t*)0x7fff001fecf5 = t529;
    *(uint8_t*)0x7fff001fecf4 = t530;
    *(uint8_t*)0x7fff001fecf3 = t531;
    *(uint8_t*)0x7fff001fecf2 = t532;
    *(uint8_t*)0x7fff001fecf1 = t533;
    *(uint64_t*)0x7fff001fecf0 = v7317;

    // 0x180b6fc4d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t534;
    *(uint8_t*)0x7fff001fedb6 = t535;
    *(uint8_t*)0x7fff001fedb5 = t536;
    *(uint8_t*)0x7fff001fedb4 = t537;
    *(uint8_t*)0x7fff001fedb3 = t538;
    *(uint8_t*)0x7fff001fedb2 = t539;
    *(uint8_t*)0x7fff001fedb1 = t540;
    *(uint64_t*)0x7fff001fedb0 = v7341;

    // 0x180b6fc5f: and r8d, 0xcc4d718
    *(bytes<0>*)<sym> = t541;

    // 0x180b6fc68: cmp rsi, rdx
    *(bytes<0>*)<sym> = t542;

    // 0x180b6fc6e: or ebx, r8d
    *(bytes<0>*)<sym> = t543;

    // 0x180b6fc71: cmp rdx, rdi
    *(bytes<0>*)<sym> = t544;

    // 0x180b6fc80: adc ecx, 0
    *(bytes<0>*)<sym> = t545;

    // 0x180b6fc83: sub ecx, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x180b6fc85: add ecx, 0x6626b8c
    *(bytes<0>*)<sym> = t547;

    // 0x180b6fca3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7479;

    // 0x180b6fcae: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7499;

    // 0x180b6fcdb: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7421;

    // 0x180b6fcec: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180b6fcf3: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180b6fd0f: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b6fd24: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b6fd31: lea edx, [rdx + rax + 0x27]
    *(bytes<0>*)<sym> = t548;

    // 0x180b6fd71: and eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t549;

    // 0x180b6fde8: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x2f;
    *(uint8_t*)0x7fff001fedde = 0xa9;
    *(uint8_t*)0x7fff001feddd = 0x9c;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x15;
    *(uint8_t*)0x7fff001fedda = 0x19;
    *(uint8_t*)0x7fff001fedd9 = 0x73;
    *(uint64_t*)0x7fff001fedd8 = v7948;

    // 0x180b6fe73: and edx, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x180b6fe7d: cmp edx, r11d
    *(bytes<0>*)<sym> = t551;

    // 0x180b6fe87: adc r14d, dword ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = t552;

    // 0x180b6fe8e: and r12d, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x180b6fe98: cmp r12d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t554;

    // 0x180b6fead: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t555;
    *(uint8_t*)0x7fff001fee46 = t556;
    *(uint8_t*)0x7fff001fee45 = t557;
    *(uint8_t*)0x7fff001fee44 = t558;
    *(uint8_t*)0x7fff001fee43 = t559;
    *(uint8_t*)0x7fff001fee42 = t560;
    *(uint8_t*)0x7fff001fee41 = t561;
    *(uint64_t*)0x7fff001fee40 = v8180;

    // 0x180b6feb5: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t562;
    *(uint8_t*)0x7fff001fee4e = t563;
    *(uint8_t*)0x7fff001fee4d = t564;
    *(uint8_t*)0x7fff001fee4c = t565;
    *(uint8_t*)0x7fff001fee4b = t566;
    *(uint8_t*)0x7fff001fee4a = t567;
    *(uint8_t*)0x7fff001fee49 = t568;
    *(uint64_t*)0x7fff001fee48 = v8193;

    // 0x180b6feba: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t569;
    *(uint8_t*)0x7fff001fee7e = t570;
    *(uint8_t*)0x7fff001fee7d = t571;
    *(uint8_t*)0x7fff001fee7c = t572;
    *(uint8_t*)0x7fff001fee7b = t573;
    *(uint8_t*)0x7fff001fee7a = t574;
    *(uint8_t*)0x7fff001fee79 = t575;
    *(uint64_t*)0x7fff001fee78 = v7873;

    // 0x180b6fecc: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t576;
    *(uint8_t*)0x7fff001feebe = t577;
    *(uint8_t*)0x7fff001feebd = t578;
    *(uint8_t*)0x7fff001feebc = t579;
    *(uint8_t*)0x7fff001feebb = t580;
    *(uint8_t*)0x7fff001feeba = t581;
    *(uint8_t*)0x7fff001feeb9 = t582;
    *(uint64_t*)0x7fff001feeb8 = v8064;

    // 0x180b6fed1: movzx ecx, cl
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x180b6fefc: movzx ecx, byte ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t585;

    // 0x180b6ff41: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t586;
    *(uint8_t*)0x7fff001feec6 = t587;
    *(uint8_t*)0x7fff001feec5 = t588;
    *(uint8_t*)0x7fff001feec4 = t589;
    *(uint8_t*)0x7fff001feec3 = t590;
    *(uint8_t*)0x7fff001feec2 = t591;
    *(uint8_t*)0x7fff001feec1 = t592;
    *(uint64_t*)0x7fff001feec0 = v8406;

    // 0x180b6ff91: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t593;
    *(uint8_t*)0x7fff001feee6 = t594;
    *(uint8_t*)0x7fff001feee5 = t595;
    *(uint8_t*)0x7fff001feee4 = t596;
    *(uint8_t*)0x7fff001feee3 = t597;
    *(uint8_t*)0x7fff001feee2 = t598;
    *(uint8_t*)0x7fff001feee1 = t599;
    *(uint64_t*)0x7fff001feee0 = v8521;

    // 0x180b6ffec: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8623;

    // 0x180b70053: mov qword ptr [r10 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t600;
    *(uint8_t*)0x7fff001feefe = t601;
    *(uint8_t*)0x7fff001feefd = t602;
    *(uint8_t*)0x7fff001feefc = t603;
    *(uint8_t*)0x7fff001feefb = t604;
    *(uint8_t*)0x7fff001feefa = t605;
    *(uint8_t*)0x7fff001feef9 = t606;
    *(uint64_t*)0x7fff001feef8 = v8752;

    // 0x180b700ba: mov qword ptr [r10 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t607;
    *(uint8_t*)0x7fff001fef06 = t608;
    *(uint8_t*)0x7fff001fef05 = t609;
    *(uint8_t*)0x7fff001fef04 = t610;
    *(uint8_t*)0x7fff001fef03 = t611;
    *(uint8_t*)0x7fff001fef02 = t612;
    *(uint8_t*)0x7fff001fef01 = t613;
    *(uint64_t*)0x7fff001fef00 = v8845;

    // 0x180b700ff: mov qword ptr [r10 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t614;
    *(uint8_t*)0x7fff001fef0e = t615;
    *(uint8_t*)0x7fff001fef0d = t616;
    *(uint8_t*)0x7fff001fef0c = t617;
    *(uint8_t*)0x7fff001fef0b = t618;
    *(uint8_t*)0x7fff001fef0a = t619;
    *(uint8_t*)0x7fff001fef09 = t620;
    *(uint64_t*)0x7fff001fef08 = v8953;

    // 0x180b70106: mov eax, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t621;

    // 0x180b70121: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t622;
    *(uint8_t*)0x7fff001fef36 = t623;
    *(uint8_t*)0x7fff001fef35 = t624;
    *(uint8_t*)0x7fff001fef34 = t625;
    *(uint8_t*)0x7fff001fef33 = t626;
    *(uint8_t*)0x7fff001fef32 = t627;
    *(uint8_t*)0x7fff001fef31 = t628;
    *(uint64_t*)0x7fff001fef30 = v8989;

    // 0x180b7015a: mov qword ptr [r10 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t629;
    *(uint8_t*)0x7fff001fef66 = t630;
    *(uint8_t*)0x7fff001fef65 = t631;
    *(uint8_t*)0x7fff001fef64 = t632;
    *(uint8_t*)0x7fff001fef63 = t633;
    *(uint8_t*)0x7fff001fef62 = t634;
    *(uint8_t*)0x7fff001fef61 = t635;
    *(uint64_t*)0x7fff001fef60 = v9066;

    // 0x180b70271: and eax, edx
    *(bytes<0>*)<sym> = t636;

    // 0x180b70273: or eax, r8d
    *(bytes<0>*)<sym> = t637;

    // 0x180b70276: or eax, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x180b70290: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t639;
    *(uint8_t*)0x7fff001fefb6 = t640;
    *(uint8_t*)0x7fff001fefb5 = t641;
    *(uint8_t*)0x7fff001fefb4 = t642;
    *(uint8_t*)0x7fff001fefb3 = t643;
    *(uint8_t*)0x7fff001fefb2 = t644;
    *(uint8_t*)0x7fff001fefb1 = t645;
    *(uint64_t*)0x7fff001fefb0 = v9258;

    // 0x180b70298: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t646;
    *(uint8_t*)0x7fff001fefce = t647;
    *(uint8_t*)0x7fff001fefcd = t648;
    *(uint8_t*)0x7fff001fefcc = t649;
    *(uint8_t*)0x7fff001fefcb = t650;
    *(uint8_t*)0x7fff001fefca = t651;
    *(uint8_t*)0x7fff001fefc9 = t652;
    *(uint64_t*)0x7fff001fefc8 = v9454;

    // 0x180b702a0: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t653;
    *(uint8_t*)0x7fff001fefc6 = t654;
    *(uint8_t*)0x7fff001fefc5 = t655;
    *(uint8_t*)0x7fff001fefc4 = t656;
    *(uint8_t*)0x7fff001fefc3 = t657;
    *(uint8_t*)0x7fff001fefc2 = t658;
    *(uint8_t*)0x7fff001fefc1 = t659;
    *(uint64_t*)0x7fff001fefc0 = v9446;

    // 0x180b702d4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9521;

    // 0x180b702e9: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9542;

    // 0x1803dae6c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x1803dae71;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t660;

    // 0x1803dae79: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xae;
    *(uint64_t*)0x7fff001feff8 = 0x1803dae7e;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t661;
    *(uint8_t*)0x7fff001feff6 = t662;
    *(uint8_t*)0x7fff001feff5 = t663;
    *(uint8_t*)0x7fff001feff4 = t664;
    *(uint8_t*)0x7fff001feff3 = t665;
    *(uint8_t*)0x7fff001feff2 = t666;
    *(uint8_t*)0x7fff001feff1 = t667;
    *(uint64_t*)0x7fff001feff0 = v9729;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t668;
    *(uint8_t*)0x7fff001fefee = t669;
    *(uint8_t*)0x7fff001fefed = t670;
    *(uint8_t*)0x7fff001fefec = t671;
    *(uint8_t*)0x7fff001fefeb = t672;
    *(uint8_t*)0x7fff001fefea = t673;
    *(uint8_t*)0x7fff001fefe9 = t674;
    *(uint64_t*)0x7fff001fefe8 = v9733;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t675;
    *(uint8_t*)0x7fff001fefe6 = t676;
    *(uint8_t*)0x7fff001fefe5 = t677;
    *(uint8_t*)0x7fff001fefe4 = t678;
    *(uint8_t*)0x7fff001fefe3 = t679;
    *(uint8_t*)0x7fff001fefe2 = t680;
    *(uint8_t*)0x7fff001fefe1 = t681;
    *(uint64_t*)0x7fff001fefe0 = v9753;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9743;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t682;
    *(uint8_t*)0x7fff001fefd6 = t683;
    *(uint8_t*)0x7fff001fefd5 = t684;
    *(uint8_t*)0x7fff001fefd4 = t685;
    *(uint8_t*)0x7fff001fefd3 = t686;
    *(uint8_t*)0x7fff001fefd2 = t687;
    *(uint8_t*)0x7fff001fefd1 = t688;
    *(uint64_t*)0x7fff001fefd0 = v9749;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t689;
    *(uint8_t*)0x7fff001fefce = t690;
    *(uint8_t*)0x7fff001fefcd = t691;
    *(uint8_t*)0x7fff001fefcc = t692;
    *(uint8_t*)0x7fff001fefcb = t693;
    *(uint8_t*)0x7fff001fefca = t694;
    *(uint8_t*)0x7fff001fefc9 = t695;
    *(uint64_t*)0x7fff001fefc8 = v9707;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t696;
    *(uint8_t*)0x7fff001fefc6 = t697;
    *(uint8_t*)0x7fff001fefc5 = t698;
    *(uint8_t*)0x7fff001fefc4 = t699;
    *(uint8_t*)0x7fff001fefc3 = t700;
    *(uint8_t*)0x7fff001fefc2 = t701;
    *(uint8_t*)0x7fff001fefc1 = t702;
    *(uint64_t*)0x7fff001fefc0 = v9741;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t703;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t703;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0x2c4cf186f74da1c2: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t704;
    *(uint8_t*)0xcc8ce18aae32d504 = t704;

    // 0x2c4cf186f74da1c4: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t705;
    *(uint8_t*)0xcc8ce18aae32d504 = t705;

    // 0x2c4cf186f74da1c6: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t706;
    *(uint8_t*)0xcc8ce18aae32d504 = t706;

    // 0x2c4cf186f74da1c8: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t707;
    *(uint8_t*)0xcc8ce18aae32d504 = t707;

    // 0x2c4cf186f74da1ca: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t708;
    *(uint8_t*)0xcc8ce18aae32d504 = t708;

    // 0x2c4cf186f74da1cc: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t709;
    *(uint8_t*)0xcc8ce18aae32d504 = t709;

    // 0x2c4cf186f74da1ce: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t710;
    *(uint8_t*)0xcc8ce18aae32d504 = t710;

    // 0x2c4cf186f74da1d0: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t711;
    *(uint8_t*)0xcc8ce18aae32d504 = t711;

    // 0x2c4cf186f74da1d2: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t712;
    *(uint8_t*)0xcc8ce18aae32d504 = t712;

    // 0x2c4cf186f74da1d4: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t713;
    *(uint8_t*)0xcc8ce18aae32d504 = t713;

    // 0x2c4cf186f74da1d6: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t714;
    *(uint8_t*)0xcc8ce18aae32d504 = t714;

    // 0x2c4cf186f74da1d8: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t715;
    *(uint8_t*)0xcc8ce18aae32d504 = t715;

    // 0x2c4cf186f74da1da: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t716;
    *(uint8_t*)0xcc8ce18aae32d504 = t716;

    // 0x2c4cf186f74da1dc: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t717;
    *(uint8_t*)0xcc8ce18aae32d504 = t717;

    // 0x2c4cf186f74da1de: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t718;
    *(uint8_t*)0xcc8ce18aae32d504 = t718;

    // 0x2c4cf186f74da1e0: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t719;
    *(uint8_t*)0xcc8ce18aae32d504 = t719;

    // 0x2c4cf186f74da1e2: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t720;
    *(uint8_t*)0xcc8ce18aae32d504 = t720;

    // 0x2c4cf186f74da1e4: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t721;
    *(uint8_t*)0xcc8ce18aae32d504 = t721;

    // 0x2c4cf186f74da1e6: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t722;
    *(uint8_t*)0xcc8ce18aae32d504 = t722;

    // 0x2c4cf186f74da1e8: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t723;
    *(uint8_t*)0xcc8ce18aae32d504 = t723;

    // 0x2c4cf186f74da1ea: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t724;
    *(uint8_t*)0xcc8ce18aae32d504 = t724;

    // 0x2c4cf186f74da1ec: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t725;
    *(uint8_t*)0xcc8ce18aae32d504 = t725;

    // 0x2c4cf186f74da1ee: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t726;
    *(uint8_t*)0xcc8ce18aae32d504 = t726;

    // 0x2c4cf186f74da1f0: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t727;
    *(uint8_t*)0xcc8ce18aae32d504 = t727;

    // 0x2c4cf186f74da1f2: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t728;
    *(uint8_t*)0xcc8ce18aae32d504 = t728;

    // 0x2c4cf186f74da1f4: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t729;
    *(uint8_t*)0xcc8ce18aae32d504 = t729;

    // 0x2c4cf186f74da1f6: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t730;
    *(uint8_t*)0xcc8ce18aae32d504 = t730;

    // 0x2c4cf186f74da1f8: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t731;
    *(uint8_t*)0xcc8ce18aae32d504 = t731;

    // 0x2c4cf186f74da1fa: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t732;
    *(uint8_t*)0xcc8ce18aae32d504 = t732;

    // 0x2c4cf186f74da1fc: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t733;
    *(uint8_t*)0xcc8ce18aae32d504 = t733;

    // 0x2c4cf186f74da1fe: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t734;
    *(uint8_t*)0xcc8ce18aae32d504 = t734;

    // 0x2c4cf186f74da200: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t735;
    *(uint8_t*)0xcc8ce18aae32d504 = t735;

    // 0x2c4cf186f74da202: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t736;
    *(uint8_t*)0xcc8ce18aae32d504 = t736;

    // 0x2c4cf186f74da204: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t737;
    *(uint8_t*)0xcc8ce18aae32d504 = t737;

    // 0x2c4cf186f74da206: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t738;
    *(uint8_t*)0xcc8ce18aae32d504 = t738;

    // 0x2c4cf186f74da208: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t739;
    *(uint8_t*)0xcc8ce18aae32d504 = t739;

    // 0x2c4cf186f74da20a: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t740;
    *(uint8_t*)0xcc8ce18aae32d504 = t740;

    // 0x2c4cf186f74da20c: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t741;
    *(uint8_t*)0xcc8ce18aae32d504 = t741;

    // 0x2c4cf186f74da20e: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t742;
    *(uint8_t*)0xcc8ce18aae32d504 = t742;

    // 0x2c4cf186f74da210: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t743;
    *(uint8_t*)0xcc8ce18aae32d504 = t743;

    // 0x2c4cf186f74da212: add byte ptr [rax], al
    *(uint8_t*)0xcc8ce18aae32d504 = t744;
    *(uint8_t*)0xcc8ce18aae32d504 = t744;
```
