# Devirtualized pseudocode — chain adll_182224b16

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182224b16` |
| seed | `0x693e73651ea5eaf6` |
| insns_emulated | `1085` |
| expected_insns | `994` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 947 |
| raw mem_writes | 1384 |
| stmts after lifting | 2331 |
| constant-only writes before fold | 1273 |
| constant-only writes after fold  | 1273 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 663 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x67786c008c806fdc
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v3514 - v3516)
    t3 = (v2809 - v4136)
    t4 = (v4138 - v4152)
    t5 = (v4167 + v4159)
    t6 = (v4192 - v4179)
    t7 = (v4208 + v4200)
    t8 = (v4152 + v4136)
    t9 = (v4169 - v4179)
   t10 = (v4231 + v4179)
   t11 = (v4239 - v4266)
   t12 = (v4247 + v4266)
   t13 = (v4815 ^ v4811)
   t14 = (v4817 * v4811)
   t15 = (v4828 >> 0x3c)
   t16 = (v4837 >> 0x20)
   t17 = (v4839 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
   t18 = (v4855 ^ v4853)
   t19 = (v4857 * v4853)
   t20 = (v4868 >> 0x3c)
   t21 = (v4877 >> 0x20)
   t22 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
   t23 = (v4846 ^ v4824)
   t24 = (v4893 * v4811)
   t25 = (v4886 ^ v4864)
   t26 = (v4904 * v4853)
   t27 = (v4900 ^ v4911)
   t28 = (v4964 ^ v4957)
   t29 = concat(0x0, ((v4978 == 0) ? 0x1 : 0x0))
   t30 = (v4995 ^ v4993)
   t31 = (v4997 * v4993)
   t32 = (v5008 >> 0x3c)
   t33 = (v5017 >> 0x20)
   t34 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t35 = (v5026 ^ v5004)
   t36 = (v5033 * v4993)
   t37 = (v5040 ^ v4911)
   t38 = (v5051 ^ v5044)
   t39 = concat(0x0, ((v5065 == 0) ? 0x1 : 0x0))
   t40 = (v5060 | v4973)
   t41 = concat(0xaecb66651c936a, ((v5085 == 1) ? 0x1 : 0x0))
   t42 = concat(0xaecb66651c936a, (((v5085 == 1) ? 0x1 : 0x0) & 0x1))
   t43 = (v5098 ^ v5096)
   t44 = (v5100 * v5096)
   t45 = (v5111 >> 0x3c)
   t46 = (v5120 >> 0x20)
   t47 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t48 = (v5129 ^ v5107)
   t49 = (v5136 * v5096)
   t50 = (v5143 ^ v4911)
   t51 = concat(0x0, ((v5176 == 0) ? 0x1 : 0x0))
   t52 = concat(0x0, ((v5176 == 1) ? 0x1 : 0x0))
   t53 = (v5197 ^ v5195)
   t54 = (v5199 * v5195)
   t55 = (v5210 >> 0x3c)
   t56 = (v5219 >> 0x20)
   t57 = (v5221 >> (zext<64>(extract<7:0>(v5212)) & 0x3f))
   t58 = zext<?>(v5236)
   t59 = zext<?>(v5239)
   t60 = (v5228 ^ v5206)
   t61 = (v5258 * v5195)
   t62 = (v5265 ^ v4911)
   t63 = (v5295 - v5287)
   t64 = (v5305 + v5297)
   t65 = (v5307 * v5240)
   t66 = (v5315 + v5287)
   t67 = (v5523 - v5319)
   t68 = (v5739 - v5319)
   t69 = (v5746 - v5546)
   t70 = (v5764 ^ v5762)
   t71 = (v5766 * v5762)
   t72 = (v5777 >> 0x3c)
   t73 = (v5786 >> 0x20)
   t74 = (v5788 >> (zext<64>(extract<7:0>(v5779)) & 0x3f))
   t75 = (v5802 + v5754)
   t76 = (v5795 ^ v5773)
   t77 = (v5812 * v5762)
   t78 = (v5825 ^ v5823)
   t79 = (v5827 * v5823)
   t80 = (v5838 >> 0x3c)
   t81 = (v5847 >> 0x20)
   t82 = (v5849 >> (zext<64>(extract<7:0>(v5840)) & 0x3f))
   t83 = (v5856 ^ v5834)
   t84 = (v5863 * v5823)
   t85 = (v5819 ^ v5870)
   t86 = (v5881 ^ v5874)
   t87 = (v5892 ^ v5890)
   t88 = (v5894 * v5890)
   t89 = (v5905 >> 0x3c)
   t90 = (v5914 >> 0x20)
   t91 = (v5916 >> (zext<64>(extract<7:0>(v5907)) & 0x3f))
   t92 = (v5923 ^ v5901)
   t93 = (v5930 * v5890)
   t94 = (v5937 ^ v5870)
   t95 = (v5948 ^ v5941)
   t96 = (v5983 + v5319)
   t97 = (v5993 - v5985)
   t98 = (v5950 | v5883)
   t99 = concat(extract<63:8>(v5901), ((v6023 == 1) ? 0x1 : 0x0))
  t100 = concat(extract<63:8>(v5901), 0x0)
  t101 = (v6036 ^ v6034)
  t102 = (v6038 * v6034)
  t103 = (v6049 >> 0x3c)
  t104 = (v6058 >> 0x20)
  t105 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
  t106 = (v6067 ^ v6045)
  t107 = (v6074 * v6034)
  t108 = (v6081 ^ v5870)
  t109 = concat(0x0, ((v6100 == 1) ? 0x1 : 0x0))
  t110 = (v6119 ^ v6117)
  t111 = (v6121 * v6117)
  t112 = (v6132 >> 0x3c)
  t113 = (v6141 >> 0x20)
  t114 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
  t115 = (v6150 ^ v6128)
  t116 = (v6157 * v6117)
  t117 = (v6164 ^ v5870)
  t118 = (v6186 - v5319)
  t119 = (v6188 - v5546)
  t120 = (v6220 + v6212)
  t121 = (v5985 + v2792)
  t122 = (v6246 + v6238)
  t123 = (v6314 | v6321)
  t124 = (v6323 | v6330)
  t125 = (v6332 | v6339)
  t126 = (v6362 * v6355)
  t127 = (v6381 + v6364)
  t128 = (v6383 * v2840)
  t129 = (v6395 * v6368)
  t130 = (v6401 + v6397)
  t131 = (v6403 * v2978)
  t132 = concat(0x0, (((v5065 == 0) ? 0x1 : 0x0) | ((v4978 == 0) ? 0x1 : 0x0)))
  t133 = concat(0x0, (((v5176 == 0) ? 0x1 : 0x0) | (((v5065 == 0) ? 0x1 : 0x0) | ((v4978 == 0) ? 0x1 : 0x0))))
  t134 = (v6524 * v6526)
  t135 = (v6528 - v6614)
  t136 = (v6649 * v6651)
  t137 = (v6651 - v6657)
  t138 = (v6659 + v6678)
  t139 = (v6653 + v6725)
  t140 = (v6755 - v6657)
  t141 = (v6853 - v6855)
  t142 = (v6880 - v6855)
  t143 = concat(extract<63:8>(v6857), 0x1)
  t144 = concat(0x0, ((((v5176 == 0) ? 0x1 : 0x0) | (((v5065 == 0) ? 0x1 : 0x0) | ((v4978 == 0) ? 0x1 : 0x0))) & 0x1))
  t145 = (v6641 * v6992)
  t146 = (v6998 + v6994)
  t147 = -(v7000)
  t148 = (v7050 * v6992)
  t149 = (v7073 - v7058)
  t150 = (v6855 + v7098)
  t151 = (v7114 - v7098)
  t152 = (v7116 * v6992)
  t153 = (v7098 + v7135)
  t154 = -(v7139)
  t155 = (v7206 * v6992)
  t156 = (v7196 - v7214)
  t157 = (v7237 + v7229)
  t158 = concat(0x0, (0x1 | v6989))
  t159 = zext<?>(v7283)
  t160 = zext<?>(v7286)
  t161 = (v7296 * (v2965 - v6415))
  t162 = (v7303 + v2991)
  t163 = (v6994 + v6599)
  t164 = (v7336 - v7328)
  t165 = (v6534 - v7000)
  t166 = (v7354 - v7356)
  t167 = (v7338 - v7356)
  t168 = (v7346 + v7356)
  t169 = (v7427 * v6355)
  t170 = (v7433 + v7429)
  t171 = (v7458 + v7460)
  t172 = (v7478 - v7502)
  t173 = -(v7502)
  t174 = (v7504 - v7528)
  t175 = (v7512 - v7528)
  t176 = (v7520 + v7528)
  t177 = (v7135 + v7155)
  t178 = (v7106 + v7601)
  t179 = (v7611 - v7601)
  t180 = (v7135 + v6909)
  t181 = (v7629 - v7621)
  t182 = (v7631 - v7155)
  t183 = (v7776 - v7774)
  t184 = (v7786 + v7778)
  t185 = (v7788 * v5240)
  t186 = (v7800 - v7774)
  t187 = (v7802 - v7796)
  t188 = (v7820 + v7818)
  t189 = (v7830 + v7796)
  t190 = (v7846 + v7838)
  t191 = (v7229 - v7881)
  t192 = (v7891 + v7883)
  t193 = (v7913 + v7905)
  t194 = (v7935 + v7927)
  t195 = (v7957 + v7214)
  t196 = (v7965 + v7881)
  t197 = (v8005 + v7997)
  t198 = (v8007 + v6271)
  t199 = (v8167 * v8165)
  t200 = (v8173 >> 0x20)
  t201 = (v8182 >> 0x3c)
  t202 = (v8175 >> (zext<64>(extract<7:0>(v8184)) & 0x3f))
  t203 = (v8191 ^ v8169)
  t204 = (v8198 * v8165)
  t205 = (v8205 ^ v8057)
  t206 = (v8216 * v8209)
  t207 = (v8222 ^ v8218)
  t208 = (v8209 * v8239)
  t209 = (v8245 ^ v8241)
  t210 = (v8264 * v8163)
  t211 = extract<127:64>((zext<?>(v8264) * zext<?>(v8163)))
  t212 = extract<63:0>(bvudiv(concat(v8267, v8266), zext<?>(v8067)))
  t213 = extract<63:0>(bvurem(concat(v8267, v8266), zext<?>(v8067)))
  t214 = extract<63:56>(v2056)
  t215 = extract<55:48>(v2056)
  t216 = extract<47:40>(v2056)
  t217 = extract<39:32>(v2056)
  t218 = extract<31:24>(v2056)
  t219 = extract<23:16>(v2056)
  t220 = extract<15:8>(v2056)
  t221 = extract<63:56>(v2055)
  t222 = extract<55:48>(v2055)
  t223 = extract<47:40>(v2055)
  t224 = extract<39:32>(v2055)
  t225 = extract<31:24>(v2055)
  t226 = extract<23:16>(v2055)
  t227 = extract<15:8>(v2055)
  t228 = extract<63:56>(v2049)
  t229 = extract<55:48>(v2049)
  t230 = extract<47:40>(v2049)
  t231 = extract<39:32>(v2049)
  t232 = extract<31:24>(v2049)
  t233 = extract<23:16>(v2049)
  t234 = extract<15:8>(v2049)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2054)
  t243 = extract<55:48>(v2054)
  t244 = extract<47:40>(v2054)
  t245 = extract<39:32>(v2054)
  t246 = extract<31:24>(v2054)
  t247 = extract<23:16>(v2054)
  t248 = extract<15:8>(v2054)
  t249 = extract<63:56>(v2050)
  t250 = extract<55:48>(v2050)
  t251 = extract<47:40>(v2050)
  t252 = extract<39:32>(v2050)
  t253 = extract<31:24>(v2050)
  t254 = extract<23:16>(v2050)
  t255 = extract<15:8>(v2050)
  t256 = extract<63:56>(v2059)
  t257 = extract<55:48>(v2059)
  t258 = extract<47:40>(v2059)
  t259 = extract<39:32>(v2059)
  t260 = extract<31:24>(v2059)
  t261 = extract<23:16>(v2059)
  t262 = extract<15:8>(v2059)
  t263 = extract<63:56>(v2058)
  t264 = extract<55:48>(v2058)
  t265 = extract<47:40>(v2058)
  t266 = extract<39:32>(v2058)
  t267 = extract<31:24>(v2058)
  t268 = extract<23:16>(v2058)
  t269 = extract<15:8>(v2058)
  t270 = extract<63:56>(v2057)
  t271 = extract<55:48>(v2057)
  t272 = extract<47:40>(v2057)
  t273 = extract<39:32>(v2057)
  t274 = extract<31:24>(v2057)
  t275 = extract<23:16>(v2057)
  t276 = extract<15:8>(v2057)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2051)
  t285 = extract<55:48>(v2051)
  t286 = extract<47:40>(v2051)
  t287 = extract<39:32>(v2051)
  t288 = extract<31:24>(v2051)
  t289 = extract<23:16>(v2051)
  t290 = extract<15:8>(v2051)
  t291 = extract<63:56>(v2840)
  t292 = extract<55:48>(v2840)
  t293 = extract<47:40>(v2840)
  t294 = extract<39:32>(v2840)
  t295 = extract<31:24>(v2840)
  t296 = extract<23:16>(v2840)
  t297 = extract<15:8>(v2840)
  t298 = extract<63:56>(v2978)
  t299 = extract<55:48>(v2978)
  t300 = extract<47:40>(v2978)
  t301 = extract<39:32>(v2978)
  t302 = extract<31:24>(v2978)
  t303 = extract<23:16>(v2978)
  t304 = extract<15:8>(v2978)
  t305 = extract<63:56>(v2991)
  t306 = extract<55:48>(v2991)
  t307 = extract<47:40>(v2991)
  t308 = extract<39:32>(v2991)
  t309 = extract<31:24>(v2991)
  t310 = extract<23:16>(v2991)
  t311 = extract<15:8>(v2991)
  t312 = extract<63:56>(v3004)
  t313 = extract<55:48>(v3004)
  t314 = extract<47:40>(v3004)
  t315 = extract<39:32>(v3004)
  t316 = extract<31:24>(v3004)
  t317 = extract<23:16>(v3004)
  t318 = extract<15:8>(v3004)
  t319 = extract<63:56>(v3017)
  t320 = extract<55:48>(v3017)
  t321 = extract<47:40>(v3017)
  t322 = extract<39:32>(v3017)
  t323 = extract<31:24>(v3017)
  t324 = extract<23:16>(v3017)
  t325 = extract<15:8>(v3017)
  t326 = extract<63:56>(v3043)
  t327 = extract<55:48>(v3043)
  t328 = extract<47:40>(v3043)
  t329 = extract<39:32>(v3043)
  t330 = extract<31:24>(v3043)
  t331 = extract<23:16>(v3043)
  t332 = extract<15:8>(v3043)
  t333 = extract<63:56>(v3056)
  t334 = extract<55:48>(v3056)
  t335 = extract<47:40>(v3056)
  t336 = extract<39:32>(v3056)
  t337 = extract<31:24>(v3056)
  t338 = extract<23:16>(v3056)
  t339 = extract<15:8>(v3056)
  t340 = extract<63:56>(v3069)
  t341 = extract<55:48>(v3069)
  t342 = extract<47:40>(v3069)
  t343 = extract<39:32>(v3069)
  t344 = extract<31:24>(v3069)
  t345 = extract<23:16>(v3069)
  t346 = extract<15:8>(v3069)
  t347 = extract<63:56>(v3082)
  t348 = extract<55:48>(v3082)
  t349 = extract<47:40>(v3082)
  t350 = extract<39:32>(v3082)
  t351 = extract<31:24>(v3082)
  t352 = extract<23:16>(v3082)
  t353 = extract<15:8>(v3082)
  t354 = (v5147 - v5154)
  t355 = (((v5085 == 1) ? 0x1 : 0x0) & 0x1)
  t356 = zext<?>(v5235)
  t357 = (extract<31:0>(v5193) & v5236)
  t358 = extract<63:56>(v5240)
  t359 = extract<55:48>(v5240)
  t360 = extract<47:40>(v5240)
  t361 = extract<39:32>(v5240)
  t362 = extract<31:24>(v5239)
  t363 = extract<23:16>(v5239)
  t364 = extract<15:8>(v5239)
  t365 = extract<63:56>(v5269)
  t366 = extract<55:48>(v5269)
  t367 = extract<47:40>(v5269)
  t368 = extract<39:32>(v5269)
  t369 = extract<31:24>(v5269)
  t370 = extract<23:16>(v5269)
  t371 = extract<15:8>(v5269)
  t372 = (v6085 - v6092)
  t373 = extract<63:56>(v6168)
  t374 = extract<55:48>(v6168)
  t375 = extract<47:40>(v6168)
  t376 = extract<39:32>(v6168)
  t377 = extract<31:24>(v6168)
  t378 = extract<23:16>(v6168)
  t379 = extract<15:8>(v6168)
  t380 = extract<63:56>(v6271)
  t381 = extract<55:48>(v6271)
  t382 = extract<47:40>(v6271)
  t383 = extract<39:32>(v6271)
  t384 = extract<31:24>(v6271)
  t385 = extract<23:16>(v6271)
  t386 = extract<15:8>(v6271)
  t387 = extract<63:56>(v6355)
  t388 = extract<55:48>(v6355)
  t389 = extract<47:40>(v6355)
  t390 = extract<39:32>(v6355)
  t391 = extract<31:24>(v6355)
  t392 = extract<23:16>(v6355)
  t393 = extract<15:8>(v6355)
  t394 = extract<63:56>((v2965 - v6415))
  t395 = extract<55:48>((v2965 - v6415))
  t396 = extract<47:40>((v2965 - v6415))
  t397 = extract<39:32>((v2965 - v6415))
  t398 = extract<31:24>((v2965 - v6415))
  t399 = extract<23:16>((v2965 - v6415))
  t400 = extract<15:8>((v2965 - v6415))
  t401 = (v2965 - v6415)
  t402 = extract<63:56>(v6279)
  t403 = extract<55:48>(v6279)
  t404 = extract<47:40>(v6279)
  t405 = extract<39:32>(v6279)
  t406 = extract<31:24>(v6279)
  t407 = extract<23:16>(v6279)
  t408 = extract<15:8>(v6279)
  t409 = extract<63:56>(v6391)
  t410 = extract<55:48>(v6391)
  t411 = extract<47:40>(v6391)
  t412 = extract<39:32>(v6391)
  t413 = extract<31:24>(v6391)
  t414 = extract<23:16>(v6391)
  t415 = extract<15:8>(v6391)
  t416 = extract<63:56>(v6411)
  t417 = extract<55:48>(v6411)
  t418 = extract<47:40>(v6411)
  t419 = extract<39:32>(v6411)
  t420 = extract<31:24>(v6411)
  t421 = extract<23:16>(v6411)
  t422 = extract<15:8>(v6411)
  t423 = extract<63:56>(v6534)
  t424 = extract<55:48>(v6534)
  t425 = extract<47:40>(v6534)
  t426 = extract<39:32>(v6534)
  t427 = extract<31:24>(v6534)
  t428 = extract<23:16>(v6534)
  t429 = extract<15:8>(v6534)
  t430 = extract<63:56>(v6578)
  t431 = extract<55:48>(v6578)
  t432 = extract<47:40>(v6578)
  t433 = extract<39:32>(v6578)
  t434 = extract<31:24>(v6578)
  t435 = extract<23:16>(v6578)
  t436 = extract<15:8>(v6578)
  t437 = extract<63:56>(v6599)
  t438 = extract<55:48>(v6599)
  t439 = extract<47:40>(v6599)
  t440 = extract<39:32>(v6599)
  t441 = extract<31:24>(v6599)
  t442 = extract<23:16>(v6599)
  t443 = extract<15:8>(v6599)
  t444 = extract<63:56>(v6614)
  t445 = extract<55:48>(v6614)
  t446 = extract<47:40>(v6614)
  t447 = extract<39:32>(v6614)
  t448 = extract<31:24>(v6614)
  t449 = extract<23:16>(v6614)
  t450 = extract<15:8>(v6614)
  t451 = extract<63:56>(v6659)
  t452 = extract<55:48>(v6659)
  t453 = extract<47:40>(v6659)
  t454 = extract<39:32>(v6659)
  t455 = extract<31:24>(v6659)
  t456 = extract<23:16>(v6659)
  t457 = extract<15:8>(v6659)
  t458 = extract<63:56>(v6857)
  t459 = extract<55:48>(v6857)
  t460 = extract<47:40>(v6857)
  t461 = extract<39:32>(v6857)
  t462 = extract<31:24>(v6857)
  t463 = extract<23:16>(v6857)
  t464 = extract<15:8>(v6857)
  t465 = extract<63:56>(v6890)
  t466 = extract<55:48>(v6890)
  t467 = extract<47:40>(v6890)
  t468 = extract<39:32>(v6890)
  t469 = extract<31:24>(v6890)
  t470 = extract<23:16>(v6890)
  t471 = extract<15:8>(v6890)
  t472 = extract<63:56>(v6909)
  t473 = extract<55:48>(v6909)
  t474 = extract<47:40>(v6909)
  t475 = extract<39:32>(v6909)
  t476 = extract<31:24>(v6909)
  t477 = extract<23:16>(v6909)
  t478 = extract<15:8>(v6909)
  t479 = extract<63:56>((v6534 - v7000))
  t480 = extract<55:48>((v6534 - v7000))
  t481 = extract<47:40>((v6534 - v7000))
  t482 = extract<39:32>((v6534 - v7000))
  t483 = extract<31:24>((v6534 - v7000))
  t484 = extract<23:16>((v6534 - v7000))
  t485 = extract<15:8>((v6534 - v7000))
  t486 = extract<63:56>(v7035)
  t487 = extract<55:48>(v7035)
  t488 = extract<47:40>(v7035)
  t489 = extract<39:32>(v7035)
  t490 = extract<31:24>(v7035)
  t491 = extract<23:16>(v7035)
  t492 = extract<15:8>(v7035)
  t493 = extract<63:56>(v7058)
  t494 = extract<55:48>(v7058)
  t495 = extract<47:40>(v7058)
  t496 = extract<39:32>(v7058)
  t497 = extract<31:24>(v7058)
  t498 = extract<23:16>(v7058)
  t499 = extract<15:8>(v7058)
  t500 = extract<63:56>(v7083)
  t501 = extract<55:48>(v7083)
  t502 = extract<47:40>(v7083)
  t503 = extract<39:32>(v7083)
  t504 = extract<31:24>(v7083)
  t505 = extract<23:16>(v7083)
  t506 = extract<15:8>(v7083)
  t507 = extract<63:56>(v7116)
  t508 = extract<55:48>(v7116)
  t509 = extract<47:40>(v7116)
  t510 = extract<39:32>(v7116)
  t511 = extract<31:24>(v7116)
  t512 = extract<23:16>(v7116)
  t513 = extract<15:8>(v7116)
  t514 = extract<63:56>(v7214)
  t515 = extract<55:48>(v7214)
  t516 = extract<47:40>(v7214)
  t517 = extract<39:32>(v7214)
  t518 = extract<31:24>(v7214)
  t519 = extract<23:16>(v7214)
  t520 = extract<15:8>(v7214)
  t521 = extract<63:56>(v7247)
  t522 = extract<55:48>(v7247)
  t523 = extract<47:40>(v7247)
  t524 = extract<39:32>(v7247)
  t525 = extract<31:24>(v7247)
  t526 = extract<23:16>(v7247)
  t527 = extract<15:8>(v7247)
  t528 = (0x1 | v6989)
  t529 = zext<?>(v7282)
  t530 = (0x1 & v7283)
  t531 = extract<63:56>(v7307)
  t532 = extract<55:48>(v7307)
  t533 = extract<47:40>(v7307)
  t534 = extract<39:32>(v7307)
  t535 = extract<31:24>(v7307)
  t536 = extract<23:16>(v7307)
  t537 = extract<15:8>(v7307)
  t538 = extract<63:56>(v7408)
  t539 = extract<55:48>(v7408)
  t540 = extract<47:40>(v7408)
  t541 = extract<39:32>(v7408)
  t542 = extract<31:24>(v7408)
  t543 = extract<23:16>(v7408)
  t544 = extract<15:8>(v7408)
  t545 = extract<63:56>(v7582)
  t546 = extract<55:48>(v7582)
  t547 = extract<47:40>(v7582)
  t548 = extract<39:32>(v7582)
  t549 = extract<31:24>(v7582)
  t550 = extract<23:16>(v7582)
  t551 = extract<15:8>(v7582)
  t552 = extract<63:56>(v7673)
  t553 = extract<55:48>(v7673)
  t554 = extract<47:40>(v7673)
  t555 = extract<39:32>(v7673)
  t556 = extract<31:24>(v7673)
  t557 = extract<23:16>(v7673)
  t558 = extract<15:8>(v7673)
  t559 = extract<63:56>(v7862)
  t560 = extract<55:48>(v7862)
  t561 = extract<47:40>(v7862)
  t562 = extract<39:32>(v7862)
  t563 = extract<31:24>(v7862)
  t564 = extract<23:16>(v7862)
  t565 = extract<15:8>(v7862)
  t566 = extract<63:56>(v8093)
  t567 = extract<55:48>(v8093)
  t568 = extract<47:40>(v8093)
  t569 = extract<39:32>(v8093)
  t570 = extract<31:24>(v8093)
  t571 = extract<23:16>(v8093)
  t572 = extract<15:8>(v8093)
  t573 = extract<63:56>(v8083)
  t574 = extract<55:48>(v8083)
  t575 = extract<47:40>(v8083)
  t576 = extract<39:32>(v8083)
  t577 = extract<31:24>(v8083)
  t578 = extract<23:16>(v8083)
  t579 = extract<15:8>(v8083)
  t580 = extract<63:56>(v8049)
  t581 = extract<55:48>(v8049)
  t582 = extract<47:40>(v8049)
  t583 = extract<39:32>(v8049)
  t584 = extract<31:24>(v8049)
  t585 = extract<23:16>(v8049)
  t586 = extract<15:8>(v8049)
  t587 = (v8105 & v8224)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822a6a49: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18222e488: mov rbp, rsp
    rbp = v2770;

    // 0x18222e492: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18222e49d: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x18222e4a2: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x18222e4b1: mov r11, rcx
    r11 = v2809;

    // 0x18222e4b4: sub r11, rsi
    r11 = t1;

    // 0x18222e4cb: mov rdx, qword ptr [r12 + 8]
    rdx = v2056;

    // 0x18222e52f: or rdi, r13
    rdi = v2838;

    // 0x18222e542: mov rdx, qword ptr [r12 + 0x28]
    rdx = v2055;

    // 0x18222e54b: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2049;

    // 0x18222e557: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2053;

    // 0x18222e560: mov r8, qword ptr [r12 + 0x68]
    r8 = v2050;

    // 0x18222e57b: mov r8, qword ptr [r12 + 0x118]
    r8 = v2058;

    // 0x18222e58a: mov r8, qword ptr [r12 + 0x130]
    r8 = v2057;

    // 0x18222e596: mov r8, qword ptr [r12 + 0x160]
    r8 = v2048;

    // 0x18222e5a5: mov r8, qword ptr [r12 + 0x168]
    r8 = v2051;

    // 0x18222e5b1: mov r8, qword ptr [r12 + 0x188]
    r8 = v2598;

    // 0x18222e5bd: mov r8, qword ptr [r12 + 0x190]
    r8 = v2652;

    // 0x18222e5db: mov r15, rsi
    r15 = v3110;

    // 0x18222e5fd: or r11, r15
    r11 = v3125;

    // 0x18222e600: mov r14, rsi
    r14 = v3110;

    // 0x18222e624: or rbx, r11
    rbx = v3225;

    // 0x18222e631: mov r14, rsi
    r14 = v3110;

    // 0x18222e63e: mov r11, rcx
    r11 = v2809;

    // 0x18222e644: mov r12, r11
    r12 = v3270;

    // 0x18222e647: mov rdx, r10
    rdx = v2900;

    // 0x18222e64a: imul r12, r10
    r12 = v3278;

    // 0x18222e65c: or rsi, r15
    rsi = v3261;

    // 0x18222e66b: imul rsi, r9
    rsi = v3339;

    // 0x18222e6af: imul r15, r9
    r15 = v3403;

    // 0x18222e6f5: imul rbx, r9
    rbx = v3484;

    // 0x18222e6fc: mov rsi, rcx
    rsi = v2809;

    // 0x18222e6ff: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2840;

    // 0x18222e703: sub rsi, rbx
    rsi = t2;

    // 0x18222e71b: mov rbx, rcx
    rbx = v2809;

    // 0x18222e721: mov r14, rbx
    r14 = v3552;

    // 0x18222e734: mov r14, r11
    r14 = v3572;

    // 0x18222e737: imul r14, r10
    r14 = v3580;

    // 0x18222e76b: imul r12, r9
    r12 = v3613;

    // 0x18222e779: add rsi, r11
    rsi = v3668;

    // 0x18222e7b1: mov r11, r14
    r11 = v3727;

    // 0x18222e7b4: imul r11, r9
    r11 = v3746;

    // 0x18222e807: imul rsi, r10
    rsi = v3822;

    // 0x18222e82b: imul r14, r9
    r14 = v3861;

    // 0x18222e859: mov r8, r13
    r8 = v2838;

    // 0x18222e85c: add rsi, r15
    rsi = v3916;

    // 0x18222e890: mov r15, qword ptr [rbp - 0x40]
    r15 = v3095;

    // 0x18222e897: mov r13, r12
    r13 = v3940;

    // 0x18222e8b5: mov r11, r15
    r11 = v4010;

    // 0x18222e8b8: imul r11, r10
    r11 = v4029;

    // 0x18222e8c3: imul r14, r9
    r14 = v4046;

    // 0x18222e8e4: add r11, r14
    r11 = v4054;

    // 0x18222e8eb: add r11, r15
    r11 = v4103;

    // 0x18222e8fc: mov r10, qword ptr [rbp - 0x10]
    r10 = v3004;

    // 0x18222e900: sub rcx, r10
    rcx = t3;

    // 0x18222e914: sub rcx, rsi
    rcx = t4;

    // 0x18222e921: add r11, rcx
    r11 = t5;

    // 0x18222e924: mov rcx, r11
    rcx = v4169;

    // 0x18222e927: imul rcx, rdx
    rcx = v4177;

    // 0x18222e93b: sub r14, rcx
    r14 = t6;

    // 0x18222e948: add r15, r14
    r15 = t7;

    // 0x18222e94b: mov rdi, qword ptr [rdi + r10]
    rdi = v3506;

    // 0x18222e956: add rsi, r10
    rsi = t8;

    // 0x18222e959: sub r11, rcx
    r11 = t9;

    // 0x18222e95c: add rsi, rcx
    rsi = t10;

    // 0x18222e963: imul r15, r9
    r15 = v4210;

    // 0x18222e967: sub r11, r15
    r11 = t11;

    // 0x18222e96a: add rsi, r15
    rsi = t12;

    // 0x18222e975: add rsi, r11
    rsi = v4278;

    // 0x18222e9a3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2870;

    // 0x18222e9a7: or rdx, r9
    rdx = v2919;

    // 0x18222e9aa: imul rcx, rdx
    rcx = v4332;

    // 0x18222e9dc: add r10, rsi
    r10 = v4396;

    // 0x18222e9f0: mov rdi, r14
    rdi = v4311;

    // 0x18222e9f3: xor rdi, rdx
    rdi = v4427;

    // 0x18222e9fa: mov rcx, rdi
    rcx = v4438;

    // 0x18222ea01: mov rsi, rdi
    rsi = v4438;

    // 0x18222ea18: mov rbx, r14
    rbx = v4311;

    // 0x18222ea1b: xor rbx, rdi
    rbx = v4474;

    // 0x18222ea22: mov rcx, rbx
    rcx = v4485;

    // 0x18222ea29: mov r8, rbx
    r8 = v4485;

    // 0x18222ea48: mov rdi, r14
    rdi = v4311;

    // 0x18222ea4b: xor rdi, rdx
    rdi = v4529;

    // 0x18222ea52: mov rcx, rdi
    rcx = v4540;

    // 0x18222ea59: mov r15, rdi
    r15 = v4540;

    // 0x18222eaa2: mov r15, r14
    r15 = v4311;

    // 0x18222eaa5: xor r15, rdi
    r15 = v4628;

    // 0x18222eaac: mov rcx, r15
    rcx = v4639;

    // 0x18222eab3: mov r12, r15
    r12 = v4639;

    // 0x18222eaba: shr r12, cl
    r12 = v4654;

    // 0x18222eaeb: mov r15, r14
    r15 = v4311;

    // 0x18222eaee: xor r15, rbx
    r15 = v4715;

    // 0x18222eaf5: mov rcx, r15
    rcx = v4726;

    // 0x18222eafc: mov r12, r15
    r12 = v4726;

    // 0x18222eb2b: mov r8, rcx
    r8 = v4791;

    // 0x18222eb3f: mov r11, qword ptr [rbp - 0x30]
    r11 = v3056;

    // 0x18222eb43: mov r15, r11
    r15 = v4813;

    // 0x18222eb46: xor r15, rsi
    r15 = t13;

    // 0x18222eb49: imul r15, rsi
    r15 = t14;

    // 0x18222eb4d: mov rcx, r15
    rcx = v4824;

    // 0x18222eb50: shr rcx, 0x3c
    rcx = t15;

    // 0x18222eb54: mov rbx, r15
    rbx = v4824;

    // 0x18222eb57: shr rbx, 0x20
    rbx = t16;

    // 0x18222eb5b: shr rbx, cl
    rbx = t17;

    // 0x18222eb68: mov r13, r11
    r13 = v4813;

    // 0x18222eb6b: xor r13, r12
    r13 = t18;

    // 0x18222eb6e: imul r13, r12
    r13 = t19;

    // 0x18222eb72: mov rcx, r13
    rcx = v4864;

    // 0x18222eb75: shr rcx, 0x3c
    rcx = t20;

    // 0x18222eb79: mov rdi, r13
    rdi = v4864;

    // 0x18222eb7c: shr rdi, 0x20
    rdi = t21;

    // 0x18222eb80: shr rdi, cl
    rdi = t22;

    // 0x18222eb83: xor rbx, r15
    rbx = t23;

    // 0x18222eb86: imul rbx, rsi
    rbx = t24;

    // 0x18222eb8a: xor rdi, r13
    rdi = t25;

    // 0x18222eb8d: imul rdi, r12
    rdi = t26;

    // 0x18222eb95: mov r8, qword ptr [rbp - 0x38]
    r8 = v2900;

    // 0x18222eba8: sub rsi, rdx
    rsi = v4930;

    // 0x18222ebb5: imul rsi, rcx
    rsi = v4932;

    // 0x18222ebb9: xor rbx, rdi
    rbx = t27;

    // 0x18222ebc8: xor r15, rbx
    r15 = t28;

    // 0x18222ebcb: setne cl
    rcx = t29;

    // 0x18222ebdc: mov r12, r11
    r12 = v4813;

    // 0x18222ebdf: xor r12, rbx
    r12 = t30;

    // 0x18222ebe2: imul r12, rbx
    r12 = t31;

    // 0x18222ebe6: mov rcx, r12
    rcx = v5004;

    // 0x18222ebe9: shr rcx, 0x3c
    rcx = t32;

    // 0x18222ebed: mov r13, r12
    r13 = v5004;

    // 0x18222ebf0: shr r13, 0x20
    r13 = t33;

    // 0x18222ebf4: shr r13, cl
    r13 = t34;

    // 0x18222ebf7: xor r13, r12
    r13 = t35;

    // 0x18222ebfa: imul r13, rbx
    r13 = t36;

    // 0x18222ebfe: xor r13, rdi
    r13 = t37;

    // 0x18222ec0e: xor rcx, r13
    rcx = t38;

    // 0x18222ec11: setne r9b
    r9 = t39;

    // 0x18222ec19: or rcx, r15
    rcx = t40;

    // 0x18222ec1c: sete bl
    rbx = t41;

    // 0x18222ec1f: and bl, r8b
    rbx = t42;

    // 0x18222ec2c: mov r15, r11
    r15 = v4813;

    // 0x18222ec2f: xor r15, r10
    r15 = t43;

    // 0x18222ec32: imul r15, r10
    r15 = t44;

    // 0x18222ec36: mov rcx, r15
    rcx = v5107;

    // 0x18222ec39: shr rcx, 0x3c
    rcx = t45;

    // 0x18222ec3d: mov r12, r15
    r12 = v5107;

    // 0x18222ec40: shr r12, 0x20
    r12 = t46;

    // 0x18222ec44: shr r12, cl
    r12 = t47;

    // 0x18222ec47: xor r12, r15
    r12 = t48;

    // 0x18222ec4a: imul r12, r10
    r12 = t49;

    // 0x18222ec4e: xor r12, rdi
    r12 = t50;

    // 0x18222ec64: setne r9b
    r9 = t51;

    // 0x18222ec6c: sete r8b
    r8 = t52;

    // 0x18222ec70: mov r9, r8
    r9 = v5191;

    // 0x18222ec7d: mov r15, r11
    r15 = v4813;

    // 0x18222ec80: xor r15, r10
    r15 = t53;

    // 0x18222ec83: imul r15, r10
    r15 = t54;

    // 0x18222ec87: mov rcx, r15
    rcx = v5206;

    // 0x18222ec8a: shr rcx, 0x3c
    rcx = t55;

    // 0x18222ec8e: mov r8, r15
    r8 = v5206;

    // 0x18222ec91: shr r8, 0x20
    r8 = t56;

    // 0x18222ec95: shr r8, cl
    r8 = t57;

    // 0x18222ec98: movzx ecx, bl
    rcx = t58;

    // 0x18222ec9b: and r9d, ecx
    r9 = t59;

    // 0x18222eca2: xor r8, r15
    r8 = t60;

    // 0x18222eca5: imul r8, r10
    r8 = t61;

    // 0x18222eca9: xor r8, rdi
    r8 = t62;

    // 0x18222ecb3: add rsi, rdx
    rsi = v4953;

    // 0x18222ecb6: mov rcx, r8
    rcx = v5269;

    // 0x18222ecb9: sub rcx, rsi
    rcx = t63;

    // 0x18222ecc6: add r13, rcx
    r13 = t64;

    // 0x18222ecc9: imul r13, r9
    r13 = t65;

    // 0x18222eccd: add r13, rsi
    r13 = t66;

    // 0x18222ecda: mov rdi, r14
    rdi = v4311;

    // 0x18222ecdd: xor rdi, rsi
    rdi = v5327;

    // 0x18222ece4: mov rcx, rdi
    rcx = v5338;

    // 0x18222eceb: mov rdx, rdi
    rdx = v5338;

    // 0x18222ecf2: shr rdx, cl
    rdx = v5353;

    // 0x18222ecff: mov r15, r14
    r15 = v4311;

    // 0x18222ed02: xor r15, rbx
    r15 = v5367;

    // 0x18222ed09: mov rcx, r15
    rcx = v5378;

    // 0x18222ed10: mov r10, r15
    r10 = v5378;

    // 0x18222ed42: mov rsi, r14
    rsi = v4311;

    // 0x18222ed45: xor rsi, rdx
    rsi = v5445;

    // 0x18222ed4c: mov rcx, rsi
    rcx = v5456;

    // 0x18222ed53: mov rbx, rsi
    rbx = v5456;

    // 0x18222ed74: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2919;

    // 0x18222ed86: sub rsi, r13
    rsi = t67;

    // 0x18222ed93: imul rsi, rcx
    rsi = v5525;

    // 0x18222edac: mov rbx, r14
    rbx = v4311;

    // 0x18222edb3: xor rbx, rdi
    rbx = v5570;

    // 0x18222edba: mov rcx, rbx
    rcx = v5592;

    // 0x18222edc1: mov r12, rbx
    r12 = v5592;

    // 0x18222edf1: mov rdx, rcx
    rdx = v5673;

    // 0x18222edfe: mov r12, r14
    r12 = v4311;

    // 0x18222ee01: xor r12, r9
    r12 = v5677;

    // 0x18222ee08: mov rcx, r12
    rcx = v5688;

    // 0x18222ee0f: mov rbx, r12
    rbx = v5688;

    // 0x18222ee1f: mov r14, rdx
    r14 = v5719;

    // 0x18222ee2c: sub rbx, r13
    rbx = t68;

    // 0x18222ee2f: sub rbx, rsi
    rbx = t69;

    // 0x18222ee3c: mov r15, r11
    r15 = v4813;

    // 0x18222ee3f: xor r15, r10
    r15 = t70;

    // 0x18222ee42: imul r15, r10
    r15 = t71;

    // 0x18222ee46: mov rcx, r15
    rcx = v5773;

    // 0x18222ee49: shr rcx, 0x3c
    rcx = t72;

    // 0x18222ee4d: mov r12, r15
    r12 = v5773;

    // 0x18222ee50: shr r12, 0x20
    r12 = t73;

    // 0x18222ee54: shr r12, cl
    r12 = t74;

    // 0x18222ee61: add r9, rbx
    r9 = t75;

    // 0x18222ee64: xor r12, r15
    r12 = t76;

    // 0x18222ee67: imul r12, r10
    r12 = t77;

    // 0x18222ee75: mov r15, r11
    r15 = v4813;

    // 0x18222ee78: xor r15, rbx
    r15 = t78;

    // 0x18222ee7b: imul r15, rbx
    r15 = t79;

    // 0x18222ee7f: mov rcx, r15
    rcx = v5834;

    // 0x18222ee82: shr rcx, 0x3c
    rcx = t80;

    // 0x18222ee86: mov r10, r15
    r10 = v5834;

    // 0x18222ee89: shr r10, 0x20
    r10 = t81;

    // 0x18222ee8d: shr r10, cl
    r10 = t82;

    // 0x18222ee90: xor r10, r15
    r10 = t83;

    // 0x18222ee93: imul r10, rbx
    r10 = t84;

    // 0x18222ee97: xor r12, r10
    r12 = t85;

    // 0x18222eea4: xor r15, r12
    r15 = t86;

    // 0x18222eeb1: mov r8, r11
    r8 = v4813;

    // 0x18222eeb4: xor r8, rbx
    r8 = t87;

    // 0x18222eeb7: imul r8, rbx
    r8 = t88;

    // 0x18222eebb: mov rcx, r8
    rcx = v5901;

    // 0x18222eebe: shr rcx, 0x3c
    rcx = t89;

    // 0x18222eec2: mov r12, r8
    r12 = v5901;

    // 0x18222eec5: shr r12, 0x20
    r12 = t90;

    // 0x18222eec9: shr r12, cl
    r12 = t91;

    // 0x18222eecc: xor r12, r8
    r12 = t92;

    // 0x18222eecf: imul r12, rbx
    r12 = t93;

    // 0x18222eed3: xor r12, r10
    r12 = t94;

    // 0x18222eee0: xor rcx, r12
    rcx = t95;

    // 0x18222eeee: mov r12, qword ptr [rbp - 0x80]
    r12 = v3928;

    // 0x18222eef8: lea rdx, [rsi + r9]
    rdx = v5546;

    // 0x18222eefc: add rdx, r13
    rdx = t96;

    // 0x18222ef09: sub rbx, rdx
    rbx = t97;

    // 0x18222ef14: or rcx, r15
    rcx = t98;

    // 0x18222ef17: sete r8b
    r8 = t99;

    // 0x18222ef1b: and r8b, r12b
    r8 = t100;

    // 0x18222ef28: mov rax, r11
    rax = v4813;

    // 0x18222ef2b: xor rax, r15
    rax = t101;

    // 0x18222ef2e: imul rax, r15
    rax = t102;

    // 0x18222ef32: mov rcx, rax
    rcx = v6045;

    // 0x18222ef35: shr rcx, 0x3c
    rcx = t103;

    // 0x18222ef39: mov r12, rax
    r12 = v6045;

    // 0x18222ef3c: shr r12, 0x20
    r12 = t104;

    // 0x18222ef40: shr r12, cl
    r12 = t105;

    // 0x18222ef43: xor r12, rax
    r12 = t106;

    // 0x18222ef46: imul r12, r15
    r12 = t107;

    // 0x18222ef4a: xor r12, r10
    r12 = t108;

    // 0x18222ef5f: sete cl
    rcx = t109;

    // 0x18222ef68: mov r15, rcx
    r15 = v6108;

    // 0x18222ef75: mov r8, r11
    r8 = v4813;

    // 0x18222ef78: xor r8, rax
    r8 = t110;

    // 0x18222ef7b: imul r8, rax
    r8 = t111;

    // 0x18222ef7f: mov rcx, r8
    rcx = v6128;

    // 0x18222ef82: shr rcx, 0x3c
    rcx = t112;

    // 0x18222ef86: mov r11, r8
    r11 = v6128;

    // 0x18222ef89: shr r11, 0x20
    r11 = t113;

    // 0x18222ef8d: shr r11, cl
    r11 = t114;

    // 0x18222ef90: xor r11, r8
    r11 = t115;

    // 0x18222ef93: imul r11, rax
    r11 = t116;

    // 0x18222ef97: xor r11, r10
    r11 = t117;

    // 0x18222ef9e: mov rax, r11
    rax = v6168;

    // 0x18222efa1: sub rax, r13
    rax = t118;

    // 0x18222efa4: sub rax, rsi
    rax = t119;

    // 0x18222efa7: sub rax, r9
    rax = v6196;

    // 0x18222efaa: sub rax, rbx
    rax = v6204;

    // 0x18222efb7: add rcx, rax
    rcx = t120;

    // 0x18222efba: add rdx, qword ptr [rbp - 0x108]
    rdx = t121;

    // 0x18222efc1: add rdx, rbx
    rdx = v6230;

    // 0x18222efce: add rax, rdx
    rax = t122;

    // 0x18222efdc: add rax, rcx
    rax = v6248;

    // 0x18222efdf: mov r10, rax
    r10 = v6271;

    // 0x18222efe9: or r15, rdi
    r15 = v5981;

    // 0x18222eff0: mov r8, qword ptr [rbp - 0x18]
    r8 = v2870;

    // 0x18222eff4: mov rcx, r8
    rcx = v6310;

    // 0x18222eff7: or rcx, qword ptr [rbp - 0xd8]
    rcx = v5533;

    // 0x18222effe: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4980;

    // 0x18222f002: or rcx, rdi
    rcx = t123;

    // 0x18222f005: mov r11, qword ptr [rbp - 0x68]
    r11 = v5067;

    // 0x18222f009: or rcx, r11
    rcx = t124;

    // 0x18222f00c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5178;

    // 0x18222f010: or rcx, rbx
    rcx = t125;

    // 0x18222f013: or rcx, r15
    rcx = v6341;

    // 0x18222f016: or rcx, r14
    rcx = v6348;

    // 0x18222f023: imul rax, rcx
    rax = t126;

    // 0x18222f027: mov rdx, rcx
    rdx = v6355;

    // 0x18222f03b: add rcx, rax
    rcx = t127;

    // 0x18222f03e: imul rcx, qword ptr [rbp - 0x20]
    rcx = t128;

    // 0x18222f04d: imul rax, rdx
    rax = t129;

    // 0x18222f05b: add rdx, rax
    rdx = t130;

    // 0x18222f05e: imul rdx, qword ptr [rbp - 0x48]
    rdx = t131;

    // 0x18222f063: mov rax, qword ptr [rbp - 0xf8]
    rax = v2991;

    // 0x18222f071: mov rax, qword ptr [rbp - 0x110]
    rax = v5655;

    // 0x18222f086: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4408;

    // 0x18222f091: mov rax, qword ptr [rbp - 0xe0]
    rax = v2673;

    // 0x18222f0aa: mov rcx, r11
    rcx = v6330;

    // 0x18222f0ad: or cl, dil
    rcx = t132;

    // 0x18222f0b0: mov rax, rbx
    rax = v6339;

    // 0x18222f0b3: or al, r8b
    rax = t51;

    // 0x18222f0b6: or al, cl
    rax = t133;

    // 0x18222f0c6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3017;

    // 0x18222f0cd: imul r13, rcx
    r13 = t134;

    // 0x18222f0d1: mov rax, qword ptr [rbp - 0x60]
    rax = v4311;

    // 0x18222f0d5: sub rcx, rax
    rcx = v6526;

    // 0x18222f0dc: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4791;

    // 0x18222f0e3: mov rdi, rdx
    rdi = v6553;

    // 0x18222f0f5: mov rcx, rax
    rcx = v6532;

    // 0x18222f0f8: mov rax, qword ptr [rbp - 0xc0]
    rax = v3043;

    // 0x18222f0ff: sub rax, rsi
    rax = v6576;

    // 0x18222f109: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4940;

    // 0x18222f110: imul rax, rsi
    rax = v6578;

    // 0x18222f118: add rdi, rax
    rdi = v6599;

    // 0x18222f11f: sub r13, rdi
    r13 = t135;

    // 0x18222f122: sub r13, rcx
    r13 = v6633;

    // 0x18222f12f: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3069;

    // 0x18222f136: imul r9, r15
    r9 = t136;

    // 0x18222f13a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3690;

    // 0x18222f141: sub r15, rcx
    r15 = t137;

    // 0x18222f155: add r15, rdi
    r15 = t138;

    // 0x18222f15f: sub r14, r15
    r14 = v6692;

    // 0x18222f16a: imul rax, rsi
    rax = v6719;

    // 0x18222f179: add r9, rdi
    r9 = t139;

    // 0x18222f17c: sub r9, rcx
    r9 = t140;

    // 0x18222f17f: add rax, r15
    rax = v6721;

    // 0x18222f195: mov r11, rdx
    r11 = v6553;

    // 0x18222f198: or r11, rsi
    r11 = v6597;

    // 0x18222f19b: imul r11, qword ptr [rbp - 0xf0]
    r11 = v4010;

    // 0x18222f1d6: mov rax, qword ptr [rbp - 0x28]
    rax = v3082;

    // 0x18222f1da: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4218;

    // 0x18222f1e1: sub rax, rbx
    rax = t141;

    // 0x18222f1ec: mov r10, qword ptr [rbp - 0x48]
    r10 = v2978;

    // 0x18222f1f0: sub r10, rbx
    r10 = t142;

    // 0x18222f1f3: sub r10, rdx
    r10 = v6882;

    // 0x18222f1fa: imul r10, rsi
    r10 = v6890;

    // 0x18222f20f: add r12, rdi
    r12 = v6924;

    // 0x18222f212: imul r12, rsi
    r12 = v6926;

    // 0x18222f21e: mov al, byte ptr [rbp - 1]
    rax = t143;

    // 0x18222f221: or al, byte ptr [rbp - 0x90]
    rax = t143;

    // 0x18222f227: or al, sil
    rax = t143;

    // 0x18222f22a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6506;

    // 0x18222f22e: and cl, al
    rcx = t144;

    // 0x18222f234: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5240;

    // 0x18222f238: imul r13, rcx
    r13 = t145;

    // 0x18222f23c: mov rax, qword ptr [rbp - 0x18]
    rax = v6614;

    // 0x18222f240: add rax, r13
    rax = t146;

    // 0x18222f247: neg rax
    rax = t147;

    // 0x18222f24a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5533;

    // 0x18222f251: imul rax, rsi
    rax = v7025;

    // 0x18222f259: sub r9, r15
    r9 = v6763;

    // 0x18222f25c: imul r9, rcx
    r9 = t148;

    // 0x18222f26b: sub rax, r9
    rax = t149;

    // 0x18222f26e: imul rax, rsi
    rax = v7075;

    // 0x18222f276: add rdx, r10
    rdx = v6909;

    // 0x18222f279: add rbx, rdx
    rbx = t150;

    // 0x18222f27c: mov r9, qword ptr [rbp - 0x28]
    r9 = v6857;

    // 0x18222f280: sub r9, rdx
    r9 = t151;

    // 0x18222f287: imul r9, rcx
    r9 = t152;

    // 0x18222f28b: add rdx, r9
    rdx = t153;

    // 0x18222f28e: neg rdx
    rdx = t154;

    // 0x18222f291: imul rdx, rsi
    rdx = v7147;

    // 0x18222f299: mov rax, qword ptr [rbp - 0xc8]
    rax = v3966;

    // 0x18222f2a0: sub rax, r14
    rax = v7163;

    // 0x18222f2a6: imul rax, rsi
    rax = v7173;

    // 0x18222f2c1: imul rax, rcx
    rax = t155;

    // 0x18222f2cc: sub rdi, rax
    rdi = t156;

    // 0x18222f2d9: add rax, rdi
    rax = t157;

    // 0x18222f2dc: imul rax, rsi
    rax = v7239;

    // 0x18222f2e9: or cl, byte ptr [rbp - 0x10]
    rcx = t158;

    // 0x18222f2fb: movzx ecx, cl
    rcx = t159;

    // 0x18222f2fe: and eax, ecx
    rax = t160;

    // 0x18222f300: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6292;

    // 0x18222f304: or rax, rsi
    rax = v7287;

    // 0x18222f307: imul rax, qword ptr [rbp - 0x100]
    rax = t161;

    // 0x18222f30f: add rax, qword ptr [rbp - 0xf8]
    rax = t162;

    // 0x18222f316: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x18222f322: add r13, qword ptr [rbp - 0x70]
    r13 = t163;

    // 0x18222f326: mov rax, qword ptr [rbp - 0xc0]
    rax = v6578;

    // 0x18222f32d: sub rax, r13
    rax = t164;

    // 0x18222f330: add r13, qword ptr [rbp - 0xb0]
    r13 = v7328;

    // 0x18222f337: mov rcx, qword ptr [rbp - 0x20]
    rcx = t165;

    // 0x18222f33b: mov r10, qword ptr [rbp - 0x18]
    r10 = v7035;

    // 0x18222f33f: sub rcx, r10
    rcx = t166;

    // 0x18222f342: sub rax, r10
    rax = t167;

    // 0x18222f345: add r13, r10
    r13 = t168;

    // 0x18222f348: mov r10, qword ptr [rbp - 0x120]
    r10 = v5719;

    // 0x18222f353: sub rax, rcx
    rax = v7366;

    // 0x18222f356: add r13, rcx
    r13 = v7374;

    // 0x18222f35d: add r13, rax
    r13 = v7396;

    // 0x18222f36f: imul rax, qword ptr [rbp - 0x118]
    rax = t169;

    // 0x18222f381: add rcx, rax
    rcx = t170;

    // 0x18222f394: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6659;

    // 0x18222f39b: mov r13, qword ptr [rbp - 0x60]
    r13 = v6725;

    // 0x18222f39f: add rcx, r13
    rcx = t171;

    // 0x18222f3a6: sub rcx, r15
    rcx = v7462;

    // 0x18222f3a9: add r15, qword ptr [rbp - 0x160]
    r15 = v3754;

    // 0x18222f3b4: mov rax, qword ptr [rbp - 0x90]
    rax = v7058;

    // 0x18222f3bb: sub rcx, rax
    rcx = t172;

    // 0x18222f3be: sub r13, rax
    r13 = t173;

    // 0x18222f3c1: add r15, rax
    r15 = v7502;

    // 0x18222f3c4: mov rax, qword ptr [rbp - 0x50]
    rax = v7083;

    // 0x18222f3c8: sub rcx, rax
    rcx = t174;

    // 0x18222f3cb: sub r13, rax
    r13 = t175;

    // 0x18222f3ce: add r15, rax
    r15 = t176;

    // 0x18222f3d5: mov rsi, r10
    rsi = v7382;

    // 0x18222f3d8: sub r13, rcx
    r13 = v7538;

    // 0x18222f3db: add r15, rcx
    r15 = v7546;

    // 0x18222f3de: mov r10, qword ptr [rbp - 0x30]
    r10 = v6292;

    // 0x18222f3e6: add r15, r13
    r15 = v7568;

    // 0x18222f3f1: lea rax, [r9 + rdx]
    rax = t177;

    // 0x18222f3f5: add rbx, rax
    rbx = t178;

    // 0x18222f3f8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7116;

    // 0x18222f3fc: sub rcx, rax
    rcx = t179;

    // 0x18222f3ff: add r9, qword ptr [rbp - 0x98]
    r9 = t180;

    // 0x18222f406: mov rax, qword ptr [rbp - 0x48]
    rax = v6890;

    // 0x18222f40a: sub rax, r9
    rax = t181;

    // 0x18222f40d: sub rax, rdx
    rax = t182;

    // 0x18222f414: add rbx, rcx
    rbx = v7603;

    // 0x18222f417: sub rax, rcx
    rax = v7639;

    // 0x18222f41a: mov rcx, r10
    rcx = v7576;

    // 0x18222f421: add rax, rbx
    rax = v7651;

    // 0x18222f42c: or rcx, rsi
    rcx = v7558;

    // 0x18222f42f: mov rax, qword ptr [rbp - 0xf0]
    rax = v4010;

    // 0x18222f436: sub rax, r14
    rax = v7699;

    // 0x18222f43c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7181;

    // 0x18222f451: add r11, r14
    r11 = v7159;

    // 0x18222f454: add r11, rdx
    r11 = v7717;

    // 0x18222f457: add r11, rax
    r11 = v7747;

    // 0x18222f462: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4580;

    // 0x18222f469: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5269;

    // 0x18222f470: sub rcx, rdx
    rcx = t183;

    // 0x18222f47d: add rax, rcx
    rax = t184;

    // 0x18222f480: imul rax, qword ptr [rbp - 0x38]
    rax = t185;

    // 0x18222f485: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6168;

    // 0x18222f489: sub rcx, rdx
    rcx = t186;

    // 0x18222f48c: sub rcx, rax
    rcx = t187;

    // 0x18222f48f: mov r9, rcx
    r9 = v7810;

    // 0x18222f49c: add rcx, r9
    rcx = t188;

    // 0x18222f4a6: add rdx, rax
    rdx = t189;

    // 0x18222f4b3: add rax, rdx
    rax = t190;

    // 0x18222f4b6: mov r9, qword ptr [rbp - 0x128]
    r9 = v6115;

    // 0x18222f4c1: add rax, rcx
    rax = v7848;

    // 0x18222f4cc: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7247;

    // 0x18222f4d3: sub rdi, r10
    rdi = t191;

    // 0x18222f4e0: add rax, rdi
    rax = t192;

    // 0x18222f4e7: sub rdi, rax
    rdi = v7883;

    // 0x18222f4f4: add rcx, rdi
    rcx = t193;

    // 0x18222f4fc: sub rdi, rcx
    rdi = v7905;

    // 0x18222f509: add rdx, rdi
    rdx = t194;

    // 0x18222f510: add r8, qword ptr [rbp - 0xe8]
    r8 = v3108;

    // 0x18222f51b: add r8, qword ptr [rbp - 0xa8]
    r8 = t195;

    // 0x18222f522: add r8, r10
    r8 = t196;

    // 0x18222f525: add r8, rax
    r8 = v7973;

    // 0x18222f528: add r8, rcx
    r8 = v7981;

    // 0x18222f52b: add r8, rdx
    r8 = v7989;

    // 0x18222f538: add rax, r8
    rax = t197;

    // 0x18222f53b: add rax, qword ptr [rbp - 0x130]
    rax = t198;

    // 0x18222f549: pop rbp
    rbp = v2057;

    // 0x1822225b5: mov rsp, r12
    rsp = v7315;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6391;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v6411;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7307;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7408;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a29b: mov r11, qword ptr [rsp + 0x118]
    r11 = v7443;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7582;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7673;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7755;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v8103;

    // 0x18005c632: mov rsi, rdx
    rsi = v8057;

    // 0x18005c635: imul rsi, r11
    rsi = t199;

    // 0x18005c639: mov rax, rsi
    rax = v8169;

    // 0x18005c63c: shr rax, 0x20
    rax = t200;

    // 0x18005c640: mov rcx, rsi
    rcx = v8169;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t201;

    // 0x18005c647: shr rax, cl
    rax = t202;

    // 0x18005c64a: xor rax, rsi
    rax = t203;

    // 0x18005c64d: imul rax, r11
    rax = t204;

    // 0x18005c651: xor rax, rdx
    rax = t205;

    // 0x18005c65e: imul rdx, rax
    rdx = t206;

    // 0x18005c66c: xor rcx, rdx
    rcx = t207;

    // 0x18005c67e: imul rax, rdx
    rax = t208;

    // 0x18005c68c: xor rsi, rax
    rsi = t209;

    // 0x18005c68f: mov r11, rcx
    r11 = v8224;

    // 0x18005c697: mov rax, r11
    rax = v8254;

    // 0x18005c69a: mul r10
    rax = t210;
    rdx = t211;

    // 0x18005c69d: div r8
    rax = t212;
    rdx = t213;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t221;
    *(uint8_t*)0x7fff001fee6e = t222;
    *(uint8_t*)0x7fff001fee6d = t223;
    *(uint8_t*)0x7fff001fee6c = t224;
    *(uint8_t*)0x7fff001fee6b = t225;
    *(uint8_t*)0x7fff001fee6a = t226;
    *(uint8_t*)0x7fff001fee69 = t227;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t228;
    *(uint8_t*)0x7fff001fee76 = t229;
    *(uint8_t*)0x7fff001fee75 = t230;
    *(uint8_t*)0x7fff001fee74 = t231;
    *(uint8_t*)0x7fff001fee73 = t232;
    *(uint8_t*)0x7fff001fee72 = t233;
    *(uint8_t*)0x7fff001fee71 = t234;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t235;
    *(uint8_t*)0x7fff001fee7e = t236;
    *(uint8_t*)0x7fff001fee7d = t237;
    *(uint8_t*)0x7fff001fee7c = t238;
    *(uint8_t*)0x7fff001fee7b = t239;
    *(uint8_t*)0x7fff001fee7a = t240;
    *(uint8_t*)0x7fff001fee79 = t241;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t242;
    *(uint8_t*)0x7fff001fee96 = t243;
    *(uint8_t*)0x7fff001fee95 = t244;
    *(uint8_t*)0x7fff001fee94 = t245;
    *(uint8_t*)0x7fff001fee93 = t246;
    *(uint8_t*)0x7fff001fee92 = t247;
    *(uint8_t*)0x7fff001fee91 = t248;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t249;
    *(uint8_t*)0x7fff001feeae = t250;
    *(uint8_t*)0x7fff001feead = t251;
    *(uint8_t*)0x7fff001feeac = t252;
    *(uint8_t*)0x7fff001feeab = t253;
    *(uint8_t*)0x7fff001feeaa = t254;
    *(uint8_t*)0x7fff001feea9 = t255;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t256;
    *(uint8_t*)0x7fff001fef1e = t257;
    *(uint8_t*)0x7fff001fef1d = t258;
    *(uint8_t*)0x7fff001fef1c = t259;
    *(uint8_t*)0x7fff001fef1b = t260;
    *(uint8_t*)0x7fff001fef1a = t261;
    *(uint8_t*)0x7fff001fef19 = t262;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t263;
    *(uint8_t*)0x7fff001fef5e = t264;
    *(uint8_t*)0x7fff001fef5d = t265;
    *(uint8_t*)0x7fff001fef5c = t266;
    *(uint8_t*)0x7fff001fef5b = t267;
    *(uint8_t*)0x7fff001fef5a = t268;
    *(uint8_t*)0x7fff001fef59 = t269;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t270;
    *(uint8_t*)0x7fff001fef76 = t271;
    *(uint8_t*)0x7fff001fef75 = t272;
    *(uint8_t*)0x7fff001fef74 = t273;
    *(uint8_t*)0x7fff001fef73 = t274;
    *(uint8_t*)0x7fff001fef72 = t275;
    *(uint8_t*)0x7fff001fef71 = t276;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t277;
    *(uint8_t*)0x7fff001fefa6 = t278;
    *(uint8_t*)0x7fff001fefa5 = t279;
    *(uint8_t*)0x7fff001fefa4 = t280;
    *(uint8_t*)0x7fff001fefa3 = t281;
    *(uint8_t*)0x7fff001fefa2 = t282;
    *(uint8_t*)0x7fff001fefa1 = t283;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t284;
    *(uint8_t*)0x7fff001fefae = t285;
    *(uint8_t*)0x7fff001fefad = t286;
    *(uint8_t*)0x7fff001fefac = t287;
    *(uint8_t*)0x7fff001fefab = t288;
    *(uint8_t*)0x7fff001fefaa = t289;
    *(uint8_t*)0x7fff001fefa9 = t290;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182224b2d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822a6a5a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822a6a6b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18222e487: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18222e496: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xcd;
    *(uint8_t*)0x7fff001fed2e = 0x15;
    *(uint8_t*)0x7fff001fed2d = 0x8e;
    *(uint8_t*)0x7fff001fed2c = 0x4;
    *(uint8_t*)0x7fff001fed2b = 0xb8;
    *(uint8_t*)0x7fff001fed2a = 0x4c;
    *(uint8_t*)0x7fff001fed29 = 0x88;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x18222e4c4: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xe652da51697f9b66;

    // 0x18222e4d0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t291;
    *(uint8_t*)0x7fff001fee16 = t292;
    *(uint8_t*)0x7fff001fee15 = t293;
    *(uint8_t*)0x7fff001fee14 = t294;
    *(uint8_t*)0x7fff001fee13 = t295;
    *(uint8_t*)0x7fff001fee12 = t296;
    *(uint8_t*)0x7fff001fee11 = t297;
    *(uint64_t*)0x7fff001fee10 = v2840;

    // 0x18222e4e0: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x3bc80845c38e6e51;

    // 0x18222e4e7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2870;

    // 0x18222e4f8: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x3bc80845c38e6e52;

    // 0x18222e50c: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x1a8f34da2a8bf32;

    // 0x18222e51f: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x1a8f34da2a8bf31;

    // 0x18222e526: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x18222e53b: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v2965;

    // 0x18222e547: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t298;
    *(uint8_t*)0x7fff001fedee = t299;
    *(uint8_t*)0x7fff001feded = t300;
    *(uint8_t*)0x7fff001fedec = t301;
    *(uint8_t*)0x7fff001fedeb = t302;
    *(uint8_t*)0x7fff001fedea = t303;
    *(uint8_t*)0x7fff001fede9 = t304;
    *(uint64_t*)0x7fff001fede8 = v2978;

    // 0x18222e550: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t305;
    *(uint8_t*)0x7fff001fed3e = t306;
    *(uint8_t*)0x7fff001fed3d = t307;
    *(uint8_t*)0x7fff001fed3c = t308;
    *(uint8_t*)0x7fff001fed3b = t309;
    *(uint8_t*)0x7fff001fed3a = t310;
    *(uint8_t*)0x7fff001fed39 = t311;
    *(uint64_t*)0x7fff001fed38 = v2991;

    // 0x18222e55c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
    *(uint64_t*)0x7fff001fee20 = v3004;

    // 0x18222e565: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t319;
    *(uint8_t*)0x7fff001fed86 = t320;
    *(uint8_t*)0x7fff001fed85 = t321;
    *(uint8_t*)0x7fff001fed84 = t322;
    *(uint8_t*)0x7fff001fed83 = t323;
    *(uint8_t*)0x7fff001fed82 = t324;
    *(uint8_t*)0x7fff001fed81 = t325;
    *(uint64_t*)0x7fff001fed80 = v3017;

    // 0x18222e574: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3030;

    // 0x18222e583: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t326;
    *(uint8_t*)0x7fff001fed76 = t327;
    *(uint8_t*)0x7fff001fed75 = t328;
    *(uint8_t*)0x7fff001fed74 = t329;
    *(uint8_t*)0x7fff001fed73 = t330;
    *(uint8_t*)0x7fff001fed72 = t331;
    *(uint8_t*)0x7fff001fed71 = t332;
    *(uint64_t*)0x7fff001fed70 = v3043;

    // 0x18222e592: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t333;
    *(uint8_t*)0x7fff001fee06 = t334;
    *(uint8_t*)0x7fff001fee05 = t335;
    *(uint8_t*)0x7fff001fee04 = t336;
    *(uint8_t*)0x7fff001fee03 = t337;
    *(uint8_t*)0x7fff001fee02 = t338;
    *(uint8_t*)0x7fff001fee01 = t339;
    *(uint64_t*)0x7fff001fee00 = v3056;

    // 0x18222e59e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t340;
    *(uint8_t*)0x7fff001fed7e = t341;
    *(uint8_t*)0x7fff001fed7d = t342;
    *(uint8_t*)0x7fff001fed7c = t343;
    *(uint8_t*)0x7fff001fed7b = t344;
    *(uint8_t*)0x7fff001fed7a = t345;
    *(uint8_t*)0x7fff001fed79 = t346;
    *(uint64_t*)0x7fff001fed78 = v3069;

    // 0x18222e5ad: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t347;
    *(uint8_t*)0x7fff001fee0e = t348;
    *(uint8_t*)0x7fff001fee0d = t349;
    *(uint8_t*)0x7fff001fee0c = t350;
    *(uint8_t*)0x7fff001fee0b = t351;
    *(uint8_t*)0x7fff001fee0a = t352;
    *(uint8_t*)0x7fff001fee09 = t353;
    *(uint64_t*)0x7fff001fee08 = v3082;

    // 0x18222e5b9: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3095;

    // 0x18222e5e2: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x18222e5ef: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x18;

    // 0x18222e607: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18222e652: cmp r15, r14
    *(bytes<0>*)<sym> = v3261;

    // 0x18222e6ba: mov qword ptr [r11 + rbx], r14
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x35;
    *(uint64_t*)0x18 = v3433;

    // 0x18222e70a: mov qword ptr [rsi + rbx], r11
    *(uint8_t*)0x7 = 0x63;
    *(uint8_t*)0x6 = 0x12;
    *(uint8_t*)0x5 = 0xd4;
    *(uint8_t*)0x4 = 0x17;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0xbf;
    *(uint8_t*)0x1 = 0xf2;
    *(uint64_t*)0x0 = v3506;

    // 0x18222e761: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xbd;
    *(uint64_t*)0x7fff001fed48 = v3108;

    // 0x18222e789: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3690;

    // 0x18222e7ad: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3727;

    // 0x18222e7c5: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x3e;
    *(uint8_t*)0x7fff001fecd6 = 0x44;
    *(uint8_t*)0x7fff001fecd5 = 0xc2;
    *(uint8_t*)0x7fff001fecd4 = 0xf3;
    *(uint8_t*)0x7fff001fecd3 = 0xbd;
    *(uint8_t*)0x7fff001fecd2 = 0x1c;
    *(uint8_t*)0x7fff001fecd1 = 0xef;
    *(uint64_t*)0x7fff001fecd0 = v3754;

    // 0x18222e7d9: mov qword ptr [r14 + rsi], r11
    *(uint8_t*)0x1821d35b7 = 0x0;
    *(uint8_t*)0x1821d35b6 = 0x0;
    *(uint8_t*)0x1821d35b5 = 0x0;
    *(uint8_t*)0x1821d35b4 = 0x0;
    *(uint8_t*)0x1821d35b3 = 0x24;
    *(uint8_t*)0x1821d35b2 = 0xaf;
    *(uint8_t*)0x1821d35b1 = 0xbb;
    *(uint64_t*)0x1821d35b0 = v3773;

    // 0x18222e889: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v3966;

    // 0x18222e89a: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v3940;

    // 0x18222e8ae: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x3d;
    *(uint8_t*)0x7fff001fed46 = 0xc3;
    *(uint8_t*)0x7fff001fed45 = 0x3e;
    *(uint8_t*)0x7fff001fed44 = 0xf2;
    *(uint8_t*)0x7fff001fed43 = 0xe6;
    *(uint8_t*)0x7fff001fed42 = 0x56;
    *(uint8_t*)0x7fff001fed41 = 0x21;
    *(uint64_t*)0x7fff001fed40 = v4010;

    // 0x18222e8bc: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2900;

    // 0x18222e8da: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0xc2;
    *(uint8_t*)0x7fff001fecde = 0x3c;
    *(uint8_t*)0x7fff001fecdd = 0xc1;
    *(uint8_t*)0x7fff001fecdc = 0xd;
    *(uint8_t*)0x7fff001fecdb = 0x19;
    *(uint8_t*)0x7fff001fecda = 0xa9;
    *(uint8_t*)0x7fff001fecd9 = 0xde;
    *(uint64_t*)0x7fff001fecd8 = v4076;

    // 0x18222e8f8: mov qword ptr [r14 + rsi], r11
    *(uint8_t*)0x1821d35bf = 0x0;
    *(uint8_t*)0x1821d35be = 0x0;
    *(uint8_t*)0x1821d35bd = 0x0;
    *(uint8_t*)0x1821d35bc = 0x0;
    *(uint8_t*)0x1821d35bb = 0xa2;
    *(uint8_t*)0x1821d35ba = 0xe9;
    *(uint8_t*)0x1821d35b9 = 0xe6;
    *(uint64_t*)0x1821d35b8 = v4115;

    // 0x18222e94f: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4218;

    // 0x18222e95f: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v2919;

    // 0x18222e96d: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3928;

    // 0x18222e9df: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xd0;
    *(uint8_t*)0x7fff001fedae = 0x3b;
    *(uint8_t*)0x7fff001fedad = 0x3b;
    *(uint8_t*)0x7fff001fedac = 0xd0;
    *(uint8_t*)0x7fff001fedab = 0x8f;
    *(uint8_t*)0x7fff001fedaa = 0xc1;
    *(uint8_t*)0x7fff001feda9 = 0x30;
    *(uint64_t*)0x7fff001feda8 = v4408;

    // 0x18222ea6d: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0xf4;
    *(uint8_t*)0x7fff001fece6 = 0x54;
    *(uint8_t*)0x7fff001fece5 = 0xd8;
    *(uint8_t*)0x7fff001fece4 = 0xf5;
    *(uint8_t*)0x7fff001fece3 = 0x35;
    *(uint8_t*)0x7fff001fece2 = 0x22;
    *(uint8_t*)0x7fff001fece1 = 0xb;
    *(uint64_t*)0x7fff001fece0 = v4580;

    // 0x18222ead4: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18222eb1a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa2817e6f5cf2a8ba;

    // 0x18222eb25: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18222eb2e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4791;

    // 0x18222ebae: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4940;

    // 0x18222ebce: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4980;

    // 0x18222ec15: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v5067;

    // 0x18222ec61: cmp r12, rcx
    *(bytes<0>*)<sym> = t354;

    // 0x18222ec68: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5178;

    // 0x18222ec98: movzx ecx, bl
    *(bytes<0>*)<sym> = t355;
    *(bytes<0>*)<sym> = t356;

    // 0x18222ec9b: and r9d, ecx
    *(bytes<0>*)<sym> = t357;

    // 0x18222ec9e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t358;
    *(uint8_t*)0x7fff001fedfe = t359;
    *(uint8_t*)0x7fff001fedfd = t360;
    *(uint8_t*)0x7fff001fedfc = t361;
    *(uint8_t*)0x7fff001fedfb = t362;
    *(uint8_t*)0x7fff001fedfa = t363;
    *(uint8_t*)0x7fff001fedf9 = t364;
    *(uint64_t*)0x7fff001fedf8 = v5240;

    // 0x18222ecac: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t365;
    *(uint8_t*)0x7fff001fecee = t366;
    *(uint8_t*)0x7fff001feced = t367;
    *(uint8_t*)0x7fff001fecec = t368;
    *(uint8_t*)0x7fff001feceb = t369;
    *(uint8_t*)0x7fff001fecea = t370;
    *(uint8_t*)0x7fff001fece9 = t371;
    *(uint64_t*)0x7fff001fece8 = v5269;

    // 0x18222ed8c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5533;

    // 0x18222ed9a: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5550;

    // 0x18222edaf: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4311;

    // 0x18222ede7: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x2f;
    *(uint8_t*)0x7fff001fed26 = 0x60;
    *(uint8_t*)0x7fff001fed25 = 0x1a;
    *(uint8_t*)0x7fff001fed24 = 0xbf;
    *(uint8_t*)0x7fff001fed23 = 0xf;
    *(uint8_t*)0x7fff001fed22 = 0xe0;
    *(uint8_t*)0x7fff001fed21 = 0x40;
    *(uint64_t*)0x7fff001fed20 = v5655;

    // 0x18222eee7: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5719;

    // 0x18222ef10: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5981;

    // 0x18222ef57: cmp r12, rax
    *(bytes<0>*)<sym> = t372;

    // 0x18222ef9a: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t373;
    *(uint8_t*)0x7fff001fedb6 = t374;
    *(uint8_t*)0x7fff001fedb5 = t375;
    *(uint8_t*)0x7fff001fedb4 = t376;
    *(uint8_t*)0x7fff001fedb3 = t377;
    *(uint8_t*)0x7fff001fedb2 = t378;
    *(uint8_t*)0x7fff001fedb1 = t379;
    *(uint64_t*)0x7fff001fedb0 = v6168;

    // 0x18222efd1: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6115;

    // 0x18222efe2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t380;
    *(uint8_t*)0x7fff001fed06 = t381;
    *(uint8_t*)0x7fff001fed05 = t382;
    *(uint8_t*)0x7fff001fed04 = t383;
    *(uint8_t*)0x7fff001fed03 = t384;
    *(uint8_t*)0x7fff001fed02 = t385;
    *(uint8_t*)0x7fff001fed01 = t386;
    *(uint64_t*)0x7fff001fed00 = v6271;

    // 0x18222efec: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6292;

    // 0x18222f02a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t387;
    *(uint8_t*)0x7fff001fed1e = t388;
    *(uint8_t*)0x7fff001fed1d = t389;
    *(uint8_t*)0x7fff001fed1c = t390;
    *(uint8_t*)0x7fff001fed1b = t391;
    *(uint8_t*)0x7fff001fed1a = t392;
    *(uint8_t*)0x7fff001fed19 = t393;
    *(uint64_t*)0x7fff001fed18 = v6355;

    // 0x18222f06a: sub qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t394;
    *(uint8_t*)0x7fff001fed36 = t395;
    *(uint8_t*)0x7fff001fed35 = t396;
    *(uint8_t*)0x7fff001fed34 = t397;
    *(uint8_t*)0x7fff001fed33 = t398;
    *(uint8_t*)0x7fff001fed32 = t399;
    *(uint8_t*)0x7fff001fed31 = t400;
    *(uint64_t*)0x7fff001fed30 = t401;

    // 0x18222f098: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = t402;
    *(uint8_t*)0x7fff001fee46 = t403;
    *(uint8_t*)0x7fff001fee45 = t404;
    *(uint8_t*)0x7fff001fee44 = t405;
    *(uint8_t*)0x7fff001fee43 = t406;
    *(uint8_t*)0x7fff001fee42 = t407;
    *(uint8_t*)0x7fff001fee41 = t408;
    *(uint64_t*)0x7fff001fee40 = v6279;

    // 0x18222f09b: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
    *(uint64_t*)0x7fff001fee48 = v6391;

    // 0x18222f09f: mov qword ptr [rax + 0x28], rdx
    *(uint8_t*)0x7fff001fee6f = t416;
    *(uint8_t*)0x7fff001fee6e = t417;
    *(uint8_t*)0x7fff001fee6d = t418;
    *(uint8_t*)0x7fff001fee6c = t419;
    *(uint8_t*)0x7fff001fee6b = t420;
    *(uint8_t*)0x7fff001fee6a = t421;
    *(uint8_t*)0x7fff001fee69 = t422;
    *(uint64_t*)0x7fff001fee68 = v6411;

    // 0x18222f0b8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6506;

    // 0x18222f0d8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t423;
    *(uint8_t*)0x7fff001fee16 = t424;
    *(uint8_t*)0x7fff001fee15 = t425;
    *(uint8_t*)0x7fff001fee14 = t426;
    *(uint8_t*)0x7fff001fee13 = t427;
    *(uint8_t*)0x7fff001fee12 = t428;
    *(uint8_t*)0x7fff001fee11 = t429;
    *(uint64_t*)0x7fff001fee10 = v6534;

    // 0x18222f0ee: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6561;

    // 0x18222f102: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t430;
    *(uint8_t*)0x7fff001fed76 = t431;
    *(uint8_t*)0x7fff001fed75 = t432;
    *(uint8_t*)0x7fff001fed74 = t433;
    *(uint8_t*)0x7fff001fed73 = t434;
    *(uint8_t*)0x7fff001fed72 = t435;
    *(uint8_t*)0x7fff001fed71 = t436;
    *(uint64_t*)0x7fff001fed70 = v6578;

    // 0x18222f114: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t437;
    *(uint8_t*)0x7fff001fedc6 = t438;
    *(uint8_t*)0x7fff001fedc5 = t439;
    *(uint8_t*)0x7fff001fedc4 = t440;
    *(uint8_t*)0x7fff001fedc3 = t441;
    *(uint8_t*)0x7fff001fedc2 = t442;
    *(uint8_t*)0x7fff001fedc1 = t443;
    *(uint64_t*)0x7fff001fedc0 = v6599;

    // 0x18222f11b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t444;
    *(uint8_t*)0x7fff001fee1e = t445;
    *(uint8_t*)0x7fff001fee1d = t446;
    *(uint8_t*)0x7fff001fee1c = t447;
    *(uint8_t*)0x7fff001fee1b = t448;
    *(uint8_t*)0x7fff001fee1a = t449;
    *(uint8_t*)0x7fff001fee19 = t450;
    *(uint64_t*)0x7fff001fee18 = v6614;

    // 0x18222f144: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t451;
    *(uint8_t*)0x7fff001fed7e = t452;
    *(uint8_t*)0x7fff001fed7d = t453;
    *(uint8_t*)0x7fff001fed7c = t454;
    *(uint8_t*)0x7fff001fed7b = t455;
    *(uint8_t*)0x7fff001fed7a = t456;
    *(uint8_t*)0x7fff001fed79 = t457;
    *(uint64_t*)0x7fff001fed78 = v6659;

    // 0x18222f162: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0xf4;
    *(uint8_t*)0x7fff001fedce = 0xa0;
    *(uint8_t*)0x7fff001fedcd = 0xe6;
    *(uint8_t*)0x7fff001fedcc = 0xb0;
    *(uint8_t*)0x7fff001fedcb = 0x70;
    *(uint8_t*)0x7fff001fedca = 0xb7;
    *(uint8_t*)0x7fff001fedc9 = 0x99;
    *(uint64_t*)0x7fff001fedc8 = v6700;

    // 0x18222f171: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xb;
    *(uint8_t*)0x7fff001fedd6 = 0x5f;
    *(uint8_t*)0x7fff001fedd5 = 0x19;
    *(uint8_t*)0x7fff001fedd4 = 0x4f;
    *(uint8_t*)0x7fff001fedd3 = 0x8f;
    *(uint8_t*)0x7fff001fedd2 = 0x48;
    *(uint8_t*)0x7fff001fedd1 = 0x66;
    *(uint64_t*)0x7fff001fedd0 = v6725;

    // 0x18222f175: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xc1;
    *(uint8_t*)0x7fff001fedde = 0xbb;
    *(uint8_t*)0x7fff001feddd = 0x3d;
    *(uint8_t*)0x7fff001feddc = 0xc;
    *(uint8_t*)0x7fff001feddb = 0x42;
    *(uint8_t*)0x7fff001fedda = 0xe3;
    *(uint8_t*)0x7fff001fedd9 = 0x10;
    *(uint64_t*)0x7fff001fedd8 = v6721;

    // 0x18222f1e4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t458;
    *(uint8_t*)0x7fff001fee0e = t459;
    *(uint8_t*)0x7fff001fee0d = t460;
    *(uint8_t*)0x7fff001fee0c = t461;
    *(uint8_t*)0x7fff001fee0b = t462;
    *(uint8_t*)0x7fff001fee0a = t463;
    *(uint8_t*)0x7fff001fee09 = t464;
    *(uint64_t*)0x7fff001fee08 = v6857;

    // 0x18222f1f6: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t465;
    *(uint8_t*)0x7fff001fedee = t466;
    *(uint8_t*)0x7fff001feded = t467;
    *(uint8_t*)0x7fff001fedec = t468;
    *(uint8_t*)0x7fff001fedeb = t469;
    *(uint8_t*)0x7fff001fedea = t470;
    *(uint8_t*)0x7fff001fede9 = t471;
    *(uint64_t*)0x7fff001fede8 = v6890;

    // 0x18222f1fe: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t472;
    *(uint8_t*)0x7fff001fed9e = t473;
    *(uint8_t*)0x7fff001fed9d = t474;
    *(uint8_t*)0x7fff001fed9c = t475;
    *(uint8_t*)0x7fff001fed9b = t476;
    *(uint8_t*)0x7fff001fed9a = t477;
    *(uint8_t*)0x7fff001fed99 = t478;
    *(uint64_t*)0x7fff001fed98 = v6909;

    // 0x18222f216: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0xf1;
    *(uint8_t*)0x7fff001fedf6 = 0x9;
    *(uint8_t*)0x7fff001fedf5 = 0xf6;
    *(uint8_t*)0x7fff001fedf4 = 0x99;
    *(uint8_t*)0x7fff001fedf3 = 0xa2;
    *(uint8_t*)0x7fff001fedf2 = 0xd2;
    *(uint8_t*)0x7fff001fedf1 = 0xbb;
    *(uint64_t*)0x7fff001fedf0 = v6934;

    // 0x18222f230: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6974;

    // 0x18222f243: sub qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t479;
    *(uint8_t*)0x7fff001fee16 = t480;
    *(uint8_t*)0x7fff001fee15 = t481;
    *(uint8_t*)0x7fff001fee14 = t482;
    *(uint8_t*)0x7fff001fee13 = t483;
    *(uint8_t*)0x7fff001fee12 = t484;
    *(uint8_t*)0x7fff001fee11 = t485;
    *(uint64_t*)0x7fff001fee10 = t165;

    // 0x18222f255: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t486;
    *(uint8_t*)0x7fff001fee1e = t487;
    *(uint8_t*)0x7fff001fee1d = t488;
    *(uint8_t*)0x7fff001fee1c = t489;
    *(uint8_t*)0x7fff001fee1b = t490;
    *(uint8_t*)0x7fff001fee1a = t491;
    *(uint8_t*)0x7fff001fee19 = t492;
    *(uint64_t*)0x7fff001fee18 = v7035;

    // 0x18222f260: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t493;
    *(uint8_t*)0x7fff001feda6 = t494;
    *(uint8_t*)0x7fff001feda5 = t495;
    *(uint8_t*)0x7fff001feda4 = t496;
    *(uint8_t*)0x7fff001feda3 = t497;
    *(uint8_t*)0x7fff001feda2 = t498;
    *(uint8_t*)0x7fff001feda1 = t499;
    *(uint64_t*)0x7fff001feda0 = v7058;

    // 0x18222f272: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t500;
    *(uint8_t*)0x7fff001fede6 = t501;
    *(uint8_t*)0x7fff001fede5 = t502;
    *(uint8_t*)0x7fff001fede4 = t503;
    *(uint8_t*)0x7fff001fede3 = t504;
    *(uint8_t*)0x7fff001fede2 = t505;
    *(uint8_t*)0x7fff001fede1 = t506;
    *(uint64_t*)0x7fff001fede0 = v7083;

    // 0x18222f283: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t507;
    *(uint8_t*)0x7fff001fee0e = t508;
    *(uint8_t*)0x7fff001fee0d = t509;
    *(uint8_t*)0x7fff001fee0c = t510;
    *(uint8_t*)0x7fff001fee0b = t511;
    *(uint8_t*)0x7fff001fee0a = t512;
    *(uint8_t*)0x7fff001fee09 = t513;
    *(uint64_t*)0x7fff001fee08 = v7116;

    // 0x18222f2aa: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0xa2;
    *(uint8_t*)0x7fff001fed6a = 0xe9;
    *(uint8_t*)0x7fff001fed69 = 0xe6;
    *(uint64_t*)0x7fff001fed68 = v7181;

    // 0x18222f2c5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t514;
    *(uint8_t*)0x7fff001fed8e = t515;
    *(uint8_t*)0x7fff001fed8d = t516;
    *(uint8_t*)0x7fff001fed8c = t517;
    *(uint8_t*)0x7fff001fed8b = t518;
    *(uint8_t*)0x7fff001fed8a = t519;
    *(uint8_t*)0x7fff001fed89 = t520;
    *(uint64_t*)0x7fff001fed88 = v7214;

    // 0x18222f2e0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t521;
    *(uint8_t*)0x7fff001fed96 = t522;
    *(uint8_t*)0x7fff001fed95 = t523;
    *(uint8_t*)0x7fff001fed94 = t524;
    *(uint8_t*)0x7fff001fed93 = t525;
    *(uint8_t*)0x7fff001fed92 = t526;
    *(uint8_t*)0x7fff001fed91 = t527;
    *(uint64_t*)0x7fff001fed90 = v7247;

    // 0x18222f2fb: movzx ecx, cl
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x18222f2fe: and eax, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x18222f31d: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t531;
    *(uint8_t*)0x7fff001fee76 = t532;
    *(uint8_t*)0x7fff001fee75 = t533;
    *(uint8_t*)0x7fff001fee74 = t534;
    *(uint8_t*)0x7fff001fee73 = t535;
    *(uint8_t*)0x7fff001fee72 = t536;
    *(uint8_t*)0x7fff001fee71 = t537;
    *(uint64_t*)0x7fff001fee70 = v7307;

    // 0x18222f360: mov qword ptr [r12 + 0x68], r13
    *(uint8_t*)0x7fff001feeaf = t538;
    *(uint8_t*)0x7fff001feeae = t539;
    *(uint8_t*)0x7fff001feead = t540;
    *(uint8_t*)0x7fff001feeac = t541;
    *(uint8_t*)0x7fff001feeab = t542;
    *(uint8_t*)0x7fff001feeaa = t543;
    *(uint8_t*)0x7fff001feea9 = t544;
    *(uint64_t*)0x7fff001feea8 = v7408;

    // 0x18222f38c: mov qword ptr [r12 + 0x110], rcx
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v7443;

    // 0x18222f3e9: mov qword ptr [r12 + 0x160], r15
    *(uint8_t*)0x7fff001fefa7 = t545;
    *(uint8_t*)0x7fff001fefa6 = t546;
    *(uint8_t*)0x7fff001fefa5 = t547;
    *(uint8_t*)0x7fff001fefa4 = t548;
    *(uint8_t*)0x7fff001fefa3 = t549;
    *(uint8_t*)0x7fff001fefa2 = t550;
    *(uint8_t*)0x7fff001fefa1 = t551;
    *(uint64_t*)0x7fff001fefa0 = v7582;

    // 0x18222f424: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = t552;
    *(uint8_t*)0x7fff001fefae = t553;
    *(uint8_t*)0x7fff001fefad = t554;
    *(uint8_t*)0x7fff001fefac = t555;
    *(uint8_t*)0x7fff001fefab = t556;
    *(uint8_t*)0x7fff001fefaa = t557;
    *(uint8_t*)0x7fff001fefa9 = t558;
    *(uint64_t*)0x7fff001fefa8 = v7673;

    // 0x18222f45a: mov qword ptr [r12 + 0x188], r11
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xa2;
    *(uint8_t*)0x7fff001fefca = 0xe9;
    *(uint8_t*)0x7fff001fefc9 = 0xe6;
    *(uint64_t*)0x7fff001fefc8 = v7755;

    // 0x18222f4c4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t559;
    *(uint8_t*)0x7fff001fefde = t560;
    *(uint8_t*)0x7fff001fefdd = t561;
    *(uint8_t*)0x7fff001fefdc = t562;
    *(uint8_t*)0x7fff001fefdb = t563;
    *(uint8_t*)0x7fff001fefda = t564;
    *(uint8_t*)0x7fff001fefd9 = t565;
    *(uint64_t*)0x7fff001fefd8 = v7862;

    // 0x1822225b8: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x1822225bd;

    // 0x1822225c5: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x1822225ca;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t566;
    *(uint8_t*)0x7fff001feff6 = t567;
    *(uint8_t*)0x7fff001feff5 = t568;
    *(uint8_t*)0x7fff001feff4 = t569;
    *(uint8_t*)0x7fff001feff3 = t570;
    *(uint8_t*)0x7fff001feff2 = t571;
    *(uint8_t*)0x7fff001feff1 = t572;
    *(uint64_t*)0x7fff001feff0 = v8093;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t573;
    *(uint8_t*)0x7fff001fefee = t574;
    *(uint8_t*)0x7fff001fefed = t575;
    *(uint8_t*)0x7fff001fefec = t576;
    *(uint8_t*)0x7fff001fefeb = t577;
    *(uint8_t*)0x7fff001fefea = t578;
    *(uint8_t*)0x7fff001fefe9 = t579;
    *(uint64_t*)0x7fff001fefe8 = v8083;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t580;
    *(uint8_t*)0x7fff001fefe6 = t581;
    *(uint8_t*)0x7fff001fefe5 = t582;
    *(uint8_t*)0x7fff001fefe4 = t583;
    *(uint8_t*)0x7fff001fefe3 = t584;
    *(uint8_t*)0x7fff001fefe2 = t585;
    *(uint8_t*)0x7fff001fefe1 = t586;
    *(uint64_t*)0x7fff001fefe0 = v8049;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v8105;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t587;
```
