# Devirtualized pseudocode — chain bdll_1803c852b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c852b` |
| seed | `0x3951ad670713744a` |
| insns_emulated | `4000` |
| expected_insns | `1199` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18102c2f6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3472 |
| raw mem_writes | 3885 |
| stmts after lifting | 7357 |
| constant-only writes before fold | 5090 |
| constant-only writes after fold  | 5090 |
| byte-stores coalesced | 397 |
| stmts killed by DCE | 3480 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x7b
   rcx = 0x5
   rdx = 0x1f9
   r12 = 0x0
   r13 = 0x34c8dc4758e55aa7
   rsp = 0x7fff001fe7d0
   rip = 0x18102c2fa
```

## CSE common sub-expressions

```
    t1 = (v3670 ^ v3668)
    t2 = (v3672 * v3668)
    t3 = (v3683 >> 0x3c)
    t4 = (v3692 >> 0x20)
    t5 = (v3694 >> (zext<64>(extract<7:0>(v3685)) & 0x3f))
    t6 = (v3701 ^ v3679)
    t7 = (v3718 * v3668)
    t8 = (v3731 ^ v3729)
    t9 = (v3733 * v3729)
   t10 = (v3744 >> 0x3c)
   t11 = (v3753 >> 0x20)
   t12 = (v3755 >> (zext<64>(extract<7:0>(v3746)) & 0x3f))
   t13 = (v3762 ^ v3740)
   t14 = (v3769 * v3729)
   t15 = (v3725 ^ v3776)
   t16 = concat(0xa5ea7bf5baf474, ((v3859 == 1) ? 0x1 : 0x0))
   t17 = (v3873 ^ v3871)
   t18 = (v3886 * v3871)
   t19 = (v3897 >> 0x3c)
   t20 = (v3906 >> 0x20)
   t21 = (v3908 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
   t22 = (v3915 ^ v3893)
   t23 = (v3922 * v3871)
   t24 = (v3929 ^ v3776)
   t25 = concat(0x0, ((v3966 == 1) ? 0x1 : 0x0))
   t26 = (v2959 ^ v3985)
   t27 = (v3987 * v3985)
   t28 = (v3998 >> 0x3c)
   t29 = (v4007 >> 0x20)
   t30 = (v4009 >> (zext<64>(extract<7:0>(v4000)) & 0x3f))
   t31 = (v4016 ^ v3994)
   t32 = (v4036 * v3985)
   t33 = zext<?>(v4047)
   t34 = concat(extract<63:8>(v4048), (((v3966 == 1) ? 0x1 : 0x0) & ((v3859 == 1) ? 0x1 : 0x0)))
   t35 = (v4043 ^ v3776)
   t36 = concat(0x0, ((v4079 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4103)
   t38 = zext<?>(v4106)
   t39 = (v3836 * v4107)
   t40 = (v4094 - v4114)
   t41 = (v4128 + v4114)
   t42 = (v4136 + v4146)
   t43 = (v4174 * v4118)
   t44 = (v4184 - v4178)
   t45 = (v4186 + v4172)
   t46 = (v4178 + v4162)
   t47 = (v4208 + 0xffffffffffffff78)
   t48 = (v4245 * v4176)
   t49 = (v4251 - v4247)
   t50 = (v4253 + 0x78)
   t51 = (v4247 + v4162)
   t52 = (v4309 * v4176)
   t53 = (v4315 - v4311)
   t54 = (v4317 + 0x70)
   t55 = (v4311 + v4224)
   t56 = (v4437 * v4176)
   t57 = (v4443 - v4439)
   t58 = (v4445 + 0x60)
   t59 = (v4439 + v4224)
   t60 = (v4492 * v4176)
   t61 = (v4511 - v4494)
   t62 = (v4513 + 0x50)
   t63 = (v4494 + v4224)
   t64 = (v4541 * v4176)
   t65 = (v4547 - v4543)
   t66 = (v4549 + 0x40)
   t67 = (v4543 + v4224)
   t68 = (v4577 * v4176)
   t69 = (v4509 - v4585)
   t70 = (v4589 + 0x34)
   t71 = (v4585 + v4224)
   t72 = concat(extract<63:8>(v3776), 0x0)
   t73 = concat(extract<63:8>(v3776), v3546)
   t74 = (v4863 ^ v4859)
   t75 = (v4865 * v4859)
   t76 = (v4876 >> 0x3c)
   t77 = (v4885 >> 0x20)
   t78 = (v4887 >> (zext<64>(extract<7:0>(v4878)) & 0x3f))
   t79 = (v4894 ^ v4872)
   t80 = (v4916 * v4859)
   t81 = (v4929 ^ v4927)
   t82 = (v4931 * v4927)
   t83 = (v4942 >> 0x3c)
   t84 = (v4951 >> 0x20)
   t85 = (v4953 >> (zext<64>(extract<7:0>(v4944)) & 0x3f))
   t86 = (v4960 ^ v4938)
   t87 = (v4967 * v4927)
   t88 = (v4974 ^ v4923)
   t89 = (v4985 ^ v4978)
   t90 = (v4996 ^ v4994)
   t91 = (v4998 * v4994)
   t92 = (v5009 >> 0x3c)
   t93 = (v5018 >> 0x20)
   t94 = (v5020 >> (zext<64>(extract<7:0>(v5011)) & 0x3f))
   t95 = (v5027 ^ v5005)
   t96 = (v5034 * v4994)
   t97 = (v5041 ^ v4923)
   t98 = (v5052 ^ v5045)
   t99 = (v5054 | v4987)
  t100 = concat(0x0, ((v5073 == 1) ? 0x1 : 0x0))
  t101 = (v5079 ^ v5077)
  t102 = (v5081 * v5077)
  t103 = (v5092 >> 0x3c)
  t104 = (v5101 >> 0x20)
  t105 = (v5103 >> (zext<64>(extract<7:0>(v5094)) & 0x3f))
  t106 = (v5110 ^ v5088)
  t107 = (v5138 * v5077)
  t108 = (v5145 ^ v4923)
  t109 = concat(0x0, ((v5164 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v5172)
  t111 = (v5180 - v2831)
  t112 = (v5182 + v5190)
  t113 = (v5213 | v5173)
  t114 = (v5215 * v5192)
  t115 = (v5261 - v5246)
  t116 = (v5263 + 0xc6aa03f53ae3825c)
  t117 = (v5292 ^ v5290)
  t118 = (v5294 * v5290)
  t119 = (v5305 >> 0x3c)
  t120 = (v5314 >> 0x20)
  t121 = (v5316 >> (zext<64>(extract<7:0>(v5307)) & 0x3f))
  t122 = (v5323 ^ v5301)
  t123 = (v5330 * v5290)
  t124 = (v5337 ^ v3776)
  t125 = (v4861 ^ v5361)
  t126 = (v5363 * v5361)
  t127 = (v5374 >> 0x3c)
  t128 = (v5383 >> 0x20)
  t129 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
  t130 = (v5392 ^ v5370)
  t131 = (v5399 * v5361)
  t132 = (v5406 ^ v4923)
  t133 = (v5417 + v5348)
  t134 = (v5419 * v5211)
  t135 = (v5410 - v5427)
  t136 = (v5439 + v5431)
  t137 = (v5441 * v5233)
  t138 = (v5489 + v5427)
  t139 = (v5585 - v5493)
  t140 = concat(extract<63:8>(v5370), 0x0)
  t141 = (v5493 + v5599)
  t142 = (v5900 - v5898)
  t143 = (v5921 + v5902)
  t144 = (v5963 - v5955)
  t145 = (v6371 - v5493)
  t146 = (v6378 - v5595)
  t147 = (v6386 - v6092)
  t148 = (v6410 + v6402)
  t149 = (v6420 + v2792)
  t150 = (v6430 + v6092)
  t151 = (v6438 + v6472)
  t152 = (v6503 + v6501)
  t153 = (v6537 - v6539)
  t154 = (v6541 - v6533)
  t155 = (v6539 + v6561)
  t156 = (v6563 + 0xffffffffffffff78)
  t157 = (v6571 + v6557)
  t158 = (v6579 + v6607)
  t159 = concat(0x0, ((v4079 == 0) ? 0x1 : 0x0))
  t160 = concat(0x0, (((v4079 == 0) ? 0x1 : 0x0) | ((v3966 == 0) ? 0x1 : 0x0)))
  t161 = concat(0x0, ((((v4079 == 0) ? 0x1 : 0x0) | ((v3966 == 0) ? 0x1 : 0x0)) | ((v3859 == 0) ? 0x1 : 0x0)))
  t162 = zext<?>(v6699)
  t163 = (v6700 | v5173)
  t164 = (v7138 ^ v3000)
  t165 = (v7146 - v7153)
  t166 = (v7165 + v7153)
  t167 = (v7181 ^ v7177)
  t168 = (v7183 * v7177)
  t169 = (v7194 >> 0x3c)
  t170 = (v7203 >> 0x20)
  t171 = (v7205 >> (zext<64>(extract<7:0>(v7196)) & 0x3f))
  t172 = (v7212 ^ v7190)
  t173 = (v7228 ^ v7226)
  t174 = (v7230 * v7226)
  t175 = (v7241 >> 0x3c)
  t176 = (v7250 >> 0x20)
  t177 = (v7252 >> (zext<64>(extract<7:0>(v7243)) & 0x3f))
  t178 = (v7219 * v7177)
  t179 = (v7259 ^ v7237)
  t180 = (v7270 * v7226)
  t181 = (v7277 ^ v7266)
  t182 = (v7299 ^ v7281)
  t183 = (v7308 + v7301)
  t184 = -(v7179)
  t185 = (v7328 + v7179)
  t186 = (v7340 - v7342)
  t187 = (v7352 + v7342)
  t188 = zext<?>(v7377)
  t189 = zext<?>(v7380)
  t190 = (v7406 >> 0x1c)
  t191 = concat(0x0, (((~(v7424) & ~(v7428)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7432)
  t193 = zext<?>(v7441)
  t194 = zext<?>(v7450)
  t195 = (v7442 << 0x1c)
  t196 = (v7381 | v7458)
  t197 = (v7310 >> 0x38)
  t198 = concat(0x0, (((~(v7498) & ~(v7502)) == 1) ? 0x1 : 0x0))
  t199 = concat(extract<63:8>(v7169), ((v7613 == 1) ? 0x1 : 0x0))
  t200 = concat(0x0, ((((~(v7424) & ~(v7428)) == 1) ? 0x1 : 0x0) & ((v7613 == 1) ? 0x1 : 0x0)))
  t201 = concat(0x0, (((((~(v7424) & ~(v7428)) == 1) ? 0x1 : 0x0) & ((v7613 == 1) ? 0x1 : 0x0)) | (((~(v7498) & ~(v7502)) == 1) ? 0x1 : 0x0)))
  t202 = concat(0x0, ((((((~(v7424) & ~(v7428)) == 1) ? 0x1 : 0x0) & ((v7613 == 1) ? 0x1 : 0x0)) | (((~(v7498) & ~(v7502)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7488)))
  t203 = (v7639 & v7465)
  t204 = zext<?>(v7649)
  t205 = (v7650 << 0x38)
  t206 = (v7641 | v7652)
  t207 = (v7666 * v7659)
  t208 = (v7672 * v7659)
  t209 = (v7366 + v7674)
  t210 = (v7674 + v3371)
  t211 = concat(extract<63:8>(v7659), ((v4079 == 0) ? 0x1 : 0x0))
  t212 = concat(extract<63:8>(v7659), (((v4079 == 0) ? 0x1 : 0x0) | ((v3859 == 0) ? 0x1 : 0x0)))
  t213 = concat(extract<63:8>(v7659), ((((v4079 == 0) ? 0x1 : 0x0) | ((v3859 == 0) ? 0x1 : 0x0)) | ((v3966 == 0) ? 0x1 : 0x0)))
  t214 = zext<?>(v7711)
  t215 = (v7712 | v5173)
  t216 = (v7714 * v7678)
  t217 = (v7668 + v7721)
  t218 = (v7686 - v7721)
  t219 = (v7678 - v7721)
  t220 = (v7725 + v7751)
  t221 = (v7741 - v7751)
  t222 = (v7773 + v7755)
  t223 = (v7796 - v7798)
  t224 = (v7808 + v7798)
  t225 = (v7831 - v7179)
  t226 = (v7843 | v7850)
  t227 = (v7850 * v7833)
  t228 = (v7179 + v7859)
  t229 = (v7833 - v7859)
  t230 = (v7881 - v7863)
  t231 = (v7863 + v7891)
  t232 = (v7879 - v7891)
  t233 = (v7911 + v7895)
  t234 = (v7943 - v7945)
  t235 = (v7955 * v7947)
  t236 = (v7962 + v7945)
  t237 = (v8337 ^ v7281)
  t238 = (v8346 * v8339)
  t239 = (v8356 + v8348)
  t240 = (v8364 * v8372)
  t241 = (v8339 + v8354)
  t242 = (v8378 - v8374)
  t243 = (v8394 + v8386)
  t244 = (v8422 - v8374)
  t245 = (v8430 - v8374)
  t246 = (v8374 + v3292)
  t247 = (v8396 * v8462)
  t248 = (v8438 - v8464)
  t249 = (v8446 - v8464)
  t250 = (v8454 + v8464)
  t251 = (v8476 - v8494)
  t252 = (v8484 + v8494)
  t253 = (v8506 + v8516)
  t254 = zext<?>(v8579)
  t255 = concat(extract<63:8>(v8580), (((v4079 == 1) ? 0x1 : 0x0) & ((v3859 == 1) ? 0x1 : 0x0)))
  t256 = zext<?>(v8590)
  t257 = zext<?>(v8595)
  t258 = (v8596 | v8462)
  t259 = (v8603 | v5567)
  t260 = (v8610 | v8274)
  t261 = (v8560 * v8624)
  t262 = (v8624 * v8552)
  t263 = extract<127:64>((zext<?>(v8624) * 0x3955fc0ac51c7da4))
  t264 = (v8636 + v8631)
  t265 = (v8635 + v4374)
  t266 = (v8640 + zext<?>(v8650))
  t267 = (v8688 + v8686)
  t268 = (v8698 - v8690)
  t269 = (v8710 + v8700)
  t270 = (v8720 + v8708)
  t271 = (v8722 + v8730)
  t272 = (v8838 * v8372)
  t273 = (v8854 * v8846)
  t274 = (v8856 + v8860)
  t275 = (v8862 * v8462)
  t276 = (v8856 - v8864)
  t277 = (v8876 + v8868)
  t278 = (v8868 - v8886)
  t279 = (v8890 + v8860)
  t280 = (v8910 + v8797)
  t281 = (v8912 + v8864)
  t282 = (v8920 + v8886)
  t283 = (v8928 + v8906)
  t284 = (v8944 + v8936)
  t285 = (v8946 + v6482)
  t286 = zext<?>(v9046)
  t287 = (v9186 * v9184)
  t288 = (v9192 >> 0x20)
  t289 = (v9201 >> 0x3c)
  t290 = (v9194 >> (zext<64>(extract<7:0>(v9203)) & 0x3f))
  t291 = (v9210 ^ v9188)
  t292 = (v9217 * v9184)
  t293 = (v9224 ^ v8994)
  t294 = (v9237 * v9230)
  t295 = (v9243 ^ v9239)
  t296 = (v9252 << (zext<64>(extract<7:0>(v9245)) & 0x3f))
  t297 = (v10391 - v10201)
  t298 = (v10393 + v10439)
  t299 = (v10483 - v10201)
  t300 = (v10485 + v10439)
  t301 = (v10387 + v11046)
  t302 = (v20088 ^ v20084)
  t303 = (v20090 * v20084)
  t304 = (v20101 >> 0x3c)
  t305 = (v20110 >> 0x20)
  t306 = (v20112 >> (zext<64>(extract<7:0>(v20103)) & 0x3f))
  t307 = (v20119 ^ v20097)
  t308 = (v20135 ^ v20133)
  t309 = (v20139 * v20133)
  t310 = (v20152 >> 0x3c)
  t311 = (v20161 >> 0x20)
  t312 = (v20163 >> (zext<64>(extract<7:0>(v20154)) & 0x3f))
  t313 = (v20126 * v20084)
  t314 = (v20170 ^ v20146)
  t315 = (v20181 * v20150)
  t316 = (v20188 ^ v20177)
  t317 = (v20201 ^ v20199)
  t318 = (v20203 * v20199)
  t319 = (v20214 >> 0x3c)
  t320 = (v20223 >> 0x20)
  t321 = (v20225 >> (zext<64>(extract<7:0>(v20216)) & 0x3f))
  t322 = (v20239 + v20192)
  t323 = (v20232 ^ v20210)
  t324 = (v20249 * v20199)
  t325 = (v20256 ^ v20177)
  t326 = (v20267 ^ v20260)
  t327 = (v20280 ^ v20276)
  t328 = (v20282 * v20276)
  t329 = (v20293 >> 0x3c)
  t330 = (v20302 >> 0x20)
  t331 = (v20304 >> (zext<64>(extract<7:0>(v20295)) & 0x3f))
  t332 = (v20311 ^ v20289)
  t333 = (v20318 * v20276)
  t334 = (v20325 ^ v20177)
  t335 = (v20336 ^ v20329)
  t336 = (v20338 | v20269)
  t337 = concat(0x0, ((v20485 == 1) ? 0x1 : 0x0))
  t338 = (v20491 ^ v20489)
  t339 = (v20493 * v20489)
  t340 = (v20504 >> 0x3c)
  t341 = (v20513 >> 0x20)
  t342 = (v20515 >> (zext<64>(extract<7:0>(v20506)) & 0x3f))
  t343 = (v20522 ^ v20500)
  t344 = (v20529 * v20489)
  t345 = (v20536 ^ v20177)
  t346 = concat(0x0, ((v20555 == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v20561)
  t348 = (v20241 * v20562)
  t349 = (v20607 ^ v20603)
  t350 = (v20609 * v20603)
  t351 = (v20620 >> 0x3c)
  t352 = (v20629 >> 0x20)
  t353 = (v20631 >> (zext<64>(extract<7:0>(v20622)) & 0x3f))
  t354 = (v20638 ^ v20616)
  t355 = (v20645 * v20603)
  t356 = (v20658 ^ v20656)
  t357 = (v20660 * v20656)
  t358 = (v20671 >> 0x3c)
  t359 = (v20680 >> 0x20)
  t360 = (v20682 >> (zext<64>(extract<7:0>(v20673)) & 0x3f))
  t361 = (v20689 ^ v20667)
  t362 = (v20696 * v20656)
  t363 = (v20703 ^ v20652)
  t364 = (v20714 ^ v20707)
  t365 = (v20725 ^ v20723)
  t366 = (v20727 * v20723)
  t367 = (v20738 >> 0x3c)
  t368 = (v20747 >> 0x20)
  t369 = (v20749 >> (zext<64>(extract<7:0>(v20740)) & 0x3f))
  t370 = (v20756 ^ v20734)
  t371 = (v20763 * v20723)
  t372 = (v20770 ^ v20652)
  t373 = (v20783 ^ v20781)
  t374 = (v20785 * v20781)
  t375 = (v20796 >> 0x3c)
  t376 = (v20805 >> 0x20)
  t377 = (v20807 >> (zext<64>(extract<7:0>(v20798)) & 0x3f))
  t378 = (v20821 ^ v20774)
  t379 = (v20823 | v20716)
  t380 = (v20814 ^ v20792)
  t381 = (v20837 * v20781)
  t382 = (v20844 ^ v20652)
  t383 = (v20855 ^ v20848)
  t384 = (v20886 - v20580)
  t385 = (v20857 | v20830)
  t386 = concat(0x0, ((v20912 == 1) ? 0x1 : 0x0))
  t387 = (v20605 ^ v20916)
  t388 = (v20918 * v20916)
  t389 = (v20929 >> 0x3c)
  t390 = (v20938 >> 0x20)
  t391 = (v20940 >> (zext<64>(extract<7:0>(v20931)) & 0x3f))
  t392 = (v20947 ^ v20925)
  t393 = (v20974 * v20916)
  t394 = (v20981 ^ v20652)
  t395 = (v21011 - v21003)
  t396 = (v21021 + v21013)
  t397 = concat(extract<63:8>(v20985), 0x0)
  t398 = zext<?>(v21253)
  t399 = -(v21256)
  t400 = (v21266 - v21047)
  t401 = (v21516 + v21528)
  t402 = (v21564 + v21556)
  t403 = (v21883 + v21674)
  t404 = (v21939 + v21891)
  t405 = (v21941 + v22011)
  t406 = (v21047 + v10104)
  t407 = (v22267 + v22259)
  t408 = extract<63:56>(v2059)
  t409 = extract<55:48>(v2059)
  t410 = extract<47:40>(v2059)
  t411 = extract<39:32>(v2059)
  t412 = extract<31:24>(v2059)
  t413 = extract<23:16>(v2059)
  t414 = extract<15:8>(v2059)
  t415 = extract<63:56>(v2050)
  t416 = extract<55:48>(v2050)
  t417 = extract<47:40>(v2050)
  t418 = extract<39:32>(v2050)
  t419 = extract<31:24>(v2050)
  t420 = extract<23:16>(v2050)
  t421 = extract<15:8>(v2050)
  t422 = extract<63:56>(v2056)
  t423 = extract<55:48>(v2056)
  t424 = extract<47:40>(v2056)
  t425 = extract<39:32>(v2056)
  t426 = extract<31:24>(v2056)
  t427 = extract<23:16>(v2056)
  t428 = extract<15:8>(v2056)
  t429 = extract<63:56>(v2048)
  t430 = extract<55:48>(v2048)
  t431 = extract<47:40>(v2048)
  t432 = extract<39:32>(v2048)
  t433 = extract<31:24>(v2048)
  t434 = extract<23:16>(v2048)
  t435 = extract<15:8>(v2048)
  t436 = extract<63:56>(v2049)
  t437 = extract<55:48>(v2049)
  t438 = extract<47:40>(v2049)
  t439 = extract<39:32>(v2049)
  t440 = extract<31:24>(v2049)
  t441 = extract<23:16>(v2049)
  t442 = extract<15:8>(v2049)
  t443 = extract<63:56>(v2055)
  t444 = extract<55:48>(v2055)
  t445 = extract<47:40>(v2055)
  t446 = extract<39:32>(v2055)
  t447 = extract<31:24>(v2055)
  t448 = extract<23:16>(v2055)
  t449 = extract<15:8>(v2055)
  t450 = extract<63:56>(v2054)
  t451 = extract<55:48>(v2054)
  t452 = extract<47:40>(v2054)
  t453 = extract<39:32>(v2054)
  t454 = extract<31:24>(v2054)
  t455 = extract<23:16>(v2054)
  t456 = extract<15:8>(v2054)
  t457 = extract<63:56>(v2051)
  t458 = extract<55:48>(v2051)
  t459 = extract<47:40>(v2051)
  t460 = extract<39:32>(v2051)
  t461 = extract<31:24>(v2051)
  t462 = extract<23:16>(v2051)
  t463 = extract<15:8>(v2051)
  t464 = extract<63:56>(v2247)
  t465 = extract<55:48>(v2247)
  t466 = extract<47:40>(v2247)
  t467 = extract<39:32>(v2247)
  t468 = extract<31:24>(v2247)
  t469 = extract<23:16>(v2247)
  t470 = extract<15:8>(v2247)
  t471 = extract<63:56>(v2058)
  t472 = extract<55:48>(v2058)
  t473 = extract<47:40>(v2058)
  t474 = extract<39:32>(v2058)
  t475 = extract<31:24>(v2058)
  t476 = extract<23:16>(v2058)
  t477 = extract<15:8>(v2058)
  t478 = extract<63:56>(v2053)
  t479 = extract<55:48>(v2053)
  t480 = extract<47:40>(v2053)
  t481 = extract<39:32>(v2053)
  t482 = extract<31:24>(v2053)
  t483 = extract<23:16>(v2053)
  t484 = extract<15:8>(v2053)
  t485 = extract<63:56>(v2057)
  t486 = extract<55:48>(v2057)
  t487 = extract<47:40>(v2057)
  t488 = extract<39:32>(v2057)
  t489 = extract<31:24>(v2057)
  t490 = extract<23:16>(v2057)
  t491 = extract<15:8>(v2057)
  t492 = extract<63:56>(v2805)
  t493 = extract<55:48>(v2805)
  t494 = extract<47:40>(v2805)
  t495 = extract<39:32>(v2805)
  t496 = extract<31:24>(v2805)
  t497 = extract<23:16>(v2805)
  t498 = extract<15:8>(v2805)
  t499 = extract<63:56>(v2944)
  t500 = extract<55:48>(v2944)
  t501 = extract<47:40>(v2944)
  t502 = extract<39:32>(v2944)
  t503 = extract<31:24>(v2944)
  t504 = extract<23:16>(v2944)
  t505 = extract<15:8>(v2944)
  t506 = extract<63:56>(v2961)
  t507 = extract<55:48>(v2961)
  t508 = extract<47:40>(v2961)
  t509 = extract<39:32>(v2961)
  t510 = extract<31:24>(v2961)
  t511 = extract<23:16>(v2961)
  t512 = extract<15:8>(v2961)
  t513 = extract<63:56>(v2974)
  t514 = extract<55:48>(v2974)
  t515 = extract<47:40>(v2974)
  t516 = extract<39:32>(v2974)
  t517 = extract<31:24>(v2974)
  t518 = extract<23:16>(v2974)
  t519 = extract<15:8>(v2974)
  t520 = extract<63:56>(v2987)
  t521 = extract<55:48>(v2987)
  t522 = extract<47:40>(v2987)
  t523 = extract<39:32>(v2987)
  t524 = extract<31:24>(v2987)
  t525 = extract<23:16>(v2987)
  t526 = extract<15:8>(v2987)
  t527 = extract<63:56>(v3000)
  t528 = extract<55:48>(v3000)
  t529 = extract<47:40>(v3000)
  t530 = extract<39:32>(v3000)
  t531 = extract<31:24>(v3000)
  t532 = extract<23:16>(v3000)
  t533 = extract<15:8>(v3000)
  t534 = (v3844 - v3851)
  t535 = ((v3859 == 0) ? 0x1 : 0x0)
  t536 = ((v3859 == 1) ? 0x1 : 0x0)
  t537 = extract<63:56>(v2959)
  t538 = extract<55:48>(v2959)
  t539 = extract<47:40>(v2959)
  t540 = extract<39:32>(v2959)
  t541 = extract<31:24>(v2959)
  t542 = extract<23:16>(v2959)
  t543 = extract<15:8>(v2959)
  t544 = extract<63:56>(v3776)
  t545 = extract<55:48>(v3776)
  t546 = extract<47:40>(v3776)
  t547 = extract<39:32>(v3776)
  t548 = extract<31:24>(v3776)
  t549 = extract<23:16>(v3776)
  t550 = extract<15:8>(v3776)
  t551 = (v3933 - v3951)
  t552 = ((v3966 == 0) ? 0x1 : 0x0)
  t553 = extract<31:0>(v3968)
  t554 = (v4057 - v4064)
  t555 = extract<31:0>(v4081)
  t556 = ((v4079 == 0) ? 0x1 : 0x0)
  t557 = (((v3966 == 1) ? 0x1 : 0x0) & ((v3859 == 1) ? 0x1 : 0x0))
  t558 = zext<?>(v4102)
  t559 = (v4103 & extract<31:0>(v4081))
  t560 = extract<63:56>(v4176)
  t561 = extract<55:48>(v4176)
  t562 = extract<47:40>(v4176)
  t563 = extract<39:32>(v4176)
  t564 = extract<31:24>(v4106)
  t565 = extract<23:16>(v4106)
  t566 = extract<15:8>(v4106)
  t567 = extract<63:56>(v4605)
  t568 = extract<55:48>(v4605)
  t569 = extract<47:40>(v4605)
  t570 = extract<39:32>(v4605)
  t571 = extract<31:24>(v4605)
  t572 = extract<23:16>(v4605)
  t573 = extract<15:8>(v4605)
  t574 = (v5149 - v5156)
  t575 = (extract<31:0>(v5170) & extract<31:0>(v5075))
  t576 = extract<63:56>(v5192)
  t577 = extract<55:48>(v5192)
  t578 = extract<47:40>(v5192)
  t579 = extract<39:32>(v5192)
  t580 = extract<31:24>(v5192)
  t581 = extract<23:16>(v5192)
  t582 = extract<15:8>(v5192)
  t583 = extract<63:56>(v5215)
  t584 = extract<55:48>(v5215)
  t585 = extract<47:40>(v5215)
  t586 = extract<39:32>(v5215)
  t587 = extract<31:24>(v5215)
  t588 = extract<23:16>(v5215)
  t589 = extract<15:8>(v5215)
  t590 = extract<63:56>(v5173)
  t591 = extract<55:48>(v5173)
  t592 = extract<47:40>(v5173)
  t593 = extract<39:32>(v5173)
  t594 = extract<31:24>(v5172)
  t595 = extract<23:16>(v5172)
  t596 = extract<15:8>(v5172)
  t597 = extract<63:56>(v5246)
  t598 = extract<55:48>(v5246)
  t599 = extract<47:40>(v5246)
  t600 = extract<39:32>(v5246)
  t601 = extract<31:24>(v5246)
  t602 = extract<23:16>(v5246)
  t603 = extract<15:8>(v5246)
  t604 = extract<63:56>(v5271)
  t605 = extract<55:48>(v5271)
  t606 = extract<47:40>(v5271)
  t607 = extract<39:32>(v5271)
  t608 = extract<31:24>(v5271)
  t609 = extract<23:16>(v5271)
  t610 = extract<15:8>(v5271)
  t611 = extract<63:56>(v5341)
  t612 = extract<55:48>(v5341)
  t613 = extract<47:40>(v5341)
  t614 = extract<39:32>(v5341)
  t615 = extract<31:24>(v5341)
  t616 = extract<23:16>(v5341)
  t617 = extract<15:8>(v5341)
  t618 = extract<63:56>(v5595)
  t619 = extract<55:48>(v5595)
  t620 = extract<47:40>(v5595)
  t621 = extract<39:32>(v5595)
  t622 = extract<31:24>(v5595)
  t623 = extract<23:16>(v5595)
  t624 = extract<15:8>(v5595)
  t625 = extract<63:56>(v5898)
  t626 = extract<55:48>(v5898)
  t627 = extract<47:40>(v5898)
  t628 = extract<39:32>(v5898)
  t629 = extract<31:24>(v5898)
  t630 = extract<23:16>(v5898)
  t631 = extract<15:8>(v5898)
  t632 = extract<63:56>(v6482)
  t633 = extract<55:48>(v6482)
  t634 = extract<47:40>(v6482)
  t635 = extract<39:32>(v6482)
  t636 = extract<31:24>(v6482)
  t637 = extract<23:16>(v6482)
  t638 = extract<15:8>(v6482)
  t639 = extract<63:56>(v6611)
  t640 = extract<55:48>(v6611)
  t641 = extract<47:40>(v6611)
  t642 = extract<39:32>(v6611)
  t643 = extract<31:24>(v6611)
  t644 = extract<23:16>(v6611)
  t645 = extract<15:8>(v6611)
  t646 = ((((v4079 == 0) ? 0x1 : 0x0) | ((v3966 == 0) ? 0x1 : 0x0)) | ((v3859 == 0) ? 0x1 : 0x0))
  t647 = zext<?>(v6698)
  t648 = extract<63:56>(v6702)
  t649 = extract<55:48>(v6702)
  t650 = extract<47:40>(v6702)
  t651 = extract<39:32>(v6702)
  t652 = extract<31:24>(v6702)
  t653 = extract<23:16>(v6702)
  t654 = extract<15:8>(v6702)
  t655 = extract<63:56>(v7281)
  t656 = extract<55:48>(v7281)
  t657 = extract<47:40>(v7281)
  t658 = extract<39:32>(v7281)
  t659 = extract<31:24>(v7281)
  t660 = extract<23:16>(v7281)
  t661 = extract<15:8>(v7281)
  t662 = extract<31:0>((v7310 + v7366))
  t663 = (v7377 & 0xfffffff)
  t664 = (0x1ff000 - v7380)
  t665 = (extract<31:0>(v7408) + extract<31:0>(v7430))
  t666 = (0x7fff0 + v7432)
  t667 = (0xfffffff & v7441)
  t668 = (0x7fff0 - v7450)
  t669 = extract<63:56>(v7523)
  t670 = extract<55:48>(v7523)
  t671 = extract<47:40>(v7523)
  t672 = extract<39:32>(v7523)
  t673 = extract<31:24>(v7523)
  t674 = extract<23:16>(v7523)
  t675 = extract<15:8>(v7523)
  t676 = extract<63:56>(v7536)
  t677 = extract<55:48>(v7536)
  t678 = extract<47:40>(v7536)
  t679 = extract<39:32>(v7536)
  t680 = extract<31:24>(v7536)
  t681 = extract<23:16>(v7536)
  t682 = extract<15:8>(v7536)
  t683 = extract<63:56>(v7169)
  t684 = extract<55:48>(v7169)
  t685 = extract<47:40>(v7169)
  t686 = extract<39:32>(v7169)
  t687 = extract<31:24>(v7169)
  t688 = extract<23:16>(v7169)
  t689 = extract<15:8>(v7169)
  t690 = extract<63:56>(v7332)
  t691 = extract<55:48>(v7332)
  t692 = extract<47:40>(v7332)
  t693 = extract<39:32>(v7332)
  t694 = extract<31:24>(v7332)
  t695 = extract<23:16>(v7332)
  t696 = extract<15:8>(v7332)
  t697 = extract<63:56>(v7356)
  t698 = extract<55:48>(v7356)
  t699 = extract<47:40>(v7356)
  t700 = extract<39:32>(v7356)
  t701 = extract<31:24>(v7356)
  t702 = extract<23:16>(v7356)
  t703 = extract<15:8>(v7356)
  t704 = (v7432 & 0xfffffff)
  t705 = ((((((~(v7424) & ~(v7428)) == 1) ? 0x1 : 0x0) & ((v7613 == 1) ? 0x1 : 0x0)) | (((~(v7498) & ~(v7502)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7488))
  t706 = zext<?>(v7648)
  t707 = ((((v4079 == 0) ? 0x1 : 0x0) | ((v3859 == 0) ? 0x1 : 0x0)) | ((v3966 == 0) ? 0x1 : 0x0))
  t708 = zext<?>(v7710)
  t709 = extract<63:56>(v7777)
  t710 = extract<55:48>(v7777)
  t711 = extract<47:40>(v7777)
  t712 = extract<39:32>(v7777)
  t713 = extract<31:24>(v7777)
  t714 = extract<23:16>(v7777)
  t715 = extract<15:8>(v7777)
  t716 = extract<63:56>(v7812)
  t717 = extract<55:48>(v7812)
  t718 = extract<47:40>(v7812)
  t719 = extract<39:32>(v7812)
  t720 = extract<31:24>(v7812)
  t721 = extract<23:16>(v7812)
  t722 = extract<15:8>(v7812)
  t723 = extract<63:56>(v7915)
  t724 = extract<55:48>(v7915)
  t725 = extract<47:40>(v7915)
  t726 = extract<39:32>(v7915)
  t727 = extract<31:24>(v7915)
  t728 = extract<23:16>(v7915)
  t729 = extract<15:8>(v7915)
  t730 = extract<63:56>(v7966)
  t731 = extract<55:48>(v7966)
  t732 = extract<47:40>(v7966)
  t733 = extract<39:32>(v7966)
  t734 = extract<31:24>(v7966)
  t735 = extract<23:16>(v7966)
  t736 = extract<15:8>(v7966)
  t737 = extract<63:56>(v8302)
  t738 = extract<55:48>(v8302)
  t739 = extract<47:40>(v8302)
  t740 = extract<39:32>(v8302)
  t741 = extract<31:24>(v8302)
  t742 = extract<23:16>(v8302)
  t743 = extract<15:8>(v8302)
  t744 = extract<63:56>(v8520)
  t745 = extract<55:48>(v8520)
  t746 = extract<47:40>(v8520)
  t747 = extract<39:32>(v8520)
  t748 = extract<31:24>(v8520)
  t749 = extract<23:16>(v8520)
  t750 = extract<15:8>(v8520)
  t751 = (((v4079 == 1) ? 0x1 : 0x0) & ((v3859 == 1) ? 0x1 : 0x0))
  t752 = zext<?>(v8589)
  t753 = (extract<31:0>(v8593) & v8590)
  t754 = extract<63:56>(v8648)
  t755 = extract<55:48>(v8648)
  t756 = extract<47:40>(v8648)
  t757 = extract<39:32>(v8648)
  t758 = extract<31:24>(v8648)
  t759 = extract<23:16>(v8648)
  t760 = extract<15:8>(v8648)
  t761 = extract<63:56>(v8656)
  t762 = extract<55:48>(v8656)
  t763 = extract<47:40>(v8656)
  t764 = extract<39:32>(v8656)
  t765 = extract<31:24>(v8656)
  t766 = extract<23:16>(v8656)
  t767 = extract<15:8>(v8656)
  t768 = extract<63:56>(v8734)
  t769 = extract<55:48>(v8734)
  t770 = extract<47:40>(v8734)
  t771 = extract<39:32>(v8734)
  t772 = extract<31:24>(v8734)
  t773 = extract<23:16>(v8734)
  t774 = extract<15:8>(v8734)
  t775 = concat(v8676, v8677, v8678, v8679, v8680, v8681, v8682, v8683, v8665, v8666, v8667, v8668, v8669, v8670, v8671, v8672)
  t776 = extract<63:56>(v9010)
  t777 = extract<55:48>(v9010)
  t778 = extract<47:40>(v9010)
  t779 = extract<39:32>(v9010)
  t780 = extract<31:24>(v9010)
  t781 = extract<23:16>(v9010)
  t782 = extract<15:8>(v9010)
  t783 = extract<63:56>(v9014)
  t784 = extract<55:48>(v9014)
  t785 = extract<47:40>(v9014)
  t786 = extract<39:32>(v9014)
  t787 = extract<31:24>(v9014)
  t788 = extract<23:16>(v9014)
  t789 = extract<15:8>(v9014)
  t790 = extract<63:56>(v9034)
  t791 = extract<55:48>(v9034)
  t792 = extract<47:40>(v9034)
  t793 = extract<39:32>(v9034)
  t794 = extract<31:24>(v9034)
  t795 = extract<23:16>(v9034)
  t796 = extract<15:8>(v9034)
  t797 = extract<63:56>(v9030)
  t798 = extract<55:48>(v9030)
  t799 = extract<47:40>(v9030)
  t800 = extract<39:32>(v9030)
  t801 = extract<31:24>(v9030)
  t802 = extract<23:16>(v9030)
  t803 = extract<15:8>(v9030)
  t804 = extract<63:56>(v8988)
  t805 = extract<55:48>(v8988)
  t806 = extract<47:40>(v8988)
  t807 = extract<39:32>(v8988)
  t808 = extract<31:24>(v8988)
  t809 = extract<23:16>(v8988)
  t810 = extract<15:8>(v8988)
  t811 = extract<63:56>(v9044)
  t812 = extract<55:48>(v9044)
  t813 = extract<47:40>(v9044)
  t814 = extract<39:32>(v9044)
  t815 = extract<31:24>(v9044)
  t816 = extract<23:16>(v9044)
  t817 = extract<15:8>(v9044)
  t818 = extract<63:56>(v9022)
  t819 = extract<55:48>(v9022)
  t820 = extract<47:40>(v9022)
  t821 = extract<39:32>(v9022)
  t822 = extract<31:24>(v9022)
  t823 = extract<23:16>(v9022)
  t824 = extract<15:8>(v9022)
  t825 = extract<63:56>(v9004)
  t826 = extract<55:48>(v9004)
  t827 = extract<47:40>(v9004)
  t828 = extract<39:32>(v9004)
  t829 = extract<31:24>(v9004)
  t830 = extract<23:16>(v9004)
  t831 = extract<15:8>(v9004)
  t832 = extract<63:56>(v9245)
  t833 = extract<55:48>(v9245)
  t834 = extract<47:40>(v9245)
  t835 = extract<39:32>(v9245)
  t836 = extract<31:24>(v9245)
  t837 = extract<23:16>(v9245)
  t838 = extract<15:8>(v9245)
  t839 = extract<63:56>(v9016)
  t840 = extract<55:48>(v9016)
  t841 = extract<47:40>(v9016)
  t842 = extract<39:32>(v9016)
  t843 = extract<31:24>(v9016)
  t844 = extract<23:16>(v9016)
  t845 = extract<15:8>(v9016)
  t846 = extract<63:56>(v9274)
  t847 = extract<55:48>(v9274)
  t848 = extract<47:40>(v9274)
  t849 = extract<39:32>(v9274)
  t850 = extract<31:24>(v9274)
  t851 = extract<23:16>(v9274)
  t852 = extract<15:8>(v9274)
  t853 = extract<63:56>(v9182)
  t854 = extract<55:48>(v9182)
  t855 = extract<47:40>(v9182)
  t856 = extract<39:32>(v9182)
  t857 = extract<31:24>(v9182)
  t858 = extract<23:16>(v9182)
  t859 = extract<15:8>(v9182)
  t860 = extract<63:56>(v9339)
  t861 = extract<55:48>(v9339)
  t862 = extract<47:40>(v9339)
  t863 = extract<39:32>(v9339)
  t864 = extract<31:24>(v9339)
  t865 = extract<23:16>(v9339)
  t866 = extract<15:8>(v9339)
  t867 = extract<63:56>(v9323)
  t868 = extract<55:48>(v9323)
  t869 = extract<47:40>(v9323)
  t870 = extract<39:32>(v9323)
  t871 = extract<31:24>(v9323)
  t872 = extract<23:16>(v9323)
  t873 = extract<15:8>(v9323)
  t874 = extract<63:56>(v9422)
  t875 = extract<55:48>(v9422)
  t876 = extract<47:40>(v9422)
  t877 = extract<39:32>(v9422)
  t878 = extract<31:24>(v9422)
  t879 = extract<23:16>(v9422)
  t880 = extract<15:8>(v9422)
  t881 = extract<63:56>(v9333)
  t882 = extract<55:48>(v9333)
  t883 = extract<47:40>(v9333)
  t884 = extract<39:32>(v9333)
  t885 = extract<31:24>(v9333)
  t886 = extract<23:16>(v9333)
  t887 = extract<15:8>(v9333)
  t888 = extract<63:56>(v9230)
  t889 = extract<55:48>(v9230)
  t890 = extract<47:40>(v9230)
  t891 = extract<39:32>(v9230)
  t892 = extract<31:24>(v9230)
  t893 = extract<23:16>(v9230)
  t894 = extract<15:8>(v9230)
  t895 = extract<63:56>(v9354)
  t896 = extract<55:48>(v9354)
  t897 = extract<47:40>(v9354)
  t898 = extract<39:32>(v9354)
  t899 = extract<31:24>(v9354)
  t900 = extract<23:16>(v9354)
  t901 = extract<15:8>(v9354)
  t902 = extract<63:56>(v9351)
  t903 = extract<55:48>(v9351)
  t904 = extract<47:40>(v9351)
  t905 = extract<39:32>(v9351)
  t906 = extract<31:24>(v9351)
  t907 = extract<23:16>(v9351)
  t908 = extract<15:8>(v9351)
  t909 = extract<63:56>(v9549)
  t910 = extract<55:48>(v9549)
  t911 = extract<47:40>(v9549)
  t912 = extract<39:32>(v9549)
  t913 = extract<31:24>(v9549)
  t914 = extract<23:16>(v9549)
  t915 = extract<15:8>(v9549)
  t916 = extract<63:56>(v9546)
  t917 = extract<55:48>(v9546)
  t918 = extract<47:40>(v9546)
  t919 = extract<39:32>(v9546)
  t920 = extract<31:24>(v9546)
  t921 = extract<23:16>(v9546)
  t922 = extract<15:8>(v9546)
  t923 = extract<63:56>(v9342)
  t924 = extract<55:48>(v9342)
  t925 = extract<47:40>(v9342)
  t926 = extract<39:32>(v9342)
  t927 = extract<31:24>(v9342)
  t928 = extract<23:16>(v9342)
  t929 = extract<15:8>(v9342)
  t930 = extract<63:56>(v9348)
  t931 = extract<55:48>(v9348)
  t932 = extract<47:40>(v9348)
  t933 = extract<39:32>(v9348)
  t934 = extract<31:24>(v9348)
  t935 = extract<23:16>(v9348)
  t936 = extract<15:8>(v9348)
  t937 = extract<63:56>(v9710)
  t938 = extract<55:48>(v9710)
  t939 = extract<47:40>(v9710)
  t940 = extract<39:32>(v9710)
  t941 = extract<31:24>(v9710)
  t942 = extract<23:16>(v9710)
  t943 = extract<15:8>(v9710)
  t944 = extract<63:56>(v9336)
  t945 = extract<55:48>(v9336)
  t946 = extract<47:40>(v9336)
  t947 = extract<39:32>(v9336)
  t948 = extract<31:24>(v9336)
  t949 = extract<23:16>(v9336)
  t950 = extract<15:8>(v9336)
  t951 = extract<63:56>(v9188)
  t952 = extract<55:48>(v9188)
  t953 = extract<47:40>(v9188)
  t954 = extract<39:32>(v9188)
  t955 = extract<31:24>(v9188)
  t956 = extract<23:16>(v9188)
  t957 = extract<15:8>(v9188)
  t958 = extract<63:56>(v10117)
  t959 = extract<55:48>(v10117)
  t960 = extract<47:40>(v10117)
  t961 = extract<39:32>(v10117)
  t962 = extract<31:24>(v10117)
  t963 = extract<23:16>(v10117)
  t964 = extract<15:8>(v10117)
  t965 = extract<63:56>(v10156)
  t966 = extract<55:48>(v10156)
  t967 = extract<47:40>(v10156)
  t968 = extract<39:32>(v10156)
  t969 = extract<31:24>(v10156)
  t970 = extract<23:16>(v10156)
  t971 = extract<15:8>(v10156)
  t972 = extract<63:56>(v10255)
  t973 = extract<55:48>(v10255)
  t974 = extract<47:40>(v10255)
  t975 = extract<39:32>(v10255)
  t976 = extract<31:24>(v10255)
  t977 = extract<23:16>(v10255)
  t978 = extract<15:8>(v10255)
  t979 = extract<63:56>(v10285)
  t980 = extract<55:48>(v10285)
  t981 = extract<47:40>(v10285)
  t982 = extract<39:32>(v10285)
  t983 = extract<31:24>(v10285)
  t984 = extract<23:16>(v10285)
  t985 = extract<15:8>(v10285)
  t986 = extract<63:56>(v10324)
  t987 = extract<55:48>(v10324)
  t988 = extract<47:40>(v10324)
  t989 = extract<39:32>(v10324)
  t990 = extract<31:24>(v10324)
  t991 = extract<23:16>(v10324)
  t992 = extract<15:8>(v10324)
  t993 = extract<63:56>(v10337)
  t994 = extract<55:48>(v10337)
  t995 = extract<47:40>(v10337)
  t996 = extract<39:32>(v10337)
  t997 = extract<31:24>(v10337)
  t998 = extract<23:16>(v10337)
  t999 = extract<15:8>(v10337)
  t1000 = extract<63:56>(v10350)
  t1001 = extract<55:48>(v10350)
  t1002 = extract<47:40>(v10350)
  t1003 = extract<39:32>(v10350)
  t1004 = extract<31:24>(v10350)
  t1005 = extract<23:16>(v10350)
  t1006 = extract<15:8>(v10350)
  t1007 = extract<63:56>(v11065)
  t1008 = extract<55:48>(v11065)
  t1009 = extract<47:40>(v11065)
  t1010 = extract<39:32>(v11065)
  t1011 = extract<31:24>(v11065)
  t1012 = extract<23:16>(v11065)
  t1013 = extract<15:8>(v11065)
  t1014 = (v20540 - v20547)
  t1015 = (extract<31:0>(v20559) & extract<31:0>(v20487))
  t1016 = extract<63:56>(v20562)
  t1017 = extract<55:48>(v20562)
  t1018 = extract<47:40>(v20562)
  t1019 = extract<39:32>(v20562)
  t1020 = extract<31:24>(v20561)
  t1021 = extract<23:16>(v20561)
  t1022 = extract<15:8>(v20561)
  t1023 = extract<63:56>(v20985)
  t1024 = extract<55:48>(v20985)
  t1025 = extract<47:40>(v20985)
  t1026 = extract<39:32>(v20985)
  t1027 = extract<31:24>(v20985)
  t1028 = extract<23:16>(v20985)
  t1029 = extract<15:8>(v20985)
  t1030 = extract<31:0>(v21045)
  t1031 = extract<63:56>(v22301)
  t1032 = extract<55:48>(v22301)
  t1033 = extract<47:40>(v22301)
  t1034 = extract<39:32>(v22301)
  t1035 = extract<31:24>(v22301)
  t1036 = extract<23:16>(v22301)
  t1037 = extract<15:8>(v22301)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fdcc66: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d6878e: mov rbp, rsp
    rbp = v2770;

    // 0x180d68798: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d687a3: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x180d687bb: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180d687c3: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180d68806: mov rcx, rdx
    rcx = v2879;

    // 0x180d68809: mov rbx, rdx
    rbx = v2879;

    // 0x180d68828: imul rdx, rsi
    rdx = v2901;

    // 0x180d6882c: mov r15, rsi
    r15 = v2875;

    // 0x180d68835: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180d68841: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180d68846: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x180d6884b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180d6885a: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180d68869: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x180d68878: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180d688a5: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180d688ed: mov rcx, rbx
    rcx = v2889;

    // 0x180d68900: imul rdx, r15
    rdx = v3112;

    // 0x180d68925: mov rcx, rbx
    rcx = v2889;

    // 0x180d6893c: imul rdx, r15
    rdx = v3185;

    // 0x180d6897b: mov r8, rdi
    r8 = v2833;

    // 0x180d6897e: mov rdx, rbx
    rdx = v2889;

    // 0x180d68991: imul rdx, r15
    rdx = v3268;

    // 0x180d68995: mov r13, r15
    r13 = v2926;

    // 0x180d689b3: mov rcx, r10
    rcx = v2831;

    // 0x180d689ba: mov rdx, r10
    rdx = v2831;

    // 0x180d689c0: mov rbx, rdx
    rbx = v3337;

    // 0x180d689d4: mov r15, r8
    r15 = v3254;

    // 0x180d689f6: mov rcx, rdx
    rcx = v3371;

    // 0x180d68a00: mov r8, rdx
    r8 = v3371;

    // 0x180d68a27: mov r9, rcx
    r9 = v3461;

    // 0x180d68a37: imul r9, r13
    r9 = v3494;

    // 0x180d68a3b: mov rdi, r13
    rdi = v3280;

    // 0x180d68a7b: imul rcx, r8
    rcx = v3589;

    // 0x180d68a82: mov rcx, rbx
    rcx = v3345;

    // 0x180d68a88: mov rsi, rcx
    rsi = v3627;

    // 0x180d68aad: mov r9, r11
    r9 = v2959;

    // 0x180d68ab0: xor r9, r8
    r9 = t1;

    // 0x180d68ab3: imul r9, r8
    r9 = t2;

    // 0x180d68ab7: mov rcx, r9
    rcx = v3679;

    // 0x180d68aba: shr rcx, 0x3c
    rcx = t3;

    // 0x180d68abe: mov rax, r9
    rax = v3679;

    // 0x180d68ac1: shr rax, 0x20
    rax = t4;

    // 0x180d68ac5: shr rax, cl
    rax = t5;

    // 0x180d68ad5: xor rax, r9
    rax = t6;

    // 0x180d68ad8: imul rax, r8
    rax = t7;

    // 0x180d68ae6: mov r8, r11
    r8 = v2959;

    // 0x180d68ae9: xor r8, rdx
    r8 = t8;

    // 0x180d68aec: imul r8, rdx
    r8 = t9;

    // 0x180d68af0: mov rcx, r8
    rcx = v3740;

    // 0x180d68af3: shr rcx, 0x3c
    rcx = t10;

    // 0x180d68af7: mov rbx, r8
    rbx = v3740;

    // 0x180d68afa: shr rbx, 0x20
    rbx = t11;

    // 0x180d68afe: shr rbx, cl
    rbx = t12;

    // 0x180d68b01: xor rbx, r8
    rbx = t13;

    // 0x180d68b04: imul rbx, rdx
    rbx = t14;

    // 0x180d68b0b: imul r13, rdi
    r13 = v3780;

    // 0x180d68b3e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2957;

    // 0x180d68b48: xor rax, rbx
    rax = t15;

    // 0x180d68b5c: sete r14b
    r14 = t16;

    // 0x180d68b6e: mov rdx, r11
    rdx = v2959;

    // 0x180d68b78: xor rdx, r9
    rdx = t17;

    // 0x180d68b7b: imul rdx, r9
    rdx = t18;

    // 0x180d68b7f: mov rcx, rdx
    rcx = v3893;

    // 0x180d68b82: shr rcx, 0x3c
    rcx = t19;

    // 0x180d68b86: mov rax, rdx
    rax = v3893;

    // 0x180d68b89: shr rax, 0x20
    rax = t20;

    // 0x180d68b8d: shr rax, cl
    rax = t21;

    // 0x180d68b90: xor rax, rdx
    rax = t22;

    // 0x180d68b93: imul rax, r9
    rax = t23;

    // 0x180d68b97: xor rax, rbx
    rax = t24;

    // 0x180d68bad: sete dil
    rdi = t25;

    // 0x180d68bc6: xor r11, rax
    r11 = t26;

    // 0x180d68bc9: imul r11, rax
    r11 = t27;

    // 0x180d68bcd: mov rcx, r11
    rcx = v3994;

    // 0x180d68bd0: shr rcx, 0x3c
    rcx = t28;

    // 0x180d68bd4: mov r9, r11
    r9 = v3994;

    // 0x180d68bd7: shr r9, 0x20
    r9 = t29;

    // 0x180d68bdb: shr r9, cl
    r9 = t30;

    // 0x180d68bec: xor r9, r11
    r9 = t31;

    // 0x180d68bef: imul r9, rax
    r9 = t32;

    // 0x180d68bf3: mov eax, edi
    rax = t33;

    // 0x180d68bf5: and al, r14b
    rax = t34;

    // 0x180d68bf8: xor r9, rbx
    r9 = t35;

    // 0x180d68c0a: sete dl
    rdx = t36;

    // 0x180d68c1b: movzx eax, al
    rax = t37;

    // 0x180d68c1e: and eax, edx
    rax = t38;

    // 0x180d68c20: imul r12, rax
    r12 = t39;

    // 0x180d68c24: mov rcx, rax
    rcx = v4107;

    // 0x180d68c27: sub r8, r12
    r8 = t40;

    // 0x180d68c31: add rsi, r12
    rsi = t41;

    // 0x180d68c34: mov r9, qword ptr [rbp - 0x28]
    r9 = v3280;

    // 0x180d68c38: imul r8, r9
    r8 = v4120;

    // 0x180d68c3c: add rsi, r8
    rsi = t42;

    // 0x180d68c4d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2831;

    // 0x180d68c5d: mov rdx, rcx
    rdx = v4118;

    // 0x180d68c60: imul rax, rcx
    rax = t43;

    // 0x180d68c64: mov r11, qword ptr [rbp - 0x10]
    r11 = v2889;

    // 0x180d68c68: mov rcx, r11
    rcx = v4182;

    // 0x180d68c6b: sub rcx, rax
    rcx = t44;

    // 0x180d68c6e: add rcx, rdi
    rcx = t45;

    // 0x180d68c71: mov rdi, r9
    rdi = v4144;

    // 0x180d68c74: imul rcx, r9
    rcx = v4194;

    // 0x180d68c78: add rax, rsi
    rax = t46;

    // 0x180d68c7b: add rax, -0x88
    rax = t47;

    // 0x180d68c81: mov r9, rsi
    r9 = v4162;

    // 0x180d68c8c: imul rax, rdx
    rax = t48;

    // 0x180d68c90: mov rcx, r11
    rcx = v4182;

    // 0x180d68c93: sub rcx, rax
    rcx = t49;

    // 0x180d68c96: add rcx, 0x78
    rcx = t50;

    // 0x180d68c9a: imul rcx, rdi
    rcx = v4261;

    // 0x180d68c9e: mov r10, rdi
    r10 = v4202;

    // 0x180d68ca1: add rax, rsi
    rax = t51;

    // 0x180d68ca4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3367;

    // 0x180d68cbe: imul rax, rdx
    rax = t52;

    // 0x180d68cc2: mov rcx, r11
    rcx = v4182;

    // 0x180d68cc5: sub rcx, rax
    rcx = t53;

    // 0x180d68cc8: add rcx, 0x70
    rcx = t54;

    // 0x180d68ccc: imul rcx, r10
    rcx = v4325;

    // 0x180d68cd0: add rax, r9
    rax = t55;

    // 0x180d68d20: imul rax, rdx
    rax = t56;

    // 0x180d68d24: mov rcx, r11
    rcx = v4182;

    // 0x180d68d27: sub rcx, rax
    rcx = t57;

    // 0x180d68d2a: add rcx, 0x60
    rcx = t58;

    // 0x180d68d2e: imul rcx, r10
    rcx = v4453;

    // 0x180d68d32: add rax, r9
    rax = t59;

    // 0x180d68d3f: imul r14, rdx
    r14 = t60;

    // 0x180d68d4a: mov rax, r11
    rax = v4182;

    // 0x180d68d4d: mov rsi, r11
    rsi = v4182;

    // 0x180d68d50: sub rsi, r14
    rsi = t61;

    // 0x180d68d53: add rsi, 0x50
    rsi = t62;

    // 0x180d68d57: imul rsi, r10
    rsi = v4521;

    // 0x180d68d5b: add r14, r9
    r14 = t63;

    // 0x180d68d62: imul rcx, rdx
    rcx = t64;

    // 0x180d68d66: mov r8, r11
    r8 = v4182;

    // 0x180d68d69: sub r8, rcx
    r8 = t65;

    // 0x180d68d6c: add r8, 0x40
    r8 = t66;

    // 0x180d68d70: imul r8, r10
    r8 = v4557;

    // 0x180d68d74: add rcx, r9
    rcx = t67;

    // 0x180d68d7b: imul r15, rdx
    r15 = t68;

    // 0x180d68d7f: sub rax, r15
    rax = t69;

    // 0x180d68d82: add rax, 0x34
    rax = t70;

    // 0x180d68d86: imul rax, r10
    rax = v4597;

    // 0x180d68d8e: add r15, r9
    r15 = t71;

    // 0x180d68d91: mov rax, qword ptr [rbp - 0xb8]
    rax = v3371;

    // 0x180d68dac: mov r9, qword ptr [rbp - 0x50]
    r9 = v3390;

    // 0x180d68db3: mov r10, qword ptr [rbp - 0x40]
    r10 = v3410;

    // 0x180d68dcc: mov bl, byte ptr [rbp - 0x20]
    rbx = t72;

    // 0x180d68dcf: or bl, byte ptr [rbp - 0x38]
    rbx = t73;

    // 0x180d68dd9: mov r14, rdx
    r14 = v4705;

    // 0x180d68de3: imul r14, r13
    r14 = v4709;

    // 0x180d68e0b: mov r12, rdx
    r12 = v4705;

    // 0x180d68e11: imul r12, r13
    r12 = v4775;

    // 0x180d68e18: mov rdi, r10
    rdi = v4651;

    // 0x180d68e33: mov r9, rdx
    r9 = v4849;

    // 0x180d68e40: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2944;

    // 0x180d68e47: mov r8, r10
    r8 = v4861;

    // 0x180d68e4a: xor r8, rdi
    r8 = t74;

    // 0x180d68e4d: imul r8, rdi
    r8 = t75;

    // 0x180d68e51: mov rcx, r8
    rcx = v4872;

    // 0x180d68e54: shr rcx, 0x3c
    rcx = t76;

    // 0x180d68e58: mov rsi, r8
    rsi = v4872;

    // 0x180d68e5b: shr rsi, 0x20
    rsi = t77;

    // 0x180d68e5f: shr rsi, cl
    rsi = t78;

    // 0x180d68e62: imul r9, r13
    r9 = v4857;

    // 0x180d68e6d: xor rsi, r8
    rsi = t79;

    // 0x180d68e70: imul rsi, rdi
    rsi = t80;

    // 0x180d68e7e: mov r8, r10
    r8 = v4861;

    // 0x180d68e81: xor r8, rdi
    r8 = t81;

    // 0x180d68e84: imul r8, rdi
    r8 = t82;

    // 0x180d68e88: mov rcx, r8
    rcx = v4938;

    // 0x180d68e8b: shr rcx, 0x3c
    rcx = t83;

    // 0x180d68e8f: mov r9, r8
    r9 = v4938;

    // 0x180d68e92: shr r9, 0x20
    r9 = t84;

    // 0x180d68e96: shr r9, cl
    r9 = t85;

    // 0x180d68e99: xor r9, r8
    r9 = t86;

    // 0x180d68e9c: imul r9, rdi
    r9 = t87;

    // 0x180d68ea0: xor r9, rsi
    r9 = t88;

    // 0x180d68ead: xor rdi, r9
    rdi = t89;

    // 0x180d68eba: mov r9, r10
    r9 = v4861;

    // 0x180d68ebd: xor r9, r8
    r9 = t90;

    // 0x180d68ec0: imul r9, r8
    r9 = t91;

    // 0x180d68ec4: mov rcx, r9
    rcx = v5005;

    // 0x180d68ec7: shr rcx, 0x3c
    rcx = t92;

    // 0x180d68ecb: mov r13, r9
    r13 = v5005;

    // 0x180d68ece: shr r13, 0x20
    r13 = t93;

    // 0x180d68ed2: shr r13, cl
    r13 = t94;

    // 0x180d68ed5: xor r13, r9
    r13 = t95;

    // 0x180d68ed8: imul r13, r8
    r13 = t96;

    // 0x180d68edc: xor r13, rsi
    r13 = t97;

    // 0x180d68ee9: xor rcx, r13
    rcx = t98;

    // 0x180d68eef: or rcx, rdi
    rcx = t99;

    // 0x180d68ef2: sete r8b
    r8 = t100;

    // 0x180d68f00: mov r9, r10
    r9 = v4861;

    // 0x180d68f03: xor r9, rdi
    r9 = t101;

    // 0x180d68f06: imul r9, rdi
    r9 = t102;

    // 0x180d68f0a: mov rcx, r9
    rcx = v5088;

    // 0x180d68f0d: shr rcx, 0x3c
    rcx = t103;

    // 0x180d68f11: mov r13, r9
    r13 = v5088;

    // 0x180d68f14: shr r13, 0x20
    r13 = t104;

    // 0x180d68f18: shr r13, cl
    r13 = t105;

    // 0x180d68f1b: mov rax, qword ptr [rbp - 0x10]
    rax = v4605;

    // 0x180d68f26: xor r13, r9
    r13 = t106;

    // 0x180d68f29: imul r13, rdi
    r13 = t107;

    // 0x180d68f2d: xor r13, rsi
    r13 = t108;

    // 0x180d68f46: sete al
    rax = t109;

    // 0x180d68f49: and eax, r8d
    rax = t110;

    // 0x180d68f4c: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2805;

    // 0x180d68f53: sub rdi, qword ptr [rbp - 0x68]
    rdi = t111;

    // 0x180d68f5c: add rdi, rcx
    rdi = t112;

    // 0x180d68f63: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4176;

    // 0x180d68f6a: mov rcx, rdx
    rcx = v5211;

    // 0x180d68f6d: or rcx, rax
    rcx = t113;

    // 0x180d68f77: mov r11, rax
    r11 = v5173;

    // 0x180d68f7e: imul rcx, rdi
    rcx = t114;

    // 0x180d68f86: mov rax, qword ptr [rbp - 0x18]
    rax = v3337;

    // 0x180d68f8a: sub rax, rcx
    rax = t115;

    // 0x180d68f8d: add rax, qword ptr [r12 + rbx]
    rax = t116;

    // 0x180d68f9f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2959;

    // 0x180d68fa6: xor rdi, rax
    rdi = t117;

    // 0x180d68fa9: imul rdi, rax
    rdi = t118;

    // 0x180d68fad: mov rcx, rdi
    rcx = v5301;

    // 0x180d68fb0: shr rcx, 0x3c
    rcx = t119;

    // 0x180d68fb4: mov r8, rdi
    r8 = v5301;

    // 0x180d68fb7: shr r8, 0x20
    r8 = t120;

    // 0x180d68fbb: shr r8, cl
    r8 = t121;

    // 0x180d68fbe: xor r8, rdi
    r8 = t122;

    // 0x180d68fc1: imul r8, rax
    r8 = t123;

    // 0x180d68fc5: xor r8, qword ptr [rbp - 0x48]
    r8 = t124;

    // 0x180d68fc9: mov r9, r8
    r9 = v5341;

    // 0x180d68fdd: xor r10, rax
    r10 = t125;

    // 0x180d68fe0: imul r10, rax
    r10 = t126;

    // 0x180d68fe4: mov rcx, r10
    rcx = v5370;

    // 0x180d68fe7: shr rcx, 0x3c
    rcx = t127;

    // 0x180d68feb: mov r8, r10
    r8 = v5370;

    // 0x180d68fee: shr r8, 0x20
    r8 = t128;

    // 0x180d68ff2: shr r8, cl
    r8 = t129;

    // 0x180d68ff5: xor r8, r10
    r8 = t130;

    // 0x180d68ff8: imul r8, rax
    r8 = t131;

    // 0x180d68ffc: xor r8, rsi
    r8 = t132;

    // 0x180d69009: add rax, r9
    rax = t133;

    // 0x180d6900c: imul rax, rdx
    rax = t134;

    // 0x180d69010: sub r8, rax
    r8 = t135;

    // 0x180d6901d: add rbx, r8
    rbx = t136;

    // 0x180d6902a: mov r8, r14
    r8 = v5166;

    // 0x180d69034: mov rcx, r8
    rcx = v5460;

    // 0x180d6903b: mov rsi, r8
    rsi = v5460;

    // 0x180d69045: imul rbx, r11
    rbx = t137;

    // 0x180d69049: add rbx, rax
    rbx = t138;

    // 0x180d6905d: mov r8, r14
    r8 = v5166;

    // 0x180d69067: mov rcx, r8
    rcx = v5523;

    // 0x180d6906e: mov rax, r8
    rax = v5523;

    // 0x180d6907f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3367;

    // 0x180d69083: mov r15, qword ptr [rbp - 0x28]
    r15 = v3280;

    // 0x180d69098: sub rdx, rbx
    rdx = t139;

    // 0x180d6909b: imul rdx, rcx
    rdx = v5587;

    // 0x180d6909f: mov r9, rdx
    r9 = v5595;

    // 0x180d690c9: mov rdi, r14
    rdi = v5166;

    // 0x180d690d3: mov rcx, rdi
    rcx = v5660;

    // 0x180d690da: mov r8, rdi
    r8 = v5660;

    // 0x180d690fb: sete r10b
    r10 = t140;

    // 0x180d6910d: mov r8, r14
    r8 = v5166;

    // 0x180d69117: mov rdi, r14
    rdi = v5166;

    // 0x180d69121: mov rcx, rdi
    rcx = v5747;

    // 0x180d69128: mov r14, rdi
    r14 = v5747;

    // 0x180d69162: mov r14, r8
    r14 = v5725;

    // 0x180d6916c: mov rcx, r14
    rcx = v5840;

    // 0x180d69173: mov rdx, r14
    rdx = v5840;

    // 0x180d6918e: lea rcx, [rbx + r9]
    rcx = t141;

    // 0x180d69192: mov rax, rdx
    rax = v5880;

    // 0x180d69195: sub rax, rcx
    rax = t142;

    // 0x180d691a6: add r14, rax
    r14 = t143;

    // 0x180d691b8: add rcx, r14
    rcx = v5898;

    // 0x180d691c5: sub r9, rcx
    r9 = t144;

    // 0x180d691d2: mov r8, qword ptr [rbp - 0x90]
    r8 = v3039;

    // 0x180d691d9: mov rsi, r8
    rsi = v5975;

    // 0x180d691dc: xor rsi, r12
    rsi = v5973;

    // 0x180d691e3: mov rcx, rsi
    rcx = v5986;

    // 0x180d691ea: mov rdi, rsi
    rdi = v5986;

    // 0x180d69201: mov r13, r8
    r13 = v5975;

    // 0x180d69204: xor r13, r15
    r13 = v6022;

    // 0x180d6920b: mov rcx, r13
    rcx = v6033;

    // 0x180d69212: mov rsi, r13
    rsi = v6033;

    // 0x180d69227: mov rax, qword ptr [rbp - 0x58]
    rax = v3367;

    // 0x180d6922d: mov rax, qword ptr [rbp - 0x38]
    rax = v3536;

    // 0x180d69236: imul r9, rcx
    r9 = v5965;

    // 0x180d6923a: mov r10, rcx
    r10 = v6090;

    // 0x180d69267: mov r15, r8
    r15 = v5975;

    // 0x180d6926a: xor r15, rdi
    r15 = v6146;

    // 0x180d69271: mov rcx, r15
    rcx = v6157;

    // 0x180d69278: mov r12, r15
    r12 = v6157;

    // 0x180d692ab: mov r15, r8
    r15 = v5975;

    // 0x180d692ae: xor r15, r12
    r15 = v6220;

    // 0x180d692b5: mov rcx, r15
    rcx = v6231;

    // 0x180d692bc: mov r13, r15
    r13 = v6231;

    // 0x180d692fd: xor r8, r15
    r8 = v6322;

    // 0x180d69304: mov rcx, r8
    rcx = v6331;

    // 0x180d6930b: mov r13, r8
    r13 = v6331;

    // 0x180d6931f: sub r13, rbx
    r13 = t145;

    // 0x180d69322: sub r13, qword ptr [rbp - 0x60]
    r13 = t146;

    // 0x180d69326: sub r13, r9
    r13 = t147;

    // 0x180d69329: sub r13, r14
    r13 = v6394;

    // 0x180d69336: add rax, r13
    rax = t148;

    // 0x180d69339: mov r8, qword ptr [rbp - 0x10]
    r8 = v5898;

    // 0x180d6933d: add r8, qword ptr [rbp - 0x100]
    r8 = t149;

    // 0x180d69344: add r8, r14
    r8 = v6422;

    // 0x180d69347: add r8, r9
    r8 = t150;

    // 0x180d69354: mov rdx, rcx
    rdx = v6448;

    // 0x180d69368: add r8, rcx
    r8 = t151;

    // 0x180d6936b: add r8, rax
    r8 = v6474;

    // 0x180d69377: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5271;

    // 0x180d6937b: add rcx, rax
    rcx = t152;

    // 0x180d6937e: mov rax, qword ptr [rbp - 0x48]
    rax = v5933;

    // 0x180d69382: or rax, qword ptr [rbp - 0x20]
    rax = v5567;

    // 0x180d6938a: imul rcx, rax
    rcx = v6505;

    // 0x180d6938e: mov rax, qword ptr [rbp - 0x78]
    rax = v5192;

    // 0x180d69392: mov r8, qword ptr [rbp - 0x70]
    r8 = v5246;

    // 0x180d69396: sub rax, r8
    rax = t153;

    // 0x180d69399: sub rax, rcx
    rax = t154;

    // 0x180d6939c: mov rsi, rcx
    rsi = v6533;

    // 0x180d6939f: mov rcx, rax
    rcx = v6549;

    // 0x180d693a2: mov rax, qword ptr [rbp - 0x68]
    rax = v2831;

    // 0x180d693a6: add r8, rax
    r8 = t155;

    // 0x180d693a9: add r8, -0x88
    r8 = t156;

    // 0x180d693b0: add r8, rsi
    r8 = t157;

    // 0x180d693b3: mov rax, rdx
    rax = v6459;

    // 0x180d693b6: or rax, r10
    rax = v6096;

    // 0x180d693bd: imul rcx, rax
    rcx = v6559;

    // 0x180d693c1: add r8, rcx
    r8 = t158;

    // 0x180d693d2: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2909;

    // 0x180d693d9: mov rcx, r8
    rcx = v6632;

    // 0x180d693ea: mov rax, r8
    rax = v6632;

    // 0x180d693f7: add rdx, rcx
    rdx = v6636;

    // 0x180d693fa: mov r12, qword ptr [rbp - 0x98]
    r12 = v2818;

    // 0x180d69405: add r9, rdx
    r9 = v6660;

    // 0x180d69408: mov al, byte ptr [rbp - 1]
    rax = t159;

    // 0x180d6940b: or al, byte ptr [rbp - 2]
    rax = t160;

    // 0x180d6940e: or al, byte ptr [rbp - 3]
    rax = t161;

    // 0x180d69411: movzx ecx, al
    rcx = t162;

    // 0x180d69414: or rcx, qword ptr [rbp - 0x50]
    rcx = t163;

    // 0x180d6941c: mov rax, rcx
    rax = v6702;

    // 0x180d69422: mov r14, rax
    r14 = v6722;

    // 0x180d69425: mov rbx, rdx
    rbx = v6723;

    // 0x180d6942c: or rbx, rcx
    rbx = v6731;

    // 0x180d69439: mov r15, rax
    r15 = v6722;

    // 0x180d6944d: mov r10, rax
    r10 = v6752;

    // 0x180d69450: mov rcx, rdx
    rcx = v6753;

    // 0x180d69453: add rcx, r15
    rcx = v6746;

    // 0x180d69456: mov rax, rbx
    rax = v6735;

    // 0x180d6945d: add rcx, rax
    rcx = v6771;

    // 0x180d69460: add r10, qword ptr [rbp - 0x108]
    r10 = v6644;

    // 0x180d69476: mov r15, qword ptr [rbp - 0x30]
    r15 = v5636;

    // 0x180d6948b: mov rax, r8
    rax = v6632;

    // 0x180d6949f: mov r11, rax
    r11 = v6845;

    // 0x180d694a2: add rdx, r9
    rdx = v6839;

    // 0x180d694a9: add r8, rdx
    r8 = v6852;

    // 0x180d694be: mov rax, r14
    rax = v6727;

    // 0x180d694c4: mov r9, rax
    r9 = v6884;

    // 0x180d694c7: mov r14, rdx
    r14 = v6885;

    // 0x180d694ca: add r14, rdi
    r14 = v6878;

    // 0x180d694cd: add r14, rbx
    r14 = v6874;

    // 0x180d694d0: or r15, qword ptr [rbp - 0x20]
    r15 = v5567;

    // 0x180d694d8: add r11, rax
    r11 = v6884;

    // 0x180d694e6: add r10, r11
    r10 = v6947;

    // 0x180d694f5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3536;

    // 0x180d694fe: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6133;

    // 0x180d69506: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3367;

    // 0x180d6950e: mov rax, qword ptr [rbp - 0xd0]
    rax = v2909;

    // 0x180d69526: mov rbx, rax
    rbx = v7022;

    // 0x180d69529: add rdx, r13
    rdx = v7016;

    // 0x180d69530: add r12, rdx
    r12 = v7029;

    // 0x180d69533: add rbx, r9
    rbx = v6889;

    // 0x180d69539: sub rbx, r11
    rbx = v7049;

    // 0x180d6953c: sbb r12, r8
    r12 = v7057;

    // 0x180d6954b: add rbx, r10
    rbx = v6951;

    // 0x180d69572: xor rdx, qword ptr [rbp - 0xf8]
    rdx = t164;

    // 0x180d69579: mov rax, qword ptr [rbp - 0xb0]
    rax = v2944;

    // 0x180d69580: sub rdx, rax
    rdx = t165;

    // 0x180d69583: mov r10, qword ptr [rbp - 0x18]
    r10 = v6589;

    // 0x180d69587: imul rdx, r10
    rdx = v7155;

    // 0x180d6958b: add rdx, rax
    rdx = t166;

    // 0x180d69598: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2959;

    // 0x180d6959f: mov r8, r12
    r8 = v7179;

    // 0x180d695a2: xor r8, rsi
    r8 = t167;

    // 0x180d695a5: imul r8, rsi
    r8 = t168;

    // 0x180d695a9: mov rcx, r8
    rcx = v7190;

    // 0x180d695ac: shr rcx, 0x3c
    rcx = t169;

    // 0x180d695b0: mov rdi, r8
    rdi = v7190;

    // 0x180d695b3: shr rdi, 0x20
    rdi = t170;

    // 0x180d695b7: shr rdi, cl
    rdi = t171;

    // 0x180d695ba: xor rdi, r8
    rdi = t172;

    // 0x180d695c7: mov r9, r12
    r9 = v7179;

    // 0x180d695ca: xor r9, r8
    r9 = t173;

    // 0x180d695cd: imul r9, r8
    r9 = t174;

    // 0x180d695d1: mov rcx, r9
    rcx = v7237;

    // 0x180d695d4: shr rcx, 0x3c
    rcx = t175;

    // 0x180d695d8: mov rax, r9
    rax = v7237;

    // 0x180d695db: shr rax, 0x20
    rax = t176;

    // 0x180d695df: shr rax, cl
    rax = t177;

    // 0x180d695e2: imul rdi, rsi
    rdi = t178;

    // 0x180d695e6: xor rax, r9
    rax = t179;

    // 0x180d695e9: imul rax, r8
    rax = t180;

    // 0x180d695ed: xor rax, rdi
    rax = t181;

    // 0x180d695fe: xor rsi, rax
    rsi = t182;

    // 0x180d6960b: add rcx, rsi
    rcx = t183;

    // 0x180d6960e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3039;

    // 0x180d69615: sub rdi, r12
    rdi = t184;

    // 0x180d69618: imul rdi, r10
    rdi = v7320;

    // 0x180d6961c: add rdi, r12
    rdi = t185;

    // 0x180d6961f: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2987;

    // 0x180d69626: mov rax, qword ptr [rbp - 0xe0]
    rax = v2961;

    // 0x180d6962d: sub r8, rax
    r8 = t186;

    // 0x180d69630: imul r8, r10
    r8 = v7344;

    // 0x180d69634: add r8, rax
    r8 = t187;

    // 0x180d6963d: mov r11, qword ptr [rbp - 0x68]
    r11 = v2831;

    // 0x180d69647: lea esi, [rcx + r11]
    rsi = t188;

    // 0x180d6964b: and esi, r10d
    rsi = t189;

    // 0x180d6964e: mov rax, r11
    rax = v7366;

    // 0x180d6965b: mov r14, rcx
    r14 = v7310;

    // 0x180d6965e: shr r14, 0x1c
    r14 = t190;

    // 0x180d69668: seta r9b
    r9 = t191;

    // 0x180d6966c: add r14d, r9d
    r14 = t192;

    // 0x180d6966f: add eax, r14d
    rax = t193;

    // 0x180d69672: and r10d, eax
    r10 = t194;

    // 0x180d69675: shl rax, 0x1c
    rax = t195;

    // 0x180d69679: or rsi, rax
    rsi = t196;

    // 0x180d6967c: mov rax, r11
    rax = v7366;

    // 0x180d69683: shr rcx, 0x38
    rcx = t197;

    // 0x180d69687: add cl, al
    rcx = v7481;

    // 0x180d6968c: mov rax, qword ptr [rbp - 0x40]
    rax = v4831;

    // 0x180d69690: mov r10, qword ptr [rbp - 0x120]
    r10 = v4901;

    // 0x180d6969f: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2673;

    // 0x180d696a6: mov rax, qword ptr [rbp - 0x10]
    rax = v6482;

    // 0x180d696ad: mov rax, qword ptr [rbp - 0x70]
    rax = v6611;

    // 0x180d696b9: mov rax, qword ptr [rbp - 0x98]
    rax = v7108;

    // 0x180d696d3: seta al
    rax = t198;

    // 0x180d696dd: sete dl
    rdx = t199;

    // 0x180d696e0: and r9b, dl
    r9 = t200;

    // 0x180d696e3: or r9b, al
    r9 = t201;

    // 0x180d696e6: add r9b, cl
    r9 = t202;

    // 0x180d696f3: and rcx, rsi
    rcx = t203;

    // 0x180d696f6: movzx eax, r9b
    rax = t204;

    // 0x180d696fa: shl rax, 0x38
    rax = t205;

    // 0x180d696fe: or rcx, rax
    rcx = t206;

    // 0x180d6970b: imul rax, rcx
    rax = t207;

    // 0x180d69719: imul rdx, rcx
    rdx = t208;

    // 0x180d6971d: add r11, rdx
    r11 = t209;

    // 0x180d69720: add rdx, qword ptr [rbp - 0xb8]
    rdx = t210;

    // 0x180d69727: mov cl, byte ptr [rbp - 1]
    rcx = t211;

    // 0x180d6972a: or cl, byte ptr [rbp - 3]
    rcx = t212;

    // 0x180d6972d: or cl, byte ptr [rbp - 2]
    rcx = t213;

    // 0x180d69730: movzx ecx, cl
    rcx = t214;

    // 0x180d69733: or rcx, qword ptr [rbp - 0x50]
    rcx = t215;

    // 0x180d69737: imul rcx, r11
    rcx = t216;

    // 0x180d6973b: add rax, rcx
    rax = t217;

    // 0x180d6973e: sub rdx, rcx
    rdx = t218;

    // 0x180d69741: sub r11, rcx
    r11 = t219;

    // 0x180d69744: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6515;

    // 0x180d69748: imul rdx, rsi
    rdx = v7733;

    // 0x180d6974c: add rax, rdx
    rax = t220;

    // 0x180d6974f: sub r11, rdx
    r11 = t221;

    // 0x180d69752: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6589;

    // 0x180d69756: imul r11, rdx
    r11 = v7763;

    // 0x180d6975a: add r11, rax
    r11 = t222;

    // 0x180d69764: mov rax, qword ptr [rbp - 0xf0]
    rax = v2805;

    // 0x180d6976b: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2974;

    // 0x180d69772: sub rax, rcx
    rax = t223;

    // 0x180d69775: imul rax, rdx
    rax = v7800;

    // 0x180d69779: add rax, rcx
    rax = t224;

    // 0x180d69783: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2987;

    // 0x180d6978a: sub rcx, r12
    rcx = t225;

    // 0x180d6978d: mov r11, qword ptr [rbp - 0x88]
    r11 = v6090;

    // 0x180d69798: mov rax, qword ptr [rbp - 0x128]
    rax = v5215;

    // 0x180d6979f: or r11, rax
    r11 = t226;

    // 0x180d697a2: imul rax, rcx
    rax = t227;

    // 0x180d697a6: add r12, rax
    r12 = t228;

    // 0x180d697a9: sub rcx, rax
    rcx = t229;

    // 0x180d697ac: mov rax, rcx
    rax = v7871;

    // 0x180d697af: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5166;

    // 0x180d697b6: sub rcx, r12
    rcx = t230;

    // 0x180d697b9: imul rcx, rsi
    rcx = v7883;

    // 0x180d697bd: add r12, rcx
    r12 = t231;

    // 0x180d697c0: sub rax, rcx
    rax = t232;

    // 0x180d697c3: imul rax, rdx
    rax = v7903;

    // 0x180d697c7: add rax, r12
    rax = t233;

    // 0x180d697d1: mov rdx, r11
    rdx = v7852;

    // 0x180d697d4: or rdx, qword ptr [rbp - 0x110]
    rdx = v7934;

    // 0x180d697db: mov rax, qword ptr [rbp - 0xf8]
    rax = v3000;

    // 0x180d697e2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2961;

    // 0x180d697e9: sub rax, rcx
    rax = t234;

    // 0x180d697ec: or rdx, qword ptr [rbp - 0x48]
    rdx = v7936;

    // 0x180d697f0: imul rdx, rax
    rdx = t235;

    // 0x180d697f4: add rdx, rcx
    rdx = t236;

    // 0x180d69808: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3026;

    // 0x180d6980f: mov rcx, rbx
    rcx = v7987;

    // 0x180d69820: mov rax, rbx
    rax = v7987;

    // 0x180d69826: mov r8, rax
    r8 = v7999;

    // 0x180d69829: add rdx, rcx
    rdx = v7991;

    // 0x180d6982c: mov r14, qword ptr [rbp - 0x180]
    r14 = v3013;

    // 0x180d69837: add r15, rdx
    r15 = v8006;

    // 0x180d6983a: mov r12, qword ptr [rbp - 0x78]
    r12 = v6702;

    // 0x180d6983e: mov rsi, r12
    rsi = v8028;

    // 0x180d6984f: mov rax, r12
    rax = v8032;

    // 0x180d69855: mov rcx, rax
    rcx = v8040;

    // 0x180d69862: mov rax, r12
    rax = v8032;

    // 0x180d69869: add rdx, rax
    rdx = v8051;

    // 0x180d69870: mov rdi, rsi
    rdi = v8063;

    // 0x180d69877: add rdi, rdx
    rdi = v8055;

    // 0x180d6987a: add rcx, r8
    rcx = v8004;

    // 0x180d6988a: mov rax, rbx
    rax = v7987;

    // 0x180d69890: mov r8, rax
    r8 = v8101;

    // 0x180d698a1: add rdx, rax
    rdx = v8110;

    // 0x180d698a8: add r15, rdx
    r15 = v8114;

    // 0x180d698b9: mov rax, r12
    rax = v8032;

    // 0x180d698bf: mov r12, rax
    r12 = v8142;

    // 0x180d698c2: add rdx, r9
    rdx = v8134;

    // 0x180d698c9: add rsi, rdx
    rsi = v8149;

    // 0x180d698cc: add r8, rax
    r8 = v8142;

    // 0x180d698d2: mov rax, qword ptr [rbp - 0x28]
    rax = v6909;

    // 0x180d698de: add rcx, r8
    rcx = v8191;

    // 0x180d698e8: mov rax, rbx
    rax = v7987;

    // 0x180d698ee: add rdx, r13
    rdx = v8211;

    // 0x180d698f5: add r14, rdx
    r14 = v8222;

    // 0x180d698f8: add rax, r12
    rax = v8147;

    // 0x180d698fe: sub rax, r8
    rax = v8242;

    // 0x180d69901: sbb r14, r15
    r14 = v8250;

    // 0x180d69904: mov r10, qword ptr [rbp - 0x80]
    r10 = v7007;

    // 0x180d69910: add rax, rcx
    rax = v8195;

    // 0x180d69916: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x180d6991d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7966;

    // 0x180d69946: xor rdx, qword ptr [rbp - 0x38]
    rdx = t237;

    // 0x180d69954: imul rcx, rdx
    rcx = t238;

    // 0x180d69962: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3627;

    // 0x180d6996c: add rax, rcx
    rax = t239;

    // 0x180d6996f: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4176;

    // 0x180d69976: imul rax, r9
    rax = t240;

    // 0x180d6997a: add rdx, rsi
    rdx = t241;

    // 0x180d6997d: sub rdx, rax
    rdx = t242;

    // 0x180d6998a: add rcx, rdx
    rcx = t243;

    // 0x180d699a4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3039;

    // 0x180d699af: add rdx, rsi
    rdx = v8406;

    // 0x180d699b2: add rsi, rdi
    rsi = v8406;

    // 0x180d699b5: sub rdx, rax
    rdx = t244;

    // 0x180d699b8: sub rsi, rax
    rsi = t245;

    // 0x180d699bb: add rax, qword ptr [rbp - 0x170]
    rax = t246;

    // 0x180d699c2: mov r8, qword ptr [rbp - 0x50]
    r8 = v5173;

    // 0x180d699c6: imul rcx, r8
    rcx = t247;

    // 0x180d699ca: sub rdx, rcx
    rdx = t248;

    // 0x180d699cd: sub rsi, rcx
    rsi = t249;

    // 0x180d699d0: add rax, rcx
    rax = t250;

    // 0x180d699d3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6515;

    // 0x180d699d7: imul rdx, rbx
    rdx = v8468;

    // 0x180d699db: sub rsi, rdx
    rsi = t251;

    // 0x180d699de: add rax, rdx
    rax = t252;

    // 0x180d699e1: mov r11, qword ptr [rbp - 0x18]
    r11 = v6589;

    // 0x180d699e5: imul rsi, r11
    rsi = v8498;

    // 0x180d699e9: add rax, rsi
    rax = t253;

    // 0x180d699ec: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3065;

    // 0x180d69a04: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3052;

    // 0x180d69a26: mov eax, dword ptr [rbp - 0xa8]
    rax = t254;

    // 0x180d69a2c: and al, byte ptr [rbp - 6]
    rax = t255;

    // 0x180d69a2f: movzx ecx, al
    rcx = t256;

    // 0x180d69a32: mov rax, qword ptr [rbp - 0x168]
    rax = v3968;

    // 0x180d69a39: and eax, ecx
    rax = t257;

    // 0x180d69a3b: or rax, r8
    rax = t258;

    // 0x180d69a3e: or rax, qword ptr [rbp - 0x20]
    rax = t259;

    // 0x180d69a42: or rax, r10
    rax = t260;

    // 0x180d69a45: or rax, qword ptr [rbp - 0x30]
    rax = v8617;

    // 0x180d69a49: imul rsi, rax
    rsi = t261;

    // 0x180d69a4d: mul rdx
    rax = t262;
    rdx = t263;

    // 0x180d69a50: add rdx, rsi
    rdx = t264;

    // 0x180d69a53: add rax, qword ptr [rbp - 0x148]
    rax = t265;

    // 0x180d69a5a: adc rdx, qword ptr [rbp - 0x150]
    rdx = t266;

    // 0x180d69a71: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2792;

    // 0x180d69a78: mov rax, qword ptr [rbp - 0x138]
    rax = v5341;

    // 0x180d69a7f: add rax, rdx
    rax = t267;

    // 0x180d69a82: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7508;

    // 0x180d69a86: sub rcx, rax
    rcx = t268;

    // 0x180d69a89: mov rsi, rax
    rsi = v8690;

    // 0x180d69a96: add rax, rcx
    rax = t269;

    // 0x180d69aa3: add rcx, rsi
    rcx = t270;

    // 0x180d69aa6: imul rax, rbx
    rax = v8712;

    // 0x180d69aaa: add rcx, rax
    rcx = t271;

    // 0x180d69aee: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2957;

    // 0x180d69b05: add rcx, rax
    rcx = v8809;

    // 0x180d69b20: mov rcx, r9
    rcx = v8372;

    // 0x180d69b23: imul rax, r9
    rax = t272;

    // 0x180d69b27: mov r9, rax
    r9 = v8848;

    // 0x180d69b34: imul rax, rcx
    rax = t273;

    // 0x180d69b42: lea rdx, [rax + rcx]
    rdx = t274;

    // 0x180d69b46: imul rdx, r8
    rdx = t275;

    // 0x180d69b4a: sub rax, rdx
    rax = t276;

    // 0x180d69b57: add rsi, rax
    rsi = t277;

    // 0x180d69b5a: imul rsi, rbx
    rsi = v8878;

    // 0x180d69b5e: sub rax, rsi
    rax = t278;

    // 0x180d69b61: add rax, rcx
    rax = t279;

    // 0x180d69b64: imul rax, r11
    rax = v8898;

    // 0x180d69b68: mov rcx, r9
    rcx = v8852;

    // 0x180d69b6b: add rcx, rdi
    rcx = t280;

    // 0x180d69b6e: add rcx, rdx
    rcx = t281;

    // 0x180d69b71: add rcx, rsi
    rcx = t282;

    // 0x180d69b74: add rcx, rax
    rcx = t283;

    // 0x180d69b81: add rax, rcx
    rax = t284;

    // 0x180d69b84: add rax, qword ptr [rbp - 0x10]
    rax = t285;

    // 0x180d69b8f: pop rbp
    rbp = v2057;

    // 0x1803b0ee0: mov rsp, r12
    rsp = v8300;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7536;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7169;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7332;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7356;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7812;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7915;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8302;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8520;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t286;

    // 0x1800490b2: mov r11, rcx
    r11 = v9002;

    // 0x1800490bf: mov r10, r8
    r10 = v8994;

    // 0x1800490c2: imul r10, rax
    r10 = t287;

    // 0x1800490c6: mov rdx, r10
    rdx = v9188;

    // 0x1800490c9: shr rdx, 0x20
    rdx = t288;

    // 0x1800490cd: mov rcx, r10
    rcx = v9188;

    // 0x1800490d0: shr rcx, 0x3c
    rcx = t289;

    // 0x1800490d4: shr rdx, cl
    rdx = t290;

    // 0x1800490d7: xor rdx, r10
    rdx = t291;

    // 0x1800490da: imul rdx, rax
    rdx = t292;

    // 0x1800490de: mov r13, r8
    r13 = v8994;

    // 0x1800490e1: xor rdx, r8
    rdx = t293;

    // 0x1800490ee: imul rax, rdx
    rax = t294;

    // 0x1800490fc: xor rcx, rax
    rcx = t295;

    // 0x1800490ff: mov r8, r11
    r8 = v9182;

    // 0x180049107: shl r8, cl
    r8 = t296;

    // 0x18004910e: add r8, rax
    r8 = v9265;

    // 0x180049280: mov rax, qword ptr [rsp + 0x20]
    rax = v9016;

    // 0x18004928c: pop rbx
    rbx = v9022;

    // 0x18004928d: pop rbp
    rbp = v9044;

    // 0x18004928e: pop rdi
    rdi = v8988;

    // 0x18004928f: pop rsi
    rsi = v9030;

    // 0x180049290: pop r12
    r12 = v9024;

    // 0x180049292: pop r13
    r13 = v9034;

    // 0x180049294: pop r14
    r14 = v9014;

    // 0x180049296: pop r15
    r15 = v9010;

    // 0x180390143: pop rax
    rax = v9323;

    // 0x18039025e: pop rbx
    rbx = v9333;

    // 0x18039025f: pop rax
    rax = v9422;

    // 0x1803901b4: pop rax
    rax = v9549;

    // 0x180a7d54a: mov rax, qword ptr [r12]
    rax = v9976;

    // 0x181029b58: mov rbp, rsp
    rbp = v10082;

    // 0x181029b5b: sub rsp, 0x660
    rsp = 0x7fff001fe7d0;

    // 0x181029b62: mov rax, qword ptr [r12]
    rax = v10009;

    // 0x181029b6d: mov rsi, qword ptr [r12 + 8]
    rsi = v9339;

    // 0x181029b91: mov rax, qword ptr [r12 + 0x38]
    rax = v9274;

    // 0x181029b9d: mov r15, qword ptr [r12 + 0x50]
    r15 = v9533;

    // 0x181029ba2: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v10043;

    // 0x181029bd2: mov rdx, r15
    rdx = v10169;

    // 0x181029be2: mov r11, rdx
    r11 = v10216;

    // 0x181029bf9: mov rax, qword ptr [r12 + 0x80]
    rax = v9230;

    // 0x181029c0c: mov rax, qword ptr [r12 + 0xc0]
    rax = v9697;

    // 0x181029c1b: mov r8, qword ptr [r12 + 0x120]
    r8 = v9342;

    // 0x181029c48: mov rax, qword ptr [r12 + 0x170]
    rax = v9710;

    // 0x181029c57: mov rax, qword ptr [r12 + 0x188]
    rax = v8656;

    // 0x181029c66: mov rax, qword ptr [r12 + 0x180]
    rax = v8648;

    // 0x181029c75: mov rax, qword ptr [r12 + 0x198]
    rax = v10028;

    // 0x181029c8b: mov r14, qword ptr [r12 + 0x78]
    r14 = v9245;

    // 0x181029c96: mov rax, rsi
    rax = v10117;

    // 0x181029c99: sub rax, r9
    rax = t297;

    // 0x181029c9c: mov rcx, r10
    rcx = v10190;

    // 0x181029cb3: mov rsi, rdi
    rsi = v10171;

    // 0x181029cc6: add rax, rdx
    rax = t298;

    // 0x181029cdf: mov rax, r8
    rax = v10285;

    // 0x181029ce2: sub rax, r9
    rax = t299;

    // 0x181029ce5: mov rcx, r10
    rcx = v10190;

    // 0x181029cf2: add rax, rdx
    rax = t300;

    // 0x181029d3a: mov rdx, r8
    rdx = v10563;

    // 0x181029d49: mov rcx, r8
    rcx = v10563;

    // 0x181029d6d: mov rdx, r8
    rdx = v10563;

    // 0x181029d87: mov rdx, r8
    rdx = v10563;

    // 0x181029d99: or rcx, rdx
    rcx = v10707;

    // 0x181029db6: or rcx, rdx
    rcx = v10723;

    // 0x181029db9: mov rdx, r12
    rdx = v10561;

    // 0x181029dc7: mov rbx, rdx
    rbx = v10748;

    // 0x181029dce: or rbx, rcx
    rbx = v10739;

    // 0x181029dd1: mov rdx, r8
    rdx = v10563;

    // 0x181029dd4: mov r11, r8
    r11 = v10563;

    // 0x181029ddb: mov rcx, rdx
    rcx = v10786;

    // 0x181029dde: mov r10, rdx
    r10 = v10786;

    // 0x181029df9: or rbx, rcx
    rbx = v10808;

    // 0x181029e2f: mov r8, rbx
    r8 = v10824;

    // 0x181029e32: mov rax, rbx
    rax = v10824;

    // 0x181029e35: xor r8, rdi
    r8 = v10891;

    // 0x181029e3c: mov rcx, r8
    rcx = v10904;

    // 0x181029e43: mov rbx, r8
    rbx = v10904;

    // 0x181029e6f: mov rdi, rax
    rdi = v10895;

    // 0x181029e72: xor rdi, rdx
    rdi = v10965;

    // 0x181029e79: mov rcx, rdi
    rcx = v10976;

    // 0x181029e80: mov r8, rdi
    r8 = v10976;

    // 0x181029ec0: add r14, rcx
    r14 = t301;

    // 0x181029eca: mov rcx, r11
    rcx = v10784;

    // 0x181029ee4: mov r10, rbx
    r10 = v10961;

    // 0x181029f0a: mov rdi, rax
    rdi = v10895;

    // 0x181029f0d: mov r14, rax
    r14 = v10895;

    // 0x181029f17: xor rdi, rdx
    rdi = v11149;

    // 0x181029f1e: mov rcx, rdi
    rcx = v11173;

    // 0x181029f25: mov r8, rdi
    r8 = v11173;

    // 0x181029f39: mov rax, r10
    rax = v11124;

    // 0x181029f65: mov rdi, r14
    rdi = v11153;

    // 0x181029f68: xor rdi, rdx
    rdi = v11249;

    // 0x181029f6f: mov rcx, rdi
    rcx = v11260;

    // 0x181029f76: mov r8, rdi
    r8 = v11260;

    // 0x181029fa5: mov rdi, r12
    rdi = v10561;

    // 0x181029fba: mov rcx, r11
    rcx = v10784;

    // 0x181029fd2: mov rcx, r12
    rcx = v10561;

    // 0x181029fec: mov rcx, r11
    rcx = v10784;

    // 0x18102a01a: mov rcx, r8
    rcx = v11518;

    // 0x18102a021: or rax, rcx
    rax = v11522;

    // 0x18102a033: mov rcx, r12
    rcx = v10561;

    // 0x18102a07a: or rax, r10
    rax = v11652;

    // 0x18102a088: mov r14, r12
    r14 = v10561;

    // 0x18102a0df: or rax, rcx
    rax = v11818;

    // 0x18102a0ec: mov rcx, r8
    rcx = v11851;

    // 0x18102a100: or rax, rcx
    rax = v11855;

    // 0x18102a156: or rax, r11
    rax = v11989;

    // 0x18102a1bb: or rax, rcx
    rax = v12155;

    // 0x18102a1d5: mov rcx, r8
    rcx = v12206;

    // 0x18102a1e9: or rax, rcx
    rax = v12210;

    // 0x18102a24a: or rax, r11
    rax = v12356;

    // 0x18102a2b2: or rax, rcx
    rax = v12517;

    // 0x18102a2bc: mov r10, rdi
    r10 = v12540;

    // 0x18102a2ca: mov rcx, rdi
    rcx = v12556;

    // 0x18102a2cd: mov r9, rdi
    r9 = v12556;

    // 0x18102a2e1: or rax, rcx
    rax = v12562;

    // 0x18102a2f0: mov r11, rsi
    r11 = v12546;

    // 0x18102a309: mov r14, r10
    r14 = v12544;

    // 0x18102a32a: mov r15, r11
    r15 = v12591;

    // 0x18102a3fc: mov r9, rax
    r9 = v12978;

    // 0x18102a3ff: mov rsi, rax
    rsi = v12978;

    // 0x18102a409: mov rcx, r9
    rcx = v12998;

    // 0x18102a410: mov rax, r9
    rax = v12998;

    // 0x18102a427: mov r10, rsi
    r10 = v12989;

    // 0x18102a431: mov rcx, r10
    rcx = v13045;

    // 0x18102a438: mov r11, r10
    r11 = v13045;

    // 0x18102a47c: mov r9, rsi
    r9 = v12989;

    // 0x18102a486: mov rcx, r9
    rcx = v13146;

    // 0x18102a48d: mov r10, r9
    r10 = v13146;

    // 0x18102a4cf: mov r9, rsi
    r9 = v12989;

    // 0x18102a4d9: mov rcx, r9
    rcx = v13250;

    // 0x18102a4e0: mov r10, r9
    r10 = v13250;

    // 0x18102a518: mov rdx, r13
    rdx = v12648;

    // 0x18102a51f: mov rcx, r8
    rcx = v12608;

    // 0x18102a528: mov rdi, rdx
    rdi = v13356;

    // 0x18102a537: mov r10, r13
    r10 = v12648;

    // 0x18102a53e: mov rdx, r8
    rdx = v12608;

    // 0x18102a55a: mov rcx, r10
    rcx = v13394;

    // 0x18102a565: mov r11, rcx
    r11 = v13464;

    // 0x18102a585: mov r11, r13
    r11 = v12648;

    // 0x18102a58c: mov r14, r8
    r14 = v12608;

    // 0x18102a6d3: mov rcx, r13
    rcx = v12648;

    // 0x18102a6df: mov rax, r8
    rax = v12608;

    // 0x18102a728: mov r9, r13
    r9 = v12648;

    // 0x18102a72f: mov r10, r8
    r10 = v12608;

    // 0x18102a774: mov r9, qword ptr [rbp - 0x328]
    r9 = v12544;

    // 0x18102a77b: mov rax, r9
    rax = v14327;

    // 0x18102a782: mov rsi, qword ptr [rbp - 8]
    rsi = v12591;

    // 0x18102a786: mov r11, rsi
    r11 = v14338;

    // 0x18102a7a6: mov rax, rsi
    rax = v14338;

    // 0x18102a7a9: mov r12, rsi
    r12 = v14338;

    // 0x18102a7b8: mov rax, r8
    rax = v12608;

    // 0x18102a7c7: mov rax, r13
    rax = v12648;

    // 0x18102a7d5: mov rax, r8
    rax = v12608;

    // 0x18102a7dd: mov rsi, r8
    rsi = v12608;

    // 0x18102a7f1: mov rdi, r13
    rdi = v12648;

    // 0x18102a83d: mov r11, r9
    r11 = v14327;

    // 0x18102a844: mov rdi, r8
    rdi = v12608;

    // 0x18102a856: mov r14, r12
    r14 = v14388;

    // 0x18102a85d: mov rdi, r13
    rdi = v12648;

    // 0x18102a8ab: mov r8, r9
    r8 = v14327;

    // 0x18102a8c3: mov rax, r9
    rax = v14849;

    // 0x18102a8ca: or r15, rax
    r15 = v14853;

    // 0x18102a8d4: mov rcx, r8
    rcx = v14819;

    // 0x18102a8e0: mov rdx, r12
    rdx = v14388;

    // 0x18102a930: mov r11, r8
    r11 = v14819;

    // 0x18102a937: mov r14, r12
    r14 = v14388;

    // 0x18102a983: mov rax, r12
    rax = v14388;

    // 0x18102a98a: mov rdi, r8
    rdi = v14819;

    // 0x18102a99a: mov rax, r9
    rax = v15187;

    // 0x18102a9ae: or r15, rax
    r15 = v15200;

    // 0x18102a9b8: mov rcx, r12
    rcx = v14388;

    // 0x18102a9c4: mov rdx, r8
    rdx = v14819;

    // 0x18102aa06: or r15, rdi
    r15 = v15339;

    // 0x18102aa11: mov r10, r12
    r10 = v14388;

    // 0x18102aa18: mov r11, r8
    r11 = v14819;

    // 0x18102aa64: or r15, rax
    r15 = v15502;

    // 0x18102aa67: mov rcx, r12
    rcx = v14388;

    // 0x18102aa6e: mov rax, r8
    rax = v14819;

    // 0x18102aa7a: mov rcx, rsi
    rcx = v15542;

    // 0x18102aa8e: or r15, rcx
    r15 = v15555;

    // 0x18102aa91: mov rcx, r13
    rcx = v12648;

    // 0x18102aa9f: mov r14, qword ptr [rbp - 0x3e0]
    r14 = v12608;

    // 0x18102aaa6: mov rcx, r14
    rcx = v15589;

    // 0x18102aab8: mov r10, r13
    r10 = v12648;

    // 0x18102aabf: mov r11, r12
    r11 = v14388;

    // 0x18102aac6: mov rcx, r14
    rcx = v15589;

    // 0x18102aad4: mov rcx, r8
    rcx = v14819;

    // 0x18102ab15: or r15, rsi
    r15 = v15758;

    // 0x18102ab20: mov rsi, r13
    rsi = v12648;

    // 0x18102ab2e: mov rsi, r12
    rsi = v14388;

    // 0x18102ab35: mov rdi, r14
    rdi = v15589;

    // 0x18102ab43: mov rdi, r8
    rdi = v14819;

    // 0x18102ab91: or r15, rax
    r15 = v15964;

    // 0x18102aba5: mov rax, rcx
    rax = v16004;

    // 0x18102aba8: mov rsi, rcx
    rsi = v16004;

    // 0x18102abc3: or r15, rax
    r15 = v16030;

    // 0x18102ac11: or r15, rsi
    r15 = v16157;

    // 0x18102ac6e: or r15, rax
    r15 = v16323;

    // 0x18102ac7b: mov rdx, r15
    rdx = v16330;

    // 0x18102ac85: mov rcx, rdx
    rcx = v16348;

    // 0x18102ac8c: mov rsi, rdx
    rsi = v16348;

    // 0x18102ac99: mov r9, rsi
    r9 = v16377;

    // 0x18102aca6: mov rsi, r15
    rsi = v16330;

    // 0x18102acb0: mov rcx, rsi
    rcx = v16397;

    // 0x18102acb7: mov rdi, rsi
    rdi = v16397;

    // 0x18102acf3: mov rdx, r15
    rdx = v16330;

    // 0x18102acfd: mov rcx, rdx
    rcx = v16487;

    // 0x18102ad04: mov rsi, rdx
    rsi = v16487;

    // 0x18102ad49: mov rdx, r15
    rdx = v16330;

    // 0x18102ad53: mov rcx, rdx
    rcx = v16593;

    // 0x18102ad5a: mov rsi, rdx
    rsi = v16593;

    // 0x18102ad92: mov rax, r14
    rax = v15589;

    // 0x18102ad9e: mov rsi, r13
    rsi = v12648;

    // 0x18102ada8: mov rdi, rax
    rdi = v16708;

    // 0x18102adb5: mov rax, r14
    rax = v15589;

    // 0x18102adc1: mov rdx, r13
    rdx = v12648;

    // 0x18102ae00: mov rsi, r14
    rsi = v15589;

    // 0x18102ae07: mov r12, r13
    r12 = v12648;

    // 0x18102ae43: mov rax, qword ptr [rbp - 0x60]
    rax = v14415;

    // 0x18102ae47: mov rdx, qword ptr [rbp - 0x80]
    rdx = v14442;

    // 0x18102ae51: mov rdi, rax
    rdi = v17000;

    // 0x18102ae5c: mov rdx, rax
    rdx = v17013;

    // 0x18102ae87: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v14479;

    // 0x18102ae91: mov r9, qword ptr [rbp - 0xd8]
    r9 = v14508;

    // 0x18102aea6: mov r8, rsi
    r8 = v17109;

    // 0x18102af44: mov r12, r14
    r12 = v15589;

    // 0x18102afcc: mov rsi, qword ptr [rbp - 0x168]
    rsi = v15571;

    // 0x18102afd3: mov rax, qword ptr [rbp - 0x160]
    rax = v15593;

    // 0x18102aff4: mov rax, rsi
    rax = v17654;

    // 0x18102affd: mov rdx, rax
    rdx = v17710;

    // 0x18102b018: mov rsi, qword ptr [rbp - 0x180]
    rsi = v15646;

    // 0x18102b024: mov r8, rsi
    r8 = v17760;

    // 0x18102b089: mov r14, qword ptr [rbp - 8]
    r14 = v12591;

    // 0x18102b093: mov rsi, qword ptr [rbp - 0x328]
    rsi = v12544;

    // 0x18102b0a5: mov rax, r8
    rax = v17989;

    // 0x18102b0ac: or rdi, rax
    rdi = v17993;

    // 0x18102b0bc: mov r11, rsi
    r11 = v17970;

    // 0x18102b0fe: or rdi, r8
    rdi = v18127;

    // 0x18102b158: or rdi, rax
    rdi = v18293;

    // 0x18102b15b: mov rax, r11
    rax = v18033;

    // 0x18102b162: mov rcx, r14
    rcx = v17959;

    // 0x18102b170: mov rax, rsi
    rax = v18335;

    // 0x18102b173: mov r8, rsi
    r8 = v18335;

    // 0x18102b187: or rdi, rax
    rdi = v18350;

    // 0x18102b18f: mov rsi, r11
    rsi = v18033;

    // 0x18102b19b: mov rax, r14
    rax = v17959;

    // 0x18102b1e0: or rdi, r9
    rdi = v18445;

    // 0x18102b1e9: mov r9, r11
    r9 = v18033;

    // 0x18102b1f0: mov r10, r14
    r10 = v17959;

    // 0x18102b23c: or rdi, rax
    rdi = v18614;

    // 0x18102b23f: mov rcx, r12
    rcx = v17389;

    // 0x18102b249: mov rax, rdx
    rax = v18666;

    // 0x18102b264: or rdi, rax
    rdi = v18690;

    // 0x18102b2aa: or rdi, rsi
    rdi = v18751;

    // 0x18102b2fe: or rdi, rax
    rdi = v18925;

    // 0x18102b314: mov rax, rcx
    rax = v18995;

    // 0x18102b317: mov r8, rcx
    r8 = v18995;

    // 0x18102b3e9: mov rdx, rdi
    rdx = v19307;

    // 0x18102b3f3: mov rcx, rdx
    rcx = v19325;

    // 0x18102b3fa: mov rsi, rdx
    rsi = v19325;

    // 0x18102b407: mov r9, rsi
    r9 = v19354;

    // 0x18102b414: mov rsi, rdi
    rsi = v19307;

    // 0x18102b41e: mov rcx, rsi
    rcx = v19374;

    // 0x18102b425: mov r8, rsi
    r8 = v19374;

    // 0x18102b461: mov rax, rdi
    rax = v19307;

    // 0x18102b46b: mov rcx, rax
    rcx = v19464;

    // 0x18102b472: mov rdx, rax
    rdx = v19464;

    // 0x18102b4b2: mov rdx, rdi
    rdx = v19307;

    // 0x18102b4bc: mov rcx, rdx
    rcx = v19561;

    // 0x18102b4c3: mov rsi, rdx
    rsi = v19561;

    // 0x18102b4f7: mov r9, qword ptr [rbp - 0x90]
    r9 = v10216;

    // 0x18102b4fe: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10844;

    // 0x18102b517: mov rax, qword ptr [rbp - 0x18]
    rax = v10935;

    // 0x18102b51f: mov r11, rcx
    r11 = v19674;

    // 0x18102b522: add rsi, rax
    rsi = v19664;

    // 0x18102b533: mov r8, qword ptr [rbp - 0x148]
    r8 = v10171;

    // 0x18102b53d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v10272;

    // 0x18102b54e: mov rax, r10
    rax = v19723;

    // 0x18102b561: mov rax, rsi
    rax = v19719;

    // 0x18102b582: add rsi, rdx
    rsi = v19773;

    // 0x18102b596: mov rdx, r10
    rdx = v19723;

    // 0x18102b5bd: add rdx, rsi
    rdx = v19843;

    // 0x18102b5d1: mov rdx, r10
    rdx = v19723;

    // 0x18102b5f8: add rdx, rsi
    rdx = v19913;

    // 0x18102b634: add rax, rdx
    rax = v19981;

    // 0x18102b648: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10864;

    // 0x18102b670: add rdx, rcx
    rdx = v20062;

    // 0x18102b673: mov r13, rdx
    r13 = v20074;

    // 0x18102b680: mov r9, qword ptr [rbp - 0x320]
    r9 = v10324;

    // 0x18102b687: mov rsi, r9
    rsi = v20086;

    // 0x18102b68a: xor rsi, rdx
    rsi = t302;

    // 0x18102b68d: imul rsi, rdx
    rsi = t303;

    // 0x18102b691: mov rcx, rsi
    rcx = v20097;

    // 0x18102b694: shr rcx, 0x3c
    rcx = t304;

    // 0x18102b698: mov rax, rsi
    rax = v20097;

    // 0x18102b69b: shr rax, 0x20
    rax = t305;

    // 0x18102b69f: shr rax, cl
    rax = t306;

    // 0x18102b6a2: xor rax, rsi
    rax = t307;

    // 0x18102b6af: mov r8, r9
    r8 = v20086;

    // 0x18102b6b2: mov r11, r9
    r11 = v20086;

    // 0x18102b6b5: xor r8, rcx
    r8 = t308;

    // 0x18102b6b8: imul r8, rcx
    r8 = t309;

    // 0x18102b6bc: mov r9, rcx
    r9 = v20133;

    // 0x18102b6bf: mov rcx, r8
    rcx = v20146;

    // 0x18102b6c2: shr rcx, 0x3c
    rcx = t310;

    // 0x18102b6c6: mov rsi, r8
    rsi = v20146;

    // 0x18102b6c9: shr rsi, 0x20
    rsi = t311;

    // 0x18102b6cd: shr rsi, cl
    rsi = t312;

    // 0x18102b6d0: imul rax, rdx
    rax = t313;

    // 0x18102b6d4: xor rsi, r8
    rsi = t314;

    // 0x18102b6d7: imul rsi, r9
    rsi = t315;

    // 0x18102b6db: xor rsi, rax
    rsi = t316;

    // 0x18102b6e8: mov r10, r11
    r10 = v20137;

    // 0x18102b6eb: xor r10, r8
    r10 = t317;

    // 0x18102b6ee: imul r10, r8
    r10 = t318;

    // 0x18102b6f2: mov rcx, r10
    rcx = v20210;

    // 0x18102b6f5: shr rcx, 0x3c
    rcx = t319;

    // 0x18102b6f9: mov r12, r10
    r12 = v20210;

    // 0x18102b6fc: shr r12, 0x20
    r12 = t320;

    // 0x18102b700: shr r12, cl
    r12 = t321;

    // 0x18102b70d: add r14, rsi
    r14 = t322;

    // 0x18102b710: xor r12, r10
    r12 = t323;

    // 0x18102b713: imul r12, r8
    r12 = t324;

    // 0x18102b717: xor r12, rax
    r12 = t325;

    // 0x18102b724: xor rbx, r12
    rbx = t326;

    // 0x18102b731: mov rdx, r11
    rdx = v20137;

    // 0x18102b734: mov rsi, r11
    rsi = v20137;

    // 0x18102b737: xor rsi, r9
    rsi = t327;

    // 0x18102b73a: imul rsi, r9
    rsi = t328;

    // 0x18102b73e: mov rcx, rsi
    rcx = v20289;

    // 0x18102b741: shr rcx, 0x3c
    rcx = t329;

    // 0x18102b745: mov r8, rsi
    r8 = v20289;

    // 0x18102b748: shr r8, 0x20
    r8 = t330;

    // 0x18102b74c: shr r8, cl
    r8 = t331;

    // 0x18102b74f: xor r8, rsi
    r8 = t332;

    // 0x18102b752: imul r8, r9
    r8 = t333;

    // 0x18102b756: xor r8, rax
    r8 = t334;

    // 0x18102b763: xor rcx, r8
    rcx = t335;

    // 0x18102b766: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10190;

    // 0x18102b76d: mov r8, qword ptr [rbp - 0x10]
    r8 = v19689;

    // 0x18102b779: mov r8, qword ptr [rbp - 0x18]
    r8 = v19785;

    // 0x18102b785: mov r8, qword ptr [rbp - 0x30]
    r8 = v19855;

    // 0x18102b791: mov r11, qword ptr [rbp - 0x148]
    r11 = v10171;

    // 0x18102b7ad: mov r8, qword ptr [rbp - 0x20]
    r8 = v19925;

    // 0x18102b7b9: mov r8, qword ptr [rbp - 8]
    r8 = v20004;

    // 0x18102b7d3: or rcx, rbx
    rcx = t336;

    // 0x18102b7d6: sete r10b
    r10 = t337;

    // 0x18102b7e4: mov rbx, rdx
    rbx = v20278;

    // 0x18102b7e7: xor rbx, r8
    rbx = t338;

    // 0x18102b7ea: imul rbx, r8
    rbx = t339;

    // 0x18102b7ee: mov rcx, rbx
    rcx = v20500;

    // 0x18102b7f1: shr rcx, 0x3c
    rcx = t340;

    // 0x18102b7f5: mov r12, rbx
    r12 = v20500;

    // 0x18102b7f8: shr r12, 0x20
    r12 = t341;

    // 0x18102b7fc: shr r12, cl
    r12 = t342;

    // 0x18102b7ff: xor r12, rbx
    r12 = t343;

    // 0x18102b802: imul r12, r8
    r12 = t344;

    // 0x18102b806: xor r12, rax
    r12 = t345;

    // 0x18102b81b: sete al
    rax = t346;

    // 0x18102b81e: and eax, r10d
    rax = t347;

    // 0x18102b828: imul r14, rax
    r14 = t348;

    // 0x18102b84a: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v10156;

    // 0x18102b851: mov r10, r9
    r10 = v20605;

    // 0x18102b854: xor r10, r8
    r10 = t349;

    // 0x18102b857: imul r10, r8
    r10 = t350;

    // 0x18102b85b: mov rcx, r10
    rcx = v20616;

    // 0x18102b85e: shr rcx, 0x3c
    rcx = t351;

    // 0x18102b862: mov rdx, r10
    rdx = v20616;

    // 0x18102b865: shr rdx, 0x20
    rdx = t352;

    // 0x18102b869: shr rdx, cl
    rdx = t353;

    // 0x18102b86c: xor rdx, r10
    rdx = t354;

    // 0x18102b86f: imul rdx, r8
    rdx = t355;

    // 0x18102b87d: mov r10, r9
    r10 = v20605;

    // 0x18102b880: xor r10, r8
    r10 = t356;

    // 0x18102b883: imul r10, r8
    r10 = t357;

    // 0x18102b887: mov rcx, r10
    rcx = v20667;

    // 0x18102b88a: shr rcx, 0x3c
    rcx = t358;

    // 0x18102b88e: mov r12, r10
    r12 = v20667;

    // 0x18102b891: shr r12, 0x20
    r12 = t359;

    // 0x18102b895: shr r12, cl
    r12 = t360;

    // 0x18102b898: xor r12, r10
    r12 = t361;

    // 0x18102b89b: imul r12, r8
    r12 = t362;

    // 0x18102b89f: xor r12, rdx
    r12 = t363;

    // 0x18102b8ac: xor rbx, r12
    rbx = t364;

    // 0x18102b8b9: mov r12, r9
    r12 = v20605;

    // 0x18102b8bc: xor r12, r8
    r12 = t365;

    // 0x18102b8bf: imul r12, r8
    r12 = t366;

    // 0x18102b8c3: mov rcx, r12
    rcx = v20734;

    // 0x18102b8c6: shr rcx, 0x3c
    rcx = t367;

    // 0x18102b8ca: mov r10, r12
    r10 = v20734;

    // 0x18102b8cd: shr r10, 0x20
    r10 = t368;

    // 0x18102b8d1: shr r10, cl
    r10 = t369;

    // 0x18102b8d4: xor r10, r12
    r10 = t370;

    // 0x18102b8d7: imul r10, r8
    r10 = t371;

    // 0x18102b8db: xor r10, rdx
    r10 = t372;

    // 0x18102b8e8: mov rax, r9
    rax = v20605;

    // 0x18102b8eb: xor rax, r8
    rax = t373;

    // 0x18102b8ee: imul rax, r8
    rax = t374;

    // 0x18102b8f2: mov rcx, rax
    rcx = v20792;

    // 0x18102b8f5: shr rcx, 0x3c
    rcx = t375;

    // 0x18102b8f9: mov r12, rax
    r12 = v20792;

    // 0x18102b8fc: shr r12, 0x20
    r12 = t376;

    // 0x18102b900: shr r12, cl
    r12 = t377;

    // 0x18102b90d: xor rcx, r10
    rcx = t378;

    // 0x18102b910: or rcx, rbx
    rcx = t379;

    // 0x18102b913: xor r12, rax
    r12 = t380;

    // 0x18102b916: imul r12, r8
    r12 = t381;

    // 0x18102b91a: xor r12, rdx
    r12 = t382;

    // 0x18102b927: xor rax, r12
    rax = t383;

    // 0x18102b92a: mov rsi, r11
    rsi = v20398;

    // 0x18102b944: sub r12, r14
    r12 = t384;

    // 0x18102b94e: or rax, rcx
    rax = t385;

    // 0x18102b951: sete r8b
    r8 = t386;

    // 0x18102b95f: xor r9, rax
    r9 = t387;

    // 0x18102b962: imul r9, rax
    r9 = t388;

    // 0x18102b966: mov rcx, r9
    rcx = v20925;

    // 0x18102b969: shr rcx, 0x3c
    rcx = t389;

    // 0x18102b96d: mov rbx, r9
    rbx = v20925;

    // 0x18102b970: shr rbx, 0x20
    rbx = t390;

    // 0x18102b974: shr rbx, cl
    rbx = t391;

    // 0x18102b977: mov rcx, r8
    rcx = v20914;

    // 0x18102b984: xor rbx, r9
    rbx = t392;

    // 0x18102b987: imul rbx, rax
    rbx = t393;

    // 0x18102b98b: xor rbx, rdx
    rbx = t394;

    // 0x18102b995: add r12, r14
    r12 = v20580;

    // 0x18102b998: mov rax, rbx
    rax = v20985;

    // 0x18102b99b: sub rax, r12
    rax = t395;

    // 0x18102b9a8: add r10, rax
    r10 = t396;

    // 0x18102b9bc: seta bl
    rbx = t397;

    // 0x18102b9bf: add r10, r12
    r10 = v21003;

    // 0x18102b9cc: mov rdx, qword ptr [rbp - 0x138]
    rdx = v10363;

    // 0x18102b9d3: mov r13, rdx
    r13 = v21057;

    // 0x18102b9dd: mov rcx, r13
    rcx = v21068;

    // 0x18102b9e4: mov r12, r13
    r12 = v21068;

    // 0x18102b9f8: mov r9, rdx
    r9 = v21057;

    // 0x18102b9fb: mov r14, rdx
    r14 = v21057;

    // 0x18102ba05: mov rcx, r9
    rcx = v21110;

    // 0x18102ba0c: mov rdx, r9
    rdx = v21110;

    // 0x18102ba3e: mov r9, r14
    r9 = v21101;

    // 0x18102ba48: mov rcx, r9
    rcx = v21188;

    // 0x18102ba4f: mov r12, r9
    r12 = v21188;

    // 0x18102ba76: mov r13d, ebx
    r13 = t398;

    // 0x18102ba79: mov r12, r10
    r12 = v21047;

    // 0x18102ba7c: neg r12
    r12 = t399;

    // 0x18102ba89: sub rsi, r10
    rsi = t400;

    // 0x18102baac: mov rcx, qword ptr [rbp - 0x10]
    rcx = v20349;

    // 0x18102bab0: movdqu xmm0, xmmword ptr [rcx + rsi]
    zmm0 = 0x7e40614f;

    // 0x18102bab5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v20366;

    // 0x18102babe: sete bl
    rbx = t397;

    // 0x18102bacb: mov rax, r14
    rax = v21101;

    // 0x18102bad5: mov rcx, rax
    rcx = v21351;

    // 0x18102badc: mov r9, rax
    r9 = v21351;

    // 0x18102bae6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v20383;

    // 0x18102baf9: and bl, r13b
    rbx = t397;

    // 0x18102bb0c: mov rax, qword ptr [rbp - 0x20]
    rax = v20426;

    // 0x18102bb10: movdqu xmm1, xmmword ptr [rax + rsi]
    zmm1 = 0x17c5dcef;

    // 0x18102bb22: mov r11, rcx
    r11 = v21436;

    // 0x18102bb36: mov rsi, r14
    rsi = v21101;

    // 0x18102bb40: mov rcx, rsi
    rcx = v21467;

    // 0x18102bb47: mov r8, rsi
    r8 = v21467;

    // 0x18102bb68: mov r9, r12
    r9 = v21258;

    // 0x18102bb6b: mov r13, qword ptr [rbp - 0x90]
    r13 = v21289;

    // 0x18102bb72: sub r9, r13
    r9 = v21524;

    // 0x18102bb75: add rsi, r9
    rsi = t401;

    // 0x18102bb7c: add r13, rsi
    r13 = v21544;

    // 0x18102bb7f: sub r12, r13
    r12 = v21258;

    // 0x18102bb8c: add rax, r12
    rax = t402;

    // 0x18102bb99: mov r8, qword ptr [rbp - 0xb8]
    r8 = v10895;

    // 0x18102bba0: xor r8, rbx
    r8 = v21574;

    // 0x18102bba7: mov rcx, r8
    rcx = v21585;

    // 0x18102bbae: mov rdx, r8
    rdx = v21585;

    // 0x18102bbbb: mov r8, rdx
    r8 = v21614;

    // 0x18102bbc8: mov r14, qword ptr [rbp - 0x140]
    r14 = v12989;

    // 0x18102bbd6: mov rcx, r14
    rcx = v21634;

    // 0x18102bbdd: mov r11, r14
    r11 = v21634;

    // 0x18102bbf2: mov r12, r8
    r12 = v21667;

    // 0x18102bc1b: mov rcx, r15
    rcx = v21714;

    // 0x18102bc22: mov r8, r15
    r8 = v21714;

    // 0x18102bc40: mov rcx, rdi
    rcx = v21759;

    // 0x18102bc47: mov r15, rdi
    r15 = v21759;

    // 0x18102bc76: sub r9, rsi
    r9 = v21528;

    // 0x18102bc80: mov rdx, qword ptr [rbp - 8]
    rdx = v20443;

    // 0x18102bc88: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10190;

    // 0x18102bc8f: mov r11, qword ptr [rbp - 0x148]
    r11 = v10171;

    // 0x18102bca7: sub r9, rax
    r9 = v21841;

    // 0x18102bcaa: add r9, r12
    r9 = t403;

    // 0x18102bcb7: mov r8, r14
    r8 = v21853;

    // 0x18102bcc1: mov rcx, r8
    rcx = v21910;

    // 0x18102bcc8: mov rdi, r8
    rdi = v21910;

    // 0x18102bcdc: add rdx, r9
    rdx = t404;

    // 0x18102bcf0: mov r9, r14
    r9 = v21853;

    // 0x18102bcfa: mov rcx, r9
    rcx = v21971;

    // 0x18102bd01: mov rsi, r9
    rsi = v21971;

    // 0x18102bd08: shr rsi, cl
    rsi = v21986;

    // 0x18102bd1c: add rdx, r15
    rdx = t405;

    // 0x18102bd3f: mov r15, r14
    r15 = v21853;

    // 0x18102bd46: mov r8, r14
    r8 = v21853;

    // 0x18102bd50: mov rcx, r8
    rcx = v22081;

    // 0x18102bd57: mov r9, r8
    r9 = v22081;

    // 0x18102bd8a: mov r8, r15
    r8 = v22059;

    // 0x18102bd94: mov rcx, r8
    rcx = v22155;

    // 0x18102bd9b: mov r9, r8
    r9 = v22155;

    // 0x18102bdcf: add r10, qword ptr [rbp - 0x420]
    r10 = t406;

    // 0x18102bdd6: add r10, r13
    r10 = v22243;

    // 0x18102bdd9: add r10, rax
    r10 = v22251;

    // 0x18102bde6: add rax, r10
    rax = t407;

    // 0x18102bde9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10190;

    // 0x18102bdfd: add rax, rdx
    rax = v22269;

    // 0x18102be07: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x18102be0c: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x18102be30: mov r11, rcx
    r11 = v22342;

    // 0x18102be33: movq r12, xmm3
    r12 = 0x0;

    // 0x18102be43: mov r10, rdx
    r10 = v22361;

    // 0x18102be50: mov r14, rdi
    r14 = v22404;

    // 0x18102bef1: mov rdi, rax
    rdi = v22684;

    // 0x18102befb: mov rcx, rdi
    rcx = v22697;

    // 0x18102bf02: mov rdx, rdi
    rdx = v22697;

    // 0x18102bf19: mov r8, rax
    r8 = v22684;

    // 0x18102bf23: mov rcx, r8
    rcx = v22744;

    // 0x18102bf2a: mov r9, r8
    r9 = v22744;

    // 0x18102bf61: mov rdi, rax
    rdi = v22684;

    // 0x18102bf6b: mov rcx, rdi
    rcx = v22822;

    // 0x18102bf72: mov r8, rdi
    r8 = v22822;

    // 0x18102bfaa: mov rcx, rax
    rcx = v22894;

    // 0x18102bfb1: mov rdi, rax
    rdi = v22894;

    // 0x18102c013: mov r15, r14
    r15 = v22408;

    // 0x18102c046: mov r14, r10
    r14 = v22395;

    // 0x18102c0e8: mov r11, r9
    r11 = v23390;

    // 0x18102c0f2: mov rcx, r11
    rcx = v23403;

    // 0x18102c0f9: mov rdx, r11
    rdx = v23403;

    // 0x18102c103: movabs r13, 0x34c8dc4758e55aa7
    r13 = 0x34c8dc4758e55aa7;

    // 0x18102c10d: mov rsi, r9
    rsi = v23390;

    // 0x18102c117: mov rcx, rsi
    rcx = v23443;

    // 0x18102c11e: mov rax, rsi
    rax = v23443;

    // 0x18102c128: movabs r15, 0xb54dd74aa9aaeb23
    r15 = 0xb54dd74aa9aaeb23;

    // 0x18102c132: mov rdi, r9
    rdi = v23390;

    // 0x18102c13c: mov rcx, rdi
    rcx = v23483;

    // 0x18102c143: mov r10, rdi
    r10 = v23483;

    // 0x18102c15e: mov rcx, r9
    rcx = v23521;

    // 0x18102c165: mov r8, r9
    r8 = v23521;

    // 0x18102c1e6: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v22408;

    // 0x18102c1f8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v22373;

    // 0x18102c215: mov r8, qword ptr [rbp - 8]
    r8 = v22395;

    // 0x18102c227: mov r11, rsi
    r11 = v23701;

    // 0x18102c232: mov r10, rcx
    r10 = v23719;

    // 0x18102c24d: mov r14, r8
    r14 = v23755;

    // 0x18102c258: seta bl
    rbx = 0x7e00;

    // 0x18102c25f: setne r8b
    r8 = 0x17c5dc01;

    // 0x18102c279: and r9b, 7
    r9 = 0xf07;

    // 0x18102c28c: shr edx, 0x16
    rdx = 0x1f9;

    // 0x18102c2a0: shr r10d, 0x16
    r10 = 0x5f;

    // 0x18102c2ca: add r11b, r10b
    r11 = 0x60;

    // 0x18102c2dc: movzx eax, al
    rax = 0x7b;

    // 0x18102c2df: movabs rsi, 0x8e71c8d7238b23b5
    rsi = 0x8e71c8d7238b23b5;

    // 0x18102c2e9: mov rdi, rax
    rdi = v24087;

    // 0x18102c2ef: imul rdi, rsi
    rdi = 0x5b56be6bc21f7aa6;

    // 0x18102c2f3: mov rcx, rdi
    rcx = v24100;

    // 0x18102c2f6: shr rcx, 0x3c
    rcx = 0x5;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t415;
    *(uint8_t*)0x7fff001fee7e = t416;
    *(uint8_t*)0x7fff001fee7d = t417;
    *(uint8_t*)0x7fff001fee7c = t418;
    *(uint8_t*)0x7fff001fee7b = t419;
    *(uint8_t*)0x7fff001fee7a = t420;
    *(uint8_t*)0x7fff001fee79 = t421;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t422;
    *(uint8_t*)0x7fff001fee26 = t423;
    *(uint8_t*)0x7fff001fee25 = t424;
    *(uint8_t*)0x7fff001fee24 = t425;
    *(uint8_t*)0x7fff001fee23 = t426;
    *(uint8_t*)0x7fff001fee22 = t427;
    *(uint8_t*)0x7fff001fee21 = t428;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t429;
    *(uint8_t*)0x7fff001feebe = t430;
    *(uint8_t*)0x7fff001feebd = t431;
    *(uint8_t*)0x7fff001feebc = t432;
    *(uint8_t*)0x7fff001feebb = t433;
    *(uint8_t*)0x7fff001feeba = t434;
    *(uint8_t*)0x7fff001feeb9 = t435;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t436;
    *(uint8_t*)0x7fff001feec6 = t437;
    *(uint8_t*)0x7fff001feec5 = t438;
    *(uint8_t*)0x7fff001feec4 = t439;
    *(uint8_t*)0x7fff001feec3 = t440;
    *(uint8_t*)0x7fff001feec2 = t441;
    *(uint8_t*)0x7fff001feec1 = t442;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t443;
    *(uint8_t*)0x7fff001feee6 = t444;
    *(uint8_t*)0x7fff001feee5 = t445;
    *(uint8_t*)0x7fff001feee4 = t446;
    *(uint8_t*)0x7fff001feee3 = t447;
    *(uint8_t*)0x7fff001feee2 = t448;
    *(uint8_t*)0x7fff001feee1 = t449;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t450;
    *(uint8_t*)0x7fff001feefe = t451;
    *(uint8_t*)0x7fff001feefd = t452;
    *(uint8_t*)0x7fff001feefc = t453;
    *(uint8_t*)0x7fff001feefb = t454;
    *(uint8_t*)0x7fff001feefa = t455;
    *(uint8_t*)0x7fff001feef9 = t456;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t457;
    *(uint8_t*)0x7fff001fef0e = t458;
    *(uint8_t*)0x7fff001fef0d = t459;
    *(uint8_t*)0x7fff001fef0c = t460;
    *(uint8_t*)0x7fff001fef0b = t461;
    *(uint8_t*)0x7fff001fef0a = t462;
    *(uint8_t*)0x7fff001fef09 = t463;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t464;
    *(uint8_t*)0x7fff001fef36 = t465;
    *(uint8_t*)0x7fff001fef35 = t466;
    *(uint8_t*)0x7fff001fef34 = t467;
    *(uint8_t*)0x7fff001fef33 = t468;
    *(uint8_t*)0x7fff001fef32 = t469;
    *(uint8_t*)0x7fff001fef31 = t470;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t471;
    *(uint8_t*)0x7fff001fef66 = t472;
    *(uint8_t*)0x7fff001fef65 = t473;
    *(uint8_t*)0x7fff001fef64 = t474;
    *(uint8_t*)0x7fff001fef63 = t475;
    *(uint8_t*)0x7fff001fef62 = t476;
    *(uint8_t*)0x7fff001fef61 = t477;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t478;
    *(uint8_t*)0x7fff001fef7e = t479;
    *(uint8_t*)0x7fff001fef7d = t480;
    *(uint8_t*)0x7fff001fef7c = t481;
    *(uint8_t*)0x7fff001fef7b = t482;
    *(uint8_t*)0x7fff001fef7a = t483;
    *(uint8_t*)0x7fff001fef79 = t484;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t485;
    *(uint8_t*)0x7fff001fefbe = t486;
    *(uint8_t*)0x7fff001fefbd = t487;
    *(uint8_t*)0x7fff001fefbc = t488;
    *(uint8_t*)0x7fff001fefbb = t489;
    *(uint8_t*)0x7fff001fefba = t490;
    *(uint8_t*)0x7fff001fefb9 = t491;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c8542: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fdcc77: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fdcc88: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d6878d: push rbp
    *(uint8_t*)0x7fff001fee37 = t485;
    *(uint8_t*)0x7fff001fee36 = t486;
    *(uint8_t*)0x7fff001fee35 = t487;
    *(uint8_t*)0x7fff001fee34 = t488;
    *(uint8_t*)0x7fff001fee33 = t489;
    *(uint8_t*)0x7fff001fee32 = t490;
    *(uint8_t*)0x7fff001fee31 = t491;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d6879c: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x180d687a8: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t492;
    *(uint8_t*)0x7fff001fed46 = t493;
    *(uint8_t*)0x7fff001fed45 = t494;
    *(uint8_t*)0x7fff001fed44 = t495;
    *(uint8_t*)0x7fff001fed43 = t496;
    *(uint8_t*)0x7fff001fed42 = t497;
    *(uint8_t*)0x7fff001fed41 = t498;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x180d687b4: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x180d687e2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x54b1a21469dfe2e5;

    // 0x180d687f5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x54b1a21469dfe2e6;

    // 0x180d68821: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v2909;

    // 0x180d6883a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t499;
    *(uint8_t*)0x7fff001fed86 = t500;
    *(uint8_t*)0x7fff001fed85 = t501;
    *(uint8_t*)0x7fff001fed84 = t502;
    *(uint8_t*)0x7fff001fed83 = t503;
    *(uint8_t*)0x7fff001fed82 = t504;
    *(uint8_t*)0x7fff001fed81 = t505;
    *(uint64_t*)0x7fff001fed80 = v2944;

    // 0x180d68853: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t506;
    *(uint8_t*)0x7fff001fed56 = t507;
    *(uint8_t*)0x7fff001fed55 = t508;
    *(uint8_t*)0x7fff001fed54 = t509;
    *(uint8_t*)0x7fff001fed53 = t510;
    *(uint8_t*)0x7fff001fed52 = t511;
    *(uint8_t*)0x7fff001fed51 = t512;
    *(uint64_t*)0x7fff001fed50 = v2961;

    // 0x180d68862: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t513;
    *(uint8_t*)0x7fff001fecd6 = t514;
    *(uint8_t*)0x7fff001fecd5 = t515;
    *(uint8_t*)0x7fff001fecd4 = t516;
    *(uint8_t*)0x7fff001fecd3 = t517;
    *(uint8_t*)0x7fff001fecd2 = t518;
    *(uint8_t*)0x7fff001fecd1 = t519;
    *(uint64_t*)0x7fff001fecd0 = v2974;

    // 0x180d68871: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t520;
    *(uint8_t*)0x7fff001fed4e = t521;
    *(uint8_t*)0x7fff001fed4d = t522;
    *(uint8_t*)0x7fff001fed4c = t523;
    *(uint8_t*)0x7fff001fed4b = t524;
    *(uint8_t*)0x7fff001fed4a = t525;
    *(uint8_t*)0x7fff001fed49 = t526;
    *(uint64_t*)0x7fff001fed48 = v2987;

    // 0x180d68880: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t527;
    *(uint8_t*)0x7fff001fed3e = t528;
    *(uint8_t*)0x7fff001fed3d = t529;
    *(uint8_t*)0x7fff001fed3c = t530;
    *(uint8_t*)0x7fff001fed3b = t531;
    *(uint8_t*)0x7fff001fed3a = t532;
    *(uint8_t*)0x7fff001fed39 = t533;
    *(uint64_t*)0x7fff001fed38 = v3000;

    // 0x180d6888f: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3013;

    // 0x180d6889e: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3026;

    // 0x180d688ad: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3039;

    // 0x180d688bc: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3052;

    // 0x180d688cb: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3065;

    // 0x180d688dc: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec97 = t527;
    *(uint8_t*)0x7fff001fec96 = t528;
    *(uint8_t*)0x7fff001fec95 = t529;
    *(uint8_t*)0x7fff001fec94 = t530;
    *(uint8_t*)0x7fff001fec93 = t531;
    *(uint8_t*)0x7fff001fec92 = t532;
    *(uint8_t*)0x7fff001fec91 = t533;
    *(uint64_t*)0x7fff001fec90 = v3000;

    // 0x180d68914: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fec97 = t492;
    *(uint8_t*)0x7fff001fec96 = t493;
    *(uint8_t*)0x7fff001fec95 = t494;
    *(uint8_t*)0x7fff001fec94 = t495;
    *(uint8_t*)0x7fff001fec93 = t496;
    *(uint8_t*)0x7fff001fec92 = t497;
    *(uint8_t*)0x7fff001fec91 = t498;
    *(uint64_t*)0x7fff001fec90 = v2805;

    // 0x180d68928: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2889;

    // 0x180d68950: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fec97 = t520;
    *(uint8_t*)0x7fff001fec96 = t521;
    *(uint8_t*)0x7fff001fec95 = t522;
    *(uint8_t*)0x7fff001fec94 = t523;
    *(uint8_t*)0x7fff001fec93 = t524;
    *(uint8_t*)0x7fff001fec92 = t525;
    *(uint8_t*)0x7fff001fec91 = t526;
    *(uint64_t*)0x7fff001fec90 = v2987;

    // 0x180d689a8: mov qword ptr [rdx + r14], rcx
    *(uint64_t*)0x7fff001fec90 = v3237;

    // 0x180d689ac: mov qword ptr [rbp - 0x170], r14
    *(uint64_t*)0x7fff001fecc0 = v3292;

    // 0x180d689b6: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x180d689c3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3337;

    // 0x180d689e5: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3371;

    // 0x180d689fc: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3390;

    // 0x180d68a07: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3410;

    // 0x180d68a12: cmp rdx, 0x78
    *(bytes<0>*)<sym> = 0xc1ff59000;

    // 0x180d68a3e: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3280;

    // 0x180d68a4f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x170ea74f96aec844;

    // 0x180d68a56: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3536;

    // 0x180d68a61: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint64_t*)0x7fff001fed90 = v2957;

    // 0x180d68a6b: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3562;

    // 0x180d68a8b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x2d;
    *(uint8_t*)0x7fff001fecde = 0x86;
    *(uint8_t*)0x7fff001fecdd = 0xaf;
    *(uint8_t*)0x7fff001fecdc = 0xfc;
    *(uint8_t*)0x7fff001fecdb = 0x6;
    *(uint8_t*)0x7fff001fecda = 0xcd;
    *(uint8_t*)0x7fff001fecd9 = 0x10;
    *(uint64_t*)0x7fff001fecd8 = v3627;

    // 0x180d68a9f: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0xbd;
    *(uint8_t*)0x7fff001fedde = 0x18;
    *(uint8_t*)0x7fff001feddd = 0xf3;
    *(uint8_t*)0x7fff001feddc = 0x28;
    *(uint8_t*)0x7fff001feddb = 0xc1;
    *(uint8_t*)0x7fff001fedda = 0x61;
    *(uint8_t*)0x7fff001fedd9 = 0xaf;
    *(uint64_t*)0x7fff001fedd8 = v3367;

    // 0x180d68b33: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x180d68b55: cmp rax, rcx
    *(bytes<0>*)<sym> = t534;

    // 0x180d68b58: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t535;
    *(uint8_t*)0x7fff001fee2d = t535;

    // 0x180d68b60: mov byte ptr [rbp - 6], r14b
    *(uint8_t*)0x7fff001fee2a = t536;
    *(uint8_t*)0x7fff001fee2a = t536;

    // 0x180d68b71: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t537;
    *(uint8_t*)0x7fff001fed6e = t538;
    *(uint8_t*)0x7fff001fed6d = t539;
    *(uint8_t*)0x7fff001fed6c = t540;
    *(uint8_t*)0x7fff001fed6b = t541;
    *(uint8_t*)0x7fff001fed6a = t542;
    *(uint8_t*)0x7fff001fed69 = t543;
    *(uint64_t*)0x7fff001fed68 = v2959;

    // 0x180d68b9a: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t544;
    *(uint8_t*)0x7fff001fedee = t545;
    *(uint8_t*)0x7fff001feded = t546;
    *(uint8_t*)0x7fff001fedec = t547;
    *(uint8_t*)0x7fff001fedeb = t548;
    *(uint8_t*)0x7fff001fedea = t549;
    *(uint8_t*)0x7fff001fede9 = t550;
    *(uint64_t*)0x7fff001fede8 = v3776;

    // 0x180d68baa: cmp rax, rcx
    *(bytes<0>*)<sym> = t551;

    // 0x180d68bb1: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v3968;

    // 0x180d68bb8: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t552;
    *(uint8_t*)0x7fff001fee2e = t552;

    // 0x180d68be8: mov qword ptr [rcx + r10], r13
    *(uint64_t*)0x7fff001fec90 = v3792;

    // 0x180d68bf3: mov eax, edi
    *(bytes<0>*)<sym> = t553;

    // 0x180d68c07: cmp r9, rcx
    *(bytes<0>*)<sym> = t554;

    // 0x180d68c0d: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = t555;

    // 0x180d68c13: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t556;
    *(uint8_t*)0x7fff001fee2f = t556;

    // 0x180d68c1b: movzx eax, al
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x180d68c1e: and eax, edx
    *(bytes<0>*)<sym> = t559;

    // 0x180d68cb6: mov dword ptr [rcx + rax - 0x78], esi
    *(uint32_t*)0x7fff001fec90 = 0x86b764cc;

    // 0x180d68ce0: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v4347;

    // 0x180d68cf6: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v4374;

    // 0x180d68d01: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v4393;

    // 0x180d68d43: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t560;
    *(uint8_t*)0x7fff001fed76 = t561;
    *(uint8_t*)0x7fff001fed75 = t562;
    *(uint8_t*)0x7fff001fed74 = t563;
    *(uint8_t*)0x7fff001fed73 = t564;
    *(uint8_t*)0x7fff001fed72 = t565;
    *(uint8_t*)0x7fff001fed71 = t566;
    *(uint64_t*)0x7fff001fed70 = v4176;

    // 0x180d68d8a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t567;
    *(uint8_t*)0x7fff001fee26 = t568;
    *(uint8_t*)0x7fff001fee25 = t569;
    *(uint8_t*)0x7fff001fee24 = t570;
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee22 = t572;
    *(uint8_t*)0x7fff001fee21 = t573;
    *(uint64_t*)0x7fff001fee20 = v4605;

    // 0x180d68db0: cmp rdi, r9
    *(bytes<0>*)<sym> = 0xf0;

    // 0x180d68df1: cmp rsi, r9
    *(bytes<0>*)<sym> = 0xf8;

    // 0x180d68e15: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x100;

    // 0x180d68e2c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4831;

    // 0x180d68e66: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xaa;
    *(uint8_t*)0x7fff001fed16 = 0x7;
    *(uint8_t*)0x7fff001fed15 = 0xdb;
    *(uint8_t*)0x7fff001fed14 = 0x12;
    *(uint8_t*)0x7fff001fed13 = 0xe0;
    *(uint8_t*)0x7fff001fed12 = 0x2a;
    *(uint8_t*)0x7fff001fed11 = 0x5b;
    *(uint64_t*)0x7fff001fed10 = v4901;

    // 0x180d68f1f: movdqu xmmword ptr [rax + r15 - 0x34], xmm0
    *(uint128_t*)0x7fff001fec90 = 0xc6aa03f53ae3825c;

    // 0x180d68f3a: cmp r13, rcx
    *(bytes<0>*)<sym> = t574;

    // 0x180d68f49: and eax, r8d
    *(bytes<0>*)<sym> = t575;

    // 0x180d68f5f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t576;
    *(uint8_t*)0x7fff001fedbe = t577;
    *(uint8_t*)0x7fff001fedbd = t578;
    *(uint8_t*)0x7fff001fedbc = t579;
    *(uint8_t*)0x7fff001fedbb = t580;
    *(uint8_t*)0x7fff001fedba = t581;
    *(uint8_t*)0x7fff001fedb9 = t582;
    *(uint64_t*)0x7fff001fedb8 = v5192;

    // 0x180d68f70: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t583;
    *(uint8_t*)0x7fff001fed0e = t584;
    *(uint8_t*)0x7fff001fed0d = t585;
    *(uint8_t*)0x7fff001fed0c = t586;
    *(uint8_t*)0x7fff001fed0b = t587;
    *(uint8_t*)0x7fff001fed0a = t588;
    *(uint8_t*)0x7fff001fed09 = t589;
    *(uint64_t*)0x7fff001fed08 = v5215;

    // 0x180d68f7a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t590;
    *(uint8_t*)0x7fff001fede6 = t591;
    *(uint8_t*)0x7fff001fede5 = t592;
    *(uint8_t*)0x7fff001fede4 = t593;
    *(uint8_t*)0x7fff001fede3 = t594;
    *(uint8_t*)0x7fff001fede2 = t595;
    *(uint8_t*)0x7fff001fede1 = t596;
    *(uint64_t*)0x7fff001fede0 = v5173;

    // 0x180d68f82: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t597;
    *(uint8_t*)0x7fff001fedc6 = t598;
    *(uint8_t*)0x7fff001fedc5 = t599;
    *(uint8_t*)0x7fff001fedc4 = t600;
    *(uint8_t*)0x7fff001fedc3 = t601;
    *(uint8_t*)0x7fff001fedc2 = t602;
    *(uint8_t*)0x7fff001fedc1 = t603;
    *(uint64_t*)0x7fff001fedc0 = v5246;

    // 0x180d68f91: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t604;
    *(uint8_t*)0x7fff001fee1e = t605;
    *(uint8_t*)0x7fff001fee1d = t606;
    *(uint8_t*)0x7fff001fee1c = t607;
    *(uint8_t*)0x7fff001fee1b = t608;
    *(uint8_t*)0x7fff001fee1a = t609;
    *(uint8_t*)0x7fff001fee19 = t610;
    *(uint64_t*)0x7fff001fee18 = v5271;

    // 0x180d68fcc: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t611;
    *(uint8_t*)0x7fff001fecfe = t612;
    *(uint8_t*)0x7fff001fecfd = t613;
    *(uint8_t*)0x7fff001fecfc = t614;
    *(uint8_t*)0x7fff001fecfb = t615;
    *(uint8_t*)0x7fff001fecfa = t616;
    *(uint8_t*)0x7fff001fecf9 = t617;
    *(uint64_t*)0x7fff001fecf8 = v5341;

    // 0x180d6908a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5567;

    // 0x180d690a2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t618;
    *(uint8_t*)0x7fff001fedd6 = t619;
    *(uint8_t*)0x7fff001fedd5 = t620;
    *(uint8_t*)0x7fff001fedd4 = t621;
    *(uint8_t*)0x7fff001fedd3 = t622;
    *(uint8_t*)0x7fff001fedd2 = t623;
    *(uint8_t*)0x7fff001fedd1 = t624;
    *(uint64_t*)0x7fff001fedd0 = v5595;

    // 0x180d690b5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x8f8c860b884f05f5;

    // 0x180d690bb: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5636;

    // 0x180d690f8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x70af22ea1ad18c7c;

    // 0x180d69110: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v5166;

    // 0x180d69151: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x42a96cd6fa890f95;

    // 0x180d69187: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v5880;

    // 0x180d69198: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t625;
    *(uint8_t*)0x7fff001fee26 = t626;
    *(uint8_t*)0x7fff001fee25 = t627;
    *(uint8_t*)0x7fff001fee24 = t628;
    *(uint8_t*)0x7fff001fee23 = t629;
    *(uint8_t*)0x7fff001fee22 = t630;
    *(uint8_t*)0x7fff001fee21 = t631;
    *(uint64_t*)0x7fff001fee20 = v5898;

    // 0x180d691b0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5933;

    // 0x180d6923d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6090;

    // 0x180d69253: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x42b57c32a6ce1696;

    // 0x180d69259: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6133;

    // 0x180d69296: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe61e880759d97353;

    // 0x180d692e5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x760b0b8916d402cc;

    // 0x180d692ed: mov dword ptr [rbp - 0xa4], eax
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x180d69357: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v6448;

    // 0x180d6936e: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t632;
    *(uint8_t*)0x7fff001fee26 = t633;
    *(uint8_t*)0x7fff001fee25 = t634;
    *(uint8_t*)0x7fff001fee24 = t635;
    *(uint8_t*)0x7fff001fee23 = t636;
    *(uint8_t*)0x7fff001fee22 = t637;
    *(uint8_t*)0x7fff001fee21 = t638;
    *(uint64_t*)0x7fff001fee20 = v6482;

    // 0x180d69386: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6515;

    // 0x180d693b9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6589;

    // 0x180d693c4: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t639;
    *(uint8_t*)0x7fff001fedc6 = t640;
    *(uint8_t*)0x7fff001fedc5 = t641;
    *(uint8_t*)0x7fff001fedc4 = t642;
    *(uint8_t*)0x7fff001fedc3 = t643;
    *(uint8_t*)0x7fff001fedc2 = t644;
    *(uint8_t*)0x7fff001fedc1 = t645;
    *(uint64_t*)0x7fff001fedc0 = v6611;

    // 0x180d693f0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6644;

    // 0x180d69411: movzx ecx, al
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x180d69418: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t648;
    *(uint8_t*)0x7fff001fedbe = t649;
    *(uint8_t*)0x7fff001fedbd = t650;
    *(uint8_t*)0x7fff001fedbc = t651;
    *(uint8_t*)0x7fff001fedbb = t652;
    *(uint8_t*)0x7fff001fedba = t653;
    *(uint8_t*)0x7fff001fedb9 = t654;
    *(uint64_t*)0x7fff001fedb8 = v6702;

    // 0x180d6947d: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v6817;

    // 0x180d694d4: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6909;

    // 0x180d6953f: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7007;

    // 0x180d69551: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v7108;

    // 0x180d695f0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t655;
    *(uint8_t*)0x7fff001fedfe = t656;
    *(uint8_t*)0x7fff001fedfd = t657;
    *(uint8_t*)0x7fff001fedfc = t658;
    *(uint8_t*)0x7fff001fedfb = t659;
    *(uint8_t*)0x7fff001fedfa = t660;
    *(uint8_t*)0x7fff001fedf9 = t661;
    *(uint64_t*)0x7fff001fedf8 = v7281;

    // 0x180d69647: lea esi, [rcx + r11]
    *(bytes<0>*)<sym> = t662;

    // 0x180d6964b: and esi, r10d
    *(bytes<0>*)<sym> = t663;

    // 0x180d69665: cmp r13d, esi
    *(bytes<0>*)<sym> = t664;

    // 0x180d6966c: add r14d, r9d
    *(bytes<0>*)<sym> = t665;

    // 0x180d6966f: add eax, r14d
    *(bytes<0>*)<sym> = t666;

    // 0x180d69672: and r10d, eax
    *(bytes<0>*)<sym> = t667;

    // 0x180d69689: cmp r15d, r10d
    *(bytes<0>*)<sym> = t668;

    // 0x180d6969b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf6 = 0xaa;
    *(uint8_t*)0x7fff001fedf4 = 0xf5;
    *(uint8_t*)0x7fff001fedf3 = 0x3a;
    *(uint8_t*)0x7fff001fedf2 = 0xe3;
    *(uint8_t*)0x7fff001fedf1 = 0x82;
    *(uint64_t*)0x7fff001fedf0 = v7508;

    // 0x180d696aa: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t669;
    *(uint8_t*)0x7fff001fee46 = t670;
    *(uint8_t*)0x7fff001fee45 = t671;
    *(uint8_t*)0x7fff001fee44 = t672;
    *(uint8_t*)0x7fff001fee43 = t673;
    *(uint8_t*)0x7fff001fee42 = t674;
    *(uint8_t*)0x7fff001fee41 = t675;
    *(uint64_t*)0x7fff001fee40 = v7523;

    // 0x180d696b1: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t676;
    *(uint8_t*)0x7fff001fee4e = t677;
    *(uint8_t*)0x7fff001fee4d = t678;
    *(uint8_t*)0x7fff001fee4c = t679;
    *(uint8_t*)0x7fff001fee4b = t680;
    *(uint8_t*)0x7fff001fee4a = t681;
    *(uint8_t*)0x7fff001fee49 = t682;
    *(uint64_t*)0x7fff001fee48 = v7536;

    // 0x180d696b5: mov qword ptr [r10 + 0x18], rbx
    *(uint64_t*)0x7fff001fee58 = v7100;

    // 0x180d696c0: mov qword ptr [r10 + 0x20], rax
    *(uint64_t*)0x7fff001fee60 = v7560;

    // 0x180d696c4: mov qword ptr [r10 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t683;
    *(uint8_t*)0x7fff001fee7e = t684;
    *(uint8_t*)0x7fff001fee7d = t685;
    *(uint8_t*)0x7fff001fee7c = t686;
    *(uint8_t*)0x7fff001fee7b = t687;
    *(uint8_t*)0x7fff001fee7a = t688;
    *(uint8_t*)0x7fff001fee79 = t689;
    *(uint64_t*)0x7fff001fee78 = v7169;

    // 0x180d696c8: mov qword ptr [r10 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t690;
    *(uint8_t*)0x7fff001feebe = t691;
    *(uint8_t*)0x7fff001feebd = t692;
    *(uint8_t*)0x7fff001feebc = t693;
    *(uint8_t*)0x7fff001feebb = t694;
    *(uint8_t*)0x7fff001feeba = t695;
    *(uint8_t*)0x7fff001feeb9 = t696;
    *(uint64_t*)0x7fff001feeb8 = v7332;

    // 0x180d696cc: mov qword ptr [r10 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t697;
    *(uint8_t*)0x7fff001feec6 = t698;
    *(uint8_t*)0x7fff001feec5 = t699;
    *(uint8_t*)0x7fff001feec4 = t700;
    *(uint8_t*)0x7fff001feec3 = t701;
    *(uint8_t*)0x7fff001feec2 = t702;
    *(uint8_t*)0x7fff001feec1 = t703;
    *(uint64_t*)0x7fff001feec0 = v7356;

    // 0x180d696d6: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = t704;

    // 0x180d696f6: movzx eax, r9b
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x180d69730: movzx ecx, cl
    *(bytes<0>*)<sym> = t707;
    *(bytes<0>*)<sym> = t708;

    // 0x180d6975d: mov qword ptr [r10 + 0xc0], r11
    *(uint8_t*)0x7fff001fef07 = t709;
    *(uint8_t*)0x7fff001fef06 = t710;
    *(uint8_t*)0x7fff001fef05 = t711;
    *(uint8_t*)0x7fff001fef04 = t712;
    *(uint8_t*)0x7fff001fef03 = t713;
    *(uint8_t*)0x7fff001fef02 = t714;
    *(uint8_t*)0x7fff001fef01 = t715;
    *(uint64_t*)0x7fff001fef00 = v7777;

    // 0x180d6977c: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t716;
    *(uint8_t*)0x7fff001fef0e = t717;
    *(uint8_t*)0x7fff001fef0d = t718;
    *(uint8_t*)0x7fff001fef0c = t719;
    *(uint8_t*)0x7fff001fef0b = t720;
    *(uint8_t*)0x7fff001fef0a = t721;
    *(uint8_t*)0x7fff001fef09 = t722;
    *(uint64_t*)0x7fff001fef08 = v7812;

    // 0x180d697ca: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t723;
    *(uint8_t*)0x7fff001fef36 = t724;
    *(uint8_t*)0x7fff001fef35 = t725;
    *(uint8_t*)0x7fff001fef34 = t726;
    *(uint8_t*)0x7fff001fef33 = t727;
    *(uint8_t*)0x7fff001fef32 = t728;
    *(uint8_t*)0x7fff001fef31 = t729;
    *(uint64_t*)0x7fff001fef30 = v7915;

    // 0x180d697f7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t730;
    *(uint8_t*)0x7fff001fedae = t731;
    *(uint8_t*)0x7fff001fedad = t732;
    *(uint8_t*)0x7fff001fedac = t733;
    *(uint8_t*)0x7fff001fedab = t734;
    *(uint8_t*)0x7fff001fedaa = t735;
    *(uint8_t*)0x7fff001feda9 = t736;
    *(uint64_t*)0x7fff001feda8 = v7966;

    // 0x180d69924: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t737;
    *(uint8_t*)0x7fff001fef66 = t738;
    *(uint8_t*)0x7fff001fef65 = t739;
    *(uint8_t*)0x7fff001fef64 = t740;
    *(uint8_t*)0x7fff001fef63 = t741;
    *(uint8_t*)0x7fff001fef62 = t742;
    *(uint8_t*)0x7fff001fef61 = t743;
    *(uint64_t*)0x7fff001fef60 = v8302;

    // 0x180d6992c: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v8284;

    // 0x180d69934: mov qword ptr [r12 + 0x148], r14
    *(uint64_t*)0x7fff001fef88 = v8292;

    // 0x180d69a1e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t744;
    *(uint8_t*)0x7fff001fefb6 = t745;
    *(uint8_t*)0x7fff001fefb5 = t746;
    *(uint8_t*)0x7fff001fefb4 = t747;
    *(uint8_t*)0x7fff001fefb3 = t748;
    *(uint8_t*)0x7fff001fefb2 = t749;
    *(uint8_t*)0x7fff001fefb1 = t750;
    *(uint64_t*)0x7fff001fefb0 = v8520;

    // 0x180d69a26: mov eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t555;

    // 0x180d69a2f: movzx ecx, al
    *(bytes<0>*)<sym> = t751;
    *(bytes<0>*)<sym> = t752;

    // 0x180d69a39: and eax, ecx
    *(bytes<0>*)<sym> = t753;

    // 0x180d69a61: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t754;
    *(uint8_t*)0x7fff001fefc6 = t755;
    *(uint8_t*)0x7fff001fefc5 = t756;
    *(uint8_t*)0x7fff001fefc4 = t757;
    *(uint8_t*)0x7fff001fefc3 = t758;
    *(uint8_t*)0x7fff001fefc2 = t759;
    *(uint8_t*)0x7fff001fefc1 = t760;
    *(uint64_t*)0x7fff001fefc0 = v8648;

    // 0x180d69a69: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t761;
    *(uint8_t*)0x7fff001fefce = t762;
    *(uint8_t*)0x7fff001fefcd = t763;
    *(uint8_t*)0x7fff001fefcc = t764;
    *(uint8_t*)0x7fff001fefcb = t765;
    *(uint8_t*)0x7fff001fefca = t766;
    *(uint8_t*)0x7fff001fefc9 = t767;
    *(uint64_t*)0x7fff001fefc8 = v8656;

    // 0x180d69aad: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t768;
    *(uint8_t*)0x7fff001fefde = t769;
    *(uint8_t*)0x7fff001fefdd = t770;
    *(uint8_t*)0x7fff001fefdc = t771;
    *(uint8_t*)0x7fff001fefdb = t772;
    *(uint8_t*)0x7fff001fefda = t773;
    *(uint8_t*)0x7fff001fefd9 = t774;
    *(uint64_t*)0x7fff001fefd8 = v8734;

    // 0x180d69ad0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8764;

    // 0x180d69b08: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8817;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t775;

    // 0x1803b0ef0: call 0x18004909a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x1803b0ef5;

    // 0x18004909a: push r15
    *(uint8_t*)0x7fff001feff7 = t776;
    *(uint8_t*)0x7fff001feff6 = t777;
    *(uint8_t*)0x7fff001feff5 = t778;
    *(uint8_t*)0x7fff001feff4 = t779;
    *(uint8_t*)0x7fff001feff3 = t780;
    *(uint8_t*)0x7fff001feff2 = t781;
    *(uint8_t*)0x7fff001feff1 = t782;
    *(uint64_t*)0x7fff001feff0 = v9010;

    // 0x18004909c: push r14
    *(uint8_t*)0x7fff001fefef = t783;
    *(uint8_t*)0x7fff001fefee = t784;
    *(uint8_t*)0x7fff001fefed = t785;
    *(uint8_t*)0x7fff001fefec = t786;
    *(uint8_t*)0x7fff001fefeb = t787;
    *(uint8_t*)0x7fff001fefea = t788;
    *(uint8_t*)0x7fff001fefe9 = t789;
    *(uint64_t*)0x7fff001fefe8 = v9014;

    // 0x18004909e: push r13
    *(uint8_t*)0x7fff001fefe7 = t790;
    *(uint8_t*)0x7fff001fefe6 = t791;
    *(uint8_t*)0x7fff001fefe5 = t792;
    *(uint8_t*)0x7fff001fefe4 = t793;
    *(uint8_t*)0x7fff001fefe3 = t794;
    *(uint8_t*)0x7fff001fefe2 = t795;
    *(uint8_t*)0x7fff001fefe1 = t796;
    *(uint64_t*)0x7fff001fefe0 = v9034;

    // 0x1800490a0: push r12
    *(uint64_t*)0x7fff001fefd8 = v9024;

    // 0x1800490a2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t797;
    *(uint8_t*)0x7fff001fefd6 = t798;
    *(uint8_t*)0x7fff001fefd5 = t799;
    *(uint8_t*)0x7fff001fefd4 = t800;
    *(uint8_t*)0x7fff001fefd3 = t801;
    *(uint8_t*)0x7fff001fefd2 = t802;
    *(uint8_t*)0x7fff001fefd1 = t803;
    *(uint64_t*)0x7fff001fefd0 = v9030;

    // 0x1800490a3: push rdi
    *(uint8_t*)0x7fff001fefcf = t804;
    *(uint8_t*)0x7fff001fefce = t805;
    *(uint8_t*)0x7fff001fefcd = t806;
    *(uint8_t*)0x7fff001fefcc = t807;
    *(uint8_t*)0x7fff001fefcb = t808;
    *(uint8_t*)0x7fff001fefca = t809;
    *(uint8_t*)0x7fff001fefc9 = t810;
    *(uint64_t*)0x7fff001fefc8 = v8988;

    // 0x1800490a4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t811;
    *(uint8_t*)0x7fff001fefc6 = t812;
    *(uint8_t*)0x7fff001fefc5 = t813;
    *(uint8_t*)0x7fff001fefc4 = t814;
    *(uint8_t*)0x7fff001fefc3 = t815;
    *(uint8_t*)0x7fff001fefc2 = t816;
    *(uint8_t*)0x7fff001fefc1 = t817;
    *(uint64_t*)0x7fff001fefc0 = v9044;

    // 0x1800490a5: push rbx
    *(uint8_t*)0x7fff001fefbf = t818;
    *(uint8_t*)0x7fff001fefbe = t819;
    *(uint8_t*)0x7fff001fefbd = t820;
    *(uint8_t*)0x7fff001fefbc = t821;
    *(uint8_t*)0x7fff001fefbb = t822;
    *(uint8_t*)0x7fff001fefba = t823;
    *(uint8_t*)0x7fff001fefb9 = t824;
    *(uint64_t*)0x7fff001fefb8 = v9022;

    // 0x1800490ad: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fef5f = t825;
    *(uint8_t*)0x7fff001fef5e = t826;
    *(uint8_t*)0x7fff001fef5d = t827;
    *(uint8_t*)0x7fff001fef5c = t828;
    *(uint8_t*)0x7fff001fef5b = t829;
    *(uint8_t*)0x7fff001fef5a = t830;
    *(uint8_t*)0x7fff001fef59 = t831;
    *(uint64_t*)0x7fff001fef58 = v9004;

    // 0x180049102: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fef47 = t832;
    *(uint8_t*)0x7fff001fef46 = t833;
    *(uint8_t*)0x7fff001fef45 = t834;
    *(uint8_t*)0x7fff001fef44 = t835;
    *(uint8_t*)0x7fff001fef43 = t836;
    *(uint8_t*)0x7fff001fef42 = t837;
    *(uint8_t*)0x7fff001fef41 = t838;
    *(uint64_t*)0x7fff001fef40 = v9245;

    // 0x180049111: mov qword ptr [rsp + 0x20], r9
    *(uint8_t*)0x7fff001fef37 = t839;
    *(uint8_t*)0x7fff001fef36 = t840;
    *(uint8_t*)0x7fff001fef35 = t841;
    *(uint8_t*)0x7fff001fef34 = t842;
    *(uint8_t*)0x7fff001fef33 = t843;
    *(uint8_t*)0x7fff001fef32 = t844;
    *(uint8_t*)0x7fff001fef31 = t845;
    *(uint64_t*)0x7fff001fef30 = v9016;

    // 0x180049116: mov qword ptr [r9 + 0x18], r8
    *(uint8_t*)0x1f = t846;
    *(uint8_t*)0x1e = t847;
    *(uint8_t*)0x1d = t848;
    *(uint8_t*)0x1c = t849;
    *(uint8_t*)0x1b = t850;
    *(uint8_t*)0x1a = t851;
    *(uint8_t*)0x19 = t852;
    *(uint64_t*)0x18 = v9274;

    // 0x18004911a: mov qword ptr [rsp + 0x40], r11
    *(uint8_t*)0x7fff001fef57 = t853;
    *(uint8_t*)0x7fff001fef56 = t854;
    *(uint8_t*)0x7fff001fef55 = t855;
    *(uint8_t*)0x7fff001fef54 = t856;
    *(uint8_t*)0x7fff001fef53 = t857;
    *(uint8_t*)0x7fff001fef52 = t858;
    *(uint8_t*)0x7fff001fef51 = t859;
    *(uint64_t*)0x7fff001fef50 = v9182;

    // 0x18004911f: test r11, r11
    *(bytes<0>*)<sym> = v9182;

    // 0x1803b0efd: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x1803b0f02;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t860;
    *(uint8_t*)0x7fff001fee4e = t861;
    *(uint8_t*)0x7fff001fee4d = t862;
    *(uint8_t*)0x7fff001fee4c = t863;
    *(uint8_t*)0x7fff001fee4b = t864;
    *(uint8_t*)0x7fff001fee4a = t865;
    *(uint8_t*)0x7fff001fee49 = t866;
    *(uint64_t*)0x7fff001fee48 = v9339;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t867;
    *(uint8_t*)0x7fff001fee36 = t868;
    *(uint8_t*)0x7fff001fee35 = t869;
    *(uint8_t*)0x7fff001fee34 = t870;
    *(uint8_t*)0x7fff001fee33 = t871;
    *(uint8_t*)0x7fff001fee32 = t872;
    *(uint8_t*)0x7fff001fee31 = t873;
    *(uint64_t*)0x7fff001fee30 = v9323;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9408;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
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
    *(uint8_t*)0x7fff001fee7f = t846;
    *(uint8_t*)0x7fff001fee7e = t847;
    *(uint8_t*)0x7fff001fee7d = t848;
    *(uint8_t*)0x7fff001fee7c = t849;
    *(uint8_t*)0x7fff001fee7b = t850;
    *(uint8_t*)0x7fff001fee7a = t851;
    *(uint8_t*)0x7fff001fee79 = t852;
    *(uint64_t*)0x7fff001fee78 = v9274;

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
    *(uint8_t*)0x7fff001fee2f = t874;
    *(uint8_t*)0x7fff001fee2e = t875;
    *(uint8_t*)0x7fff001fee2d = t876;
    *(uint8_t*)0x7fff001fee2c = t877;
    *(uint8_t*)0x7fff001fee2b = t878;
    *(uint8_t*)0x7fff001fee2a = t879;
    *(uint8_t*)0x7fff001fee29 = t880;
    *(uint64_t*)0x7fff001fee28 = v9422;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t881;
    *(uint8_t*)0x7fff001fee26 = t882;
    *(uint8_t*)0x7fff001fee25 = t883;
    *(uint8_t*)0x7fff001fee24 = t884;
    *(uint8_t*)0x7fff001fee23 = t885;
    *(uint8_t*)0x7fff001fee22 = t886;
    *(uint8_t*)0x7fff001fee21 = t887;
    *(uint64_t*)0x7fff001fee20 = v9333;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9533;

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
    *(uint8_t*)0x7fff001feebf = t832;
    *(uint8_t*)0x7fff001feebe = t833;
    *(uint8_t*)0x7fff001feebd = t834;
    *(uint8_t*)0x7fff001feebc = t835;
    *(uint8_t*)0x7fff001feebb = t836;
    *(uint8_t*)0x7fff001feeba = t837;
    *(uint8_t*)0x7fff001feeb9 = t838;
    *(uint64_t*)0x7fff001feeb8 = v9245;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t888;
    *(uint8_t*)0x7fff001feec6 = t889;
    *(uint8_t*)0x7fff001feec5 = t890;
    *(uint8_t*)0x7fff001feec4 = t891;
    *(uint8_t*)0x7fff001feec3 = t892;
    *(uint8_t*)0x7fff001feec2 = t893;
    *(uint8_t*)0x7fff001feec1 = t894;
    *(uint64_t*)0x7fff001feec0 = v9230;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t853;
    *(uint8_t*)0x7fff001feece = t854;
    *(uint8_t*)0x7fff001feecd = t855;
    *(uint8_t*)0x7fff001feecc = t856;
    *(uint8_t*)0x7fff001feecb = t857;
    *(uint8_t*)0x7fff001feeca = t858;
    *(uint8_t*)0x7fff001feec9 = t859;
    *(uint64_t*)0x7fff001feec8 = v9182;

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
    *(uint8_t*)0x7fff001feee7 = t895;
    *(uint8_t*)0x7fff001feee6 = t896;
    *(uint8_t*)0x7fff001feee5 = t897;
    *(uint8_t*)0x7fff001feee4 = t898;
    *(uint8_t*)0x7fff001feee3 = t899;
    *(uint8_t*)0x7fff001feee2 = t900;
    *(uint8_t*)0x7fff001feee1 = t901;
    *(uint64_t*)0x7fff001feee0 = v9354;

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
    *(uint8_t*)0x7fff001feeff = t902;
    *(uint8_t*)0x7fff001feefe = t903;
    *(uint8_t*)0x7fff001feefd = t904;
    *(uint8_t*)0x7fff001feefc = t905;
    *(uint8_t*)0x7fff001feefb = t906;
    *(uint8_t*)0x7fff001feefa = t907;
    *(uint8_t*)0x7fff001feef9 = t908;
    *(uint64_t*)0x7fff001feef8 = v9351;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t909;
    *(uint8_t*)0x7fff001fee36 = t910;
    *(uint8_t*)0x7fff001fee35 = t911;
    *(uint8_t*)0x7fff001fee34 = t912;
    *(uint8_t*)0x7fff001fee33 = t913;
    *(uint8_t*)0x7fff001fee32 = t914;
    *(uint8_t*)0x7fff001fee31 = t915;
    *(uint64_t*)0x7fff001fee30 = v9549;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9697;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t839;
    *(uint8_t*)0x7fff001fef0e = t840;
    *(uint8_t*)0x7fff001fef0d = t841;
    *(uint8_t*)0x7fff001fef0c = t842;
    *(uint8_t*)0x7fff001fef0b = t843;
    *(uint8_t*)0x7fff001fef0a = t844;
    *(uint8_t*)0x7fff001fef09 = t845;
    *(uint64_t*)0x7fff001fef08 = v9016;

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
    *(uint8_t*)0x7fff001fef37 = t916;
    *(uint8_t*)0x7fff001fef36 = t917;
    *(uint8_t*)0x7fff001fef35 = t918;
    *(uint8_t*)0x7fff001fef34 = t919;
    *(uint8_t*)0x7fff001fef33 = t920;
    *(uint8_t*)0x7fff001fef32 = t921;
    *(uint8_t*)0x7fff001fef31 = t922;
    *(uint64_t*)0x7fff001fef30 = v9546;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9345;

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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t923;
    *(uint8_t*)0x7fff001fef66 = t924;
    *(uint8_t*)0x7fff001fef65 = t925;
    *(uint8_t*)0x7fff001fef64 = t926;
    *(uint8_t*)0x7fff001fef63 = t927;
    *(uint8_t*)0x7fff001fef62 = t928;
    *(uint8_t*)0x7fff001fef61 = t929;
    *(uint64_t*)0x7fff001fef60 = v9342;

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
    *(uint8_t*)0x7fff001fef7f = t930;
    *(uint8_t*)0x7fff001fef7e = t931;
    *(uint8_t*)0x7fff001fef7d = t932;
    *(uint8_t*)0x7fff001fef7c = t933;
    *(uint8_t*)0x7fff001fef7b = t934;
    *(uint8_t*)0x7fff001fef7a = t935;
    *(uint8_t*)0x7fff001fef79 = t936;
    *(uint64_t*)0x7fff001fef78 = v9348;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefb7 = t937;
    *(uint8_t*)0x7fff001fefb6 = t938;
    *(uint8_t*)0x7fff001fefb5 = t939;
    *(uint8_t*)0x7fff001fefb4 = t940;
    *(uint8_t*)0x7fff001fefb3 = t941;
    *(uint8_t*)0x7fff001fefb2 = t942;
    *(uint8_t*)0x7fff001fefb1 = t943;
    *(uint64_t*)0x7fff001fefb0 = v9710;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t944;
    *(uint8_t*)0x7fff001fefbe = t945;
    *(uint8_t*)0x7fff001fefbd = t946;
    *(uint8_t*)0x7fff001fefbc = t947;
    *(uint8_t*)0x7fff001fefbb = t948;
    *(uint8_t*)0x7fff001fefba = t949;
    *(uint8_t*)0x7fff001fefb9 = t950;
    *(uint64_t*)0x7fff001fefb8 = v9336;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = v8676;
    *(uint8_t*)0x7fff001fefce = v8677;
    *(uint8_t*)0x7fff001fefcd = v8678;
    *(uint8_t*)0x7fff001fefcc = v8679;
    *(uint8_t*)0x7fff001fefcb = v8680;
    *(uint8_t*)0x7fff001fefca = v8681;
    *(uint8_t*)0x7fff001fefc9 = v8682;
    *(uint8_t*)0x7fff001fefc7 = v8665;
    *(uint8_t*)0x7fff001fefc6 = v8666;
    *(uint8_t*)0x7fff001fefc5 = v8667;
    *(uint8_t*)0x7fff001fefc4 = v8668;
    *(uint8_t*)0x7fff001fefc3 = v8669;
    *(uint8_t*)0x7fff001fefc2 = v8670;
    *(uint8_t*)0x7fff001fefc1 = v8671;
    *(uint128_t*)0x7fff001fefc0 = v9046;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t951;
    *(uint8_t*)0x7fff001fefd6 = t952;
    *(uint8_t*)0x7fff001fefd5 = t953;
    *(uint8_t*)0x7fff001fefd4 = t954;
    *(uint8_t*)0x7fff001fefd3 = t955;
    *(uint8_t*)0x7fff001fefd2 = t956;
    *(uint8_t*)0x7fff001fefd1 = t957;
    *(uint64_t*)0x7fff001fefd0 = v9188;

    // 0x1803b0f0c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9976;

    // 0x180a7d55b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd6;
    *(uint8_t*)0x7fff001fee46 = 0x3d;
    *(uint8_t*)0x7fff001fee45 = 0xef;
    *(uint8_t*)0x7fff001fee44 = 0x17;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0xc8;
    *(uint8_t*)0x7fff001fee41 = 0x8c;
    *(uint64_t*)0x7fff001fee40 = v10009;

    // 0x180a7d569: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x81;
    *(uint8_t*)0x7fff001fefde = 0xd4;
    *(uint8_t*)0x7fff001fefdd = 0xb4;
    *(uint8_t*)0x7fff001fefdc = 0x63;
    *(uint8_t*)0x7fff001fefdb = 0x3d;
    *(uint8_t*)0x7fff001fefda = 0x11;
    *(uint8_t*)0x7fff001fefd9 = 0xbb;
    *(uint64_t*)0x7fff001fefd8 = v10028;

    // 0x180a7d57e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x13;
    *(uint8_t*)0x7fff001fefe6 = 0x7b;
    *(uint8_t*)0x7fff001fefe5 = 0x46;
    *(uint8_t*)0x7fff001fefe4 = 0xd1;
    *(uint8_t*)0x7fff001fefe3 = 0xcc;
    *(uint8_t*)0x7fff001fefe2 = 0x19;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v10043;

    // 0x181029b57: push rbp
    *(uint8_t*)0x7fff001fee37 = t944;
    *(uint8_t*)0x7fff001fee36 = t945;
    *(uint8_t*)0x7fff001fee35 = t946;
    *(uint8_t*)0x7fff001fee34 = t947;
    *(uint8_t*)0x7fff001fee33 = t948;
    *(uint8_t*)0x7fff001fee32 = t949;
    *(uint8_t*)0x7fff001fee31 = t950;
    *(uint64_t*)0x7fff001fee30 = v9336;

    // 0x181029b66: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0xd6;
    *(uint8_t*)0x7fff001fea16 = 0x3d;
    *(uint8_t*)0x7fff001fea15 = 0xef;
    *(uint8_t*)0x7fff001fea14 = 0x17;
    *(uint8_t*)0x7fff001fea13 = 0xeb;
    *(uint8_t*)0x7fff001fea12 = 0xc8;
    *(uint8_t*)0x7fff001fea11 = 0x8c;
    *(uint64_t*)0x7fff001fea10 = v10104;

    // 0x181029b72: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t958;
    *(uint8_t*)0x7fff001fec96 = t959;
    *(uint8_t*)0x7fff001fec95 = t960;
    *(uint8_t*)0x7fff001fec94 = t961;
    *(uint8_t*)0x7fff001fec93 = t962;
    *(uint8_t*)0x7fff001fec92 = t963;
    *(uint8_t*)0x7fff001fec91 = t964;
    *(uint64_t*)0x7fff001fec90 = v10117;

    // 0x181029b7e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10130;

    // 0x181029b8a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10143;

    // 0x181029b96: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t965;
    *(uint8_t*)0x7fff001fec76 = t966;
    *(uint8_t*)0x7fff001fec75 = t967;
    *(uint8_t*)0x7fff001fec74 = t968;
    *(uint8_t*)0x7fff001fec73 = t969;
    *(uint8_t*)0x7fff001fec72 = t970;
    *(uint8_t*)0x7fff001fec71 = t971;
    *(uint64_t*)0x7fff001fec70 = v10156;

    // 0x181029bb7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x63e075f5ca1f3b0a;

    // 0x181029bd5: mov qword ptr [rbp - 0x638], r15
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x1;
    *(uint8_t*)0x7fff001fe7fb = 0x7f;
    *(uint8_t*)0x7fff001fe7fa = 0xff;
    *(uint8_t*)0x7fff001fe7f9 = 0xb6;
    *(uint64_t*)0x7fff001fe7f8 = v10169;

    // 0x181029be5: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v10216;

    // 0x181029c01: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t972;
    *(uint8_t*)0x7fff001feb1e = t973;
    *(uint8_t*)0x7fff001feb1d = t974;
    *(uint8_t*)0x7fff001feb1c = t975;
    *(uint8_t*)0x7fff001feb1b = t976;
    *(uint8_t*)0x7fff001feb1a = t977;
    *(uint8_t*)0x7fff001feb19 = t978;
    *(uint64_t*)0x7fff001feb18 = v10255;

    // 0x181029c14: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v10272;

    // 0x181029c23: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t979;
    *(uint8_t*)0x7fff001fed1e = t980;
    *(uint8_t*)0x7fff001fed1d = t981;
    *(uint8_t*)0x7fff001fed1c = t982;
    *(uint8_t*)0x7fff001fed1b = t983;
    *(uint8_t*)0x7fff001fed1a = t984;
    *(uint8_t*)0x7fff001fed19 = t985;
    *(uint64_t*)0x7fff001fed18 = v10285;

    // 0x181029c32: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10298;

    // 0x181029c41: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10311;

    // 0x181029c50: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = t986;
    *(uint8_t*)0x7fff001feb16 = t987;
    *(uint8_t*)0x7fff001feb15 = t988;
    *(uint8_t*)0x7fff001feb14 = t989;
    *(uint8_t*)0x7fff001feb13 = t990;
    *(uint8_t*)0x7fff001feb12 = t991;
    *(uint8_t*)0x7fff001feb11 = t992;
    *(uint64_t*)0x7fff001feb10 = v10324;

    // 0x181029c5f: mov qword ptr [rbp - 0x648], rax
    *(uint8_t*)0x7fff001fe7ef = t993;
    *(uint8_t*)0x7fff001fe7ee = t994;
    *(uint8_t*)0x7fff001fe7ed = t995;
    *(uint8_t*)0x7fff001fe7ec = t996;
    *(uint8_t*)0x7fff001fe7eb = t997;
    *(uint8_t*)0x7fff001fe7ea = t998;
    *(uint8_t*)0x7fff001fe7e9 = t999;
    *(uint64_t*)0x7fff001fe7e8 = v10337;

    // 0x181029c6e: mov qword ptr [rbp - 0x640], rax
    *(uint8_t*)0x7fff001fe7f7 = t1000;
    *(uint8_t*)0x7fff001fe7f6 = t1001;
    *(uint8_t*)0x7fff001fe7f5 = t1002;
    *(uint8_t*)0x7fff001fe7f4 = t1003;
    *(uint8_t*)0x7fff001fe7f3 = t1004;
    *(uint8_t*)0x7fff001fe7f2 = t1005;
    *(uint8_t*)0x7fff001fe7f1 = t1006;
    *(uint64_t*)0x7fff001fe7f0 = v10350;

    // 0x181029c7d: mov qword ptr [rbp - 0x618], r12
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x7f;
    *(uint8_t*)0x7fff001fe81c = 0xff;
    *(uint8_t*)0x7fff001fe81b = 0x0;
    *(uint8_t*)0x7fff001fe81a = 0x1f;
    *(uint8_t*)0x7fff001fe819 = 0xee;
    *(uint64_t*)0x7fff001fe818 = v9972;

    // 0x181029c84: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x81;
    *(uint8_t*)0x7fff001fecfe = 0xd4;
    *(uint8_t*)0x7fff001fecfd = 0xb4;
    *(uint8_t*)0x7fff001fecfc = 0x63;
    *(uint8_t*)0x7fff001fecfb = 0x3d;
    *(uint8_t*)0x7fff001fecfa = 0x11;
    *(uint8_t*)0x7fff001fecf9 = 0xbb;
    *(uint64_t*)0x7fff001fecf8 = v10363;

    // 0x181029d12: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10190;

    // 0x181029d42: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10567;

    // 0x181029d50: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v10587;

    // 0x181029d74: mov qword ptr [rbp - 0x418], rdx
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v10646;

    // 0x181029d8e: mov qword ptr [rbp - 0x400], rdx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v10689;

    // 0x181029dc0: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10748;

    // 0x181029de1: mov qword ptr [rbp - 0x630], rdx
    *(uint8_t*)0x7fff001fe807 = 0x0;
    *(uint8_t*)0x7fff001fe806 = 0x0;
    *(uint8_t*)0x7fff001fe805 = 0x0;
    *(uint8_t*)0x7fff001fe804 = 0x0;
    *(uint8_t*)0x7fff001fe803 = 0x0;
    *(uint8_t*)0x7fff001fe802 = 0x0;
    *(uint8_t*)0x7fff001fe801 = 0x0;
    *(uint64_t*)0x7fff001fe800 = v10786;

    // 0x181029e06: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x13;
    *(uint8_t*)0x7fff001fecee = 0x7b;
    *(uint8_t*)0x7fff001feced = 0x46;
    *(uint8_t*)0x7fff001fecec = 0xd1;
    *(uint8_t*)0x7fff001feceb = 0xcc;
    *(uint8_t*)0x7fff001fecea = 0x19;
    *(uint8_t*)0x7fff001fece9 = 0xe2;
    *(uint64_t*)0x7fff001fece8 = v10171;

    // 0x181029e10: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10844;

    // 0x181029e1e: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xfd;
    *(uint64_t*)0x7fff001fede0 = v10864;

    // 0x181029e5a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10935;

    // 0x181029ea5: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0xd;
    *(uint8_t*)0x7fff001febae = 0xde;
    *(uint8_t*)0x7fff001febad = 0x6c;
    *(uint8_t*)0x7fff001febac = 0xfb;
    *(uint8_t*)0x7fff001febab = 0x50;
    *(uint8_t*)0x7fff001febaa = 0x7a;
    *(uint8_t*)0x7fff001feba9 = 0x60;
    *(uint64_t*)0x7fff001feba8 = v11025;

    // 0x181029eb9: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0x80;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xe0;
    *(uint8_t*)0x7fff001fec99 = 0xf;
    *(uint64_t*)0x7fff001fec98 = v11046;

    // 0x181029ec3: mov qword ptr [rbp - 0x310], r14
    *(uint8_t*)0x7fff001feb27 = t1007;
    *(uint8_t*)0x7fff001feb26 = t1008;
    *(uint8_t*)0x7fff001feb25 = t1009;
    *(uint8_t*)0x7fff001feb24 = t1010;
    *(uint8_t*)0x7fff001feb23 = t1011;
    *(uint8_t*)0x7fff001feb22 = t1012;
    *(uint8_t*)0x7fff001feb21 = t1013;
    *(uint64_t*)0x7fff001feb20 = v11065;

    // 0x181029ed1: mov qword ptr [rbp - 0x410], rcx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v11086;

    // 0x181029ee0: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11106;

    // 0x181029ef4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181029efa: mov byte ptr [rbp - 0x278], bl
    *(uint8_t*)0x7fff001febb8 = 0x1;

    // 0x181029f10: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v10895;

    // 0x181029f3c: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v11124;

    // 0x181029f4d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181029f54: mov byte ptr [rbp - 0x280], r10b
    *(uint8_t*)0x7fff001febb0 = 0x1;

    // 0x181029f99: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181029f9f: mov byte ptr [rbp - 0x270], bl
    *(uint8_t*)0x7fff001febc0 = 0x1;

    // 0x181029fac: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v11334;

    // 0x181029fb3: mov qword ptr [rbp - 0x3f0], r11
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v10784;

    // 0x181029fc1: mov qword ptr [rbp - 0x3f8], rcx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v11365;

    // 0x181029fd9: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11408;

    // 0x181029ff3: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v11451;

    // 0x18102a03a: test r9b, r9b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102a044: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v11585;

    // 0x18102a04b: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102a062: mov qword ptr [rbp - 0x5c8], r10
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v11639;

    // 0x18102a08f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a0a1: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a0ab: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a0c7: mov qword ptr [rbp - 0x5c0], rcx
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x0;
    *(uint8_t*)0x7fff001fe873 = 0x0;
    *(uint8_t*)0x7fff001fe872 = 0x0;
    *(uint8_t*)0x7fff001fe871 = 0x0;
    *(uint64_t*)0x7fff001fe870 = v11805;

    // 0x18102a11b: mov qword ptr [rbp - 0x5a8], r8
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint64_t*)0x7fff001fe888 = v11913;

    // 0x18102a122: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102a129: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102a13e: mov qword ptr [rbp - 0x598], r11
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint64_t*)0x7fff001fe898 = v11976;

    // 0x18102a16b: test dil, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102a17d: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102a187: test cl, cl
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102a1a3: mov qword ptr [rbp - 0x588], rcx
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v12142;

    // 0x18102a20d: test r11b, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102a218: mov qword ptr [rbp - 0x5b0], r8
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint64_t*)0x7fff001fe880 = v12291;

    // 0x18102a21f: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102a232: mov qword ptr [rbp - 0x5a0], r11
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint64_t*)0x7fff001fe890 = v12343;

    // 0x18102a262: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102a26f: test r9b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102a27c: test r11b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102a29a: mov qword ptr [rbp - 0x590], rcx
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0x0;
    *(uint8_t*)0x7fff001fe8a2 = 0x0;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint64_t*)0x7fff001fe8a0 = v12504;

    // 0x18102a303: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x18102a30c: mov qword ptr [rbp - 0x328], r10
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v12544;

    // 0x18102a321: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18102a32d: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v12591;

    // 0x18102a338: mov qword ptr [rbp - 0x578], r9
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint64_t*)0x7fff001fe8b8 = v12688;

    // 0x18102a33f: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a346: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102a35b: mov qword ptr [rbp - 0x570], r11
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v12751;

    // 0x18102a3a7: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a3ae: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a3ba: test dil, dil
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102a3d7: mov qword ptr [rbp - 0x568], rcx
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v12949;

    // 0x18102a45c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe3740effbba93d62;

    // 0x18102a465: mov dword ptr [rbp - 0x100], edi
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x18102a475: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xb1;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12989;

    // 0x18102a4a0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x70;
    *(uint8_t*)0x7fff001fed8e = 0xac;
    *(uint8_t*)0x7fff001fed8d = 0x69;
    *(uint8_t*)0x7fff001fed8c = 0x25;
    *(uint64_t*)0x7fff001fed88 = v13074;

    // 0x18102a4b6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc318b981fbd53ddb;

    // 0x18102a4bf: mov dword ptr [rbp - 0xfc], edi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x18102a4fe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1fa89e9de999cbf4;

    // 0x18102a509: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x18102a52b: mov qword ptr [rbp - 0x628], rdx
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint64_t*)0x7fff001fe808 = v13356;

    // 0x18102a545: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a551: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a568: mov qword ptr [rbp - 0x620], rcx
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint64_t*)0x7fff001fe810 = v13464;

    // 0x18102a593: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a59e: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a5a8: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a5fb: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v13701;

    // 0x18102a618: mov dword ptr [rbp - 0x344], edx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x18102a61e: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a624: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a63c: mov dword ptr [rbp - 0x340], r11d
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x18102a660: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a672: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a677: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a68e: mov dword ptr [rbp - 0x33c], eax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x18102a6b9: mov dword ptr [rbp - 0x378], ecx
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint8_t*)0x7fff001feab8 = 0x0;
    *(uint32_t*)0x7fff001feab8 = 0x0;

    // 0x18102a6ea: mov byte ptr [rbp - 0xf4], dil
    *(uint8_t*)0x7fff001fed3c = 0x0;

    // 0x18102a6f1: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a6f8: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a70c: mov qword ptr [rbp - 0x3e8], r9
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v14144;

    // 0x18102a736: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a73b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a747: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a760: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x18102a7bf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14415;

    // 0x18102a7ce: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14442;

    // 0x18102a7e4: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14479;

    // 0x18102a7f8: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14508;

    // 0x18102a7ff: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a809: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18102a80f: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a823: mov dword ptr [rbp - 0xe8], r11d
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18102a847: mov qword ptr [rbp - 0x3e0], r8
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v12608;

    // 0x18102a852: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14654;

    // 0x18102a864: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14683;

    // 0x18102a868: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a86e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a879: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a897: mov dword ptr [rbp - 0x338], eax
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x18102a8eb: mov qword ptr [rbp - 0x528], r9
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v14909;

    // 0x18102a8f2: cmp dil, r9b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x18102a8f9: test sil, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102a910: mov qword ptr [rbp - 0x518], r11
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v14972;

    // 0x18102a93e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a94c: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a951: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a968: mov qword ptr [rbp - 0x500], rax
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint64_t*)0x7fff001fe930 = v15123;

    // 0x18102a9cb: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a9d6: mov qword ptr [rbp - 0x550], r9
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v15265;

    // 0x18102a9dd: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a9ee: mov qword ptr [rbp - 0x530], rdi
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v15317;

    // 0x18102aa1f: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aa28: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aa33: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aa4c: mov qword ptr [rbp - 0x510], rax
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = v15480;

    // 0x18102aa98: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v15571;

    // 0x18102aaad: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v15593;

    // 0x18102aacd: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v15646;

    // 0x18102aadb: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aae4: mov qword ptr [rbp - 0x560], rsi
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint64_t*)0x7fff001fe8d0 = v15682;

    // 0x18102aaeb: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aafd: mov qword ptr [rbp - 0x558], rsi
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint64_t*)0x7fff001fe8d8 = v15736;

    // 0x18102ab27: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v15796;

    // 0x18102ab3c: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v15825;

    // 0x18102ab4a: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ab52: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ab60: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ab79: mov qword ptr [rbp - 0x520], rax
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v15942;

    // 0x18102abab: mov qword ptr [rbp - 0x5f8], rcx
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v16004;

    // 0x18102abd8: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102abe2: mov byte ptr [rbp - 0x240], bl
    *(uint8_t*)0x7fff001febf0 = 0x0;

    // 0x18102abe8: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102abf9: mov qword ptr [rbp - 0x3d8], rsi
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v16135;

    // 0x18102ac27: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ac2f: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ac3d: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ac56: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v16301;

    // 0x18102acdb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfe4f3dd566673057;

    // 0x18102ace3: mov dword ptr [rbp - 0x364], ecx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x18102ad1e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xe;
    *(uint8_t*)0x7fff001fed56 = 0xef;
    *(uint8_t*)0x7fff001fed55 = 0xcb;
    *(uint8_t*)0x7fff001fed54 = 0xf5;
    *(uint64_t*)0x7fff001fed50 = v16426;

    // 0x18102ad31: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfdeb31a3fc495a65;

    // 0x18102ad39: mov dword ptr [rbp - 0x360], ecx
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x18102ad78: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe794b4a01f46ea;

    // 0x18102ad83: mov dword ptr [rbp - 0x35c], eax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x18102adab: mov qword ptr [rbp - 0x608], rax
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x0;
    *(uint8_t*)0x7fff001fe82c = 0x0;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x0;
    *(uint8_t*)0x7fff001fe829 = 0x0;
    *(uint64_t*)0x7fff001fe828 = v16708;

    // 0x18102adc8: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102add4: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ade7: mov qword ptr [rbp - 0x600], rax
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint64_t*)0x7fff001fe830 = v16808;

    // 0x18102ae0e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae1c: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae22: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae36: mov byte ptr [rbp - 0x47], bl
    *(uint8_t*)0x7fff001fede9 = 0x0;

    // 0x18102ae5f: mov qword ptr [rbp - 0x610], rax
    *(uint8_t*)0x7fff001fe827 = 0x0;
    *(uint8_t*)0x7fff001fe826 = 0x0;
    *(uint8_t*)0x7fff001fe825 = 0x0;
    *(uint8_t*)0x7fff001fe824 = 0x0;
    *(uint8_t*)0x7fff001fe823 = 0x0;
    *(uint8_t*)0x7fff001fe822 = 0x0;
    *(uint8_t*)0x7fff001fe821 = 0x0;
    *(uint64_t*)0x7fff001fe820 = v17013;

    // 0x18102ae6a: mov dword ptr [rbp - 0x260], esi
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x18102ae70: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae77: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae7d: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v17064;

    // 0x18102aeb0: mov dword ptr [rbp - 0x358], esi
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x18102aebd: mov dword ptr [rbp - 0x374], esi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint32_t*)0x7fff001feabc = 0x0;

    // 0x18102aece: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aed7: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aedf: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aef7: mov dword ptr [rbp - 0x354], eax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint32_t*)0x7fff001feadc = 0x0;

    // 0x18102af00: mov dword ptr [rbp - 0x370], eax
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x0;
    *(uint32_t*)0x7fff001feac0 = 0x0;

    // 0x18102af24: mov dword ptr [rbp - 0x368], ecx
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x0;
    *(uint32_t*)0x7fff001feac8 = 0x0;

    // 0x18102af4f: mov byte ptr [rbp - 0x3b], bl
    *(uint8_t*)0x7fff001fedf5 = 0x0;

    // 0x18102af52: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102af58: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102af70: mov qword ptr [rbp - 0x3c0], rsi
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v17465;

    // 0x18102af90: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102af98: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102afa3: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102afc1: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x18102afe2: mov dword ptr [rbp - 0x36c], ecx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint32_t*)0x7fff001feac4 = 0x0;

    // 0x18102affb: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b006: mov byte ptr [rbp - 0x238], cl
    *(uint8_t*)0x7fff001febf8 = 0x0;

    // 0x18102b00c: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b02f: mov qword ptr [rbp - 0x3c8], rsi
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v17788;

    // 0x18102b03e: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b051: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b059: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b07e: mov dword ptr [rbp - 0x18c], eax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x18102b0c6: mov qword ptr [rbp - 0x4e0], r8
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v18042;

    // 0x18102b0cd: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b0d4: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b0f3: mov qword ptr [rbp - 0x4d8], r8
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v18114;

    // 0x18102b116: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b11e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b129: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b14d: mov qword ptr [rbp - 0x4d0], rax
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v18280;

    // 0x18102b1a2: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b1ac: mov qword ptr [rbp - 0x4f8], r8
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v18415;

    // 0x18102b1b3: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b1d5: mov qword ptr [rbp - 0x4f0], r9
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v18478;

    // 0x18102b1f7: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b1fd: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b20b: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b231: mov qword ptr [rbp - 0x4e8], rax
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v18629;

    // 0x18102b24c: mov qword ptr [rbp - 0x5d8], rdx
    *(uint8_t*)0x7fff001fe85f = 0x0;
    *(uint8_t*)0x7fff001fe85e = 0x0;
    *(uint8_t*)0x7fff001fe85d = 0x0;
    *(uint8_t*)0x7fff001fe85c = 0x0;
    *(uint8_t*)0x7fff001fe85b = 0x0;
    *(uint8_t*)0x7fff001fe85a = 0x0;
    *(uint8_t*)0x7fff001fe859 = 0x0;
    *(uint64_t*)0x7fff001fe858 = v18666;

    // 0x18102b26c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b274: mov byte ptr [rbp - 0x39], dl
    *(uint8_t*)0x7fff001fedf7 = 0x0;

    // 0x18102b277: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b29f: mov qword ptr [rbp - 0x3b0], rsi
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v18788;

    // 0x18102b2b5: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b2c1: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b2cb: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b2f3: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v18940;

    // 0x18102b344: test dl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102b34e: mov qword ptr [rbp - 0x4b8], r8
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v19075;

    // 0x18102b355: cmp bl, r8b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x18102b378: mov qword ptr [rbp - 0x4b0], r9
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v19138;

    // 0x18102b396: test sil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102b3a8: cmp cl, al
    *(bytes<0>*)<sym> = 0xfd;

    // 0x18102b3ad: test r8b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102b3d1: mov qword ptr [rbp - 0x4a0], rax
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v19287;

    // 0x18102b449: cmp r8, rax
    *(bytes<0>*)<sym> = 0x440d1496bb9c762c;

    // 0x18102b451: mov dword ptr [rbp - 0x350], ecx
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x0;
    *(uint32_t*)0x7fff001feae0 = 0x0;

    // 0x18102b486: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x5b;
    *(uint8_t*)0x7fff001fedae = 0x2d;
    *(uint8_t*)0x7fff001fedad = 0x8;
    *(uint8_t*)0x7fff001fedac = 0x63;
    *(uint64_t*)0x7fff001feda8 = v19403;

    // 0x18102b499: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xee65c4fbc828b824;

    // 0x18102b4a2: mov dword ptr [rbp - 0x34c], ecx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint32_t*)0x7fff001feae4 = 0x0;

    // 0x18102b4eb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa10574db6c6d8826;

    // 0x18102b4f1: mov dword ptr [rbp - 0x348], edx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x18102b525: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v19689;

    // 0x18102b585: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v19785;

    // 0x18102b5c0: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v19855;

    // 0x18102b5fb: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v19925;

    // 0x18102b62c: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19687;

    // 0x18102b637: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v20004;

    // 0x18102b775: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20349;

    // 0x18102b781: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v20366;

    // 0x18102b78d: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v20383;

    // 0x18102b7b5: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20426;

    // 0x18102b7c1: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v20443;

    // 0x18102b7c9: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v20458;

    // 0x18102b813: cmp r12, rax
    *(bytes<0>*)<sym> = t1014;

    // 0x18102b81e: and eax, r10d
    *(bytes<0>*)<sym> = t1015;

    // 0x18102b821: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t1016;
    *(uint8_t*)0x7fff001fecb6 = t1017;
    *(uint8_t*)0x7fff001fecb5 = t1018;
    *(uint8_t*)0x7fff001fecb4 = t1019;
    *(uint8_t*)0x7fff001fecb3 = t1020;
    *(uint8_t*)0x7fff001fecb2 = t1021;
    *(uint8_t*)0x7fff001fecb1 = t1022;
    *(uint64_t*)0x7fff001fecb0 = v20562;

    // 0x18102b839: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7bfdf2fe0c0b784e;

    // 0x18102b933: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v20868;

    // 0x18102b97d: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v20956;

    // 0x18102b98e: mov qword ptr [rbp - 0x5f0], rbx
    *(uint8_t*)0x7fff001fe847 = t1023;
    *(uint8_t*)0x7fff001fe846 = t1024;
    *(uint8_t*)0x7fff001fe845 = t1025;
    *(uint8_t*)0x7fff001fe844 = t1026;
    *(uint8_t*)0x7fff001fe843 = t1027;
    *(uint8_t*)0x7fff001fe842 = t1028;
    *(uint8_t*)0x7fff001fe841 = t1029;
    *(uint64_t*)0x7fff001fe840 = v20985;

    // 0x18102b9b9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x66a449668c57c380;

    // 0x18102ba76: mov r13d, ebx
    *(bytes<0>*)<sym> = t1030;

    // 0x18102ba90: mov qword ptr [rbp - 0x5b8], r8
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint64_t*)0x7fff001fe878 = v21276;

    // 0x18102ba9b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v21289;

    // 0x18102bab9: movdqu xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint8_t*)0x7fff001fea08 = 0x0;
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint128_t*)0x7fff001fea00 = 0x7e40614f;

    // 0x18102baee: mov dword ptr [rcx + rsi], r11d
    *(uint8_t*)0x7fff001fea03 = 0x17;
    *(uint8_t*)0x7fff001fea02 = 0xc5;
    *(uint8_t*)0x7fff001fea01 = 0xdc;
    *(uint32_t*)0x7fff001fea00 = 0x17c5dcef;

    // 0x18102bb09: cmp r9, rax
    *(bytes<0>*)<sym> = 0x78f244c2e6fd9358;

    // 0x18102bb25: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v21436;

    // 0x18102bbf5: mov qword ptr [rbp - 0x5e8], r8
    *(uint8_t*)0x7fff001fe84f = 0x46;
    *(uint8_t*)0x7fff001fe84e = 0x99;
    *(uint8_t*)0x7fff001fe84d = 0xde;
    *(uint8_t*)0x7fff001fe84c = 0xc4;
    *(uint8_t*)0x7fff001fe84b = 0xd8;
    *(uint8_t*)0x7fff001fe84a = 0x93;
    *(uint8_t*)0x7fff001fe849 = 0x7c;
    *(uint64_t*)0x7fff001fe848 = v21667;

    // 0x18102bc9c: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v21866;

    // 0x18102bd15: mov qword ptr [rbp - 0x5e0], r15
    *(uint8_t*)0x7fff001fe857 = 0x97;
    *(uint8_t*)0x7fff001fe856 = 0xa7;
    *(uint8_t*)0x7fff001fe855 = 0x8;
    *(uint8_t*)0x7fff001fe854 = 0x83;
    *(uint8_t*)0x7fff001fe853 = 0x20;
    *(uint8_t*)0x7fff001fe852 = 0xc8;
    *(uint8_t*)0x7fff001fe851 = 0x30;
    *(uint64_t*)0x7fff001fe850 = v22011;

    // 0x18102bd2c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf8279b2905a70841;

    // 0x18102bd32: mov byte ptr [rbp - 0x42], bl
    *(uint8_t*)0x7fff001fedee = 0x0;

    // 0x18102bd42: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x17;
    *(uint8_t*)0x7fff001fee02 = 0xc5;
    *(uint8_t*)0x7fff001fee01 = 0xdc;
    *(uint64_t*)0x7fff001fee00 = v21853;

    // 0x18102bd75: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1b7543c171a56e24;

    // 0x18102bd7c: mov byte ptr [rbp - 0x41], r14b
    *(uint8_t*)0x7fff001fedef = 0x0;

    // 0x18102bdbe: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xf67d0c0b75219872;

    // 0x18102bdf2: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v22279;

    // 0x18102be00: mov qword ptr [rbp - 0x5d0], rax
    *(uint8_t*)0x7fff001fe867 = t1031;
    *(uint8_t*)0x7fff001fe866 = t1032;
    *(uint8_t*)0x7fff001fe865 = t1033;
    *(uint8_t*)0x7fff001fe864 = t1034;
    *(uint8_t*)0x7fff001fe863 = t1035;
    *(uint8_t*)0x7fff001fe862 = t1036;
    *(uint8_t*)0x7fff001fe861 = t1037;
    *(uint64_t*)0x7fff001fe860 = v22301;

    // 0x18102be14: mov qword ptr [rbp - 0x290], r11
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v22324;

    // 0x18102be3e: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18102be56: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18102be62: test al, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102be6b: cmp al, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102be93: mov dword ptr [rbp - 0x20], esi
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18102bea4: mov dword ptr [rbp - 0x50], r9d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18102beaf: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102beb9: test cl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102bec5: test dl, dl
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102bf4c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x96a694e1efff6f07;

    // 0x18102bf53: mov byte ptr [rbp - 0x45], r9b
    *(uint8_t*)0x7fff001fedeb = 0x0;

    // 0x18102bf90: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7ec9d6860679fa2a;

    // 0x18102bf96: mov byte ptr [rbp - 0x46], bl
    *(uint8_t*)0x7fff001fedea = 0x0;

    // 0x18102bfd2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x205e6a7ba9c008c6;

    // 0x18102bfe8: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18102bffe: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x18102c016: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22408;

    // 0x18102c020: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18102c026: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x7e;
    *(uint8_t*)0x7fff001fed72 = 0x40;
    *(uint8_t*)0x7fff001fed71 = 0x61;
    *(uint64_t*)0x7fff001fed70 = v22373;

    // 0x18102c03c: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v23114;

    // 0x18102c049: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x17;
    *(uint8_t*)0x7fff001fee2a = 0xc5;
    *(uint8_t*)0x7fff001fee29 = 0xdc;
    *(uint64_t*)0x7fff001fee28 = v22395;

    // 0x18102c050: test sil, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102c05b: cmp r8b, cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x18102c082: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18102c095: mov dword ptr [rbp - 0x88], r11d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18102c0a3: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102c0aa: test r9b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102c0b8: test dl, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102c1d6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v23662;

    // 0x18102c1e2: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23682;

    // 0x18102c1f2: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x18102c20f: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x18102c22d: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18102c243: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v23822;

    // 0x18102c256: cmp bl, dl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x18102c25b: test dil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102c283: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18102c296: mov dword ptr [rbp - 0x108], r10d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x18102c2a4: test sil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102c2b6: cmp cl, r9b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x18102c2bc: test dil, 7
    *(bytes<0>*)<sym> = 0x7;
```
