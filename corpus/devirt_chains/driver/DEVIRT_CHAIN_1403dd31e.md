# Devirtualized pseudocode — chain driver_1403dd31e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dd31e` |
| seed | `0x18d9375226c16933` |
| insns_emulated | `1107` |
| expected_insns | `957` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 982 |
| raw mem_writes | 1308 |
| stmts after lifting | 2290 |
| constant-only writes before fold | 1369 |
| constant-only writes after fold  | 1369 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 815 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0xba043e2e0f619b90
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3132 * v3145)
    t2 = (v3147 + v2050)
    t3 = (v5007 ^ v5005)
    t4 = (v5009 * v5005)
    t5 = (v5020 >> 0x3c)
    t6 = (v5029 >> 0x20)
    t7 = (v5031 >> (zext<64>(extract<7:0>(v5022)) & 0x3f))
    t8 = (v5047 ^ v5045)
    t9 = (v5049 * v5045)
   t10 = (v5060 >> 0x3c)
   t11 = (v5069 >> 0x20)
   t12 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t13 = (v5038 ^ v5016)
   t14 = (v5085 * v5005)
   t15 = (v5078 ^ v5056)
   t16 = (v5096 * v5045)
   t17 = (v5092 ^ v5103)
   t18 = (v5114 ^ v5107)
   t19 = (v5125 ^ v5123)
   t20 = (v5127 * v5123)
   t21 = (v5138 >> 0x3c)
   t22 = (v5147 >> 0x20)
   t23 = (v5149 >> (zext<64>(extract<7:0>(v5140)) & 0x3f))
   t24 = (v5156 ^ v5134)
   t25 = (v5163 * v5123)
   t26 = (v5170 ^ v5103)
   t27 = (v5181 ^ v5174)
   t28 = (v5183 | v5116)
   t29 = concat(0x0, ((v5231 == 1) ? 0x1 : 0x0))
   t30 = (v5237 ^ v5235)
   t31 = (v5239 * v5235)
   t32 = (v5250 >> 0x3c)
   t33 = (v5259 >> 0x20)
   t34 = (v5261 >> (zext<64>(extract<7:0>(v5252)) & 0x3f))
   t35 = (v5268 ^ v5246)
   t36 = (v5282 * v5235)
   t37 = (v5289 ^ v5103)
   t38 = concat(0x0, ((v5315 == 1) ? 0x1 : 0x0))
   t39 = (v5323 ^ v5321)
   t40 = (v5325 * v5321)
   t41 = (v5336 >> 0x3c)
   t42 = (v5345 >> 0x20)
   t43 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
   t44 = (v5354 ^ v5332)
   t45 = (v5383 * v5321)
   t46 = (v5390 ^ v5103)
   t47 = (v5434 ^ v5430)
   t48 = (v5436 * v5430)
   t49 = (v5447 >> 0x3c)
   t50 = (v5456 >> 0x20)
   t51 = (v5458 >> (zext<64>(extract<7:0>(v5449)) & 0x3f))
   t52 = (v5472 + v5422)
   t53 = (v5465 ^ v5443)
   t54 = (v5482 * v5430)
   t55 = (v5495 ^ v5493)
   t56 = (v5497 * v5493)
   t57 = (v5508 >> 0x3c)
   t58 = (v5517 >> 0x20)
   t59 = (v5519 >> (zext<64>(extract<7:0>(v5510)) & 0x3f))
   t60 = (v5526 ^ v5504)
   t61 = (v5533 * v5493)
   t62 = (v5489 ^ v5540)
   t63 = (v5553 ^ v5551)
   t64 = (v5555 * v5551)
   t65 = (v5566 >> 0x3c)
   t66 = (v5575 >> 0x20)
   t67 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t68 = (v5591 ^ v5544)
   t69 = (v5584 ^ v5562)
   t70 = (v5600 * v5551)
   t71 = (v5607 ^ v5540)
   t72 = (v5618 ^ v5611)
   t73 = (v5620 | v5593)
   t74 = (v5636 ^ v5634)
   t75 = (v5638 * v5634)
   t76 = (v5649 >> 0x3c)
   t77 = (v5658 >> 0x20)
   t78 = (v5660 >> (zext<64>(extract<7:0>(v5651)) & 0x3f))
   t79 = (v5667 ^ v5645)
   t80 = (v5674 * v5634)
   t81 = (v5681 ^ v5540)
   t82 = (v5692 ^ v5685)
   t83 = (v5694 | v5627)
   t84 = concat(0x0, ((v5765 == 1) ? 0x1 : 0x0))
   t85 = (v5432 ^ v5769)
   t86 = (v5771 * v5769)
   t87 = (v5782 >> 0x3c)
   t88 = (v5791 >> 0x20)
   t89 = (v5793 >> (zext<64>(extract<7:0>(v5784)) & 0x3f))
   t90 = (v5800 ^ v5778)
   t91 = (v5814 * v5769)
   t92 = (v5821 ^ v5540)
   t93 = (v5877 + v5869)
   t94 = zext<?>(v5940)
   t95 = zext<?>(v5943)
   t96 = zext<?>(v5951)
   t97 = zext<?>(v5960)
   t98 = zext<?>(v5965)
   t99 = zext<?>(v5973)
  t100 = zext<?>(v5982)
  t101 = zext<?>(v5985)
  t102 = zext<?>(v5994)
  t103 = (v6004 >> 0x17)
  t104 = (v6013 >> 0x16)
  t105 = zext<?>(v6022)
  t106 = concat(0x0, ((v6039 == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, (((~(v6056) & ~(v6060)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v6064)
  t109 = zext<?>(v6075)
  t110 = zext<?>(v6080)
  t111 = zext<?>(v6088)
  t112 = zext<?>(v6097)
  t113 = zext<?>(v6106)
  t114 = (v6098 << 0x17)
  t115 = (v5995 | v6114)
  t116 = (v6128 >> 0x2e)
  t117 = (v4496 >> 0x2d)
  t118 = zext<?>(v6144)
  t119 = concat(0x0, ((v6164 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v6168)
  t121 = concat(0x0, ((v6185 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v6193)
  t123 = concat(0x0, (((~(v6210) & ~(v6214)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6252)
  t125 = zext<?>(v6260)
  t126 = concat(0x0, ((v6281 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v6285)
  t128 = zext<?>(v6293)
  t129 = zext<?>(v6301)
  t130 = zext<?>(v6309)
  t131 = zext<?>(v6318)
  t132 = (v6121 & v6327)
  t133 = zext<?>(v6336)
  t134 = (v6337 << 0x2e)
  t135 = (v6329 | v6345)
  t136 = (v6359 - v6352)
  t137 = -(v6375)
  t138 = (v6441 - v6375)
  t139 = (v6488 + v6480)
  t140 = (v6620 * v3132)
  t141 = (v6689 + v6622)
  t142 = (v6857 & v6855)
  t143 = (v6845 & v6855)
  t144 = (v6834 >> 0x21)
  t145 = zext<?>(v6889)
  t146 = zext<?>(v6905)
  t147 = zext<?>(v6929)
  t148 = (v6930 << 0x21)
  t149 = (v6952 - v6945)
  t150 = (v6962 + v6945)
  t151 = (v7138 * v7140)
  t152 = (v7146 * v7148)
  t153 = (v7172 * v7168)
  t154 = (v7174 + v7142)
  t155 = (v7186 * v7140)
  t156 = (v7168 * v7136)
  t157 = (v7192 + v7188)
  t158 = (v7229 * v3132)
  t159 = (v7240 + v6622)
  t160 = (v7263 - v7164)
  t161 = (v7308 - v7306)
  t162 = (v7318 + v7310)
  t163 = (v7356 - v7334)
  t164 = (v7374 + v7366)
  t165 = (v7835 * v7833)
  t166 = (v7841 >> 0x20)
  t167 = (v7850 >> 0x3c)
  t168 = (v7843 >> (zext<64>(extract<7:0>(v7852)) & 0x3f))
  t169 = (v7859 ^ v7837)
  t170 = (v7866 * v7833)
  t171 = (v7873 ^ v7827)
  t172 = (v7941 * v7877)
  t173 = (v7947 ^ v7943)
  t174 = concat(extract<63:8>(v7967), 0x0)
  t175 = concat(extract<63:8>(v7967), 0x8)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2058)
  t198 = extract<55:48>(v2058)
  t199 = extract<47:40>(v2058)
  t200 = extract<39:32>(v2058)
  t201 = extract<31:24>(v2058)
  t202 = extract<23:16>(v2058)
  t203 = extract<15:8>(v2058)
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2055)
  t226 = extract<55:48>(v2055)
  t227 = extract<47:40>(v2055)
  t228 = extract<39:32>(v2055)
  t229 = extract<31:24>(v2055)
  t230 = extract<23:16>(v2055)
  t231 = extract<15:8>(v2055)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2403)
  t240 = extract<55:48>(v2403)
  t241 = extract<47:40>(v2403)
  t242 = extract<39:32>(v2403)
  t243 = extract<31:24>(v2403)
  t244 = extract<23:16>(v2403)
  t245 = extract<15:8>(v2403)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v3132)
  t261 = extract<55:48>(v3132)
  t262 = extract<47:40>(v3132)
  t263 = extract<39:32>(v3132)
  t264 = extract<31:24>(v3132)
  t265 = extract<23:16>(v3132)
  t266 = extract<15:8>(v3132)
  t267 = extract<63:56>(v3151)
  t268 = extract<55:48>(v3151)
  t269 = extract<47:40>(v3151)
  t270 = extract<39:32>(v3151)
  t271 = extract<31:24>(v3151)
  t272 = extract<23:16>(v3151)
  t273 = extract<15:8>(v3151)
  t274 = extract<63:56>(v4418)
  t275 = extract<55:48>(v4418)
  t276 = extract<47:40>(v4418)
  t277 = extract<39:32>(v4418)
  t278 = extract<31:24>(v4418)
  t279 = extract<23:16>(v4418)
  t280 = extract<15:8>(v4418)
  t281 = extract<63:56>(v4431)
  t282 = extract<55:48>(v4431)
  t283 = extract<47:40>(v4431)
  t284 = extract<39:32>(v4431)
  t285 = extract<31:24>(v4431)
  t286 = extract<23:16>(v4431)
  t287 = extract<15:8>(v4431)
  t288 = extract<63:56>(v4444)
  t289 = extract<55:48>(v4444)
  t290 = extract<47:40>(v4444)
  t291 = extract<39:32>(v4444)
  t292 = extract<31:24>(v4444)
  t293 = extract<23:16>(v4444)
  t294 = extract<15:8>(v4444)
  t295 = extract<63:56>(v4457)
  t296 = extract<55:48>(v4457)
  t297 = extract<47:40>(v4457)
  t298 = extract<39:32>(v4457)
  t299 = extract<31:24>(v4457)
  t300 = extract<23:16>(v4457)
  t301 = extract<15:8>(v4457)
  t302 = extract<63:56>(v4470)
  t303 = extract<55:48>(v4470)
  t304 = extract<47:40>(v4470)
  t305 = extract<39:32>(v4470)
  t306 = extract<31:24>(v4470)
  t307 = extract<23:16>(v4470)
  t308 = extract<15:8>(v4470)
  t309 = extract<63:56>(v4483)
  t310 = extract<55:48>(v4483)
  t311 = extract<47:40>(v4483)
  t312 = extract<39:32>(v4483)
  t313 = extract<31:24>(v4483)
  t314 = extract<23:16>(v4483)
  t315 = extract<15:8>(v4483)
  t316 = extract<63:56>(v4498)
  t317 = extract<55:48>(v4498)
  t318 = extract<47:40>(v4498)
  t319 = extract<39:32>(v4498)
  t320 = extract<31:24>(v4498)
  t321 = extract<23:16>(v4498)
  t322 = extract<15:8>(v4498)
  t323 = (v5293 - v5300)
  t324 = extract<63:56>(v5394)
  t325 = extract<55:48>(v5394)
  t326 = extract<47:40>(v5394)
  t327 = extract<39:32>(v5394)
  t328 = extract<31:24>(v5394)
  t329 = extract<23:16>(v5394)
  t330 = extract<15:8>(v5394)
  t331 = extract<63:56>(v5825)
  t332 = extract<55:48>(v5825)
  t333 = extract<47:40>(v5825)
  t334 = extract<39:32>(v5825)
  t335 = extract<31:24>(v5825)
  t336 = extract<23:16>(v5825)
  t337 = extract<15:8>(v5825)
  t338 = extract<31:0>(v4496)
  t339 = (v5940 & 0x3b5d38)
  t340 = (v5943 + v5943)
  t341 = extract<31:0>((v4496 + v5938))
  t342 = (v5960 & 0x7fffff)
  t343 = -(v5951)
  t344 = extract<31:0>((v4496 + v5974))
  t345 = (v5982 + 0x3b5d38)
  t346 = (v5985 & 0x7fffff)
  t347 = (extract<31:0>(v6015) & 0x2c6d98)
  t348 = (v5965 - 0x3b5d38)
  t349 = (v5994 - v5965)
  t350 = (extract<31:0>(v6006) + extract<31:0>(v6045))
  t351 = extract<31:0>((v6065 + v6073))
  t352 = (v6075 & 0x7fffff)
  t353 = (v6075 - v6022)
  t354 = (v6088 - extract<31:0>(v6062))
  t355 = (0x7fffff & v6097)
  t356 = (extract<31:0>(v6137) & 0x1c4be)
  t357 = (v6064 & 0x7fffff)
  t358 = (extract<31:0>(v6166) & extract<31:0>(v6045))
  t359 = (v6080 - 0x1636cc)
  t360 = (extract<31:0>(v6191) | v6168)
  t361 = (v6106 - v6080)
  t362 = (v6022 | extract<31:0>(v6062))
  t363 = -(v6252)
  t364 = (v6260 & 0x7fffff)
  t365 = (extract<31:0>(v6283) & extract<31:0>(v6062))
  t366 = (v6285 | extract<31:0>(v6233))
  t367 = (v6293 | v6144)
  t368 = (v6193 + extract<31:0>(v6130))
  t369 = (v6309 - v6301)
  t370 = (v6318 + 0x2e25f)
  t371 = extract<63:56>(v6575)
  t372 = extract<55:48>(v6575)
  t373 = extract<47:40>(v6575)
  t374 = extract<39:32>(v6575)
  t375 = extract<31:24>(v6575)
  t376 = extract<23:16>(v6575)
  t377 = extract<15:8>(v6575)
  t378 = extract<63:56>(v6622)
  t379 = extract<55:48>(v6622)
  t380 = extract<47:40>(v6622)
  t381 = extract<39:32>(v6622)
  t382 = extract<31:24>(v6622)
  t383 = extract<23:16>(v6622)
  t384 = extract<15:8>(v6622)
  t385 = extract<63:56>(v6693)
  t386 = extract<55:48>(v6693)
  t387 = extract<47:40>(v6693)
  t388 = extract<39:32>(v6693)
  t389 = extract<31:24>(v6693)
  t390 = extract<23:16>(v6693)
  t391 = extract<15:8>(v6693)
  t392 = extract<63:56>(v6728)
  t393 = extract<55:48>(v6728)
  t394 = extract<47:40>(v6728)
  t395 = extract<39:32>(v6728)
  t396 = extract<31:24>(v6728)
  t397 = extract<23:16>(v6728)
  t398 = extract<15:8>(v6728)
  t399 = extract<31:0>(v6873)
  t400 = (v6866 - v6859)
  t401 = (extract<31:0>(v6873) + zext<?>(v6899))
  t402 = (v6905 - (v6889 + zext<?>(v6923)))
  t403 = extract<63:56>(v6966)
  t404 = extract<55:48>(v6966)
  t405 = extract<47:40>(v6966)
  t406 = extract<39:32>(v6966)
  t407 = extract<31:24>(v6966)
  t408 = extract<23:16>(v6966)
  t409 = extract<15:8>(v6966)
  t410 = extract<63:56>(v7121)
  t411 = extract<55:48>(v7121)
  t412 = extract<47:40>(v7121)
  t413 = extract<39:32>(v7121)
  t414 = extract<31:24>(v7121)
  t415 = extract<23:16>(v7121)
  t416 = extract<15:8>(v7121)
  t417 = extract<63:56>(v7208)
  t418 = extract<55:48>(v7208)
  t419 = extract<47:40>(v7208)
  t420 = extract<39:32>(v7208)
  t421 = extract<31:24>(v7208)
  t422 = extract<23:16>(v7208)
  t423 = extract<15:8>(v7208)
  t424 = extract<63:56>(v7244)
  t425 = extract<55:48>(v7244)
  t426 = extract<47:40>(v7244)
  t427 = extract<39:32>(v7244)
  t428 = extract<31:24>(v7244)
  t429 = extract<23:16>(v7244)
  t430 = extract<15:8>(v7244)
  t431 = extract<63:56>(v7287)
  t432 = extract<55:48>(v7287)
  t433 = extract<47:40>(v7287)
  t434 = extract<39:32>(v7287)
  t435 = extract<31:24>(v7287)
  t436 = extract<23:16>(v7287)
  t437 = extract<15:8>(v7287)
  t438 = extract<63:56>(v7681)
  t439 = extract<55:48>(v7681)
  t440 = extract<47:40>(v7681)
  t441 = extract<39:32>(v7681)
  t442 = extract<31:24>(v7681)
  t443 = extract<23:16>(v7681)
  t444 = extract<15:8>(v7681)
  t445 = extract<63:56>(v7657)
  t446 = extract<55:48>(v7657)
  t447 = extract<47:40>(v7657)
  t448 = extract<39:32>(v7657)
  t449 = extract<31:24>(v7657)
  t450 = extract<23:16>(v7657)
  t451 = extract<15:8>(v7657)
  t452 = extract<63:56>(v7679)
  t453 = extract<55:48>(v7679)
  t454 = extract<47:40>(v7679)
  t455 = extract<39:32>(v7679)
  t456 = extract<31:24>(v7679)
  t457 = extract<23:16>(v7679)
  t458 = extract<15:8>(v7679)
  t459 = extract<63:56>(v7665)
  t460 = extract<55:48>(v7665)
  t461 = extract<47:40>(v7665)
  t462 = extract<39:32>(v7665)
  t463 = extract<31:24>(v7665)
  t464 = extract<23:16>(v7665)
  t465 = extract<15:8>(v7665)
  t466 = extract<63:56>(v7697)
  t467 = extract<55:48>(v7697)
  t468 = extract<47:40>(v7697)
  t469 = extract<39:32>(v7697)
  t470 = extract<31:24>(v7697)
  t471 = extract<23:16>(v7697)
  t472 = extract<15:8>(v7697)
  t473 = extract<63:56>(v7687)
  t474 = extract<55:48>(v7687)
  t475 = extract<47:40>(v7687)
  t476 = extract<39:32>(v7687)
  t477 = extract<31:24>(v7687)
  t478 = extract<23:16>(v7687)
  t479 = extract<15:8>(v7687)
  t480 = extract<63:56>(v7695)
  t481 = extract<55:48>(v7695)
  t482 = extract<47:40>(v7695)
  t483 = extract<39:32>(v7695)
  t484 = extract<31:24>(v7695)
  t485 = extract<23:16>(v7695)
  t486 = extract<15:8>(v7695)
  t487 = (v7967 - 0x40)
  t488 = (v7967 - 0x320)
  t489 = extract<63:56>(v7967)
  t490 = extract<55:48>(v7967)
  t491 = extract<47:40>(v7967)
  t492 = extract<39:32>(v7967)
  t493 = extract<31:24>(v7967)
  t494 = extract<23:16>(v7967)
  t495 = extract<15:8>(v7967)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140eca88b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bb92fd: mov rbp, rsp
    rbp = v2770;

    // 0x142bb9307: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142bb930f: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142bb9317: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142bb9351: mov rbx, rsi
    rbx = v2843;

    // 0x142bb9369: mov r11, rdx
    r11 = v2824;

    // 0x142bb937a: mov rdx, rax
    rdx = v2885;

    // 0x142bb9380: mov rsi, rdx
    rsi = v2889;

    // 0x142bb9393: imul rdi, rcx
    rdi = v2909;

    // 0x142bb93c2: imul rsi, rcx
    rsi = v2978;

    // 0x142bb93ee: mov rdx, r9
    rdx = v2792;

    // 0x142bb941d: add rsi, rcx
    rsi = v3055;

    // 0x142bb9430: mov rdi, rsi
    rdi = v3095;

    // 0x142bb9440: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142bb9456: imul rdx, rsi
    rdx = t1;

    // 0x142bb945a: add rdx, qword ptr [r12 + 0x30]
    rdx = t2;

    // 0x142bb9484: sub rax, rcx
    rax = v3204;

    // 0x142bb949a: add rdi, rcx
    rdi = v3238;

    // 0x142bb94a1: add rdi, rdx
    rdi = v3246;

    // 0x142bb94ab: mov rcx, r12
    rcx = v2673;

    // 0x142bb94e0: mov rcx, qword ptr [rcx + 0xf0]
    rcx = v2406;

    // 0x142bb94ec: mov r13, rcx
    r13 = v3337;

    // 0x142bb94ef: mov r14, rcx
    r14 = v3337;

    // 0x142bb950f: mov r15, r10
    r15 = v3392;

    // 0x142bb9521: add r15, rax
    r15 = v3405;

    // 0x142bb952b: mov r9, rdi
    r9 = v3428;

    // 0x142bb9532: add r9, r15
    r9 = v3420;

    // 0x142bb9570: mov rcx, r9
    rcx = v3441;

    // 0x142bb95e9: mov r14, qword ptr [rbp - 0x70]
    r14 = v3337;

    // 0x142bb95ed: mov rax, r14
    rax = v3735;

    // 0x142bb9605: mov r10, r8
    r10 = v3469;

    // 0x142bb960e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3451;

    // 0x142bb9686: add r12, qword ptr [rbp - 0x48]
    r12 = v3997;

    // 0x142bb96a7: mov r12, qword ptr [rbp - 0x10]
    r12 = v2824;

    // 0x142bb96af: add rax, rcx
    rax = v4033;

    // 0x142bb96c3: mov rdi, r14
    rdi = v3735;

    // 0x142bb96c6: xor rdi, rdx
    rdi = v4066;

    // 0x142bb96cd: mov rcx, rdi
    rcx = v4077;

    // 0x142bb96d4: mov rsi, rdi
    rsi = v4077;

    // 0x142bb96e8: mov r9, r14
    r9 = v3735;

    // 0x142bb96eb: xor r9, r8
    r9 = v4106;

    // 0x142bb96f2: mov rcx, r9
    rcx = v4117;

    // 0x142bb96f9: mov rax, r9
    rax = v4117;

    // 0x142bb972b: mov rdi, r14
    rdi = v3735;

    // 0x142bb972e: xor rdi, rsi
    rdi = v4185;

    // 0x142bb9735: mov rcx, rdi
    rcx = v4196;

    // 0x142bb973c: mov r8, rdi
    r8 = v4196;

    // 0x142bb9767: mov r8, r14
    r8 = v3735;

    // 0x142bb976a: xor r8, rsi
    r8 = v4252;

    // 0x142bb9771: mov rcx, r8
    rcx = v4263;

    // 0x142bb9778: mov r9, r8
    r9 = v4263;

    // 0x142bb97ac: mov r8, r14
    r8 = v3735;

    // 0x142bb97af: xor r8, rdi
    r8 = v4335;

    // 0x142bb97b6: mov rcx, r8
    rcx = v4346;

    // 0x142bb97bd: mov r9, r8
    r9 = v4346;

    // 0x142bb97de: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x142bb97e2: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142bb97e9: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x142bb97f4: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x142bb97fc: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142bb980a: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142bb9818: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x142bb9826: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x142bb9834: mov r14, qword ptr [rax + 0x158]
    r14 = v2059;

    // 0x142bb983b: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142bb9853: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2940;

    // 0x142bb9865: mov rbx, rax
    rbx = v4521;

    // 0x142bb9876: mov rdi, r9
    rdi = v4515;

    // 0x142bb9879: xor rdi, rax
    rdi = v4541;

    // 0x142bb9880: mov rcx, rdi
    rcx = v4552;

    // 0x142bb9887: mov rsi, rdi
    rsi = v4552;

    // 0x142bb989e: mov r11, r9
    r11 = v4515;

    // 0x142bb98a1: xor r11, r8
    r11 = v4588;

    // 0x142bb98a8: mov rcx, r11
    rcx = v4599;

    // 0x142bb98af: mov rdi, r11
    rdi = v4599;

    // 0x142bb98b6: shr rdi, cl
    rdi = v4614;

    // 0x142bb98d1: mov r8, r9
    r8 = v4515;

    // 0x142bb98d4: xor r8, rax
    r8 = v4650;

    // 0x142bb98db: mov rcx, r8
    rcx = v4661;

    // 0x142bb98e2: mov r11, r8
    r11 = v4661;

    // 0x142bb9914: mov r15, qword ptr [rbp - 0x20]
    r15 = v2845;

    // 0x142bb991b: mov r13, qword ptr [rbp - 0x28]
    r13 = v2796;

    // 0x142bb992c: sub rax, rdx
    rax = v4743;

    // 0x142bb994b: mov r8, r9
    r8 = v4515;

    // 0x142bb9952: xor r8, rdi
    r8 = v4779;

    // 0x142bb9959: mov rcx, r8
    rcx = v4801;

    // 0x142bb9960: mov r11, r8
    r11 = v4801;

    // 0x142bb998a: mov r11, rdi
    r11 = v4872;

    // 0x142bb9997: mov r8, r9
    r8 = v4515;

    // 0x142bb999a: xor r8, rdi
    r8 = v4876;

    // 0x142bb99a1: mov rcx, r8
    rcx = v4887;

    // 0x142bb99a8: mov r15, r8
    r15 = v4887;

    // 0x142bb99d0: add rax, rdx
    rax = v4726;

    // 0x142bb99d3: mov rcx, r15
    rcx = v4947;

    // 0x142bb99d6: sub rcx, rax
    rcx = v4973;

    // 0x142bb99ea: add r9, rax
    r9 = v4965;

    // 0x142bb99f7: mov r8, r14
    r8 = v4496;

    // 0x142bb99fa: xor r8, rdi
    r8 = t3;

    // 0x142bb99fd: imul r8, rdi
    r8 = t4;

    // 0x142bb9a01: mov rcx, r8
    rcx = v5016;

    // 0x142bb9a04: shr rcx, 0x3c
    rcx = t5;

    // 0x142bb9a08: mov rdx, r8
    rdx = v5016;

    // 0x142bb9a0b: shr rdx, 0x20
    rdx = t6;

    // 0x142bb9a0f: shr rdx, cl
    rdx = t7;

    // 0x142bb9a1c: mov rbx, r14
    rbx = v4496;

    // 0x142bb9a1f: xor rbx, r11
    rbx = t8;

    // 0x142bb9a22: imul rbx, r11
    rbx = t9;

    // 0x142bb9a26: mov rcx, rbx
    rcx = v5056;

    // 0x142bb9a29: shr rcx, 0x3c
    rcx = t10;

    // 0x142bb9a2d: mov rax, rbx
    rax = v5056;

    // 0x142bb9a30: shr rax, 0x20
    rax = t11;

    // 0x142bb9a34: shr rax, cl
    rax = t12;

    // 0x142bb9a37: xor rdx, r8
    rdx = t13;

    // 0x142bb9a3a: imul rdx, rdi
    rdx = t14;

    // 0x142bb9a3e: xor rax, rbx
    rax = t15;

    // 0x142bb9a41: imul rax, r11
    rax = t16;

    // 0x142bb9a45: xor rdx, rax
    rdx = t17;

    // 0x142bb9a52: xor r8, rdx
    r8 = t18;

    // 0x142bb9a5f: mov rdi, r14
    rdi = v4496;

    // 0x142bb9a62: xor rdi, rdx
    rdi = t19;

    // 0x142bb9a65: imul rdi, rdx
    rdi = t20;

    // 0x142bb9a69: mov rcx, rdi
    rcx = v5134;

    // 0x142bb9a6c: shr rcx, 0x3c
    rcx = t21;

    // 0x142bb9a70: mov r11, rdi
    r11 = v5134;

    // 0x142bb9a73: shr r11, 0x20
    r11 = t22;

    // 0x142bb9a77: shr r11, cl
    r11 = t23;

    // 0x142bb9a7a: xor r11, rdi
    r11 = t24;

    // 0x142bb9a7d: imul r11, rdx
    r11 = t25;

    // 0x142bb9a81: xor r11, rax
    r11 = t26;

    // 0x142bb9a8e: xor rcx, r11
    rcx = t27;

    // 0x142bb9aa1: sub r10, r9
    r10 = v5199;

    // 0x142bb9aaf: or rcx, r8
    rcx = t28;

    // 0x142bb9ab2: sete dl
    rdx = t29;

    // 0x142bb9abf: mov r11, r14
    r11 = v4496;

    // 0x142bb9ac2: xor r11, r8
    r11 = t30;

    // 0x142bb9ac5: imul r11, r8
    r11 = t31;

    // 0x142bb9ac9: mov rcx, r11
    rcx = v5246;

    // 0x142bb9acc: shr rcx, 0x3c
    rcx = t32;

    // 0x142bb9ad0: mov rbx, r11
    rbx = v5246;

    // 0x142bb9ad3: shr rbx, 0x20
    rbx = t33;

    // 0x142bb9ad7: shr rbx, cl
    rbx = t34;

    // 0x142bb9add: xor rbx, r11
    rbx = t35;

    // 0x142bb9ae0: imul rbx, r8
    rbx = t36;

    // 0x142bb9ae4: xor rbx, rax
    rbx = t37;

    // 0x142bb9af7: sete r8b
    r8 = t38;

    // 0x142bb9afb: mov rsi, r8
    rsi = v5317;

    // 0x142bb9b08: mov r11, r14
    r11 = v4496;

    // 0x142bb9b0b: xor r11, r8
    r11 = t39;

    // 0x142bb9b0e: imul r11, r8
    r11 = t40;

    // 0x142bb9b12: mov rcx, r11
    rcx = v5332;

    // 0x142bb9b15: shr rcx, 0x3c
    rcx = t41;

    // 0x142bb9b19: mov rbx, r11
    rbx = v5332;

    // 0x142bb9b1c: shr rbx, 0x20
    rbx = t42;

    // 0x142bb9b20: shr rbx, cl
    rbx = t43;

    // 0x142bb9b28: mov rdx, rsi
    rdx = v5363;

    // 0x142bb9b2f: xor rbx, r11
    rbx = t44;

    // 0x142bb9b32: imul rbx, r8
    rbx = t45;

    // 0x142bb9b36: xor rbx, rax
    rbx = t46;

    // 0x142bb9b40: mov rax, rbx
    rax = v5394;

    // 0x142bb9b43: sub rax, r9
    rax = v5412;

    // 0x142bb9b46: sub rax, r10
    rax = v5414;

    // 0x142bb9b53: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4431;

    // 0x142bb9b57: mov r15, rdi
    r15 = v5432;

    // 0x142bb9b5a: xor r15, r11
    r15 = t47;

    // 0x142bb9b5d: imul r15, r11
    r15 = t48;

    // 0x142bb9b61: mov rcx, r15
    rcx = v5443;

    // 0x142bb9b64: shr rcx, 0x3c
    rcx = t49;

    // 0x142bb9b68: mov r8, r15
    r8 = v5443;

    // 0x142bb9b6b: shr r8, 0x20
    r8 = t50;

    // 0x142bb9b6f: shr r8, cl
    r8 = t51;

    // 0x142bb9b7c: add rsi, rax
    rsi = t52;

    // 0x142bb9b7f: xor r8, r15
    r8 = t53;

    // 0x142bb9b82: imul r8, r11
    r8 = t54;

    // 0x142bb9b90: mov r15, rdi
    r15 = v5432;

    // 0x142bb9b93: xor r15, r11
    r15 = t55;

    // 0x142bb9b96: imul r15, r11
    r15 = t56;

    // 0x142bb9b9a: mov rcx, r15
    rcx = v5504;

    // 0x142bb9b9d: shr rcx, 0x3c
    rcx = t57;

    // 0x142bb9ba1: mov rax, r15
    rax = v5504;

    // 0x142bb9ba4: shr rax, 0x20
    rax = t58;

    // 0x142bb9ba8: shr rax, cl
    rax = t59;

    // 0x142bb9bab: xor rax, r15
    rax = t60;

    // 0x142bb9bae: imul rax, r11
    rax = t61;

    // 0x142bb9bb2: xor r8, rax
    r8 = t62;

    // 0x142bb9bbf: mov r15, rdi
    r15 = v5432;

    // 0x142bb9bc2: xor r15, r11
    r15 = t63;

    // 0x142bb9bc5: imul r15, r11
    r15 = t64;

    // 0x142bb9bc9: mov rcx, r15
    rcx = v5562;

    // 0x142bb9bcc: shr rcx, 0x3c
    rcx = t65;

    // 0x142bb9bd0: mov r12, r15
    r12 = v5562;

    // 0x142bb9bd3: shr r12, 0x20
    r12 = t66;

    // 0x142bb9bd7: shr r12, cl
    r12 = t67;

    // 0x142bb9be4: xor rcx, r8
    rcx = t68;

    // 0x142bb9be7: xor r12, r15
    r12 = t69;

    // 0x142bb9bea: imul r12, r11
    r12 = t70;

    // 0x142bb9bee: xor r12, rax
    r12 = t71;

    // 0x142bb9bfb: xor r8, r12
    r8 = t72;

    // 0x142bb9bfe: or r8, rcx
    r8 = t73;

    // 0x142bb9c0b: mov r15, rdi
    r15 = v5432;

    // 0x142bb9c0e: xor r15, r11
    r15 = t74;

    // 0x142bb9c11: imul r15, r11
    r15 = t75;

    // 0x142bb9c15: mov rcx, r15
    rcx = v5645;

    // 0x142bb9c18: shr rcx, 0x3c
    rcx = t76;

    // 0x142bb9c1c: mov r12, r15
    r12 = v5645;

    // 0x142bb9c1f: shr r12, 0x20
    r12 = t77;

    // 0x142bb9c23: shr r12, cl
    r12 = t78;

    // 0x142bb9c26: xor r12, r15
    r12 = t79;

    // 0x142bb9c29: imul r12, r11
    r12 = t80;

    // 0x142bb9c2d: xor r12, rax
    r12 = t81;

    // 0x142bb9c3a: xor rcx, r12
    rcx = t82;

    // 0x142bb9c41: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3191;

    // 0x142bb9c4f: add rdx, r9
    rdx = v4997;

    // 0x142bb9c5c: sub r15, rdx
    r15 = v5726;

    // 0x142bb9c6e: or rcx, r8
    rcx = t83;

    // 0x142bb9c71: sete r13b
    r13 = t84;

    // 0x142bb9c7f: xor rdi, r11
    rdi = t85;

    // 0x142bb9c82: imul rdi, r11
    rdi = t86;

    // 0x142bb9c86: mov rcx, rdi
    rcx = v5778;

    // 0x142bb9c89: shr rcx, 0x3c
    rcx = t87;

    // 0x142bb9c8d: mov r8, rdi
    r8 = v5778;

    // 0x142bb9c90: shr r8, 0x20
    r8 = t88;

    // 0x142bb9c94: shr r8, cl
    r8 = t89;

    // 0x142bb9c9a: xor r8, rdi
    r8 = t90;

    // 0x142bb9c9d: imul r8, r11
    r8 = t91;

    // 0x142bb9ca1: xor r8, rax
    r8 = t92;

    // 0x142bb9ca8: mov rax, r8
    rax = v5825;

    // 0x142bb9cab: sub rax, r9
    rax = v5843;

    // 0x142bb9cae: sub rax, r10
    rax = v5845;

    // 0x142bb9cb1: sub rax, rsi
    rax = v5853;

    // 0x142bb9cb4: sub rax, r15
    rax = v5861;

    // 0x142bb9cc1: add rcx, rax
    rcx = t93;

    // 0x142bb9cc4: add rdx, qword ptr [rbp - 0x48]
    rdx = v4405;

    // 0x142bb9cc8: add rdx, r15
    rdx = v5887;

    // 0x142bb9cdc: add rdx, rcx
    rdx = v5909;

    // 0x142bb9cdf: mov r9, rdx
    r9 = v5917;

    // 0x142bb9cef: mov eax, r14d
    rax = t94;

    // 0x142bb9cf2: and eax, r11d
    rax = t95;

    // 0x142bb9cf5: add eax, eax
    rax = t96;

    // 0x142bb9cf7: lea esi, [r14 + r11]
    rsi = t97;

    // 0x142bb9d00: and esi, ecx
    rsi = t98;

    // 0x142bb9d02: neg eax
    rax = t99;

    // 0x142bb9d04: lea edx, [r14 + rax]
    rdx = t100;

    // 0x142bb9d08: add edx, 0x3b5d38
    rdx = t101;

    // 0x142bb9d0e: and edx, ecx
    rdx = t102;

    // 0x142bb9d16: mov rdi, r14
    rdi = v4496;

    // 0x142bb9d19: shr rdi, 0x17
    rdi = t103;

    // 0x142bb9d1d: mov rcx, r14
    rcx = v4496;

    // 0x142bb9d20: shr rcx, 0x16
    rcx = t104;

    // 0x142bb9d24: and ecx, 0x2c6d98
    rcx = t105;

    // 0x142bb9d30: setb r15b
    r15 = t106;

    // 0x142bb9d38: seta bl
    rbx = t107;

    // 0x142bb9d3b: add edi, r15d
    rdi = t108;

    // 0x142bb9d44: lea esi, [rdi + r11]
    rsi = t109;

    // 0x142bb9d48: mov r12d, esi
    r12 = t109;

    // 0x142bb9d4b: and r12d, r8d
    r12 = t110;

    // 0x142bb9d4e: sub esi, ecx
    rsi = t111;

    // 0x142bb9d50: sub esi, ebx
    rsi = t112;

    // 0x142bb9d52: and r8d, esi
    r8 = t113;

    // 0x142bb9d55: shl rsi, 0x17
    rsi = t114;

    // 0x142bb9d59: or rdx, rsi
    rdx = t115;

    // 0x142bb9d5c: mov rsi, r14
    rsi = v4496;

    // 0x142bb9d5f: shr rsi, 0x2e
    rsi = t116;

    // 0x142bb9d63: shr r14, 0x2d
    r14 = t117;

    // 0x142bb9d67: and r14d, 0x1c4be
    r14 = t118;

    // 0x142bb9d76: sete al
    rax = t119;

    // 0x142bb9d79: and eax, r15d
    rax = t120;

    // 0x142bb9d81: setb dil
    rdi = t121;

    // 0x142bb9d85: or edi, eax
    rdi = t122;

    // 0x142bb9d96: mov r15, qword ptr [rbp - 0x58]
    r15 = v2998;

    // 0x142bb9da2: seta al
    rax = t123;

    // 0x142bb9daf: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3258;

    // 0x142bb9db6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4047;

    // 0x142bb9dc1: or ecx, ebx
    rcx = t124;

    // 0x142bb9dc3: neg ecx
    rcx = t125;

    // 0x142bb9dce: sete r11b
    r11 = t126;

    // 0x142bb9dd2: and r11d, ebx
    r11 = t127;

    // 0x142bb9dd5: or r11d, eax
    r11 = t128;

    // 0x142bb9dd8: or r11d, r14d
    r11 = t129;

    // 0x142bb9ddb: add edi, esi
    rdi = t130;

    // 0x142bb9ddd: sub edi, r11d
    rdi = t131;

    // 0x142bb9dea: and rdx, rax
    rdx = t132;

    // 0x142bb9ded: add edi, 0x2e25f
    rdi = t133;

    // 0x142bb9df3: shl rdi, 0x2e
    rdi = t134;

    // 0x142bb9df7: or rdx, rdi
    rdx = t135;

    // 0x142bb9dfa: mov r14, qword ptr [rbp - 0x98]
    r14 = v4418;

    // 0x142bb9e01: sub r14, rdx
    r14 = t136;

    // 0x142bb9e04: mov rax, r14
    rax = v6361;

    // 0x142bb9e0c: add rdx, rax
    rdx = v6352;

    // 0x142bb9e0f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2796;

    // 0x142bb9e1b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4515;

    // 0x142bb9e22: sub rsi, rdx
    rsi = t137;

    // 0x142bb9e2a: add rax, rsi
    rax = v6419;

    // 0x142bb9e2d: sub r14, rax
    r14 = v6361;

    // 0x142bb9e3d: sub rax, rdx
    rax = t138;

    // 0x142bb9e40: add rdx, rsi
    rdx = v6375;

    // 0x142bb9e43: sub rax, rsi
    rax = v6448;

    // 0x142bb9e46: mov rcx, r14
    rcx = v6431;

    // 0x142bb9e49: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4918;

    // 0x142bb9e54: sub rax, rcx
    rax = v6464;

    // 0x142bb9e61: add rsi, rax
    rsi = t139;

    // 0x142bb9e64: add rdx, rcx
    rdx = v6456;

    // 0x142bb9e67: sub r14, rcx
    r14 = v6431;

    // 0x142bb9e6a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5363;

    // 0x142bb9e6e: mov rcx, r15
    rcx = v6514;

    // 0x142bb9e71: mov rax, qword ptr [rbp - 0x20]
    rax = v5209;

    // 0x142bb9e75: or rcx, rax
    rcx = v6518;

    // 0x142bb9e7c: add rdx, rsi
    rdx = v6498;

    // 0x142bb9e7f: sub r14, rsi
    r14 = v6506;

    // 0x142bb9e82: mov r11, r13
    r11 = v5807;

    // 0x142bb9e8c: mov r10, r13
    r10 = v5807;

    // 0x142bb9e8f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5736;

    // 0x142bb9e93: or r10, rbx
    r10 = v6562;

    // 0x142bb9e9a: add r14, rdx
    r14 = v6531;

    // 0x142bb9e9d: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x142bb9ea9: mov rdx, rdi
    rdx = v6383;

    // 0x142bb9eb1: mov rsi, rdx
    rsi = v6611;

    // 0x142bb9ebe: imul rdx, qword ptr [rbp - 0x78]
    rdx = t140;

    // 0x142bb9ecf: mov rdi, r14
    rdi = v6639;

    // 0x142bb9ed2: or rdi, rax
    rdi = v6646;

    // 0x142bb9ed5: mov rsi, rdi
    rsi = v6648;

    // 0x142bb9ed8: or rsi, rbx
    rsi = v6655;

    // 0x142bb9edb: or rsi, r11
    rsi = v6657;

    // 0x142bb9ede: mov rax, r15
    rax = v6514;

    // 0x142bb9ee1: or rsi, r15
    rsi = v6664;

    // 0x142bb9ee4: or rsi, r8
    rsi = v6673;

    // 0x142bb9ee7: mov r9, qword ptr [rbp - 0x100]
    r9 = v3151;

    // 0x142bb9eee: imul r9, rsi
    r9 = v6687;

    // 0x142bb9ef2: add r9, rdx
    r9 = t141;

    // 0x142bb9f03: imul r9, rsi
    r9 = v6712;

    // 0x142bb9f14: imul r11, qword ptr [rbp - 0xb8]
    r11 = v4444;

    // 0x142bb9f32: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2792;

    // 0x142bb9f3d: or rdi, rax
    rdi = v6648;

    // 0x142bb9f40: or rdi, r8
    rdi = v6753;

    // 0x142bb9f43: mov r11, rdi
    r11 = v6760;

    // 0x142bb9f46: imul r11, r15
    r11 = v6747;

    // 0x142bb9f70: mov rdx, r10
    rdx = v6564;

    // 0x142bb9f77: add r11, rbx
    r11 = v6779;

    // 0x142bb9f81: mov r10, qword ptr [rbp - 0x30]
    r10 = v4515;

    // 0x142bb9f85: mov r9, r10
    r9 = v6830;

    // 0x142bb9f88: mov rax, qword ptr [rbp - 0x18]
    rax = v4431;

    // 0x142bb9f8c: or r9, rax
    r9 = v6834;

    // 0x142bb9f8f: lea r11, [r10 + rax]
    r11 = v6834;

    // 0x142bb9f93: mov rbx, r11
    rbx = v6843;

    // 0x142bb9fa3: mov r15, rax
    r15 = v6834;

    // 0x142bb9fa6: and r15, r9
    r15 = t142;

    // 0x142bb9fa9: and rbx, r9
    rbx = t143;

    // 0x142bb9fac: shr rax, 0x21
    rax = t144;

    // 0x142bb9fb7: or r12d, eax
    r12 = t145;

    // 0x142bb9fbd: adc r10d, eax
    r10 = t146;

    // 0x142bb9fc6: sbb r10d, r12d
    r10 = t147;

    // 0x142bb9fc9: shl r10, 0x21
    r10 = t148;

    // 0x142bb9fcd: or r10, r11
    r10 = v6938;

    // 0x142bb9fd0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4457;

    // 0x142bb9fd7: sub r9, r10
    r9 = t149;

    // 0x142bb9fda: imul r9, rsi
    r9 = v6954;

    // 0x142bb9fde: add r9, r10
    r9 = t150;

    // 0x142bb9ff6: mov r15, qword ptr [rbp - 0x70]
    r15 = v3337;

    // 0x142bb9ffe: or r14, r8
    r14 = v6639;

    // 0x142bba00f: mov r9, r14
    r9 = v7002;

    // 0x142bba016: add r9, r11
    r9 = v6991;

    // 0x142bba021: mov r11, r15
    r11 = v6989;

    // 0x142bba028: add r10, qword ptr [rbp - 0xf0]
    r10 = v3979;

    // 0x142bba02f: add r10, r14
    r10 = v7034;

    // 0x142bba03a: add r11, r14
    r11 = v7022;

    // 0x142bba03d: add r9, r10
    r9 = v7050;

    // 0x142bba040: sub r11, r10
    r11 = v7058;

    // 0x142bba047: add r11, r9
    r11 = v7066;

    // 0x142bba05b: imul rax, rsi
    rax = v7105;

    // 0x142bba06c: imul r9, qword ptr [rbp - 0xd0]
    r9 = v4470;

    // 0x142bba089: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4483;

    // 0x142bba090: imul r9, r14
    r9 = t151;

    // 0x142bba09e: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4498;

    // 0x142bba0a5: imul r10, r11
    r10 = t152;

    // 0x142bba0a9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6220;

    // 0x142bba0ad: sub r11, rcx
    r11 = v7148;

    // 0x142bba0b0: imul r11, rdi
    r11 = v7156;

    // 0x142bba0b4: imul rdi, r14
    rdi = v7140;

    // 0x142bba0c2: imul rbx, rdi
    rbx = t153;

    // 0x142bba0c6: add rbx, r9
    rbx = t154;

    // 0x142bba0d3: imul r9, r14
    r9 = t155;

    // 0x142bba0d7: imul rdi, rax
    rdi = t156;

    // 0x142bba0db: add rdi, r9
    rdi = t157;

    // 0x142bba0e2: add rdi, rbx
    rdi = v7178;

    // 0x142bba0f9: imul rax, qword ptr [rbp - 0x78]
    rax = t158;

    // 0x142bba0fe: imul rax, rsi
    rax = v7236;

    // 0x142bba102: add rax, qword ptr [rbp - 0x28]
    rax = t159;

    // 0x142bba10d: sub r10, rcx
    r10 = v7150;

    // 0x142bba110: lea rax, [r11 + rcx]
    rax = v7164;

    // 0x142bba114: sub r10, r11
    r10 = t160;

    // 0x142bba11b: mov r11, rdx
    r11 = v6805;

    // 0x142bba11e: add r10, rax
    r10 = v7271;

    // 0x142bba128: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4947;

    // 0x142bba12f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5394;

    // 0x142bba136: sub rdx, rcx
    rdx = t161;

    // 0x142bba143: add rax, rdx
    rax = t162;

    // 0x142bba146: mov r10, qword ptr [rbp - 0x10]
    r10 = v5363;

    // 0x142bba14e: add rax, rcx
    rax = v7306;

    // 0x142bba163: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5825;

    // 0x142bba167: sub rcx, rax
    rcx = t163;

    // 0x142bba16a: sub rcx, rdx
    rcx = v7358;

    // 0x142bba177: add rsi, rcx
    rsi = t164;

    // 0x142bba186: add rax, rdx
    rax = v7388;

    // 0x142bba196: add rdx, rsi
    rdx = v7406;

    // 0x142bba1aa: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4521;

    // 0x142bba1ca: add rdx, rsi
    rdx = v7447;

    // 0x142bba1d2: sub rsi, rdx
    rsi = v7443;

    // 0x142bba1df: lea rdi, [rsi + rcx]
    rdi = v7469;

    // 0x142bba1ee: sub rsi, rdi
    rsi = v7461;

    // 0x142bba1fb: add r8, rsi
    r8 = v7493;

    // 0x142bba203: sub rsi, r8
    rsi = v7485;

    // 0x142bba210: add r9, rsi
    r9 = v7515;

    // 0x142bba217: sub rsi, r9
    rsi = v7507;

    // 0x142bba224: add r10, rsi
    r10 = v7537;

    // 0x142bba22b: add rax, qword ptr [rbp - 0x80]
    rax = v2794;

    // 0x142bba22f: add rax, rdx
    rax = v7551;

    // 0x142bba232: add rax, rdi
    rax = v7559;

    // 0x142bba235: add rax, r8
    rax = v7567;

    // 0x142bba238: add rax, r9
    rax = v7575;

    // 0x142bba23b: add rax, r10
    rax = v7583;

    // 0x142bba252: mov r12, r13
    r12 = v6583;

    // 0x142bba25c: pop rbp
    rbp = v2057;

    // 0x14045c632: mov rsp, r12
    rsp = v7617;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6575;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6693;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6728;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6966;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7086;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7121;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7208;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7244;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7287;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fce5: mov rax, rcx
    rax = v7645;

    // 0x14000fce8: movabs r12, 0xba043e2e0f619b90
    r12 = 0xba043e2e0f619b90;

    // 0x14000fd06: mov r8, rcx
    r8 = v7645;

    // 0x14000fd09: imul r8, rdx
    r8 = t165;

    // 0x14000fd0d: mov r15, r8
    r15 = v7837;

    // 0x14000fd10: shr r15, 0x20
    r15 = t166;

    // 0x14000fd14: mov rcx, r8
    rcx = v7837;

    // 0x14000fd17: shr rcx, 0x3c
    rcx = t167;

    // 0x14000fd1b: shr r15, cl
    r15 = t168;

    // 0x14000fd1e: xor r15, r8
    r15 = t169;

    // 0x14000fd21: imul r15, rdx
    r15 = t170;

    // 0x14000fd25: xor r15, rax
    r15 = t171;

    // 0x14000fd2d: xor r14d, r14d
    r14 = 0x0;

    // 0x14000fd34: xchg rbx, r8
    rbx = v7837;
    r8 = v7831;

    // 0x14000fd39: xchg rbx, r8
    rbx = v7910;
    r8 = v7913;

    // 0x14000fd53: imul rax, r15
    rax = t172;

    // 0x14000fd61: xor rsi, rax
    rsi = t173;

    // 0x14000fd64: lea rdi, [rsp + 0x7b]
    rdi = 0x7fff001fefab;

    // 0x14000fd69: mov rcx, rdi
    rcx = v7956;

    // 0x14000fd6e: mov r8, rsi
    r8 = v7949;

    // 0x14027c200: mov rax, rcx
    rax = v7958;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001feea0;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t174;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t175;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee77 = t183;
    *(uint8_t*)0x7fff001fee76 = t184;
    *(uint8_t*)0x7fff001fee75 = t185;
    *(uint8_t*)0x7fff001fee74 = t186;
    *(uint8_t*)0x7fff001fee73 = t187;
    *(uint8_t*)0x7fff001fee72 = t188;
    *(uint8_t*)0x7fff001fee71 = t189;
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
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t197;
    *(uint8_t*)0x7fff001feece = t198;
    *(uint8_t*)0x7fff001feecd = t199;
    *(uint8_t*)0x7fff001feecc = t200;
    *(uint8_t*)0x7fff001feecb = t201;
    *(uint8_t*)0x7fff001feeca = t202;
    *(uint8_t*)0x7fff001feec9 = t203;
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
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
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
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t211;
    *(uint8_t*)0x7fff001fef2e = t212;
    *(uint8_t*)0x7fff001fef2d = t213;
    *(uint8_t*)0x7fff001fef2c = t214;
    *(uint8_t*)0x7fff001fef2b = t215;
    *(uint8_t*)0x7fff001fef2a = t216;
    *(uint8_t*)0x7fff001fef29 = t217;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t218;
    *(uint8_t*)0x7fff001fef3e = t219;
    *(uint8_t*)0x7fff001fef3d = t220;
    *(uint8_t*)0x7fff001fef3c = t221;
    *(uint8_t*)0x7fff001fef3b = t222;
    *(uint8_t*)0x7fff001fef3a = t223;
    *(uint8_t*)0x7fff001fef39 = t224;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t225;
    *(uint8_t*)0x7fff001fef46 = t226;
    *(uint8_t*)0x7fff001fef45 = t227;
    *(uint8_t*)0x7fff001fef44 = t228;
    *(uint8_t*)0x7fff001fef43 = t229;
    *(uint8_t*)0x7fff001fef42 = t230;
    *(uint8_t*)0x7fff001fef41 = t231;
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
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t239;
    *(uint8_t*)0x7fff001fef96 = t240;
    *(uint8_t*)0x7fff001fef95 = t241;
    *(uint8_t*)0x7fff001fef94 = t242;
    *(uint8_t*)0x7fff001fef93 = t243;
    *(uint8_t*)0x7fff001fef92 = t244;
    *(uint8_t*)0x7fff001fef91 = t245;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t246;
    *(uint8_t*)0x7fff001fef9e = t247;
    *(uint8_t*)0x7fff001fef9d = t248;
    *(uint8_t*)0x7fff001fef9c = t249;
    *(uint8_t*)0x7fff001fef9b = t250;
    *(uint8_t*)0x7fff001fef9a = t251;
    *(uint8_t*)0x7fff001fef99 = t252;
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
    *(uint8_t*)0x7fff001fefb7 = t253;
    *(uint8_t*)0x7fff001fefb6 = t254;
    *(uint8_t*)0x7fff001fefb5 = t255;
    *(uint8_t*)0x7fff001fefb4 = t256;
    *(uint8_t*)0x7fff001fefb3 = t257;
    *(uint8_t*)0x7fff001fefb2 = t258;
    *(uint8_t*)0x7fff001fefb1 = t259;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403dd335: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140eca89c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140eca8ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bb92fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bb9338: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb6466fe24a3b55fc;

    // 0x142bb934a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf6a5919594a81cbc;

    // 0x142bb935e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf6a5919594a81cbb;

    // 0x142bb9364: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142bb936c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2824;

    // 0x142bb939a: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x142bb93a1: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2940;

    // 0x142bb93cc: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2998;

    // 0x142bb93e7: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x142bb9415: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2845;

    // 0x142bb9448: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t260;
    *(uint8_t*)0x7fff001fedbe = t261;
    *(uint8_t*)0x7fff001fedbd = t262;
    *(uint8_t*)0x7fff001fedbc = t263;
    *(uint8_t*)0x7fff001fedbb = t264;
    *(uint8_t*)0x7fff001fedba = t265;
    *(uint8_t*)0x7fff001fedb9 = t266;
    *(uint64_t*)0x7fff001fedb8 = v3132;

    // 0x142bb945f: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t267;
    *(uint8_t*)0x7fff001fed36 = t268;
    *(uint8_t*)0x7fff001fed35 = t269;
    *(uint8_t*)0x7fff001fed34 = t270;
    *(uint8_t*)0x7fff001fed33 = t271;
    *(uint8_t*)0x7fff001fed32 = t272;
    *(uint8_t*)0x7fff001fed31 = t273;
    *(uint64_t*)0x7fff001fed30 = v3151;

    // 0x142bb9476: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x530d23075542714c;

    // 0x142bb947d: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3191;

    // 0x142bb94a4: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x99;
    *(uint8_t*)0x7fff001fed4e = 0x95;
    *(uint8_t*)0x7fff001fed4d = 0xbc;
    *(uint8_t*)0x7fff001fed4c = 0x2e;
    *(uint8_t*)0x7fff001fed4b = 0x1d;
    *(uint8_t*)0x7fff001fed4a = 0x2c;
    *(uint8_t*)0x7fff001fed49 = 0xaf;
    *(uint64_t*)0x7fff001fed48 = v3258;

    // 0x142bb94ae: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x142bb94bc: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x142bb94f2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3337;

    // 0x142bb9504: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3377;

    // 0x142bb951d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3405;

    // 0x142bb9542: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3451;

    // 0x142bb9584: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb958d: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb95b7: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x51367d;

    // 0x142bb95c1: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb95c8: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb9612: cmp qword ptr [rbp - 0x38], rcx
    *(bytes<0>*)<sym> = v3405;

    // 0x142bb9619: cmp r8, rcx
    *(bytes<0>*)<sym> = v3469;

    // 0x142bb963c: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb964b: cmp dword ptr [rbp - 0x18], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb967b: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0xaf;
    *(uint8_t*)0x7fff001fed46 = 0x80;
    *(uint8_t*)0x7fff001fed45 = 0x68;
    *(uint8_t*)0x7fff001fed44 = 0x9b;
    *(uint8_t*)0x7fff001fed43 = 0x3e;
    *(uint8_t*)0x7fff001fed42 = 0xaf;
    *(uint8_t*)0x7fff001fed41 = 0xcd;
    *(uint64_t*)0x7fff001fed40 = v3979;

    // 0x142bb96b2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0xfc;
    *(uint64_t*)0x7fff001fed80 = v4047;

    // 0x142bb97db: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf45f1440ec401ebb;

    // 0x142bb97e5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xa3;
    *(uint8_t*)0x7fff001fedee = 0x9e;
    *(uint8_t*)0x7fff001feded = 0x7a;
    *(uint8_t*)0x7fff001fedec = 0xd7;
    *(uint8_t*)0x7fff001fedeb = 0xb1;
    *(uint8_t*)0x7fff001fedea = 0x4e;
    *(uint8_t*)0x7fff001fede9 = 0xf;
    *(uint64_t*)0x7fff001fede8 = v4405;

    // 0x142bb97ed: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t274;
    *(uint8_t*)0x7fff001fed9e = t275;
    *(uint8_t*)0x7fff001fed9d = t276;
    *(uint8_t*)0x7fff001fed9c = t277;
    *(uint8_t*)0x7fff001fed9b = t278;
    *(uint8_t*)0x7fff001fed9a = t279;
    *(uint8_t*)0x7fff001fed99 = t280;
    *(uint64_t*)0x7fff001fed98 = v4418;

    // 0x142bb97f8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t281;
    *(uint8_t*)0x7fff001fee1e = t282;
    *(uint8_t*)0x7fff001fee1d = t283;
    *(uint8_t*)0x7fff001fee1c = t284;
    *(uint8_t*)0x7fff001fee1b = t285;
    *(uint8_t*)0x7fff001fee1a = t286;
    *(uint8_t*)0x7fff001fee19 = t287;
    *(uint64_t*)0x7fff001fee18 = v4431;

    // 0x142bb9803: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t288;
    *(uint8_t*)0x7fff001fed7e = t289;
    *(uint8_t*)0x7fff001fed7d = t290;
    *(uint8_t*)0x7fff001fed7c = t291;
    *(uint8_t*)0x7fff001fed7b = t292;
    *(uint8_t*)0x7fff001fed7a = t293;
    *(uint8_t*)0x7fff001fed79 = t294;
    *(uint64_t*)0x7fff001fed78 = v4444;

    // 0x142bb9811: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t295;
    *(uint8_t*)0x7fff001fed6e = t296;
    *(uint8_t*)0x7fff001fed6d = t297;
    *(uint8_t*)0x7fff001fed6c = t298;
    *(uint8_t*)0x7fff001fed6b = t299;
    *(uint8_t*)0x7fff001fed6a = t300;
    *(uint8_t*)0x7fff001fed69 = t301;
    *(uint64_t*)0x7fff001fed68 = v4457;

    // 0x142bb981f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t302;
    *(uint8_t*)0x7fff001fed66 = t303;
    *(uint8_t*)0x7fff001fed65 = t304;
    *(uint8_t*)0x7fff001fed64 = t305;
    *(uint8_t*)0x7fff001fed63 = t306;
    *(uint8_t*)0x7fff001fed62 = t307;
    *(uint8_t*)0x7fff001fed61 = t308;
    *(uint64_t*)0x7fff001fed60 = v4470;

    // 0x142bb982d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t309;
    *(uint8_t*)0x7fff001fed5e = t310;
    *(uint8_t*)0x7fff001fed5d = t311;
    *(uint8_t*)0x7fff001fed5c = t312;
    *(uint8_t*)0x7fff001fed5b = t313;
    *(uint8_t*)0x7fff001fed5a = t314;
    *(uint8_t*)0x7fff001fed59 = t315;
    *(uint64_t*)0x7fff001fed58 = v4483;

    // 0x142bb9842: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t316;
    *(uint8_t*)0x7fff001fed56 = t317;
    *(uint8_t*)0x7fff001fed55 = t318;
    *(uint8_t*)0x7fff001fed54 = t319;
    *(uint8_t*)0x7fff001fed53 = t320;
    *(uint8_t*)0x7fff001fed52 = t321;
    *(uint8_t*)0x7fff001fed51 = t322;
    *(uint64_t*)0x7fff001fed50 = v4498;

    // 0x142bb9868: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4521;

    // 0x142bb9933: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4753;

    // 0x142bb994e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4515;

    // 0x142bb9983: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x34aa0bfe3d9e0bf0;

    // 0x142bb99b8: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4918;

    // 0x142bb99c9: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xab;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0xfd;
    *(uint8_t*)0x7fff001fed73 = 0x1c;
    *(uint8_t*)0x7fff001fed72 = 0xa4;
    *(uint8_t*)0x7fff001fed71 = 0xd7;
    *(uint64_t*)0x7fff001fed70 = v4947;

    // 0x142bb9aa7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5209;

    // 0x142bb9af4: cmp rbx, rcx
    *(bytes<0>*)<sym> = t323;

    // 0x142bb9b2b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5363;

    // 0x142bb9b39: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t324;
    *(uint8_t*)0x7fff001fed8e = t325;
    *(uint8_t*)0x7fff001fed8d = t326;
    *(uint8_t*)0x7fff001fed8c = t327;
    *(uint8_t*)0x7fff001fed8b = t328;
    *(uint8_t*)0x7fff001fed8a = t329;
    *(uint8_t*)0x7fff001fed89 = t330;
    *(uint64_t*)0x7fff001fed88 = v5394;

    // 0x142bb9c63: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5736;

    // 0x142bb9ca4: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t331;
    *(uint8_t*)0x7fff001fede6 = t332;
    *(uint8_t*)0x7fff001fede5 = t333;
    *(uint8_t*)0x7fff001fede4 = t334;
    *(uint8_t*)0x7fff001fede3 = t335;
    *(uint8_t*)0x7fff001fede2 = t336;
    *(uint8_t*)0x7fff001fede1 = t337;
    *(uint64_t*)0x7fff001fede0 = v5825;

    // 0x142bb9ce2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x2c;
    *(uint8_t*)0x7fff001feda6 = 0xb8;
    *(uint8_t*)0x7fff001feda5 = 0x52;
    *(uint8_t*)0x7fff001feda4 = 0x1f;
    *(uint8_t*)0x7fff001feda3 = 0x4f;
    *(uint8_t*)0x7fff001feda2 = 0x6a;
    *(uint8_t*)0x7fff001feda1 = 0x9e;
    *(uint64_t*)0x7fff001feda0 = v5917;

    // 0x142bb9cef: mov eax, r14d
    *(bytes<0>*)<sym> = t338;

    // 0x142bb9cf2: and eax, r11d
    *(bytes<0>*)<sym> = t339;

    // 0x142bb9cf5: add eax, eax
    *(bytes<0>*)<sym> = t340;

    // 0x142bb9cf7: lea esi, [r14 + r11]
    *(bytes<0>*)<sym> = t341;

    // 0x142bb9d00: and esi, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x142bb9d02: neg eax
    *(bytes<0>*)<sym> = t343;

    // 0x142bb9d04: lea edx, [r14 + rax]
    *(bytes<0>*)<sym> = t344;

    // 0x142bb9d08: add edx, 0x3b5d38
    *(bytes<0>*)<sym> = t345;

    // 0x142bb9d0e: and edx, ecx
    *(bytes<0>*)<sym> = t346;

    // 0x142bb9d24: and ecx, 0x2c6d98
    *(bytes<0>*)<sym> = t347;

    // 0x142bb9d2d: cmp esi, r11d
    *(bytes<0>*)<sym> = t348;

    // 0x142bb9d36: cmp edx, esi
    *(bytes<0>*)<sym> = t349;

    // 0x142bb9d3b: add edi, r15d
    *(bytes<0>*)<sym> = t350;

    // 0x142bb9d44: lea esi, [rdi + r11]
    *(bytes<0>*)<sym> = t351;

    // 0x142bb9d4b: and r12d, r8d
    *(bytes<0>*)<sym> = t352;

    // 0x142bb9d4e: sub esi, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x142bb9d50: sub esi, ebx
    *(bytes<0>*)<sym> = t354;

    // 0x142bb9d52: and r8d, esi
    *(bytes<0>*)<sym> = t355;

    // 0x142bb9d67: and r14d, 0x1c4be
    *(bytes<0>*)<sym> = t356;

    // 0x142bb9d70: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t357;

    // 0x142bb9d79: and eax, r15d
    *(bytes<0>*)<sym> = t358;

    // 0x142bb9d7e: cmp r12d, r11d
    *(bytes<0>*)<sym> = t359;

    // 0x142bb9d85: or edi, eax
    *(bytes<0>*)<sym> = t360;

    // 0x142bb9d89: cmp r8d, r12d
    *(bytes<0>*)<sym> = t361;

    // 0x142bb9d9e: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6220;

    // 0x142bb9dbd: mov qword ptr [r11 + r15], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v6239;

    // 0x142bb9dc1: or ecx, ebx
    *(bytes<0>*)<sym> = t362;

    // 0x142bb9dc3: neg ecx
    *(bytes<0>*)<sym> = t363;

    // 0x142bb9dc8: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t364;

    // 0x142bb9dd2: and r11d, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x142bb9dd5: or r11d, eax
    *(bytes<0>*)<sym> = t366;

    // 0x142bb9dd8: or r11d, r14d
    *(bytes<0>*)<sym> = t367;

    // 0x142bb9ddb: add edi, esi
    *(bytes<0>*)<sym> = t368;

    // 0x142bb9ddd: sub edi, r11d
    *(bytes<0>*)<sym> = t369;

    // 0x142bb9ded: add edi, 0x2e25f
    *(bytes<0>*)<sym> = t370;

    // 0x142bb9e85: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5807;

    // 0x142bb9ea1: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = 0x2c;
    *(uint8_t*)0x7fff001fee46 = 0xb8;
    *(uint8_t*)0x7fff001fee45 = 0x52;
    *(uint8_t*)0x7fff001fee44 = 0x1f;
    *(uint8_t*)0x7fff001fee43 = 0x4f;
    *(uint8_t*)0x7fff001fee42 = 0x6a;
    *(uint8_t*)0x7fff001fee41 = 0x9e;
    *(uint64_t*)0x7fff001fee40 = v5925;

    // 0x142bb9ea5: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t371;
    *(uint8_t*)0x7fff001fee4e = t372;
    *(uint8_t*)0x7fff001fee4d = t373;
    *(uint8_t*)0x7fff001fee4c = t374;
    *(uint8_t*)0x7fff001fee4b = t375;
    *(uint8_t*)0x7fff001fee4a = t376;
    *(uint8_t*)0x7fff001fee49 = t377;
    *(uint64_t*)0x7fff001fee48 = v6575;

    // 0x142bb9ec3: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t378;
    *(uint8_t*)0x7fff001fee0e = t379;
    *(uint8_t*)0x7fff001fee0d = t380;
    *(uint8_t*)0x7fff001fee0c = t381;
    *(uint8_t*)0x7fff001fee0b = t382;
    *(uint8_t*)0x7fff001fee0a = t383;
    *(uint8_t*)0x7fff001fee09 = t384;
    *(uint64_t*)0x7fff001fee08 = v6622;

    // 0x142bb9ef5: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t385;
    *(uint8_t*)0x7fff001fee76 = t386;
    *(uint8_t*)0x7fff001fee75 = t387;
    *(uint8_t*)0x7fff001fee74 = t388;
    *(uint8_t*)0x7fff001fee73 = t389;
    *(uint8_t*)0x7fff001fee72 = t390;
    *(uint8_t*)0x7fff001fee71 = t391;
    *(uint64_t*)0x7fff001fee70 = v6693;

    // 0x142bb9f1c: mov qword ptr [r13 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t392;
    *(uint8_t*)0x7fff001feece = t393;
    *(uint8_t*)0x7fff001feecd = t394;
    *(uint8_t*)0x7fff001feecc = t395;
    *(uint8_t*)0x7fff001feecb = t396;
    *(uint8_t*)0x7fff001feeca = t397;
    *(uint8_t*)0x7fff001feec9 = t398;
    *(uint64_t*)0x7fff001feec8 = v6728;

    // 0x142bb9f7a: mov qword ptr [r13 + 0xa8], r11
    *(uint64_t*)0x7fff001feee8 = v6811;

    // 0x142bb9fb7: or r12d, eax
    *(bytes<0>*)<sym> = t399;

    // 0x142bb9fba: cmp rbx, r15
    *(bytes<0>*)<sym> = t400;

    // 0x142bb9fbd: adc r10d, eax
    *(bytes<0>*)<sym> = t401;

    // 0x142bb9fc3: cmp rbx, r11
    *(bytes<0>*)<sym> = v6866;

    // 0x142bb9fc6: sbb r10d, r12d
    *(bytes<0>*)<sym> = t402;

    // 0x142bb9fe1: mov qword ptr [r13 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t403;
    *(uint8_t*)0x7fff001fef2e = t404;
    *(uint8_t*)0x7fff001fef2d = t405;
    *(uint8_t*)0x7fff001fef2c = t406;
    *(uint8_t*)0x7fff001fef2b = t407;
    *(uint8_t*)0x7fff001fef2a = t408;
    *(uint8_t*)0x7fff001fef29 = t409;
    *(uint64_t*)0x7fff001fef28 = v6966;

    // 0x142bba04a: mov qword ptr [r13 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7086;

    // 0x142bba074: mov qword ptr [r13 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t410;
    *(uint8_t*)0x7fff001fef46 = t411;
    *(uint8_t*)0x7fff001fef45 = t412;
    *(uint8_t*)0x7fff001fef44 = t413;
    *(uint8_t*)0x7fff001fef43 = t414;
    *(uint8_t*)0x7fff001fef42 = t415;
    *(uint8_t*)0x7fff001fef41 = t416;
    *(uint64_t*)0x7fff001fef40 = v7121;

    // 0x142bba0e5: mov qword ptr [r13 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t417;
    *(uint8_t*)0x7fff001fef66 = t418;
    *(uint8_t*)0x7fff001fef65 = t419;
    *(uint8_t*)0x7fff001fef64 = t420;
    *(uint8_t*)0x7fff001fef63 = t421;
    *(uint8_t*)0x7fff001fef62 = t422;
    *(uint8_t*)0x7fff001fef61 = t423;
    *(uint64_t*)0x7fff001fef60 = v7208;

    // 0x142bba106: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t424;
    *(uint8_t*)0x7fff001fef96 = t425;
    *(uint8_t*)0x7fff001fef95 = t426;
    *(uint8_t*)0x7fff001fef94 = t427;
    *(uint8_t*)0x7fff001fef93 = t428;
    *(uint8_t*)0x7fff001fef92 = t429;
    *(uint8_t*)0x7fff001fef91 = t430;
    *(uint64_t*)0x7fff001fef90 = v7244;

    // 0x142bba121: mov qword ptr [r13 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t431;
    *(uint8_t*)0x7fff001fefb6 = t432;
    *(uint8_t*)0x7fff001fefb5 = t433;
    *(uint8_t*)0x7fff001fefb4 = t434;
    *(uint8_t*)0x7fff001fefb3 = t435;
    *(uint8_t*)0x7fff001fefb2 = t436;
    *(uint8_t*)0x7fff001fefb1 = t437;
    *(uint64_t*)0x7fff001fefb0 = v7287;

    // 0x142bba199: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7414;

    // 0x14045c635: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x14045c63a;

    // 0x14045c642: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x14045c646;

    // 0x14000fcd2: push r15
    *(uint8_t*)0x7fff001feff7 = t438;
    *(uint8_t*)0x7fff001feff6 = t439;
    *(uint8_t*)0x7fff001feff5 = t440;
    *(uint8_t*)0x7fff001feff4 = t441;
    *(uint8_t*)0x7fff001feff3 = t442;
    *(uint8_t*)0x7fff001feff2 = t443;
    *(uint8_t*)0x7fff001feff1 = t444;
    *(uint64_t*)0x7fff001feff0 = v7681;

    // 0x14000fcd4: push r14
    *(uint8_t*)0x7fff001fefef = t445;
    *(uint8_t*)0x7fff001fefee = t446;
    *(uint8_t*)0x7fff001fefed = t447;
    *(uint8_t*)0x7fff001fefec = t448;
    *(uint8_t*)0x7fff001fefeb = t449;
    *(uint8_t*)0x7fff001fefea = t450;
    *(uint8_t*)0x7fff001fefe9 = t451;
    *(uint64_t*)0x7fff001fefe8 = v7657;

    // 0x14000fcd6: push r13
    *(uint8_t*)0x7fff001fefe7 = t452;
    *(uint8_t*)0x7fff001fefe6 = t453;
    *(uint8_t*)0x7fff001fefe5 = t454;
    *(uint8_t*)0x7fff001fefe4 = t455;
    *(uint8_t*)0x7fff001fefe3 = t456;
    *(uint8_t*)0x7fff001fefe2 = t457;
    *(uint8_t*)0x7fff001fefe1 = t458;
    *(uint64_t*)0x7fff001fefe0 = v7679;

    // 0x14000fcd8: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7655;

    // 0x14000fcda: push rsi
    *(uint8_t*)0x7fff001fefd7 = t459;
    *(uint8_t*)0x7fff001fefd6 = t460;
    *(uint8_t*)0x7fff001fefd5 = t461;
    *(uint8_t*)0x7fff001fefd4 = t462;
    *(uint8_t*)0x7fff001fefd3 = t463;
    *(uint8_t*)0x7fff001fefd2 = t464;
    *(uint8_t*)0x7fff001fefd1 = t465;
    *(uint64_t*)0x7fff001fefd0 = v7665;

    // 0x14000fcdb: push rdi
    *(uint8_t*)0x7fff001fefcf = t466;
    *(uint8_t*)0x7fff001fefce = t467;
    *(uint8_t*)0x7fff001fefcd = t468;
    *(uint8_t*)0x7fff001fefcc = t469;
    *(uint8_t*)0x7fff001fefcb = t470;
    *(uint8_t*)0x7fff001fefca = t471;
    *(uint8_t*)0x7fff001fefc9 = t472;
    *(uint64_t*)0x7fff001fefc8 = v7697;

    // 0x14000fcdc: push rbp
    *(uint8_t*)0x7fff001fefc7 = t473;
    *(uint8_t*)0x7fff001fefc6 = t474;
    *(uint8_t*)0x7fff001fefc5 = t475;
    *(uint8_t*)0x7fff001fefc4 = t476;
    *(uint8_t*)0x7fff001fefc3 = t477;
    *(uint8_t*)0x7fff001fefc2 = t478;
    *(uint8_t*)0x7fff001fefc1 = t479;
    *(uint64_t*)0x7fff001fefc0 = v7687;

    // 0x14000fcdd: push rbx
    *(uint8_t*)0x7fff001fefbf = t480;
    *(uint8_t*)0x7fff001fefbe = t481;
    *(uint8_t*)0x7fff001fefbd = t482;
    *(uint8_t*)0x7fff001fefbc = t483;
    *(uint8_t*)0x7fff001fefbb = t484;
    *(uint8_t*)0x7fff001fefba = t485;
    *(uint8_t*)0x7fff001fefb9 = t486;
    *(uint64_t*)0x7fff001fefb8 = v7695;

    // 0x14000fd28: mov byte ptr [rsp + 0x54], 0
    *(uint8_t*)0x7fff001fef84 = 0x0;

    // 0x14000fd3c: mov dword ptr [rsp + 0x48], r8d
    *(uint8_t*)0x7fff001fef7b = 0x75;
    *(uint8_t*)0x7fff001fef7a = 0x6e;
    *(uint8_t*)0x7fff001fef79 = 0x65;
    *(uint8_t*)0x7fff001fef78 = 0x47;
    *(uint32_t*)0x7fff001fef78 = 0x756e6547;

    // 0x14000fd41: mov dword ptr [rsp + 0x4c], edx
    *(uint8_t*)0x7fff001fef7f = 0x49;
    *(uint8_t*)0x7fff001fef7e = 0x65;
    *(uint8_t*)0x7fff001fef7d = 0x6e;
    *(uint8_t*)0x7fff001fef7c = 0x69;
    *(uint32_t*)0x7fff001fef7c = 0x49656e69;

    // 0x14000fd45: mov dword ptr [rsp + 0x50], ecx
    *(uint8_t*)0x7fff001fef83 = 0x6c;
    *(uint8_t*)0x7fff001fef82 = 0x65;
    *(uint8_t*)0x7fff001fef81 = 0x74;
    *(uint32_t*)0x7fff001fef80 = 0x6c65746e;

    // 0x14000fd71: call 0x14027c200
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x40;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0xfd;
    *(uint64_t*)0x7fff001fef28 = 0x14000fd76;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t487;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t488;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xef;
    *(uint64_t*)0x7fff001fef20 = v7956;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x27;
    *(uint8_t*)0x7fff001fef19 = 0xc3;
    *(uint64_t*)0x7fff001fef18 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef17 = 0x1;
    *(uint8_t*)0x7fff001fef16 = 0x1;
    *(uint8_t*)0x7fff001fef15 = 0x1;
    *(uint8_t*)0x7fff001fef14 = 0x1;
    *(uint8_t*)0x7fff001fef13 = 0x1;
    *(uint8_t*)0x7fff001fef12 = 0x1;
    *(uint8_t*)0x7fff001fef11 = 0x1;
    *(uint64_t*)0x7fff001fef10 = v7985;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef0f = t489;
    *(uint8_t*)0x7fff001fef0e = t490;
    *(uint8_t*)0x7fff001fef0d = t491;
    *(uint8_t*)0x7fff001fef0c = t492;
    *(uint8_t*)0x7fff001fef0b = t493;
    *(uint8_t*)0x7fff001fef0a = t494;
    *(uint8_t*)0x7fff001fef09 = t495;
    *(uint64_t*)0x7fff001fef08 = v7967;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v7987;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x7f;
    *(uint8_t*)0x7fff001feefc = 0xff;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x1f;
    *(uint8_t*)0x7fff001feef9 = 0xef;
    *(uint64_t*)0x7fff001feef8 = v7958;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x7f;
    *(uint8_t*)0x7fff001feef4 = 0xff;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x1f;
    *(uint8_t*)0x7fff001feef1 = 0xef;
    *(uint64_t*)0x7fff001feef0 = v7981;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x27;
    *(uint8_t*)0x7fff001feeb9 = 0xc3;
    *(uint64_t*)0x7fff001feeb8 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001feeb7 = 0x9;
    *(uint8_t*)0x7fff001feeb6 = 0x29;
    *(uint8_t*)0x7fff001feeb5 = 0x53;
    *(uint8_t*)0x7fff001feeb4 = 0xdd;
    *(uint8_t*)0x7fff001feeb3 = 0x2a;
    *(uint8_t*)0x7fff001feeb2 = 0xe;
    *(uint8_t*)0x7fff001feeb1 = 0xa5;
    *(uint64_t*)0x7fff001feeb0 = v7917;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x3;
    *(uint8_t*)0x7fff001feea1 = 0x6;
    *(uint8_t*)0x7fff001feea0 = 0xa9;
    *(uint32_t*)0x7fff001feea0 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001feea7 = 0x2;
    *(uint8_t*)0x7fff001feea6 = 0x10;
    *(uint8_t*)0x7fff001feea5 = 0x8;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint32_t*)0x7fff001feea4 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001feeab = 0x7f;
    *(uint8_t*)0x7fff001feeaa = 0xba;
    *(uint8_t*)0x7fff001feea9 = 0xe3;
    *(uint32_t*)0x7fff001feea8 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001feeaf = 0xbf;
    *(uint8_t*)0x7fff001feeae = 0xeb;
    *(uint8_t*)0x7fff001feead = 0xfb;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint32_t*)0x7fff001feeac = 0xbfebfbff;
```
