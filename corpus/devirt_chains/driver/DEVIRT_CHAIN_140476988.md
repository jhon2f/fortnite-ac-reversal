# Devirtualized pseudocode — chain driver_140476988

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140476988` |
| seed | `0xaa43442b6f34eefc` |
| insns_emulated | `3938` |
| expected_insns | `1222` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a84` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1176 |
| raw mem_writes | 6645 |
| stmts after lifting | 2671 |
| constant-only writes before fold | 1341 |
| constant-only writes after fold  | 1341 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 706 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a86
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2794)
    t2 = zext<?>(v2808)
    t3 = (v2840 * v2809)
    t4 = (v2930 - v2855)
    t5 = (v2946 + v2855)
    t6 = (v3038 * v2859)
    t7 = (v3058 - v3046)
    t8 = (v3074 + v3046)
    t9 = (v4404 * v4420)
   t10 = (v4385 + v4422)
   t11 = (v4428 - v4435)
   t12 = (v4435 + v3950)
   t13 = (v4517 * v4420)
   t14 = (v4543 - v4537)
   t15 = (v4545 - v3891)
   t16 = (v4553 - v4498)
   t17 = (v4561 + v4515)
   t18 = (v4529 - v4537)
   t19 = (v4585 + v4537)
   t20 = (v4650 + v4443)
   t21 = (v4412 - v4422)
   t22 = (v4787 ^ v4783)
   t23 = (v4789 * v4783)
   t24 = (v4800 >> 0x3c)
   t25 = (v4809 >> 0x20)
   t26 = (v4811 >> (zext<64>(extract<7:0>(v4802)) & 0x3f))
   t27 = (v4818 ^ v4796)
   t28 = (v4834 ^ v4832)
   t29 = (v4836 * v4832)
   t30 = (v4847 >> 0x3c)
   t31 = (v4856 >> 0x20)
   t32 = (v4858 >> (zext<64>(extract<7:0>(v4849)) & 0x3f))
   t33 = (v4825 * v4783)
   t34 = (v4865 ^ v4843)
   t35 = (v4876 * v4832)
   t36 = (v4883 ^ v4872)
   t37 = (v4896 ^ v4894)
   t38 = (v4900 * v4894)
   t39 = (v4911 >> 0x3c)
   t40 = (v4920 >> 0x20)
   t41 = (v4922 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
   t42 = (v4936 + v4887)
   t43 = (v4929 ^ v4907)
   t44 = (v4946 * v4894)
   t45 = (v4953 ^ v4872)
   t46 = (v4964 ^ v4957)
   t47 = (v4975 ^ v4973)
   t48 = (v4977 * v4973)
   t49 = (v4988 >> 0x3c)
   t50 = (v4997 >> 0x20)
   t51 = (v4999 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
   t52 = (v5006 ^ v4984)
   t53 = (v5013 * v4973)
   t54 = (v5020 ^ v4872)
   t55 = (v5031 ^ v5024)
   t56 = (v5033 | v4966)
   t57 = concat(0x0, ((v5052 == 1) ? 0x1 : 0x0))
   t58 = (v5058 ^ v5056)
   t59 = (v5060 * v5056)
   t60 = (v5071 >> 0x3c)
   t61 = (v5080 >> 0x20)
   t62 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t63 = (v5089 ^ v5067)
   t64 = (v5096 * v5056)
   t65 = (v5103 ^ v4872)
   t66 = concat(0x0, ((v5122 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v5128)
   t68 = (v4938 * v5129)
   t69 = (v5151 - v5147)
   t70 = (v5153 * v4541)
   t71 = (v5161 + v5147)
   t72 = (v5177 ^ v5173)
   t73 = (v5179 * v5173)
   t74 = (v5190 >> 0x3c)
   t75 = (v5199 >> 0x20)
   t76 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
   t77 = (v5217 ^ v5215)
   t78 = (v5219 * v5215)
   t79 = (v5230 >> 0x3c)
   t80 = (v5239 >> 0x20)
   t81 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
   t82 = (v5208 ^ v5186)
   t83 = (v5255 * v5173)
   t84 = (v5248 ^ v5226)
   t85 = (v5266 * v5215)
   t86 = (v5273 ^ v5262)
   t87 = (v5284 ^ v5277)
   t88 = (v5295 ^ v5293)
   t89 = (v5297 * v5293)
   t90 = (v5308 >> 0x3c)
   t91 = (v5317 >> 0x20)
   t92 = (v5319 >> (zext<64>(extract<7:0>(v5310)) & 0x3f))
   t93 = (v5326 ^ v5304)
   t94 = (v5333 * v5293)
   t95 = (v5340 ^ v5262)
   t96 = (v5351 ^ v5344)
   t97 = (v5362 ^ v5360)
   t98 = (v5364 * v5360)
   t99 = (v5375 >> 0x3c)
  t100 = (v5384 >> 0x20)
  t101 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
  t102 = (v5353 | v5286)
  t103 = (v5393 ^ v5371)
  t104 = (v5407 * v5360)
  t105 = (v5414 ^ v5262)
  t106 = (v5425 ^ v5418)
  t107 = (v5469 - v5165)
  t108 = (v5427 | v5400)
  t109 = concat(0x0, ((v5495 == 1) ? 0x1 : 0x0))
  t110 = (v5503 ^ v5501)
  t111 = (v5505 * v5501)
  t112 = (v5516 >> 0x3c)
  t113 = (v5525 >> 0x20)
  t114 = (v5527 >> (zext<64>(extract<7:0>(v5518)) & 0x3f))
  t115 = (v5534 ^ v5512)
  t116 = (v5561 * v5501)
  t117 = (v5568 ^ v5262)
  t118 = (v5572 - v5165)
  t119 = (v5637 + v5587)
  t120 = (v5893 - v5885)
  t121 = (v6005 - v5165)
  t122 = (v6079 + v6031)
  t123 = (v6118 - v5165)
  t124 = (v6182 + v6174)
  t125 = (v5885 + v3597)
  t126 = (v6216 + v6208)
  t127 = (v6297 * v6299)
  t128 = (v6313 * v5129)
  t129 = (v6301 - v6319)
  t130 = (v6327 * v2809)
  t131 = (v6315 + v6335)
  t132 = (v6305 - v6339)
  t133 = (v6355 - v6319)
  t134 = (v6357 - v6335)
  t135 = (v6319 + v6335)
  t136 = zext<?>(v6442)
  t137 = zext<?>(v6445)
  t138 = zext<?>(v6453)
  t139 = zext<?>(v6462)
  t140 = zext<?>(v6465)
  t141 = zext<?>(v6476)
  t142 = zext<?>(v6487)
  t143 = (v6497 >> 0x1c)
  t144 = (v6506 >> 0x1b)
  t145 = zext<?>(v6515)
  t146 = zext<?>(v6534)
  t147 = zext<?>(v6541)
  t148 = concat(0x0, ((v6558 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v6568)
  t150 = zext<?>(v6588)
  t151 = zext<?>(v6597)
  t152 = zext<?>(v6606)
  t153 = zext<?>(v6615)
  t154 = zext<?>(v6624)
  t155 = concat(0x0, ((v6645 == 0) ? 0x1 : 0x0))
  t156 = concat(0x0, (((~(v6671) & ~(v6675)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, (((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v6696)
  t159 = zext<?>(v6699)
  t160 = zext<?>(v6710)
  t161 = zext<?>(v6721)
  t162 = zext<?>(v6740)
  t163 = zext<?>(v6748)
  t164 = zext<?>(v6759)
  t165 = zext<?>(v6767)
  t166 = zext<?>(v6778)
  t167 = zext<?>(v6786)
  t168 = zext<?>(v6795)
  t169 = zext<?>(v6808)
  t170 = (v6796 << 0x1c)
  t171 = (v6816 | v6823)
  t172 = concat(extract<63:8>(v6760), ((v6838 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((v6645 == 0) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0)))
  t174 = concat(0x1, ((v6853 == 1) ? 0x1 : 0x0))
  t175 = concat(0x1, (((v6853 == 1) ? 0x1 : 0x0) | (((v6645 == 0) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0))))
  t176 = zext<?>(v6868)
  t177 = zext<?>(v6877)
  t178 = concat(0x0, ((v6891 == 1) ? 0x1 : 0x0))
  t179 = concat(0x0, ((((~(v6671) & ~(v6675)) == 1) ? 0x1 : 0x0) & ((v6891 == 1) ? 0x1 : 0x0)))
  t180 = concat(extract<63:8>(v6809), (((~(v6904) & ~(v6908)) == 1) ? 0x1 : 0x0))
  t181 = concat(extract<63:8>(v6809), ((((~(v6904) & ~(v6908)) == 1) ? 0x1 : 0x0) | ((((~(v6671) & ~(v6675)) == 1) ? 0x1 : 0x0) & ((v6891 == 1) ? 0x1 : 0x0))))
  t182 = (v6825 & v6919)
  t183 = (v6921 - v6319)
  t184 = concat(0x1, ((((v6853 == 1) ? 0x1 : 0x0) | (((v6645 == 0) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0))) - ((((~(v6904) & ~(v6908)) == 1) ? 0x1 : 0x0) | ((((~(v6671) & ~(v6675)) == 1) ? 0x1 : 0x0) & ((v6891 == 1) ? 0x1 : 0x0)))))
  t185 = zext<?>(v6945)
  t186 = (v6946 << 0x38)
  t187 = (v6928 + v6948)
  t188 = (v6955 - v6335)
  t189 = (v7064 * v7066)
  t190 = (v7066 - v7072)
  t191 = (v7082 * v7074)
  t192 = (v7072 + v7084)
  t193 = (v7068 - v7088)
  t194 = (v7096 * v2809)
  t195 = (v7088 + v7104)
  t196 = (v7104 + v7084)
  t197 = (v7074 - v7116)
  t198 = (v6711 << 0x1c)
  t199 = (v7132 | v6823)
  t200 = zext<?>(v7150)
  t201 = zext<?>(v7155)
  t202 = (v7163 - v7108)
  t203 = -(v7108)
  t204 = (v7228 >> 0x38)
  t205 = (v7226 >> 0x37)
  t206 = concat(extract<63:8>(v7237), (extract<7:0>(v7237) & 0x23))
  t207 = concat(0xa0561, ((v7257 == 1) ? 0x1 : 0x0))
  t208 = concat(extract<63:8>(v7146), ((v7270 == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, (((v6558 == 1) ? 0x1 : 0x0) & ((v7270 == 1) ? 0x1 : 0x0)))
  t210 = concat(0x0, ((((v6558 == 1) ? 0x1 : 0x0) & ((v7270 == 1) ? 0x1 : 0x0)) | ((v7257 == 1) ? 0x1 : 0x0)))
  t211 = concat(extract<63:8>(v7156), (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7300)
  t213 = zext<?>(v7309)
  t214 = concat(extract<63:8>(v7310), ((v7323 == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, ((((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0) & ((v7323 == 1) ? 0x1 : 0x0)))
  t216 = concat(0x0, (((((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0) & ((v7323 == 1) ? 0x1 : 0x0)) | (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0)))
  t217 = concat(0x0, ((((((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0) & ((v7323 == 1) ? 0x1 : 0x0)) | (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7237) & 0x23)))
  t218 = concat(0x0, (((((v6558 == 1) ? 0x1 : 0x0) & ((v7270 == 1) ? 0x1 : 0x0)) | ((v7257 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7230)))
  t219 = concat(0x0, ((((((v6558 == 1) ? 0x1 : 0x0) & ((v7270 == 1) ? 0x1 : 0x0)) | ((v7257 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7230)) - ((((((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0) & ((v7323 == 1) ? 0x1 : 0x0)) | (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7237) & 0x23))))
  t220 = (v7139 & v7365)
  t221 = concat(0x0, (((((((v6558 == 1) ? 0x1 : 0x0) & ((v7270 == 1) ? 0x1 : 0x0)) | ((v7257 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7230)) - ((((((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0) & ((v7323 == 1) ? 0x1 : 0x0)) | (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7237) & 0x23))) + 0x91))
  t222 = zext<?>(v7383)
  t223 = (v7384 << 0x38)
  t224 = (v7367 | v7386)
  t225 = (v7393 >> 0x23)
  t226 = (v7417 + v7400)
  t227 = concat(extract<63:8>(v7489), (extract<7:0>(v2808) ^ 0x1))
  t228 = zext<?>(v7499)
  t229 = (v7527 * v7481)
  t230 = (v7540 * v7534)
  t231 = (v7542 + v7483)
  t232 = (v7534 * v7477)
  t233 = (v7558 + v7554)
  t234 = (v7602 | v7487)
  t235 = (v7654 * v7594)
  t236 = zext<?>(v7679)
  t237 = zext<?>(v7687)
  t238 = zext<?>(v7704)
  t239 = zext<?>(v7707)
  t240 = zext<?>(v7715)
  t241 = (v7730 >> 0x1f)
  t242 = zext<?>(v7741)
  t243 = zext<?>(v7744)
  t244 = zext<?>(v7761)
  t245 = zext<?>(v7764)
  t246 = concat(0x0, (((~(v7798) & ~(v7802)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v7816)
  t248 = zext<?>(v7832)
  t249 = zext<?>(v7841)
  t250 = (v7833 << 0x1f)
  t251 = (v7863 >> 0x3e)
  t252 = concat(0x0, extract<7:0>(v7865))
  t253 = concat(extract<63:8>(v7988), (((~(v7967) & ~(v7971)) == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v8036)
  t255 = zext<?>(v8045)
  t256 = concat(extract<63:8>(v7582), ((v8059 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, ((((~(v7798) & ~(v7802)) == 1) ? 0x1 : 0x0) & ((v8059 == 1) ? 0x1 : 0x0)))
  t258 = concat(0x0, (((((~(v7798) & ~(v7802)) == 1) ? 0x1 : 0x0) & ((v8059 == 1) ? 0x1 : 0x0)) | (((~(v7967) & ~(v7971)) == 1) ? 0x1 : 0x0)))
  t259 = concat(0x0, ((((((~(v7798) & ~(v7802)) == 1) ? 0x1 : 0x0) & ((v8059 == 1) ? 0x1 : 0x0)) | (((~(v7967) & ~(v7971)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7865)))
  t260 = concat(0x0, (extract<7:0>(v7865) - ((((((~(v7798) & ~(v7802)) == 1) ? 0x1 : 0x0) & ((v8059 == 1) ? 0x1 : 0x0)) | (((~(v7967) & ~(v7971)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7865))))
  t261 = (v8111 & v7856)
  t262 = zext<?>(v8121)
  t263 = (v8122 << 0x3e)
  t264 = (v8113 | v8124)
  t265 = (v8138 - v8131)
  t266 = (v8148 * v8140)
  t267 = (v8158 - v8131)
  t268 = (v8165 - v8150)
  t269 = (v8181 + v8173)
  t270 = (v8131 + v8150)
  t271 = (v8199 - v8150)
  t272 = (v8358 - v8365)
  t273 = (v8375 + v8367)
  t274 = (v8365 - v8449)
  t275 = (v8684 * v8686)
  t276 = (v8702 * v8704)
  t277 = (v8688 - v8710)
  t278 = (v8718 * v8726)
  t279 = (v8677 - v8710)
  t280 = (v8732 - v8728)
  t281 = (v8750 + v8742)
  t282 = (v8706 + v8728)
  t283 = (v8694 - v8760)
  t284 = -(v8740)
  t285 = (v8740 + v8728)
  t286 = (v8778 - v8728)
  t287 = (v8976 * v8704)
  t288 = (v8982 * v8704)
  t289 = (v8988 + v8984)
  t290 = (v8990 * v8726)
  t291 = (v8984 - v8998)
  t292 = (v9010 + v9002)
  t293 = (v9032 + v9024)
  t294 = (v9054 + v9046)
  t295 = (v9076 + v9068)
  t296 = (v9098 + v9090)
  t297 = (v8978 + v2973)
  t298 = (v9112 + v8998)
  t299 = (v9168 + v9160)
  t300 = (v9170 + v6278)
  t301 = (v9352 * v9350)
  t302 = (v9358 >> 0x20)
  t303 = (v9367 >> 0x3c)
  t304 = (v9360 >> (zext<64>(extract<7:0>(v9369)) & 0x3f))
  t305 = (v9376 ^ v9354)
  t306 = (v9385 * v9350)
  t307 = (v9392 ^ v9346)
  t308 = (v9348 << 0x30)
  t309 = (v9403 | v9242)
  t310 = (v9417 * v9396)
  t311 = -(v9419)
  t312 = (v9435 * v9396)
  t313 = (v9441 ^ v9346)
  t314 = (v9443 ^ v9437)
  t315 = (v9457 * v9396)
  t316 = (v9463 - v9459)
  t317 = extract<63:56>(v2048)
  t318 = extract<55:48>(v2048)
  t319 = extract<47:40>(v2048)
  t320 = extract<39:32>(v2048)
  t321 = extract<31:24>(v2048)
  t322 = extract<23:16>(v2048)
  t323 = extract<15:8>(v2048)
  t324 = extract<63:56>(v2050)
  t325 = extract<55:48>(v2050)
  t326 = extract<47:40>(v2050)
  t327 = extract<39:32>(v2050)
  t328 = extract<31:24>(v2050)
  t329 = extract<23:16>(v2050)
  t330 = extract<15:8>(v2050)
  t331 = extract<63:56>(v2054)
  t332 = extract<55:48>(v2054)
  t333 = extract<47:40>(v2054)
  t334 = extract<39:32>(v2054)
  t335 = extract<31:24>(v2054)
  t336 = extract<23:16>(v2054)
  t337 = extract<15:8>(v2054)
  t338 = extract<63:56>(v2058)
  t339 = extract<55:48>(v2058)
  t340 = extract<47:40>(v2058)
  t341 = extract<39:32>(v2058)
  t342 = extract<31:24>(v2058)
  t343 = extract<23:16>(v2058)
  t344 = extract<15:8>(v2058)
  t345 = extract<63:56>(v2056)
  t346 = extract<55:48>(v2056)
  t347 = extract<47:40>(v2056)
  t348 = extract<39:32>(v2056)
  t349 = extract<31:24>(v2056)
  t350 = extract<23:16>(v2056)
  t351 = extract<15:8>(v2056)
  t352 = extract<63:56>(v2051)
  t353 = extract<55:48>(v2051)
  t354 = extract<47:40>(v2051)
  t355 = extract<39:32>(v2051)
  t356 = extract<31:24>(v2051)
  t357 = extract<23:16>(v2051)
  t358 = extract<15:8>(v2051)
  t359 = extract<63:56>(v2053)
  t360 = extract<55:48>(v2053)
  t361 = extract<47:40>(v2053)
  t362 = extract<39:32>(v2053)
  t363 = extract<31:24>(v2053)
  t364 = extract<23:16>(v2053)
  t365 = extract<15:8>(v2053)
  t366 = extract<63:56>(v2055)
  t367 = extract<55:48>(v2055)
  t368 = extract<47:40>(v2055)
  t369 = extract<39:32>(v2055)
  t370 = extract<31:24>(v2055)
  t371 = extract<23:16>(v2055)
  t372 = extract<15:8>(v2055)
  t373 = extract<63:56>(v2057)
  t374 = extract<55:48>(v2057)
  t375 = extract<47:40>(v2057)
  t376 = extract<39:32>(v2057)
  t377 = extract<31:24>(v2057)
  t378 = extract<23:16>(v2057)
  t379 = extract<15:8>(v2057)
  t380 = extract<63:56>(v2403)
  t381 = extract<55:48>(v2403)
  t382 = extract<47:40>(v2403)
  t383 = extract<39:32>(v2403)
  t384 = extract<31:24>(v2403)
  t385 = extract<23:16>(v2403)
  t386 = extract<15:8>(v2403)
  t387 = extract<63:56>(v2059)
  t388 = extract<55:48>(v2059)
  t389 = extract<47:40>(v2059)
  t390 = extract<39:32>(v2059)
  t391 = extract<31:24>(v2059)
  t392 = extract<23:16>(v2059)
  t393 = extract<15:8>(v2059)
  t394 = extract<63:56>(v2049)
  t395 = extract<55:48>(v2049)
  t396 = extract<47:40>(v2049)
  t397 = extract<39:32>(v2049)
  t398 = extract<31:24>(v2049)
  t399 = extract<23:16>(v2049)
  t400 = extract<15:8>(v2049)
  t401 = extract<31:0>(v2403)
  t402 = (v2794 >> 0x1f)
  t403 = extract<63:56>(v2809)
  t404 = extract<55:48>(v2809)
  t405 = extract<47:40>(v2809)
  t406 = extract<39:32>(v2809)
  t407 = extract<31:24>(v2808)
  t408 = extract<23:16>(v2808)
  t409 = extract<15:8>(v2808)
  t410 = extract<63:56>(v3610)
  t411 = extract<55:48>(v3610)
  t412 = extract<47:40>(v3610)
  t413 = extract<39:32>(v3610)
  t414 = extract<31:24>(v3610)
  t415 = extract<23:16>(v3610)
  t416 = extract<15:8>(v3610)
  t417 = extract<63:56>(v3623)
  t418 = extract<55:48>(v3623)
  t419 = extract<47:40>(v3623)
  t420 = extract<39:32>(v3623)
  t421 = extract<31:24>(v3623)
  t422 = extract<23:16>(v3623)
  t423 = extract<15:8>(v3623)
  t424 = extract<63:56>(v3649)
  t425 = extract<55:48>(v3649)
  t426 = extract<47:40>(v3649)
  t427 = extract<39:32>(v3649)
  t428 = extract<31:24>(v3649)
  t429 = extract<23:16>(v3649)
  t430 = extract<15:8>(v3649)
  t431 = extract<63:56>(v3662)
  t432 = extract<55:48>(v3662)
  t433 = extract<47:40>(v3662)
  t434 = extract<39:32>(v3662)
  t435 = extract<31:24>(v3662)
  t436 = extract<23:16>(v3662)
  t437 = extract<15:8>(v3662)
  t438 = extract<63:56>(v3675)
  t439 = extract<55:48>(v3675)
  t440 = extract<47:40>(v3675)
  t441 = extract<39:32>(v3675)
  t442 = extract<31:24>(v3675)
  t443 = extract<23:16>(v3675)
  t444 = extract<15:8>(v3675)
  t445 = extract<63:56>(v3688)
  t446 = extract<55:48>(v3688)
  t447 = extract<47:40>(v3688)
  t448 = extract<39:32>(v3688)
  t449 = extract<31:24>(v3688)
  t450 = extract<23:16>(v3688)
  t451 = extract<15:8>(v3688)
  t452 = extract<63:56>(v3701)
  t453 = extract<55:48>(v3701)
  t454 = extract<47:40>(v3701)
  t455 = extract<39:32>(v3701)
  t456 = extract<31:24>(v3701)
  t457 = extract<23:16>(v3701)
  t458 = extract<15:8>(v3701)
  t459 = extract<63:56>(v3714)
  t460 = extract<55:48>(v3714)
  t461 = extract<47:40>(v3714)
  t462 = extract<39:32>(v3714)
  t463 = extract<31:24>(v3714)
  t464 = extract<23:16>(v3714)
  t465 = extract<15:8>(v3714)
  t466 = extract<63:56>(v3727)
  t467 = extract<55:48>(v3727)
  t468 = extract<47:40>(v3727)
  t469 = extract<39:32>(v3727)
  t470 = extract<31:24>(v3727)
  t471 = extract<23:16>(v3727)
  t472 = extract<15:8>(v3727)
  t473 = extract<63:56>(v3766)
  t474 = extract<55:48>(v3766)
  t475 = extract<47:40>(v3766)
  t476 = extract<39:32>(v3766)
  t477 = extract<31:24>(v3766)
  t478 = extract<23:16>(v3766)
  t479 = extract<15:8>(v3766)
  t480 = extract<63:56>(v4694)
  t481 = extract<55:48>(v4694)
  t482 = extract<47:40>(v4694)
  t483 = extract<39:32>(v4694)
  t484 = extract<31:24>(v4694)
  t485 = extract<23:16>(v4694)
  t486 = extract<15:8>(v4694)
  t487 = (v5107 - v5114)
  t488 = (extract<31:0>(v5126) & extract<31:0>(v5054))
  t489 = extract<63:56>(v5129)
  t490 = extract<55:48>(v5129)
  t491 = extract<47:40>(v5129)
  t492 = extract<39:32>(v5129)
  t493 = extract<31:24>(v5128)
  t494 = extract<23:16>(v5128)
  t495 = extract<15:8>(v5128)
  t496 = extract<63:56>(v6278)
  t497 = extract<55:48>(v6278)
  t498 = extract<47:40>(v6278)
  t499 = extract<39:32>(v6278)
  t500 = extract<31:24>(v6278)
  t501 = extract<23:16>(v6278)
  t502 = extract<15:8>(v6278)
  t503 = extract<63:56>(v6387)
  t504 = extract<55:48>(v6387)
  t505 = extract<47:40>(v6387)
  t506 = extract<39:32>(v6387)
  t507 = extract<31:24>(v6387)
  t508 = extract<23:16>(v6387)
  t509 = extract<15:8>(v6387)
  t510 = extract<63:56>(v6421)
  t511 = extract<55:48>(v6421)
  t512 = extract<47:40>(v6421)
  t513 = extract<39:32>(v6421)
  t514 = extract<31:24>(v6421)
  t515 = extract<23:16>(v6421)
  t516 = extract<15:8>(v6421)
  t517 = extract<31:0>(v6440)
  t518 = (v6442 & 0x1d110c2)
  t519 = (v6445 + v6445)
  t520 = (v6462 - v6453)
  t521 = (v6465 + 0x9d110c2)
  t522 = (v6476 & 0xfffffff)
  t523 = (extract<31:0>(v6508) & 0x40ac377)
  t524 = extract<63:56>(v6516)
  t525 = extract<55:48>(v6516)
  t526 = extract<47:40>(v6516)
  t527 = extract<39:32>(v6516)
  t528 = extract<31:24>(v6515)
  t529 = extract<23:16>(v6515)
  t530 = extract<15:8>(v6515)
  t531 = extract<31:0>((v6440 + v6474))
  t532 = (v6534 & 0xfffffff)
  t533 = (v6541 - 0x9d110c2)
  t534 = (extract<31:0>(v6566) + extract<31:0>(v6564))
  t535 = extract<63:56>(v6569)
  t536 = extract<55:48>(v6569)
  t537 = extract<47:40>(v6569)
  t538 = extract<39:32>(v6569)
  t539 = extract<31:24>(v6568)
  t540 = extract<23:16>(v6568)
  t541 = extract<15:8>(v6568)
  t542 = (v6568 - v6515)
  t543 = -(v6453)
  t544 = (v6597 + extract<31:0>(v6537))
  t545 = (v6606 + 0x9d110c1)
  t546 = (v6615 & 0xfffffff)
  t547 = (v6624 - 0xfffffff)
  t548 = extract<63:56>(v6495)
  t549 = extract<55:48>(v6495)
  t550 = extract<47:40>(v6495)
  t551 = extract<39:32>(v6495)
  t552 = extract<31:24>(v6487)
  t553 = extract<23:16>(v6487)
  t554 = extract<15:8>(v6487)
  t555 = (v6487 - v6624)
  t556 = (v6487 - v6541)
  t557 = extract<31:0>((v6649 + v6589))
  t558 = (v6588 - extract<31:0>(v6694))
  t559 = (v6699 + 0xa0561bb)
  t560 = (v6710 & 0xfffffff)
  t561 = extract<31:24>(v6721)
  t562 = extract<23:16>(v6721)
  t563 = extract<15:8>(v6721)
  t564 = extract<7:0>(v6721)
  t565 = (v6710 | 0x1ff)
  t566 = (v6696 - extract<31:0>(v6694))
  t567 = (v6748 & 0xfffffff)
  t568 = (v6748 + 0xa0563ba)
  t569 = (v6767 & 0xfffffff)
  t570 = (v6767 - extract<31:0>(v6677))
  t571 = (v6786 - v6740)
  t572 = (v6795 & 0xfffffff)
  t573 = (v6759 - 0x5fa9e45)
  t574 = (v6778 - 0x1ff)
  t575 = (v6740 + extract<31:0>(v6677))
  t576 = -(v6868)
  t577 = (v6877 & 0xfffffff)
  t578 = (v6808 - v6778)
  t579 = ((((v6853 == 1) ? 0x1 : 0x0) | (((v6645 == 0) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0))) - ((((~(v6904) & ~(v6908)) == 1) ? 0x1 : 0x0) | ((((~(v6671) & ~(v6675)) == 1) ? 0x1 : 0x0) & ((v6891 == 1) ? 0x1 : 0x0))))
  t580 = zext<?>(v6944)
  t581 = extract<63:56>(v7045)
  t582 = extract<55:48>(v7045)
  t583 = extract<47:40>(v7045)
  t584 = extract<39:32>(v7045)
  t585 = extract<31:24>(v7045)
  t586 = extract<23:16>(v7045)
  t587 = extract<15:8>(v7045)
  t588 = extract<31:0>((v7146 + v7148))
  t589 = (v7150 & 0xfffffff)
  t590 = (v7155 - 0xa0561bb)
  t591 = (v6568 & 0xfffffff)
  t592 = (v6721 - v7155)
  t593 = (v6515 + extract<31:0>(v6694))
  t594 = -(v7300)
  t595 = (v7309 & 0xfffffff)
  t596 = (((((((v6558 == 1) ? 0x1 : 0x0) & ((v7270 == 1) ? 0x1 : 0x0)) | ((v7257 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7230)) - ((((((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0) & ((v7323 == 1) ? 0x1 : 0x0)) | (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7237) & 0x23))) + 0x91)
  t597 = zext<?>(v7382)
  t598 = (extract<7:0>(v2808) ^ 0x1)
  t599 = zext<?>(v7498)
  t600 = extract<63:56>(v7604)
  t601 = extract<55:48>(v7604)
  t602 = extract<47:40>(v7604)
  t603 = extract<39:32>(v7604)
  t604 = extract<31:24>(v7604)
  t605 = extract<23:16>(v7604)
  t606 = extract<15:8>(v7604)
  t607 = extract<31:0>(v7677)
  t608 = (v7704 & 0x7fffffff)
  t609 = (v7687 & 0x7fffffff)
  t610 = extract<31:0>(v7734)
  t611 = (v7741 & 0x7fffffff)
  t612 = -(v7715)
  t613 = (v7761 & 0x7fffffff)
  t614 = -(extract<31:0>(v7804))
  t615 = (0x7fffffff & v7832)
  t616 = (v7841 - v7816)
  t617 = extract<63:56>(v7975)
  t618 = extract<55:48>(v7975)
  t619 = extract<47:40>(v7975)
  t620 = extract<39:32>(v7975)
  t621 = extract<31:24>(v7975)
  t622 = extract<23:16>(v7975)
  t623 = extract<15:8>(v7975)
  t624 = extract<63:56>(v7988)
  t625 = extract<55:48>(v7988)
  t626 = extract<47:40>(v7988)
  t627 = extract<39:32>(v7988)
  t628 = extract<31:24>(v7988)
  t629 = extract<23:16>(v7988)
  t630 = extract<15:8>(v7988)
  t631 = extract<63:56>(v7469)
  t632 = extract<55:48>(v7469)
  t633 = extract<47:40>(v7469)
  t634 = extract<39:32>(v7469)
  t635 = extract<31:24>(v7469)
  t636 = extract<23:16>(v7469)
  t637 = extract<15:8>(v7469)
  t638 = extract<63:56>(v7582)
  t639 = extract<55:48>(v7582)
  t640 = extract<47:40>(v7582)
  t641 = extract<39:32>(v7582)
  t642 = extract<31:24>(v7582)
  t643 = extract<23:16>(v7582)
  t644 = extract<15:8>(v7582)
  t645 = extract<63:56>(v7665)
  t646 = extract<55:48>(v7665)
  t647 = extract<47:40>(v7665)
  t648 = extract<39:32>(v7665)
  t649 = extract<31:24>(v7665)
  t650 = extract<23:16>(v7665)
  t651 = extract<15:8>(v7665)
  t652 = (v7764 + extract<31:0>(v7804))
  t653 = -(v8036)
  t654 = (v8045 & 0x7fffffff)
  t655 = (extract<7:0>(v7865) - ((((((~(v7798) & ~(v7802)) == 1) ? 0x1 : 0x0) & ((v8059 == 1) ? 0x1 : 0x0)) | (((~(v7967) & ~(v7971)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7865)))
  t656 = zext<?>(v8120)
  t657 = extract<63:56>(v8248)
  t658 = extract<55:48>(v8248)
  t659 = extract<47:40>(v8248)
  t660 = extract<39:32>(v8248)
  t661 = extract<31:24>(v8248)
  t662 = extract<23:16>(v8248)
  t663 = extract<15:8>(v8248)
  t664 = extract<63:56>(v8391)
  t665 = extract<55:48>(v8391)
  t666 = extract<47:40>(v8391)
  t667 = extract<39:32>(v8391)
  t668 = extract<31:24>(v8391)
  t669 = extract<23:16>(v8391)
  t670 = extract<15:8>(v8391)
  t671 = extract<63:56>(v8471)
  t672 = extract<55:48>(v8471)
  t673 = extract<47:40>(v8471)
  t674 = extract<39:32>(v8471)
  t675 = extract<31:24>(v8471)
  t676 = extract<23:16>(v8471)
  t677 = extract<15:8>(v8471)
  t678 = extract<63:56>(v8463)
  t679 = extract<55:48>(v8463)
  t680 = extract<47:40>(v8463)
  t681 = extract<39:32>(v8463)
  t682 = extract<31:24>(v8463)
  t683 = extract<23:16>(v8463)
  t684 = extract<15:8>(v8463)
  t685 = extract<63:56>(v8882)
  t686 = extract<55:48>(v8882)
  t687 = extract<47:40>(v8882)
  t688 = extract<39:32>(v8882)
  t689 = extract<31:24>(v8882)
  t690 = extract<23:16>(v8882)
  t691 = extract<15:8>(v8882)
  t692 = extract<63:56>(v9224)
  t693 = extract<55:48>(v9224)
  t694 = extract<47:40>(v9224)
  t695 = extract<39:32>(v9224)
  t696 = extract<31:24>(v9224)
  t697 = extract<23:16>(v9224)
  t698 = extract<15:8>(v9224)
  t699 = extract<63:56>(v9232)
  t700 = extract<55:48>(v9232)
  t701 = extract<47:40>(v9232)
  t702 = extract<39:32>(v9232)
  t703 = extract<31:24>(v9232)
  t704 = extract<23:16>(v9232)
  t705 = extract<15:8>(v9232)
  t706 = extract<63:56>(v9264)
  t707 = extract<55:48>(v9264)
  t708 = extract<47:40>(v9264)
  t709 = extract<39:32>(v9264)
  t710 = extract<31:24>(v9264)
  t711 = extract<23:16>(v9264)
  t712 = extract<15:8>(v9264)
  t713 = extract<63:56>(v9262)
  t714 = extract<55:48>(v9262)
  t715 = extract<47:40>(v9262)
  t716 = extract<39:32>(v9262)
  t717 = extract<31:24>(v9262)
  t718 = extract<23:16>(v9262)
  t719 = extract<15:8>(v9262)
  t720 = extract<7:0>(v9410)
  t721 = (0x2 * extract<7:0>(v9410))
  t722 = (0x3 * extract<7:0>(v9410))
  t723 = (0x4 * extract<7:0>(v9410))
  t724 = (0x5 * extract<7:0>(v9410))
  t725 = (0x6 * extract<7:0>(v9410))
  t726 = (0x7 * extract<7:0>(v9410))
  t727 = (0x8 * extract<7:0>(v9410))
  t728 = (0x9 * extract<7:0>(v9410))
  t729 = (0xa * extract<7:0>(v9410))
  t730 = (0xb * extract<7:0>(v9410))
  t731 = (0xc * extract<7:0>(v9410))
  t732 = (0xd * extract<7:0>(v9410))
  t733 = (0xe * extract<7:0>(v9410))
  t734 = (0xf * extract<7:0>(v9410))
  t735 = (0x10 * extract<7:0>(v9410))
  t736 = (0x11 * extract<7:0>(v9410))
  t737 = (0x12 * extract<7:0>(v9410))
  t738 = (0x13 * extract<7:0>(v9410))
  t739 = (0x14 * extract<7:0>(v9410))
  t740 = (0x15 * extract<7:0>(v9410))
  t741 = (0x16 * extract<7:0>(v9410))
  t742 = (0x17 * extract<7:0>(v9410))
  t743 = (0x18 * extract<7:0>(v9410))
  t744 = (0x19 * extract<7:0>(v9410))
  t745 = (0x1a * extract<7:0>(v9410))
  t746 = (0x1b * extract<7:0>(v9410))
  t747 = (0x1c * extract<7:0>(v9410))
  t748 = (0x1d * extract<7:0>(v9410))
  t749 = (0x1e * extract<7:0>(v9410))
  t750 = (0x1f * extract<7:0>(v9410))
  t751 = (0x20 * extract<7:0>(v9410))
  t752 = (0x21 * extract<7:0>(v9410))
  t753 = (0x22 * extract<7:0>(v9410))
  t754 = (0x23 * extract<7:0>(v9410))
  t755 = (0x24 * extract<7:0>(v9410))
  t756 = (0x25 * extract<7:0>(v9410))
  t757 = (0x26 * extract<7:0>(v9410))
  t758 = (0x27 * extract<7:0>(v9410))
  t759 = (0x28 * extract<7:0>(v9410))
  t760 = (0x29 * extract<7:0>(v9410))
  t761 = (0x2a * extract<7:0>(v9410))
  t762 = (0x2b * extract<7:0>(v9410))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f6500c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142050d3f: mov rbp, rsp
    rbp = v2770;

    // 0x142050d49: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142050d51: mov edx, dword ptr [r12 + 0x150]
    rdx = t1;

    // 0x142050d59: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142050d6e: shr edx, 0x1f
    rdx = t2;

    // 0x142050d78: mov rsi, rax
    rsi = v2816;

    // 0x142050d7b: mov r8, rax
    r8 = v2816;

    // 0x142050d92: mov r11, rsi
    r11 = v2822;

    // 0x142050d99: imul rcx, rdx
    rcx = t3;

    // 0x142050d9d: mov r9, rdx
    r9 = v2809;

    // 0x142050dcf: mov rdx, r10
    rdx = v2905;

    // 0x142050dd2: mov r15, r10
    r15 = v2905;

    // 0x142050ddf: sub rax, rcx
    rax = t4;

    // 0x142050de9: add rbx, rcx
    rbx = t5;

    // 0x142050dec: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142050dff: add rbx, rax
    rbx = v2965;

    // 0x142050e0f: mov rcx, r8
    rcx = v2820;

    // 0x142050e29: imul rcx, r9
    rcx = t6;

    // 0x142050e33: sub rax, rcx
    rax = t7;

    // 0x142050e39: add r10, rcx
    r10 = t8;

    // 0x142050e44: add r10, rax
    r10 = v3082;

    // 0x142050e76: add r15, r13
    r15 = v2909;

    // 0x142050eaf: mov r15, r12
    r15 = v2673;

    // 0x142050ebf: mov rdi, r11
    rdi = v2842;

    // 0x142050ec5: mov r8, qword ptr [r15 + 0xf0]
    r8 = v2406;

    // 0x142050ed6: mov rax, r8
    rax = v3274;

    // 0x142050ed9: xor rax, rdx
    rax = v3276;

    // 0x142050ee0: mov rcx, rax
    rcx = v3287;

    // 0x142050ee7: mov rsi, rax
    rsi = v3287;

    // 0x142050f0f: mov rdx, r8
    rdx = v3274;

    // 0x142050f12: xor rdx, rax
    rdx = v3337;

    // 0x142050f19: mov rcx, rdx
    rcx = v3348;

    // 0x142050f20: mov rdi, rdx
    rdi = v3348;

    // 0x142050f4b: mov rax, r8
    rax = v3274;

    // 0x142050f55: xor rax, r11
    rax = v3404;

    // 0x142050f5c: mov rcx, rax
    rcx = v3426;

    // 0x142050f63: mov rdi, rax
    rdi = v3426;

    // 0x142050f77: mov r9, rsi
    r9 = v3333;

    // 0x142050f8d: or rax, rdx
    rax = v3397;

    // 0x142050fa5: xor r8, rax
    r8 = v3520;

    // 0x142050fac: mov rcx, r8
    rcx = v3529;

    // 0x142050fb3: mov rsi, r8
    rsi = v3529;

    // 0x142050fdb: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x142050fe5: mov rax, qword ptr [r15 + 8]
    rax = v2048;

    // 0x142050fed: mov rax, qword ptr [r15 + 0x30]
    rax = v2050;

    // 0x142051000: mov rax, qword ptr [r15 + 0x50]
    rax = v2054;

    // 0x142051008: mov rax, qword ptr [r15 + 0x88]
    rax = v2058;

    // 0x142051013: mov rax, qword ptr [r15 + 0xe8]
    rax = v2051;

    // 0x142051021: mov rax, qword ptr [r15 + 0xf8]
    rax = v2053;

    // 0x14205102f: mov rax, qword ptr [r15 + 0x100]
    rax = v2055;

    // 0x14205103d: mov rax, qword ptr [r15 + 0x120]
    rax = v2057;

    // 0x14205104b: mov rax, qword ptr [r15 + 0x158]
    rax = v2059;

    // 0x142051075: mov rax, qword ptr [r15 + 0x170]
    rax = v2049;

    // 0x1420510b9: sub r12, r13
    r12 = v3820;

    // 0x1420510cd: imul r14, rax
    r14 = v3318;

    // 0x1420510d1: mov r9, rax
    r9 = v3848;

    // 0x1420510e5: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2797;

    // 0x1420510ef: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2973;

    // 0x1420510f6: mov rdx, r13
    rdx = v3891;

    // 0x1420510f9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x14205112d: mov r14, rdi
    r14 = v3895;

    // 0x14205113a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3240;

    // 0x142051149: add rsi, rdx
    rsi = v3952;

    // 0x14205114c: mov rax, qword ptr [rbp - 0x10]
    rax = v3174;

    // 0x142051161: mov r8, qword ptr [rbp - 0x48]
    r8 = v2911;

    // 0x142051165: mov rax, r8
    rax = v4011;

    // 0x142051181: imul rdx, rax
    rdx = v4025;

    // 0x1420511ea: mov rdx, r8
    rdx = v4011;

    // 0x1420511fd: imul rsi, rax
    rsi = v4179;

    // 0x14205122f: mov rdx, r8
    rdx = v4011;

    // 0x142051242: imul rsi, rax
    rsi = v4254;

    // 0x142051274: mov rdx, r8
    rdx = v4011;

    // 0x142051287: imul rsi, rax
    rsi = v4329;

    // 0x1420512c4: mov r12, qword ptr [rbp - 0x30]
    r12 = v2822;

    // 0x1420512ce: mov r8, qword ptr [rbp - 0x38]
    r8 = v2809;

    // 0x1420512d2: imul r12, r8
    r12 = t9;

    // 0x1420512e3: add r11, r12
    r11 = t10;

    // 0x1420512e6: sub rcx, r11
    rcx = t11;

    // 0x1420512e9: add r11, r14
    r11 = t12;

    // 0x142051320: mov r15, qword ptr [rbp - 0x20]
    r15 = v3009;

    // 0x142051334: imul rdx, r9
    rdx = v4488;

    // 0x14205133b: imul r15, r8
    r15 = t13;

    // 0x14205133f: mov r14, r8
    r14 = v4420;

    // 0x142051342: mov r8, qword ptr [rbp - 0x70]
    r8 = v3636;

    // 0x142051346: sub r8, r15
    r8 = t14;

    // 0x142051349: sub r8, r13
    r8 = t15;

    // 0x14205134c: sub r8, rsi
    r8 = t16;

    // 0x14205134f: add r8, rdi
    r8 = t17;

    // 0x142051352: sub rdx, r15
    rdx = t18;

    // 0x142051358: add rsi, r15
    rsi = t19;

    // 0x14205135b: mov r15, qword ptr [rbp - 0x28]
    r15 = v2903;

    // 0x142051363: sub rdx, r8
    rdx = v4577;

    // 0x142051366: add rsi, r8
    rsi = v4593;

    // 0x14205136d: add rsi, rdx
    rsi = v4615;

    // 0x14205138c: add rdx, rcx
    rdx = t20;

    // 0x14205138f: sub rax, r12
    rax = t21;

    // 0x142051396: sub rax, rdx
    rax = v4660;

    // 0x142051399: add r11, rdx
    r11 = v4451;

    // 0x1420513a0: mov r12, r10
    r12 = v3971;

    // 0x1420513a3: add r11, rax
    r11 = v4680;

    // 0x1420513bd: mov rcx, rsi
    rcx = v4637;

    // 0x1420513e1: add rcx, rdx
    rcx = v4752;

    // 0x1420513f5: mov r9, qword ptr [rbp - 0x60]
    r9 = v3649;

    // 0x1420513f9: mov rsi, r9
    rsi = v4785;

    // 0x1420513fc: xor rsi, rdx
    rsi = t22;

    // 0x1420513ff: imul rsi, rdx
    rsi = t23;

    // 0x142051403: mov rcx, rsi
    rcx = v4796;

    // 0x142051406: shr rcx, 0x3c
    rcx = t24;

    // 0x14205140a: mov rax, rsi
    rax = v4796;

    // 0x14205140d: shr rax, 0x20
    rax = t25;

    // 0x142051411: shr rax, cl
    rax = t26;

    // 0x142051414: xor rax, rsi
    rax = t27;

    // 0x142051421: mov r8, r9
    r8 = v4785;

    // 0x142051424: xor r8, rdi
    r8 = t28;

    // 0x142051427: imul r8, rdi
    r8 = t29;

    // 0x14205142b: mov rcx, r8
    rcx = v4843;

    // 0x14205142e: shr rcx, 0x3c
    rcx = t30;

    // 0x142051432: mov rsi, r8
    rsi = v4843;

    // 0x142051435: shr rsi, 0x20
    rsi = t31;

    // 0x142051439: shr rsi, cl
    rsi = t32;

    // 0x14205143c: imul rax, rdx
    rax = t33;

    // 0x142051440: xor rsi, r8
    rsi = t34;

    // 0x142051443: imul rsi, rdi
    rsi = t35;

    // 0x142051447: xor rsi, rax
    rsi = t36;

    // 0x142051454: mov r8, r9
    r8 = v4785;

    // 0x142051457: mov r10, r9
    r10 = v4785;

    // 0x14205145a: xor r8, rdi
    r8 = t37;

    // 0x14205145d: imul r8, rdi
    r8 = t38;

    // 0x142051461: mov rcx, r8
    rcx = v4907;

    // 0x142051464: shr rcx, 0x3c
    rcx = t39;

    // 0x142051468: mov r9, r8
    r9 = v4907;

    // 0x14205146b: shr r9, 0x20
    r9 = t40;

    // 0x14205146f: shr r9, cl
    r9 = t41;

    // 0x14205147c: add rdx, rsi
    rdx = t42;

    // 0x14205147f: xor r9, r8
    r9 = t43;

    // 0x142051482: imul r9, rdi
    r9 = t44;

    // 0x142051486: xor r9, rax
    r9 = t45;

    // 0x142051493: xor rdi, r9
    rdi = t46;

    // 0x1420514a0: mov r8, r10
    r8 = v4898;

    // 0x1420514a3: xor r8, rsi
    r8 = t47;

    // 0x1420514a6: imul r8, rsi
    r8 = t48;

    // 0x1420514aa: mov rcx, r8
    rcx = v4984;

    // 0x1420514ad: shr rcx, 0x3c
    rcx = t49;

    // 0x1420514b1: mov r9, r8
    r9 = v4984;

    // 0x1420514b4: shr r9, 0x20
    r9 = t50;

    // 0x1420514b8: shr r9, cl
    r9 = t51;

    // 0x1420514bb: xor r9, r8
    r9 = t52;

    // 0x1420514be: imul r9, rsi
    r9 = t53;

    // 0x1420514c2: xor r9, rax
    r9 = t54;

    // 0x1420514cf: xor rcx, r9
    rcx = t55;

    // 0x1420514d4: or rcx, rdi
    rcx = t56;

    // 0x1420514d7: sete sil
    rsi = t57;

    // 0x1420514e5: mov r8, r10
    r8 = v4898;

    // 0x1420514e8: xor r8, rdi
    r8 = t58;

    // 0x1420514eb: imul r8, rdi
    r8 = t59;

    // 0x1420514ef: mov rcx, r8
    rcx = v5067;

    // 0x1420514f2: shr rcx, 0x3c
    rcx = t60;

    // 0x1420514f6: mov r9, r8
    r9 = v5067;

    // 0x1420514f9: shr r9, 0x20
    r9 = t61;

    // 0x1420514fd: shr r9, cl
    r9 = t62;

    // 0x142051500: xor r9, r8
    r9 = t63;

    // 0x142051503: imul r9, rdi
    r9 = t64;

    // 0x142051507: xor r9, rax
    r9 = t65;

    // 0x14205151c: sete al
    rax = t66;

    // 0x14205151f: and eax, esi
    rax = t67;

    // 0x142051525: imul rdx, rax
    rdx = t68;

    // 0x142051533: sub rax, rdx
    rax = t69;

    // 0x142051536: imul rax, r14
    rax = t70;

    // 0x14205153a: add rax, rdx
    rax = t71;

    // 0x142051547: mov r13, qword ptr [rbp - 0x50]
    r13 = v3662;

    // 0x14205154b: mov rsi, r13
    rsi = v5175;

    // 0x14205154e: xor rsi, rdx
    rsi = t72;

    // 0x142051551: imul rsi, rdx
    rsi = t73;

    // 0x142051555: mov rcx, rsi
    rcx = v5186;

    // 0x142051558: shr rcx, 0x3c
    rcx = t74;

    // 0x14205155c: mov rdi, rsi
    rdi = v5186;

    // 0x14205155f: shr rdi, 0x20
    rdi = t75;

    // 0x142051563: shr rdi, cl
    rdi = t76;

    // 0x142051570: mov r9, r13
    r9 = v5175;

    // 0x142051573: xor r9, r8
    r9 = t77;

    // 0x142051576: imul r9, r8
    r9 = t78;

    // 0x14205157a: mov rcx, r9
    rcx = v5226;

    // 0x14205157d: shr rcx, 0x3c
    rcx = t79;

    // 0x142051581: mov r10, r9
    r10 = v5226;

    // 0x142051584: shr r10, 0x20
    r10 = t80;

    // 0x142051588: shr r10, cl
    r10 = t81;

    // 0x14205158b: xor rdi, rsi
    rdi = t82;

    // 0x14205158e: imul rdi, rdx
    rdi = t83;

    // 0x142051592: xor r10, r9
    r10 = t84;

    // 0x142051595: imul r10, r8
    r10 = t85;

    // 0x142051599: xor r10, rdi
    r10 = t86;

    // 0x1420515a6: xor rdx, r10
    rdx = t87;

    // 0x1420515b3: mov r8, r13
    r8 = v5175;

    // 0x1420515b6: xor r8, rsi
    r8 = t88;

    // 0x1420515b9: imul r8, rsi
    r8 = t89;

    // 0x1420515bd: mov rcx, r8
    rcx = v5304;

    // 0x1420515c0: shr rcx, 0x3c
    rcx = t90;

    // 0x1420515c4: mov r9, r8
    r9 = v5304;

    // 0x1420515c7: shr r9, 0x20
    r9 = t91;

    // 0x1420515cb: shr r9, cl
    r9 = t92;

    // 0x1420515ce: xor r9, r8
    r9 = t93;

    // 0x1420515d1: imul r9, rsi
    r9 = t94;

    // 0x1420515d5: xor r9, rdi
    r9 = t95;

    // 0x1420515e2: xor r8, r9
    r8 = t96;

    // 0x1420515ef: mov r9, r13
    r9 = v5175;

    // 0x1420515f2: xor r9, rsi
    r9 = t97;

    // 0x1420515f5: imul r9, rsi
    r9 = t98;

    // 0x1420515f9: mov rcx, r9
    rcx = v5371;

    // 0x1420515fc: shr rcx, 0x3c
    rcx = t99;

    // 0x142051600: mov r10, r9
    r10 = v5371;

    // 0x142051603: shr r10, 0x20
    r10 = t100;

    // 0x142051607: shr r10, cl
    r10 = t101;

    // 0x14205160a: or r8, rdx
    r8 = t102;

    // 0x14205160d: xor r10, r9
    r10 = t103;

    // 0x142051610: imul r10, rsi
    r10 = t104;

    // 0x142051614: xor r10, rdi
    r10 = t105;

    // 0x142051621: xor rcx, r10
    rcx = t106;

    // 0x14205162e: mov r14, rbx
    r14 = v3882;

    // 0x142051642: sub rsi, rax
    rsi = t107;

    // 0x14205164b: or rcx, r8
    rcx = t108;

    // 0x14205164e: sete dl
    rdx = t109;

    // 0x142051651: mov r10, rdx
    r10 = v5497;

    // 0x14205165e: mov r9, r13
    r9 = v5175;

    // 0x142051661: xor r9, rdx
    r9 = t110;

    // 0x142051664: imul r9, rdx
    r9 = t111;

    // 0x142051668: mov rcx, r9
    rcx = v5512;

    // 0x14205166b: shr rcx, 0x3c
    rcx = t112;

    // 0x14205166f: mov r8, r9
    r8 = v5512;

    // 0x142051672: shr r8, 0x20
    r8 = t113;

    // 0x142051676: shr r8, cl
    r8 = t114;

    // 0x14205167c: mov r13, r10
    r13 = v5541;

    // 0x142051683: xor r8, r9
    r8 = t115;

    // 0x142051686: imul r8, rdx
    r8 = t116;

    // 0x14205168a: xor r8, rdi
    r8 = t117;

    // 0x14205168d: sub r8, rax
    r8 = t118;

    // 0x142051690: sub r8, rsi
    r8 = v5579;

    // 0x14205169d: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3274;

    // 0x1420516a4: mov r10, r11
    r10 = v5597;

    // 0x1420516a7: xor r10, r9
    r10 = v5595;

    // 0x1420516ae: mov rcx, r10
    rcx = v5608;

    // 0x1420516b5: mov rdi, r10
    rdi = v5608;

    // 0x1420516bc: shr rdi, cl
    rdi = v5623;

    // 0x1420516c9: add rdx, r8
    rdx = t119;

    // 0x1420516dd: mov r9, r11
    r9 = v5597;

    // 0x1420516e0: mov rbx, r11
    rbx = v5597;

    // 0x1420516e3: xor r9, r8
    r9 = v5658;

    // 0x1420516ea: mov rcx, r9
    rcx = v5671;

    // 0x1420516f1: mov r10, r9
    r10 = v5671;

    // 0x14205171c: xor r11, r10
    r11 = v5727;

    // 0x142051723: mov rcx, r11
    rcx = v5736;

    // 0x14205172a: mov r9, r11
    r9 = v5736;

    // 0x142051748: mov r11, rbx
    r11 = v5662;

    // 0x14205174b: mov r15, rbx
    r15 = v5662;

    // 0x14205174e: xor r11, r10
    r11 = v5783;

    // 0x142051755: mov rcx, r11
    rcx = v5796;

    // 0x14205175c: mov rbx, r11
    rbx = v5796;

    // 0x142051794: mov r13, r14
    r13 = v5449;

    // 0x14205179e: add r8, rax
    r8 = v5165;

    // 0x1420517ab: sub r9, r8
    r9 = t120;

    // 0x1420517cc: mov r11, r15
    r11 = v5787;

    // 0x1420517cf: xor r11, r10
    r11 = v5936;

    // 0x1420517d6: mov rcx, r11
    rcx = v5947;

    // 0x1420517dd: mov r14, r11
    r14 = v5947;

    // 0x1420517e4: shr r14, cl
    r14 = v5962;

    // 0x1420517f8: mov rdi, r14
    rdi = v5987;

    // 0x1420517fb: sub rdi, rax
    rdi = t121;

    // 0x1420517fe: sub rdi, rsi
    rdi = v6007;

    // 0x142051801: sub rdi, rdx
    rdi = v6015;

    // 0x142051804: sub rdi, r9
    rdi = v6023;

    // 0x142051811: mov r11, r15
    r11 = v5787;

    // 0x142051814: xor r11, r10
    r11 = v6039;

    // 0x14205181b: mov rcx, r11
    rcx = v6050;

    // 0x142051822: mov r14, r11
    r14 = v6050;

    // 0x142051836: add rcx, rdi
    rcx = t122;

    // 0x14205184b: mov rdi, r14
    rdi = v6100;

    // 0x14205184e: sub rdi, rax
    rdi = t123;

    // 0x142051851: sub rdi, rsi
    rdi = v6120;

    // 0x142051854: sub rdi, rdx
    rdi = v6128;

    // 0x142051862: sub rdi, r9
    rdi = v6136;

    // 0x142051865: sub rdi, rcx
    rdi = v6166;

    // 0x142051872: add rax, rdi
    rax = t124;

    // 0x142051875: add r8, qword ptr [rbp - 0xd0]
    r8 = t125;

    // 0x14205187c: add r8, r9
    r8 = v6192;

    // 0x14205187f: add r8, rcx
    r8 = v6200;

    // 0x14205188c: add rcx, r8
    rcx = t126;

    // 0x14205188f: mov rdx, rcx
    rdx = v6218;

    // 0x142051892: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3848;

    // 0x1420518a6: mov r14, qword ptr [rbp - 0x68]
    r14 = v3796;

    // 0x1420518b1: add rdx, rax
    rdx = v6226;

    // 0x1420518c5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3610;

    // 0x1420518c9: imul r15, rcx
    r15 = t127;

    // 0x1420518cd: sub rcx, r14
    rcx = v6299;

    // 0x1420518d0: mov rax, rcx
    rax = v6305;

    // 0x1420518d3: imul rax, qword ptr [rbp - 0x30]
    rax = t128;

    // 0x1420518d8: add r14, rax
    r14 = v6315;

    // 0x1420518db: sub r15, r14
    r15 = t129;

    // 0x1420518de: imul r15, qword ptr [rbp - 0x38]
    r15 = t130;

    // 0x1420518e3: add rax, r15
    rax = t131;

    // 0x1420518e6: sub rcx, rax
    rcx = t132;

    // 0x1420518e9: mov r9, qword ptr [rbp - 0x60]
    r9 = v3649;

    // 0x1420518ed: sub r9, r14
    r9 = t133;

    // 0x1420518f0: sub r9, r15
    r9 = t134;

    // 0x1420518f8: lea rax, [r14 + r15]
    rax = t135;

    // 0x1420518fc: add rax, r9
    rax = v6377;

    // 0x1420518ff: sub rcx, r9
    rcx = v6347;

    // 0x142051912: add rax, rcx
    rax = v6379;

    // 0x142051919: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3662;

    // 0x14205191d: mov eax, edx
    rax = t136;

    // 0x14205191f: and eax, 0x1d110c2
    rax = t137;

    // 0x142051924: add eax, eax
    rax = t138;

    // 0x142051926: mov edi, edx
    rdi = t139;

    // 0x142051928: sub edi, eax
    rdi = t140;

    // 0x14205192f: add edi, ecx
    rdi = t141;

    // 0x142051936: and edi, esi
    rdi = t142;

    // 0x142051938: mov r13, rdi
    r13 = v6488;

    // 0x14205193b: mov rdi, rdx
    rdi = v6440;

    // 0x14205193e: shr rdi, 0x1c
    rdi = t143;

    // 0x142051942: mov rsi, rdx
    rsi = v6440;

    // 0x142051945: shr rsi, 0x1b
    rsi = t144;

    // 0x142051949: and esi, 0x40ac377
    rsi = t145;

    // 0x142051956: lea r12d, [rdx + rcx]
    r12 = t146;

    // 0x14205195a: mov r10, rdx
    r10 = v6440;

    // 0x142051962: and r12d, edx
    r12 = t147;

    // 0x14205196b: setb r11b
    r11 = t148;

    // 0x14205196f: mov r8, rdi
    r8 = v6499;

    // 0x142051972: add r8d, r11d
    r8 = t149;

    // 0x14205197c: sub r8d, esi
    r8 = t150;

    // 0x14205197f: neg eax
    rax = t151;

    // 0x142051981: add eax, r10d
    rax = t152;

    // 0x142051984: add eax, 0x9d110c1
    rax = t153;

    // 0x142051989: and eax, edx
    rax = t154;

    // 0x142051994: setne dil
    rdi = t155;

    // 0x1420519a4: seta dl
    rdx = t156;

    // 0x1420519ad: seta r10b
    r10 = t157;

    // 0x1420519b1: lea eax, [rdi + r8]
    rax = t158;

    // 0x1420519b5: sub r8d, r10d
    r8 = t159;

    // 0x1420519bd: add r8d, ecx
    r8 = t160;

    // 0x1420519c0: mov ecx, r8d
    rcx = t160;

    // 0x1420519c3: and ecx, ebx
    rcx = t161;

    // 0x1420519d0: mov r12d, r8d
    r12 = t160;

    // 0x1420519d3: or r12d, ecx
    r12 = t162;

    // 0x1420519d6: sub eax, r10d
    rax = t163;

    // 0x1420519d9: mov ecx, eax
    rcx = t163;

    // 0x1420519db: and ecx, ebx
    rcx = t164;

    // 0x1420519dd: add eax, 0xa0563ba
    rax = t165;

    // 0x1420519e2: mov esi, eax
    rsi = t165;

    // 0x1420519e4: and esi, ebx
    rsi = t166;

    // 0x1420519e6: sub eax, edx
    rax = t167;

    // 0x1420519e8: sub eax, r12d
    rax = t168;

    // 0x1420519eb: mov ebx, eax
    rbx = t168;

    // 0x1420519f3: and ebx, r13d
    rbx = t169;

    // 0x1420519f6: shl rax, 0x1c
    rax = t170;

    // 0x1420519fa: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6495;

    // 0x142051a01: or rax, r13
    rax = t171;

    // 0x142051a0a: sete cl
    rcx = t172;

    // 0x142051a0d: and dil, cl
    rdi = t173;

    // 0x142051a17: setb cl
    rcx = t174;

    // 0x142051a1a: or cl, dil
    rcx = t175;

    // 0x142051a1d: add r12d, edx
    r12 = t176;

    // 0x142051a20: neg r12d
    r12 = t177;

    // 0x142051a2a: sete dil
    rdi = t178;

    // 0x142051a2e: and dl, dil
    rdx = t179;

    // 0x142051a33: seta bl
    rbx = t180;

    // 0x142051a36: or bl, dl
    rbx = t181;

    // 0x142051a42: and rax, rdx
    rax = t182;

    // 0x142051a45: sub rax, r14
    rax = t183;

    // 0x142051a48: sub cl, bl
    rcx = t184;

    // 0x142051a4a: movzx ecx, cl
    rcx = t185;

    // 0x142051a4d: shl rcx, 0x38
    rcx = t186;

    // 0x142051a51: add rax, rcx
    rax = t187;

    // 0x142051a54: sub rax, r15
    rax = t188;

    // 0x142051a57: sub rax, r9
    rax = v6963;

    // 0x142051a5a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6406;

    // 0x142051a61: sub rax, rdx
    rax = v6971;

    // 0x142051a64: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6387;

    // 0x142051a68: sub rcx, rdx
    rcx = v6989;

    // 0x142051a70: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6421;

    // 0x142051a74: add rdx, rax
    rdx = v7003;

    // 0x142051a77: sub rcx, rax
    rcx = v6991;

    // 0x142051a7a: mov rax, qword ptr [rbp - 0x18]
    rax = v6230;

    // 0x142051a7e: or rax, qword ptr [rbp - 0x58]
    rax = v6144;

    // 0x142051a8a: add rcx, rdx
    rcx = v7005;

    // 0x142051a9b: mov r14, qword ptr [rbp - 0x120]
    r14 = v3623;

    // 0x142051aa2: imul rax, r14
    rax = t189;

    // 0x142051aa6: mov r12, qword ptr [rbp - 0x118]
    r12 = v3714;

    // 0x142051aad: sub r14, r12
    r14 = t190;

    // 0x142051ab0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5129;

    // 0x142051ab4: imul rcx, r14
    rcx = t191;

    // 0x142051ab8: add r12, rcx
    r12 = t192;

    // 0x142051abb: sub rax, r12
    rax = t193;

    // 0x142051abe: imul rax, qword ptr [rbp - 0x38]
    rax = t194;

    // 0x142051ac3: add r12, rax
    r12 = t195;

    // 0x142051ac6: add rax, rcx
    rax = t196;

    // 0x142051ac9: sub r14, rax
    r14 = t197;

    // 0x142051acc: shl r8, 0x1c
    r8 = t198;

    // 0x142051ad0: or r8, r13
    r8 = t199;

    // 0x142051ad3: mov r15, qword ptr [rbp - 0xe8]
    r15 = v6569;

    // 0x142051adf: lea ebx, [r15 + rax]
    rbx = t200;

    // 0x142051ae8: and ebx, eax
    rbx = t201;

    // 0x142051aea: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3701;

    // 0x142051af1: sub rdx, r12
    rdx = t202;

    // 0x142051af9: sub r14, rdx
    r14 = v7124;

    // 0x142051afc: mov rdi, r14
    rdi = v7177;

    // 0x142051b04: lea rax, [r12 + rdx]
    rax = v7108;

    // 0x142051b08: add rax, rdi
    rax = v7191;

    // 0x142051b0b: neg r12
    r12 = t203;

    // 0x142051b0e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2797;

    // 0x142051b1b: mov r9, qword ptr [rbp - 0x50]
    r9 = v3662;

    // 0x142051b1f: mov rsi, r9
    rsi = v7226;

    // 0x142051b22: shr rsi, 0x38
    rsi = t204;

    // 0x142051b26: shr r9, 0x37
    r9 = t205;

    // 0x142051b2a: and r9b, 0x23
    r9 = t206;

    // 0x142051b2e: mov r13, r9
    r13 = v7244;

    // 0x142051b3a: setb r9b
    r9 = t207;

    // 0x142051b45: sete r15b
    r15 = t208;

    // 0x142051b49: and r11b, r15b
    r11 = t209;

    // 0x142051b4c: or r11b, r9b
    r11 = t210;

    // 0x142051b55: seta bl
    rbx = t211;

    // 0x142051b58: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6516;

    // 0x142051b5f: add r9d, r10d
    r9 = t212;

    // 0x142051b62: neg r9d
    r9 = t213;

    // 0x142051b6c: sete r9b
    r9 = t214;

    // 0x142051b70: and r10b, r9b
    r10 = t215;

    // 0x142051b73: or r10b, bl
    r10 = t216;

    // 0x142051b76: add r10b, r13b
    r10 = t217;

    // 0x142051b79: add r11b, sil
    r11 = t218;

    // 0x142051b7c: sub r11b, r10b
    r11 = t219;

    // 0x142051b89: and r8, rsi
    r8 = t220;

    // 0x142051b8c: add r11b, 0x91
    r11 = t221;

    // 0x142051b90: movzx esi, r11b
    rsi = t222;

    // 0x142051b94: shl rsi, 0x38
    rsi = t223;

    // 0x142051b98: or r8, rsi
    r8 = t224;

    // 0x142051b9b: shr r8, cl
    r8 = t225;

    // 0x142051b9e: mov rcx, r12
    rcx = v7201;

    // 0x142051ba1: sub rcx, rdx
    rcx = v7407;

    // 0x142051ba4: sub rcx, rdi
    rcx = v7409;

    // 0x142051ba7: add rcx, r8
    rcx = t226;

    // 0x142051baa: sub r14, rdi
    r14 = v7177;

    // 0x142051bad: mov r15, qword ptr [rbp - 0x48]
    r15 = v5903;

    // 0x142051bb5: add rax, rcx
    rax = v7193;

    // 0x142051bb8: sub r14, rcx
    r14 = v7433;

    // 0x142051bbb: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7023;

    // 0x142051bc3: add r14, rax
    r14 = v7447;

    // 0x142051bd4: mov r9, qword ptr [rbp - 0x70]
    r9 = v3636;

    // 0x142051bdc: mov r8, qword ptr [rbp - 0x38]
    r8 = v2809;

    // 0x142051be0: mov edx, r8d
    rdx = t2;

    // 0x142051be3: xor dl, 1
    rdx = t227;

    // 0x142051be6: movzx edx, dl
    rdx = t228;

    // 0x142051be9: or rdx, r15
    rdx = v7500;

    // 0x142051bec: mov r11, qword ptr [rbp - 0x20]
    r11 = v5451;

    // 0x142051bf0: or rdx, r11
    rdx = v7502;

    // 0x142051bf3: mov r10, qword ptr [rbp - 0x28]
    r10 = v5541;

    // 0x142051bf7: or rdx, r10
    rdx = v7511;

    // 0x142051bfa: or rdx, qword ptr [rbp - 0x58]
    rdx = v7520;

    // 0x142051bfe: imul rdx, r9
    rdx = t229;

    // 0x142051c10: imul rdi, rdx
    rdi = t230;

    // 0x142051c14: add rdi, rcx
    rdi = t231;

    // 0x142051c1b: imul rdx, rax
    rdx = t232;

    // 0x142051c1f: add rdx, r9
    rdx = t233;

    // 0x142051c22: add rdx, qword ptr [rbp - 0x78]
    rdx = v7562;

    // 0x142051c2b: add rdx, rdi
    rdx = v7546;

    // 0x142051c2e: mov rax, qword ptr [rbp - 0x80]
    rax = v3781;

    // 0x142051c32: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3649;

    // 0x142051c36: sub rcx, rax
    rcx = v7592;

    // 0x142051c39: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5129;

    // 0x142051c3d: or rdi, r8
    rdi = t234;

    // 0x142051c44: or rdi, r11
    rdi = v7604;

    // 0x142051c47: or rdi, rbx
    rdi = v7622;

    // 0x142051c4a: or r15, r10
    r15 = v7518;

    // 0x142051c51: or rdi, r15
    rdi = v7629;

    // 0x142051c54: imul rdi, rcx
    rdi = t235;

    // 0x142051c58: add rdi, rax
    rdi = v7661;

    // 0x142051c5b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3796;

    // 0x142051c61: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3688;

    // 0x142051c68: or eax, r9d
    rax = t236;

    // 0x142051c6b: lea esi, [rcx + r9]
    rsi = t237;

    // 0x142051c6f: mov r10, rcx
    r10 = v7673;

    // 0x142051c72: mov ecx, esi
    rcx = t237;

    // 0x142051c7c: mov eax, r9d
    rax = t238;

    // 0x142051c7f: and eax, r11d
    rax = t239;

    // 0x142051c82: and ecx, r11d
    rcx = t240;

    // 0x142051c88: mov r8, r9
    r8 = v7677;

    // 0x142051c8b: mov r12, r9
    r12 = v7677;

    // 0x142051c8e: shr r8, 0x1f
    r8 = t241;

    // 0x142051c92: mov r13d, r8d
    r13 = t242;

    // 0x142051c95: and r13d, r11d
    r13 = t243;

    // 0x142051c98: mov r9, r10
    r9 = v7690;

    // 0x142051c9f: lea r15d, [r9 + r8]
    r15 = t244;

    // 0x142051ca3: or r8d, r9d
    r8 = t245;

    // 0x142051cb2: seta r10b
    r10 = t246;

    // 0x142051cb6: add r15d, ebx
    r15 = t244;

    // 0x142051cb9: mov eax, r15d
    rax = t244;

    // 0x142051cbc: and eax, r11d
    rax = t247;

    // 0x142051cc2: sub r15d, r10d
    r15 = t248;

    // 0x142051cc5: and r11d, r15d
    r11 = t249;

    // 0x142051cc8: shl r15, 0x1f
    r15 = t250;

    // 0x142051ccc: or rsi, r15
    rsi = v7849;

    // 0x142051ccf: mov rcx, r12
    rcx = v7732;

    // 0x142051cd2: shr rcx, 0x3e
    rcx = t251;

    // 0x142051cd6: mov r15, qword ptr [rbp - 0x68]
    r15 = v3796;

    // 0x142051ce5: or r12b, cl
    r12 = t252;

    // 0x142051cfd: mov r13, qword ptr [rbp - 0x110]
    r13 = v4694;

    // 0x142051d04: mov r15, qword ptr [rbp - 0x108]
    r15 = v4764;

    // 0x142051d26: mov r12, qword ptr [rbp - 0x128]
    r12 = v3253;

    // 0x142051d2d: mov rax, qword ptr [rbp - 0xa0]
    rax = v6278;

    // 0x142051d38: mov rax, qword ptr [rbp - 0x40]
    rax = v7045;

    // 0x142051d50: seta al
    rax = t253;

    // 0x142051d53: add r8d, r10d
    r8 = t254;

    // 0x142051d56: neg r8d
    r8 = t255;

    // 0x142051d60: sete dl
    rdx = t256;

    // 0x142051d63: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7874;

    // 0x142051d67: add dil, cl
    rdi = t252;

    // 0x142051d6a: add dil, bl
    rdi = t252;

    // 0x142051d6d: and r10b, dl
    r10 = t257;

    // 0x142051d70: or r10b, al
    r10 = t258;

    // 0x142051d73: add r10b, byte ptr [rbp - 0x70]
    r10 = t259;

    // 0x142051d77: sub dil, r10b
    rdi = t260;

    // 0x142051d84: and rax, rsi
    rax = t261;

    // 0x142051d87: movzx ecx, dil
    rcx = t262;

    // 0x142051d8b: shl rcx, 0x3e
    rcx = t263;

    // 0x142051d8f: or rax, rcx
    rax = t264;

    // 0x142051d92: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3675;

    // 0x142051d99: sub rsi, rax
    rsi = t265;

    // 0x142051d9c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7604;

    // 0x142051da0: imul rdi, rsi
    rdi = t266;

    // 0x142051dae: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2797;

    // 0x142051db8: sub rcx, rax
    rcx = t267;

    // 0x142051dbb: sub rcx, rdi
    rcx = t268;

    // 0x142051dc8: add rdx, rcx
    rdx = t269;

    // 0x142051dcb: add rax, rdi
    rax = t270;

    // 0x142051dce: mov rcx, rsi
    rcx = v8140;

    // 0x142051dd1: sub rcx, rdi
    rcx = t271;

    // 0x142051dd4: mov r9, qword ptr [rbp - 0x20]
    r9 = v5451;

    // 0x142051ddc: add rax, rdx
    rax = v8191;

    // 0x142051ddf: sub rcx, rdx
    rcx = v8201;

    // 0x142051de2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7023;

    // 0x142051de6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7636;

    // 0x142051dea: or rdx, rsi
    rdx = v8231;

    // 0x142051df1: mov rdi, rdx
    rdi = v8235;

    // 0x142051df4: add rcx, rax
    rcx = v8215;

    // 0x142051dff: mov rax, qword ptr [rbp - 0x38]
    rax = v2809;

    // 0x142051e03: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3274;

    // 0x142051e2a: add rcx, r15
    rcx = v8269;

    // 0x142051e2d: mov rax, qword ptr [rbp - 0x130]
    rax = v3952;

    // 0x142051e34: sub rax, r15
    rax = v8295;

    // 0x142051e37: add rax, rdx
    rax = v8297;

    // 0x142051e3e: add rcx, rax
    rcx = v8313;

    // 0x142051e41: sub rdx, rax
    rdx = v8283;

    // 0x142051e48: add rdx, rcx
    rdx = v8317;

    // 0x142051e60: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3688;

    // 0x142051e67: sub rax, r9
    rax = t272;

    // 0x142051e74: add rcx, rax
    rcx = t273;

    // 0x142051e77: mov r14, qword ptr [rbp - 0x18]
    r14 = v6230;

    // 0x142051e7f: add rcx, r9
    rcx = v8365;

    // 0x142051e93: or rdx, qword ptr [rbp - 0x178]
    rdx = v3210;

    // 0x142051e9a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3701;

    // 0x142051ea1: sub rcx, r15
    rcx = v8428;

    // 0x142051ea4: or rdx, rsi
    rdx = v8421;

    // 0x142051ea7: imul rdx, rcx
    rdx = v8430;

    // 0x142051eab: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3727;

    // 0x142051eb2: sub r9, rcx
    r9 = t274;

    // 0x142051eb9: add r9, rcx
    r9 = v8449;

    // 0x142051ebc: add rdx, r15
    rdx = v8445;

    // 0x142051ebf: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3753;

    // 0x142051ed7: mov r10, qword ptr [rbp - 0x168]
    r10 = v3740;

    // 0x142051f08: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3240;

    // 0x142051f20: or rdi, rdx
    rdi = v8568;

    // 0x142051f23: or rdi, rsi
    rdi = v8575;

    // 0x142051f26: mov r8, qword ptr [rbp - 0x28]
    r8 = v5541;

    // 0x142051f2a: mov rax, r8
    rax = v8589;

    // 0x142051f2d: mov r13, qword ptr [rbp - 0x58]
    r13 = v6144;

    // 0x142051f31: or rax, r13
    rax = v8593;

    // 0x142051f34: or rax, rdi
    rax = v8582;

    // 0x142051f3b: mul rcx
    rax = v8503;

    // 0x142051f3e: add rdx, r10
    rdx = v8609;

    // 0x142051f7e: mov rax, qword ptr [rbp - 0x170]
    rax = v3766;

    // 0x142051f85: imul rcx, rax
    rcx = t275;

    // 0x142051f89: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4637;

    // 0x142051f8d: sub rax, rdi
    rax = v8686;

    // 0x142051f90: mov rsi, rax
    rsi = v8694;

    // 0x142051f93: mov r10, qword ptr [rbp - 0x30]
    r10 = v5129;

    // 0x142051f97: imul rsi, r10
    rsi = t276;

    // 0x142051f9b: add rdi, rsi
    rdi = v8706;

    // 0x142051f9e: sub rcx, rdi
    rcx = t277;

    // 0x142051fa1: mov r11, qword ptr [rbp - 0x38]
    r11 = v2809;

    // 0x142051fa5: imul rcx, r11
    rcx = t278;

    // 0x142051fa9: sub rdx, rdi
    rdx = t279;

    // 0x142051fac: mov r9, rdi
    r9 = v8710;

    // 0x142051faf: sub rdx, rcx
    rdx = t280;

    // 0x142051fbc: add rdi, rdx
    rdi = t281;

    // 0x142051fbf: add rsi, rcx
    rsi = t282;

    // 0x142051fc2: sub rax, rsi
    rax = t283;

    // 0x142051fc5: mov rsi, r15
    rsi = v8269;

    // 0x142051fc8: sub rsi, r9
    rsi = t284;

    // 0x142051fcb: lea rdx, [r9 + rcx]
    rdx = t285;

    // 0x142051fcf: sub rsi, rcx
    rsi = t286;

    // 0x142051fd2: mov r15, qword ptr [rbp - 0x20]
    r15 = v5451;

    // 0x142051fda: add rdx, rdi
    rdx = v8786;

    // 0x142051fdd: sub rax, rdi
    rax = v8768;

    // 0x142051fe0: sub rsi, rdi
    rsi = v8788;

    // 0x142051fe3: mov rcx, rax
    rcx = v8810;

    // 0x142051fea: add rdx, rcx
    rdx = v8802;

    // 0x142051fed: sub rsi, rcx
    rsi = v8818;

    // 0x142051ff0: sub rax, rcx
    rax = v8810;

    // 0x142051ff3: mov r9, qword ptr [rbp - 0x48]
    r9 = v5903;

    // 0x142051ffb: add rdx, rsi
    rdx = v8832;

    // 0x142051ffe: sub rax, rsi
    rax = v8848;

    // 0x142052006: add rax, rdx
    rax = v8862;

    // 0x142052026: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6100;

    // 0x14205202d: sub rdx, rax
    rdx = v8915;

    // 0x14205203d: add rax, qword ptr [rbp - 0xd0]
    rax = v3597;

    // 0x142052055: add rdx, rcx
    rdx = v8945;

    // 0x14205206a: imul rax, r10
    rax = t287;

    // 0x142052078: imul rdx, r10
    rdx = t288;

    // 0x142052086: add rcx, rdx
    rcx = t289;

    // 0x142052089: imul rcx, r11
    rcx = t290;

    // 0x14205208d: sub rdx, rcx
    rdx = t291;

    // 0x14205209a: add rsi, rdx
    rsi = t292;

    // 0x1420520a1: sub rdx, rsi
    rdx = v9002;

    // 0x1420520ae: add rdi, rdx
    rdi = t293;

    // 0x1420520b5: sub rdx, rdi
    rdx = v9024;

    // 0x1420520c2: add r8, rdx
    r8 = t294;

    // 0x1420520c9: sub rdx, r8
    rdx = v9046;

    // 0x1420520d6: add r9, rdx
    r9 = t295;

    // 0x1420520dd: sub rdx, r9
    rdx = v9068;

    // 0x1420520ea: add r10, rdx
    r10 = t296;

    // 0x1420520f1: add rax, qword ptr [rbp - 0xc0]
    rax = t297;

    // 0x1420520f8: add rax, rcx
    rax = t298;

    // 0x1420520fb: add rax, rsi
    rax = v9120;

    // 0x1420520fe: add rax, rdi
    rax = v9128;

    // 0x142052101: add rax, r8
    rax = v9136;

    // 0x142052104: add rax, r9
    rax = v9144;

    // 0x142052107: add rax, r10
    rax = v9152;

    // 0x142052114: add rcx, rax
    rcx = t299;

    // 0x142052117: add rcx, qword ptr [rbp - 0xa0]
    rcx = t300;

    // 0x142052125: pop rbp
    rbp = v2057;

    // 0x140484ab6: mov rsp, r12
    rsp = v7973;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7988;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7469;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7582;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7665;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8248;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8337;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8391;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8471;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8463;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8882;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9218;

    // 0x14014ff7b: mov rax, rcx
    rax = v9212;

    // 0x14014ff88: mov r10, rsi
    r10 = v9346;

    // 0x14014ff8b: imul r10, r8
    r10 = t301;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9354;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t302;

    // 0x14014ff96: mov rcx, r10
    rcx = v9354;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t303;

    // 0x14014ff9d: shr rbx, cl
    rbx = t304;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9268;

    // 0x14014ffa3: xor rbx, r10
    rbx = t305;

    // 0x14014ffa6: imul rbx, r8
    rbx = t306;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t307;

    // 0x14014ffad: shl rax, 0x30
    rax = t308;

    // 0x14014ffb1: or rax, r9
    rax = t309;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t310;

    // 0x14014ffc9: neg rcx
    rcx = t311;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t312;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t313;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t314;

    // 0x14014fff8: imul rdx, rbx
    rdx = t315;

    // 0x140150003: sub r9, rdx
    r9 = t316;

    // 0x140150006: mov rdx, rax
    rdx = v9410;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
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
    *(uint8_t*)0x7fff001fee77 = t324;
    *(uint8_t*)0x7fff001fee76 = t325;
    *(uint8_t*)0x7fff001fee75 = t326;
    *(uint8_t*)0x7fff001fee74 = t327;
    *(uint8_t*)0x7fff001fee73 = t328;
    *(uint8_t*)0x7fff001fee72 = t329;
    *(uint8_t*)0x7fff001fee71 = t330;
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
    *(uint8_t*)0x7fff001fee97 = t331;
    *(uint8_t*)0x7fff001fee96 = t332;
    *(uint8_t*)0x7fff001fee95 = t333;
    *(uint8_t*)0x7fff001fee94 = t334;
    *(uint8_t*)0x7fff001fee93 = t335;
    *(uint8_t*)0x7fff001fee92 = t336;
    *(uint8_t*)0x7fff001fee91 = t337;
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
    *(uint8_t*)0x7fff001feecf = t338;
    *(uint8_t*)0x7fff001feece = t339;
    *(uint8_t*)0x7fff001feecd = t340;
    *(uint8_t*)0x7fff001feecc = t341;
    *(uint8_t*)0x7fff001feecb = t342;
    *(uint8_t*)0x7fff001feeca = t343;
    *(uint8_t*)0x7fff001feec9 = t344;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t345;
    *(uint8_t*)0x7fff001fee26 = t346;
    *(uint8_t*)0x7fff001fee25 = t347;
    *(uint8_t*)0x7fff001fee24 = t348;
    *(uint8_t*)0x7fff001fee23 = t349;
    *(uint8_t*)0x7fff001fee22 = t350;
    *(uint8_t*)0x7fff001fee21 = t351;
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
    *(uint8_t*)0x7fff001fef2f = t352;
    *(uint8_t*)0x7fff001fef2e = t353;
    *(uint8_t*)0x7fff001fef2d = t354;
    *(uint8_t*)0x7fff001fef2c = t355;
    *(uint8_t*)0x7fff001fef2b = t356;
    *(uint8_t*)0x7fff001fef2a = t357;
    *(uint8_t*)0x7fff001fef29 = t358;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t359;
    *(uint8_t*)0x7fff001fef3e = t360;
    *(uint8_t*)0x7fff001fef3d = t361;
    *(uint8_t*)0x7fff001fef3c = t362;
    *(uint8_t*)0x7fff001fef3b = t363;
    *(uint8_t*)0x7fff001fef3a = t364;
    *(uint8_t*)0x7fff001fef39 = t365;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t366;
    *(uint8_t*)0x7fff001fef46 = t367;
    *(uint8_t*)0x7fff001fef45 = t368;
    *(uint8_t*)0x7fff001fef44 = t369;
    *(uint8_t*)0x7fff001fef43 = t370;
    *(uint8_t*)0x7fff001fef42 = t371;
    *(uint8_t*)0x7fff001fef41 = t372;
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
    *(uint8_t*)0x7fff001fef67 = t373;
    *(uint8_t*)0x7fff001fef66 = t374;
    *(uint8_t*)0x7fff001fef65 = t375;
    *(uint8_t*)0x7fff001fef64 = t376;
    *(uint8_t*)0x7fff001fef63 = t377;
    *(uint8_t*)0x7fff001fef62 = t378;
    *(uint8_t*)0x7fff001fef61 = t379;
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
    *(uint8_t*)0x7fff001fef97 = t380;
    *(uint8_t*)0x7fff001fef96 = t381;
    *(uint8_t*)0x7fff001fef95 = t382;
    *(uint8_t*)0x7fff001fef94 = t383;
    *(uint8_t*)0x7fff001fef93 = t384;
    *(uint8_t*)0x7fff001fef92 = t385;
    *(uint8_t*)0x7fff001fef91 = t386;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t387;
    *(uint8_t*)0x7fff001fef9e = t388;
    *(uint8_t*)0x7fff001fef9d = t389;
    *(uint8_t*)0x7fff001fef9c = t390;
    *(uint8_t*)0x7fff001fef9b = t391;
    *(uint8_t*)0x7fff001fef9a = t392;
    *(uint8_t*)0x7fff001fef99 = t393;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t394;
    *(uint8_t*)0x7fff001fefb6 = t395;
    *(uint8_t*)0x7fff001fefb5 = t396;
    *(uint8_t*)0x7fff001fefb4 = t397;
    *(uint8_t*)0x7fff001fefb3 = t398;
    *(uint8_t*)0x7fff001fefb2 = t399;
    *(uint8_t*)0x7fff001fefb1 = t400;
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

    // 0x14047699f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f6501d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f6502e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142050d3e: push rbp
    *(uint8_t*)0x7fff001fee37 = t373;
    *(uint8_t*)0x7fff001fee36 = t374;
    *(uint8_t*)0x7fff001fee35 = t375;
    *(uint8_t*)0x7fff001fee34 = t376;
    *(uint8_t*)0x7fff001fee33 = t377;
    *(uint8_t*)0x7fff001fee32 = t378;
    *(uint8_t*)0x7fff001fee31 = t379;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142050d51: mov edx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t401;

    // 0x142050d6e: shr edx, 0x1f
    *(bytes<0>*)<sym> = t402;

    // 0x142050d95: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x142050da0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t403;
    *(uint8_t*)0x7fff001fedfe = t404;
    *(uint8_t*)0x7fff001fedfd = t405;
    *(uint8_t*)0x7fff001fedfc = t406;
    *(uint8_t*)0x7fff001fedfb = t407;
    *(uint8_t*)0x7fff001fedfa = t408;
    *(uint8_t*)0x7fff001fedf9 = t409;
    *(uint64_t*)0x7fff001fedf8 = v2809;

    // 0x142050dae: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd2dc7fc4886621c9;

    // 0x142050db1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142050dc1: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd2dc7fc4886621ca;

    // 0x142050dd8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2911;

    // 0x142050de5: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x142050df4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2973;

    // 0x142050e15: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3009;

    // 0x142050e3c: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2903;

    // 0x142050e4a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3113;

    // 0x142050e58: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x57;
    *(uint8_t*)0x7fff001fedae = 0xc2;
    *(uint8_t*)0x7fff001fedad = 0x52;
    *(uint8_t*)0x7fff001fedac = 0x17;
    *(uint8_t*)0x7fff001fedab = 0xa5;
    *(uint8_t*)0x7fff001fedaa = 0x43;
    *(uint8_t*)0x7fff001feda9 = 0x51;
    *(uint64_t*)0x7fff001feda8 = v2797;

    // 0x142050e79: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3174;

    // 0x142050e89: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbb186ca35bb350e7;

    // 0x142050e8f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3210;

    // 0x142050ea2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbb186ca35bb350e8;

    // 0x142050ea8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3240;

    // 0x142050f4e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3274;

    // 0x142050f7a: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3333;

    // 0x142050f95: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x142050fd1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142050fd4: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v3253;

    // 0x142050fde: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xe3;
    *(uint8_t*)0x7fff001fed66 = 0x2b;
    *(uint8_t*)0x7fff001fed65 = 0x74;
    *(uint8_t*)0x7fff001fed64 = 0x16;
    *(uint8_t*)0x7fff001fed63 = 0xfe;
    *(uint8_t*)0x7fff001fed62 = 0x5f;
    *(uint8_t*)0x7fff001fed61 = 0xa9;
    *(uint64_t*)0x7fff001fed60 = v3597;

    // 0x142050fe9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t410;
    *(uint8_t*)0x7fff001fedf6 = t411;
    *(uint8_t*)0x7fff001fedf5 = t412;
    *(uint8_t*)0x7fff001fedf4 = t413;
    *(uint8_t*)0x7fff001fedf3 = t414;
    *(uint8_t*)0x7fff001fedf2 = t415;
    *(uint8_t*)0x7fff001fedf1 = t416;
    *(uint64_t*)0x7fff001fedf0 = v3610;

    // 0x142050ff1: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t417;
    *(uint8_t*)0x7fff001fed16 = t418;
    *(uint8_t*)0x7fff001fed15 = t419;
    *(uint8_t*)0x7fff001fed14 = t420;
    *(uint8_t*)0x7fff001fed13 = t421;
    *(uint8_t*)0x7fff001fed12 = t422;
    *(uint8_t*)0x7fff001fed11 = t423;
    *(uint64_t*)0x7fff001fed10 = v3623;

    // 0x142050ffc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v3636;

    // 0x142051004: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t424;
    *(uint8_t*)0x7fff001fedd6 = t425;
    *(uint8_t*)0x7fff001fedd5 = t426;
    *(uint8_t*)0x7fff001fedd4 = t427;
    *(uint8_t*)0x7fff001fedd3 = t428;
    *(uint8_t*)0x7fff001fedd2 = t429;
    *(uint8_t*)0x7fff001fedd1 = t430;
    *(uint64_t*)0x7fff001fedd0 = v3649;

    // 0x14205100f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t431;
    *(uint8_t*)0x7fff001fede6 = t432;
    *(uint8_t*)0x7fff001fede5 = t433;
    *(uint8_t*)0x7fff001fede4 = t434;
    *(uint8_t*)0x7fff001fede3 = t435;
    *(uint8_t*)0x7fff001fede2 = t436;
    *(uint8_t*)0x7fff001fede1 = t437;
    *(uint64_t*)0x7fff001fede0 = v3662;

    // 0x14205101a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t438;
    *(uint8_t*)0x7fff001fecfe = t439;
    *(uint8_t*)0x7fff001fecfd = t440;
    *(uint8_t*)0x7fff001fecfc = t441;
    *(uint8_t*)0x7fff001fecfb = t442;
    *(uint8_t*)0x7fff001fecfa = t443;
    *(uint8_t*)0x7fff001fecf9 = t444;
    *(uint64_t*)0x7fff001fecf8 = v3675;

    // 0x142051028: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t445;
    *(uint8_t*)0x7fff001fed7e = t446;
    *(uint8_t*)0x7fff001fed7d = t447;
    *(uint8_t*)0x7fff001fed7c = t448;
    *(uint8_t*)0x7fff001fed7b = t449;
    *(uint8_t*)0x7fff001fed7a = t450;
    *(uint8_t*)0x7fff001fed79 = t451;
    *(uint64_t*)0x7fff001fed78 = v3688;

    // 0x142051036: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t452;
    *(uint8_t*)0x7fff001fed6e = t453;
    *(uint8_t*)0x7fff001fed6d = t454;
    *(uint8_t*)0x7fff001fed6c = t455;
    *(uint8_t*)0x7fff001fed6b = t456;
    *(uint8_t*)0x7fff001fed6a = t457;
    *(uint8_t*)0x7fff001fed69 = t458;
    *(uint64_t*)0x7fff001fed68 = v3701;

    // 0x142051044: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t459;
    *(uint8_t*)0x7fff001fed1e = t460;
    *(uint8_t*)0x7fff001fed1d = t461;
    *(uint8_t*)0x7fff001fed1c = t462;
    *(uint8_t*)0x7fff001fed1b = t463;
    *(uint8_t*)0x7fff001fed1a = t464;
    *(uint8_t*)0x7fff001fed19 = t465;
    *(uint64_t*)0x7fff001fed18 = v3714;

    // 0x142051052: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t466;
    *(uint8_t*)0x7fff001fecde = t467;
    *(uint8_t*)0x7fff001fecdd = t468;
    *(uint8_t*)0x7fff001fecdc = t469;
    *(uint8_t*)0x7fff001fecdb = t470;
    *(uint8_t*)0x7fff001fecda = t471;
    *(uint8_t*)0x7fff001fecd9 = t472;
    *(uint64_t*)0x7fff001fecd8 = v3727;

    // 0x142051060: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3740;

    // 0x14205106e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3753;

    // 0x14205107c: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t473;
    *(uint8_t*)0x7fff001fecc6 = t474;
    *(uint8_t*)0x7fff001fecc5 = t475;
    *(uint8_t*)0x7fff001fecc4 = t476;
    *(uint8_t*)0x7fff001fecc3 = t477;
    *(uint8_t*)0x7fff001fecc2 = t478;
    *(uint8_t*)0x7fff001fecc1 = t479;
    *(uint64_t*)0x7fff001fecc0 = v3766;

    // 0x142051091: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3781;

    // 0x1420510a3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3796;

    // 0x1420510af: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x1;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x1420510d4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3848;

    // 0x142051133: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x39;
    *(uint8_t*)0x7fff001fed06 = 0x1f;
    *(uint8_t*)0x7fff001fed05 = 0xcc;
    *(uint8_t*)0x7fff001fed04 = 0xde;
    *(uint8_t*)0x7fff001fed03 = 0x2f;
    *(uint8_t*)0x7fff001fed02 = 0xa2;
    *(uint8_t*)0x7fff001fed01 = 0x93;
    *(uint64_t*)0x7fff001fed00 = v3952;

    // 0x142051150: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001feca0 = v3981;

    // 0x142051198: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x47;
    *(uint8_t*)0x7fff001fecf6 = 0x8a;
    *(uint8_t*)0x7fff001fecf5 = 0x72;
    *(uint8_t*)0x7fff001fecf4 = 0x82;
    *(uint8_t*)0x7fff001fecf3 = 0xa6;
    *(uint8_t*)0x7fff001fecf2 = 0xd0;
    *(uint8_t*)0x7fff001fecf1 = 0x2f;
    *(uint64_t*)0x7fff001fecf0 = v4066;

    // 0x1420511ae: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xa8;
    *(uint8_t*)0x7fff001fecee = 0xde;
    *(uint8_t*)0x7fff001feced = 0xb0;
    *(uint8_t*)0x7fff001fecec = 0xe1;
    *(uint8_t*)0x7fff001feceb = 0x31;
    *(uint8_t*)0x7fff001fecea = 0x78;
    *(uint8_t*)0x7fff001fece9 = 0x60;
    *(uint64_t*)0x7fff001fece8 = v4093;

    // 0x1420511b9: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xff;
    *(uint8_t*)0x7fff001fece6 = 0xff;
    *(uint8_t*)0x7fff001fece5 = 0xff;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v4112;

    // 0x1420511d8: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint8_t*)0x7fff001feca8 = 0xff;
    *(uint8_t*)0x7fff001feca7 = 0xa8;
    *(uint8_t*)0x7fff001feca6 = 0xde;
    *(uint8_t*)0x7fff001feca5 = 0xb0;
    *(uint8_t*)0x7fff001feca4 = 0xe1;
    *(uint128_t*)0x7fff001feca0 = 0xffffffffffffffffa8deb0e13178608c;

    // 0x1420512a7: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001feca3 = 0xae;
    *(uint8_t*)0x7fff001feca2 = 0x82;
    *(uint8_t*)0x7fff001feca1 = 0xe0;
    *(uint32_t*)0x7fff001feca0 = 0xae82e08d;

    // 0x14205137e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4637;

    // 0x1420513a6: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t480;
    *(uint8_t*)0x7fff001fed26 = t481;
    *(uint8_t*)0x7fff001fed25 = t482;
    *(uint8_t*)0x7fff001fed24 = t483;
    *(uint8_t*)0x7fff001fed23 = t484;
    *(uint8_t*)0x7fff001fed22 = t485;
    *(uint8_t*)0x7fff001fed21 = t486;
    *(uint64_t*)0x7fff001fed20 = v4694;

    // 0x1420513e4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v4764;

    // 0x142051514: cmp r9, rax
    *(bytes<0>*)<sym> = t487;

    // 0x14205151f: and eax, esi
    *(bytes<0>*)<sym> = t488;

    // 0x142051521: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t489;
    *(uint8_t*)0x7fff001fee06 = t490;
    *(uint8_t*)0x7fff001fee05 = t491;
    *(uint8_t*)0x7fff001fee04 = t492;
    *(uint8_t*)0x7fff001fee03 = t493;
    *(uint8_t*)0x7fff001fee02 = t494;
    *(uint8_t*)0x7fff001fee01 = t495;
    *(uint64_t*)0x7fff001fee00 = v5129;

    // 0x142051629: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0xba;

    // 0x142051634: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5451;

    // 0x14205167f: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5541;

    // 0x1420517b2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5903;

    // 0x1420517f1: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x53;
    *(uint8_t*)0x7fff001fed36 = 0x8a;
    *(uint8_t*)0x7fff001fed35 = 0xa7;
    *(uint8_t*)0x7fff001fed34 = 0x26;
    *(uint8_t*)0x7fff001fed33 = 0x15;
    *(uint8_t*)0x7fff001fed32 = 0x9;
    *(uint8_t*)0x7fff001fed31 = 0xd5;
    *(uint64_t*)0x7fff001fed30 = v5987;

    // 0x142051844: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x1a;
    *(uint8_t*)0x7fff001fed3e = 0x34;
    *(uint8_t*)0x7fff001fed3d = 0x82;
    *(uint8_t*)0x7fff001fed3c = 0xa6;
    *(uint8_t*)0x7fff001fed3b = 0xe2;
    *(uint8_t*)0x7fff001fed3a = 0xdc;
    *(uint8_t*)0x7fff001fed39 = 0x59;
    *(uint64_t*)0x7fff001fed38 = v6100;

    // 0x14205185a: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6144;

    // 0x142051899: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6230;

    // 0x1420518b4: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t496;
    *(uint8_t*)0x7fff001fed96 = t497;
    *(uint8_t*)0x7fff001fed95 = t498;
    *(uint8_t*)0x7fff001fed94 = t499;
    *(uint8_t*)0x7fff001fed93 = t500;
    *(uint8_t*)0x7fff001fed92 = t501;
    *(uint8_t*)0x7fff001fed91 = t502;
    *(uint64_t*)0x7fff001fed90 = v6278;

    // 0x142051902: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t503;
    *(uint8_t*)0x7fff001fedf6 = t504;
    *(uint8_t*)0x7fff001fedf5 = t505;
    *(uint8_t*)0x7fff001fedf4 = t506;
    *(uint8_t*)0x7fff001fedf3 = t507;
    *(uint8_t*)0x7fff001fedf2 = t508;
    *(uint8_t*)0x7fff001fedf1 = t509;
    *(uint64_t*)0x7fff001fedf0 = v6387;

    // 0x14205190b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6406;

    // 0x142051915: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t510;
    *(uint8_t*)0x7fff001fee26 = t511;
    *(uint8_t*)0x7fff001fee25 = t512;
    *(uint8_t*)0x7fff001fee24 = t513;
    *(uint8_t*)0x7fff001fee23 = t514;
    *(uint8_t*)0x7fff001fee22 = t515;
    *(uint8_t*)0x7fff001fee21 = t516;
    *(uint64_t*)0x7fff001fee20 = v6421;

    // 0x14205191d: mov eax, edx
    *(bytes<0>*)<sym> = t517;

    // 0x14205191f: and eax, 0x1d110c2
    *(bytes<0>*)<sym> = t518;

    // 0x142051924: add eax, eax
    *(bytes<0>*)<sym> = t519;

    // 0x142051926: mov edi, edx
    *(bytes<0>*)<sym> = t517;

    // 0x142051928: sub edi, eax
    *(bytes<0>*)<sym> = t520;

    // 0x14205192f: add edi, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x142051936: and edi, esi
    *(bytes<0>*)<sym> = t522;

    // 0x142051949: and esi, 0x40ac377
    *(bytes<0>*)<sym> = t523;

    // 0x14205194f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t524;
    *(uint8_t*)0x7fff001fed46 = t525;
    *(uint8_t*)0x7fff001fed45 = t526;
    *(uint8_t*)0x7fff001fed44 = t527;
    *(uint8_t*)0x7fff001fed43 = t528;
    *(uint8_t*)0x7fff001fed42 = t529;
    *(uint8_t*)0x7fff001fed41 = t530;
    *(uint64_t*)0x7fff001fed40 = v6516;

    // 0x142051956: lea r12d, [rdx + rcx]
    *(bytes<0>*)<sym> = t531;

    // 0x142051962: and r12d, edx
    *(bytes<0>*)<sym> = t532;

    // 0x142051968: cmp r12d, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x142051972: add r8d, r11d
    *(bytes<0>*)<sym> = t534;

    // 0x142051975: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t535;
    *(uint8_t*)0x7fff001fed4e = t536;
    *(uint8_t*)0x7fff001fed4d = t537;
    *(uint8_t*)0x7fff001fed4c = t538;
    *(uint8_t*)0x7fff001fed4b = t539;
    *(uint8_t*)0x7fff001fed4a = t540;
    *(uint8_t*)0x7fff001fed49 = t541;
    *(uint64_t*)0x7fff001fed48 = v6569;

    // 0x14205197c: sub r8d, esi
    *(bytes<0>*)<sym> = t542;

    // 0x14205197f: neg eax
    *(bytes<0>*)<sym> = t543;

    // 0x142051981: add eax, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x142051984: add eax, 0x9d110c1
    *(bytes<0>*)<sym> = t545;

    // 0x142051989: and eax, edx
    *(bytes<0>*)<sym> = t546;

    // 0x14205198d: cmp eax, edx
    *(bytes<0>*)<sym> = t547;

    // 0x14205199a: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t548;
    *(uint8_t*)0x7fff001fed5e = t549;
    *(uint8_t*)0x7fff001fed5d = t550;
    *(uint8_t*)0x7fff001fed5c = t551;
    *(uint8_t*)0x7fff001fed5b = t552;
    *(uint8_t*)0x7fff001fed5a = t553;
    *(uint8_t*)0x7fff001fed59 = t554;
    *(uint64_t*)0x7fff001fed58 = v6495;

    // 0x1420519a1: cmp r13d, eax
    *(bytes<0>*)<sym> = t555;

    // 0x1420519aa: cmp r13d, r12d
    *(bytes<0>*)<sym> = t556;

    // 0x1420519b1: lea eax, [rdi + r8]
    *(bytes<0>*)<sym> = t557;

    // 0x1420519b5: sub r8d, r10d
    *(bytes<0>*)<sym> = t558;

    // 0x1420519bd: add r8d, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x1420519c3: and ecx, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x1420519c5: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = t561;
    *(uint8_t*)0x7fff001feda6 = t562;
    *(uint8_t*)0x7fff001feda5 = t563;
    *(uint8_t*)0x7fff001feda4 = t564;
    *(uint32_t*)0x7fff001feda4 = v6721;

    // 0x1420519d3: or r12d, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x1420519d6: sub eax, r10d
    *(bytes<0>*)<sym> = t566;

    // 0x1420519db: and ecx, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x1420519dd: add eax, 0xa0563ba
    *(bytes<0>*)<sym> = t568;

    // 0x1420519e4: and esi, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x1420519e6: sub eax, edx
    *(bytes<0>*)<sym> = t570;

    // 0x1420519e8: sub eax, r12d
    *(bytes<0>*)<sym> = t571;

    // 0x1420519f3: and ebx, r13d
    *(bytes<0>*)<sym> = t572;

    // 0x142051a04: cmp ecx, 0x5fa9e45
    *(bytes<0>*)<sym> = t573;

    // 0x142051a15: cmp esi, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x142051a1d: add r12d, edx
    *(bytes<0>*)<sym> = t575;

    // 0x142051a20: neg r12d
    *(bytes<0>*)<sym> = t576;

    // 0x142051a23: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = t577;

    // 0x142051a31: cmp ebx, esi
    *(bytes<0>*)<sym> = t578;

    // 0x142051a4a: movzx ecx, cl
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x142051a82: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7023;

    // 0x142051a8d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t581;
    *(uint8_t*)0x7fff001fedf6 = t582;
    *(uint8_t*)0x7fff001fedf5 = t583;
    *(uint8_t*)0x7fff001fedf4 = t584;
    *(uint8_t*)0x7fff001fedf3 = t585;
    *(uint8_t*)0x7fff001fedf2 = t586;
    *(uint8_t*)0x7fff001fedf1 = t587;
    *(uint64_t*)0x7fff001fedf0 = v7045;

    // 0x142051adf: lea ebx, [r15 + rax]
    *(bytes<0>*)<sym> = t588;

    // 0x142051ae8: and ebx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x142051b37: cmp ebx, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x142051b3e: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = t591;

    // 0x142051b4f: cmp dword ptr [rbp - 0x8c], ebx
    *(bytes<0>*)<sym> = t592;

    // 0x142051b5f: add r9d, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x142051b62: neg r9d
    *(bytes<0>*)<sym> = t594;

    // 0x142051b65: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t595;

    // 0x142051b90: movzx esi, r11b
    *(bytes<0>*)<sym> = t596;
    *(bytes<0>*)<sym> = t597;

    // 0x142051be6: movzx edx, dl
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x142051c40: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t600;
    *(uint8_t*)0x7fff001fede6 = t601;
    *(uint8_t*)0x7fff001fede5 = t602;
    *(uint8_t*)0x7fff001fede4 = t603;
    *(uint8_t*)0x7fff001fede3 = t604;
    *(uint8_t*)0x7fff001fede2 = t605;
    *(uint8_t*)0x7fff001fede1 = t606;
    *(uint64_t*)0x7fff001fede0 = v7604;

    // 0x142051c4d: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7636;

    // 0x142051c68: or eax, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x142051c6b: lea esi, [rcx + r9]
    *(bytes<0>*)<sym> = t607;

    // 0x142051c7c: mov eax, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x142051c7f: and eax, r11d
    *(bytes<0>*)<sym> = t608;

    // 0x142051c82: and ecx, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x142051c92: mov r13d, r8d
    *(bytes<0>*)<sym> = t610;

    // 0x142051c95: and r13d, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x142051c9f: lea r15d, [r9 + r8]
    *(bytes<0>*)<sym> = t610;

    // 0x142051ca3: or r8d, r9d
    *(bytes<0>*)<sym> = t610;

    // 0x142051ca8: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142051cb0: cmp esi, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x142051cbc: and eax, r11d
    *(bytes<0>*)<sym> = t613;

    // 0x142051cc2: sub r15d, r10d
    *(bytes<0>*)<sym> = t614;

    // 0x142051cc5: and r11d, r15d
    *(bytes<0>*)<sym> = t615;

    // 0x142051cde: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7874;

    // 0x142051cec: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142051d0b: mov qword ptr [r12 + r13], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7921;

    // 0x142051d12: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142051d23: cmp r11d, eax
    *(bytes<0>*)<sym> = t616;

    // 0x142051d34: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t617;
    *(uint8_t*)0x7fff001fee46 = t618;
    *(uint8_t*)0x7fff001fee45 = t619;
    *(uint8_t*)0x7fff001fee44 = t620;
    *(uint8_t*)0x7fff001fee43 = t621;
    *(uint8_t*)0x7fff001fee42 = t622;
    *(uint8_t*)0x7fff001fee41 = t623;
    *(uint64_t*)0x7fff001fee40 = v7975;

    // 0x142051d3c: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t624;
    *(uint8_t*)0x7fff001fee4e = t625;
    *(uint8_t*)0x7fff001fee4d = t626;
    *(uint8_t*)0x7fff001fee4c = t627;
    *(uint8_t*)0x7fff001fee4b = t628;
    *(uint8_t*)0x7fff001fee4a = t629;
    *(uint8_t*)0x7fff001fee49 = t630;
    *(uint64_t*)0x7fff001fee48 = v7988;

    // 0x142051d41: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t631;
    *(uint8_t*)0x7fff001fee76 = t632;
    *(uint8_t*)0x7fff001fee75 = t633;
    *(uint8_t*)0x7fff001fee74 = t634;
    *(uint8_t*)0x7fff001fee73 = t635;
    *(uint8_t*)0x7fff001fee72 = t636;
    *(uint8_t*)0x7fff001fee71 = t637;
    *(uint64_t*)0x7fff001fee70 = v7469;

    // 0x142051d46: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t638;
    *(uint8_t*)0x7fff001fee8e = t639;
    *(uint8_t*)0x7fff001fee8d = t640;
    *(uint8_t*)0x7fff001fee8c = t641;
    *(uint8_t*)0x7fff001fee8b = t642;
    *(uint8_t*)0x7fff001fee8a = t643;
    *(uint8_t*)0x7fff001fee89 = t644;
    *(uint64_t*)0x7fff001fee88 = v7582;

    // 0x142051d4b: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t645;
    *(uint8_t*)0x7fff001fee96 = t646;
    *(uint8_t*)0x7fff001fee95 = t647;
    *(uint8_t*)0x7fff001fee94 = t648;
    *(uint8_t*)0x7fff001fee93 = t649;
    *(uint8_t*)0x7fff001fee92 = t650;
    *(uint8_t*)0x7fff001fee91 = t651;
    *(uint64_t*)0x7fff001fee90 = v7665;

    // 0x142051d53: add r8d, r10d
    *(bytes<0>*)<sym> = t652;

    // 0x142051d56: neg r8d
    *(bytes<0>*)<sym> = t653;

    // 0x142051d59: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t654;

    // 0x142051d87: movzx ecx, dil
    *(bytes<0>*)<sym> = t655;
    *(bytes<0>*)<sym> = t656;

    // 0x142051df7: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t657;
    *(uint8_t*)0x7fff001fef2e = t658;
    *(uint8_t*)0x7fff001fef2d = t659;
    *(uint8_t*)0x7fff001fef2c = t660;
    *(uint8_t*)0x7fff001fef2b = t661;
    *(uint8_t*)0x7fff001fef2a = t662;
    *(uint8_t*)0x7fff001fef29 = t663;
    *(uint64_t*)0x7fff001fef28 = v8248;

    // 0x142051e4b: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8337;

    // 0x142051e82: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t664;
    *(uint8_t*)0x7fff001fef3e = t665;
    *(uint8_t*)0x7fff001fef3d = t666;
    *(uint8_t*)0x7fff001fef3c = t667;
    *(uint8_t*)0x7fff001fef3b = t668;
    *(uint8_t*)0x7fff001fef3a = t669;
    *(uint8_t*)0x7fff001fef39 = t670;
    *(uint64_t*)0x7fff001fef38 = v8391;

    // 0x142051ef1: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t671;
    *(uint8_t*)0x7fff001fef46 = t672;
    *(uint8_t*)0x7fff001fef45 = t673;
    *(uint8_t*)0x7fff001fef44 = t674;
    *(uint8_t*)0x7fff001fef43 = t675;
    *(uint8_t*)0x7fff001fef42 = t676;
    *(uint8_t*)0x7fff001fef41 = t677;
    *(uint64_t*)0x7fff001fef40 = v8471;

    // 0x142051f4f: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t678;
    *(uint8_t*)0x7fff001fef9e = t679;
    *(uint8_t*)0x7fff001fef9d = t680;
    *(uint8_t*)0x7fff001fef9c = t681;
    *(uint8_t*)0x7fff001fef9b = t682;
    *(uint8_t*)0x7fff001fef9a = t683;
    *(uint8_t*)0x7fff001fef99 = t684;
    *(uint64_t*)0x7fff001fef98 = v8463;

    // 0x142051f57: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8634;

    // 0x142051f5f: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8626;

    // 0x142052009: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t685;
    *(uint8_t*)0x7fff001fefb6 = t686;
    *(uint8_t*)0x7fff001fefb5 = t687;
    *(uint8_t*)0x7fff001fefb4 = t688;
    *(uint8_t*)0x7fff001fefb3 = t689;
    *(uint8_t*)0x7fff001fefb2 = t690;
    *(uint8_t*)0x7fff001fefb1 = t691;
    *(uint64_t*)0x7fff001fefb0 = v8882;

    // 0x142052058: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8957;

    // 0x140484ab9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x4a;
    *(uint64_t*)0x7fff001fee38 = 0x140484abe;

    // 0x140484ac6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x4a;
    *(uint64_t*)0x7fff001feff8 = 0x140484aca;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t692;
    *(uint8_t*)0x7fff001feff6 = t693;
    *(uint8_t*)0x7fff001feff5 = t694;
    *(uint8_t*)0x7fff001feff4 = t695;
    *(uint8_t*)0x7fff001feff3 = t696;
    *(uint8_t*)0x7fff001feff2 = t697;
    *(uint8_t*)0x7fff001feff1 = t698;
    *(uint64_t*)0x7fff001feff0 = v9224;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t699;
    *(uint8_t*)0x7fff001fefee = t700;
    *(uint8_t*)0x7fff001fefed = t701;
    *(uint8_t*)0x7fff001fefec = t702;
    *(uint8_t*)0x7fff001fefeb = t703;
    *(uint8_t*)0x7fff001fefea = t704;
    *(uint8_t*)0x7fff001fefe9 = t705;
    *(uint64_t*)0x7fff001fefe8 = v9232;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t706;
    *(uint8_t*)0x7fff001fefe6 = t707;
    *(uint8_t*)0x7fff001fefe5 = t708;
    *(uint8_t*)0x7fff001fefe4 = t709;
    *(uint8_t*)0x7fff001fefe3 = t710;
    *(uint8_t*)0x7fff001fefe2 = t711;
    *(uint8_t*)0x7fff001fefe1 = t712;
    *(uint64_t*)0x7fff001fefe0 = v9264;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t713;
    *(uint8_t*)0x7fff001fefde = t714;
    *(uint8_t*)0x7fff001fefdd = t715;
    *(uint8_t*)0x7fff001fefdc = t716;
    *(uint8_t*)0x7fff001fefdb = t717;
    *(uint8_t*)0x7fff001fefda = t718;
    *(uint8_t*)0x7fff001fefd9 = t719;
    *(uint64_t*)0x7fff001fefd8 = v9262;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;
```
