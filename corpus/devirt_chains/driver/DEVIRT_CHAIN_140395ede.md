# Devirtualized pseudocode — chain driver_140395ede

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140395ede` |
| seed | `0xd1e9db20bd020bd2` |
| insns_emulated | `2757` |
| expected_insns | `2696` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403f1612` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2428 |
| raw mem_writes | 2668 |
| stmts after lifting | 5096 |
| constant-only writes before fold | 3218 |
| constant-only writes after fold  | 3218 |
| byte-stores coalesced | 272 |
| stmts killed by DCE | 2436 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v5353 ^ v5349)
    t2 = (v5355 * v5349)
    t3 = (v5366 >> 0x3c)
    t4 = (v5375 >> 0x20)
    t5 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
    t6 = (v5384 ^ v5362)
    t7 = (v5401 * v5349)
    t8 = (v5414 ^ v5412)
    t9 = (v5416 * v5412)
   t10 = (v5427 >> 0x3c)
   t11 = (v5436 >> 0x20)
   t12 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
   t13 = (v5445 ^ v5423)
   t14 = (v5452 * v5412)
   t15 = (v5459 ^ v5408)
   t16 = (v5470 ^ v5463)
   t17 = (v5481 ^ v5479)
   t18 = (v5483 * v5479)
   t19 = (v5494 >> 0x3c)
   t20 = (v5503 >> 0x20)
   t21 = (v5505 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
   t22 = (v5512 ^ v5490)
   t23 = (v5519 * v5479)
   t24 = (v5526 ^ v5408)
   t25 = (v5539 ^ v5537)
   t26 = (v5541 * v5537)
   t27 = (v5552 >> 0x3c)
   t28 = (v5561 >> 0x20)
   t29 = (v5563 >> (zext<64>(extract<7:0>(v5554)) & 0x3f))
   t30 = (v5577 ^ v5530)
   t31 = (v5579 | v5472)
   t32 = (v5570 ^ v5548)
   t33 = (v5593 * v5537)
   t34 = (v5600 ^ v5408)
   t35 = (v5611 ^ v5604)
   t36 = (v5613 | v5586)
   t37 = concat(0x0, ((v5696 == 1) ? 0x1 : 0x0))
   t38 = (v5706 ^ v5704)
   t39 = (v5708 * v5704)
   t40 = (v5719 >> 0x3c)
   t41 = (v5728 >> 0x20)
   t42 = (v5730 >> (zext<64>(extract<7:0>(v5721)) & 0x3f))
   t43 = (v5737 ^ v5715)
   t44 = (v5744 * v5704)
   t45 = (v5751 ^ v5408)
   t46 = (v5755 - v5333)
   t47 = (v5762 - v5640)
   t48 = (v5826 + v5778)
   t49 = (v6049 - v6041)
   t50 = (v6037 + v6061)
   t51 = (v6025 - v6065)
   t52 = -(v6041)
   t53 = (v6124 - v6061)
   t54 = (v6132 - v6085)
   t55 = (v6061 + v6041)
   t56 = (v6152 + v6085)
   t57 = (v6187 - v6189)
   t58 = -(v6189)
   t59 = (v6189 + v6201)
   t60 = (v6209 - v6201)
   t61 = (v6217 + v6241)
   t62 = -(v6241)
   t63 = (v6312 + v6245)
   t64 = zext<?>(v6411)
   t65 = zext<?>(v6416)
   t66 = zext<?>(v6424)
   t67 = zext<?>(v6433)
   t68 = zext<?>(v6438)
   t69 = (v6447 >> 0x1c)
   t70 = (v6456 >> 0x1c)
   t71 = zext<?>(v6465)
   t72 = zext<?>(v6475)
   t73 = zext<?>(v6478)
   t74 = zext<?>(v6486)
   t75 = zext<?>(v6494)
   t76 = (v6502 >> 0x1d)
   t77 = (v6511 >> 0x1d)
   t78 = zext<?>(v6520)
   t79 = zext<?>(v6523)
   t80 = concat(0x0, (((~(v6540) & ~(v6544)) == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, (((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v6565)
   t83 = zext<?>(v6576)
   t84 = zext<?>(v6584)
   t85 = zext<?>(v6593)
   t86 = zext<?>(v6604)
   t87 = (v6594 << 0x1d)
   t88 = (v6612 | v6495)
   t89 = (v6626 >> 0x39)
   t90 = (v6635 >> 0x39)
   t91 = zext<?>(v6644)
   t92 = (v6652 >> 0x3a)
   t93 = (v6661 >> 0x3a)
   t94 = concat(extract<63:8>(v6390), (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v6680)
   t96 = concat(extract<63:8>(v6681), ((v6694 == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, ((((~(v6540) & ~(v6544)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)))
   t98 = concat(0x0, (((((~(v6540) & ~(v6544)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0)))
   t99 = concat(extract<63:8>(v6577), (((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v6722)
  t101 = zext<?>(v6731)
  t102 = concat(extract<63:8>(v6732), ((v6745 == 1) ? 0x1 : 0x0))
  t103 = concat(0x0, ((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)))
  t104 = concat(0x0, (((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) | (((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0)))
  t105 = concat(0x0, ((((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) | (((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6644)))
  t106 = concat(extract<63:8>(v6663), (extract<7:0>(v6663) + extract<7:0>(v6654)))
  t107 = concat(extract<63:8>(v6663), ((extract<7:0>(v6663) + extract<7:0>(v6654)) + (((((~(v6540) & ~(v6544)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0))))
  t108 = concat(extract<63:8>(v6663), (((extract<7:0>(v6663) + extract<7:0>(v6654)) + (((((~(v6540) & ~(v6544)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0))) - ((((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) | (((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6644))))
  t109 = (v6795 & v6619)
  t110 = zext<?>(v6805)
  t111 = (v6806 << 0x3a)
  t112 = (v6797 | v6808)
  t113 = concat(extract<63:8>(v6815), 0x1)
  t114 = concat(extract<63:8>(v6619), ((v5696 == 0) ? 0x1 : 0x0))
  t115 = concat(extract<63:8>(v6619), (((v5696 == 0) ? 0x1 : 0x0) | 0x1))
  t116 = concat(extract<63:8>(v6619), ((((v5696 == 0) ? 0x1 : 0x0) | 0x1) & 0x63))
  t117 = zext<?>(v6854)
  t118 = (v6864 - v6822)
  t119 = (v6877 * v6857)
  t120 = zext<?>(v6895)
  t121 = zext<?>(v6903)
  t122 = zext<?>(v6908)
  t123 = (v6885 + v6822)
  t124 = zext<?>(v6927)
  t125 = zext<?>(v6930)
  t126 = zext<?>(v6938)
  t127 = zext<?>(v6946)
  t128 = (v6954 >> 0x1f)
  t129 = zext<?>(v6963)
  t130 = zext<?>(v6966)
  t131 = zext<?>(v6985)
  t132 = zext<?>(v6988)
  t133 = concat(0x0, (((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7030)
  t136 = zext<?>(v7041)
  t137 = zext<?>(v7049)
  t138 = zext<?>(v7058)
  t139 = zext<?>(v7067)
  t140 = (v7059 << 0x1f)
  t141 = (v6947 | v7075)
  t142 = (v7107 >> 0x3e)
  t143 = concat(0x0, extract<7:0>(v7109))
  t144 = concat(extract<63:8>(v6967), (((~(v7127) & ~(v7131)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v7152)
  t146 = concat(0xd23d7808f132f9, ((v7166 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, ((((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0) & ((v7166 == 1) ? 0x1 : 0x0)))
  t148 = concat(0x0, (((((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0) & ((v7166 == 1) ? 0x1 : 0x0)) | (((~(v7127) & ~(v7131)) == 1) ? 0x1 : 0x0)))
  t149 = concat(extract<63:8>(v7233), (((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v7259)
  t151 = zext<?>(v7268)
  t152 = concat(extract<63:8>(v7042), ((v7282 == 1) ? 0x1 : 0x0))
  t153 = concat(0x0, (extract<7:0>(v7109) + (((((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0) & ((v7166 == 1) ? 0x1 : 0x0)) | (((~(v7127) & ~(v7131)) == 1) ? 0x1 : 0x0))))
  t154 = concat(0x0, ((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) & ((v7282 == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, (((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) & ((v7282 == 1) ? 0x1 : 0x0)) | (((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, ((((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) & ((v7282 == 1) ? 0x1 : 0x0)) | (((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7109)))
  t157 = concat(0x0, ((extract<7:0>(v7109) + (((((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0) & ((v7166 == 1) ? 0x1 : 0x0)) | (((~(v7127) & ~(v7131)) == 1) ? 0x1 : 0x0))) - ((((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) & ((v7282 == 1) ? 0x1 : 0x0)) | (((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7109))))
  t158 = (v7334 & v7082)
  t159 = zext<?>(v7344)
  t160 = (v7345 << 0x3e)
  t161 = (v7336 | v7347)
  t162 = (v7370 - v7354)
  t163 = (v7390 - v7354)
  t164 = (v7398 - v7386)
  t165 = (v7414 + v7406)
  t166 = (v7382 - v7386)
  t167 = (v7386 + v7354)
  t168 = (v7432 + v7436)
  t169 = (v7448 - v7436)
  t170 = (v7458 + v7440)
  t171 = (v7490 - v7354)
  t172 = (v7500 + v7354)
  t173 = (v7523 & v7525)
  t174 = (v7527 + v7527)
  t175 = (v7525 + v7542)
  t176 = (v7544 - v7534)
  t177 = (v7546 & v7574)
  t178 = (v7583 >> 0x26)
  t179 = (v7525 >> 0x25)
  t180 = zext<?>(v7599)
  t181 = zext<?>(v7615)
  t182 = (v7548 & v7574)
  t183 = zext<?>(v7639)
  t184 = zext<?>(v7648)
  t185 = (v7649 << 0x26)
  t186 = (v7624 - v7666)
  t187 = (v7674 + v7657)
  t188 = (v7570 + v7690)
  t189 = (v7560 - v7694)
  t190 = (v7690 + v7666)
  t191 = (v7726 - v7710)
  t192 = (v7728 - v7722)
  t193 = (v7702 - v7722)
  t194 = (v7710 + v7722)
  t195 = (v10412 ^ v10408)
  t196 = (v10414 * v10408)
  t197 = (v10425 >> 0x3c)
  t198 = (v10434 >> 0x20)
  t199 = (v10436 >> (zext<64>(extract<7:0>(v10427)) & 0x3f))
  t200 = (v10443 ^ v10421)
  t201 = (v10460 * v10408)
  t202 = (v10473 ^ v10471)
  t203 = (v10475 * v10471)
  t204 = (v10486 >> 0x3c)
  t205 = (v10495 >> 0x20)
  t206 = (v10497 >> (zext<64>(extract<7:0>(v10488)) & 0x3f))
  t207 = (v10504 ^ v10482)
  t208 = (v10511 * v10471)
  t209 = (v10467 ^ v10518)
  t210 = (v10531 ^ v10529)
  t211 = (v10533 * v10529)
  t212 = (v10544 >> 0x3c)
  t213 = (v10553 >> 0x20)
  t214 = (v10555 >> (zext<64>(extract<7:0>(v10546)) & 0x3f))
  t215 = (v10569 ^ v10522)
  t216 = (v10562 ^ v10540)
  t217 = (v10591 * v10529)
  t218 = (v10598 ^ v10518)
  t219 = (v10611 ^ v10609)
  t220 = (v10613 * v10609)
  t221 = (v10624 >> 0x3c)
  t222 = (v10633 >> 0x20)
  t223 = (v10635 >> (zext<64>(extract<7:0>(v10626)) & 0x3f))
  t224 = (v10649 ^ v10602)
  t225 = (v10642 ^ v10620)
  t226 = (v10671 * v10609)
  t227 = (v10678 ^ v10518)
  t228 = (v10689 ^ v10682)
  t229 = (v10774 | v10578)
  t230 = (v10776 | v10698)
  t231 = concat(0x0, ((v10795 == 1) ? 0x1 : 0x0))
  t232 = (v10410 ^ v10801)
  t233 = (v10803 * v10801)
  t234 = (v10814 >> 0x3c)
  t235 = (v10823 >> 0x20)
  t236 = (v10825 >> (zext<64>(extract<7:0>(v10816)) & 0x3f))
  t237 = (v10832 ^ v10810)
  t238 = (v10859 * v10801)
  t239 = (v10866 ^ v10518)
  t240 = (v10895 ^ v10893)
  t241 = (v10897 * v10893)
  t242 = (v10908 >> 0x3c)
  t243 = (v10917 >> 0x20)
  t244 = (v10919 >> (zext<64>(extract<7:0>(v10910)) & 0x3f))
  t245 = (v10933 + v10885)
  t246 = (v10926 ^ v10904)
  t247 = (v10978 * v10893)
  t248 = (v9252 ^ v10989)
  t249 = (v10993 * v10989)
  t250 = (v11004 >> 0x3c)
  t251 = (v11013 >> 0x20)
  t252 = (v11015 >> (zext<64>(extract<7:0>(v11006)) & 0x3f))
  t253 = (v11022 ^ v11000)
  t254 = (v11029 * v10989)
  t255 = (v10985 ^ v11036)
  t256 = (v11049 ^ v11047)
  t257 = (v11051 * v11047)
  t258 = (v11062 >> 0x3c)
  t259 = (v11071 >> 0x20)
  t260 = (v11073 >> (zext<64>(extract<7:0>(v11064)) & 0x3f))
  t261 = (v11087 ^ v11040)
  t262 = (v11080 ^ v11058)
  t263 = (v11096 * v11047)
  t264 = (v11103 ^ v11036)
  t265 = (v11114 ^ v11107)
  t266 = (v11116 | v11089)
  t267 = concat(extract<63:8>(v11107), ((v11158 == 1) ? 0x1 : 0x0))
  t268 = (v11164 ^ v11162)
  t269 = (v11177 * v11162)
  t270 = (v11188 >> 0x3c)
  t271 = (v11197 >> 0x20)
  t272 = (v11199 >> (zext<64>(extract<7:0>(v11190)) & 0x3f))
  t273 = concat(extract<63:8>(v11107), 0x0)
  t274 = (v11206 ^ v11184)
  t275 = (v11220 * v11162)
  t276 = (v11227 ^ v11036)
  t277 = concat(0x0, ((v11246 == 1) ? 0x1 : 0x0))
  t278 = (v10991 ^ v11303)
  t279 = (v11305 * v11303)
  t280 = (v11316 >> 0x3c)
  t281 = (v11325 >> 0x20)
  t282 = (v11327 >> (zext<64>(extract<7:0>(v11318)) & 0x3f))
  t283 = (v11334 ^ v11312)
  t284 = (v11341 * v11303)
  t285 = (v11348 ^ v11036)
  t286 = (v11391 + v11383)
  t287 = (v11478 - v11480)
  t288 = (v11528 - v11530)
  t289 = (v11685 | v10651)
  t290 = (v11526 - v11698)
  t291 = (v11687 | v10571)
  t292 = concat(0x0, ((v11724 == 0) ? 0x1 : 0x0))
  t293 = concat(0x0, (((v11724 == 0) ? 0x1 : 0x0) | 0x1))
  t294 = concat(0x0, ((((v11724 == 0) ? 0x1 : 0x0) | 0x1) & 0xbf))
  t295 = zext<?>(v11819)
  t296 = (v11822 * v11708)
  t297 = (v11829 + v11698)
  t298 = (v11470 - v11922)
  t299 = zext<?>(v12328)
  t300 = zext<?>(v12479)
  t301 = zext<?>(v12540)
  t302 = zext<?>(v12571)
  t303 = zext<?>(v12602)
  t304 = zext<?>(v12933)
  t305 = zext<?>(v13024)
  t306 = (v16287 - v16289)
  t307 = (v16337 - v16339)
  t308 = (v16279 - v16729)
  t309 = extract<63:56>(v2048)
  t310 = extract<55:48>(v2048)
  t311 = extract<47:40>(v2048)
  t312 = extract<39:32>(v2048)
  t313 = extract<31:24>(v2048)
  t314 = extract<23:16>(v2048)
  t315 = extract<15:8>(v2048)
  t316 = extract<63:56>(v2050)
  t317 = extract<55:48>(v2050)
  t318 = extract<47:40>(v2050)
  t319 = extract<39:32>(v2050)
  t320 = extract<31:24>(v2050)
  t321 = extract<23:16>(v2050)
  t322 = extract<15:8>(v2050)
  t323 = extract<63:56>(v2054)
  t324 = extract<55:48>(v2054)
  t325 = extract<47:40>(v2054)
  t326 = extract<39:32>(v2054)
  t327 = extract<31:24>(v2054)
  t328 = extract<23:16>(v2054)
  t329 = extract<15:8>(v2054)
  t330 = extract<63:56>(v2058)
  t331 = extract<55:48>(v2058)
  t332 = extract<47:40>(v2058)
  t333 = extract<39:32>(v2058)
  t334 = extract<31:24>(v2058)
  t335 = extract<23:16>(v2058)
  t336 = extract<15:8>(v2058)
  t337 = extract<63:56>(v2056)
  t338 = extract<55:48>(v2056)
  t339 = extract<47:40>(v2056)
  t340 = extract<39:32>(v2056)
  t341 = extract<31:24>(v2056)
  t342 = extract<23:16>(v2056)
  t343 = extract<15:8>(v2056)
  t344 = extract<63:56>(v2051)
  t345 = extract<55:48>(v2051)
  t346 = extract<47:40>(v2051)
  t347 = extract<39:32>(v2051)
  t348 = extract<31:24>(v2051)
  t349 = extract<23:16>(v2051)
  t350 = extract<15:8>(v2051)
  t351 = extract<63:56>(v2053)
  t352 = extract<55:48>(v2053)
  t353 = extract<47:40>(v2053)
  t354 = extract<39:32>(v2053)
  t355 = extract<31:24>(v2053)
  t356 = extract<23:16>(v2053)
  t357 = extract<15:8>(v2053)
  t358 = extract<63:56>(v2055)
  t359 = extract<55:48>(v2055)
  t360 = extract<47:40>(v2055)
  t361 = extract<39:32>(v2055)
  t362 = extract<31:24>(v2055)
  t363 = extract<23:16>(v2055)
  t364 = extract<15:8>(v2055)
  t365 = extract<63:56>(v2057)
  t366 = extract<55:48>(v2057)
  t367 = extract<47:40>(v2057)
  t368 = extract<39:32>(v2057)
  t369 = extract<31:24>(v2057)
  t370 = extract<23:16>(v2057)
  t371 = extract<15:8>(v2057)
  t372 = extract<63:56>(v2403)
  t373 = extract<55:48>(v2403)
  t374 = extract<47:40>(v2403)
  t375 = extract<39:32>(v2403)
  t376 = extract<31:24>(v2403)
  t377 = extract<23:16>(v2403)
  t378 = extract<15:8>(v2403)
  t379 = extract<63:56>(v2059)
  t380 = extract<55:48>(v2059)
  t381 = extract<47:40>(v2059)
  t382 = extract<39:32>(v2059)
  t383 = extract<31:24>(v2059)
  t384 = extract<23:16>(v2059)
  t385 = extract<15:8>(v2059)
  t386 = extract<63:56>(v2049)
  t387 = extract<55:48>(v2049)
  t388 = extract<47:40>(v2049)
  t389 = extract<39:32>(v2049)
  t390 = extract<31:24>(v2049)
  t391 = extract<23:16>(v2049)
  t392 = extract<15:8>(v2049)
  t393 = extract<63:56>(v2805)
  t394 = extract<55:48>(v2805)
  t395 = extract<47:40>(v2805)
  t396 = extract<39:32>(v2805)
  t397 = extract<31:24>(v2805)
  t398 = extract<23:16>(v2805)
  t399 = extract<15:8>(v2805)
  t400 = extract<63:56>(v2818)
  t401 = extract<55:48>(v2818)
  t402 = extract<47:40>(v2818)
  t403 = extract<39:32>(v2818)
  t404 = extract<31:24>(v2818)
  t405 = extract<23:16>(v2818)
  t406 = extract<15:8>(v2818)
  t407 = extract<63:56>(v2831)
  t408 = extract<55:48>(v2831)
  t409 = extract<47:40>(v2831)
  t410 = extract<39:32>(v2831)
  t411 = extract<31:24>(v2831)
  t412 = extract<23:16>(v2831)
  t413 = extract<15:8>(v2831)
  t414 = extract<63:56>(v2844)
  t415 = extract<55:48>(v2844)
  t416 = extract<47:40>(v2844)
  t417 = extract<39:32>(v2844)
  t418 = extract<31:24>(v2844)
  t419 = extract<23:16>(v2844)
  t420 = extract<15:8>(v2844)
  t421 = extract<63:56>(v2967)
  t422 = extract<55:48>(v2967)
  t423 = extract<47:40>(v2967)
  t424 = extract<39:32>(v2967)
  t425 = extract<31:24>(v2967)
  t426 = extract<23:16>(v2967)
  t427 = extract<15:8>(v2967)
  t428 = extract<63:56>(v2993)
  t429 = extract<55:48>(v2993)
  t430 = extract<47:40>(v2993)
  t431 = extract<39:32>(v2993)
  t432 = extract<31:24>(v2993)
  t433 = extract<23:16>(v2993)
  t434 = extract<15:8>(v2993)
  t435 = extract<63:56>(v3006)
  t436 = extract<55:48>(v3006)
  t437 = extract<47:40>(v3006)
  t438 = extract<39:32>(v3006)
  t439 = extract<31:24>(v3006)
  t440 = extract<23:16>(v3006)
  t441 = extract<15:8>(v3006)
  t442 = extract<63:56>(v3019)
  t443 = extract<55:48>(v3019)
  t444 = extract<47:40>(v3019)
  t445 = extract<39:32>(v3019)
  t446 = extract<31:24>(v3019)
  t447 = extract<23:16>(v3019)
  t448 = extract<15:8>(v3019)
  t449 = ((v5696 == 0) ? 0x1 : 0x0)
  t450 = extract<63:56>(v6168)
  t451 = extract<55:48>(v6168)
  t452 = extract<47:40>(v6168)
  t453 = extract<39:32>(v6168)
  t454 = extract<31:24>(v6168)
  t455 = extract<23:16>(v6168)
  t456 = extract<15:8>(v6168)
  t457 = extract<63:56>(v6316)
  t458 = extract<55:48>(v6316)
  t459 = extract<47:40>(v6316)
  t460 = extract<39:32>(v6316)
  t461 = extract<31:24>(v6316)
  t462 = extract<23:16>(v6316)
  t463 = extract<15:8>(v6316)
  t464 = extract<63:56>(v6390)
  t465 = extract<55:48>(v6390)
  t466 = extract<47:40>(v6390)
  t467 = extract<39:32>(v6390)
  t468 = extract<31:24>(v6390)
  t469 = extract<23:16>(v6390)
  t470 = extract<15:8>(v6390)
  t471 = extract<31:0>(v6409)
  t472 = (v6411 & extract<31:0>(v6414))
  t473 = (v6416 + v6416)
  t474 = extract<31:0>((v6409 + v6414))
  t475 = (v6433 - v6424)
  t476 = (extract<31:0>(v6458) & extract<31:0>(v6449))
  t477 = extract<31:0>(v6414)
  t478 = (v6475 & 0x1fffffff)
  t479 = (v6433 & 0x1fffffff)
  t480 = (v6438 & 0x1fffffff)
  t481 = extract<31:0>((v6513 + v6504))
  t482 = (extract<31:0>(v6504) & 0x1fffffff)
  t483 = (v6478 - v6486)
  t484 = (v6494 - v6486)
  t485 = (v6520 + extract<31:0>(v6546))
  t486 = (v6565 & 0x1fffffff)
  t487 = (v6565 - v6465)
  t488 = (v6584 - extract<31:0>(v6563))
  t489 = (v6593 & 0x1fffffff)
  t490 = (extract<31:0>(v6637) & extract<31:0>(v6628))
  t491 = (v6523 - v6576)
  t492 = (extract<31:0>(v6513) + extract<31:0>(v6546))
  t493 = (v6680 & 0x1fffffff)
  t494 = (v6604 - v6576)
  t495 = (v6465 + extract<31:0>(v6563))
  t496 = -(v6722)
  t497 = (v6731 & 0x1fffffff)
  t498 = (((extract<7:0>(v6663) + extract<7:0>(v6654)) + (((((~(v6540) & ~(v6544)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0))) - ((((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) | (((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6644)))
  t499 = zext<?>(v6804)
  t500 = ((((v5696 == 0) ? 0x1 : 0x0) | 0x1) & 0x63)
  t501 = zext<?>(v6853)
  t502 = extract<63:56>(v6822)
  t503 = extract<55:48>(v6822)
  t504 = extract<47:40>(v6822)
  t505 = extract<39:32>(v6822)
  t506 = extract<31:24>(v6822)
  t507 = extract<23:16>(v6822)
  t508 = extract<15:8>(v6822)
  t509 = extract<31:0>(v6893)
  t510 = (v6903 - v6895)
  t511 = (v6927 & 0x7fffffff)
  t512 = (v6903 & 0x7fffffff)
  t513 = (v6908 & 0x7fffffff)
  t514 = extract<31:0>(v6956)
  t515 = (v6963 & 0x7fffffff)
  t516 = (v6930 - v6938)
  t517 = (v6946 - v6938)
  t518 = (v6985 + extract<31:0>(v7011))
  t519 = (v7030 & 0x7fffffff)
  t520 = (v7030 - v6988)
  t521 = (v7049 - extract<31:0>(v7028))
  t522 = (0x7fffffff & v7058)
  t523 = (v6966 - v7041)
  t524 = extract<31:0>(v7011)
  t525 = (v7152 & 0x7fffffff)
  t526 = (v7067 - v7041)
  t527 = extract<63:56>(v7207)
  t528 = extract<55:48>(v7207)
  t529 = extract<47:40>(v7207)
  t530 = extract<39:32>(v7207)
  t531 = extract<31:24>(v7207)
  t532 = extract<23:16>(v7207)
  t533 = extract<15:8>(v7207)
  t534 = extract<63:56>(v7220)
  t535 = extract<55:48>(v7220)
  t536 = extract<47:40>(v7220)
  t537 = extract<39:32>(v7220)
  t538 = extract<31:24>(v7220)
  t539 = extract<23:16>(v7220)
  t540 = extract<15:8>(v7220)
  t541 = extract<63:56>(v7233)
  t542 = extract<55:48>(v7233)
  t543 = extract<47:40>(v7233)
  t544 = extract<39:32>(v7233)
  t545 = extract<31:24>(v7233)
  t546 = extract<23:16>(v7233)
  t547 = extract<15:8>(v7233)
  t548 = extract<63:56>(v6917)
  t549 = extract<55:48>(v6917)
  t550 = extract<47:40>(v6917)
  t551 = extract<39:32>(v6917)
  t552 = extract<31:24>(v6917)
  t553 = extract<23:16>(v6917)
  t554 = extract<15:8>(v6917)
  t555 = (v6988 + extract<31:0>(v7028))
  t556 = -(v7259)
  t557 = (v7268 & 0x7fffffff)
  t558 = ((extract<7:0>(v7109) + (((((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0) & ((v7166 == 1) ? 0x1 : 0x0)) | (((~(v7127) & ~(v7131)) == 1) ? 0x1 : 0x0))) - ((((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) & ((v7282 == 1) ? 0x1 : 0x0)) | (((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7109)))
  t559 = zext<?>(v7343)
  t560 = extract<63:56>(v7462)
  t561 = extract<55:48>(v7462)
  t562 = extract<47:40>(v7462)
  t563 = extract<39:32>(v7462)
  t564 = extract<31:24>(v7462)
  t565 = extract<23:16>(v7462)
  t566 = extract<15:8>(v7462)
  t567 = extract<63:56>(v7504)
  t568 = extract<55:48>(v7504)
  t569 = extract<47:40>(v7504)
  t570 = extract<39:32>(v7504)
  t571 = extract<31:24>(v7504)
  t572 = extract<23:16>(v7504)
  t573 = extract<15:8>(v7504)
  t574 = (extract<31:0>(v7592) & 0x1d4294b)
  t575 = (v7576 - v7542)
  t576 = (extract<31:0>(v7585) + zext<?>(v7609))
  t577 = (v7576 - v7624)
  t578 = (v7615 - (v7599 + zext<?>(v7633)))
  t579 = (v7639 + 0xea14a5)
  t580 = extract<63:56>(v7788)
  t581 = extract<55:48>(v7788)
  t582 = extract<47:40>(v7788)
  t583 = extract<39:32>(v7788)
  t584 = extract<31:24>(v7788)
  t585 = extract<23:16>(v7788)
  t586 = extract<15:8>(v7788)
  t587 = extract<63:56>(v8325)
  t588 = extract<55:48>(v8325)
  t589 = extract<47:40>(v8325)
  t590 = extract<39:32>(v8325)
  t591 = extract<31:24>(v8325)
  t592 = extract<23:16>(v8325)
  t593 = extract<15:8>(v8325)
  t594 = extract<63:56>(v9174)
  t595 = extract<55:48>(v9174)
  t596 = extract<47:40>(v9174)
  t597 = extract<39:32>(v9174)
  t598 = extract<31:24>(v9174)
  t599 = extract<23:16>(v9174)
  t600 = extract<15:8>(v9174)
  t601 = extract<63:56>(v9187)
  t602 = extract<55:48>(v9187)
  t603 = extract<47:40>(v9187)
  t604 = extract<39:32>(v9187)
  t605 = extract<31:24>(v9187)
  t606 = extract<23:16>(v9187)
  t607 = extract<15:8>(v9187)
  t608 = extract<63:56>(v9200)
  t609 = extract<55:48>(v9200)
  t610 = extract<47:40>(v9200)
  t611 = extract<39:32>(v9200)
  t612 = extract<31:24>(v9200)
  t613 = extract<23:16>(v9200)
  t614 = extract<15:8>(v9200)
  t615 = extract<63:56>(v9213)
  t616 = extract<55:48>(v9213)
  t617 = extract<47:40>(v9213)
  t618 = extract<39:32>(v9213)
  t619 = extract<31:24>(v9213)
  t620 = extract<23:16>(v9213)
  t621 = extract<15:8>(v9213)
  t622 = extract<63:56>(v9226)
  t623 = extract<55:48>(v9226)
  t624 = extract<47:40>(v9226)
  t625 = extract<39:32>(v9226)
  t626 = extract<31:24>(v9226)
  t627 = extract<23:16>(v9226)
  t628 = extract<15:8>(v9226)
  t629 = extract<63:56>(v9239)
  t630 = extract<55:48>(v9239)
  t631 = extract<47:40>(v9239)
  t632 = extract<39:32>(v9239)
  t633 = extract<31:24>(v9239)
  t634 = extract<23:16>(v9239)
  t635 = extract<15:8>(v9239)
  t636 = extract<63:56>(v9254)
  t637 = extract<55:48>(v9254)
  t638 = extract<47:40>(v9254)
  t639 = extract<39:32>(v9254)
  t640 = extract<31:24>(v9254)
  t641 = extract<23:16>(v9254)
  t642 = extract<15:8>(v9254)
  t643 = extract<63:56>(v10571)
  t644 = extract<55:48>(v10571)
  t645 = extract<47:40>(v10571)
  t646 = extract<39:32>(v10571)
  t647 = extract<31:24>(v10571)
  t648 = extract<23:16>(v10571)
  t649 = extract<15:8>(v10571)
  t650 = extract<63:56>(v10651)
  t651 = extract<55:48>(v10651)
  t652 = extract<47:40>(v10651)
  t653 = extract<39:32>(v10651)
  t654 = extract<31:24>(v10651)
  t655 = extract<23:16>(v10651)
  t656 = extract<15:8>(v10651)
  t657 = extract<63:56>(v10691)
  t658 = extract<55:48>(v10691)
  t659 = extract<47:40>(v10691)
  t660 = extract<39:32>(v10691)
  t661 = extract<31:24>(v10691)
  t662 = extract<23:16>(v10691)
  t663 = extract<15:8>(v10691)
  t664 = extract<63:56>(v10991)
  t665 = extract<55:48>(v10991)
  t666 = extract<47:40>(v10991)
  t667 = extract<39:32>(v10991)
  t668 = extract<31:24>(v10991)
  t669 = extract<23:16>(v10991)
  t670 = extract<15:8>(v10991)
  t671 = (v11231 - v11238)
  t672 = extract<63:56>(v11518)
  t673 = extract<55:48>(v11518)
  t674 = extract<47:40>(v11518)
  t675 = extract<39:32>(v11518)
  t676 = extract<31:24>(v11518)
  t677 = extract<23:16>(v11518)
  t678 = extract<15:8>(v11518)
  t679 = extract<63:56>(v11544)
  t680 = extract<55:48>(v11544)
  t681 = extract<47:40>(v11544)
  t682 = extract<39:32>(v11544)
  t683 = extract<31:24>(v11544)
  t684 = extract<23:16>(v11544)
  t685 = extract<15:8>(v11544)
  t686 = ((((v11724 == 0) ? 0x1 : 0x0) | 0x1) & 0xbf)
  t687 = zext<?>(v11818)
  t688 = extract<63:56>(v11833)
  t689 = extract<55:48>(v11833)
  t690 = extract<47:40>(v11833)
  t691 = extract<39:32>(v11833)
  t692 = extract<31:24>(v11833)
  t693 = extract<23:16>(v11833)
  t694 = extract<15:8>(v11833)
  t695 = extract<63:56>(v11936)
  t696 = extract<55:48>(v11936)
  t697 = extract<47:40>(v11936)
  t698 = extract<39:32>(v11936)
  t699 = extract<31:24>(v11936)
  t700 = extract<23:16>(v11936)
  t701 = extract<15:8>(v11936)
  t702 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v11945, v11946, v11947, v11948, v11949, v11950, v11951, v11952)
  t703 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t704 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v11842, v11843, v11844, v11845, v11846, v11847, v11848, v11849)
  t705 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v11792, v11793, v11794, v11795, v11796, v11797, v11798, v11799)
  t706 = concat(v7471, v7472, v7473, v7474, v7475, v7476, v7477, v7478, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t707 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v11757, v11758, v11759, v11760, v11761, v11762, v11763, v11764)
  t708 = concat(v11746, v11747, v11748, v11749, v11750, v11751, v11752, v11753, v11735, v11736, v11737, v11738, v11739, v11740, v11741, v11742)
  t709 = extract<63:56>(v12238)
  t710 = extract<55:48>(v12238)
  t711 = extract<47:40>(v12238)
  t712 = extract<39:32>(v12238)
  t713 = extract<31:24>(v12238)
  t714 = extract<23:16>(v12238)
  t715 = extract<15:8>(v12238)
  t716 = extract<63:56>(v13983)
  t717 = extract<55:48>(v13983)
  t718 = extract<47:40>(v13983)
  t719 = extract<39:32>(v13983)
  t720 = extract<31:24>(v13983)
  t721 = extract<23:16>(v13983)
  t722 = extract<15:8>(v13983)
  t723 = extract<63:56>(v13996)
  t724 = extract<55:48>(v13996)
  t725 = extract<47:40>(v13996)
  t726 = extract<39:32>(v13996)
  t727 = extract<31:24>(v13996)
  t728 = extract<23:16>(v13996)
  t729 = extract<15:8>(v13996)
  t730 = extract<63:56>(v14035)
  t731 = extract<55:48>(v14035)
  t732 = extract<47:40>(v14035)
  t733 = extract<39:32>(v14035)
  t734 = extract<31:24>(v14035)
  t735 = extract<23:16>(v14035)
  t736 = extract<15:8>(v14035)
  t737 = extract<63:56>(v14063)
  t738 = extract<55:48>(v14063)
  t739 = extract<47:40>(v14063)
  t740 = extract<39:32>(v14063)
  t741 = extract<31:24>(v14063)
  t742 = extract<23:16>(v14063)
  t743 = extract<15:8>(v14063)
  t744 = extract<63:56>(v16327)
  t745 = extract<55:48>(v16327)
  t746 = extract<47:40>(v16327)
  t747 = extract<39:32>(v16327)
  t748 = extract<31:24>(v16327)
  t749 = extract<23:16>(v16327)
  t750 = extract<15:8>(v16327)
  t751 = extract<63:56>(v16353)
  t752 = extract<55:48>(v16353)
  t753 = extract<47:40>(v16353)
  t754 = extract<39:32>(v16353)
  t755 = extract<31:24>(v16353)
  t756 = extract<23:16>(v16353)
  t757 = extract<15:8>(v16353)
  t758 = extract<63:56>(v16743)
  t759 = extract<55:48>(v16743)
  t760 = extract<47:40>(v16743)
  t761 = extract<39:32>(v16743)
  t762 = extract<31:24>(v16743)
  t763 = extract<23:16>(v16743)
  t764 = extract<15:8>(v16743)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14163b9aa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426eb668: mov rbp, rsp
    rbp = v2770;

    // 0x1426eb672: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426eb67d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426eb686: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1426eb692: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1426eb69b: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1426eb6aa: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1426eb6b2: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1426eb6d9: mov r8, rdx
    r8 = v2887;

    // 0x1426eb6ea: mov rdx, rax
    rdx = v2904;

    // 0x1426eb6fd: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1426eb709: imul rsi, r8
    rsi = v2924;

    // 0x1426eb710: mov rdx, rdi
    rdx = v2857;

    // 0x1426eb716: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1426eb732: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1426eb741: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1426eb750: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1426eb777: mov r8, rcx
    r8 = v3034;

    // 0x1426eb77a: mov r9, rcx
    r9 = v3034;

    // 0x1426eb77d: xor r8, rdi
    r8 = v3036;

    // 0x1426eb784: mov rcx, r8
    rcx = v3049;

    // 0x1426eb78b: mov rsi, r8
    rsi = v3049;

    // 0x1426eb7a6: mov r8, r9
    r8 = v3040;

    // 0x1426eb7a9: mov r10, r9
    r10 = v3040;

    // 0x1426eb7ac: xor r8, rdi
    r8 = v3089;

    // 0x1426eb7b3: mov rcx, r8
    rcx = v3102;

    // 0x1426eb7ba: mov r9, r8
    r9 = v3102;

    // 0x1426eb7d8: mov r8, r10
    r8 = v3093;

    // 0x1426eb7db: mov r14, r10
    r14 = v3093;

    // 0x1426eb7e2: xor r8, rdi
    r8 = v3149;

    // 0x1426eb7e9: mov rcx, r8
    rcx = v3173;

    // 0x1426eb7f0: mov r10, r8
    r10 = v3173;

    // 0x1426eb80e: mov rsi, r9
    rsi = v3138;

    // 0x1426eb839: mov r15, r9
    r15 = v3260;

    // 0x1426eb853: or r11, rcx
    r11 = v3204;

    // 0x1426eb864: xor r14, r11
    r14 = v3309;

    // 0x1426eb86b: mov rcx, r14
    rcx = v3318;

    // 0x1426eb879: mov r12, r14
    r12 = v3318;

    // 0x1426eb8ae: imul rcx, r11
    rcx = v3397;

    // 0x1426eb8b2: mov rbx, r11
    rbx = v3390;

    // 0x1426eb8c2: imul rdi, qword ptr [rbp - 0x78]
    rdi = v3424;

    // 0x1426eb8db: mov rax, r15
    rax = v3275;

    // 0x1426eb915: mov rax, qword ptr [rbp - 0x10]
    rax = v2980;

    // 0x1426eb919: mov r12, rax
    r12 = v3529;

    // 0x1426eb91c: xor r12, r15
    r12 = v3527;

    // 0x1426eb923: mov rcx, r12
    rcx = v3540;

    // 0x1426eb92a: mov rsi, r12
    rsi = v3540;

    // 0x1426eb931: shr rsi, cl
    rsi = v3555;

    // 0x1426eb941: mov rdx, rax
    rdx = v3529;

    // 0x1426eb944: xor rdx, r12
    rdx = v3576;

    // 0x1426eb94b: mov rcx, rdx
    rcx = v3587;

    // 0x1426eb952: mov r13, rdx
    r13 = v3587;

    // 0x1426eb967: imul r10, rbx
    r10 = v3492;

    // 0x1426eb989: mov rbx, rax
    rbx = v3529;

    // 0x1426eb98c: mov r12, rax
    r12 = v3529;

    // 0x1426eb98f: xor r12, rdx
    r12 = v3654;

    // 0x1426eb996: mov rcx, r12
    rcx = v3667;

    // 0x1426eb99d: mov r13, r12
    r13 = v3667;

    // 0x1426eb9d0: xor rbx, rdx
    rbx = v3737;

    // 0x1426eb9d7: mov rcx, rbx
    rcx = v3746;

    // 0x1426eb9de: mov r13, rbx
    r13 = v3746;

    // 0x1426eba1e: imul r14, rax
    r14 = v3519;

    // 0x1426eba22: mov rsi, rax
    rsi = v3845;

    // 0x1426eba3c: mov r13, qword ptr [rbp - 0x78]
    r13 = v2887;

    // 0x1426eba4e: mov r11, qword ptr [rbp - 0x28]
    r11 = v2859;

    // 0x1426eba6c: mov rbx, rdi
    rbx = v3934;

    // 0x1426eba95: sub rdx, rcx
    rdx = v3973;

    // 0x1426ebaa9: add r10, rcx
    r10 = v3999;

    // 0x1426ebab0: add r10, rdi
    r10 = v4007;

    // 0x1426ebad2: mov rdx, r9
    rdx = v4040;

    // 0x1426ebaf2: mov rdi, r9
    rdi = v4040;

    // 0x1426ebb05: imul rax, qword ptr [rbp - 0x48]
    rax = v4060;

    // 0x1426ebb0d: imul r10, rsi
    r10 = v4089;

    // 0x1426ebb3e: mov r10, r12
    r10 = v4029;

    // 0x1426ebb41: xor r10, rdx
    r10 = v4156;

    // 0x1426ebb48: mov rcx, r10
    rcx = v4167;

    // 0x1426ebb4f: mov rdi, r10
    rdi = v4167;

    // 0x1426ebb77: mov rsi, r12
    rsi = v4029;

    // 0x1426ebb7a: xor rsi, rdx
    rsi = v4217;

    // 0x1426ebb81: mov rcx, rsi
    rcx = v4228;

    // 0x1426ebb88: mov r10, rsi
    r10 = v4228;

    // 0x1426ebb9d: mov r9, r13
    r9 = v3895;

    // 0x1426ebbc7: mov rsi, r12
    rsi = v4029;

    // 0x1426ebbca: xor rsi, rdx
    rsi = v4309;

    // 0x1426ebbd1: mov rcx, rsi
    rcx = v4320;

    // 0x1426ebbd8: mov rdi, rsi
    rdi = v4320;

    // 0x1426ebc0e: mov rsi, r12
    rsi = v4029;

    // 0x1426ebc11: xor rsi, r13
    rsi = v4393;

    // 0x1426ebc18: mov rcx, rsi
    rcx = v4404;

    // 0x1426ebc1f: mov rdi, rsi
    rdi = v4404;

    // 0x1426ebc57: imul r15, r13
    r15 = v4198;

    // 0x1426ebc61: sub r14, r8
    r14 = v4500;

    // 0x1426ebc75: add rax, r8
    rax = v4526;

    // 0x1426ebc78: mov r8, qword ptr [rbp - 0x70]
    r8 = v3934;

    // 0x1426ebc80: add rax, rcx
    rax = v4534;

    // 0x1426ebcb4: mov rbx, r9
    rbx = v4272;

    // 0x1426ebcb7: imul rsi, r9
    rsi = v4595;

    // 0x1426ebcc8: mov r14, r11
    r14 = v3903;

    // 0x1426ebcf6: add rax, rdi
    rax = v4664;

    // 0x1426ebd0a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3093;

    // 0x1426ebd0e: xor rsi, rdx
    rsi = v4695;

    // 0x1426ebd15: mov rcx, rsi
    rcx = v4706;

    // 0x1426ebd1c: mov rdi, rsi
    rdi = v4706;

    // 0x1426ebd31: mov rax, rdi
    rax = v4746;

    // 0x1426ebd45: mov rdx, r12
    rdx = v4029;

    // 0x1426ebd48: xor rdx, rsi
    rdx = v4766;

    // 0x1426ebd4f: mov rcx, rdx
    rcx = v4777;

    // 0x1426ebd56: mov r8, rdx
    r8 = v4777;

    // 0x1426ebd6d: mov rdi, r12
    rdi = v4029;

    // 0x1426ebd70: xor rdi, rdx
    rdi = v4813;

    // 0x1426ebd77: mov rcx, rdi
    rcx = v4824;

    // 0x1426ebd7e: mov r11, rdi
    r11 = v4824;

    // 0x1426ebda0: imul r9, qword ptr [rbp - 0x48]
    r9 = v4870;

    // 0x1426ebdbb: imul rsi, rax
    rsi = v4904;

    // 0x1426ebde4: mov rdi, r12
    rdi = v4029;

    // 0x1426ebde7: mov r15, r12
    r15 = v4029;

    // 0x1426ebdea: xor rdi, rdx
    rdi = v4949;

    // 0x1426ebdf1: mov rcx, rdi
    rcx = v4962;

    // 0x1426ebdf8: mov r11, rdi
    r11 = v4962;

    // 0x1426ebe0d: mov r12, rbx
    r12 = v4603;

    // 0x1426ebe35: mov r11, r15
    r11 = v4953;

    // 0x1426ebe3c: xor r11, rdx
    r11 = v5046;

    // 0x1426ebe43: mov rcx, r11
    rcx = v5068;

    // 0x1426ebe4a: mov rbx, r11
    rbx = v5068;

    // 0x1426ebe7b: mov rbx, rax
    rbx = v5136;

    // 0x1426ebe88: mov r11, r15
    r11 = v4953;

    // 0x1426ebe8b: xor r11, rdx
    r11 = v5145;

    // 0x1426ebe92: mov rcx, r11
    rcx = v5156;

    // 0x1426ebe99: mov rax, r11
    rax = v5156;

    // 0x1426ebebd: mov rcx, rax
    rcx = v5214;

    // 0x1426ebeda: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2980;

    // 0x1426ebede: xor rdi, rdx
    rdi = v5260;

    // 0x1426ebee5: mov rcx, rdi
    rcx = v5271;

    // 0x1426ebeec: mov rax, rdi
    rax = v5271;

    // 0x1426ebf0c: add r15, rsi
    r15 = v5232;

    // 0x1426ebf1c: mov r14, qword ptr [rbp - 0x80]
    r14 = v2831;

    // 0x1426ebf20: mov rdi, r14
    rdi = v5351;

    // 0x1426ebf23: xor rdi, rdx
    rdi = t1;

    // 0x1426ebf26: imul rdi, rdx
    rdi = t2;

    // 0x1426ebf2a: mov rcx, rdi
    rcx = v5362;

    // 0x1426ebf2d: shr rcx, 0x3c
    rcx = t3;

    // 0x1426ebf31: mov r8, rdi
    r8 = v5362;

    // 0x1426ebf34: shr r8, 0x20
    r8 = t4;

    // 0x1426ebf38: shr r8, cl
    r8 = t5;

    // 0x1426ebf48: xor r8, rdi
    r8 = t6;

    // 0x1426ebf4b: imul r8, rdx
    r8 = t7;

    // 0x1426ebf59: mov rdx, r14
    rdx = v5351;

    // 0x1426ebf5c: xor rdx, rax
    rdx = t8;

    // 0x1426ebf5f: imul rdx, rax
    rdx = t9;

    // 0x1426ebf63: mov rcx, rdx
    rcx = v5423;

    // 0x1426ebf66: shr rcx, 0x3c
    rcx = t10;

    // 0x1426ebf6a: mov rdi, rdx
    rdi = v5423;

    // 0x1426ebf6d: shr rdi, 0x20
    rdi = t11;

    // 0x1426ebf71: shr rdi, cl
    rdi = t12;

    // 0x1426ebf74: xor rdi, rdx
    rdi = t13;

    // 0x1426ebf77: imul rdi, rax
    rdi = t14;

    // 0x1426ebf7b: xor rdi, r8
    rdi = t15;

    // 0x1426ebf88: xor rax, rdi
    rax = t16;

    // 0x1426ebf95: mov r9, r14
    r9 = v5351;

    // 0x1426ebf98: xor r9, rdi
    r9 = t17;

    // 0x1426ebf9b: imul r9, rdi
    r9 = t18;

    // 0x1426ebf9f: mov rcx, r9
    rcx = v5490;

    // 0x1426ebfa2: shr rcx, 0x3c
    rcx = t19;

    // 0x1426ebfa6: mov rdx, r9
    rdx = v5490;

    // 0x1426ebfa9: shr rdx, 0x20
    rdx = t20;

    // 0x1426ebfad: shr rdx, cl
    rdx = t21;

    // 0x1426ebfb0: xor rdx, r9
    rdx = t22;

    // 0x1426ebfb3: imul rdx, rdi
    rdx = t23;

    // 0x1426ebfb7: xor rdx, r8
    rdx = t24;

    // 0x1426ebfc4: mov r9, r14
    r9 = v5351;

    // 0x1426ebfc7: xor r9, rdi
    r9 = t25;

    // 0x1426ebfca: imul r9, rdi
    r9 = t26;

    // 0x1426ebfce: mov rcx, r9
    rcx = v5548;

    // 0x1426ebfd1: shr rcx, 0x3c
    rcx = t27;

    // 0x1426ebfd5: mov r11, r9
    r11 = v5548;

    // 0x1426ebfd8: shr r11, 0x20
    r11 = t28;

    // 0x1426ebfdc: shr r11, cl
    r11 = t29;

    // 0x1426ebfe9: xor rcx, rdx
    rcx = t30;

    // 0x1426ebfec: or rcx, rax
    rcx = t31;

    // 0x1426ebfef: xor r11, r9
    r11 = t32;

    // 0x1426ebff2: imul r11, rdi
    r11 = t33;

    // 0x1426ebff6: xor r11, r8
    r11 = t34;

    // 0x1426ec003: xor r9, r11
    r9 = t35;

    // 0x1426ec006: mov rax, qword ptr [rbp - 0x20]
    rax = v3845;

    // 0x1426ec011: imul rsi, rax
    rsi = v5393;

    // 0x1426ec015: mov r12, qword ptr [rbp - 0x70]
    r12 = v3934;

    // 0x1426ec03d: or r9, rcx
    r9 = t36;

    // 0x1426ec040: sete dil
    rdi = t37;

    // 0x1426ec052: mov rbx, r14
    rbx = v5351;

    // 0x1426ec055: xor rbx, r11
    rbx = t38;

    // 0x1426ec058: imul rbx, r11
    rbx = t39;

    // 0x1426ec05c: mov rcx, rbx
    rcx = v5715;

    // 0x1426ec05f: shr rcx, 0x3c
    rcx = t40;

    // 0x1426ec063: mov r9, rbx
    r9 = v5715;

    // 0x1426ec066: shr r9, 0x20
    r9 = t41;

    // 0x1426ec06a: shr r9, cl
    r9 = t42;

    // 0x1426ec06d: xor r9, rbx
    r9 = t43;

    // 0x1426ec070: imul r9, r11
    r9 = t44;

    // 0x1426ec074: xor r9, r8
    r9 = t45;

    // 0x1426ec077: sub r9, r15
    r9 = t46;

    // 0x1426ec07a: sub r9, rsi
    r9 = t47;

    // 0x1426ec07d: sub r9, rdx
    r9 = v5770;

    // 0x1426ec08a: mov r11, qword ptr [rbp - 0x68]
    r11 = v4953;

    // 0x1426ec08e: xor r11, r8
    r11 = v5786;

    // 0x1426ec095: mov rcx, r11
    rcx = v5797;

    // 0x1426ec09c: mov rbx, r11
    rbx = v5797;

    // 0x1426ec0b0: add rcx, r9
    rcx = t48;

    // 0x1426ec0c4: mov r8, rbx
    r8 = v5847;

    // 0x1426ec0cd: mov r9, r12
    r9 = v5644;

    // 0x1426ec0d7: sub r8, rdx
    r8 = v5875;

    // 0x1426ec0da: sub r8, rcx
    r8 = v5896;

    // 0x1426ec0f1: add rax, rdx
    rax = v5922;

    // 0x1426ec0f4: add rax, rcx
    rax = v5930;

    // 0x1426ec10b: add rcx, rsi
    rcx = v5948;

    // 0x1426ec112: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5185;

    // 0x1426ec116: or rbx, qword ptr [rbp - 0x20]
    rbx = v5622;

    // 0x1426ec11a: mov rax, qword ptr [rbp - 0x28]
    rax = v2859;

    // 0x1426ec126: mov rax, qword ptr [rbp - 0x58]
    rax = v3951;

    // 0x1426ec12d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x1426ec131: sub rdx, rax
    rdx = v6023;

    // 0x1426ec134: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3390;

    // 0x1426ec138: mov rcx, rsi
    rcx = v6033;

    // 0x1426ec13b: imul rcx, rdx
    rcx = v6025;

    // 0x1426ec13f: add rax, rcx
    rax = v6037;

    // 0x1426ec142: mov r15, r14
    r15 = v5351;

    // 0x1426ec145: sub r15, rax
    r15 = t49;

    // 0x1426ec148: mov r11, qword ptr [rbp - 0x30]
    r11 = v4884;

    // 0x1426ec14c: imul r15, r11
    r15 = v6051;

    // 0x1426ec150: add rcx, r15
    rcx = t50;

    // 0x1426ec153: sub rdx, rcx
    rdx = t51;

    // 0x1426ec156: imul rdx, rbx
    rdx = v6073;

    // 0x1426ec15a: mov r8, rdx
    r8 = v6081;

    // 0x1426ec15d: mov rdx, rdi
    rdx = v5885;

    // 0x1426ec160: mov r12, qword ptr [rbp - 0x10]
    r12 = v5667;

    // 0x1426ec164: or rdx, r12
    rdx = v6089;

    // 0x1426ec167: mov rcx, r13
    rcx = v5956;

    // 0x1426ec16a: or rcx, rdx
    rcx = v6091;

    // 0x1426ec16d: mov r10, rdx
    r10 = v6091;

    // 0x1426ec174: mov r9, qword ptr [rbp - 0x68]
    r9 = v4953;

    // 0x1426ec178: mov rdx, r9
    rdx = v6120;

    // 0x1426ec17b: sub rdx, rax
    rdx = t52;

    // 0x1426ec17e: sub rdx, r15
    rdx = t53;

    // 0x1426ec181: sub rdx, r8
    rdx = t54;

    // 0x1426ec188: add r15, rax
    r15 = t55;

    // 0x1426ec18b: add r15, r8
    r15 = t56;

    // 0x1426ec18e: add r15, rdx
    r15 = v6160;

    // 0x1426ec198: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2818;

    // 0x1426ec19f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2993;

    // 0x1426ec1a6: sub rcx, rdx
    rcx = t57;

    // 0x1426ec1a9: mov rax, rsi
    rax = v6033;

    // 0x1426ec1ac: imul rax, rcx
    rax = v6191;

    // 0x1426ec1b0: mov rsi, rcx
    rsi = v6191;

    // 0x1426ec1b3: mov rcx, r9
    rcx = v6120;

    // 0x1426ec1b6: sub rcx, rdx
    rcx = t58;

    // 0x1426ec1b9: add rdx, rax
    rdx = t59;

    // 0x1426ec1bc: sub rcx, rax
    rcx = t60;

    // 0x1426ec1c2: imul rcx, r11
    rcx = v6225;

    // 0x1426ec1c6: add rdx, rcx
    rdx = t61;

    // 0x1426ec1c9: mov rax, rsi
    rax = v6233;

    // 0x1426ec1cc: sub rax, rcx
    rax = t62;

    // 0x1426ec1d3: mov rcx, rbx
    rcx = v5988;

    // 0x1426ec1d6: or rcx, r10
    rcx = v6274;

    // 0x1426ec1e0: or rcx, r13
    rcx = v6276;

    // 0x1426ec1e7: imul rax, rcx
    rax = v6255;

    // 0x1426ec1eb: add rax, rdx
    rax = t63;

    // 0x1426ec1f5: mov rdx, r12
    rdx = v6089;

    // 0x1426ec1f8: or rdx, r11
    rdx = v6059;

    // 0x1426ec1fb: or rdx, rdi
    rdx = v6337;

    // 0x1426ec1fe: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3093;

    // 0x1426ec202: sub r14, rcx
    r14 = v5351;

    // 0x1426ec208: or rdx, r13
    rdx = v6361;

    // 0x1426ec20f: imul r14, rdx
    r14 = v6353;

    // 0x1426ec213: add r14, rcx
    r14 = v6386;

    // 0x1426ec21a: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3006;

    // 0x1426ec221: mov ecx, r12d
    rcx = t64;

    // 0x1426ec224: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2844;

    // 0x1426ec22b: and ecx, r15d
    rcx = t65;

    // 0x1426ec22e: add ecx, ecx
    rcx = t66;

    // 0x1426ec230: lea r8d, [r12 + r15]
    r8 = t67;

    // 0x1426ec234: mov eax, r8d
    rax = t67;

    // 0x1426ec237: sub r8d, ecx
    r8 = t68;

    // 0x1426ec23a: mov rdx, r15
    rdx = v6414;

    // 0x1426ec23d: shr rdx, 0x1c
    rdx = t69;

    // 0x1426ec241: mov rcx, r12
    rcx = v6409;

    // 0x1426ec244: shr rcx, 0x1c
    rcx = t70;

    // 0x1426ec248: and ecx, edx
    rcx = t71;

    // 0x1426ec250: mov edi, r15d
    rdi = t72;

    // 0x1426ec253: and edi, r11d
    rdi = t73;

    // 0x1426ec256: and eax, r11d
    rax = t74;

    // 0x1426ec259: and r8d, r11d
    r8 = t75;

    // 0x1426ec25c: mov r13, r15
    r13 = v6414;

    // 0x1426ec25f: shr r13, 0x1d
    r13 = t76;

    // 0x1426ec263: mov r10, r12
    r10 = v6409;

    // 0x1426ec266: shr r10, 0x1d
    r10 = t77;

    // 0x1426ec26a: lea edx, [r10 + r13]
    rdx = t78;

    // 0x1426ec26e: and r13d, r11d
    r13 = t79;

    // 0x1426ec275: seta sil
    rsi = t80;

    // 0x1426ec27e: seta dil
    rdi = t81;

    // 0x1426ec282: add edx, esi
    rdx = t82;

    // 0x1426ec284: mov ebx, edx
    rbx = t82;

    // 0x1426ec286: and ebx, r11d
    rbx = t83;

    // 0x1426ec289: sub edx, ecx
    rdx = t84;

    // 0x1426ec28b: sub edx, edi
    rdx = t85;

    // 0x1426ec28d: mov r9d, edx
    r9 = t85;

    // 0x1426ec290: and r9d, r11d
    r9 = t86;

    // 0x1426ec293: shl rdx, 0x1d
    rdx = t87;

    // 0x1426ec297: or rdx, r8
    rdx = t88;

    // 0x1426ec29a: mov rax, r15
    rax = v6414;

    // 0x1426ec29d: shr rax, 0x39
    rax = t89;

    // 0x1426ec2a1: mov r8, r12
    r8 = v6409;

    // 0x1426ec2a4: shr r8, 0x39
    r8 = t90;

    // 0x1426ec2a8: and r8d, eax
    r8 = t91;

    // 0x1426ec2ab: mov r11, r12
    r11 = v6409;

    // 0x1426ec2ae: shr r11, 0x3a
    r11 = t92;

    // 0x1426ec2b2: mov rax, r15
    rax = v6414;

    // 0x1426ec2b5: shr rax, 0x3a
    rax = t93;

    // 0x1426ec2bc: seta r14b
    r14 = t94;

    // 0x1426ec2c0: add r10d, esi
    r10 = t95;

    // 0x1426ec2ca: sete r10b
    r10 = t96;

    // 0x1426ec2ce: and sil, r10b
    rsi = t97;

    // 0x1426ec2d1: or sil, r14b
    rsi = t98;

    // 0x1426ec2d7: seta bl
    rbx = t99;

    // 0x1426ec2da: add ecx, edi
    rcx = t100;

    // 0x1426ec2dc: neg ecx
    rcx = t101;

    // 0x1426ec2e4: sete cl
    rcx = t102;

    // 0x1426ec2e7: and dil, cl
    rdi = t103;

    // 0x1426ec2ea: or dil, bl
    rdi = t104;

    // 0x1426ec2ed: add dil, r8b
    rdi = t105;

    // 0x1426ec2f0: add al, r11b
    rax = t106;

    // 0x1426ec2f3: add al, sil
    rax = t107;

    // 0x1426ec2f6: sub al, dil
    rax = t108;

    // 0x1426ec303: and rcx, rdx
    rcx = t109;

    // 0x1426ec306: movzx eax, al
    rax = t110;

    // 0x1426ec309: shl rax, 0x3a
    rax = t111;

    // 0x1426ec30d: or rcx, rax
    rcx = t112;

    // 0x1426ec310: mov rsi, rcx
    rsi = v6815;

    // 0x1426ec313: mov rax, qword ptr [rbp - 0x28]
    rax = v2859;

    // 0x1426ec319: mov cl, byte ptr [rbp - 2]
    rcx = t113;

    // 0x1426ec31e: mov dl, byte ptr [rbp - 1]
    rdx = t114;

    // 0x1426ec321: or dl, cl
    rdx = t115;

    // 0x1426ec323: and dl, al
    rdx = t116;

    // 0x1426ec325: movzx eax, dl
    rax = t117;

    // 0x1426ec328: or eax, dword ptr [rbp - 0xb0]
    rax = t117;

    // 0x1426ec32e: mov r8, r15
    r8 = v6414;

    // 0x1426ec335: sub r8, rsi
    r8 = t118;

    // 0x1426ec338: imul r8, rax
    r8 = t119;

    // 0x1426ec33c: mov r14, qword ptr [rbp - 0x58]
    r14 = v3951;

    // 0x1426ec343: mov r9, r12
    r9 = v6409;

    // 0x1426ec346: or eax, r9d
    rax = t120;

    // 0x1426ec349: lea edi, [r14 + r12]
    rdi = t121;

    // 0x1426ec34d: mov ecx, edi
    rcx = t121;

    // 0x1426ec34f: sub edi, eax
    rdi = t122;

    // 0x1426ec351: add r8, rsi
    r8 = t123;

    // 0x1426ec359: mov esi, r9d
    rsi = t124;

    // 0x1426ec35c: and esi, eax
    rsi = t125;

    // 0x1426ec35e: and ecx, eax
    rcx = t126;

    // 0x1426ec360: and edi, eax
    rdi = t127;

    // 0x1426ec362: mov rdx, r12
    rdx = v6409;

    // 0x1426ec365: shr rdx, 0x1f
    rdx = t128;

    // 0x1426ec369: mov r11d, edx
    r11 = t129;

    // 0x1426ec36c: and r11d, eax
    r11 = t130;

    // 0x1426ec36f: mov r13, r14
    r13 = v6889;

    // 0x1426ec372: mov r15, r14
    r15 = v6889;

    // 0x1426ec379: lea r9d, [rdx + r13]
    r9 = t131;

    // 0x1426ec37d: or edx, r13d
    rdx = t132;

    // 0x1426ec384: seta bl
    rbx = t133;

    // 0x1426ec38c: seta r10b
    r10 = t134;

    // 0x1426ec390: add r9d, ebx
    r9 = t135;

    // 0x1426ec393: mov ecx, r9d
    rcx = t135;

    // 0x1426ec396: and ecx, eax
    rcx = t136;

    // 0x1426ec398: sub r9d, edx
    r9 = t137;

    // 0x1426ec39b: sub r9d, r10d
    r9 = t138;

    // 0x1426ec39e: and eax, r9d
    rax = t139;

    // 0x1426ec3a1: shl r9, 0x1f
    r9 = t140;

    // 0x1426ec3a5: or rdi, r9
    rdi = t141;

    // 0x1426ec3b0: mov rsi, r12
    rsi = v6409;

    // 0x1426ec3b3: shr rsi, 0x3e
    rsi = t142;

    // 0x1426ec3ba: or r9b, sil
    r9 = t143;

    // 0x1426ec3c0: seta r11b
    r11 = t144;

    // 0x1426ec3ce: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4548;

    // 0x1426ec3d5: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4676;

    // 0x1426ec3e0: add r13d, ebx
    r13 = t145;

    // 0x1426ec3ea: sete r12b
    r12 = t146;

    // 0x1426ec3ee: and bl, r12b
    rbx = t147;

    // 0x1426ec3f1: or bl, r11b
    rbx = t148;

    // 0x1426ec3f6: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x1426ec3fd: mov rax, qword ptr [rbp - 0x38]
    rax = v5967;

    // 0x1426ec405: mov rax, qword ptr [rbp - 0xd0]
    rax = v6168;

    // 0x1426ec411: mov rax, qword ptr [rbp - 0x88]
    rax = v6316;

    // 0x1426ec41d: mov rax, qword ptr [rbp - 0x80]
    rax = v6390;

    // 0x1426ec42e: seta al
    rax = t149;

    // 0x1426ec431: add edx, r10d
    rdx = t150;

    // 0x1426ec434: neg edx
    rdx = t151;

    // 0x1426ec43c: sete cl
    rcx = t152;

    // 0x1426ec43f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7089;

    // 0x1426ec443: add dl, sil
    rdx = t143;

    // 0x1426ec446: add dl, bl
    rdx = t153;

    // 0x1426ec448: and r10b, cl
    r10 = t154;

    // 0x1426ec44b: or r10b, al
    r10 = t155;

    // 0x1426ec44e: add r10b, r9b
    r10 = t156;

    // 0x1426ec451: sub dl, r10b
    rdx = t157;

    // 0x1426ec45e: and rax, rdi
    rax = t158;

    // 0x1426ec461: movzx ecx, dl
    rcx = t159;

    // 0x1426ec464: shl rcx, 0x3e
    rcx = t160;

    // 0x1426ec468: or rax, rcx
    rax = t161;

    // 0x1426ec479: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2967;

    // 0x1426ec480: sub rsi, rax
    rsi = t162;

    // 0x1426ec483: mov rdx, rsi
    rdx = v7372;

    // 0x1426ec486: mov rdi, rsi
    rdi = v7372;

    // 0x1426ec489: mov r14, qword ptr [rbp - 0x48]
    r14 = v3390;

    // 0x1426ec48d: imul rdx, r14
    rdx = v7380;

    // 0x1426ec495: sub rcx, rax
    rcx = t163;

    // 0x1426ec498: sub rcx, rdx
    rcx = t164;

    // 0x1426ec4a5: add rsi, rcx
    rsi = t165;

    // 0x1426ec4a8: sub rdi, rdx
    rdi = t166;

    // 0x1426ec4ab: lea rcx, [rdx + rax]
    rcx = t167;

    // 0x1426ec4af: mov r15, qword ptr [rbp - 0x30]
    r15 = v4884;

    // 0x1426ec4b3: imul rsi, r15
    rsi = v7416;

    // 0x1426ec4b7: add rcx, rsi
    rcx = t168;

    // 0x1426ec4ba: mov rdx, rdi
    rdx = v7424;

    // 0x1426ec4bd: sub rdx, rsi
    rdx = t169;

    // 0x1426ec4c0: imul rdx, qword ptr [rbp - 0x60]
    rdx = v7450;

    // 0x1426ec4c5: add rdx, rcx
    rdx = t170;

    // 0x1426ec4d0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6368;

    // 0x1426ec4d7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3006;

    // 0x1426ec4de: sub rcx, rax
    rcx = t171;

    // 0x1426ec4e1: imul rcx, rdx
    rcx = v7492;

    // 0x1426ec4e5: add rcx, rax
    rcx = t172;

    // 0x1426ec4fa: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2844;

    // 0x1426ec501: and rax, r10
    rax = t173;

    // 0x1426ec504: add rax, rax
    rax = t174;

    // 0x1426ec511: lea rcx, [r10 + rdx]
    rcx = t175;

    // 0x1426ec515: mov rsi, rcx
    rsi = v7544;

    // 0x1426ec518: sub rcx, rax
    rcx = t176;

    // 0x1426ec51b: mov r9, qword ptr [rbp - 0x120]
    r9 = v3019;

    // 0x1426ec522: mov r11, qword ptr [rbp - 0x68]
    r11 = v4953;

    // 0x1426ec526: sub r9, r11
    r9 = v7556;

    // 0x1426ec529: mov rax, r14
    rax = v7384;

    // 0x1426ec52c: imul rax, r9
    rax = v7560;

    // 0x1426ec53a: and rsi, rdi
    rsi = t177;

    // 0x1426ec53d: mov r8, r10
    r8 = v7525;

    // 0x1426ec540: shr r8, 0x26
    r8 = t178;

    // 0x1426ec544: shr r10, 0x25
    r10 = t179;

    // 0x1426ec548: and r10d, 0x1d4294b
    r10 = t180;

    // 0x1426ec552: adc r8d, 0
    r8 = t181;

    // 0x1426ec556: and rcx, rdi
    rcx = t182;

    // 0x1426ec55c: sbb r8d, r10d
    r8 = t183;

    // 0x1426ec55f: add r8d, 0xea14a5
    r8 = t184;

    // 0x1426ec566: shl r8, 0x26
    r8 = t185;

    // 0x1426ec56a: mov rdx, r11
    rdx = v7558;

    // 0x1426ec56d: add rdx, rax
    rdx = v7570;

    // 0x1426ec570: sub rcx, rdx
    rcx = t186;

    // 0x1426ec573: add rcx, r8
    rcx = t187;

    // 0x1426ec576: imul rcx, r15
    rcx = v7682;

    // 0x1426ec57a: add rax, rcx
    rax = t188;

    // 0x1426ec57d: sub r9, rax
    r9 = t189;

    // 0x1426ec580: add rcx, rdx
    rcx = t190;

    // 0x1426ec583: mov rax, r9
    rax = v7702;

    // 0x1426ec586: mov r11, qword ptr [rbp - 0x18]
    r11 = v5988;

    // 0x1426ec58a: imul rax, r11
    rax = v7718;

    // 0x1426ec58e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6822;

    // 0x1426ec592: sub rdx, rcx
    rdx = t191;

    // 0x1426ec595: sub rdx, rax
    rdx = t192;

    // 0x1426ec598: sub r9, rax
    r9 = t193;

    // 0x1426ec59b: add rcx, rax
    rcx = t194;

    // 0x1426ec59e: mov r10, qword ptr [rbp - 0x20]
    r10 = v6091;

    // 0x1426ec5a6: sub r9, rdx
    r9 = v7744;

    // 0x1426ec5a9: add rcx, rdx
    rcx = v7752;

    // 0x1426ec5ac: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5956;

    // 0x1426ec5b7: add rcx, r9
    rcx = v7774;

    // 0x1426ec5e8: mov r8, qword ptr [rbp - 0x78]
    r8 = v2887;

    // 0x1426ec62b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2792;

    // 0x1426ec6e7: imul rax, r14
    rax = v8175;

    // 0x1426ec6f5: imul rcx, r14
    rcx = v8181;

    // 0x1426ec706: imul rdx, r15
    rdx = v8189;

    // 0x1426ec71b: imul rdi, r11
    rdi = v8211;

    // 0x1426ec733: sub rcx, r8
    rcx = v8217;

    // 0x1426ec747: add rax, r8
    rax = v8275;

    // 0x1426ec74a: add rax, rcx
    rax = v8283;

    // 0x1426ec765: pop rbp
    rbp = v2057;

    // 0x142279a7e: mov rbp, rsp
    rbp = v8330;

    // 0x142279a88: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x142279a90: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142279ac6: mov r8, rdx
    r8 = v8395;

    // 0x142279af0: mov r11, r8
    r11 = v8397;

    // 0x142279b1b: mov rdi, rsi
    rdi = v8490;

    // 0x142279b30: add rdx, rax
    rdx = v8371;

    // 0x142279b33: mov rax, rsi
    rax = v8507;

    // 0x142279b5d: mov r8, rdi
    r8 = v8575;

    // 0x142279b74: sub rax, rcx
    rax = v8599;

    // 0x142279b8b: add rdx, rcx
    rdx = v8629;

    // 0x142279b8e: add rdx, rdi
    rdx = v8637;

    // 0x142279bbf: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142279bcb: mov rax, r9
    rax = v8700;

    // 0x142279bfb: add r9, rcx
    r9 = v8724;

    // 0x142279c2e: mov r13, r9
    r13 = v8743;

    // 0x142279c35: mov r11, r9
    r11 = v8743;

    // 0x142279c77: mov rcx, r9
    rcx = v8743;

    // 0x142279ce6: add rdi, r8
    rdi = v8666;

    // 0x142279ce9: mov rax, rcx
    rax = v9091;

    // 0x142279d0e: add rax, rcx
    rax = v9147;

    // 0x142279d11: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7192;

    // 0x142279d15: mov r15, qword ptr [rcx]
    r15 = v7194;

    // 0x142279d1f: mov rdi, qword ptr [rcx + 8]
    rdi = v7207;

    // 0x142279d2a: mov rdi, qword ptr [rcx + 0x30]
    rdi = v7220;

    // 0x142279d35: mov rdi, qword ptr [rcx + 0x50]
    rdi = v7233;

    // 0x142279d3d: mov rdi, qword ptr [rcx + 0x88]
    rdi = v6917;

    // 0x142279d48: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x142279d56: mov rdi, qword ptr [rcx + 0x150]
    rdi = v2403;

    // 0x142279d64: mov r12, qword ptr [rcx + 0x158]
    r12 = v7504;

    // 0x142279d6b: mov rdi, qword ptr [rcx + 0x170]
    rdi = v7788;

    // 0x142279d9f: mov r11, qword ptr [rbp - 0x40]
    r11 = v8367;

    // 0x142279da6: mov rcx, rsi
    rcx = v8507;

    // 0x142279db9: mov r14, qword ptr [rbp - 0x18]
    r14 = v8397;

    // 0x142279dc1: mov r8, qword ptr [rbp - 0x20]
    r8 = v8352;

    // 0x142279dc8: add rax, rdx
    rax = v9332;

    // 0x142279de6: mov rax, rsi
    rax = v8507;

    // 0x142279e00: add rdx, rcx
    rdx = v9385;

    // 0x142279e14: mov rax, rsi
    rax = v8507;

    // 0x142279e2e: add rdx, rcx
    rdx = v9445;

    // 0x142279e42: mov rax, rsi
    rax = v8507;

    // 0x142279e5c: add rdx, rcx
    rdx = v9505;

    // 0x142279e8a: add rcx, rax
    rcx = v9559;

    // 0x142279e9e: mov rsi, r10
    rsi = v9350;

    // 0x142279ea1: xor rsi, rax
    rsi = v9590;

    // 0x142279ea8: mov rcx, rsi
    rcx = v9601;

    // 0x142279eaf: mov rdx, rsi
    rdx = v9601;

    // 0x142279ec3: mov r8, r10
    r8 = v9350;

    // 0x142279ec6: xor r8, rdi
    r8 = v9630;

    // 0x142279ecd: mov rcx, r8
    rcx = v9641;

    // 0x142279ed4: mov r9, r8
    r9 = v9641;

    // 0x142279f06: mov rdi, r10
    rdi = v9350;

    // 0x142279f09: xor rdi, rsi
    rdi = v9709;

    // 0x142279f10: mov rcx, rdi
    rcx = v9720;

    // 0x142279f17: mov r8, rdi
    r8 = v9720;

    // 0x142279f42: mov r8, r10
    r8 = v9350;

    // 0x142279f4c: xor r8, rdi
    r8 = v9776;

    // 0x142279f53: mov rcx, r8
    rcx = v9798;

    // 0x142279f5a: mov r9, r8
    r9 = v9798;

    // 0x142279f8e: mov r8, r10
    r8 = v9350;

    // 0x142279f91: xor r8, rsi
    r8 = v9870;

    // 0x142279f98: mov rcx, r8
    rcx = v9881;

    // 0x142279f9f: mov r9, r8
    r9 = v9881;

    // 0x142279fcf: mov r8, qword ptr [rbp - 0x68]
    r8 = v8700;

    // 0x142279fd3: mov r9, r8
    r9 = v9949;

    // 0x142279fd6: xor r9, rsi
    r9 = v9947;

    // 0x142279fdd: mov rcx, r9
    rcx = v9960;

    // 0x142279fe4: mov rdx, r9
    rdx = v9960;

    // 0x14227a005: mov rdi, r8
    rdi = v9949;

    // 0x14227a008: mov r13, r8
    r13 = v9949;

    // 0x14227a00b: xor rdi, rsi
    rdi = v10011;

    // 0x14227a012: mov rcx, rdi
    rcx = v10024;

    // 0x14227a019: mov rax, rdi
    rax = v10024;

    // 0x14227a037: mov rdi, r8
    rdi = v9949;

    // 0x14227a03a: xor rdi, rsi
    rdi = v10071;

    // 0x14227a041: mov rcx, rdi
    rcx = v10082;

    // 0x14227a048: mov r9, rdi
    r9 = v10082;

    // 0x14227a076: mov r8, r11
    r8 = v9295;

    // 0x14227a08d: sub r10, rbx
    r10 = v10169;

    // 0x14227a0ab: mov r9, r13
    r9 = v10015;

    // 0x14227a0ae: xor r9, rsi
    r9 = v10200;

    // 0x14227a0b5: mov rcx, r9
    rcx = v10211;

    // 0x14227a0bc: mov r11, r9
    r11 = v10211;

    // 0x14227a0e5: mov r11, rdx
    r11 = v10282;

    // 0x14227a0f6: mov r9, r13
    r9 = v10015;

    // 0x14227a0f9: xor r9, rsi
    r9 = v10288;

    // 0x14227a100: mov rcx, r9
    rcx = v10299;

    // 0x14227a107: mov rdi, r9
    rdi = v10299;

    // 0x14227a10e: shr rdi, cl
    rdi = v10314;

    // 0x14227a114: mov r13, r11
    r13 = v10328;

    // 0x14227a12c: lea rax, [rbx + r15]
    rax = v9161;

    // 0x14227a134: add rbx, r10
    rbx = v10187;

    // 0x14227a137: mov rax, rdi
    rax = v10359;

    // 0x14227a13a: sub rax, rbx
    rax = v10398;

    // 0x14227a147: mov r15, qword ptr [rbp - 0x60]
    r15 = v9213;

    // 0x14227a14b: mov r9, r15
    r9 = v10410;

    // 0x14227a14e: xor r9, rsi
    r9 = t195;

    // 0x14227a151: imul r9, rsi
    r9 = t196;

    // 0x14227a155: mov rcx, r9
    rcx = v10421;

    // 0x14227a158: shr rcx, 0x3c
    rcx = t197;

    // 0x14227a15c: mov rdx, r9
    rdx = v10421;

    // 0x14227a15f: shr rdx, 0x20
    rdx = t198;

    // 0x14227a163: shr rdx, cl
    rdx = t199;

    // 0x14227a173: xor rdx, r9
    rdx = t200;

    // 0x14227a176: imul rdx, rsi
    rdx = t201;

    // 0x14227a184: mov r9, r15
    r9 = v10410;

    // 0x14227a187: xor r9, rsi
    r9 = t202;

    // 0x14227a18a: imul r9, rsi
    r9 = t203;

    // 0x14227a18e: mov rcx, r9
    rcx = v10482;

    // 0x14227a191: shr rcx, 0x3c
    rcx = t204;

    // 0x14227a195: mov rax, r9
    rax = v10482;

    // 0x14227a198: shr rax, 0x20
    rax = t205;

    // 0x14227a19c: shr rax, cl
    rax = t206;

    // 0x14227a19f: xor rax, r9
    rax = t207;

    // 0x14227a1a2: imul rax, rsi
    rax = t208;

    // 0x14227a1a6: xor rdx, rax
    rdx = t209;

    // 0x14227a1b3: mov r11, r15
    r11 = v10410;

    // 0x14227a1b6: xor r11, r9
    r11 = t210;

    // 0x14227a1b9: imul r11, r9
    r11 = t211;

    // 0x14227a1bd: mov rcx, r11
    rcx = v10540;

    // 0x14227a1c0: shr rcx, 0x3c
    rcx = t212;

    // 0x14227a1c4: mov rsi, r11
    rsi = v10540;

    // 0x14227a1c7: shr rsi, 0x20
    rsi = t213;

    // 0x14227a1cb: shr rsi, cl
    rsi = t214;

    // 0x14227a1d8: xor rcx, rdx
    rcx = t215;

    // 0x14227a1db: mov r14, rcx
    r14 = v10571;

    // 0x14227a1e5: xor rsi, r11
    rsi = t216;

    // 0x14227a1e8: imul rsi, r9
    rsi = t217;

    // 0x14227a1ec: xor rsi, rax
    rsi = t218;

    // 0x14227a1f9: mov r9, r15
    r9 = v10410;

    // 0x14227a1fc: xor r9, rdx
    r9 = t219;

    // 0x14227a1ff: imul r9, rdx
    r9 = t220;

    // 0x14227a203: mov rcx, r9
    rcx = v10620;

    // 0x14227a206: shr rcx, 0x3c
    rcx = t221;

    // 0x14227a20a: mov r11, r9
    r11 = v10620;

    // 0x14227a20d: shr r11, 0x20
    r11 = t222;

    // 0x14227a211: shr r11, cl
    r11 = t223;

    // 0x14227a21e: xor rcx, rsi
    rcx = t224;

    // 0x14227a221: mov rsi, rcx
    rsi = v10651;

    // 0x14227a22b: xor r11, r9
    r11 = t225;

    // 0x14227a22e: imul r11, rdx
    r11 = t226;

    // 0x14227a232: xor r11, rax
    r11 = t227;

    // 0x14227a23f: xor rcx, r11
    rcx = t228;

    // 0x14227a242: mov r11, rcx
    r11 = v10691;

    // 0x14227a24c: mov rdx, rdi
    rdx = v10452;

    // 0x14227a25a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8490;

    // 0x14227a263: add rbx, rdx
    rbx = v10713;

    // 0x14227a270: sub r13, rbx
    r13 = v10747;

    // 0x14227a281: mov rcx, rsi
    rcx = v10658;

    // 0x14227a284: or rcx, r14
    rcx = t229;

    // 0x14227a289: or rcx, r11
    rcx = t230;

    // 0x14227a28c: sete dl
    rdx = t231;

    // 0x14227a28f: mov r8, rdx
    r8 = v10797;

    // 0x14227a29c: xor r15, rdx
    r15 = t232;

    // 0x14227a29f: imul r15, rdx
    r15 = t233;

    // 0x14227a2a3: mov rcx, r15
    rcx = v10810;

    // 0x14227a2a6: shr rcx, 0x3c
    rcx = t234;

    // 0x14227a2aa: mov rsi, r15
    rsi = v10810;

    // 0x14227a2ad: shr rsi, 0x20
    rsi = t235;

    // 0x14227a2b1: shr rsi, cl
    rsi = t236;

    // 0x14227a2b7: mov rdi, r8
    rdi = v10839;

    // 0x14227a2be: xor rsi, r15
    rsi = t237;

    // 0x14227a2c1: imul rsi, rdx
    rsi = t238;

    // 0x14227a2c5: xor rsi, rax
    rsi = t239;

    // 0x14227a2c8: sub rsi, rbx
    rsi = v10870;

    // 0x14227a2cb: sub rsi, r13
    rsi = v10877;

    // 0x14227a2d8: mov r14, r12
    r14 = v9252;

    // 0x14227a2db: xor r14, rax
    r14 = t240;

    // 0x14227a2de: imul r14, rax
    r14 = t241;

    // 0x14227a2e2: mov rcx, r14
    rcx = v10904;

    // 0x14227a2e5: shr rcx, 0x3c
    rcx = t242;

    // 0x14227a2e9: mov r11, r14
    r11 = v10904;

    // 0x14227a2ec: shr r11, 0x20
    r11 = t243;

    // 0x14227a2f0: shr r11, cl
    r11 = t244;

    // 0x14227a2fd: add r8, rsi
    r8 = t245;

    // 0x14227a30c: add rcx, rbx
    rcx = v10739;

    // 0x14227a319: sub r9, rcx
    r9 = v10968;

    // 0x14227a31c: xor r11, r14
    r11 = t246;

    // 0x14227a31f: imul r11, rax
    r11 = t247;

    // 0x14227a32d: mov rdi, r12
    rdi = v9252;

    // 0x14227a330: xor r12, r14
    r12 = t248;

    // 0x14227a333: imul r12, r14
    r12 = t249;

    // 0x14227a337: mov rcx, r12
    rcx = v11000;

    // 0x14227a33a: shr rcx, 0x3c
    rcx = t250;

    // 0x14227a33e: mov rdx, r12
    rdx = v11000;

    // 0x14227a341: shr rdx, 0x20
    rdx = t251;

    // 0x14227a345: shr rdx, cl
    rdx = t252;

    // 0x14227a348: xor rdx, r12
    rdx = t253;

    // 0x14227a34b: imul rdx, r14
    rdx = t254;

    // 0x14227a34f: xor r11, rdx
    r11 = t255;

    // 0x14227a35c: mov rax, rdi
    rax = v10991;

    // 0x14227a35f: xor rax, r14
    rax = t256;

    // 0x14227a362: imul rax, r14
    rax = t257;

    // 0x14227a366: mov rcx, rax
    rcx = v11058;

    // 0x14227a369: shr rcx, 0x3c
    rcx = t258;

    // 0x14227a36d: mov r12, rax
    r12 = v11058;

    // 0x14227a370: shr r12, 0x20
    r12 = t259;

    // 0x14227a374: shr r12, cl
    r12 = t260;

    // 0x14227a381: xor rcx, r11
    rcx = t261;

    // 0x14227a384: xor r12, rax
    r12 = t262;

    // 0x14227a387: imul r12, r14
    r12 = t263;

    // 0x14227a38b: xor r12, rdx
    r12 = t264;

    // 0x14227a398: xor rax, r12
    rax = t265;

    // 0x14227a39b: mov r15, qword ptr [rbp - 0x40]
    r15 = v8367;

    // 0x14227a3a2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8575;

    // 0x14227a3b5: or rax, rcx
    rax = t266;

    // 0x14227a3b8: sete r12b
    r12 = t267;

    // 0x14227a3c6: mov r11, rdi
    r11 = v10991;

    // 0x14227a3cd: xor r11, rax
    r11 = t268;

    // 0x14227a3d0: imul r11, rax
    r11 = t269;

    // 0x14227a3d4: mov rcx, r11
    rcx = v11184;

    // 0x14227a3d7: shr rcx, 0x3c
    rcx = t270;

    // 0x14227a3db: mov r14, r11
    r14 = v11184;

    // 0x14227a3de: shr r14, 0x20
    r14 = t271;

    // 0x14227a3e2: shr r14, cl
    r14 = t272;

    // 0x14227a3e5: and r12b, sil
    r12 = t273;

    // 0x14227a3e8: xor r14, r11
    r14 = t274;

    // 0x14227a3eb: imul r14, rax
    r14 = t275;

    // 0x14227a3ef: xor r14, rdx
    r14 = t276;

    // 0x14227a409: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9393;

    // 0x14227a41f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9453;

    // 0x14227a435: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9513;

    // 0x14227a445: sete cl
    rcx = t277;

    // 0x14227a44e: mov r11, rcx
    r11 = v11294;

    // 0x14227a45b: xor rdi, rsi
    rdi = t278;

    // 0x14227a45e: imul rdi, rsi
    rdi = t279;

    // 0x14227a462: mov rcx, rdi
    rcx = v11312;

    // 0x14227a465: shr rcx, 0x3c
    rcx = t280;

    // 0x14227a469: mov r12, rdi
    r12 = v11312;

    // 0x14227a46c: shr r12, 0x20
    r12 = t281;

    // 0x14227a470: shr r12, cl
    r12 = t282;

    // 0x14227a473: xor r12, rdi
    r12 = t283;

    // 0x14227a476: imul r12, rsi
    r12 = t284;

    // 0x14227a47a: xor r12, rdx
    r12 = t285;

    // 0x14227a47d: sub r12, rbx
    r12 = v11352;

    // 0x14227a480: sub r12, r13
    r12 = v11359;

    // 0x14227a483: sub r12, r8
    r12 = v11367;

    // 0x14227a486: sub r12, r9
    r12 = v11375;

    // 0x14227a493: add rax, r12
    rax = t286;

    // 0x14227a496: add r10, qword ptr [rbp - 0x18]
    r10 = v10377;

    // 0x14227a49a: add r10, qword ptr [rbp - 0x88]
    r10 = v11401;

    // 0x14227a4a1: add r10, qword ptr [rbp - 0x78]
    r10 = v11409;

    // 0x14227a4a5: add r10, r9
    r10 = v11417;

    // 0x14227a4b5: mov rsi, r11
    rsi = v11301;

    // 0x14227a4bc: add r13, rax
    r13 = v11435;

    // 0x14227a4c9: mov r11, r15
    r11 = v11123;

    // 0x14227a4dc: mov rdi, rax
    rdi = v11470;

    // 0x14227a4df: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9174;

    // 0x14227a4e6: sub rdi, rcx
    rdi = t287;

    // 0x14227a4e9: mov rdx, rsi
    rdx = v11443;

    // 0x14227a4ec: mov r10, rsi
    r10 = v11443;

    // 0x14227a4f3: mov r8, qword ptr [rbp - 0x50]
    r8 = v11136;

    // 0x14227a4f7: or rdx, r8
    rdx = v11505;

    // 0x14227a4fe: add rdi, rcx
    rdi = v11480;

    // 0x14227a501: mov r12, qword ptr [rbp - 0xe0]
    r12 = v9226;

    // 0x14227a508: mov r9, r12
    r9 = v11526;

    // 0x14227a50b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9187;

    // 0x14227a512: sub r9, rcx
    r9 = t288;

    // 0x14227a519: add r9, rcx
    r9 = v11530;

    // 0x14227a51c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10839;

    // 0x14227a520: or rbx, qword ptr [rbp - 0x90]
    rbx = v10757;

    // 0x14227a52b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9200;

    // 0x14227a52f: sub rcx, r14
    rcx = v11572;

    // 0x14227a532: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10151;

    // 0x14227a536: or rsi, r8
    rsi = v11505;

    // 0x14227a539: or rsi, qword ptr [rbp - 0x58]
    rsi = v10328;

    // 0x14227a53d: or rsi, rbx
    rsi = v11554;

    // 0x14227a540: or rsi, r10
    rsi = v11492;

    // 0x14227a547: add rcx, r14
    rcx = v11286;

    // 0x14227a54e: mov r15, qword ptr [rbp - 0x60]
    r15 = v9213;

    // 0x14227a552: mov r8, qword ptr [rbp - 0x30]
    r8 = v11269;

    // 0x14227a556: sub r15, r8
    r15 = v11635;

    // 0x14227a55d: add r15, r8
    r15 = v11637;

    // 0x14227a560: mov r8, qword ptr [rbp - 0x68]
    r8 = v8700;

    // 0x14227a564: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9091;

    // 0x14227a56b: sub r10, r8
    r10 = v11661;

    // 0x14227a572: add r10, r8
    r10 = v11659;

    // 0x14227a575: mov r14, r10
    r14 = v11675;

    // 0x14227a578: mov r8, qword ptr [rbp - 0x98]
    r8 = v10691;

    // 0x14227a57f: or r8, qword ptr [rbp - 0xa0]
    r8 = t289;

    // 0x14227a58b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9267;

    // 0x14227a592: sub r12, rcx
    r12 = t290;

    // 0x14227a595: mov r11, r12
    r11 = v11700;

    // 0x14227a59f: or r8, qword ptr [rbp - 0xa8]
    r8 = t291;

    // 0x14227a5b0: mov r12, qword ptr [rbp - 0xd0]
    r12 = v9571;

    // 0x14227a5bb: mov r12, qword ptr [rbp - 0x70]
    r12 = v7192;

    // 0x14227a5cd: mov rdi, qword ptr [rbp - 0x48]
    rdi = v11616;

    // 0x14227a5e6: setne dil
    rdi = t292;

    // 0x14227a5ea: or dil, r10b
    rdi = t293;

    // 0x14227a5ed: and dil, bl
    rdi = t294;

    // 0x14227a5f0: movzx edi, dil
    rdi = t295;

    // 0x14227a5f4: or rdi, rdx
    rdi = v11820;

    // 0x14227a5f7: imul rdi, r11
    rdi = t296;

    // 0x14227a5fb: add rdi, rcx
    rdi = t297;

    // 0x14227a606: mov rdi, qword ptr [rbp - 0x100]
    rdi = v9239;

    // 0x14227a60d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9350;

    // 0x14227a614: sub rdi, rcx
    rdi = v11852;

    // 0x14227a61b: add rdi, rcx
    rdi = v11854;

    // 0x14227a626: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10991;

    // 0x14227a62a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11252;

    // 0x14227a62e: sub rdi, rcx
    rdi = v11887;

    // 0x14227a635: add rdi, rcx
    rdi = v11889;

    // 0x14227a640: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9254;

    // 0x14227a647: sub rax, rsi
    rax = t298;

    // 0x14227a64e: add rax, rsi
    rax = v11922;

    // 0x14227a659: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9161;

    // 0x14227a660: sub rdx, r8
    rdx = v11955;

    // 0x14227a677: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10151;

    // 0x14227a67f: add r8, rax
    r8 = v11985;

    // 0x14227a682: sub rdx, rax
    rdx = v11975;

    // 0x14227a692: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10328;

    // 0x14227a69a: add rax, r8
    rax = v11989;

    // 0x14227a6d2: mov r8, qword ptr [rbp - 0x110]
    r8 = v8354;

    // 0x14227a6e8: or rdi, rcx
    rdi = v11983;

    // 0x14227a711: add rdx, rdi
    rdx = v12120;

    // 0x14227a719: sub rdi, rdx
    rdi = v12116;

    // 0x14227a726: add rsi, rdi
    rsi = v12142;

    // 0x14227a72e: sub rdi, rsi
    rdi = v12134;

    // 0x14227a731: mov rcx, rdi
    rcx = v12156;

    // 0x14227a73e: add rdi, rcx
    rdi = v12166;

    // 0x14227a746: add rax, r8
    rax = v12072;

    // 0x14227a749: add rax, rdx
    rax = v12180;

    // 0x14227a74c: add rax, rsi
    rax = v12188;

    // 0x14227a74f: add rax, rdi
    rax = v12196;

    // 0x14227a769: pop rbp
    rbp = v8325;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v12051;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v12082;

    // 0x14038d65a: mov rsp, r12
    rsp = v11732;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t299;
    zmm0 = t300;
    zmm0 = t301;
    zmm0 = t302;
    zmm0 = t303;
    zmm0 = t304;
    zmm0 = t305;

    // 0x14038d691: mov r12, rsp
    r12 = v13047;

    // 0x142279a7e: mov rbp, rsp
    rbp = v13139;

    // 0x142279a9f: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v13100;

    // 0x142279ac6: mov r8, rdx
    r8 = v13204;

    // 0x142279aec: imul rdx, r8
    rdx = v13243;

    // 0x142279af0: mov r11, r8
    r11 = v13206;

    // 0x142279b1b: mov rdi, rsi
    rdi = v13299;

    // 0x142279b33: mov rax, rsi
    rax = v13316;

    // 0x142279b46: imul rcx, rdi
    rcx = v13355;

    // 0x142279b5d: mov r8, rdi
    r8 = v13384;

    // 0x142279b8e: add rdx, rdi
    rdx = v13446;

    // 0x142279bcb: mov rax, r9
    rax = v13509;

    // 0x142279bfb: add r9, rcx
    r9 = v13533;

    // 0x142279bfe: imul rdi, r11
    rdi = v13501;

    // 0x142279c2e: mov r13, r9
    r13 = v13552;

    // 0x142279c35: mov r11, r9
    r11 = v13552;

    // 0x142279c77: mov rcx, r9
    rcx = v13552;

    // 0x142279ce9: mov rax, rcx
    rax = v13900;

    // 0x142279d0e: add rax, rcx
    rax = v13948;

    // 0x142279d11: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13056;

    // 0x142279d15: mov r15, qword ptr [rcx]
    r15 = v13079;

    // 0x142279d1f: mov rdi, qword ptr [rcx + 8]
    rdi = v11518;

    // 0x142279d2a: mov rdi, qword ptr [rcx + 0x30]
    rdi = v11544;

    // 0x142279d48: mov rdi, qword ptr [rcx + 0x100]
    rdi = v11833;

    // 0x142279d6b: mov rdi, qword ptr [rcx + 0x170]
    rdi = v11936;

    // 0x142279d9f: mov r11, qword ptr [rbp - 0x40]
    r11 = v13176;

    // 0x142279da6: mov rcx, rsi
    rcx = v13316;

    // 0x142279db9: mov r14, qword ptr [rbp - 0x18]
    r14 = v13206;

    // 0x142279dbd: imul rdx, r14
    rdx = v14125;

    // 0x142279dc1: mov r8, qword ptr [rbp - 0x20]
    r8 = v13161;

    // 0x142279dd5: mov r10, qword ptr [rcx + rax]
    r10 = v13960;

    // 0x142279de6: mov rax, rsi
    rax = v13316;

    // 0x142279df9: imul rcx, r14
    rcx = v14182;

    // 0x142279e14: mov rax, rsi
    rax = v13316;

    // 0x142279e27: imul rcx, r14
    rcx = v14242;

    // 0x142279e42: mov rax, rsi
    rax = v13316;

    // 0x142279e55: imul rcx, r14
    rcx = v14302;

    // 0x142279e86: imul rax, r14
    rax = v14360;

    // 0x142279e9e: mov rsi, r10
    rsi = v14159;

    // 0x142279ea8: mov rcx, rsi
    rcx = v14410;

    // 0x142279eaf: mov rdx, rsi
    rdx = v14410;

    // 0x142279ec3: mov r8, r10
    r8 = v14159;

    // 0x142279ecd: mov rcx, r8
    rcx = v14450;

    // 0x142279ed4: mov r9, r8
    r9 = v14450;

    // 0x142279f06: mov rdi, r10
    rdi = v14159;

    // 0x142279f10: mov rcx, rdi
    rcx = v14529;

    // 0x142279f17: mov r8, rdi
    r8 = v14529;

    // 0x142279f42: mov r8, r10
    r8 = v14159;

    // 0x142279f53: mov rcx, r8
    rcx = v14607;

    // 0x142279f5a: mov r9, r8
    r9 = v14607;

    // 0x142279f8e: mov r8, r10
    r8 = v14159;

    // 0x142279f98: mov rcx, r8
    rcx = v14690;

    // 0x142279f9f: mov r9, r8
    r9 = v14690;

    // 0x142279fcf: mov r8, qword ptr [rbp - 0x68]
    r8 = v13509;

    // 0x142279fd3: mov r9, r8
    r9 = v14758;

    // 0x142279fd6: xor r9, rsi
    r9 = v14756;

    // 0x142279fdd: mov rcx, r9
    rcx = v14769;

    // 0x142279fe4: mov rdx, r9
    rdx = v14769;

    // 0x14227a005: mov rdi, r8
    rdi = v14758;

    // 0x14227a008: mov r13, r8
    r13 = v14758;

    // 0x14227a00b: xor rdi, rsi
    rdi = v14820;

    // 0x14227a012: mov rcx, rdi
    rcx = v14833;

    // 0x14227a019: mov rax, rdi
    rax = v14833;

    // 0x14227a037: mov rdi, r8
    rdi = v14758;

    // 0x14227a03a: xor rdi, rsi
    rdi = v14880;

    // 0x14227a041: mov rcx, rdi
    rcx = v14891;

    // 0x14227a048: mov r9, rdi
    r9 = v14891;

    // 0x14227a076: mov r8, r11
    r8 = v14104;

    // 0x14227a08d: sub r10, rbx
    r10 = v14978;

    // 0x14227a097: imul r10, rsi
    r10 = v14988;

    // 0x14227a0ab: mov r9, r13
    r9 = v14824;

    // 0x14227a0ae: xor r9, rsi
    r9 = v15009;

    // 0x14227a0b5: mov rcx, r9
    rcx = v15020;

    // 0x14227a0bc: mov r11, r9
    r11 = v15020;

    // 0x14227a0e5: mov r11, rdx
    r11 = v15091;

    // 0x14227a0f6: mov r9, r13
    r9 = v14824;

    // 0x14227a0f9: xor r9, rsi
    r9 = v15097;

    // 0x14227a100: mov rcx, r9
    rcx = v15108;

    // 0x14227a107: mov rdi, r9
    rdi = v15108;

    // 0x14227a10e: shr rdi, cl
    rdi = v15123;

    // 0x14227a114: mov r13, r11
    r13 = v15137;

    // 0x14227a12c: lea rax, [rbx + r15]
    rax = v13970;

    // 0x14227a134: add rbx, r10
    rbx = v14996;

    // 0x14227a137: mov rax, rdi
    rax = v15168;

    // 0x14227a147: mov r15, qword ptr [rbp - 0x60]
    r15 = v14022;

    // 0x14227a14b: mov r9, r15
    r9 = v15219;

    // 0x14227a14e: xor r9, rsi
    r9 = v15217;

    // 0x14227a155: mov rcx, r9
    rcx = v15230;

    // 0x14227a15c: mov rdx, r9
    rdx = v15230;

    // 0x14227a184: mov r9, r15
    r9 = v15219;

    // 0x14227a187: xor r9, rsi
    r9 = v15280;

    // 0x14227a18e: mov rcx, r9
    rcx = v15291;

    // 0x14227a195: mov rax, r9
    rax = v15291;

    // 0x14227a1b3: mov r11, r15
    r11 = v15219;

    // 0x14227a1b6: xor r11, r9
    r11 = v15338;

    // 0x14227a1bd: mov rcx, r11
    rcx = v15349;

    // 0x14227a1c4: mov rsi, r11
    rsi = v15349;

    // 0x14227a1db: mov r14, rcx
    r14 = v15380;

    // 0x14227a1f9: mov r9, r15
    r9 = v15219;

    // 0x14227a1fc: xor r9, rdx
    r9 = v15418;

    // 0x14227a203: mov rcx, r9
    rcx = v15429;

    // 0x14227a20a: mov r11, r9
    r11 = v15429;

    // 0x14227a221: mov rsi, rcx
    rsi = v15460;

    // 0x14227a242: mov r11, rcx
    r11 = v15500;

    // 0x14227a24c: mov rdx, rdi
    rdx = v15261;

    // 0x14227a25a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13299;

    // 0x14227a263: add rbx, rdx
    rbx = v15199;

    // 0x14227a27d: imul r13, rcx
    r13 = v15558;

    // 0x14227a281: mov rcx, rsi
    rcx = v15467;

    // 0x14227a28f: mov r8, rdx
    r8 = v15606;

    // 0x14227a29c: xor r15, rdx
    r15 = v15610;

    // 0x14227a2a3: mov rcx, r15
    rcx = v15619;

    // 0x14227a2aa: mov rsi, r15
    rsi = v15619;

    // 0x14227a2b7: mov rdi, r8
    rdi = v15648;

    // 0x14227a2d8: mov r14, r12
    r14 = v14061;

    // 0x14227a2db: xor r14, rax
    r14 = v15702;

    // 0x14227a2e2: mov rcx, r14
    rcx = v15713;

    // 0x14227a2e9: mov r11, r14
    r11 = v15713;

    // 0x14227a304: lea rcx, [r8 + r13]
    rcx = v15579;

    // 0x14227a32d: mov rdi, r12
    rdi = v14061;

    // 0x14227a330: xor r12, r14
    r12 = v15798;

    // 0x14227a337: mov rcx, r12
    rcx = v15809;

    // 0x14227a33e: mov rdx, r12
    rdx = v15809;

    // 0x14227a35c: mov rax, rdi
    rax = v15800;

    // 0x14227a35f: xor rax, r14
    rax = v15856;

    // 0x14227a366: mov rcx, rax
    rcx = v15867;

    // 0x14227a36d: mov r12, rax
    r12 = v15867;

    // 0x14227a39b: mov r15, qword ptr [rbp - 0x40]
    r15 = v13176;

    // 0x14227a3a2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v13384;

    // 0x14227a3c6: mov r11, rdi
    r11 = v15800;

    // 0x14227a3cd: xor r11, rax
    r11 = v15971;

    // 0x14227a3d4: mov rcx, r11
    rcx = v15993;

    // 0x14227a3db: mov r14, r11
    r14 = v15993;

    // 0x14227a409: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14202;

    // 0x14227a40d: mov rax, qword ptr [rax + rcx]
    rax = v13960;

    // 0x14227a41f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14262;

    // 0x14227a423: mov rax, qword ptr [rax + rcx]
    rax = v13960;

    // 0x14227a435: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v14322;

    // 0x14227a43c: mov r14, qword ptr [rax + rcx]
    r14 = v13960;

    // 0x14227a44e: mov r11, rcx
    r11 = v16103;

    // 0x14227a45b: xor rdi, rsi
    rdi = v16112;

    // 0x14227a462: mov rcx, rdi
    rcx = v16121;

    // 0x14227a469: mov r12, rdi
    r12 = v16121;

    // 0x14227a483: sub r12, r8
    r12 = v16176;

    // 0x14227a486: sub r12, r9
    r12 = v16184;

    // 0x14227a49a: add r10, qword ptr [rbp - 0x88]
    r10 = v16210;

    // 0x14227a4a5: add r10, r9
    r10 = v16226;

    // 0x14227a4b5: mov rsi, r11
    rsi = v16110;

    // 0x14227a4bc: add r13, rax
    r13 = v16244;

    // 0x14227a4c9: mov r11, r15
    r11 = v15932;

    // 0x14227a4dc: mov rdi, rax
    rdi = v16279;

    // 0x14227a4df: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v13983;

    // 0x14227a4e6: sub rdi, rcx
    rdi = t306;

    // 0x14227a4e9: mov rdx, rsi
    rdx = v16252;

    // 0x14227a4ec: mov r10, rsi
    r10 = v16252;

    // 0x14227a4f3: mov r8, qword ptr [rbp - 0x50]
    r8 = v15945;

    // 0x14227a4f7: or rdx, r8
    rdx = v16314;

    // 0x14227a4fe: add rdi, rcx
    rdi = v16289;

    // 0x14227a501: mov r12, qword ptr [rbp - 0xe0]
    r12 = v14035;

    // 0x14227a508: mov r9, r12
    r9 = v16335;

    // 0x14227a50b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v13996;

    // 0x14227a512: sub r9, rcx
    r9 = t307;

    // 0x14227a519: add r9, rcx
    r9 = v16339;

    // 0x14227a51c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v15648;

    // 0x14227a520: or rbx, qword ptr [rbp - 0x90]
    rbx = v15566;

    // 0x14227a52b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14009;

    // 0x14227a532: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14960;

    // 0x14227a536: or rsi, r8
    rsi = v16391;

    // 0x14227a539: or rsi, qword ptr [rbp - 0x58]
    rsi = v16393;

    // 0x14227a540: or rsi, r10
    rsi = v16407;

    // 0x14227a543: imul rcx, rsi
    rcx = v16383;

    // 0x14227a54e: mov r15, qword ptr [rbp - 0x60]
    r15 = v14022;

    // 0x14227a552: mov r8, qword ptr [rbp - 0x30]
    r8 = v16078;

    // 0x14227a559: imul r15, rsi
    r15 = v16448;

    // 0x14227a560: mov r8, qword ptr [rbp - 0x68]
    r8 = v13509;

    // 0x14227a564: mov r10, qword ptr [rbp - 0xf8]
    r10 = v13900;

    // 0x14227a56b: sub r10, r8
    r10 = v16470;

    // 0x14227a572: add r10, r8
    r10 = v16468;

    // 0x14227a575: mov r14, r10
    r14 = v16484;

    // 0x14227a578: mov r8, qword ptr [rbp - 0x98]
    r8 = v15500;

    // 0x14227a58b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v14076;

    // 0x14227a592: sub r12, rcx
    r12 = v16335;

    // 0x14227a595: mov r11, r12
    r11 = v16509;

    // 0x14227a5b0: mov r12, qword ptr [rbp - 0xd0]
    r12 = v14380;

    // 0x14227a5b7: mov r8, qword ptr [r8 + r12]
    r8 = v13960;

    // 0x14227a5bb: mov r12, qword ptr [rbp - 0x70]
    r12 = v13056;

    // 0x14227a5cd: mov rdi, qword ptr [rbp - 0x48]
    rdi = v16425;

    // 0x14227a5f4: or rdi, rdx
    rdi = v16316;

    // 0x14227a5fb: add rdi, rcx
    rdi = v16507;

    // 0x14227a606: mov rdi, qword ptr [rbp - 0x100]
    rdi = v14048;

    // 0x14227a60d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v14159;

    // 0x14227a617: imul rdi, rsi
    rdi = v16663;

    // 0x14227a626: mov rdi, qword ptr [rbp - 0x80]
    rdi = v15800;

    // 0x14227a62a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16061;

    // 0x14227a631: imul rdi, rsi
    rdi = v16698;

    // 0x14227a640: mov rsi, qword ptr [rbp - 0x108]
    rsi = v14063;

    // 0x14227a647: sub rax, rsi
    rax = t308;

    // 0x14227a64e: add rax, rsi
    rax = v16729;

    // 0x14227a659: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13970;

    // 0x14227a677: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14960;

    // 0x14227a67b: imul rax, rcx
    rax = v16774;

    // 0x14227a692: mov rdi, qword ptr [rbp - 0x58]
    rdi = v15137;

    // 0x14227a69a: add rax, r8
    rax = v16796;

    // 0x14227a6d2: mov r8, qword ptr [rbp - 0x110]
    r8 = v13163;

    // 0x14227a6e8: or rdi, rcx
    rdi = v16790;

    // 0x14227a6f5: imul rax, rdi
    rax = v16915;

    // 0x14227a703: imul rdi, rcx
    rdi = v16921;

    // 0x14227a714: imul rdx, qword ptr [rbp - 0x10]
    rdx = v16929;

    // 0x14227a72e: sub rdi, rsi
    rdi = v16941;

    // 0x14227a731: mov rcx, rdi
    rcx = v16963;

    // 0x14227a74c: add rax, rsi
    rax = v16995;

    // 0x14227a74f: add rax, rdi
    rax = v17003;

    // 0x14227a769: pop rbp
    rbp = v12238;

    // 0x1403f1602: mov rsp, r12
    rsp = v16541;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16327;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16353;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v16576;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16460;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7462;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16492;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16640;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v16675;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16710;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16743;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f1612: ret
    rsp = 0x7fff001ff080;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t316;
    *(uint8_t*)0x7fff001fee76 = t317;
    *(uint8_t*)0x7fff001fee75 = t318;
    *(uint8_t*)0x7fff001fee74 = t319;
    *(uint8_t*)0x7fff001fee73 = t320;
    *(uint8_t*)0x7fff001fee72 = t321;
    *(uint8_t*)0x7fff001fee71 = t322;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t323;
    *(uint8_t*)0x7fff001fee96 = t324;
    *(uint8_t*)0x7fff001fee95 = t325;
    *(uint8_t*)0x7fff001fee94 = t326;
    *(uint8_t*)0x7fff001fee93 = t327;
    *(uint8_t*)0x7fff001fee92 = t328;
    *(uint8_t*)0x7fff001fee91 = t329;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t330;
    *(uint8_t*)0x7fff001feece = t331;
    *(uint8_t*)0x7fff001feecd = t332;
    *(uint8_t*)0x7fff001feecc = t333;
    *(uint8_t*)0x7fff001feecb = t334;
    *(uint8_t*)0x7fff001feeca = t335;
    *(uint8_t*)0x7fff001feec9 = t336;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t337;
    *(uint8_t*)0x7fff001fee26 = t338;
    *(uint8_t*)0x7fff001fee25 = t339;
    *(uint8_t*)0x7fff001fee24 = t340;
    *(uint8_t*)0x7fff001fee23 = t341;
    *(uint8_t*)0x7fff001fee22 = t342;
    *(uint8_t*)0x7fff001fee21 = t343;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t344;
    *(uint8_t*)0x7fff001fef2e = t345;
    *(uint8_t*)0x7fff001fef2d = t346;
    *(uint8_t*)0x7fff001fef2c = t347;
    *(uint8_t*)0x7fff001fef2b = t348;
    *(uint8_t*)0x7fff001fef2a = t349;
    *(uint8_t*)0x7fff001fef29 = t350;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t351;
    *(uint8_t*)0x7fff001fef3e = t352;
    *(uint8_t*)0x7fff001fef3d = t353;
    *(uint8_t*)0x7fff001fef3c = t354;
    *(uint8_t*)0x7fff001fef3b = t355;
    *(uint8_t*)0x7fff001fef3a = t356;
    *(uint8_t*)0x7fff001fef39 = t357;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t358;
    *(uint8_t*)0x7fff001fef46 = t359;
    *(uint8_t*)0x7fff001fef45 = t360;
    *(uint8_t*)0x7fff001fef44 = t361;
    *(uint8_t*)0x7fff001fef43 = t362;
    *(uint8_t*)0x7fff001fef42 = t363;
    *(uint8_t*)0x7fff001fef41 = t364;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t365;
    *(uint8_t*)0x7fff001fef66 = t366;
    *(uint8_t*)0x7fff001fef65 = t367;
    *(uint8_t*)0x7fff001fef64 = t368;
    *(uint8_t*)0x7fff001fef63 = t369;
    *(uint8_t*)0x7fff001fef62 = t370;
    *(uint8_t*)0x7fff001fef61 = t371;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t372;
    *(uint8_t*)0x7fff001fef96 = t373;
    *(uint8_t*)0x7fff001fef95 = t374;
    *(uint8_t*)0x7fff001fef94 = t375;
    *(uint8_t*)0x7fff001fef93 = t376;
    *(uint8_t*)0x7fff001fef92 = t377;
    *(uint8_t*)0x7fff001fef91 = t378;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t379;
    *(uint8_t*)0x7fff001fef9e = t380;
    *(uint8_t*)0x7fff001fef9d = t381;
    *(uint8_t*)0x7fff001fef9c = t382;
    *(uint8_t*)0x7fff001fef9b = t383;
    *(uint8_t*)0x7fff001fef9a = t384;
    *(uint8_t*)0x7fff001fef99 = t385;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t386;
    *(uint8_t*)0x7fff001fefb6 = t387;
    *(uint8_t*)0x7fff001fefb5 = t388;
    *(uint8_t*)0x7fff001fefb4 = t389;
    *(uint8_t*)0x7fff001fefb3 = t390;
    *(uint8_t*)0x7fff001fefb2 = t391;
    *(uint8_t*)0x7fff001fefb1 = t392;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140395ef5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14163b9bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14163b9cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426eb667: push rbp
    *(uint8_t*)0x7fff001fee37 = t365;
    *(uint8_t*)0x7fff001fee36 = t366;
    *(uint8_t*)0x7fff001fee35 = t367;
    *(uint8_t*)0x7fff001fee34 = t368;
    *(uint8_t*)0x7fff001fee33 = t369;
    *(uint8_t*)0x7fff001fee32 = t370;
    *(uint8_t*)0x7fff001fee31 = t371;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426eb676: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1426eb682: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t393;
    *(uint8_t*)0x7fff001fedd6 = t394;
    *(uint8_t*)0x7fff001fedd5 = t395;
    *(uint8_t*)0x7fff001fedd4 = t396;
    *(uint8_t*)0x7fff001fedd3 = t397;
    *(uint8_t*)0x7fff001fedd2 = t398;
    *(uint8_t*)0x7fff001fedd1 = t399;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1426eb68b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t400;
    *(uint8_t*)0x7fff001fedae = t401;
    *(uint8_t*)0x7fff001fedad = t402;
    *(uint8_t*)0x7fff001fedac = t403;
    *(uint8_t*)0x7fff001fedab = t404;
    *(uint8_t*)0x7fff001fedaa = t405;
    *(uint8_t*)0x7fff001feda9 = t406;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x1426eb697: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t407;
    *(uint8_t*)0x7fff001fedb6 = t408;
    *(uint8_t*)0x7fff001fedb5 = t409;
    *(uint8_t*)0x7fff001fedb4 = t410;
    *(uint8_t*)0x7fff001fedb3 = t411;
    *(uint8_t*)0x7fff001fedb2 = t412;
    *(uint8_t*)0x7fff001fedb1 = t413;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x1426eb6a3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t414;
    *(uint8_t*)0x7fff001fed76 = t415;
    *(uint8_t*)0x7fff001fed75 = t416;
    *(uint8_t*)0x7fff001fed74 = t417;
    *(uint8_t*)0x7fff001fed73 = t418;
    *(uint8_t*)0x7fff001fed72 = t419;
    *(uint8_t*)0x7fff001fed71 = t420;
    *(uint64_t*)0x7fff001fed70 = v2844;

    // 0x1426eb6d3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1469f6b263fa7c78;

    // 0x1426eb6dc: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2887;

    // 0x1426eb705: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2932;

    // 0x1426eb71e: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t421;
    *(uint8_t*)0x7fff001fed1e = t422;
    *(uint8_t*)0x7fff001fed1d = t423;
    *(uint8_t*)0x7fff001fed1c = t424;
    *(uint8_t*)0x7fff001fed1b = t425;
    *(uint8_t*)0x7fff001fed1a = t426;
    *(uint8_t*)0x7fff001fed19 = t427;
    *(uint64_t*)0x7fff001fed18 = v2967;

    // 0x1426eb72e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2980;

    // 0x1426eb73a: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t428;
    *(uint8_t*)0x7fff001fed2e = t429;
    *(uint8_t*)0x7fff001fed2d = t430;
    *(uint8_t*)0x7fff001fed2c = t431;
    *(uint8_t*)0x7fff001fed2b = t432;
    *(uint8_t*)0x7fff001fed2a = t433;
    *(uint8_t*)0x7fff001fed29 = t434;
    *(uint64_t*)0x7fff001fed28 = v2993;

    // 0x1426eb749: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v3006;

    // 0x1426eb758: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t442;
    *(uint8_t*)0x7fff001fed16 = t443;
    *(uint8_t*)0x7fff001fed15 = t444;
    *(uint8_t*)0x7fff001fed14 = t445;
    *(uint8_t*)0x7fff001fed13 = t446;
    *(uint8_t*)0x7fff001fed12 = t447;
    *(uint8_t*)0x7fff001fed11 = t448;
    *(uint64_t*)0x7fff001fed10 = v3019;

    // 0x1426eb7de: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3093;

    // 0x1426eb811: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3138;

    // 0x1426eb83c: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2957;

    // 0x1426eb872: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1426eb897: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426eb8b5: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3390;

    // 0x1426eb8d4: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2859;

    // 0x1426eb978: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426eb9b1: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3616;

    // 0x1426eb9bf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426eba01: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426eba07: mov dword ptr [rbp - 0xa4], edx
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1426eba14: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1426eba25: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3845;

    // 0x1426eba52: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf2f4c4c074f18535;

    // 0x1426eba65: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf2f4c4c074f18536;

    // 0x1426eba6f: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3934;

    // 0x1426eba81: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3951;

    // 0x1426ebbaf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ebbb7: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1426ebbf8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ebbfe: mov dword ptr [rbp - 0x9c], edx
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1426ebc43: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ebc4e: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x1426ebc83: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4548;

    // 0x1426ebcf9: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4676;

    // 0x1426ebd34: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v4746;

    // 0x1426ebdaa: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4884;

    // 0x1426ebdce: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x47f123c2f257ac97;

    // 0x1426ebdd4: mov dword ptr [rbp - 0x94], eax
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1426ebe1f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x420a24c07c684265;

    // 0x1426ebe25: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1426ebe38: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v4953;

    // 0x1426ebe68: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x63c943b549b52e55;

    // 0x1426ebe73: mov dword ptr [rbp - 0x8c], ecx
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1426ebea5: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5185;

    // 0x1426ebeb3: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v5214;

    // 0x1426ebf01: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5311;

    // 0x1426ec00d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5622;

    // 0x1426ec033: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5667;

    // 0x1426ec044: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t449;
    *(uint8_t*)0x7fff001fee2f = t449;

    // 0x1426ec0bd: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v5847;

    // 0x1426ec10e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5967;

    // 0x1426ec170: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6091;

    // 0x1426ec191: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t450;
    *(uint8_t*)0x7fff001fed66 = t451;
    *(uint8_t*)0x7fff001fed65 = t452;
    *(uint8_t*)0x7fff001fed64 = t453;
    *(uint8_t*)0x7fff001fed63 = t454;
    *(uint8_t*)0x7fff001fed62 = t455;
    *(uint8_t*)0x7fff001fed61 = t456;
    *(uint64_t*)0x7fff001fed60 = v6168;

    // 0x1426ec1cf: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5988;

    // 0x1426ec1d9: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v5956;

    // 0x1426ec1e3: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6294;

    // 0x1426ec1ee: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t457;
    *(uint8_t*)0x7fff001fedae = t458;
    *(uint8_t*)0x7fff001fedad = t459;
    *(uint8_t*)0x7fff001fedac = t460;
    *(uint8_t*)0x7fff001fedab = t461;
    *(uint8_t*)0x7fff001fedaa = t462;
    *(uint8_t*)0x7fff001feda9 = t463;
    *(uint64_t*)0x7fff001feda8 = v6316;

    // 0x1426ec20b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6368;

    // 0x1426ec216: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t464;
    *(uint8_t*)0x7fff001fedb6 = t465;
    *(uint8_t*)0x7fff001fedb5 = t466;
    *(uint8_t*)0x7fff001fedb4 = t467;
    *(uint8_t*)0x7fff001fedb3 = t468;
    *(uint8_t*)0x7fff001fedb2 = t469;
    *(uint8_t*)0x7fff001fedb1 = t470;
    *(uint64_t*)0x7fff001fedb0 = v6390;

    // 0x1426ec221: mov ecx, r12d
    *(bytes<0>*)<sym> = t471;

    // 0x1426ec22b: and ecx, r15d
    *(bytes<0>*)<sym> = t472;

    // 0x1426ec22e: add ecx, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x1426ec230: lea r8d, [r12 + r15]
    *(bytes<0>*)<sym> = t474;

    // 0x1426ec237: sub r8d, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x1426ec248: and ecx, edx
    *(bytes<0>*)<sym> = t476;

    // 0x1426ec250: mov edi, r15d
    *(bytes<0>*)<sym> = t477;

    // 0x1426ec253: and edi, r11d
    *(bytes<0>*)<sym> = t478;

    // 0x1426ec256: and eax, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x1426ec259: and r8d, r11d
    *(bytes<0>*)<sym> = t480;

    // 0x1426ec26a: lea edx, [r10 + r13]
    *(bytes<0>*)<sym> = t481;

    // 0x1426ec26e: and r13d, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x1426ec273: cmp edi, eax
    *(bytes<0>*)<sym> = t483;

    // 0x1426ec27b: cmp r8d, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1426ec282: add edx, esi
    *(bytes<0>*)<sym> = t485;

    // 0x1426ec286: and ebx, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x1426ec289: sub edx, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x1426ec28b: sub edx, edi
    *(bytes<0>*)<sym> = t488;

    // 0x1426ec290: and r9d, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x1426ec2a8: and r8d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x1426ec2b9: cmp r13d, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x1426ec2c0: add r10d, esi
    *(bytes<0>*)<sym> = t492;

    // 0x1426ec2c3: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t493;

    // 0x1426ec2d4: cmp r9d, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x1426ec2da: add ecx, edi
    *(bytes<0>*)<sym> = t495;

    // 0x1426ec2dc: neg ecx
    *(bytes<0>*)<sym> = t496;

    // 0x1426ec2de: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t497;

    // 0x1426ec306: movzx eax, al
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x1426ec325: movzx eax, dl
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x1426ec331: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t502;
    *(uint8_t*)0x7fff001fedf6 = t503;
    *(uint8_t*)0x7fff001fedf5 = t504;
    *(uint8_t*)0x7fff001fedf4 = t505;
    *(uint8_t*)0x7fff001fedf3 = t506;
    *(uint8_t*)0x7fff001fedf2 = t507;
    *(uint8_t*)0x7fff001fedf1 = t508;
    *(uint64_t*)0x7fff001fedf0 = v6822;

    // 0x1426ec346: or eax, r9d
    *(bytes<0>*)<sym> = t509;

    // 0x1426ec349: lea edi, [r14 + r12]
    *(bytes<0>*)<sym> = t471;

    // 0x1426ec34f: sub edi, eax
    *(bytes<0>*)<sym> = t510;

    // 0x1426ec359: mov esi, r9d
    *(bytes<0>*)<sym> = t509;

    // 0x1426ec35c: and esi, eax
    *(bytes<0>*)<sym> = t511;

    // 0x1426ec35e: and ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x1426ec360: and edi, eax
    *(bytes<0>*)<sym> = t513;

    // 0x1426ec369: mov r11d, edx
    *(bytes<0>*)<sym> = t514;

    // 0x1426ec36c: and r11d, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1426ec379: lea r9d, [rdx + r13]
    *(bytes<0>*)<sym> = t514;

    // 0x1426ec37d: or edx, r13d
    *(bytes<0>*)<sym> = t514;

    // 0x1426ec382: cmp esi, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x1426ec38a: cmp edi, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1426ec390: add r9d, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x1426ec396: and ecx, eax
    *(bytes<0>*)<sym> = t519;

    // 0x1426ec398: sub r9d, edx
    *(bytes<0>*)<sym> = t520;

    // 0x1426ec39b: sub r9d, r10d
    *(bytes<0>*)<sym> = t521;

    // 0x1426ec39e: and eax, r9d
    *(bytes<0>*)<sym> = t522;

    // 0x1426ec3ac: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v7089;

    // 0x1426ec3bd: cmp r11d, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1426ec3dc: mov qword ptr [r12 + r15], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x23;
    *(uint8_t*)0x7fff001fed09 = 0xcb;
    *(uint64_t*)0x7fff001fed08 = v7139;

    // 0x1426ec3e0: add r13d, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x1426ec3e3: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = t525;

    // 0x1426ec3f4: cmp eax, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x1426ec401: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7194;

    // 0x1426ec40c: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t527;
    *(uint8_t*)0x7fff001fee4e = t528;
    *(uint8_t*)0x7fff001fee4d = t529;
    *(uint8_t*)0x7fff001fee4c = t530;
    *(uint8_t*)0x7fff001fee4b = t531;
    *(uint8_t*)0x7fff001fee4a = t532;
    *(uint8_t*)0x7fff001fee49 = t533;
    *(uint64_t*)0x7fff001fee48 = v7207;

    // 0x1426ec418: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t534;
    *(uint8_t*)0x7fff001fee76 = t535;
    *(uint8_t*)0x7fff001fee75 = t536;
    *(uint8_t*)0x7fff001fee74 = t537;
    *(uint8_t*)0x7fff001fee73 = t538;
    *(uint8_t*)0x7fff001fee72 = t539;
    *(uint8_t*)0x7fff001fee71 = t540;
    *(uint64_t*)0x7fff001fee70 = v7220;

    // 0x1426ec421: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t541;
    *(uint8_t*)0x7fff001fee96 = t542;
    *(uint8_t*)0x7fff001fee95 = t543;
    *(uint8_t*)0x7fff001fee94 = t544;
    *(uint8_t*)0x7fff001fee93 = t545;
    *(uint8_t*)0x7fff001fee92 = t546;
    *(uint8_t*)0x7fff001fee91 = t547;
    *(uint64_t*)0x7fff001fee90 = v7233;

    // 0x1426ec426: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t548;
    *(uint8_t*)0x7fff001feece = t549;
    *(uint8_t*)0x7fff001feecd = t550;
    *(uint8_t*)0x7fff001feecc = t551;
    *(uint8_t*)0x7fff001feecb = t552;
    *(uint8_t*)0x7fff001feeca = t553;
    *(uint8_t*)0x7fff001feec9 = t554;
    *(uint64_t*)0x7fff001feec8 = v6917;

    // 0x1426ec431: add edx, r10d
    *(bytes<0>*)<sym> = t555;

    // 0x1426ec434: neg edx
    *(bytes<0>*)<sym> = t556;

    // 0x1426ec436: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t557;

    // 0x1426ec461: movzx ecx, dl
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x1426ec4c8: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t560;
    *(uint8_t*)0x7fff001fef2e = t561;
    *(uint8_t*)0x7fff001fef2d = t562;
    *(uint8_t*)0x7fff001fef2c = t563;
    *(uint8_t*)0x7fff001fef2b = t564;
    *(uint8_t*)0x7fff001fef2a = t565;
    *(uint8_t*)0x7fff001fef29 = t566;
    *(uint64_t*)0x7fff001fef28 = v7462;

    // 0x1426ec4e8: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t567;
    *(uint8_t*)0x7fff001fef9e = t568;
    *(uint8_t*)0x7fff001fef9d = t569;
    *(uint8_t*)0x7fff001fef9c = t570;
    *(uint8_t*)0x7fff001fef9b = t571;
    *(uint8_t*)0x7fff001fef9a = t572;
    *(uint8_t*)0x7fff001fef99 = t573;
    *(uint64_t*)0x7fff001fef98 = v7504;

    // 0x1426ec548: and r10d, 0x1d4294b
    *(bytes<0>*)<sym> = t574;

    // 0x1426ec54f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t575;

    // 0x1426ec552: adc r8d, 0
    *(bytes<0>*)<sym> = t576;

    // 0x1426ec559: cmp rsi, rcx
    *(bytes<0>*)<sym> = t577;

    // 0x1426ec55c: sbb r8d, r10d
    *(bytes<0>*)<sym> = t578;

    // 0x1426ec55f: add r8d, 0xea14a5
    *(bytes<0>*)<sym> = t579;

    // 0x1426ec5ba: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t580;
    *(uint8_t*)0x7fff001fefb6 = t581;
    *(uint8_t*)0x7fff001fefb5 = t582;
    *(uint8_t*)0x7fff001fefb4 = t583;
    *(uint8_t*)0x7fff001fefb3 = t584;
    *(uint8_t*)0x7fff001fefb2 = t585;
    *(uint8_t*)0x7fff001fefb1 = t586;
    *(uint64_t*)0x7fff001fefb0 = v7788;

    // 0x1426ec619: mov dword ptr [r12 + 0x198], ecx
    *(uint32_t*)0x7fff001fefd8 = 0x3e0f15f9;

    // 0x1426ec648: mov dword ptr [r12 + 0x19c], ecx
    *(uint32_t*)0x7fff001fefdc = 0x61f95c9d;

    // 0x1426ec6af: mov dword ptr [r12 + 0x1a0], edi
    *(uint32_t*)0x7fff001fefe0 = 0x365be441;

    // 0x1426ec6d5: mov dword ptr [r12 + 0x1a4], edx
    *(uint32_t*)0x7fff001fefe4 = 0x6eabc3c2;

    // 0x142279a7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t587;
    *(uint8_t*)0x7fff001fee36 = t588;
    *(uint8_t*)0x7fff001fee35 = t589;
    *(uint8_t*)0x7fff001fee34 = t590;
    *(uint8_t*)0x7fff001fee33 = t591;
    *(uint8_t*)0x7fff001fee32 = t592;
    *(uint8_t*)0x7fff001fee31 = t593;
    *(uint64_t*)0x7fff001fee30 = v8325;

    // 0x142279a98: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v8354;

    // 0x142279ac0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe5142a47ede2ec0e;

    // 0x142279af3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8397;

    // 0x142279b01: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb3bd8153985791db;

    // 0x142279b14: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb3bd8153985791dc;

    // 0x142279b1e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8490;

    // 0x142279b2c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v8352;

    // 0x142279b56: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9e139f32643fd7c6;

    // 0x142279b60: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v8575;

    // 0x142279b9b: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v8367;

    // 0x142279bc7: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v8700;

    // 0x142279c0e: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v7192;

    // 0x142279c46: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279c50: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279c86: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279c94: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279ca4: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279cb2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279cdf: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x84;
    *(uint8_t*)0x7fff001fed3e = 0x3e;
    *(uint8_t*)0x7fff001fed3d = 0x5;
    *(uint8_t*)0x7fff001fed3c = 0x99;
    *(uint8_t*)0x7fff001fed3b = 0x25;
    *(uint8_t*)0x7fff001fed3a = 0xcd;
    *(uint8_t*)0x7fff001fed39 = 0x80;
    *(uint64_t*)0x7fff001fed38 = v9091;

    // 0x142279d18: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0xa4;
    *(uint8_t*)0x7fff001fed86 = 0xe1;
    *(uint8_t*)0x7fff001fed85 = 0x50;
    *(uint8_t*)0x7fff001fed84 = 0x7f;
    *(uint8_t*)0x7fff001fed83 = 0x4c;
    *(uint8_t*)0x7fff001fed82 = 0x8f;
    *(uint8_t*)0x7fff001fed81 = 0x16;
    *(uint64_t*)0x7fff001fed80 = v9161;

    // 0x142279d23: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t594;
    *(uint8_t*)0x7fff001fed5e = t595;
    *(uint8_t*)0x7fff001fed5d = t596;
    *(uint8_t*)0x7fff001fed5c = t597;
    *(uint8_t*)0x7fff001fed5b = t598;
    *(uint8_t*)0x7fff001fed5a = t599;
    *(uint8_t*)0x7fff001fed59 = t600;
    *(uint64_t*)0x7fff001fed58 = v9174;

    // 0x142279d2e: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t601;
    *(uint8_t*)0x7fff001fed4e = t602;
    *(uint8_t*)0x7fff001fed4d = t603;
    *(uint8_t*)0x7fff001fed4c = t604;
    *(uint8_t*)0x7fff001fed4b = t605;
    *(uint8_t*)0x7fff001fed4a = t606;
    *(uint8_t*)0x7fff001fed49 = t607;
    *(uint64_t*)0x7fff001fed48 = v9187;

    // 0x142279d39: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t608;
    *(uint8_t*)0x7fff001fedee = t609;
    *(uint8_t*)0x7fff001feded = t610;
    *(uint8_t*)0x7fff001fedec = t611;
    *(uint8_t*)0x7fff001fedeb = t612;
    *(uint8_t*)0x7fff001fedea = t613;
    *(uint8_t*)0x7fff001fede9 = t614;
    *(uint64_t*)0x7fff001fede8 = v9200;

    // 0x142279d44: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t615;
    *(uint8_t*)0x7fff001fedd6 = t616;
    *(uint8_t*)0x7fff001fedd5 = t617;
    *(uint8_t*)0x7fff001fedd4 = t618;
    *(uint8_t*)0x7fff001fedd3 = t619;
    *(uint8_t*)0x7fff001fedd2 = t620;
    *(uint8_t*)0x7fff001fedd1 = t621;
    *(uint64_t*)0x7fff001fedd0 = v9213;

    // 0x142279d4f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t622;
    *(uint8_t*)0x7fff001fed56 = t623;
    *(uint8_t*)0x7fff001fed55 = t624;
    *(uint8_t*)0x7fff001fed54 = t625;
    *(uint8_t*)0x7fff001fed53 = t626;
    *(uint8_t*)0x7fff001fed52 = t627;
    *(uint8_t*)0x7fff001fed51 = t628;
    *(uint64_t*)0x7fff001fed50 = v9226;

    // 0x142279d5d: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t629;
    *(uint8_t*)0x7fff001fed36 = t630;
    *(uint8_t*)0x7fff001fed35 = t631;
    *(uint8_t*)0x7fff001fed34 = t632;
    *(uint8_t*)0x7fff001fed33 = t633;
    *(uint8_t*)0x7fff001fed32 = t634;
    *(uint8_t*)0x7fff001fed31 = t635;
    *(uint64_t*)0x7fff001fed30 = v9239;

    // 0x142279d72: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t636;
    *(uint8_t*)0x7fff001fed2e = t637;
    *(uint8_t*)0x7fff001fed2d = t638;
    *(uint8_t*)0x7fff001fed2c = t639;
    *(uint8_t*)0x7fff001fed2b = t640;
    *(uint8_t*)0x7fff001fed2a = t641;
    *(uint8_t*)0x7fff001fed29 = t642;
    *(uint64_t*)0x7fff001fed28 = v9254;

    // 0x142279d80: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x61;
    *(uint8_t*)0x7fff001fed46 = 0xf9;
    *(uint8_t*)0x7fff001fed45 = 0x5c;
    *(uint8_t*)0x7fff001fed44 = 0x9d;
    *(uint8_t*)0x7fff001fed43 = 0x3e;
    *(uint8_t*)0x7fff001fed42 = 0xf;
    *(uint8_t*)0x7fff001fed41 = 0x15;
    *(uint64_t*)0x7fff001fed40 = v9267;

    // 0x142279d91: mov qword ptr [rcx + rdx], rax
    *(uint64_t*)0x7fff001ff048 = v9151;

    // 0x142279e03: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v9393;

    // 0x142279e31: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v9453;

    // 0x142279e5f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xe7;
    *(uint8_t*)0x7fff001fed76 = 0x86;
    *(uint8_t*)0x7fff001fed75 = 0xa1;
    *(uint8_t*)0x7fff001fed74 = 0x1c;
    *(uint8_t*)0x7fff001fed73 = 0xd1;
    *(uint8_t*)0x7fff001fed72 = 0xda;
    *(uint8_t*)0x7fff001fed71 = 0x92;
    *(uint64_t*)0x7fff001fed70 = v9513;

    // 0x142279e8d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x9b;
    *(uint8_t*)0x7fff001fed66 = 0x55;
    *(uint8_t*)0x7fff001fed65 = 0x83;
    *(uint8_t*)0x7fff001fed64 = 0x37;
    *(uint8_t*)0x7fff001fed63 = 0x46;
    *(uint8_t*)0x7fff001fed62 = 0xa5;
    *(uint8_t*)0x7fff001fed61 = 0x1;
    *(uint64_t*)0x7fff001fed60 = v9571;

    // 0x142279f45: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9350;

    // 0x142279fbf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x88c160d1ba04c11a;

    // 0x14227a07f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v10151;

    // 0x14227a0df: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x88990934153bf29f;

    // 0x14227a117: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v10328;

    // 0x14227a125: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x63;
    *(uint8_t*)0x7fff001fed7e = 0x94;
    *(uint8_t*)0x7fff001fed7d = 0xaa;
    *(uint8_t*)0x7fff001fed7c = 0x2;
    *(uint8_t*)0x7fff001fed7b = 0x66;
    *(uint8_t*)0x7fff001fed7a = 0x3f;
    *(uint8_t*)0x7fff001fed79 = 0xb3;
    *(uint64_t*)0x7fff001fed78 = v10359;

    // 0x14227a130: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10377;

    // 0x14227a1de: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t643;
    *(uint8_t*)0x7fff001fed8e = t644;
    *(uint8_t*)0x7fff001fed8d = t645;
    *(uint8_t*)0x7fff001fed8c = t646;
    *(uint8_t*)0x7fff001fed8b = t647;
    *(uint8_t*)0x7fff001fed8a = t648;
    *(uint8_t*)0x7fff001fed89 = t649;
    *(uint64_t*)0x7fff001fed88 = v10571;

    // 0x14227a224: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t650;
    *(uint8_t*)0x7fff001fed96 = t651;
    *(uint8_t*)0x7fff001fed95 = t652;
    *(uint8_t*)0x7fff001fed94 = t653;
    *(uint8_t*)0x7fff001fed93 = t654;
    *(uint8_t*)0x7fff001fed92 = t655;
    *(uint8_t*)0x7fff001fed91 = t656;
    *(uint64_t*)0x7fff001fed90 = v10651;

    // 0x14227a245: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t657;
    *(uint8_t*)0x7fff001fed9e = t658;
    *(uint8_t*)0x7fff001fed9d = t659;
    *(uint8_t*)0x7fff001fed9c = t660;
    *(uint8_t*)0x7fff001fed9b = t661;
    *(uint8_t*)0x7fff001fed9a = t662;
    *(uint8_t*)0x7fff001fed99 = t663;
    *(uint64_t*)0x7fff001fed98 = v10691;

    // 0x14227a253: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v10713;

    // 0x14227a276: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10757;

    // 0x14227a2ba: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v10839;

    // 0x14227a308: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v10947;

    // 0x14227a3ad: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v11136;

    // 0x14227a3c9: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t664;
    *(uint8_t*)0x7fff001fedb6 = t665;
    *(uint8_t*)0x7fff001fedb5 = t666;
    *(uint8_t*)0x7fff001fedb4 = t667;
    *(uint8_t*)0x7fff001fedb3 = t668;
    *(uint8_t*)0x7fff001fedb2 = t669;
    *(uint8_t*)0x7fff001fedb1 = t670;
    *(uint64_t*)0x7fff001fedb0 = v10991;

    // 0x14227a3fc: cmp r14, rax
    *(bytes<0>*)<sym> = t671;

    // 0x14227a411: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11252;

    // 0x14227a427: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11269;

    // 0x14227a4ef: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v11443;

    // 0x14227a527: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v11554;

    // 0x14227a54a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v11616;

    // 0x14227a5bf: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v11449;

    // 0x14227a5c3: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t672;
    *(uint8_t*)0x7fff001fee4e = t673;
    *(uint8_t*)0x7fff001fee4d = t674;
    *(uint8_t*)0x7fff001fee4c = t675;
    *(uint8_t*)0x7fff001fee4b = t676;
    *(uint8_t*)0x7fff001fee4a = t677;
    *(uint8_t*)0x7fff001fee49 = t678;
    *(uint64_t*)0x7fff001fee48 = v11518;

    // 0x14227a5c8: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t679;
    *(uint8_t*)0x7fff001fee76 = t680;
    *(uint8_t*)0x7fff001fee75 = t681;
    *(uint8_t*)0x7fff001fee74 = t682;
    *(uint8_t*)0x7fff001fee73 = t683;
    *(uint8_t*)0x7fff001fee72 = t684;
    *(uint8_t*)0x7fff001fee71 = t685;
    *(uint64_t*)0x7fff001fee70 = v11544;

    // 0x14227a5d1: mov qword ptr [r12 + 0x50], rdi
    *(uint64_t*)0x7fff001fee90 = v11767;

    // 0x14227a5d6: mov qword ptr [r12 + 0x88], r15
    *(uint64_t*)0x7fff001feec8 = v11651;

    // 0x14227a5de: mov qword ptr [r12 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v11683;

    // 0x14227a5f0: movzx edi, dil
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

    // 0x14227a5fe: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t688;
    *(uint8_t*)0x7fff001fef46 = t689;
    *(uint8_t*)0x7fff001fef45 = t690;
    *(uint8_t*)0x7fff001fef44 = t691;
    *(uint8_t*)0x7fff001fef43 = t692;
    *(uint8_t*)0x7fff001fef42 = t693;
    *(uint8_t*)0x7fff001fef41 = t694;
    *(uint64_t*)0x7fff001fef40 = v11833;

    // 0x14227a61e: mov qword ptr [r12 + 0x150], rdi
    *(uint64_t*)0x7fff001fef90 = v11868;

    // 0x14227a638: mov qword ptr [r12 + 0x158], rdi
    *(uint64_t*)0x7fff001fef98 = v11903;

    // 0x14227a651: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t695;
    *(uint8_t*)0x7fff001fefb6 = t696;
    *(uint8_t*)0x7fff001fefb5 = t697;
    *(uint8_t*)0x7fff001fefb4 = t698;
    *(uint8_t*)0x7fff001fefb3 = t699;
    *(uint8_t*)0x7fff001fefb2 = t700;
    *(uint8_t*)0x7fff001fefb1 = t701;
    *(uint64_t*)0x7fff001fefb0 = v11936;

    // 0x14227a69d: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12021;

    // 0x14227a6c0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v12051;

    // 0x14227a6e0: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v12082;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v12242;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t702;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v11945;
    *(uint8_t*)0x7fff001ff02e = v11946;
    *(uint8_t*)0x7fff001ff02d = v11947;
    *(uint8_t*)0x7fff001ff02c = v11948;
    *(uint8_t*)0x7fff001ff02b = v11949;
    *(uint8_t*)0x7fff001ff02a = v11950;
    *(uint8_t*)0x7fff001ff029 = v11951;
    *(uint128_t*)0x7fff001ff028 = v12328;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t703;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v12479;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t704;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v11842;
    *(uint8_t*)0x7fff001fefbe = v11843;
    *(uint8_t*)0x7fff001fefbd = v11844;
    *(uint8_t*)0x7fff001fefbc = v11845;
    *(uint8_t*)0x7fff001fefbb = v11846;
    *(uint8_t*)0x7fff001fefba = v11847;
    *(uint8_t*)0x7fff001fefb9 = v11848;
    *(uint128_t*)0x7fff001fefb8 = v12540;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t705;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v11792;
    *(uint8_t*)0x7fff001fefae = v11793;
    *(uint8_t*)0x7fff001fefad = v11794;
    *(uint8_t*)0x7fff001fefac = v11795;
    *(uint8_t*)0x7fff001fefab = v11796;
    *(uint8_t*)0x7fff001fefaa = v11797;
    *(uint8_t*)0x7fff001fefa9 = v11798;
    *(uint128_t*)0x7fff001fefa8 = v12571;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t706;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v7471;
    *(uint8_t*)0x7fff001fefa6 = v7472;
    *(uint8_t*)0x7fff001fefa5 = v7473;
    *(uint8_t*)0x7fff001fefa4 = v7474;
    *(uint8_t*)0x7fff001fefa3 = v7475;
    *(uint8_t*)0x7fff001fefa2 = v7476;
    *(uint8_t*)0x7fff001fefa1 = v7477;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v12602;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t707;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v11757;
    *(uint8_t*)0x7fff001feeee = v11758;
    *(uint8_t*)0x7fff001feeed = v11759;
    *(uint8_t*)0x7fff001feeec = v11760;
    *(uint8_t*)0x7fff001feeeb = v11761;
    *(uint8_t*)0x7fff001feeea = v11762;
    *(uint8_t*)0x7fff001feee9 = v11763;
    *(uint128_t*)0x7fff001feee8 = v12933;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t708;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v11746;
    *(uint8_t*)0x7fff001feec6 = v11747;
    *(uint8_t*)0x7fff001feec5 = v11748;
    *(uint8_t*)0x7fff001feec4 = v11749;
    *(uint8_t*)0x7fff001feec3 = v11750;
    *(uint8_t*)0x7fff001feec2 = v11751;
    *(uint8_t*)0x7fff001feec1 = v11752;
    *(uint8_t*)0x7fff001feebf = v11735;
    *(uint8_t*)0x7fff001feebe = v11736;
    *(uint8_t*)0x7fff001feebd = v11737;
    *(uint8_t*)0x7fff001feebc = v11738;
    *(uint8_t*)0x7fff001feebb = v11739;
    *(uint8_t*)0x7fff001feeba = v11740;
    *(uint8_t*)0x7fff001feeb9 = v11741;
    *(uint128_t*)0x7fff001feeb8 = v13024;

    // 0x142675910: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feeb8 = v13079;

    // 0x142675921: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff058 = v13100;

    // 0x142279a7d: push rbp
    *(uint8_t*)0x7fff001feea7 = t709;
    *(uint8_t*)0x7fff001feea6 = t710;
    *(uint8_t*)0x7fff001feea5 = t711;
    *(uint8_t*)0x7fff001feea4 = t712;
    *(uint8_t*)0x7fff001feea3 = t713;
    *(uint8_t*)0x7fff001feea2 = t714;
    *(uint8_t*)0x7fff001feea1 = t715;
    *(uint64_t*)0x7fff001feea0 = v12238;

    // 0x142279a98: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v13163;

    // 0x142279ac0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3dd9b02d1a0cb0e0;

    // 0x142279af3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee88 = v13206;

    // 0x142279b01: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc830738c48156ad;

    // 0x142279b04: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee9f = 0x0;

    // 0x142279b14: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc830738c48156ae;

    // 0x142279b1e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee90 = v13299;

    // 0x142279b2c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee80 = v13161;

    // 0x142279b56: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf6d9251790699c98;

    // 0x142279b60: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee78 = v13384;

    // 0x142279b9b: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fee67 = 0xc7;
    *(uint8_t*)0x7fff001fee66 = 0x71;
    *(uint8_t*)0x7fff001fee65 = 0x49;
    *(uint8_t*)0x7fff001fee64 = 0xa7;
    *(uint8_t*)0x7fff001fee63 = 0x62;
    *(uint8_t*)0x7fff001fee62 = 0x85;
    *(uint8_t*)0x7fff001fee61 = 0xa9;
    *(uint64_t*)0x7fff001fee60 = v13176;

    // 0x142279bc7: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v13509;

    // 0x142279c0e: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x7f;
    *(uint8_t*)0x7fff001fee34 = 0xff;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x1f;
    *(uint8_t*)0x7fff001fee31 = 0xee;
    *(uint64_t*)0x7fff001fee30 = v13056;

    // 0x142279c46: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279c50: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279c86: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279c94: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279ca4: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279cb2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279cdf: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fedaf = 0x84;
    *(uint8_t*)0x7fff001fedae = 0x3e;
    *(uint8_t*)0x7fff001fedad = 0x5;
    *(uint8_t*)0x7fff001fedac = 0x99;
    *(uint8_t*)0x7fff001fedab = 0x25;
    *(uint8_t*)0x7fff001fedaa = 0xcd;
    *(uint8_t*)0x7fff001feda9 = 0x80;
    *(uint64_t*)0x7fff001feda8 = v13900;

    // 0x142279d18: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fedf7 = 0xa4;
    *(uint8_t*)0x7fff001fedf6 = 0xe1;
    *(uint8_t*)0x7fff001fedf5 = 0x50;
    *(uint8_t*)0x7fff001fedf4 = 0x7f;
    *(uint8_t*)0x7fff001fedf3 = 0x4c;
    *(uint8_t*)0x7fff001fedf2 = 0x8f;
    *(uint8_t*)0x7fff001fedf1 = 0x16;
    *(uint64_t*)0x7fff001fedf0 = v13970;

    // 0x142279d23: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fedcf = t716;
    *(uint8_t*)0x7fff001fedce = t717;
    *(uint8_t*)0x7fff001fedcd = t718;
    *(uint8_t*)0x7fff001fedcc = t719;
    *(uint8_t*)0x7fff001fedcb = t720;
    *(uint8_t*)0x7fff001fedca = t721;
    *(uint8_t*)0x7fff001fedc9 = t722;
    *(uint64_t*)0x7fff001fedc8 = v13983;

    // 0x142279d2e: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fedbf = t723;
    *(uint8_t*)0x7fff001fedbe = t724;
    *(uint8_t*)0x7fff001fedbd = t725;
    *(uint8_t*)0x7fff001fedbc = t726;
    *(uint8_t*)0x7fff001fedbb = t727;
    *(uint8_t*)0x7fff001fedba = t728;
    *(uint8_t*)0x7fff001fedb9 = t729;
    *(uint64_t*)0x7fff001fedb8 = v13996;

    // 0x142279d39: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fee58 = v14009;

    // 0x142279d44: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v14022;

    // 0x142279d4f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fedc7 = t730;
    *(uint8_t*)0x7fff001fedc6 = t731;
    *(uint8_t*)0x7fff001fedc5 = t732;
    *(uint8_t*)0x7fff001fedc4 = t733;
    *(uint8_t*)0x7fff001fedc3 = t734;
    *(uint8_t*)0x7fff001fedc2 = t735;
    *(uint8_t*)0x7fff001fedc1 = t736;
    *(uint64_t*)0x7fff001fedc0 = v14035;

    // 0x142279d5d: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14048;

    // 0x142279d72: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed9f = t737;
    *(uint8_t*)0x7fff001fed9e = t738;
    *(uint8_t*)0x7fff001fed9d = t739;
    *(uint8_t*)0x7fff001fed9c = t740;
    *(uint8_t*)0x7fff001fed9b = t741;
    *(uint8_t*)0x7fff001fed9a = t742;
    *(uint8_t*)0x7fff001fed99 = t743;
    *(uint64_t*)0x7fff001fed98 = v14063;

    // 0x142279d80: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14076;

    // 0x142279d91: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fed8f = 0xe5;
    *(uint8_t*)0x7fff001fed8e = 0x59;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xb1;
    *(uint8_t*)0x7fff001fed8b = 0x45;
    *(uint8_t*)0x7fff001fed8a = 0x5b;
    *(uint8_t*)0x7fff001fed89 = 0x73;
    *(uint64_t*)0x7fff001fed88 = v13960;

    // 0x142279e03: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fee68 = v14202;

    // 0x142279e31: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee70 = v14262;

    // 0x142279e5f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fede7 = 0xe7;
    *(uint8_t*)0x7fff001fede6 = 0x86;
    *(uint8_t*)0x7fff001fede5 = 0xa1;
    *(uint8_t*)0x7fff001fede4 = 0x1c;
    *(uint8_t*)0x7fff001fede3 = 0xd1;
    *(uint8_t*)0x7fff001fede2 = 0xda;
    *(uint8_t*)0x7fff001fede1 = 0x8f;
    *(uint64_t*)0x7fff001fede0 = v14322;

    // 0x142279e8d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x9b;
    *(uint8_t*)0x7fff001fedd6 = 0x55;
    *(uint8_t*)0x7fff001fedd5 = 0x83;
    *(uint8_t*)0x7fff001fedd4 = 0x37;
    *(uint8_t*)0x7fff001fedd3 = 0x46;
    *(uint8_t*)0x7fff001fedd2 = 0xa4;
    *(uint8_t*)0x7fff001fedd1 = 0xfe;
    *(uint64_t*)0x7fff001fedd0 = v14380;

    // 0x142279f45: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001feddf = 0xe5;
    *(uint8_t*)0x7fff001fedde = 0x59;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xb1;
    *(uint8_t*)0x7fff001feddb = 0x45;
    *(uint8_t*)0x7fff001fedda = 0x5b;
    *(uint8_t*)0x7fff001fedd9 = 0x73;
    *(uint64_t*)0x7fff001fedd8 = v14159;

    // 0x142279fbf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2b5549c9a24230a6;

    // 0x14227a07f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v14960;

    // 0x14227a0df: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x88990934153bf29f;

    // 0x14227a117: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v15137;

    // 0x14227a125: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fedef = 0x63;
    *(uint8_t*)0x7fff001fedee = 0x94;
    *(uint8_t*)0x7fff001feded = 0xaa;
    *(uint8_t*)0x7fff001fedec = 0x2;
    *(uint8_t*)0x7fff001fedeb = 0x66;
    *(uint8_t*)0x7fff001fedea = 0x3f;
    *(uint8_t*)0x7fff001fede9 = 0xb3;
    *(uint64_t*)0x7fff001fede8 = v15168;

    // 0x14227a130: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee8f = 0xa4;
    *(uint8_t*)0x7fff001fee8e = 0xe1;
    *(uint8_t*)0x7fff001fee8d = 0x50;
    *(uint8_t*)0x7fff001fee8c = 0x7f;
    *(uint8_t*)0x7fff001fee8b = 0x4c;
    *(uint8_t*)0x7fff001fee8a = 0x8f;
    *(uint8_t*)0x7fff001fee89 = 0x16;
    *(uint64_t*)0x7fff001fee88 = v15186;

    // 0x14227a1de: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fedff = 0x90;
    *(uint8_t*)0x7fff001fedfe = 0xea;
    *(uint8_t*)0x7fff001fedfd = 0x34;
    *(uint8_t*)0x7fff001fedfc = 0xe9;
    *(uint8_t*)0x7fff001fedfb = 0x77;
    *(uint8_t*)0x7fff001fedfa = 0x1a;
    *(uint8_t*)0x7fff001fedf9 = 0xd8;
    *(uint64_t*)0x7fff001fedf8 = v15380;

    // 0x14227a224: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee07 = 0xfc;
    *(uint8_t*)0x7fff001fee06 = 0xaf;
    *(uint8_t*)0x7fff001fee05 = 0x1c;
    *(uint8_t*)0x7fff001fee04 = 0x4d;
    *(uint8_t*)0x7fff001fee03 = 0xc0;
    *(uint8_t*)0x7fff001fee02 = 0x9c;
    *(uint8_t*)0x7fff001fee01 = 0xbe;
    *(uint64_t*)0x7fff001fee00 = v15460;

    // 0x14227a245: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee0f = 0xfa;
    *(uint8_t*)0x7fff001fee0e = 0x39;
    *(uint8_t*)0x7fff001fee0d = 0xbd;
    *(uint8_t*)0x7fff001fee0c = 0x38;
    *(uint8_t*)0x7fff001fee0b = 0x71;
    *(uint8_t*)0x7fff001fee0a = 0x69;
    *(uint8_t*)0x7fff001fee09 = 0x26;
    *(uint64_t*)0x7fff001fee08 = v15500;

    // 0x14227a253: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15522;

    // 0x14227a276: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15566;

    // 0x14227a2ba: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee90 = v15648;

    // 0x14227a308: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fee2f = 0xc9;
    *(uint8_t*)0x7fff001fee2e = 0x16;
    *(uint8_t*)0x7fff001fee2d = 0xf1;
    *(uint8_t*)0x7fff001fee2c = 0xa5;
    *(uint8_t*)0x7fff001fee2b = 0x5b;
    *(uint8_t*)0x7fff001fee2a = 0xd7;
    *(uint8_t*)0x7fff001fee29 = 0x6;
    *(uint64_t*)0x7fff001fee28 = v15756;

    // 0x14227a3ad: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v15945;

    // 0x14227a3c9: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15800;

    // 0x14227a3fc: cmp r14, rax
    *(bytes<0>*)<sym> = 0x917f42541fbd4b96;

    // 0x14227a411: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee7f = 0xe5;
    *(uint8_t*)0x7fff001fee7e = 0x59;
    *(uint8_t*)0x7fff001fee7d = 0xff;
    *(uint8_t*)0x7fff001fee7c = 0xb1;
    *(uint8_t*)0x7fff001fee7b = 0x45;
    *(uint8_t*)0x7fff001fee7a = 0x5b;
    *(uint8_t*)0x7fff001fee79 = 0x73;
    *(uint64_t*)0x7fff001fee78 = v16061;

    // 0x14227a427: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0xe5;
    *(uint8_t*)0x7fff001fee76 = 0x59;
    *(uint8_t*)0x7fff001fee75 = 0xff;
    *(uint8_t*)0x7fff001fee74 = 0xb1;
    *(uint8_t*)0x7fff001fee73 = 0x45;
    *(uint8_t*)0x7fff001fee72 = 0x5b;
    *(uint8_t*)0x7fff001fee71 = 0x73;
    *(uint64_t*)0x7fff001fee70 = v16078;

    // 0x14227a4ef: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v16252;

    // 0x14227a527: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v16363;

    // 0x14227a54a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v16425;

    // 0x14227a5bf: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001feebf = 0xdb;
    *(uint8_t*)0x7fff001feebe = 0x8b;
    *(uint8_t*)0x7fff001feebd = 0xcb;
    *(uint8_t*)0x7fff001feebc = 0x64;
    *(uint8_t*)0x7fff001feebb = 0x32;
    *(uint8_t*)0x7fff001feeba = 0xb5;
    *(uint8_t*)0x7fff001feeb9 = 0x94;
    *(uint64_t*)0x7fff001feeb8 = v16258;

    // 0x14227a5c3: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001feec7 = t744;
    *(uint8_t*)0x7fff001feec6 = t745;
    *(uint8_t*)0x7fff001feec5 = t746;
    *(uint8_t*)0x7fff001feec4 = t747;
    *(uint8_t*)0x7fff001feec3 = t748;
    *(uint8_t*)0x7fff001feec2 = t749;
    *(uint8_t*)0x7fff001feec1 = t750;
    *(uint64_t*)0x7fff001feec0 = v16327;

    // 0x14227a5c8: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001feeef = t751;
    *(uint8_t*)0x7fff001feeee = t752;
    *(uint8_t*)0x7fff001feeed = t753;
    *(uint8_t*)0x7fff001feeec = t754;
    *(uint8_t*)0x7fff001feeeb = t755;
    *(uint8_t*)0x7fff001feeea = t756;
    *(uint8_t*)0x7fff001feee9 = t757;
    *(uint64_t*)0x7fff001feee8 = v16353;

    // 0x14227a5d1: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v16576;

    // 0x14227a5d6: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v16460;

    // 0x14227a5de: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v16492;

    // 0x14227a5fe: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v16640;

    // 0x14227a61e: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v16675;

    // 0x14227a638: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v16710;

    // 0x14227a651: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001ff02f = t758;
    *(uint8_t*)0x7fff001ff02e = t759;
    *(uint8_t*)0x7fff001ff02d = t760;
    *(uint8_t*)0x7fff001ff02c = t761;
    *(uint8_t*)0x7fff001ff02b = t762;
    *(uint8_t*)0x7fff001ff02a = t763;
    *(uint8_t*)0x7fff001ff029 = t764;
    *(uint64_t*)0x7fff001ff028 = v16743;

    // 0x14227a69d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff057 = 0x44;
    *(uint8_t*)0x7fff001ff056 = 0x31;
    *(uint8_t*)0x7fff001ff055 = 0x15;
    *(uint8_t*)0x7fff001ff054 = 0x9e;
    *(uint8_t*)0x7fff001ff053 = 0x3c;
    *(uint8_t*)0x7fff001ff052 = 0xbc;
    *(uint8_t*)0x7fff001ff051 = 0x53;
    *(uint64_t*)0x7fff001ff050 = v16828;

    // 0x14227a6c0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = 0xa9;
    *(uint8_t*)0x7fff001ff05e = 0xda;
    *(uint8_t*)0x7fff001ff05d = 0x89;
    *(uint8_t*)0x7fff001ff05c = 0xa3;
    *(uint8_t*)0x7fff001ff05b = 0x4c;
    *(uint8_t*)0x7fff001ff05a = 0x31;
    *(uint8_t*)0x7fff001ff059 = 0xc5;
    *(uint64_t*)0x7fff001ff058 = v16858;

    // 0x14227a6e0: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x1;
    *(uint8_t*)0x7fff001ff063 = 0x40;
    *(uint8_t*)0x7fff001ff062 = 0x47;
    *(uint8_t*)0x7fff001ff061 = 0x7c;
    *(uint64_t*)0x7fff001ff060 = v16889;

    // 0x1403f1605: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x3f;
    *(uint8_t*)0x7fff001feeb1 = 0x16;
    *(uint64_t*)0x7fff001feeb0 = 0x1403f160a;
```
