# Devirtualized pseudocode — chain driver_140415f29

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140415f29` |
| seed | `0x4583a212b759348d` |
| insns_emulated | `4000` |
| expected_insns | `2806` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a2c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1276 |
| raw mem_writes | 6531 |
| stmts after lifting | 2745 |
| constant-only writes before fold | 1137 |
| constant-only writes after fold  | 1137 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 705 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a2e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2954)
    t2 = zext<?>(v2957)
    t3 = zext<?>(v2965)
    t4 = zext<?>(v2968)
    t5 = (v2976 >> 0x19)
    t6 = zext<?>(v2998)
    t7 = zext<?>(v3001)
    t8 = zext<?>(v3017)
    t9 = (v3018 << 0x19)
   t10 = (v2969 | v3028)
   t11 = zext<?>(v3042)
   t12 = (v3050 >> 0x32)
   t13 = concat(extract<63:16>(v3052), (extract<15:0>(v3052) + zext<?>(v3061)))
   t14 = zext<?>(v3076)
   t15 = (v3077 << 0x32)
   t16 = (v3035 & v3086)
   t17 = (v3088 | v3079)
   t18 = (v3300 - v3095)
   t19 = (v3095 + v2884)
   t20 = (v3416 - v2902)
   t21 = (v3428 + v3424)
   t22 = (v3444 + v3452)
   t23 = (v4527 ^ v4525)
   t24 = (v4529 * v4525)
   t25 = (v4540 >> 0x3c)
   t26 = (v4549 >> 0x20)
   t27 = (v4551 >> (zext<64>(extract<7:0>(v4542)) & 0x3f))
   t28 = (v4567 ^ v4565)
   t29 = (v4569 * v4565)
   t30 = (v4580 >> 0x3c)
   t31 = (v4589 >> 0x20)
   t32 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
   t33 = (v4558 ^ v4536)
   t34 = (v4605 * v4525)
   t35 = (v4598 ^ v4576)
   t36 = (v4616 * v4565)
   t37 = (v4623 ^ v4612)
   t38 = (v4634 ^ v4627)
   t39 = (v4645 ^ v4643)
   t40 = (v4647 * v4643)
   t41 = (v4658 >> 0x3c)
   t42 = (v4667 >> 0x20)
   t43 = (v4669 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
   t44 = (v4676 ^ v4654)
   t45 = (v4683 * v4643)
   t46 = (v4690 ^ v4612)
   t47 = (v4701 ^ v4694)
   t48 = (v4712 ^ v4710)
   t49 = (v4714 * v4710)
   t50 = (v4725 >> 0x3c)
   t51 = (v4734 >> 0x20)
   t52 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
   t53 = (v4703 | v4636)
   t54 = (v4743 ^ v4721)
   t55 = (v4757 * v4710)
   t56 = (v4764 ^ v4612)
   t57 = (v4775 ^ v4768)
   t58 = (v4777 | v4750)
   t59 = concat(0x0, ((v4831 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4837)
   t61 = (v4135 ^ v4858)
   t62 = (v4860 * v4858)
   t63 = (v4871 >> 0x3c)
   t64 = (v4880 >> 0x20)
   t65 = (v4882 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
   t66 = (v4889 ^ v4867)
   t67 = (v4896 * v4858)
   t68 = (v4903 ^ v4612)
   t69 = (v4933 - v4925)
   t70 = (v4943 + v4935)
   t71 = (v4945 * v4845)
   t72 = (v4994 ^ v4992)
   t73 = (v4996 * v4992)
   t74 = (v5007 >> 0x3c)
   t75 = (v5016 >> 0x20)
   t76 = (v5018 >> (zext<64>(extract<7:0>(v5009)) & 0x3f))
   t77 = (v4953 + v4925)
   t78 = (v5025 ^ v5003)
   t79 = (v5040 * v4992)
   t80 = (v5053 ^ v5051)
   t81 = (v5055 * v5051)
   t82 = (v5066 >> 0x3c)
   t83 = (v5075 >> 0x20)
   t84 = (v5077 >> (zext<64>(extract<7:0>(v5068)) & 0x3f))
   t85 = (v5084 ^ v5062)
   t86 = (v5091 * v5051)
   t87 = (v5047 ^ v5098)
   t88 = (v5109 ^ v5102)
   t89 = (v5133 ^ v5131)
   t90 = (v5135 * v5131)
   t91 = (v5146 >> 0x3c)
   t92 = (v5155 >> 0x20)
   t93 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
   t94 = (v5164 ^ v5142)
   t95 = (v5171 * v5131)
   t96 = (v5178 ^ v5098)
   t97 = (v5191 ^ v5189)
   t98 = (v5193 * v5189)
   t99 = (v5204 >> 0x3c)
  t100 = (v5213 >> 0x20)
  t101 = (v5215 >> (zext<64>(extract<7:0>(v5206)) & 0x3f))
  t102 = (v5229 ^ v5182)
  t103 = (v5222 ^ v5200)
  t104 = (v5251 * v5189)
  t105 = (v5258 ^ v5098)
  t106 = (v5269 ^ v5262)
  t107 = (v5302 - v5032)
  t108 = (v5329 | v5118)
  t109 = (v5331 | v5271)
  t110 = concat(0x0, ((v5350 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v5354)
  t112 = (v4137 ^ v5375)
  t113 = (v5377 * v5375)
  t114 = (v5388 >> 0x3c)
  t115 = (v5397 >> 0x20)
  t116 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
  t117 = (v5406 ^ v5384)
  t118 = (v5413 * v5375)
  t119 = (v5420 ^ v5098)
  t120 = (v5424 - v5032)
  t121 = (v5431 - v5325)
  t122 = (v5451 ^ v5447)
  t123 = (v5453 * v5447)
  t124 = (v5464 >> 0x3c)
  t125 = (v5473 >> 0x20)
  t126 = (v5475 >> (zext<64>(extract<7:0>(v5466)) & 0x3f))
  t127 = (v5489 + v5439)
  t128 = (v5482 ^ v5460)
  t129 = (v5499 * v5447)
  t130 = (v5512 ^ v5510)
  t131 = (v5514 * v5510)
  t132 = (v5525 >> 0x3c)
  t133 = (v5534 >> 0x20)
  t134 = (v5536 >> (zext<64>(extract<7:0>(v5527)) & 0x3f))
  t135 = (v5543 ^ v5521)
  t136 = (v5550 * v5510)
  t137 = (v5557 ^ v5506)
  t138 = (v5570 ^ v5568)
  t139 = (v5572 * v5568)
  t140 = (v5583 >> 0x3c)
  t141 = (v5592 >> 0x20)
  t142 = (v5594 >> (zext<64>(extract<7:0>(v5585)) & 0x3f))
  t143 = (v5608 ^ v5561)
  t144 = (v5601 ^ v5579)
  t145 = (v5617 * v5568)
  t146 = (v5624 ^ v5506)
  t147 = (v5635 ^ v5628)
  t148 = (v5637 | v5610)
  t149 = (v5653 ^ v5651)
  t150 = (v5655 * v5651)
  t151 = (v5666 >> 0x3c)
  t152 = (v5675 >> 0x20)
  t153 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
  t154 = (v5684 ^ v5662)
  t155 = (v5691 * v5651)
  t156 = (v5698 ^ v5506)
  t157 = (v5709 ^ v5702)
  t158 = (v5491 * v5362)
  t159 = (v5325 + v5718)
  t160 = (v5735 + v5032)
  t161 = (v5745 - v5737)
  t162 = (v5711 | v5644)
  t163 = concat(0x0, ((v5784 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v5828)
  t165 = zext<?>(v5836)
  t166 = (v5862 - v5032)
  t167 = (v5864 - v5325)
  t168 = (v5872 - v5718)
  t169 = (v5880 - v5768)
  t170 = (v5896 + v5888)
  t171 = (v5737 + v4109)
  t172 = (v5906 + v5768)
  t173 = (v5922 + v5914)
  t174 = (v5898 * v5837)
  t175 = (v5924 + v5932)
  t176 = (v5944 | v5355)
  t177 = (v5964 - v5966)
  t178 = (v5976 | v4838)
  t179 = (v5978 | v5946)
  t180 = (v6003 * v5968)
  t181 = (v6011 - v5966)
  t182 = (v6018 - v6005)
  t183 = (v6036 + v6028)
  t184 = (v6005 + v6026)
  t185 = (v5968 - v6005)
  t186 = (v6046 + v6058)
  t187 = (v6048 - v6058)
  t188 = (v6070 * v5837)
  t189 = (v6078 + v6062)
  t190 = concat(extract<63:8>(v6005), 0x0)
  t191 = concat(extract<63:8>(v5032), 0xf4)
  t192 = concat(extract<63:8>(v6005), 0xf4)
  t193 = (v6117 * v6110)
  t194 = (v6123 + v6119)
  t195 = (v6125 * v2805)
  t196 = (v6137 * v6110)
  t197 = (v6143 + v6139)
  t198 = (v6145 * v2861)
  t199 = (v6157 | v5837)
  t200 = (v5996 | v6159)
  t201 = (v6177 * v6166)
  t202 = (v6185 + v6175)
  t203 = (v5271 | v5231)
  t204 = (v6206 - v6204)
  t205 = concat(extract<63:8>(v5946), 0x0)
  t206 = (v6197 | v5111)
  t207 = concat(extract<63:8>(v6133), ((v6230 == 0) ? 0x1 : 0x0))
  t208 = concat(extract<63:8>(v6133), (((v6230 == 0) ? 0x1 : 0x0) & 0xf4))
  t209 = zext<?>(v6306)
  t210 = (v6307 | v6159)
  t211 = (v6309 * v6208)
  t212 = (v6316 + v6204)
  t213 = (v6394 * v5837)
  t214 = (v6412 + v6420)
  t215 = (v6443 + v4907)
  t216 = (v6445 * v4838)
  t217 = (v6471 + v6453)
  t218 = (v6514 * v5978)
  t219 = -(v6522)
  t220 = (v6534 + v6526)
  t221 = (v6536 * v5946)
  t222 = (v6526 - v6544)
  t223 = (v6556 + v6548)
  t224 = (v6548 - v6566)
  t225 = (v6578 + v6570)
  t226 = (v6580 * v5837)
  t227 = (v6592 + v6522)
  t228 = (v6600 + v6544)
  t229 = (v6608 + v6566)
  t230 = (v6616 + v6588)
  t231 = (v6632 + v6624)
  t232 = (v6634 + v5936)
  t233 = (v6702 ^ v6700)
  t234 = (v6723 - v6704)
  t235 = (v6733 + v6725)
  t236 = concat(0x0, (((~(v6754) & ~(v6758)) == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, (((~(v6784) & ~(v6788)) == 1) ? 0x1 : 0x0))
  t238 = concat(0x0, ((v6810 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v6829)
  t240 = concat(extract<63:8>(v6830), (((v6810 == 1) ? 0x1 : 0x0) | (((~(v6754) & ~(v6758)) == 1) ? 0x1 : 0x0)))
  t241 = zext<?>(v6840)
  t242 = (v6735 * v6841)
  t243 = (v6704 + v6698)
  t244 = (v6847 + v6843)
  t245 = (v6863 ^ v6700)
  t246 = (v6715 - v6865)
  t247 = (v6880 + v6872)
  t248 = (v6882 * v6841)
  t249 = (v6865 + v6698)
  t250 = (v6894 + v6890)
  t251 = (v6921 ^ v6700)
  t252 = (v6923 + v6685)
  t253 = (v6711 - v6930)
  t254 = (v6946 + v6938)
  t255 = (v6948 * v6841)
  t256 = (v6958 + v6930)
  t257 = (v6981 ^ v6700)
  t258 = (v6992 + v6983)
  t259 = (v7021 ^ v7019)
  t260 = (v7023 * v7019)
  t261 = (v7034 >> 0x3c)
  t262 = (v7043 >> 0x20)
  t263 = (v7045 >> (zext<64>(extract<7:0>(v7036)) & 0x3f))
  t264 = (v7052 ^ v7030)
  t265 = (v7068 ^ v7066)
  t266 = (v7070 * v7066)
  t267 = (v7081 >> 0x3c)
  t268 = (v7090 >> 0x20)
  t269 = (v7092 >> (zext<64>(extract<7:0>(v7083)) & 0x3f))
  t270 = (v7059 * v7019)
  t271 = (v7099 ^ v7077)
  t272 = (v7110 * v7066)
  t273 = (v7125 ^ v7123)
  t274 = (v7127 * v7123)
  t275 = (v7138 >> 0x3c)
  t276 = (v7147 >> 0x20)
  t277 = (v7149 >> (zext<64>(extract<7:0>(v7140)) & 0x3f))
  t278 = (v7156 ^ v7134)
  t279 = (v7163 * v7123)
  t280 = (v7170 ^ v7106)
  t281 = (v7181 ^ v7174)
  t282 = (v7192 ^ v7190)
  t283 = (v7194 * v7190)
  t284 = (v7205 >> 0x3c)
  t285 = (v7214 >> 0x20)
  t286 = (v7216 >> (zext<64>(extract<7:0>(v7207)) & 0x3f))
  t287 = (v7223 ^ v7201)
  t288 = (v7230 * v7190)
  t289 = (v7237 ^ v7106)
  t290 = (v7248 ^ v7241)
  t291 = (v6956 ^ v7257)
  t292 = (v7259 * v7257)
  t293 = (v7270 >> 0x3c)
  t294 = (v7279 >> 0x20)
  t295 = (v7281 >> (zext<64>(extract<7:0>(v7272)) & 0x3f))
  t296 = (v7288 ^ v7266)
  t297 = (v7295 * v7257)
  t298 = (v7121 ^ v7106)
  t299 = (v7302 ^ v7106)
  t300 = (v7331 + v7306)
  t301 = concat(0x0, ((v7356 == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v7360)
  t303 = (v7250 | v7183)
  t304 = concat(0x0, ((v7382 == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v7701)
  t306 = zext<?>(v7704)
  t307 = (v7333 * v7705)
  t308 = zext<?>(v7738)
  t309 = zext<?>(v7741)
  t310 = zext<?>(v7744)
  t311 = (v7763 - v7723)
  t312 = (v7765 + 0x2ab4f)
  t313 = (v7773 * v7745)
  t314 = concat(extract<63:8>(v7742), 0x0)
  t315 = (v7781 + v7723)
  t316 = (v7951 - v7958)
  t317 = (v7976 ^ v7974)
  t318 = (v7978 * v7974)
  t319 = (v7989 >> 0x3c)
  t320 = (v7998 >> 0x20)
  t321 = (v8000 >> (zext<64>(extract<7:0>(v7991)) & 0x3f))
  t322 = (v8014 + v7966)
  t323 = (v8007 ^ v7985)
  t324 = (v8024 * v7974)
  t325 = (v8037 ^ v8035)
  t326 = (v8039 * v8035)
  t327 = (v8050 >> 0x3c)
  t328 = (v8059 >> 0x20)
  t329 = (v8061 >> (zext<64>(extract<7:0>(v8052)) & 0x3f))
  t330 = (v8068 ^ v8046)
  t331 = (v8075 * v8035)
  t332 = zext<?>(v8090)
  t333 = concat(extract<63:8>(v8091), (extract<7:0>(v6700) & (((~(v6754) & ~(v6758)) == 1) ? 0x1 : 0x0)))
  t334 = (v8104 - v8102)
  t335 = zext<?>(v8115)
  t336 = (v8106 * v8116)
  t337 = (v8082 ^ v8031)
  t338 = (v8171 ^ v8169)
  t339 = (v8173 * v8169)
  t340 = (v8184 >> 0x3c)
  t341 = (v8193 >> 0x20)
  t342 = (v8195 >> (zext<64>(extract<7:0>(v8186)) & 0x3f))
  t343 = (v8202 ^ v8180)
  t344 = (v8226 * v8169)
  t345 = (v8233 ^ v8031)
  t346 = concat(0x531c8926b6b2ea, ((v8252 == 1) ? 0x1 : 0x0))
  t347 = (v8258 ^ v8256)
  t348 = (v8260 * v8256)
  t349 = (v8271 >> 0x3c)
  t350 = (v8280 >> 0x20)
  t351 = (v8282 >> (zext<64>(extract<7:0>(v8273)) & 0x3f))
  t352 = (v8289 ^ v8267)
  t353 = (v8296 * v8256)
  t354 = concat(0x531c8926b6b2ea, (((v8252 == 1) ? 0x1 : 0x0) & ((v8148 == 1) ? 0x1 : 0x0)))
  t355 = concat(0x531c8926b6b2ea, ((((v8252 == 1) ? 0x1 : 0x0) & ((v8148 == 1) ? 0x1 : 0x0)) & (((~(v6754) & ~(v6758)) == 1) ? 0x1 : 0x0)))
  t356 = (v8303 ^ v8031)
  t357 = concat(0x0, ((v8343 == 1) ? 0x1 : 0x0))
  t358 = (v7475 ^ v8347)
  t359 = (v8349 * v8347)
  t360 = (v8360 >> 0x3c)
  t361 = (v8369 >> 0x20)
  t362 = (v8371 >> (zext<64>(extract<7:0>(v8362)) & 0x3f))
  t363 = (v8378 ^ v8356)
  t364 = (v8385 * v8347)
  t365 = (v8392 ^ v8031)
  t366 = (v8403 - v7958)
  t367 = (v8413 - v8129)
  t368 = (v8429 + v8421)
  t369 = (v8102 + v7384)
  t370 = (v8439 + v8129)
  t371 = (v8455 + v8447)
  t372 = zext<?>(v8466)
  t373 = zext<?>(v8478)
  t374 = (v8431 * v8479)
  t375 = (v8457 + v8486)
  t376 = zext<?>(v8524)
  t377 = concat(extract<63:8>(v8525), ~(extract<7:0>(v8522)))
  t378 = concat(extract<63:8>(v8522), (extract<7:0>(v8522) ^ 0xe1))
  t379 = concat(extract<63:8>(v8522), ((extract<7:0>(v8522) ^ 0xe1) + 0x44))
  t380 = zext<?>(v8554)
  t381 = zext<?>(v8557)
  t382 = (v8558 | v6816)
  t383 = (v8479 | v8116)
  t384 = (v8565 | v8582)
  t385 = (v8574 * v8609)
  t386 = (v8652 - v8654)
  t387 = (v8656 * v8609)
  t388 = (v8664 + v8654)
  t389 = (v8714 & v8712)
  t390 = (v8702 & v8712)
  t391 = (v8730 >> 0x21)
  t392 = zext<?>(v8750)
  t393 = zext<?>(v8766)
  t394 = zext<?>(v8790)
  t395 = (v8791 << 0x21)
  t396 = (v8732 - v8806)
  t397 = (v8813 * v8609)
  t398 = (v8821 + v8806)
  t399 = (v8844 ^ v8846)
  t400 = (v8857 - v8848)
  t401 = (v8867 + v8859)
  t402 = (v8877 + v8848)
  t403 = (v8582 | v7745)
  t404 = (v8869 * v8894)
  t405 = (v8879 + v8901)
  t406 = (v8924 * v8894)
  t407 = (v8930 + v8926)
  t408 = (v8932 * v6685)
  t409 = (v8955 - v8806)
  t410 = (v8957 * v8609)
  t411 = (v8965 + v8806)
  t412 = (v8992 * v8609)
  t413 = zext<?>(v9023)
  t414 = concat(extract<63:8>(v9024), (((v7356 == 1) ? 0x1 : 0x0) & v7513))
  t415 = (v9033 + v9035)
  t416 = (v9037 + v7306)
  t417 = (v9053 + v9035)
  t418 = zext<?>(v9063)
  t419 = concat(extract<63:8>(v9064), (extract<7:0>(v9045) - extract<7:0>(v9055)))
  t420 = concat(extract<63:16>(v9024), (zext<16>((((v7356 == 1) ? 0x1 : 0x0) & v7513)) * zext<16>((extract<7:0>(v9045) - extract<7:0>(v9055)))))
  t421 = zext<?>(v9078)
  t422 = concat(0x0, (((v8343 == 1) ? 0x1 : 0x0) & v8473))
  t423 = concat(extract<63:8>(v9088), (v8114 | (((v8343 == 1) ? 0x1 : 0x0) & v8473)))
  t424 = zext<?>(v9101)
  t425 = concat(extract<63:8>(v9099), (extract<7:0>(v9099) ^ 0x29))
  t426 = concat(extract<63:8>(v9099), ((extract<7:0>(v9099) ^ 0x29) - extract<7:0>(v9055)))
  t427 = concat(extract<63:8>(v9099), (((extract<7:0>(v9099) ^ 0x29) - extract<7:0>(v9055)) - extract<7:0>((zext<16>((((v7356 == 1) ? 0x1 : 0x0) & v7513)) * zext<16>((extract<7:0>(v9045) - extract<7:0>(v9055)))))))
  t428 = concat(extract<63:8>(v9099), ((((extract<7:0>(v9099) ^ 0x29) - extract<7:0>(v9055)) - extract<7:0>((zext<16>((((v7356 == 1) ? 0x1 : 0x0) & v7513)) * zext<16>((extract<7:0>(v9045) - extract<7:0>(v9055)))))) + 0x5f))
  t429 = concat(extract<63:16>(v9099), (zext<16>(((((extract<7:0>(v9099) ^ 0x29) - extract<7:0>(v9055)) - extract<7:0>((zext<16>((((v7356 == 1) ? 0x1 : 0x0) & v7513)) * zext<16>((extract<7:0>(v9045) - extract<7:0>(v9055)))))) + 0x5f)) * zext<?>((v8114 | (((v8343 == 1) ? 0x1 : 0x0) & v8473)))))
  t430 = zext<?>(v9144)
  t431 = concat(extract<63:8>(v9140), (extract<7:0>((zext<16>(((((extract<7:0>(v9099) ^ 0x29) - extract<7:0>(v9055)) - extract<7:0>((zext<16>((((v7356 == 1) ? 0x1 : 0x0) & v7513)) * zext<16>((extract<7:0>(v9045) - extract<7:0>(v9055)))))) + 0x5f)) * zext<?>((v8114 | (((v8343 == 1) ? 0x1 : 0x0) & v8473))))) + extract<7:0>(v9144)))
  t432 = (v9055 >> 0x8)
  t433 = (v9045 >> 0x8)
  t434 = (v9168 - v9161)
  t435 = (v9175 * v7705)
  t436 = zext<?>(v9189)
  t437 = zext<?>(v9201)
  t438 = zext<?>(v9209)
  t439 = zext<?>(v9212)
  t440 = (v9220 >> 0x1c)
  t441 = zext<?>(v9229)
  t442 = zext<?>(v9232)
  t443 = zext<?>(v9248)
  t444 = zext<?>(v9257)
  t445 = (v9249 << 0x1c)
  t446 = (v9213 - v9161)
  t447 = (v9272 + v9265)
  t448 = (v9161 + v9183)
  t449 = (v9280 - v9183)
  t450 = (v9296 * v9190)
  t451 = (v9304 + v9288)
  t452 = (v9327 >> 0x30)
  t453 = (v9308 >> 0x20)
  t454 = (v9199 >> 0x38)
  t455 = concat(extract<63:8>(v9343), (extract<7:0>(v9343) + zext<?>(v9352)))
  t456 = (v9381 + v8396)
  t457 = (v9383 * v9187)
  t458 = (v9035 + v9395)
  t459 = (v9405 + v9397)
  t460 = (v9407 + v9391)
  t461 = (v9434 * v9436)
  t462 = (v9436 * v9442)
  t463 = (v9448 + v9444)
  t464 = (v9472 + v9470)
  t465 = (v9474 * v8582)
  t466 = (v9438 + v9395)
  t467 = (v9494 + v9482)
  t468 = (v9510 + v9502)
  t469 = (v9512 + v8501)
  t470 = (v9694 * v9692)
  t471 = (v9700 >> 0x20)
  t472 = (v9709 >> 0x3c)
  t473 = (v9702 >> (zext<64>(extract<7:0>(v9711)) & 0x3f))
  t474 = (v9718 ^ v9696)
  t475 = (v9727 * v9692)
  t476 = (v9734 ^ v9688)
  t477 = (v9690 << 0x30)
  t478 = (v9745 | v9584)
  t479 = (v9759 * v9738)
  t480 = -(v9761)
  t481 = (v9777 * v9738)
  t482 = (v9783 ^ v9688)
  t483 = (v9785 ^ v9779)
  t484 = (v9799 * v9738)
  t485 = (v9805 - v9801)
  t486 = extract<63:56>(v2048)
  t487 = extract<55:48>(v2048)
  t488 = extract<47:40>(v2048)
  t489 = extract<39:32>(v2048)
  t490 = extract<31:24>(v2048)
  t491 = extract<23:16>(v2048)
  t492 = extract<15:8>(v2048)
  t493 = extract<63:56>(v2050)
  t494 = extract<55:48>(v2050)
  t495 = extract<47:40>(v2050)
  t496 = extract<39:32>(v2050)
  t497 = extract<31:24>(v2050)
  t498 = extract<23:16>(v2050)
  t499 = extract<15:8>(v2050)
  t500 = extract<63:56>(v2054)
  t501 = extract<55:48>(v2054)
  t502 = extract<47:40>(v2054)
  t503 = extract<39:32>(v2054)
  t504 = extract<31:24>(v2054)
  t505 = extract<23:16>(v2054)
  t506 = extract<15:8>(v2054)
  t507 = extract<63:56>(v2058)
  t508 = extract<55:48>(v2058)
  t509 = extract<47:40>(v2058)
  t510 = extract<39:32>(v2058)
  t511 = extract<31:24>(v2058)
  t512 = extract<23:16>(v2058)
  t513 = extract<15:8>(v2058)
  t514 = extract<63:56>(v2056)
  t515 = extract<55:48>(v2056)
  t516 = extract<47:40>(v2056)
  t517 = extract<39:32>(v2056)
  t518 = extract<31:24>(v2056)
  t519 = extract<23:16>(v2056)
  t520 = extract<15:8>(v2056)
  t521 = extract<63:56>(v2051)
  t522 = extract<55:48>(v2051)
  t523 = extract<47:40>(v2051)
  t524 = extract<39:32>(v2051)
  t525 = extract<31:24>(v2051)
  t526 = extract<23:16>(v2051)
  t527 = extract<15:8>(v2051)
  t528 = extract<63:56>(v2053)
  t529 = extract<55:48>(v2053)
  t530 = extract<47:40>(v2053)
  t531 = extract<39:32>(v2053)
  t532 = extract<31:24>(v2053)
  t533 = extract<23:16>(v2053)
  t534 = extract<15:8>(v2053)
  t535 = extract<63:56>(v2055)
  t536 = extract<55:48>(v2055)
  t537 = extract<47:40>(v2055)
  t538 = extract<39:32>(v2055)
  t539 = extract<31:24>(v2055)
  t540 = extract<23:16>(v2055)
  t541 = extract<15:8>(v2055)
  t542 = extract<63:56>(v2057)
  t543 = extract<55:48>(v2057)
  t544 = extract<47:40>(v2057)
  t545 = extract<39:32>(v2057)
  t546 = extract<31:24>(v2057)
  t547 = extract<23:16>(v2057)
  t548 = extract<15:8>(v2057)
  t549 = extract<63:56>(v2403)
  t550 = extract<55:48>(v2403)
  t551 = extract<47:40>(v2403)
  t552 = extract<39:32>(v2403)
  t553 = extract<31:24>(v2403)
  t554 = extract<23:16>(v2403)
  t555 = extract<15:8>(v2403)
  t556 = extract<63:56>(v2059)
  t557 = extract<55:48>(v2059)
  t558 = extract<47:40>(v2059)
  t559 = extract<39:32>(v2059)
  t560 = extract<31:24>(v2059)
  t561 = extract<23:16>(v2059)
  t562 = extract<15:8>(v2059)
  t563 = extract<63:56>(v2049)
  t564 = extract<55:48>(v2049)
  t565 = extract<47:40>(v2049)
  t566 = extract<39:32>(v2049)
  t567 = extract<31:24>(v2049)
  t568 = extract<23:16>(v2049)
  t569 = extract<15:8>(v2049)
  t570 = extract<31:0>(v2805)
  t571 = (v2954 & 0x1ffffff)
  t572 = extract<31:0>((0xbb8 + v2805))
  t573 = (v2965 & 0x1ffffff)
  t574 = extract<63:56>(v2805)
  t575 = extract<55:48>(v2805)
  t576 = extract<47:40>(v2805)
  t577 = extract<39:32>(v2805)
  t578 = extract<31:24>(v2805)
  t579 = extract<23:16>(v2805)
  t580 = extract<15:8>(v2805)
  t581 = extract<31:0>(v2991)
  t582 = (v2998 & 0x1ffffff)
  t583 = (v2968 - v2957)
  t584 = (extract<31:0>(v2991) + zext<?>(v3011))
  t585 = (v3017 & 0x1ffffff)
  t586 = (v3042 - v3001)
  t587 = (extract<15:0>(v3052) + zext<?>(v3061))
  t588 = zext<?>(v3075)
  t589 = extract<63:56>(v3456)
  t590 = extract<55:48>(v3456)
  t591 = extract<47:40>(v3456)
  t592 = extract<39:32>(v3456)
  t593 = extract<31:24>(v3456)
  t594 = extract<23:16>(v3456)
  t595 = extract<15:8>(v3456)
  t596 = extract<63:56>(v4122)
  t597 = extract<55:48>(v4122)
  t598 = extract<47:40>(v4122)
  t599 = extract<39:32>(v4122)
  t600 = extract<31:24>(v4122)
  t601 = extract<23:16>(v4122)
  t602 = extract<15:8>(v4122)
  t603 = extract<63:56>(v4152)
  t604 = extract<55:48>(v4152)
  t605 = extract<47:40>(v4152)
  t606 = extract<39:32>(v4152)
  t607 = extract<31:24>(v4152)
  t608 = extract<23:16>(v4152)
  t609 = extract<15:8>(v4152)
  t610 = extract<63:56>(v4165)
  t611 = extract<55:48>(v4165)
  t612 = extract<47:40>(v4165)
  t613 = extract<39:32>(v4165)
  t614 = extract<31:24>(v4165)
  t615 = extract<23:16>(v4165)
  t616 = extract<15:8>(v4165)
  t617 = (extract<31:0>(v4835) & 0x1)
  t618 = extract<63:56>(v4838)
  t619 = extract<55:48>(v4838)
  t620 = extract<47:40>(v4838)
  t621 = extract<39:32>(v4838)
  t622 = extract<31:24>(v4837)
  t623 = extract<23:16>(v4837)
  t624 = extract<15:8>(v4837)
  t625 = extract<63:56>(v4907)
  t626 = extract<55:48>(v4907)
  t627 = extract<47:40>(v4907)
  t628 = extract<39:32>(v4907)
  t629 = extract<31:24>(v4907)
  t630 = extract<23:16>(v4907)
  t631 = extract<15:8>(v4907)
  t632 = extract<63:56>(v5111)
  t633 = extract<55:48>(v5111)
  t634 = extract<47:40>(v5111)
  t635 = extract<39:32>(v5111)
  t636 = extract<31:24>(v5111)
  t637 = extract<23:16>(v5111)
  t638 = extract<15:8>(v5111)
  t639 = extract<63:56>(v5231)
  t640 = extract<55:48>(v5231)
  t641 = extract<47:40>(v5231)
  t642 = extract<39:32>(v5231)
  t643 = extract<31:24>(v5231)
  t644 = extract<23:16>(v5231)
  t645 = extract<15:8>(v5231)
  t646 = (0x1 & extract<31:0>(v5352))
  t647 = extract<63:56>(v5355)
  t648 = extract<55:48>(v5355)
  t649 = extract<47:40>(v5355)
  t650 = extract<39:32>(v5355)
  t651 = extract<31:24>(v5354)
  t652 = extract<23:16>(v5354)
  t653 = extract<15:8>(v5354)
  t654 = (extract<31:0>(v5786) | 0x1)
  t655 = (v5828 & 0x1)
  t656 = extract<63:56>(v5946)
  t657 = extract<55:48>(v5946)
  t658 = extract<47:40>(v5946)
  t659 = extract<39:32>(v5946)
  t660 = extract<31:24>(v5946)
  t661 = extract<23:16>(v5946)
  t662 = extract<15:8>(v5946)
  t663 = extract<63:56>(v5978)
  t664 = extract<55:48>(v5978)
  t665 = extract<47:40>(v5978)
  t666 = extract<39:32>(v5978)
  t667 = extract<31:24>(v5978)
  t668 = extract<23:16>(v5978)
  t669 = extract<15:8>(v5978)
  t670 = extract<63:56>(v5936)
  t671 = extract<55:48>(v5936)
  t672 = extract<47:40>(v5936)
  t673 = extract<39:32>(v5936)
  t674 = extract<31:24>(v5936)
  t675 = extract<23:16>(v5936)
  t676 = extract<15:8>(v5936)
  t677 = extract<63:56>(v6082)
  t678 = extract<55:48>(v6082)
  t679 = extract<47:40>(v6082)
  t680 = extract<39:32>(v6082)
  t681 = extract<31:24>(v6082)
  t682 = extract<23:16>(v6082)
  t683 = extract<15:8>(v6082)
  t684 = extract<63:56>(v6133)
  t685 = extract<55:48>(v6133)
  t686 = extract<47:40>(v6133)
  t687 = extract<39:32>(v6133)
  t688 = extract<31:24>(v6133)
  t689 = extract<23:16>(v6133)
  t690 = extract<15:8>(v6133)
  t691 = extract<63:56>(v6153)
  t692 = extract<55:48>(v6153)
  t693 = extract<47:40>(v6153)
  t694 = extract<39:32>(v6153)
  t695 = extract<31:24>(v6153)
  t696 = extract<23:16>(v6153)
  t697 = extract<15:8>(v6153)
  t698 = extract<63:56>(v6189)
  t699 = extract<55:48>(v6189)
  t700 = extract<47:40>(v6189)
  t701 = extract<39:32>(v6189)
  t702 = extract<31:24>(v6189)
  t703 = extract<23:16>(v6189)
  t704 = extract<15:8>(v6189)
  t705 = (((v6230 == 0) ? 0x1 : 0x0) & 0xf4)
  t706 = zext<?>(v6305)
  t707 = extract<63:56>(v6320)
  t708 = extract<55:48>(v6320)
  t709 = extract<47:40>(v6320)
  t710 = extract<39:32>(v6320)
  t711 = extract<31:24>(v6320)
  t712 = extract<23:16>(v6320)
  t713 = extract<15:8>(v6320)
  t714 = extract<63:56>(v6424)
  t715 = extract<55:48>(v6424)
  t716 = extract<47:40>(v6424)
  t717 = extract<39:32>(v6424)
  t718 = extract<31:24>(v6424)
  t719 = extract<23:16>(v6424)
  t720 = extract<15:8>(v6424)
  t721 = extract<63:56>(v6479)
  t722 = extract<55:48>(v6479)
  t723 = extract<47:40>(v6479)
  t724 = extract<39:32>(v6479)
  t725 = extract<31:24>(v6479)
  t726 = extract<23:16>(v6479)
  t727 = extract<63:56>(v6658)
  t728 = extract<55:48>(v6658)
  t729 = extract<47:40>(v6658)
  t730 = extract<39:32>(v6658)
  t731 = extract<31:24>(v6658)
  t732 = extract<23:16>(v6658)
  t733 = extract<15:8>(v6658)
  t734 = extract<63:56>(v6685)
  t735 = extract<55:48>(v6685)
  t736 = extract<47:40>(v6685)
  t737 = extract<39:32>(v6685)
  t738 = extract<31:24>(v6685)
  t739 = extract<23:16>(v6685)
  t740 = extract<15:8>(v6685)
  t741 = (v6700 - v6743)
  t742 = (v6700 - v6773)
  t743 = extract<31:0>(v6790)
  t744 = (v6700 - v6799)
  t745 = extract<31:0>(v6816)
  t746 = (((v6810 == 1) ? 0x1 : 0x0) | (((~(v6754) & ~(v6758)) == 1) ? 0x1 : 0x0))
  t747 = zext<?>(v6839)
  t748 = extract<63:56>(v6962)
  t749 = extract<55:48>(v6962)
  t750 = extract<47:40>(v6962)
  t751 = extract<39:32>(v6962)
  t752 = extract<31:24>(v6962)
  t753 = extract<23:16>(v6962)
  t754 = extract<15:8>(v6962)
  t755 = extract<63:56>(v7000)
  t756 = extract<55:48>(v7000)
  t757 = extract<47:40>(v7000)
  t758 = extract<39:32>(v7000)
  t759 = extract<31:24>(v7000)
  t760 = extract<23:16>(v7000)
  t761 = extract<15:8>(v7000)
  t762 = extract<63:56>(v7306)
  t763 = extract<55:48>(v7306)
  t764 = extract<47:40>(v7306)
  t765 = extract<39:32>(v7306)
  t766 = extract<31:24>(v7306)
  t767 = extract<23:16>(v7306)
  t768 = extract<15:8>(v7306)
  t769 = (v7324 - v7341)
  t770 = extract<31:0>(v7358)
  t771 = ((v7356 == 1) ? 0x1 : 0x0)
  t772 = extract<63:56>(v7384)
  t773 = extract<55:48>(v7384)
  t774 = extract<47:40>(v7384)
  t775 = extract<39:32>(v7384)
  t776 = extract<31:24>(v7384)
  t777 = extract<23:16>(v7384)
  t778 = extract<15:8>(v7384)
  t779 = extract<63:56>(v7397)
  t780 = extract<55:48>(v7397)
  t781 = extract<47:40>(v7397)
  t782 = extract<39:32>(v7397)
  t783 = extract<31:24>(v7397)
  t784 = extract<23:16>(v7397)
  t785 = extract<15:8>(v7397)
  t786 = extract<63:56>(v7410)
  t787 = extract<55:48>(v7410)
  t788 = extract<47:40>(v7410)
  t789 = extract<39:32>(v7410)
  t790 = extract<31:24>(v7410)
  t791 = extract<23:16>(v7410)
  t792 = extract<15:8>(v7410)
  t793 = extract<63:56>(v7423)
  t794 = extract<55:48>(v7423)
  t795 = extract<47:40>(v7423)
  t796 = extract<39:32>(v7423)
  t797 = extract<31:24>(v7423)
  t798 = extract<23:16>(v7423)
  t799 = extract<15:8>(v7423)
  t800 = extract<63:56>(v7436)
  t801 = extract<55:48>(v7436)
  t802 = extract<47:40>(v7436)
  t803 = extract<39:32>(v7436)
  t804 = extract<31:24>(v7436)
  t805 = extract<23:16>(v7436)
  t806 = extract<15:8>(v7436)
  t807 = extract<63:56>(v7449)
  t808 = extract<55:48>(v7449)
  t809 = extract<47:40>(v7449)
  t810 = extract<39:32>(v7449)
  t811 = extract<31:24>(v7449)
  t812 = extract<23:16>(v7449)
  t813 = extract<15:8>(v7449)
  t814 = extract<63:56>(v7477)
  t815 = extract<55:48>(v7477)
  t816 = extract<47:40>(v7477)
  t817 = extract<39:32>(v7477)
  t818 = extract<31:24>(v7477)
  t819 = extract<23:16>(v7477)
  t820 = extract<15:8>(v7477)
  t821 = extract<63:56>(v7490)
  t822 = extract<55:48>(v7490)
  t823 = extract<47:40>(v7490)
  t824 = extract<39:32>(v7490)
  t825 = extract<31:24>(v7490)
  t826 = extract<23:16>(v7490)
  t827 = extract<15:8>(v7490)
  t828 = extract<31:0>(v7507)
  t829 = (v7701 & v7360)
  t830 = extract<63:56>(v7705)
  t831 = extract<55:48>(v7705)
  t832 = extract<47:40>(v7705)
  t833 = extract<39:32>(v7705)
  t834 = extract<31:24>(v7704)
  t835 = extract<23:16>(v7704)
  t836 = extract<15:8>(v7704)
  t837 = extract<63:56>(v6700)
  t838 = extract<55:48>(v6700)
  t839 = extract<47:40>(v6700)
  t840 = extract<39:32>(v6700)
  t841 = extract<31:24>(v6700)
  t842 = extract<23:16>(v6700)
  t843 = extract<15:8>(v6700)
  t844 = extract<31:0>(v6700)
  t845 = (v7738 & v7741)
  t846 = extract<63:56>(v7745)
  t847 = extract<55:48>(v7745)
  t848 = extract<47:40>(v7745)
  t849 = extract<39:32>(v7745)
  t850 = extract<31:24>(v7744)
  t851 = extract<23:16>(v7744)
  t852 = extract<15:8>(v7744)
  t853 = (extract<7:0>(v6700) & (((~(v6754) & ~(v6758)) == 1) ? 0x1 : 0x0))
  t854 = zext<?>(v8114)
  t855 = extract<63:56>(v8116)
  t856 = extract<55:48>(v8116)
  t857 = extract<47:40>(v8116)
  t858 = extract<39:32>(v8116)
  t859 = extract<31:24>(v8115)
  t860 = extract<23:16>(v8115)
  t861 = extract<15:8>(v8115)
  t862 = (v8133 - v8140)
  t863 = ((v8148 == 1) ? 0x1 : 0x0)
  t864 = extract<63:56>(v8213)
  t865 = extract<55:48>(v8213)
  t866 = extract<47:40>(v8213)
  t867 = extract<39:32>(v8213)
  t868 = extract<31:24>(v8213)
  t869 = extract<23:16>(v8213)
  t870 = extract<15:8>(v8213)
  t871 = (v8237 - v8244)
  t872 = (v8321 - v8328)
  t873 = ((((v8252 == 1) ? 0x1 : 0x0) & ((v8148 == 1) ? 0x1 : 0x0)) & (((~(v6754) & ~(v6758)) == 1) ? 0x1 : 0x0))
  t874 = zext<?>(v8465)
  t875 = extract<31:24>(v8466)
  t876 = extract<23:16>(v8466)
  t877 = extract<15:8>(v8466)
  t878 = (v8466 & extract<31:0>(v8345))
  t879 = extract<63:56>(v8479)
  t880 = extract<55:48>(v8479)
  t881 = extract<47:40>(v8479)
  t882 = extract<39:32>(v8479)
  t883 = extract<31:24>(v8478)
  t884 = extract<23:16>(v8478)
  t885 = extract<15:8>(v8478)
  t886 = extract<63:56>(v8501)
  t887 = extract<55:48>(v8501)
  t888 = extract<47:40>(v8501)
  t889 = extract<39:32>(v8501)
  t890 = extract<31:24>(v8501)
  t891 = extract<23:16>(v8501)
  t892 = extract<15:8>(v8501)
  t893 = extract<31:0>(v8522)
  t894 = ~(extract<7:0>(v8522))
  t895 = zext<?>(v8553)
  t896 = (v8554 & 0x1)
  t897 = extract<63:56>(v8582)
  t898 = extract<55:48>(v8582)
  t899 = extract<47:40>(v8582)
  t900 = extract<39:32>(v8582)
  t901 = extract<31:24>(v8582)
  t902 = extract<23:16>(v8582)
  t903 = extract<15:8>(v8582)
  t904 = extract<63:56>(v8509)
  t905 = extract<55:48>(v8509)
  t906 = extract<47:40>(v8509)
  t907 = extract<39:32>(v8509)
  t908 = extract<31:24>(v8509)
  t909 = extract<23:16>(v8509)
  t910 = extract<15:8>(v8509)
  t911 = extract<63:56>(v8620)
  t912 = extract<55:48>(v8620)
  t913 = extract<47:40>(v8620)
  t914 = extract<39:32>(v8620)
  t915 = extract<31:24>(v8620)
  t916 = extract<23:16>(v8620)
  t917 = extract<15:8>(v8620)
  t918 = extract<63:56>(v8668)
  t919 = extract<55:48>(v8668)
  t920 = extract<47:40>(v8668)
  t921 = extract<39:32>(v8668)
  t922 = extract<31:24>(v8668)
  t923 = extract<23:16>(v8668)
  t924 = extract<15:8>(v8668)
  t925 = extract<31:0>(v8734)
  t926 = (v8723 - v8716)
  t927 = (extract<31:0>(v8734) + zext<?>(v8760))
  t928 = (v8766 - (v8750 + zext<?>(v8784)))
  t929 = extract<63:56>(v8825)
  t930 = extract<55:48>(v8825)
  t931 = extract<47:40>(v8825)
  t932 = extract<39:32>(v8825)
  t933 = extract<31:24>(v8825)
  t934 = extract<23:16>(v8825)
  t935 = extract<15:8>(v8825)
  t936 = extract<63:56>(v8905)
  t937 = extract<55:48>(v8905)
  t938 = extract<47:40>(v8905)
  t939 = extract<39:32>(v8905)
  t940 = extract<31:24>(v8905)
  t941 = extract<23:16>(v8905)
  t942 = extract<15:8>(v8905)
  t943 = extract<63:56>(v8940)
  t944 = extract<55:48>(v8940)
  t945 = extract<47:40>(v8940)
  t946 = extract<39:32>(v8940)
  t947 = extract<31:24>(v8940)
  t948 = extract<23:16>(v8940)
  t949 = extract<15:8>(v8940)
  t950 = extract<63:56>(v8969)
  t951 = extract<55:48>(v8969)
  t952 = extract<47:40>(v8969)
  t953 = extract<39:32>(v8969)
  t954 = extract<31:24>(v8969)
  t955 = extract<23:16>(v8969)
  t956 = extract<15:8>(v8969)
  t957 = extract<63:56>(v9004)
  t958 = extract<55:48>(v9004)
  t959 = extract<47:40>(v9004)
  t960 = extract<39:32>(v9004)
  t961 = extract<31:24>(v9004)
  t962 = extract<23:16>(v9004)
  t963 = extract<15:8>(v9004)
  t964 = extract<31:0>(v9045)
  t965 = extract<31:0>(v9074)
  t966 = (extract<31:0>(v9097) & extract<31:0>(v9099))
  t967 = (v9078 + extract<31:0>(v9055))
  t968 = (v9101 | v8478)
  t969 = (extract<31:0>(v8855) & 0xfffffff)
  t970 = extract<31:0>((0xbca + v9199))
  t971 = (v9209 & 0xfffffff)
  t972 = extract<31:0>(v9222)
  t973 = (v9229 & 0xfffffff)
  t974 = (v9212 - v9201)
  t975 = (extract<31:0>(v9222) + zext<?>(v9242))
  t976 = (0xfffffff & v9248)
  t977 = extract<31:24>(v9308)
  t978 = extract<23:16>(v9308)
  t979 = extract<15:8>(v9308)
  t980 = extract<7:0>(v9308)
  t981 = extract<31:0>(v9308)
  t982 = (v9257 - v9232)
  t983 = extract<7:0>(v9329)
  t984 = extract<15:8>(v9336)
  t985 = extract<7:0>(v9336)
  t986 = extract<15:0>(v9336)
  t987 = extract<55:48>(v9415)
  t988 = extract<47:40>(v9415)
  t989 = extract<39:32>(v9415)
  t990 = extract<31:24>(v9415)
  t991 = extract<23:16>(v9415)
  t992 = extract<15:8>(v9415)
  t993 = extract<63:56>(v9566)
  t994 = extract<55:48>(v9566)
  t995 = extract<47:40>(v9566)
  t996 = extract<39:32>(v9566)
  t997 = extract<31:24>(v9566)
  t998 = extract<23:16>(v9566)
  t999 = extract<15:8>(v9566)
  t1000 = extract<63:56>(v9574)
  t1001 = extract<55:48>(v9574)
  t1002 = extract<47:40>(v9574)
  t1003 = extract<39:32>(v9574)
  t1004 = extract<31:24>(v9574)
  t1005 = extract<23:16>(v9574)
  t1006 = extract<15:8>(v9574)
  t1007 = extract<63:56>(v9606)
  t1008 = extract<55:48>(v9606)
  t1009 = extract<47:40>(v9606)
  t1010 = extract<39:32>(v9606)
  t1011 = extract<31:24>(v9606)
  t1012 = extract<23:16>(v9606)
  t1013 = extract<63:56>(v9604)
  t1014 = extract<55:48>(v9604)
  t1015 = extract<47:40>(v9604)
  t1016 = extract<39:32>(v9604)
  t1017 = extract<31:24>(v9604)
  t1018 = extract<23:16>(v9604)
  t1019 = extract<15:8>(v9604)
  t1020 = extract<7:0>(v9752)
  t1021 = (0x2 * extract<7:0>(v9752))
  t1022 = (0x3 * extract<7:0>(v9752))
  t1023 = (0x4 * extract<7:0>(v9752))
  t1024 = (0x5 * extract<7:0>(v9752))
  t1025 = (0x6 * extract<7:0>(v9752))
  t1026 = (0x7 * extract<7:0>(v9752))
  t1027 = (0x8 * extract<7:0>(v9752))
  t1028 = (0x9 * extract<7:0>(v9752))
  t1029 = (0xa * extract<7:0>(v9752))
  t1030 = (0xb * extract<7:0>(v9752))
  t1031 = (0xc * extract<7:0>(v9752))
  t1032 = (0xd * extract<7:0>(v9752))
  t1033 = (0xe * extract<7:0>(v9752))
  t1034 = (0xf * extract<7:0>(v9752))
  t1035 = (0x10 * extract<7:0>(v9752))
  t1036 = (0x11 * extract<7:0>(v9752))
  t1037 = (0x12 * extract<7:0>(v9752))
  t1038 = (0x13 * extract<7:0>(v9752))
  t1039 = (0x14 * extract<7:0>(v9752))
  t1040 = (0x15 * extract<7:0>(v9752))
  t1041 = (0x16 * extract<7:0>(v9752))
  t1042 = (0x17 * extract<7:0>(v9752))
  t1043 = (0x18 * extract<7:0>(v9752))
  t1044 = (0x19 * extract<7:0>(v9752))
  t1045 = (0x1a * extract<7:0>(v9752))
  t1046 = (0x1b * extract<7:0>(v9752))
  t1047 = (0x1c * extract<7:0>(v9752))
  t1048 = (0x1d * extract<7:0>(v9752))
  t1049 = (0x1e * extract<7:0>(v9752))
  t1050 = (0x1f * extract<7:0>(v9752))
  t1051 = (0x20 * extract<7:0>(v9752))
  t1052 = (0x21 * extract<7:0>(v9752))
  t1053 = (0x22 * extract<7:0>(v9752))
  t1054 = (0x23 * extract<7:0>(v9752))
  t1055 = (0x24 * extract<7:0>(v9752))
  t1056 = (0x25 * extract<7:0>(v9752))
  t1057 = (0x26 * extract<7:0>(v9752))
  t1058 = (0x27 * extract<7:0>(v9752))
  t1059 = (0x28 * extract<7:0>(v9752))
  t1060 = (0x29 * extract<7:0>(v9752))
  t1061 = (0x2a * extract<7:0>(v9752))
  t1062 = (0x2b * extract<7:0>(v9752))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427fad31: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e5d665: mov rbp, rsp
    rbp = v2783;

    // 0x140e5d66f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140e5d677: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x140e5d6a4: mov rcx, r8
    rcx = v2846;

    // 0x140e5d6ab: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140e5d6d4: imul r13, rcx
    r13 = v2894;

    // 0x140e5d6fb: mov rsi, rcx
    rsi = v2937;

    // 0x140e5d707: mov eax, edx
    rax = t1;

    // 0x140e5d709: and eax, ebx
    rax = t2;

    // 0x140e5d70b: lea r9d, [rdx + 0xbb8]
    r9 = t3;

    // 0x140e5d712: and r9d, ebx
    r9 = t4;

    // 0x140e5d715: mov rcx, rdx
    rcx = v2805;

    // 0x140e5d718: mov r10, rdx
    r10 = v2805;

    // 0x140e5d71f: shr rcx, 0x19
    rcx = t5;

    // 0x140e5d723: mov edx, ecx
    rdx = t6;

    // 0x140e5d725: and edx, ebx
    rdx = t7;

    // 0x140e5d72a: adc ecx, 0
    rcx = t8;

    // 0x140e5d72d: mov eax, ecx
    rax = t8;

    // 0x140e5d72f: shl rcx, 0x19
    rcx = t9;

    // 0x140e5d733: or r9, rcx
    r9 = t10;

    // 0x140e5d736: and eax, ebx
    rax = t11;

    // 0x140e5d738: mov rcx, r10
    rcx = v2978;

    // 0x140e5d73b: shr rcx, 0x32
    rcx = t12;

    // 0x140e5d741: adc cx, 0
    rcx = t13;

    // 0x140e5d745: movzx eax, cx
    rax = t14;

    // 0x140e5d748: shl rax, 0x32
    rax = t15;

    // 0x140e5d756: and r9, rcx
    r9 = t16;

    // 0x140e5d759: or r9, rax
    r9 = t17;

    // 0x140e5d75c: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x140e5d76e: mov r10, r15
    r10 = v3102;

    // 0x140e5d771: xor r10, rdx
    r10 = v3104;

    // 0x140e5d778: mov rcx, r10
    rcx = v3115;

    // 0x140e5d77f: mov rax, r10
    rax = v3115;

    // 0x140e5d796: mov r11, r15
    r11 = v3102;

    // 0x140e5d799: xor r11, r10
    r11 = v3151;

    // 0x140e5d7a0: mov rcx, r11
    rcx = v3162;

    // 0x140e5d7a7: mov rbx, r11
    rbx = v3162;

    // 0x140e5d7c9: mov r10, r15
    r10 = v3102;

    // 0x140e5d7cc: xor r10, rdx
    r10 = v3213;

    // 0x140e5d7d3: mov rcx, r10
    rcx = v3224;

    // 0x140e5d7da: mov r11, r10
    r11 = v3224;

    // 0x140e5d816: sub rax, r9
    rax = t18;

    // 0x140e5d81b: or r10, rcx
    r10 = v3255;

    // 0x140e5d82b: mov r11, r15
    r11 = v3102;

    // 0x140e5d82e: xor r11, r10
    r11 = v3326;

    // 0x140e5d835: mov rcx, r11
    rcx = v3337;

    // 0x140e5d83c: mov r14, r11
    r14 = v3337;

    // 0x140e5d86e: add r9, r8
    r9 = t19;

    // 0x140e5d871: imul rax, rcx
    rax = v3302;

    // 0x140e5d875: sub r9, r13
    r9 = t20;

    // 0x140e5d878: add r9, rax
    r9 = t21;

    // 0x140e5d87e: imul r9, rsi
    r9 = v3436;

    // 0x140e5d882: add r13, r9
    r13 = t22;

    // 0x140e5d88e: mov rax, r15
    rax = v3102;

    // 0x140e5d894: mov r13, r15
    r13 = v3102;

    // 0x140e5d8a5: mov rsi, r8
    rsi = v3502;

    // 0x140e5d8b7: add rsi, r12
    rsi = v3526;

    // 0x140e5d8c1: mov rcx, r10
    rcx = v3538;

    // 0x140e5d8c8: add rcx, rsi
    rcx = v3530;

    // 0x140e5d8e8: add r11, r11
    r11 = v3577;

    // 0x140e5d8f5: add rcx, rdx
    rcx = v3592;

    // 0x140e5d8f8: mov r9, rcx
    r9 = v3594;

    // 0x140e5d8fb: sub rcx, r11
    rcx = v3594;

    // 0x140e5d90b: mov r11, rdi
    r11 = v3568;

    // 0x140e5d921: mov rax, r15
    rax = v3102;

    // 0x140e5d9b9: mov rcx, r15
    rcx = v3102;

    // 0x140e5da23: imul r8, qword ptr [rbp - 0x20]
    r8 = v4043;

    // 0x140e5da2b: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x140e5da3d: mov r10, rdi
    r10 = v4065;

    // 0x140e5da47: mov rcx, r10
    rcx = v4078;

    // 0x140e5da4e: mov r9, r10
    r9 = v4078;

    // 0x140e5da58: mov rcx, rax
    rcx = v4063;

    // 0x140e5da5b: mov rax, qword ptr [rax]
    rax = v2710;

    // 0x140e5da62: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x140e5da6d: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x140e5da71: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x140e5da75: mov r11, qword ptr [rcx + 0xc0]
    r11 = v2390;

    // 0x140e5da83: mov r11, qword ptr [rcx + 0xf8]
    r11 = v2053;

    // 0x140e5da91: mov r11, qword ptr [rcx + 0x100]
    r11 = v2055;

    // 0x140e5da9f: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x140e5dab7: mov r11, qword ptr [rbp - 0x18]
    r11 = v3456;

    // 0x140e5dad0: mov r10, rdi
    r10 = v4065;

    // 0x140e5dada: mov rcx, r10
    rcx = v4228;

    // 0x140e5dae1: mov r8, r10
    r8 = v4228;

    // 0x140e5db0c: mov r11, rdi
    r11 = v4065;

    // 0x140e5db16: mov rcx, r11
    rcx = v4296;

    // 0x140e5db1d: mov r9, r11
    r9 = v4296;

    // 0x140e5db3b: mov r11, rdi
    r11 = v4065;

    // 0x140e5db45: mov rcx, r11
    rcx = v4354;

    // 0x140e5db4c: mov rbx, r11
    rbx = v4354;

    // 0x140e5db93: mov rcx, rdi
    rcx = v4444;

    // 0x140e5db9a: mov r10, rdi
    r10 = v4444;

    // 0x140e5dbc5: mov r14, rcx
    r14 = v4505;

    // 0x140e5dbd6: mov r9, rax
    r9 = v4135;

    // 0x140e5dbd9: xor r9, r8
    r9 = t23;

    // 0x140e5dbdc: imul r9, r8
    r9 = t24;

    // 0x140e5dbe0: mov rcx, r9
    rcx = v4536;

    // 0x140e5dbe3: shr rcx, 0x3c
    rcx = t25;

    // 0x140e5dbe7: mov rdi, r9
    rdi = v4536;

    // 0x140e5dbea: shr rdi, 0x20
    rdi = t26;

    // 0x140e5dbee: shr rdi, cl
    rdi = t27;

    // 0x140e5dbfb: mov r11, rax
    r11 = v4135;

    // 0x140e5dbfe: xor r11, r10
    r11 = t28;

    // 0x140e5dc01: imul r11, r10
    r11 = t29;

    // 0x140e5dc05: mov rcx, r11
    rcx = v4576;

    // 0x140e5dc08: shr rcx, 0x3c
    rcx = t30;

    // 0x140e5dc0c: mov rbx, r11
    rbx = v4576;

    // 0x140e5dc0f: shr rbx, 0x20
    rbx = t31;

    // 0x140e5dc13: shr rbx, cl
    rbx = t32;

    // 0x140e5dc16: xor rdi, r9
    rdi = t33;

    // 0x140e5dc19: imul rdi, r8
    rdi = t34;

    // 0x140e5dc1d: xor rbx, r11
    rbx = t35;

    // 0x140e5dc20: imul rbx, r10
    rbx = t36;

    // 0x140e5dc24: xor rbx, rdi
    rbx = t37;

    // 0x140e5dc31: xor r8, rbx
    r8 = t38;

    // 0x140e5dc3e: mov r10, rax
    r10 = v4135;

    // 0x140e5dc41: xor r10, r9
    r10 = t39;

    // 0x140e5dc44: imul r10, r9
    r10 = t40;

    // 0x140e5dc48: mov rcx, r10
    rcx = v4654;

    // 0x140e5dc4b: shr rcx, 0x3c
    rcx = t41;

    // 0x140e5dc4f: mov r11, r10
    r11 = v4654;

    // 0x140e5dc52: shr r11, 0x20
    r11 = t42;

    // 0x140e5dc56: shr r11, cl
    r11 = t43;

    // 0x140e5dc59: xor r11, r10
    r11 = t44;

    // 0x140e5dc5c: imul r11, r9
    r11 = t45;

    // 0x140e5dc60: xor r11, rdi
    r11 = t46;

    // 0x140e5dc6d: xor r10, r11
    r10 = t47;

    // 0x140e5dc7a: mov r11, rax
    r11 = v4135;

    // 0x140e5dc7d: xor r11, r9
    r11 = t48;

    // 0x140e5dc80: imul r11, r9
    r11 = t49;

    // 0x140e5dc84: mov rcx, r11
    rcx = v4721;

    // 0x140e5dc87: shr rcx, 0x3c
    rcx = t50;

    // 0x140e5dc8b: mov rbx, r11
    rbx = v4721;

    // 0x140e5dc8e: shr rbx, 0x20
    rbx = t51;

    // 0x140e5dc92: shr rbx, cl
    rbx = t52;

    // 0x140e5dc95: or r10, r8
    r10 = t53;

    // 0x140e5dc98: xor rbx, r11
    rbx = t54;

    // 0x140e5dc9b: imul rbx, r9
    rbx = t55;

    // 0x140e5dc9f: xor rbx, rdi
    rbx = t56;

    // 0x140e5dcac: xor rcx, rbx
    rcx = t57;

    // 0x140e5dcb3: mov r13, qword ptr [rbp - 0x30]
    r13 = v2807;

    // 0x140e5dcba: mov r8, qword ptr [rbp - 0x10]
    r8 = v2846;

    // 0x140e5dccf: sub r9, rsi
    r9 = v4812;

    // 0x140e5dcd2: imul r9, rbx
    r9 = v4814;

    // 0x140e5dcd6: or rcx, r10
    rcx = t58;

    // 0x140e5dcde: sete cl
    rcx = t59;

    // 0x140e5dce1: and ecx, r8d
    rcx = t60;

    // 0x140e5dce4: mov r10, rcx
    r10 = v4838;

    // 0x140e5dcf5: xor rax, r8
    rax = t61;

    // 0x140e5dcf8: imul rax, r8
    rax = t62;

    // 0x140e5dcfc: mov rcx, rax
    rcx = v4867;

    // 0x140e5dcff: shr rcx, 0x3c
    rcx = t63;

    // 0x140e5dd03: mov rbx, rax
    rbx = v4867;

    // 0x140e5dd06: shr rbx, 0x20
    rbx = t64;

    // 0x140e5dd0a: shr rbx, cl
    rbx = t65;

    // 0x140e5dd0d: xor rbx, rax
    rbx = t66;

    // 0x140e5dd10: imul rbx, r8
    rbx = t67;

    // 0x140e5dd14: xor rbx, rdi
    rbx = t68;

    // 0x140e5dd1b: add r9, rsi
    r9 = v4822;

    // 0x140e5dd1e: mov rax, rbx
    rax = v4907;

    // 0x140e5dd21: sub rax, r9
    rax = t69;

    // 0x140e5dd2e: add r14, rax
    r14 = t70;

    // 0x140e5dd31: imul r14, r10
    r14 = t71;

    // 0x140e5dd58: mov rbx, rcx
    rbx = v4988;

    // 0x140e5dd65: mov rdi, rdx
    rdi = v4137;

    // 0x140e5dd68: xor rdi, rax
    rdi = t72;

    // 0x140e5dd6b: imul rdi, rax
    rdi = t73;

    // 0x140e5dd6f: mov rcx, rdi
    rcx = v5003;

    // 0x140e5dd72: shr rcx, 0x3c
    rcx = t74;

    // 0x140e5dd76: mov rsi, rdi
    rsi = v5003;

    // 0x140e5dd79: shr rsi, 0x20
    rsi = t75;

    // 0x140e5dd7d: shr rsi, cl
    rsi = t76;

    // 0x140e5dd80: add r14, r9
    r14 = t77;

    // 0x140e5dd83: xor rsi, rdi
    rsi = t78;

    // 0x140e5dd86: imul rsi, rax
    rsi = t79;

    // 0x140e5dd94: mov r8, rdx
    r8 = v4137;

    // 0x140e5dd97: xor r8, rdi
    r8 = t80;

    // 0x140e5dd9a: imul r8, rdi
    r8 = t81;

    // 0x140e5dd9e: mov rcx, r8
    rcx = v5062;

    // 0x140e5dda1: shr rcx, 0x3c
    rcx = t82;

    // 0x140e5dda5: mov rax, r8
    rax = v5062;

    // 0x140e5dda8: shr rax, 0x20
    rax = t83;

    // 0x140e5ddac: shr rax, cl
    rax = t84;

    // 0x140e5ddaf: xor rax, r8
    rax = t85;

    // 0x140e5ddb2: imul rax, rdi
    rax = t86;

    // 0x140e5ddb6: xor rsi, rax
    rsi = t87;

    // 0x140e5ddc3: xor rcx, rsi
    rcx = t88;

    // 0x140e5ddc6: mov r9, rcx
    r9 = v5111;

    // 0x140e5ddd7: mov r8, rdx
    r8 = v4137;

    // 0x140e5ddda: xor r8, rdi
    r8 = t89;

    // 0x140e5dddd: imul r8, rdi
    r8 = t90;

    // 0x140e5dde1: mov rcx, r8
    rcx = v5142;

    // 0x140e5dde4: shr rcx, 0x3c
    rcx = t91;

    // 0x140e5dde8: mov rsi, r8
    rsi = v5142;

    // 0x140e5ddeb: shr rsi, 0x20
    rsi = t92;

    // 0x140e5ddef: shr rsi, cl
    rsi = t93;

    // 0x140e5ddf2: xor rsi, r8
    rsi = t94;

    // 0x140e5ddf5: imul rsi, rdi
    rsi = t95;

    // 0x140e5ddf9: xor rsi, rax
    rsi = t96;

    // 0x140e5de06: mov r8, rdx
    r8 = v4137;

    // 0x140e5de09: xor r8, rdi
    r8 = t97;

    // 0x140e5de0c: imul r8, rdi
    r8 = t98;

    // 0x140e5de10: mov rcx, r8
    rcx = v5200;

    // 0x140e5de13: shr rcx, 0x3c
    rcx = t99;

    // 0x140e5de17: mov r11, r8
    r11 = v5200;

    // 0x140e5de1a: shr r11, 0x20
    r11 = t100;

    // 0x140e5de1e: shr r11, cl
    r11 = t101;

    // 0x140e5de2b: xor rcx, rsi
    rcx = t102;

    // 0x140e5de2e: mov r15, rcx
    r15 = v5231;

    // 0x140e5de35: xor r11, r8
    r11 = t103;

    // 0x140e5de38: imul r11, rdi
    r11 = t104;

    // 0x140e5de3c: xor r11, rax
    r11 = t105;

    // 0x140e5de49: xor r12, r11
    r12 = t106;

    // 0x140e5de58: mov rdi, rbx
    rdi = v4990;

    // 0x140e5de68: sub rbx, r14
    rbx = t107;

    // 0x140e5de72: imul rbx, rcx
    rbx = v5304;

    // 0x140e5de76: mov rcx, r15
    rcx = v5238;

    // 0x140e5de79: or rcx, r9
    rcx = t108;

    // 0x140e5de7e: or rcx, r12
    rcx = t109;

    // 0x140e5de81: sete sil
    rsi = t110;

    // 0x140e5de85: and edi, esi
    rdi = t111;

    // 0x140e5de87: mov r10, rdi
    r10 = v5355;

    // 0x140e5de98: xor rdx, rsi
    rdx = t112;

    // 0x140e5de9b: imul rdx, rsi
    rdx = t113;

    // 0x140e5de9f: mov rcx, rdx
    rcx = v5384;

    // 0x140e5dea2: shr rcx, 0x3c
    rcx = t114;

    // 0x140e5dea6: mov rdi, rdx
    rdi = v5384;

    // 0x140e5dea9: shr rdi, 0x20
    rdi = t115;

    // 0x140e5dead: shr rdi, cl
    rdi = t116;

    // 0x140e5deb0: xor rdi, rdx
    rdi = t117;

    // 0x140e5deb3: imul rdi, rsi
    rdi = t118;

    // 0x140e5deb7: xor rdi, rax
    rdi = t119;

    // 0x140e5deba: sub rdi, r14
    rdi = t120;

    // 0x140e5debd: sub rdi, rbx
    rdi = t121;

    // 0x140e5deca: mov r9, qword ptr [rbp - 0x50]
    r9 = v2805;

    // 0x140e5dece: mov r11, r9
    r11 = v5449;

    // 0x140e5ded1: xor r11, rdx
    r11 = t122;

    // 0x140e5ded4: imul r11, rdx
    r11 = t123;

    // 0x140e5ded8: mov rcx, r11
    rcx = v5460;

    // 0x140e5dedb: shr rcx, 0x3c
    rcx = t124;

    // 0x140e5dedf: mov rax, r11
    rax = v5460;

    // 0x140e5dee2: shr rax, 0x20
    rax = t125;

    // 0x140e5dee6: shr rax, cl
    rax = t126;

    // 0x140e5def3: add r8, rdi
    r8 = t127;

    // 0x140e5def6: xor rax, r11
    rax = t128;

    // 0x140e5def9: imul rax, rdx
    rax = t129;

    // 0x140e5df07: mov r11, r9
    r11 = v5449;

    // 0x140e5df0a: xor r11, rdi
    r11 = t130;

    // 0x140e5df0d: imul r11, rdi
    r11 = t131;

    // 0x140e5df11: mov rcx, r11
    rcx = v5521;

    // 0x140e5df14: shr rcx, 0x3c
    rcx = t132;

    // 0x140e5df18: mov rdx, r11
    rdx = v5521;

    // 0x140e5df1b: shr rdx, 0x20
    rdx = t133;

    // 0x140e5df1f: shr rdx, cl
    rdx = t134;

    // 0x140e5df22: xor rdx, r11
    rdx = t135;

    // 0x140e5df25: imul rdx, rdi
    rdx = t136;

    // 0x140e5df29: xor rdx, rax
    rdx = t137;

    // 0x140e5df36: mov r11, r9
    r11 = v5449;

    // 0x140e5df39: xor r11, rdi
    r11 = t138;

    // 0x140e5df3c: imul r11, rdi
    r11 = t139;

    // 0x140e5df40: mov rcx, r11
    rcx = v5579;

    // 0x140e5df43: shr rcx, 0x3c
    rcx = t140;

    // 0x140e5df47: mov r15, r11
    r15 = v5579;

    // 0x140e5df4a: shr r15, 0x20
    r15 = t141;

    // 0x140e5df4e: shr r15, cl
    r15 = t142;

    // 0x140e5df5b: xor rcx, rdx
    rcx = t143;

    // 0x140e5df5e: xor r15, r11
    r15 = t144;

    // 0x140e5df61: imul r15, rdi
    r15 = t145;

    // 0x140e5df65: xor r15, rax
    r15 = t146;

    // 0x140e5df72: xor rdx, r15
    rdx = t147;

    // 0x140e5df75: or rdx, rcx
    rdx = t148;

    // 0x140e5df82: mov r11, r9
    r11 = v5449;

    // 0x140e5df85: xor r11, rdi
    r11 = t149;

    // 0x140e5df88: imul r11, rdi
    r11 = t150;

    // 0x140e5df8c: mov rcx, r11
    rcx = v5662;

    // 0x140e5df8f: shr rcx, 0x3c
    rcx = t151;

    // 0x140e5df93: mov r15, r11
    r15 = v5662;

    // 0x140e5df96: shr r15, 0x20
    r15 = t152;

    // 0x140e5df9a: shr r15, cl
    r15 = t153;

    // 0x140e5df9d: xor r15, r11
    r15 = t154;

    // 0x140e5dfa0: imul r15, rdi
    r15 = t155;

    // 0x140e5dfa4: xor r15, rax
    r15 = t156;

    // 0x140e5dfb1: xor rcx, r15
    rcx = t157;

    // 0x140e5dfb4: imul r8, r10
    r8 = t158;

    // 0x140e5dfb8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2937;

    // 0x140e5dfbe: mov r10, r13
    r10 = v4788;

    // 0x140e5dfc4: lea r13, [rbx + r8]
    r13 = t159;

    // 0x140e5dfc8: add r13, r14
    r13 = t160;

    // 0x140e5dfd5: sub rax, r13
    rax = t161;

    // 0x140e5dfe0: imul rax, rdi
    rax = v5747;

    // 0x140e5dfe7: or rcx, rdx
    rcx = t162;

    // 0x140e5dfea: sete r9b
    r9 = t163;

    // 0x140e5dff8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3102;

    // 0x140e5dffc: xor rdx, r15
    rdx = v5788;

    // 0x140e5e003: mov rcx, rdx
    rcx = v5799;

    // 0x140e5e00a: mov rdi, rdx
    rdi = v5799;

    // 0x140e5e014: or r9d, dword ptr [rbp - 0xb8]
    r9 = t164;

    // 0x140e5e01b: and r9d, esi
    r9 = t165;

    // 0x140e5e02c: mov rcx, rdi
    rcx = v5855;

    // 0x140e5e02f: sub rcx, r14
    rcx = t166;

    // 0x140e5e032: sub rcx, rbx
    rcx = t167;

    // 0x140e5e035: sub rcx, r8
    rcx = t168;

    // 0x140e5e038: sub rcx, rax
    rcx = t169;

    // 0x140e5e045: add rdx, rcx
    rdx = t170;

    // 0x140e5e048: add r13, qword ptr [rbp - 0x38]
    r13 = t171;

    // 0x140e5e04c: add r13, rax
    r13 = t172;

    // 0x140e5e059: add r11, r13
    r11 = t173;

    // 0x140e5e05c: imul rdx, r9
    rdx = t174;

    // 0x140e5e060: add r11, rdx
    r11 = t175;

    // 0x140e5e063: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5312;

    // 0x140e5e067: or rcx, qword ptr [rbp - 0x58]
    rcx = t176;

    // 0x140e5e06f: mov r13, qword ptr [rbp - 0x90]
    r13 = v4122;

    // 0x140e5e076: mov r8, qword ptr [rbp - 0x88]
    r8 = v4152;

    // 0x140e5e07d: sub r13, r8
    r13 = t177;

    // 0x140e5e080: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4794;

    // 0x140e5e084: or rsi, qword ptr [rbp - 0x28]
    rsi = t178;

    // 0x140e5e08c: or rsi, rcx
    rsi = t179;

    // 0x140e5e08f: mov rax, rsi
    rax = v5996;

    // 0x140e5e092: imul rax, r13
    rax = t180;

    // 0x140e5e0a3: sub rdx, r8
    rdx = t181;

    // 0x140e5e0a6: mov r10, r8
    r10 = v5966;

    // 0x140e5e0a9: sub rdx, rax
    rdx = t182;

    // 0x140e5e0b6: add r8, rdx
    r8 = t183;

    // 0x140e5e0b9: lea rdx, [rax + r10]
    rdx = t184;

    // 0x140e5e0bd: sub r13, rax
    r13 = t185;

    // 0x140e5e0c0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5755;

    // 0x140e5e0c4: imul r8, rbx
    r8 = v6038;

    // 0x140e5e0c8: add rdx, r8
    rdx = t186;

    // 0x140e5e0cb: sub r13, r8
    r13 = t187;

    // 0x140e5e0ce: imul r13, r9
    r13 = t188;

    // 0x140e5e0d2: add r13, rdx
    r13 = t189;

    // 0x140e5e0d5: mov al, byte ptr [rbp - 3]
    rax = t190;

    // 0x140e5e0d8: mov r14b, byte ptr [rbp - 1]
    r14 = t191;

    // 0x140e5e0dc: or al, r14b
    rax = t192;

    // 0x140e5e0e5: or rdx, r9
    rdx = v5837;

    // 0x140e5e0f2: imul r8, rdx
    r8 = t193;

    // 0x140e5e100: add rax, r8
    rax = t194;

    // 0x140e5e103: imul rax, qword ptr [rbp - 0x50]
    rax = t195;

    // 0x140e5e112: imul r8, rdx
    r8 = t196;

    // 0x140e5e120: add r10, r8
    r10 = t197;

    // 0x140e5e123: imul r10, qword ptr [rbp - 0xc8]
    r10 = t198;

    // 0x140e5e12b: mov r8, rbx
    r8 = v6056;

    // 0x140e5e12e: or r8, r9
    r8 = t199;

    // 0x140e5e131: or rsi, r8
    rsi = t200;

    // 0x140e5e134: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3102;

    // 0x140e5e138: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3853;

    // 0x140e5e142: imul rdx, rsi
    rdx = t201;

    // 0x140e5e146: add rdx, r15
    rdx = t202;

    // 0x140e5e149: or r12, qword ptr [rbp - 0x68]
    r12 = t203;

    // 0x140e5e14d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4178;

    // 0x140e5e154: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4165;

    // 0x140e5e15b: sub r15, rsi
    r15 = t204;

    // 0x140e5e15e: mov cl, byte ptr [rbp - 2]
    rcx = t205;

    // 0x140e5e161: or r14b, cl
    r14 = t191;

    // 0x140e5e164: or r12, qword ptr [rbp - 0x70]
    r12 = t206;

    // 0x140e5e168: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x140e5e18d: setne al
    rax = t207;

    // 0x140e5e190: or al, cl
    rax = t207;

    // 0x140e5e192: and al, r14b
    rax = t208;

    // 0x140e5e195: movzx eax, al
    rax = t209;

    // 0x140e5e198: or rax, r8
    rax = t210;

    // 0x140e5e19b: imul rax, r15
    rax = t211;

    // 0x140e5e19f: add rax, rsi
    rax = t212;

    // 0x140e5e1b8: mov r8, qword ptr [rbp - 0x38]
    r8 = v4109;

    // 0x140e5e1bc: mov rdx, r8
    rdx = v6348;

    // 0x140e5e1d2: mov rcx, rbx
    rcx = v6056;

    // 0x140e5e1d5: imul rsi, rbx
    rsi = v6362;

    // 0x140e5e1f9: imul rdi, r9
    rdi = t213;

    // 0x140e5e1fd: add rax, rdi
    rax = t214;

    // 0x140e5e212: add rax, qword ptr [rbp - 0x78]
    rax = t215;

    // 0x140e5e216: imul rax, qword ptr [rbp - 0x28]
    rax = t216;

    // 0x140e5e21b: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4139;

    // 0x140e5e222: mov rsi, r8
    rsi = v6348;

    // 0x140e5e235: add rdx, rax
    rdx = t217;

    // 0x140e5e24a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4505;

    // 0x140e5e26a: add rdx, rsi
    rdx = v6512;

    // 0x140e5e26d: imul rdx, qword ptr [rbp - 0x18]
    rdx = t218;

    // 0x140e5e272: sub rsi, rdx
    rsi = t219;

    // 0x140e5e27f: add rdi, rsi
    rdi = t220;

    // 0x140e5e282: imul rdi, qword ptr [rbp - 0x10]
    rdi = t221;

    // 0x140e5e287: sub rsi, rdi
    rsi = t222;

    // 0x140e5e294: add r8, rsi
    r8 = t223;

    // 0x140e5e297: imul r8, rcx
    r8 = v6558;

    // 0x140e5e29b: sub rsi, r8
    rsi = t224;

    // 0x140e5e2a8: add r10, rsi
    r10 = t225;

    // 0x140e5e2ab: imul r10, r9
    r10 = t226;

    // 0x140e5e2af: add rax, rbx
    rax = v6457;

    // 0x140e5e2b2: add rax, rdx
    rax = t227;

    // 0x140e5e2b5: add rax, rdi
    rax = t228;

    // 0x140e5e2b8: add rax, r8
    rax = t229;

    // 0x140e5e2bb: add rax, r10
    rax = t230;

    // 0x140e5e2c8: add rdx, rax
    rdx = t231;

    // 0x140e5e2cb: add rdx, r11
    rdx = t232;

    // 0x140e5e2d5: pop rbp
    rbp = v2057;

    // 0x140182912: mov rbp, rsp
    rbp = v6663;

    // 0x14018291c: mov r10, qword ptr [r12 + 0xa8]
    r10 = v6153;

    // 0x14018292b: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140182933: mov r13, qword ptr [r12 + 0x198]
    r13 = v6424;

    // 0x140182945: xor rax, r13
    rax = t233;

    // 0x14018294f: mov rdx, rcx
    rdx = v6711;

    // 0x140182955: mov rsi, rdx
    rsi = v6715;

    // 0x140182958: sub rsi, rax
    rsi = t234;

    // 0x140182965: add rdi, rsi
    rdi = t235;

    // 0x140182978: seta r9b
    r9 = t236;

    // 0x14018298f: seta bl
    rbx = t237;

    // 0x1401829a5: setb r11b
    r11 = t238;

    // 0x1401829ad: mov ebx, r11d
    rbx = t239;

    // 0x1401829b0: or bl, r9b
    rbx = t240;

    // 0x1401829b3: movzx esi, bl
    rsi = t241;

    // 0x1401829b6: imul rdi, rsi
    rdi = t242;

    // 0x1401829ba: add rax, r8
    rax = t243;

    // 0x1401829bd: add rax, rdi
    rax = t244;

    // 0x1401829ca: xor r15, r13
    r15 = t245;

    // 0x1401829cd: sub rdx, r15
    rdx = t246;

    // 0x1401829da: add rdi, rdx
    rdi = t247;

    // 0x1401829dd: imul rdi, rsi
    rdi = t248;

    // 0x1401829e1: add r15, r8
    r15 = t249;

    // 0x1401829eb: add r15, rdi
    r15 = t250;

    // 0x1401829f8: xor rdi, r13
    rdi = t251;

    // 0x1401829fb: add rdi, r10
    rdi = t252;

    // 0x1401829fe: sub rcx, rdi
    rcx = t253;

    // 0x140182a0b: add r9, rcx
    r9 = t254;

    // 0x140182a0e: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140182a16: imul r9, rsi
    r9 = t255;

    // 0x140182a1a: add r9, rdi
    r9 = t256;

    // 0x140182a2b: xor rcx, r13
    rcx = t257;

    // 0x140182a3b: add rsi, rcx
    rsi = t258;

    // 0x140182a4c: mov r8, rdx
    r8 = v6956;

    // 0x140182a4f: xor r8, rdi
    r8 = t259;

    // 0x140182a52: imul r8, rdi
    r8 = t260;

    // 0x140182a56: mov rcx, r8
    rcx = v7030;

    // 0x140182a59: shr rcx, 0x3c
    rcx = t261;

    // 0x140182a5d: mov rsi, r8
    rsi = v7030;

    // 0x140182a60: shr rsi, 0x20
    rsi = t262;

    // 0x140182a64: shr rsi, cl
    rsi = t263;

    // 0x140182a67: xor rsi, r8
    rsi = t264;

    // 0x140182a74: mov r9, rdx
    r9 = v6956;

    // 0x140182a77: xor r9, r8
    r9 = t265;

    // 0x140182a7a: imul r9, r8
    r9 = t266;

    // 0x140182a7e: mov rcx, r9
    rcx = v7077;

    // 0x140182a81: shr rcx, 0x3c
    rcx = t267;

    // 0x140182a85: mov r10, r9
    r10 = v7077;

    // 0x140182a88: shr r10, 0x20
    r10 = t268;

    // 0x140182a8c: shr r10, cl
    r10 = t269;

    // 0x140182a8f: imul rsi, rdi
    rsi = t270;

    // 0x140182a93: xor r10, r9
    r10 = t271;

    // 0x140182a96: imul r10, r8
    r10 = t272;

    // 0x140182a9a: mov r11, r10
    r11 = v7117;

    // 0x140182aa7: mov r8, rdx
    r8 = v6956;

    // 0x140182aaa: xor r8, rdi
    r8 = t273;

    // 0x140182aad: imul r8, rdi
    r8 = t274;

    // 0x140182ab1: mov rcx, r8
    rcx = v7134;

    // 0x140182ab4: shr rcx, 0x3c
    rcx = t275;

    // 0x140182ab8: mov r9, r8
    r9 = v7134;

    // 0x140182abb: shr r9, 0x20
    r9 = t276;

    // 0x140182abf: shr r9, cl
    r9 = t277;

    // 0x140182ac2: xor r9, r8
    r9 = t278;

    // 0x140182ac5: imul r9, rdi
    r9 = t279;

    // 0x140182ac9: xor r9, rsi
    r9 = t280;

    // 0x140182ad6: xor rdi, r9
    rdi = t281;

    // 0x140182ae3: mov r9, rdx
    r9 = v6956;

    // 0x140182ae6: xor r9, r8
    r9 = t282;

    // 0x140182ae9: imul r9, r8
    r9 = t283;

    // 0x140182aed: mov rcx, r9
    rcx = v7201;

    // 0x140182af0: shr rcx, 0x3c
    rcx = t284;

    // 0x140182af4: mov r10, r9
    r10 = v7201;

    // 0x140182af7: shr r10, 0x20
    r10 = t285;

    // 0x140182afb: shr r10, cl
    r10 = t286;

    // 0x140182afe: xor r10, r9
    r10 = t287;

    // 0x140182b01: imul r10, r8
    r10 = t288;

    // 0x140182b05: xor r10, rsi
    r10 = t289;

    // 0x140182b12: xor r8, r10
    r8 = t290;

    // 0x140182b1f: xor rdx, r9
    rdx = t291;

    // 0x140182b22: imul rdx, r9
    rdx = t292;

    // 0x140182b26: mov rcx, rdx
    rcx = v7266;

    // 0x140182b29: shr rcx, 0x3c
    rcx = t293;

    // 0x140182b2d: mov r10, rdx
    r10 = v7266;

    // 0x140182b30: shr r10, 0x20
    r10 = t294;

    // 0x140182b34: shr r10, cl
    r10 = t295;

    // 0x140182b37: xor r10, rdx
    r10 = t296;

    // 0x140182b3a: imul r10, r9
    r10 = t297;

    // 0x140182b3e: xor r11, rsi
    r11 = t298;

    // 0x140182b48: xor r10, rsi
    r10 = t299;

    // 0x140182b55: add rdx, r11
    rdx = t300;

    // 0x140182b67: sete sil
    rsi = t301;

    // 0x140182b6b: mov r11d, esi
    r11 = t302;

    // 0x140182b73: or r8, rdi
    r8 = t303;

    // 0x140182b76: mov rcx, qword ptr [r12]
    rcx = v5936;

    // 0x140182b7e: mov rcx, qword ptr [r12 + 8]
    rcx = v6082;

    // 0x140182b87: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140182b90: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140182b9c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v6133;

    // 0x140182bab: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140182bba: mov rcx, r12
    rcx = v6232;

    // 0x140182bc1: mov r12, qword ptr [r12 + 0xf0]
    r12 = v6189;

    // 0x140182bc9: mov rdi, qword ptr [rcx + 0x100]
    rdi = v6320;

    // 0x140182bd4: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x140182bf0: sete bl
    rbx = t304;

    // 0x140182c00: mov r9, r8
    r9 = v7505;

    // 0x140182c03: xor r9, rsi
    r9 = v7516;

    // 0x140182c0a: mov rcx, r9
    rcx = v7527;

    // 0x140182c11: mov rdi, r9
    rdi = v7527;

    // 0x140182c18: shr rdi, cl
    rdi = v7542;

    // 0x140182c25: mov r14, r8
    r14 = v7505;

    // 0x140182c28: xor r14, r10
    r14 = v7556;

    // 0x140182c2f: mov rcx, r14
    rcx = v7567;

    // 0x140182c36: mov rax, r14
    rax = v7567;

    // 0x140182c68: mov r9, r8
    r9 = v7505;

    // 0x140182c6b: xor r9, rdi
    r9 = v7634;

    // 0x140182c72: mov rcx, r9
    rcx = v7645;

    // 0x140182c79: mov r10, r9
    r10 = v7645;

    // 0x140182c9a: mov edi, ebx
    rdi = t305;

    // 0x140182c9c: and edi, r11d
    rdi = t306;

    // 0x140182ca6: imul rdx, rdi
    rdx = t307;

    // 0x140182cae: mov edi, r13d
    rdi = t308;

    // 0x140182cb1: mov ebx, dword ptr [rbp - 0x10]
    rbx = t309;

    // 0x140182cb4: and edi, ebx
    rdi = t310;

    // 0x140182cc4: sub r9, rdx
    r9 = t311;

    // 0x140182cc7: add r9, 0x2ab4f
    r9 = t312;

    // 0x140182cce: imul r9, rdi
    r9 = t313;

    // 0x140182ce3: mov r10, r8
    r10 = v7505;

    // 0x140182ce6: xor r10, rdi
    r10 = v7794;

    // 0x140182ced: mov rcx, r10
    rcx = v7805;

    // 0x140182cf4: mov r14, r10
    r14 = v7805;

    // 0x140182d05: and bl, sil
    rbx = t314;

    // 0x140182d1e: mov r11, rsi
    r11 = v7876;

    // 0x140182d2b: mov r10, r8
    r10 = v7505;

    // 0x140182d2e: xor r10, rdi
    r10 = v7880;

    // 0x140182d35: mov rcx, r10
    rcx = v7891;

    // 0x140182d3c: mov rsi, r10
    rsi = v7891;

    // 0x140182d5a: add r9, rdx
    r9 = t315;

    // 0x140182d5d: sub rsi, r9
    rsi = t316;

    // 0x140182d6a: mov rdi, r12
    rdi = v7475;

    // 0x140182d6d: xor rdi, rdx
    rdi = t317;

    // 0x140182d70: imul rdi, rdx
    rdi = t318;

    // 0x140182d74: mov rcx, rdi
    rcx = v7985;

    // 0x140182d77: shr rcx, 0x3c
    rcx = t319;

    // 0x140182d7b: mov rax, rdi
    rax = v7985;

    // 0x140182d7e: shr rax, 0x20
    rax = t320;

    // 0x140182d82: shr rax, cl
    rax = t321;

    // 0x140182d8f: add r10, rsi
    r10 = t322;

    // 0x140182d92: xor rax, rdi
    rax = t323;

    // 0x140182d95: imul rax, rdx
    rax = t324;

    // 0x140182da3: mov rsi, r12
    rsi = v7475;

    // 0x140182da6: xor rsi, rdx
    rsi = t325;

    // 0x140182da9: imul rsi, rdx
    rsi = t326;

    // 0x140182dad: mov rcx, rsi
    rcx = v8046;

    // 0x140182db0: shr rcx, 0x3c
    rcx = t327;

    // 0x140182db4: mov r14, rsi
    r14 = v8046;

    // 0x140182db7: shr r14, 0x20
    r14 = t328;

    // 0x140182dbb: shr r14, cl
    r14 = t329;

    // 0x140182dbe: xor r14, rsi
    r14 = t330;

    // 0x140182dc1: imul r14, rdx
    r14 = t331;

    // 0x140182dc9: mov ecx, r13d
    rcx = t332;

    // 0x140182dcc: mov r11, qword ptr [rbp - 0x48]
    r11 = v6760;

    // 0x140182dd0: and cl, r11b
    rcx = t333;

    // 0x140182dd3: lea rdi, [r9 + r10]
    rdi = v7958;

    // 0x140182de1: sub rsi, rdi
    rsi = t334;

    // 0x140182de4: movzx ecx, cl
    rcx = t335;

    // 0x140182deb: imul rsi, rcx
    rsi = t336;

    // 0x140182def: xor r14, rax
    r14 = t337;

    // 0x140182e1f: mov rbx, r12
    rbx = v7475;

    // 0x140182e22: xor rbx, rdx
    rbx = t338;

    // 0x140182e25: imul rbx, rdx
    rbx = t339;

    // 0x140182e29: mov rcx, rbx
    rcx = v8180;

    // 0x140182e2c: shr rcx, 0x3c
    rcx = t340;

    // 0x140182e30: mov r14, rbx
    r14 = v8180;

    // 0x140182e33: shr r14, 0x20
    r14 = t341;

    // 0x140182e37: shr r14, cl
    r14 = t342;

    // 0x140182e44: mov r15, qword ptr [rbp - 0x20]
    r15 = v6962;

    // 0x140182e48: mov r13, qword ptr [rbp - 0x18]
    r13 = v7000;

    // 0x140182e50: xor r14, rbx
    r14 = t343;

    // 0x140182e53: imul r14, rdx
    r14 = t344;

    // 0x140182e57: xor r14, rax
    r14 = t345;

    // 0x140182e67: sete dl
    rdx = t346;

    // 0x140182e74: mov r15, r12
    r15 = v7475;

    // 0x140182e77: xor r15, rbx
    r15 = t347;

    // 0x140182e7a: imul r15, rbx
    r15 = t348;

    // 0x140182e7e: mov rcx, r15
    rcx = v8267;

    // 0x140182e81: shr rcx, 0x3c
    rcx = t349;

    // 0x140182e85: mov r14, r15
    r14 = v8267;

    // 0x140182e88: shr r14, 0x20
    r14 = t350;

    // 0x140182e8c: shr r14, cl
    r14 = t351;

    // 0x140182e8f: xor r14, r15
    r14 = t352;

    // 0x140182e92: imul r14, rbx
    r14 = t353;

    // 0x140182e96: and dl, byte ptr [rbp - 4]
    rdx = t354;

    // 0x140182e99: and dl, r11b
    rdx = t355;

    // 0x140182e9c: xor r14, rax
    r14 = t356;

    // 0x140182eae: sete bl
    rbx = t357;

    // 0x140182ebb: xor r12, r14
    r12 = t358;

    // 0x140182ebe: imul r12, r14
    r12 = t359;

    // 0x140182ec2: mov rcx, r12
    rcx = v8356;

    // 0x140182ec5: shr rcx, 0x3c
    rcx = t360;

    // 0x140182ec9: mov r11, r12
    r11 = v8356;

    // 0x140182ecc: shr r11, 0x20
    r11 = t361;

    // 0x140182ed0: shr r11, cl
    r11 = t362;

    // 0x140182ed3: xor r11, r12
    r11 = t363;

    // 0x140182ed6: imul r11, r14
    r11 = t364;

    // 0x140182eda: xor r11, rax
    r11 = t365;

    // 0x140182edd: mov rax, r11
    rax = v8396;

    // 0x140182ee0: sub rax, r9
    rax = t366;

    // 0x140182ee3: sub rax, r10
    rax = v8405;

    // 0x140182ee6: sub rax, rsi
    rax = t367;

    // 0x140182ef3: add rcx, rax
    rcx = t368;

    // 0x140182ef6: add rdi, qword ptr [rbp - 0x50]
    rdi = t369;

    // 0x140182efa: add rdi, rsi
    rdi = t370;

    // 0x140182f07: add rax, rdi
    rax = t371;

    // 0x140182f0a: movzx edx, dl
    rdx = t372;

    // 0x140182f10: mov r9d, edx
    r9 = t372;

    // 0x140182f13: and r9d, ebx
    r9 = t373;

    // 0x140182f16: imul rcx, r9
    rcx = t374;

    // 0x140182f1e: add rax, rcx
    rax = t375;

    // 0x140182f21: mov r10, rax
    r10 = v8501;

    // 0x140182f28: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6700;

    // 0x140182f2c: mov eax, ecx
    rax = t376;

    // 0x140182f2e: not al
    rax = t377;

    // 0x140182f30: xor cl, 0xe1
    rcx = t378;

    // 0x140182f33: add cl, 0x44
    rcx = t379;

    // 0x140182f36: mov rdi, r8
    rdi = v7505;

    // 0x140182f3c: movzx eax, al
    rax = t380;

    // 0x140182f3f: and eax, 1
    rax = t381;

    // 0x140182f42: or rax, qword ptr [rbp - 0x28]
    rax = t382;

    // 0x140182f46: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7397;

    // 0x140182f4a: sub rcx, rdi
    rcx = v8572;

    // 0x140182f4d: or r9, qword ptr [rbp - 0x10]
    r9 = t383;

    // 0x140182f51: or rax, r9
    rax = t384;

    // 0x140182f58: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7922;

    // 0x140182f5c: or rax, rdx
    rax = v8589;

    // 0x140182f5f: imul rcx, rax
    rcx = t385;

    // 0x140182f63: add rcx, rdi
    rcx = v8616;

    // 0x140182f66: mov r13, qword ptr [rbp - 0x70]
    r13 = v6232;

    // 0x140182f72: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7410;

    // 0x140182f76: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7477;

    // 0x140182f7a: sub rcx, rsi
    rcx = t386;

    // 0x140182f7d: imul rcx, rax
    rcx = t387;

    // 0x140182f81: add rcx, rsi
    rcx = t388;

    // 0x140182f88: mov rsi, r13
    rsi = v8628;

    // 0x140182f8b: mov rcx, r8
    rcx = v7505;

    // 0x140182f8e: mov r12, qword ptr [rbp - 0x88]
    r12 = v7423;

    // 0x140182f95: or rcx, r12
    rcx = v8691;

    // 0x140182f98: lea rdi, [r8 + r12]
    rdi = v8691;

    // 0x140182f9c: mov r10, rdi
    r10 = v8700;

    // 0x140182fac: mov r14, r12
    r14 = v8691;

    // 0x140182faf: and r14, rcx
    r14 = t389;

    // 0x140182fb2: and r10, rcx
    r10 = t390;

    // 0x140182fb5: mov r15, r12
    r15 = v8691;

    // 0x140182fb8: mov r13, r12
    r13 = v8691;

    // 0x140182fbb: shr r15, 0x21
    r15 = t391;

    // 0x140182fc6: or r12d, r15d
    r12 = t392;

    // 0x140182fcc: adc r8d, r15d
    r8 = t393;

    // 0x140182fd5: sbb r8d, r12d
    r8 = t394;

    // 0x140182fd8: shl r8, 0x21
    r8 = t395;

    // 0x140182fdc: or r8, rdi
    r8 = v8799;

    // 0x140182fdf: sub r13, r8
    r13 = t396;

    // 0x140182fe2: imul r13, rax
    r13 = t397;

    // 0x140182fe6: add r13, r8
    r13 = t398;

    // 0x140182ff7: mov r15, qword ptr [rbp - 0x38]
    r15 = v6700;

    // 0x140182ffb: xor rcx, r15
    rcx = t399;

    // 0x140182ffe: mov r14, qword ptr [rbp - 0x90]
    r14 = v7436;

    // 0x140183005: mov rdi, r14
    rdi = v8855;

    // 0x140183008: sub rdi, rcx
    rdi = t400;

    // 0x140183015: add r10, rdi
    r10 = t401;

    // 0x140183022: add rdi, rcx
    rdi = t402;

    // 0x140183025: or r9, qword ptr [rbp - 0x58]
    r9 = t403;

    // 0x140183029: or r9, rdx
    r9 = v8887;

    // 0x14018302c: imul r10, r9
    r10 = t404;

    // 0x140183030: add rdi, r10
    rdi = t405;

    // 0x140183044: imul rdi, r9
    rdi = t406;

    // 0x140183052: add rcx, rdi
    rcx = t407;

    // 0x140183055: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t408;

    // 0x140183064: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7449;

    // 0x14018306b: sub rcx, r8
    rcx = t409;

    // 0x14018306e: imul rcx, rax
    rcx = t410;

    // 0x140183072: add rcx, r8
    rcx = t411;

    // 0x14018307c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7490;

    // 0x140183083: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8152;

    // 0x140183087: sub rcx, rdx
    rcx = v8988;

    // 0x14018308a: imul rcx, rax
    rcx = t412;

    // 0x14018308e: add rcx, rdx
    rcx = v9000;

    // 0x140183098: mov eax, dword ptr [rbp - 0x2c]
    rax = t413;

    // 0x14018309b: and al, byte ptr [rbp - 0x30]
    rax = t414;

    // 0x1401830a8: mov r9, qword ptr [rbp - 0x50]
    r9 = v7384;

    // 0x1401830ac: add rdi, r9
    rdi = t415;

    // 0x1401830af: add rdi, qword ptr [rbp - 0xb0]
    rdi = t416;

    // 0x1401830c0: add r8, r9
    r8 = t417;

    // 0x1401830c3: mov ecx, edi
    rcx = t418;

    // 0x1401830c5: sub cl, r8b
    rcx = t419;

    // 0x1401830c8: mul cl
    rax = t420;

    // 0x1401830ca: mov ecx, eax
    rcx = t421;

    // 0x1401830cc: and bl, byte ptr [rbp - 4]
    rbx = t422;

    // 0x1401830cf: mov r10, qword ptr [rbp - 0x10]
    r10 = v8116;

    // 0x1401830d3: or r10b, bl
    r10 = t423;

    // 0x1401830d6: mov r12, qword ptr [rbp - 0x48]
    r12 = v6760;

    // 0x1401830da: mov rax, r15
    rax = v8846;

    // 0x1401830dd: and r12d, eax
    r12 = t424;

    // 0x1401830e0: xor al, 0x29
    rax = t425;

    // 0x1401830e2: sub al, r8b
    rax = t426;

    // 0x1401830e5: sub al, cl
    rax = t427;

    // 0x1401830e7: add al, 0x5f
    rax = t428;

    // 0x1401830e9: mul r10b
    rax = t429;

    // 0x1401830ec: add ecx, r8d
    rcx = t430;

    // 0x1401830ef: add al, cl
    rax = t431;

    // 0x1401830f1: shr r8, 8
    r8 = t432;

    // 0x1401830f5: shr rdi, 8
    rdi = t433;

    // 0x1401830f9: sub rdi, r8
    rdi = t434;

    // 0x1401830fc: imul rdi, qword ptr [rbp - 0x98]
    rdi = t435;

    // 0x140183104: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8479;

    // 0x140183108: or r12d, edx
    r12 = t436;

    // 0x140183110: mov rbx, r14
    rbx = v8855;

    // 0x140183113: and r14d, ecx
    r14 = t437;

    // 0x140183116: lea r10d, [rbx + 0xbca]
    r10 = t438;

    // 0x14018311d: and r10d, ecx
    r10 = t439;

    // 0x140183120: mov r15, rbx
    r15 = v9199;

    // 0x140183123: shr r15, 0x1c
    r15 = t440;

    // 0x140183127: mov r13d, r15d
    r13 = t441;

    // 0x14018312a: and r13d, ecx
    r13 = t442;

    // 0x140183130: adc r15d, 0
    r15 = t443;

    // 0x140183134: and ecx, r15d
    rcx = t444;

    // 0x140183137: shl r15, 0x1c
    r15 = t445;

    // 0x14018313b: sub r10, r8
    r10 = t446;

    // 0x14018313e: add r10, r15
    r10 = t447;

    // 0x140183141: add r8, rdi
    r8 = t448;

    // 0x140183144: sub r10, rdi
    r10 = t449;

    // 0x140183147: imul r10, r12
    r10 = t450;

    // 0x14018314b: add r10, r8
    r10 = t451;

    // 0x14018315b: mov rax, r10
    rax = v9308;

    // 0x14018315e: shr rax, 0x30
    rax = t452;

    // 0x140183162: shr r10, 0x20
    r10 = t453;

    // 0x140183166: shr rbx, 0x38
    rbx = t454;

    // 0x14018317b: adc bl, 0
    rbx = t455;

    // 0x140183184: mov r12, rsi
    r12 = v8687;

    // 0x140183191: add rax, r11
    rax = t456;

    // 0x140183194: imul rax, rdx
    rax = t457;

    // 0x140183198: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6698;

    // 0x14018319f: add r9, rdi
    r9 = t458;

    // 0x1401831ac: add rcx, r9
    rcx = t459;

    // 0x1401831af: add rcx, rax
    rcx = t460;

    // 0x1401831c3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7745;

    // 0x1401831c7: imul rax, rdx
    rax = t461;

    // 0x1401831d5: imul rdx, rcx
    rdx = t462;

    // 0x1401831e3: add rcx, rdx
    rcx = t463;

    // 0x1401831eb: sub rdx, rcx
    rdx = v9444;

    // 0x1401831ee: mov rsi, rdx
    rsi = v9462;

    // 0x1401831fb: add rdx, rsi
    rdx = t464;

    // 0x1401831fe: imul rdx, qword ptr [rbp - 0x28]
    rdx = t465;

    // 0x140183203: add rax, rdi
    rax = t466;

    // 0x140183206: add rax, rcx
    rax = v9486;

    // 0x140183209: add rax, rdx
    rax = t467;

    // 0x140183216: add rcx, rax
    rcx = t468;

    // 0x140183219: add rcx, qword ptr [rbp - 0x20]
    rcx = t469;

    // 0x140183224: pop rbp
    rbp = v6658;

    // 0x14047f4e8: mov rsp, r12
    rsp = v9379;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8620;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8668;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8825;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8905;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8969;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6189;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6320;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9004;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9560;

    // 0x14014ff7b: mov rax, rcx
    rax = v9554;

    // 0x14014ff88: mov r10, rsi
    r10 = v9688;

    // 0x14014ff8b: imul r10, r8
    r10 = t470;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9696;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t471;

    // 0x14014ff96: mov rcx, r10
    rcx = v9696;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t472;

    // 0x14014ff9d: shr rbx, cl
    rbx = t473;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9610;

    // 0x14014ffa3: xor rbx, r10
    rbx = t474;

    // 0x14014ffa6: imul rbx, r8
    rbx = t475;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t476;

    // 0x14014ffad: shl rax, 0x30
    rax = t477;

    // 0x14014ffb1: or rax, r9
    rax = t478;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t479;

    // 0x14014ffc9: neg rcx
    rcx = t480;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t481;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t482;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t483;

    // 0x14014fff8: imul rdx, rbx
    rdx = t484;

    // 0x140150003: sub r9, rdx
    r9 = t485;

    // 0x140150006: mov rdx, rax
    rdx = v9752;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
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
    *(uint8_t*)0x7fff001fee77 = t493;
    *(uint8_t*)0x7fff001fee76 = t494;
    *(uint8_t*)0x7fff001fee75 = t495;
    *(uint8_t*)0x7fff001fee74 = t496;
    *(uint8_t*)0x7fff001fee73 = t497;
    *(uint8_t*)0x7fff001fee72 = t498;
    *(uint8_t*)0x7fff001fee71 = t499;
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
    *(uint8_t*)0x7fff001fee97 = t500;
    *(uint8_t*)0x7fff001fee96 = t501;
    *(uint8_t*)0x7fff001fee95 = t502;
    *(uint8_t*)0x7fff001fee94 = t503;
    *(uint8_t*)0x7fff001fee93 = t504;
    *(uint8_t*)0x7fff001fee92 = t505;
    *(uint8_t*)0x7fff001fee91 = t506;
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
    *(uint8_t*)0x7fff001feecf = t507;
    *(uint8_t*)0x7fff001feece = t508;
    *(uint8_t*)0x7fff001feecd = t509;
    *(uint8_t*)0x7fff001feecc = t510;
    *(uint8_t*)0x7fff001feecb = t511;
    *(uint8_t*)0x7fff001feeca = t512;
    *(uint8_t*)0x7fff001feec9 = t513;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t514;
    *(uint8_t*)0x7fff001fee26 = t515;
    *(uint8_t*)0x7fff001fee25 = t516;
    *(uint8_t*)0x7fff001fee24 = t517;
    *(uint8_t*)0x7fff001fee23 = t518;
    *(uint8_t*)0x7fff001fee22 = t519;
    *(uint8_t*)0x7fff001fee21 = t520;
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
    *(uint8_t*)0x7fff001fef2f = t521;
    *(uint8_t*)0x7fff001fef2e = t522;
    *(uint8_t*)0x7fff001fef2d = t523;
    *(uint8_t*)0x7fff001fef2c = t524;
    *(uint8_t*)0x7fff001fef2b = t525;
    *(uint8_t*)0x7fff001fef2a = t526;
    *(uint8_t*)0x7fff001fef29 = t527;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t528;
    *(uint8_t*)0x7fff001fef3e = t529;
    *(uint8_t*)0x7fff001fef3d = t530;
    *(uint8_t*)0x7fff001fef3c = t531;
    *(uint8_t*)0x7fff001fef3b = t532;
    *(uint8_t*)0x7fff001fef3a = t533;
    *(uint8_t*)0x7fff001fef39 = t534;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t535;
    *(uint8_t*)0x7fff001fef46 = t536;
    *(uint8_t*)0x7fff001fef45 = t537;
    *(uint8_t*)0x7fff001fef44 = t538;
    *(uint8_t*)0x7fff001fef43 = t539;
    *(uint8_t*)0x7fff001fef42 = t540;
    *(uint8_t*)0x7fff001fef41 = t541;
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
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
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
    *(uint8_t*)0x7fff001fef97 = t549;
    *(uint8_t*)0x7fff001fef96 = t550;
    *(uint8_t*)0x7fff001fef95 = t551;
    *(uint8_t*)0x7fff001fef94 = t552;
    *(uint8_t*)0x7fff001fef93 = t553;
    *(uint8_t*)0x7fff001fef92 = t554;
    *(uint8_t*)0x7fff001fef91 = t555;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t556;
    *(uint8_t*)0x7fff001fef9e = t557;
    *(uint8_t*)0x7fff001fef9d = t558;
    *(uint8_t*)0x7fff001fef9c = t559;
    *(uint8_t*)0x7fff001fef9b = t560;
    *(uint8_t*)0x7fff001fef9a = t561;
    *(uint8_t*)0x7fff001fef99 = t562;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t563;
    *(uint8_t*)0x7fff001fefb6 = t564;
    *(uint8_t*)0x7fff001fefb5 = t565;
    *(uint8_t*)0x7fff001fefb4 = t566;
    *(uint8_t*)0x7fff001fefb3 = t567;
    *(uint8_t*)0x7fff001fefb2 = t568;
    *(uint8_t*)0x7fff001fefb1 = t569;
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

    // 0x140415f40: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427fad42: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427fad50: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1427fad65: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e5d664: push rbp
    *(uint8_t*)0x7fff001fee37 = t542;
    *(uint8_t*)0x7fff001fee36 = t543;
    *(uint8_t*)0x7fff001fee35 = t544;
    *(uint8_t*)0x7fff001fee34 = t545;
    *(uint8_t*)0x7fff001fee33 = t546;
    *(uint8_t*)0x7fff001fee32 = t547;
    *(uint8_t*)0x7fff001fee31 = t548;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e5d699: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc83744ba15aa3baa;

    // 0x140e5d69c: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x140e5d6a7: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x140e5d6b3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2861;

    // 0x140e5d6e2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2c04defb9360058b;

    // 0x140e5d6f5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2c04defb9360058c;

    // 0x140e5d6fe: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x140e5d707: mov eax, edx
    *(bytes<0>*)<sym> = t570;

    // 0x140e5d709: and eax, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x140e5d70b: lea r9d, [rdx + 0xbb8]
    *(bytes<0>*)<sym> = t572;

    // 0x140e5d712: and r9d, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x140e5d71b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t574;
    *(uint8_t*)0x7fff001fede6 = t575;
    *(uint8_t*)0x7fff001fede5 = t576;
    *(uint8_t*)0x7fff001fede4 = t577;
    *(uint8_t*)0x7fff001fede3 = t578;
    *(uint8_t*)0x7fff001fede2 = t579;
    *(uint8_t*)0x7fff001fede1 = t580;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x140e5d723: mov edx, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x140e5d725: and edx, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x140e5d727: cmp r9d, eax
    *(bytes<0>*)<sym> = t583;

    // 0x140e5d72a: adc ecx, 0
    *(bytes<0>*)<sym> = t584;

    // 0x140e5d736: and eax, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x140e5d73f: cmp eax, edx
    *(bytes<0>*)<sym> = t586;

    // 0x140e5d745: movzx eax, cx
    *(bytes<0>*)<sym> = t587;
    *(bytes<0>*)<sym> = t588;

    // 0x140e5d7fb: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v3202;

    // 0x140e5d85a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5d867: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3398;

    // 0x140e5d885: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t589;
    *(uint8_t*)0x7fff001fee1e = t590;
    *(uint8_t*)0x7fff001fee1d = t591;
    *(uint8_t*)0x7fff001fee1c = t592;
    *(uint8_t*)0x7fff001fee1b = t593;
    *(uint8_t*)0x7fff001fee1a = t594;
    *(uint8_t*)0x7fff001fee19 = t595;
    *(uint64_t*)0x7fff001fee18 = v3456;

    // 0x140e5d8ac: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x140e5d93b: cmp r12, rsi
    *(bytes<0>*)<sym> = v3526;

    // 0x140e5d95d: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3568;

    // 0x140e5d981: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5d994: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5d9bc: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3102;

    // 0x140e5d9c6: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5d9e7: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5d9f5: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5da19: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3853;

    // 0x140e5da5e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4109;

    // 0x140e5da66: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t596;
    *(uint8_t*)0x7fff001feda6 = t597;
    *(uint8_t*)0x7fff001feda5 = t598;
    *(uint8_t*)0x7fff001feda4 = t599;
    *(uint8_t*)0x7fff001feda3 = t600;
    *(uint8_t*)0x7fff001feda2 = t601;
    *(uint8_t*)0x7fff001feda1 = t602;
    *(uint64_t*)0x7fff001feda0 = v4122;

    // 0x140e5da7c: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v4139;

    // 0x140e5da8a: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t603;
    *(uint8_t*)0x7fff001fedae = t604;
    *(uint8_t*)0x7fff001fedad = t605;
    *(uint8_t*)0x7fff001fedac = t606;
    *(uint8_t*)0x7fff001fedab = t607;
    *(uint8_t*)0x7fff001fedaa = t608;
    *(uint8_t*)0x7fff001feda9 = t609;
    *(uint64_t*)0x7fff001feda8 = v4152;

    // 0x140e5da98: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t610;
    *(uint8_t*)0x7fff001fed96 = t611;
    *(uint8_t*)0x7fff001fed95 = t612;
    *(uint8_t*)0x7fff001fed94 = t613;
    *(uint8_t*)0x7fff001fed93 = t614;
    *(uint8_t*)0x7fff001fed92 = t615;
    *(uint8_t*)0x7fff001fed91 = t616;
    *(uint64_t*)0x7fff001fed90 = v4165;

    // 0x140e5daa6: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4178;

    // 0x140e5dabb: mov qword ptr [rcx + r11], r8
    *(uint8_t*)0x7fff001fed67 = 0xd8;
    *(uint8_t*)0x7fff001fed66 = 0x38;
    *(uint8_t*)0x7fff001fed65 = 0xe3;
    *(uint8_t*)0x7fff001fed64 = 0x62;
    *(uint8_t*)0x7fff001fed63 = 0xa7;
    *(uint8_t*)0x7fff001fed62 = 0x5;
    *(uint8_t*)0x7fff001fed61 = 0x19;
    *(uint64_t*)0x7fff001fed60 = v4055;

    // 0x140e5dbb8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x90dfc4bbf0e9f84a;

    // 0x140e5dbc8: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4505;

    // 0x140e5dcc1: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4794;

    // 0x140e5dce1: and ecx, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x140e5dce7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t618;
    *(uint8_t*)0x7fff001fee0e = t619;
    *(uint8_t*)0x7fff001fee0d = t620;
    *(uint8_t*)0x7fff001fee0c = t621;
    *(uint8_t*)0x7fff001fee0b = t622;
    *(uint8_t*)0x7fff001fee0a = t623;
    *(uint8_t*)0x7fff001fee09 = t624;
    *(uint64_t*)0x7fff001fee08 = v4838;

    // 0x140e5dd17: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t625;
    *(uint8_t*)0x7fff001fedbe = t626;
    *(uint8_t*)0x7fff001fedbd = t627;
    *(uint8_t*)0x7fff001fedbc = t628;
    *(uint8_t*)0x7fff001fedbb = t629;
    *(uint8_t*)0x7fff001fedba = t630;
    *(uint8_t*)0x7fff001fedb9 = t631;
    *(uint64_t*)0x7fff001fedb8 = v4907;

    // 0x140e5dd3f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8fa10b0a91426451;

    // 0x140e5dd52: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8fa10b0a91426452;

    // 0x140e5ddc9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t632;
    *(uint8_t*)0x7fff001fedc6 = t633;
    *(uint8_t*)0x7fff001fedc5 = t634;
    *(uint8_t*)0x7fff001fedc4 = t635;
    *(uint8_t*)0x7fff001fedc3 = t636;
    *(uint8_t*)0x7fff001fedc2 = t637;
    *(uint8_t*)0x7fff001fedc1 = t638;
    *(uint64_t*)0x7fff001fedc0 = v5111;

    // 0x140e5de31: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t639;
    *(uint8_t*)0x7fff001fedce = t640;
    *(uint8_t*)0x7fff001fedcd = t641;
    *(uint8_t*)0x7fff001fedcc = t642;
    *(uint8_t*)0x7fff001fedcb = t643;
    *(uint8_t*)0x7fff001fedca = t644;
    *(uint8_t*)0x7fff001fedc9 = t645;
    *(uint64_t*)0x7fff001fedc8 = v5231;

    // 0x140e5de6e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5312;

    // 0x140e5de85: and edi, esi
    *(bytes<0>*)<sym> = t646;

    // 0x140e5de8a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t647;
    *(uint8_t*)0x7fff001fedde = t648;
    *(uint8_t*)0x7fff001feddd = t649;
    *(uint8_t*)0x7fff001feddc = t650;
    *(uint8_t*)0x7fff001feddb = t651;
    *(uint8_t*)0x7fff001fedda = t652;
    *(uint8_t*)0x7fff001fedd9 = t653;
    *(uint64_t*)0x7fff001fedd8 = v5355;

    // 0x140e5dfdc: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5755;

    // 0x140e5e014: or r9d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t654;

    // 0x140e5e01b: and r9d, esi
    *(bytes<0>*)<sym> = t655;

    // 0x140e5e06b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t656;
    *(uint8_t*)0x7fff001fee26 = t657;
    *(uint8_t*)0x7fff001fee25 = t658;
    *(uint8_t*)0x7fff001fee24 = t659;
    *(uint8_t*)0x7fff001fee23 = t660;
    *(uint8_t*)0x7fff001fee22 = t661;
    *(uint8_t*)0x7fff001fee21 = t662;
    *(uint64_t*)0x7fff001fee20 = v5946;

    // 0x140e5e088: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t663;
    *(uint8_t*)0x7fff001fee1e = t664;
    *(uint8_t*)0x7fff001fee1d = t665;
    *(uint8_t*)0x7fff001fee1c = t666;
    *(uint8_t*)0x7fff001fee1b = t667;
    *(uint8_t*)0x7fff001fee1a = t668;
    *(uint8_t*)0x7fff001fee19 = t669;
    *(uint64_t*)0x7fff001fee18 = v5978;

    // 0x140e5e16c: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t670;
    *(uint8_t*)0x7fff001fee46 = t671;
    *(uint8_t*)0x7fff001fee45 = t672;
    *(uint8_t*)0x7fff001fee44 = t673;
    *(uint8_t*)0x7fff001fee43 = t674;
    *(uint8_t*)0x7fff001fee42 = t675;
    *(uint8_t*)0x7fff001fee41 = t676;
    *(uint64_t*)0x7fff001fee40 = v5936;

    // 0x140e5e170: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t677;
    *(uint8_t*)0x7fff001fee4e = t678;
    *(uint8_t*)0x7fff001fee4d = t679;
    *(uint8_t*)0x7fff001fee4c = t680;
    *(uint8_t*)0x7fff001fee4b = t681;
    *(uint8_t*)0x7fff001fee4a = t682;
    *(uint8_t*)0x7fff001fee49 = t683;
    *(uint64_t*)0x7fff001fee48 = v6082;

    // 0x140e5e175: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t684;
    *(uint8_t*)0x7fff001feece = t685;
    *(uint8_t*)0x7fff001feecd = t686;
    *(uint8_t*)0x7fff001feecc = t687;
    *(uint8_t*)0x7fff001feecb = t688;
    *(uint8_t*)0x7fff001feeca = t689;
    *(uint8_t*)0x7fff001feec9 = t690;
    *(uint64_t*)0x7fff001feec8 = v6133;

    // 0x140e5e17d: mov qword ptr [r12 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = t691;
    *(uint8_t*)0x7fff001feeee = t692;
    *(uint8_t*)0x7fff001feeed = t693;
    *(uint8_t*)0x7fff001feeec = t694;
    *(uint8_t*)0x7fff001feeeb = t695;
    *(uint8_t*)0x7fff001feeea = t696;
    *(uint8_t*)0x7fff001feee9 = t697;
    *(uint64_t*)0x7fff001feee8 = v6153;

    // 0x140e5e185: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t698;
    *(uint8_t*)0x7fff001fef36 = t699;
    *(uint8_t*)0x7fff001fef35 = t700;
    *(uint8_t*)0x7fff001fef34 = t701;
    *(uint8_t*)0x7fff001fef33 = t702;
    *(uint8_t*)0x7fff001fef32 = t703;
    *(uint8_t*)0x7fff001fef31 = t704;
    *(uint64_t*)0x7fff001fef30 = v6189;

    // 0x140e5e195: movzx eax, al
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x140e5e1a2: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t707;
    *(uint8_t*)0x7fff001fef46 = t708;
    *(uint8_t*)0x7fff001fef45 = t709;
    *(uint8_t*)0x7fff001fef44 = t710;
    *(uint8_t*)0x7fff001fef43 = t711;
    *(uint8_t*)0x7fff001fef42 = t712;
    *(uint8_t*)0x7fff001fef41 = t713;
    *(uint64_t*)0x7fff001fef40 = v6320;

    // 0x140e5e200: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t714;
    *(uint8_t*)0x7fff001fefde = t715;
    *(uint8_t*)0x7fff001fefdd = t716;
    *(uint8_t*)0x7fff001fefdc = t717;
    *(uint8_t*)0x7fff001fefdb = t718;
    *(uint8_t*)0x7fff001fefda = t719;
    *(uint8_t*)0x7fff001fefd9 = t720;
    *(uint64_t*)0x7fff001fefd8 = v6424;

    // 0x140e5e238: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t721;
    *(uint8_t*)0x7fff001fefe6 = t722;
    *(uint8_t*)0x7fff001fefe5 = t723;
    *(uint8_t*)0x7fff001fefe4 = t724;
    *(uint8_t*)0x7fff001fefe3 = t725;
    *(uint8_t*)0x7fff001fefe2 = t726;
    *(uint64_t*)0x7fff001fefe0 = v6479;

    // 0x140182911: push rbp
    *(uint8_t*)0x7fff001fee37 = t727;
    *(uint8_t*)0x7fff001fee36 = t728;
    *(uint8_t*)0x7fff001fee35 = t729;
    *(uint8_t*)0x7fff001fee34 = t730;
    *(uint8_t*)0x7fff001fee33 = t731;
    *(uint8_t*)0x7fff001fee32 = t732;
    *(uint8_t*)0x7fff001fee31 = t733;
    *(uint64_t*)0x7fff001fee30 = v6658;

    // 0x140182924: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t734;
    *(uint8_t*)0x7fff001fed7e = t735;
    *(uint8_t*)0x7fff001fed7d = t736;
    *(uint8_t*)0x7fff001fed7c = t737;
    *(uint8_t*)0x7fff001fed7b = t738;
    *(uint8_t*)0x7fff001fed7a = t739;
    *(uint8_t*)0x7fff001fed79 = t740;
    *(uint64_t*)0x7fff001fed78 = v6685;

    // 0x140182975: cmp r13, rsi
    *(bytes<0>*)<sym> = t741;

    // 0x14018297c: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6760;

    // 0x14018298c: cmp r13, rsi
    *(bytes<0>*)<sym> = t742;

    // 0x140182992: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = t743;

    // 0x1401829a2: cmp r13, rsi
    *(bytes<0>*)<sym> = t744;

    // 0x1401829a9: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v6816;

    // 0x1401829ad: mov ebx, r11d
    *(bytes<0>*)<sym> = t745;

    // 0x1401829b3: movzx esi, bl
    *(bytes<0>*)<sym> = t746;
    *(bytes<0>*)<sym> = t747;

    // 0x1401829e4: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v6698;

    // 0x140182a1d: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t748;
    *(uint8_t*)0x7fff001fee16 = t749;
    *(uint8_t*)0x7fff001fee15 = t750;
    *(uint8_t*)0x7fff001fee14 = t751;
    *(uint8_t*)0x7fff001fee13 = t752;
    *(uint8_t*)0x7fff001fee12 = t753;
    *(uint8_t*)0x7fff001fee11 = t754;
    *(uint64_t*)0x7fff001fee10 = v6962;

    // 0x140182a3e: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t755;
    *(uint8_t*)0x7fff001fee1e = t756;
    *(uint8_t*)0x7fff001fee1d = t757;
    *(uint8_t*)0x7fff001fee1c = t758;
    *(uint8_t*)0x7fff001fee1b = t759;
    *(uint8_t*)0x7fff001fee1a = t760;
    *(uint8_t*)0x7fff001fee19 = t761;
    *(uint64_t*)0x7fff001fee18 = v7000;

    // 0x140182b41: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t762;
    *(uint8_t*)0x7fff001fed86 = t763;
    *(uint8_t*)0x7fff001fed85 = t764;
    *(uint8_t*)0x7fff001fed84 = t765;
    *(uint8_t*)0x7fff001fed83 = t766;
    *(uint8_t*)0x7fff001fed82 = t767;
    *(uint8_t*)0x7fff001fed81 = t768;
    *(uint64_t*)0x7fff001fed80 = v7306;

    // 0x140182b64: cmp r10, rcx
    *(bytes<0>*)<sym> = t769;

    // 0x140182b6b: mov r11d, esi
    *(bytes<0>*)<sym> = t770;

    // 0x140182b6e: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t771;
    *(uint32_t*)0x7fff001fee04 = t770;

    // 0x140182b7a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t772;
    *(uint8_t*)0x7fff001fede6 = t773;
    *(uint8_t*)0x7fff001fede5 = t774;
    *(uint8_t*)0x7fff001fede4 = t775;
    *(uint8_t*)0x7fff001fede3 = t776;
    *(uint8_t*)0x7fff001fede2 = t777;
    *(uint8_t*)0x7fff001fede1 = t778;
    *(uint64_t*)0x7fff001fede0 = v7384;

    // 0x140182b83: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t779;
    *(uint8_t*)0x7fff001fedce = t780;
    *(uint8_t*)0x7fff001fedcd = t781;
    *(uint8_t*)0x7fff001fedcc = t782;
    *(uint8_t*)0x7fff001fedcb = t783;
    *(uint8_t*)0x7fff001fedca = t784;
    *(uint8_t*)0x7fff001fedc9 = t785;
    *(uint64_t*)0x7fff001fedc8 = v7397;

    // 0x140182b8c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t786;
    *(uint8_t*)0x7fff001fedb6 = t787;
    *(uint8_t*)0x7fff001fedb5 = t788;
    *(uint8_t*)0x7fff001fedb4 = t789;
    *(uint8_t*)0x7fff001fedb3 = t790;
    *(uint8_t*)0x7fff001fedb2 = t791;
    *(uint8_t*)0x7fff001fedb1 = t792;
    *(uint64_t*)0x7fff001fedb0 = v7410;

    // 0x140182b95: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t793;
    *(uint8_t*)0x7fff001fedae = t794;
    *(uint8_t*)0x7fff001fedad = t795;
    *(uint8_t*)0x7fff001fedac = t796;
    *(uint8_t*)0x7fff001fedab = t797;
    *(uint8_t*)0x7fff001fedaa = t798;
    *(uint8_t*)0x7fff001feda9 = t799;
    *(uint64_t*)0x7fff001feda8 = v7423;

    // 0x140182ba4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t800;
    *(uint8_t*)0x7fff001feda6 = t801;
    *(uint8_t*)0x7fff001feda5 = t802;
    *(uint8_t*)0x7fff001feda4 = t803;
    *(uint8_t*)0x7fff001feda3 = t804;
    *(uint8_t*)0x7fff001feda2 = t805;
    *(uint8_t*)0x7fff001feda1 = t806;
    *(uint64_t*)0x7fff001feda0 = v7436;

    // 0x140182bb3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t807;
    *(uint8_t*)0x7fff001fed96 = t808;
    *(uint8_t*)0x7fff001fed95 = t809;
    *(uint8_t*)0x7fff001fed94 = t810;
    *(uint8_t*)0x7fff001fed93 = t811;
    *(uint8_t*)0x7fff001fed92 = t812;
    *(uint8_t*)0x7fff001fed91 = t813;
    *(uint64_t*)0x7fff001fed90 = v7449;

    // 0x140182bbd: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v6232;

    // 0x140182bd0: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t814;
    *(uint8_t*)0x7fff001fedbe = t815;
    *(uint8_t*)0x7fff001fedbd = t816;
    *(uint8_t*)0x7fff001fedbc = t817;
    *(uint8_t*)0x7fff001fedbb = t818;
    *(uint8_t*)0x7fff001fedba = t819;
    *(uint8_t*)0x7fff001fedb9 = t820;
    *(uint64_t*)0x7fff001fedb8 = v7477;

    // 0x140182bdb: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t821;
    *(uint8_t*)0x7fff001fed8e = t822;
    *(uint8_t*)0x7fff001fed8d = t823;
    *(uint8_t*)0x7fff001fed8c = t824;
    *(uint8_t*)0x7fff001fed8b = t825;
    *(uint8_t*)0x7fff001fed8a = t826;
    *(uint8_t*)0x7fff001fed89 = t827;
    *(uint64_t*)0x7fff001fed88 = v7490;

    // 0x140182bf3: mov dword ptr [rbp - 0x30], ebx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t828;

    // 0x140182c9a: mov edi, ebx
    *(bytes<0>*)<sym> = t828;

    // 0x140182c9c: and edi, r11d
    *(bytes<0>*)<sym> = t829;

    // 0x140182c9f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t830;
    *(uint8_t*)0x7fff001fed9e = t831;
    *(uint8_t*)0x7fff001fed9d = t832;
    *(uint8_t*)0x7fff001fed9c = t833;
    *(uint8_t*)0x7fff001fed9b = t834;
    *(uint8_t*)0x7fff001fed9a = t835;
    *(uint8_t*)0x7fff001fed99 = t836;
    *(uint64_t*)0x7fff001fed98 = v7705;

    // 0x140182caa: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t837;
    *(uint8_t*)0x7fff001fedfe = t838;
    *(uint8_t*)0x7fff001fedfd = t839;
    *(uint8_t*)0x7fff001fedfc = t840;
    *(uint8_t*)0x7fff001fedfb = t841;
    *(uint8_t*)0x7fff001fedfa = t842;
    *(uint8_t*)0x7fff001fedf9 = t843;
    *(uint64_t*)0x7fff001fedf8 = v6700;

    // 0x140182cae: mov edi, r13d
    *(bytes<0>*)<sym> = t844;

    // 0x140182cb1: mov ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t743;

    // 0x140182cb4: and edi, ebx
    *(bytes<0>*)<sym> = t845;

    // 0x140182cb6: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t846;
    *(uint8_t*)0x7fff001fedde = t847;
    *(uint8_t*)0x7fff001feddd = t848;
    *(uint8_t*)0x7fff001feddc = t849;
    *(uint8_t*)0x7fff001feddb = t850;
    *(uint8_t*)0x7fff001fedda = t851;
    *(uint8_t*)0x7fff001fedd9 = t852;
    *(uint64_t*)0x7fff001fedd8 = v7745;

    // 0x140182d17: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdedd028d886a8a30;

    // 0x140182d4c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7922;

    // 0x140182dc9: mov ecx, r13d
    *(bytes<0>*)<sym> = t844;

    // 0x140182de4: movzx ecx, cl
    *(bytes<0>*)<sym> = t853;
    *(bytes<0>*)<sym> = t854;

    // 0x140182de7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t855;
    *(uint8_t*)0x7fff001fee26 = t856;
    *(uint8_t*)0x7fff001fee25 = t857;
    *(uint8_t*)0x7fff001fee24 = t858;
    *(uint8_t*)0x7fff001fee23 = t859;
    *(uint8_t*)0x7fff001fee22 = t860;
    *(uint8_t*)0x7fff001fee21 = t861;
    *(uint64_t*)0x7fff001fee20 = v8116;

    // 0x140182dfc: cmp r14, rcx
    *(bytes<0>*)<sym> = t862;

    // 0x140182e0d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8152;

    // 0x140182e11: sete byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t863;
    *(uint8_t*)0x7fff001fee2c = t863;

    // 0x140182e4c: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001ff00f = t864;
    *(uint8_t*)0x7fff001ff00e = t865;
    *(uint8_t*)0x7fff001ff00d = t866;
    *(uint8_t*)0x7fff001ff00c = t867;
    *(uint8_t*)0x7fff001ff00b = t868;
    *(uint8_t*)0x7fff001ff00a = t869;
    *(uint8_t*)0x7fff001ff009 = t870;
    *(uint64_t*)0x7fff001ff008 = v8213;

    // 0x140182e64: cmp r14, rcx
    *(bytes<0>*)<sym> = t871;

    // 0x140182eab: cmp r14, rcx
    *(bytes<0>*)<sym> = t872;

    // 0x140182f0a: movzx edx, dl
    *(bytes<0>*)<sym> = t873;
    *(bytes<0>*)<sym> = t874;

    // 0x140182f0d: mov dword ptr [rbp - 4], edx
    *(uint8_t*)0x7fff001fee2f = t875;
    *(uint8_t*)0x7fff001fee2e = t876;
    *(uint8_t*)0x7fff001fee2d = t877;
    *(uint8_t*)0x7fff001fee2c = v8465;
    *(uint32_t*)0x7fff001fee2c = v8466;

    // 0x140182f13: and r9d, ebx
    *(bytes<0>*)<sym> = t878;

    // 0x140182f1a: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t879;
    *(uint8_t*)0x7fff001fee1e = t880;
    *(uint8_t*)0x7fff001fee1d = t881;
    *(uint8_t*)0x7fff001fee1c = t882;
    *(uint8_t*)0x7fff001fee1b = t883;
    *(uint8_t*)0x7fff001fee1a = t884;
    *(uint8_t*)0x7fff001fee19 = t885;
    *(uint64_t*)0x7fff001fee18 = v8479;

    // 0x140182f24: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t886;
    *(uint8_t*)0x7fff001fee16 = t887;
    *(uint8_t*)0x7fff001fee15 = t888;
    *(uint8_t*)0x7fff001fee14 = t889;
    *(uint8_t*)0x7fff001fee13 = t890;
    *(uint8_t*)0x7fff001fee12 = t891;
    *(uint8_t*)0x7fff001fee11 = t892;
    *(uint64_t*)0x7fff001fee10 = v8501;

    // 0x140182f2c: mov eax, ecx
    *(bytes<0>*)<sym> = t893;

    // 0x140182f3c: movzx eax, al
    *(bytes<0>*)<sym> = t894;
    *(bytes<0>*)<sym> = t895;

    // 0x140182f3f: and eax, 1
    *(bytes<0>*)<sym> = t896;

    // 0x140182f54: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t897;
    *(uint8_t*)0x7fff001fee0e = t898;
    *(uint8_t*)0x7fff001fee0d = t899;
    *(uint8_t*)0x7fff001fee0c = t900;
    *(uint8_t*)0x7fff001fee0b = t901;
    *(uint8_t*)0x7fff001fee0a = t902;
    *(uint8_t*)0x7fff001fee09 = t903;
    *(uint64_t*)0x7fff001fee08 = v8582;

    // 0x140182f6a: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t904;
    *(uint8_t*)0x7fff001fee46 = t905;
    *(uint8_t*)0x7fff001fee45 = t906;
    *(uint8_t*)0x7fff001fee44 = t907;
    *(uint8_t*)0x7fff001fee43 = t908;
    *(uint8_t*)0x7fff001fee42 = t909;
    *(uint8_t*)0x7fff001fee41 = t910;
    *(uint64_t*)0x7fff001fee40 = v8509;

    // 0x140182f6e: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t911;
    *(uint8_t*)0x7fff001fee4e = t912;
    *(uint8_t*)0x7fff001fee4d = t913;
    *(uint8_t*)0x7fff001fee4c = t914;
    *(uint8_t*)0x7fff001fee4b = t915;
    *(uint8_t*)0x7fff001fee4a = t916;
    *(uint8_t*)0x7fff001fee49 = t917;
    *(uint64_t*)0x7fff001fee48 = v8620;

    // 0x140182f84: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t918;
    *(uint8_t*)0x7fff001fee76 = t919;
    *(uint8_t*)0x7fff001fee75 = t920;
    *(uint8_t*)0x7fff001fee74 = t921;
    *(uint8_t*)0x7fff001fee73 = t922;
    *(uint8_t*)0x7fff001fee72 = t923;
    *(uint8_t*)0x7fff001fee71 = t924;
    *(uint64_t*)0x7fff001fee70 = v8668;

    // 0x140182fc6: or r12d, r15d
    *(bytes<0>*)<sym> = t925;

    // 0x140182fc9: cmp r10, r14
    *(bytes<0>*)<sym> = t926;

    // 0x140182fcc: adc r8d, r15d
    *(bytes<0>*)<sym> = t927;

    // 0x140182fd2: cmp r10, rdi
    *(bytes<0>*)<sym> = v8723;

    // 0x140182fd5: sbb r8d, r12d
    *(bytes<0>*)<sym> = t928;

    // 0x140182fe9: mov qword ptr [rsi + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t929;
    *(uint8_t*)0x7fff001fee96 = t930;
    *(uint8_t*)0x7fff001fee95 = t931;
    *(uint8_t*)0x7fff001fee94 = t932;
    *(uint8_t*)0x7fff001fee93 = t933;
    *(uint8_t*)0x7fff001fee92 = t934;
    *(uint8_t*)0x7fff001fee91 = t935;
    *(uint64_t*)0x7fff001fee90 = v8825;

    // 0x140183033: mov qword ptr [rsi + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t936;
    *(uint8_t*)0x7fff001feece = t937;
    *(uint8_t*)0x7fff001feecd = t938;
    *(uint8_t*)0x7fff001feecc = t939;
    *(uint8_t*)0x7fff001feecb = t940;
    *(uint8_t*)0x7fff001feeca = t941;
    *(uint8_t*)0x7fff001feec9 = t942;
    *(uint64_t*)0x7fff001feec8 = v8905;

    // 0x14018305d: mov qword ptr [rsi + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t943;
    *(uint8_t*)0x7fff001feeee = t944;
    *(uint8_t*)0x7fff001feeed = t945;
    *(uint8_t*)0x7fff001feeec = t946;
    *(uint8_t*)0x7fff001feeeb = t947;
    *(uint8_t*)0x7fff001feeea = t948;
    *(uint8_t*)0x7fff001feee9 = t949;
    *(uint64_t*)0x7fff001feee8 = v8940;

    // 0x140183075: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t950;
    *(uint8_t*)0x7fff001fef2e = t951;
    *(uint8_t*)0x7fff001fef2d = t952;
    *(uint8_t*)0x7fff001fef2c = t953;
    *(uint8_t*)0x7fff001fef2b = t954;
    *(uint8_t*)0x7fff001fef2a = t955;
    *(uint8_t*)0x7fff001fef29 = t956;
    *(uint64_t*)0x7fff001fef28 = v8969;

    // 0x140183091: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t957;
    *(uint8_t*)0x7fff001fefb6 = t958;
    *(uint8_t*)0x7fff001fefb5 = t959;
    *(uint8_t*)0x7fff001fefb4 = t960;
    *(uint8_t*)0x7fff001fefb3 = t961;
    *(uint8_t*)0x7fff001fefb2 = t962;
    *(uint8_t*)0x7fff001fefb1 = t963;
    *(uint64_t*)0x7fff001fefb0 = v9004;

    // 0x140183098: mov eax, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t770;

    // 0x1401830c3: mov ecx, edi
    *(bytes<0>*)<sym> = t964;

    // 0x1401830ca: mov ecx, eax
    *(bytes<0>*)<sym> = t965;

    // 0x1401830dd: and r12d, eax
    *(bytes<0>*)<sym> = t966;

    // 0x1401830ec: add ecx, r8d
    *(bytes<0>*)<sym> = t967;

    // 0x140183108: or r12d, edx
    *(bytes<0>*)<sym> = t968;

    // 0x140183113: and r14d, ecx
    *(bytes<0>*)<sym> = t969;

    // 0x140183116: lea r10d, [rbx + 0xbca]
    *(bytes<0>*)<sym> = t970;

    // 0x14018311d: and r10d, ecx
    *(bytes<0>*)<sym> = t971;

    // 0x140183127: mov r13d, r15d
    *(bytes<0>*)<sym> = t972;

    // 0x14018312a: and r13d, ecx
    *(bytes<0>*)<sym> = t973;

    // 0x14018312d: cmp r10d, r14d
    *(bytes<0>*)<sym> = t974;

    // 0x140183130: adc r15d, 0
    *(bytes<0>*)<sym> = t975;

    // 0x140183134: and ecx, r15d
    *(bytes<0>*)<sym> = t976;

    // 0x140183154: mov dword ptr [rsi + 0x199], r10d
    *(uint8_t*)0x7fff001fefdc = t977;
    *(uint8_t*)0x7fff001fefdb = t978;
    *(uint8_t*)0x7fff001fefda = t979;
    *(uint8_t*)0x7fff001fefd9 = t980;
    *(uint32_t*)0x7fff001fefd9 = t981;

    // 0x14018316a: cmp ecx, r13d
    *(bytes<0>*)<sym> = t982;

    // 0x14018316d: mov byte ptr [rsi + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t983;
    *(uint8_t*)0x7fff001fefdf = t983;

    // 0x140183173: mov word ptr [rsi + 0x19d], r10w
    *(uint8_t*)0x7fff001fefde = t984;
    *(uint8_t*)0x7fff001fefdd = t985;
    *(uint16_t*)0x7fff001fefdd = t986;

    // 0x1401831b2: mov qword ptr [rsi + 0x1a1], rcx
    *(uint8_t*)0x7fff001fefe7 = t987;
    *(uint8_t*)0x7fff001fefe6 = t988;
    *(uint8_t*)0x7fff001fefe5 = t989;
    *(uint8_t*)0x7fff001fefe4 = t990;
    *(uint8_t*)0x7fff001fefe3 = t991;
    *(uint8_t*)0x7fff001fefe2 = t992;
    *(uint64_t*)0x7fff001fefe1 = v9415;

    // 0x14047f4eb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xf4;
    *(uint64_t*)0x7fff001fee38 = 0x14047f4f0;

    // 0x14047f4f8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x14047f4fc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t993;
    *(uint8_t*)0x7fff001feff6 = t994;
    *(uint8_t*)0x7fff001feff5 = t995;
    *(uint8_t*)0x7fff001feff4 = t996;
    *(uint8_t*)0x7fff001feff3 = t997;
    *(uint8_t*)0x7fff001feff2 = t998;
    *(uint8_t*)0x7fff001feff1 = t999;
    *(uint64_t*)0x7fff001feff0 = v9566;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1000;
    *(uint8_t*)0x7fff001fefee = t1001;
    *(uint8_t*)0x7fff001fefed = t1002;
    *(uint8_t*)0x7fff001fefec = t1003;
    *(uint8_t*)0x7fff001fefeb = t1004;
    *(uint8_t*)0x7fff001fefea = t1005;
    *(uint8_t*)0x7fff001fefe9 = t1006;
    *(uint64_t*)0x7fff001fefe8 = v9574;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1007;
    *(uint8_t*)0x7fff001fefe6 = t1008;
    *(uint8_t*)0x7fff001fefe5 = t1009;
    *(uint8_t*)0x7fff001fefe4 = t1010;
    *(uint8_t*)0x7fff001fefe3 = t1011;
    *(uint8_t*)0x7fff001fefe2 = t1012;
    *(uint64_t*)0x7fff001fefe0 = v9606;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1013;
    *(uint8_t*)0x7fff001fefde = t1014;
    *(uint8_t*)0x7fff001fefdd = t1015;
    *(uint8_t*)0x7fff001fefdc = t1016;
    *(uint8_t*)0x7fff001fefdb = t1017;
    *(uint8_t*)0x7fff001fefda = t1018;
    *(uint8_t*)0x7fff001fefd9 = t1019;
    *(uint64_t*)0x7fff001fefd8 = v9604;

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
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;
```
