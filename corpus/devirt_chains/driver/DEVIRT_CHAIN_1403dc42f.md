# Devirtualized pseudocode — chain driver_1403dc42f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dc42f` |
| seed | `0x2b9bfcd4a514d2cb` |
| insns_emulated | `4000` |
| expected_insns | `1426` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048b59` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1381 |
| raw mem_writes | 6436 |
| stmts after lifting | 2985 |
| constant-only writes before fold | 1481 |
| constant-only writes after fold  | 1481 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 941 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048b5b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3664 - v3027)
    t3 = (v3896 >> 0xb)
    t4 = (v3915 - v3898)
    t5 = (v3941 + v3922)
    t6 = (v4101 & v3405)
    t7 = (v4099 - v4103)
    t8 = (v5307 - v5309)
    t9 = (v5311 + v5298)
   t10 = (v5327 + v5319)
   t11 = (v5390 ^ v5386)
   t12 = (v5392 * v5386)
   t13 = (v5403 >> 0x3c)
   t14 = (v5412 >> 0x20)
   t15 = (v5414 >> (zext<64>(extract<7:0>(v5405)) & 0x3f))
   t16 = (v5421 ^ v5399)
   t17 = (v5452 * v5386)
   t18 = (v5465 ^ v5463)
   t19 = (v5467 * v5463)
   t20 = (v5478 >> 0x3c)
   t21 = (v5487 >> 0x20)
   t22 = (v5489 >> (zext<64>(extract<7:0>(v5480)) & 0x3f))
   t23 = (v5496 ^ v5474)
   t24 = (v5503 * v5463)
   t25 = (v5510 ^ v5459)
   t26 = (v5523 ^ v5521)
   t27 = (v5525 * v5521)
   t28 = (v5536 >> 0x3c)
   t29 = (v5545 >> 0x20)
   t30 = (v5547 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
   t31 = (v5561 ^ v5514)
   t32 = (v5554 ^ v5532)
   t33 = (v5570 * v5521)
   t34 = (v5577 ^ v5459)
   t35 = (v5588 ^ v5581)
   t36 = (v5590 | v5563)
   t37 = (v5606 ^ v5604)
   t38 = (v5608 * v5604)
   t39 = (v5619 >> 0x3c)
   t40 = (v5628 >> 0x20)
   t41 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t42 = (v5637 ^ v5615)
   t43 = (v5644 * v5604)
   t44 = (v5651 ^ v5459)
   t45 = (v5662 ^ v5655)
   t46 = (v5664 | v5597)
   t47 = zext<?>(v5738)
   t48 = concat(0x0, ((v5734 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5745)
   t50 = (v5768 ^ v5766)
   t51 = (v5770 * v5766)
   t52 = (v5781 >> 0x3c)
   t53 = (v5790 >> 0x20)
   t54 = (v5792 >> (zext<64>(extract<7:0>(v5783)) & 0x3f))
   t55 = (v5799 ^ v5777)
   t56 = (v5806 * v5766)
   t57 = (v5813 ^ v5459)
   t58 = (v5843 - v5835)
   t59 = (v5853 + v5845)
   t60 = (v5855 * v5753)
   t61 = (v5871 ^ v5867)
   t62 = (v5873 * v5867)
   t63 = (v5884 >> 0x3c)
   t64 = (v5893 >> 0x20)
   t65 = (v5895 >> (zext<64>(extract<7:0>(v5886)) & 0x3f))
   t66 = (v5863 + v5835)
   t67 = (v5902 ^ v5880)
   t68 = (v5917 * v5867)
   t69 = (v5930 ^ v5928)
   t70 = (v5932 * v5928)
   t71 = (v5943 >> 0x3c)
   t72 = (v5952 >> 0x20)
   t73 = (v5954 >> (zext<64>(extract<7:0>(v5945)) & 0x3f))
   t74 = (v5961 ^ v5939)
   t75 = (v5968 * v5928)
   t76 = (v5924 ^ v5975)
   t77 = (v5986 ^ v5979)
   t78 = (v6010 ^ v6008)
   t79 = (v6012 * v6008)
   t80 = (v6023 >> 0x3c)
   t81 = (v6032 >> 0x20)
   t82 = (v6034 >> (zext<64>(extract<7:0>(v6025)) & 0x3f))
   t83 = (v6041 ^ v6019)
   t84 = (v6048 * v6008)
   t85 = (v6055 ^ v5975)
   t86 = (v6066 ^ v6059)
   t87 = (v6097 - v5909)
   t88 = (v6124 | v6068)
   t89 = concat(0x0, ((v6131 == 1) ? 0x1 : 0x0))
   t90 = (v6144 ^ v6142)
   t91 = (v6148 * v6142)
   t92 = (v6159 >> 0x3c)
   t93 = (v6168 >> 0x20)
   t94 = (v6170 >> (zext<64>(extract<7:0>(v6161)) & 0x3f))
   t95 = (v6177 ^ v6155)
   t96 = (v6184 * v6142)
   t97 = (v6191 ^ v5975)
   t98 = (v6202 ^ v6195)
   t99 = concat(0x0, ((v6209 == 1) ? 0x1 : 0x0))
  t100 = (v6248 ^ v6246)
  t101 = (v6250 * v6246)
  t102 = (v6261 >> 0x3c)
  t103 = (v6270 >> 0x20)
  t104 = (v6272 >> (zext<64>(extract<7:0>(v6263)) & 0x3f))
  t105 = (v6279 ^ v6257)
  t106 = (v6286 * v6246)
  t107 = (v6293 ^ v5975)
  t108 = (v6315 - v5909)
  t109 = (v6333 + v6325)
  t110 = (v6347 ^ v6343)
  t111 = (v6349 * v6343)
  t112 = (v6360 >> 0x3c)
  t113 = (v6369 >> 0x20)
  t114 = (v6371 >> (zext<64>(extract<7:0>(v6362)) & 0x3f))
  t115 = (v6387 ^ v6385)
  t116 = (v6391 * v6385)
  t117 = (v6402 >> 0x3c)
  t118 = (v6411 >> 0x20)
  t119 = (v6413 >> (zext<64>(extract<7:0>(v6404)) & 0x3f))
  t120 = (v6378 ^ v6356)
  t121 = (v6427 * v6343)
  t122 = (v6420 ^ v6398)
  t123 = (v6438 * v6385)
  t124 = (v6445 ^ v6434)
  t125 = (v6456 ^ v6449)
  t126 = (v6467 ^ v6465)
  t127 = (v6469 * v6465)
  t128 = (v6480 >> 0x3c)
  t129 = (v6489 >> 0x20)
  t130 = (v6491 >> (zext<64>(extract<7:0>(v6482)) & 0x3f))
  t131 = (v6498 ^ v6476)
  t132 = (v6505 * v6465)
  t133 = (v6512 ^ v6434)
  t134 = (v6523 ^ v6516)
  t135 = (v6557 - v6549)
  t136 = (v6525 | v6458)
  t137 = concat(0x7edbac, ((v6589 == 1) ? 0x1 : 0x0))
  t138 = (v6602 ^ v6600)
  t139 = (v6617 * v6600)
  t140 = (v6628 >> 0x3c)
  t141 = (v6637 >> 0x20)
  t142 = (v6639 >> (zext<64>(extract<7:0>(v6630)) & 0x3f))
  t143 = (v6646 ^ v6624)
  t144 = (v6653 * v6600)
  t145 = (v6660 ^ v6434)
  t146 = concat(0x0, ((v6686 == 1) ? 0x1 : 0x0))
  t147 = (v6694 ^ v6692)
  t148 = (v6696 * v6692)
  t149 = (v6707 >> 0x3c)
  t150 = (v6716 >> 0x20)
  t151 = (v6718 >> (zext<64>(extract<7:0>(v6709)) & 0x3f))
  t152 = (v6725 ^ v6703)
  t153 = (v6752 * v6692)
  t154 = (v6759 ^ v6434)
  t155 = (v6781 - v5909)
  t156 = (v6815 + v6807)
  t157 = (v6549 + v2792)
  t158 = (v6841 + v6833)
  t159 = zext<?>(v6876)
  t160 = zext<?>(v6879)
  t161 = zext<?>(v6887)
  t162 = zext<?>(v6896)
  t163 = zext<?>(v6901)
  t164 = zext<?>(v6912)
  t165 = zext<?>(v6925)
  t166 = zext<?>(v6933)
  t167 = zext<?>(v6942)
  t168 = zext<?>(v6945)
  t169 = zext<?>(v6956)
  t170 = zext<?>(v6965)
  t171 = zext<?>(v6970)
  t172 = zext<?>(v6985)
  t173 = zext<?>(v7004)
  t174 = zext<?>(v7012)
  t175 = concat(0x0, ((v7031 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7056)
  t178 = zext<?>(v7059)
  t179 = (v7068 << 0x1f)
  t180 = (v7013 | v7070)
  t181 = zext<?>(v7084)
  t182 = zext<?>(v7087)
  t183 = concat(0x0, ((v7104 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v7123)
  t185 = (v7132 >> 0x1e)
  t186 = zext<?>(v7154)
  t187 = zext<?>(v7157)
  t188 = zext<?>(v7167)
  t189 = zext<?>(v7176)
  t190 = concat(0x0, (((~(v7194) & ~(v7198)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7202)
  t192 = zext<?>(v7220)
  t193 = concat(extract<63:8>(v7221), ((v7228 == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, (((v7031 == 1) ? 0x1 : 0x0) & ((v7228 == 1) ? 0x1 : 0x0)))
  t195 = (v7134 >> 0x1f)
  t196 = zext<?>(v7257)
  t197 = concat(extract<63:8>(v7060), (((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v7275)
  t199 = zext<?>(v7284)
  t200 = zext<?>(v7293)
  t201 = concat(extract<63:8>(v7124), ((v7308 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, ((((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0) & ((v7308 == 1) ? 0x1 : 0x0)))
  t203 = concat(0x0, (((((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0) & ((v7308 == 1) ? 0x1 : 0x0)) | (((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0)))
  t204 = concat(0x0, ((((v7031 == 1) ? 0x1 : 0x0) & ((v7228 == 1) ? 0x1 : 0x0)) - (((((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0) & ((v7308 == 1) ? 0x1 : 0x0)) | (((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0))))
  t205 = zext<?>(v7335)
  t206 = (v7336 << 0x3e)
  t207 = (v7077 & v7345)
  t208 = (v7347 | v7338)
  t209 = (v7884 - v7354)
  t210 = -(v7900)
  t211 = (v7928 - v7900)
  t212 = (v7930 - v7924)
  t213 = (v7920 - v7924)
  t214 = (v7924 + v7900)
  t215 = (v7938 * v8009)
  t216 = (v7946 - v8016)
  t217 = (v7954 + v8016)
  t218 = (v8105 * v8101)
  t219 = (v8093 + v8107)
  t220 = (v8119 * v8103)
  t221 = (v8125 * v8103)
  t222 = (v8121 + v8136)
  t223 = (v8132 - v8136)
  t224 = (v8148 * v8158)
  t225 = (v8176 + v8140)
  t226 = (v8199 - v8201)
  t227 = (v8203 * v8225)
  t228 = (v8232 + v8201)
  t229 = (v8255 | v6068)
  t230 = concat(extract<63:8>(v7998), 0x1)
  t231 = (v8257 | v5988)
  t232 = concat(extract<63:8>(v8292), ((v8297 == 0) ? 0x1 : 0x0))
  t233 = concat(extract<63:8>(v8292), (((v8297 == 0) ? 0x1 : 0x0) | 0x1))
  t234 = concat(extract<63:8>(v8292), ((((v8297 == 0) ? 0x1 : 0x0) | 0x1) & 0x33))
  t235 = zext<?>(v8316)
  t236 = (v8326 * v8275)
  t237 = (v8349 + v8335)
  t238 = (v8385 - v8378)
  t239 = (v8395 + v8387)
  t240 = (v8397 * v8225)
  t241 = (v8407 + v8415)
  t242 = (v8873 | v5712)
  t243 = (v8865 * v8882)
  t244 = (v8889 + v8863)
  t245 = (v8901 - v8903)
  t246 = (v8905 * v8225)
  t247 = (v8913 + v8903)
  t248 = zext<?>(v8946)
  t249 = zext<?>(v8949)
  t250 = zext<?>(v8959)
  t251 = zext<?>(v8977)
  t252 = zext<?>(v8990)
  t253 = zext<?>(v9001)
  t254 = zext<?>(v9004)
  t255 = (v9005 << 0x1f)
  t256 = (v9022 | v9015)
  t257 = zext<?>(v9031)
  t258 = zext<?>(v9039)
  t259 = (v9049 >> 0x3e)
  t260 = (v9047 >> 0x3d)
  t261 = zext<?>(v9065)
  t262 = zext<?>(v9074)
  t263 = concat(0x7fffff, ((v9088 == 1) ? 0x1 : 0x0))
  t264 = concat(extract<63:8>(v9092), ((((~(v7194) & ~(v7198)) == 1) ? 0x1 : 0x0) & ((v9088 == 1) ? 0x1 : 0x0)))
  t265 = concat(0x7fffff, (((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0))
  t266 = concat(0x7fffff, ((((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0) | ((((~(v7194) & ~(v7198)) == 1) ? 0x1 : 0x0) & ((v9088 == 1) ? 0x1 : 0x0))))
  t267 = concat(0x7fffff, (((((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0) | ((((~(v7194) & ~(v7198)) == 1) ? 0x1 : 0x0) & ((v9088 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9058)))
  t268 = concat(extract<63:8>(v9051), (extract<7:0>(v9051) + zext<?>(v9128)))
  t269 = concat(0x7fffff, ~((((((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0) | ((((~(v7194) & ~(v7198)) == 1) ? 0x1 : 0x0) & ((v9088 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9058))))
  t270 = concat(0x7fffff, (~((((((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0) | ((((~(v7194) & ~(v7198)) == 1) ? 0x1 : 0x0) & ((v9088 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9058))) + (extract<7:0>(v9051) + zext<?>(v9128))))
  t271 = (v9254 & v9256)
  t272 = zext<?>(v9266)
  t273 = (v9267 << 0x3e)
  t274 = (v9258 | v9269)
  t275 = (v9276 >> 0xa)
  t276 = (v9299 * v9301)
  t277 = (v9303 - v9292)
  t278 = (v9285 - v9319)
  t279 = (v9335 + v9327)
  t280 = (v9349 - v9319)
  t281 = (v9351 - v9345)
  t282 = (v9359 * v8158)
  t283 = (v9345 + v9319)
  t284 = (v9371 + v9367)
  t285 = (v9395 * v5746)
  t286 = (v9389 + v9403)
  t287 = (v9415 - v9407)
  t288 = (v9425 + v9417)
  t289 = (v9403 + v9391)
  t290 = -(v9407)
  t291 = (v9463 - v9455)
  t292 = (v9499 ^ v9495)
  t293 = (v9501 * v9495)
  t294 = (v9512 >> 0x3c)
  t295 = (v9521 >> 0x20)
  t296 = (v9523 >> (zext<64>(extract<7:0>(v9514)) & 0x3f))
  t297 = (v9537 + v9487)
  t298 = (v9497 ^ v9547)
  t299 = (v9549 * v9547)
  t300 = (v9560 >> 0x3c)
  t301 = (v9569 >> 0x20)
  t302 = (v9571 >> (zext<64>(extract<7:0>(v9562)) & 0x3f))
  t303 = (v9530 ^ v9508)
  t304 = (v9585 * v9495)
  t305 = (v9578 ^ v9556)
  t306 = (v9596 * v9547)
  t307 = (v9603 ^ v9592)
  t308 = (v9614 ^ v9607)
  t309 = (v9623 + v9616)
  t310 = (v9637 & v9633)
  t311 = (v9625 + v9635)
  t312 = (v9646 & v9633)
  t313 = (v9635 >> 0x25)
  t314 = (v9625 >> 0x25)
  t315 = zext<?>(v9683)
  t316 = (v9684 << 0x25)
  t317 = (v9705 + v9648)
  t318 = (v9443 - v9387)
  t319 = (v9712 + v9720)
  t320 = (v9760 + v9752)
  t321 = (v9786 + v9778)
  t322 = (v9823 - v9821)
  t323 = (v9833 + v9825)
  t324 = (v9857 - v9821)
  t325 = (v9883 + v9875)
  t326 = (v9885 + v6763)
  t327 = (v9901 + v9387)
  t328 = (v9919 + v9911)
  t329 = (v9982 * v5746)
  t330 = (v9972 - v9990)
  t331 = (v10002 + v9994)
  t332 = (v10024 + v10016)
  t333 = (v10046 + v10038)
  t334 = (v10068 + v10060)
  t335 = (v10082 + v9990)
  t336 = (v10130 + v10122)
  t337 = (v10132 + v6855)
  t338 = (v10385 * v10383)
  t339 = (v10391 >> 0x20)
  t340 = (v10400 >> 0x3c)
  t341 = (v10393 >> (zext<64>(extract<7:0>(v10402)) & 0x3f))
  t342 = (v10409 ^ v10387)
  t343 = (v10416 * v10383)
  t344 = (v10423 ^ v10377)
  t345 = (v10434 * v10427)
  t346 = (v10440 ^ v10436)
  t347 = (v10442 * v10375)
  t348 = (v10453 * v10427)
  t349 = -(v10455)
  t350 = (v10471 * v10427)
  t351 = -(v10473)
  t352 = (v10489 * v10427)
  t353 = (v10495 ^ v10377)
  t354 = (v10497 ^ v10491)
  t355 = (v10379 * v10427)
  t356 = (v10531 - v10527)
  t357 = extract<63:56>(v2048)
  t358 = extract<55:48>(v2048)
  t359 = extract<47:40>(v2048)
  t360 = extract<39:32>(v2048)
  t361 = extract<31:24>(v2048)
  t362 = extract<23:16>(v2048)
  t363 = extract<15:8>(v2048)
  t364 = extract<63:56>(v2050)
  t365 = extract<55:48>(v2050)
  t366 = extract<47:40>(v2050)
  t367 = extract<39:32>(v2050)
  t368 = extract<31:24>(v2050)
  t369 = extract<23:16>(v2050)
  t370 = extract<15:8>(v2050)
  t371 = extract<63:56>(v2054)
  t372 = extract<55:48>(v2054)
  t373 = extract<47:40>(v2054)
  t374 = extract<39:32>(v2054)
  t375 = extract<31:24>(v2054)
  t376 = extract<23:16>(v2054)
  t377 = extract<15:8>(v2054)
  t378 = extract<63:56>(v2058)
  t379 = extract<55:48>(v2058)
  t380 = extract<47:40>(v2058)
  t381 = extract<39:32>(v2058)
  t382 = extract<31:24>(v2058)
  t383 = extract<23:16>(v2058)
  t384 = extract<15:8>(v2058)
  t385 = extract<63:56>(v2056)
  t386 = extract<55:48>(v2056)
  t387 = extract<47:40>(v2056)
  t388 = extract<39:32>(v2056)
  t389 = extract<31:24>(v2056)
  t390 = extract<23:16>(v2056)
  t391 = extract<15:8>(v2056)
  t392 = extract<63:56>(v2051)
  t393 = extract<55:48>(v2051)
  t394 = extract<47:40>(v2051)
  t395 = extract<39:32>(v2051)
  t396 = extract<31:24>(v2051)
  t397 = extract<23:16>(v2051)
  t398 = extract<15:8>(v2051)
  t399 = extract<63:56>(v2053)
  t400 = extract<55:48>(v2053)
  t401 = extract<47:40>(v2053)
  t402 = extract<39:32>(v2053)
  t403 = extract<31:24>(v2053)
  t404 = extract<23:16>(v2053)
  t405 = extract<15:8>(v2053)
  t406 = extract<63:56>(v2055)
  t407 = extract<55:48>(v2055)
  t408 = extract<47:40>(v2055)
  t409 = extract<39:32>(v2055)
  t410 = extract<31:24>(v2055)
  t411 = extract<23:16>(v2055)
  t412 = extract<15:8>(v2055)
  t413 = extract<63:56>(v2057)
  t414 = extract<55:48>(v2057)
  t415 = extract<47:40>(v2057)
  t416 = extract<39:32>(v2057)
  t417 = extract<31:24>(v2057)
  t418 = extract<23:16>(v2057)
  t419 = extract<15:8>(v2057)
  t420 = extract<63:56>(v2403)
  t421 = extract<55:48>(v2403)
  t422 = extract<47:40>(v2403)
  t423 = extract<39:32>(v2403)
  t424 = extract<31:24>(v2403)
  t425 = extract<23:16>(v2403)
  t426 = extract<15:8>(v2403)
  t427 = extract<63:56>(v2059)
  t428 = extract<55:48>(v2059)
  t429 = extract<47:40>(v2059)
  t430 = extract<39:32>(v2059)
  t431 = extract<31:24>(v2059)
  t432 = extract<23:16>(v2059)
  t433 = extract<15:8>(v2059)
  t434 = extract<63:56>(v2049)
  t435 = extract<55:48>(v2049)
  t436 = extract<47:40>(v2049)
  t437 = extract<39:32>(v2049)
  t438 = extract<31:24>(v2049)
  t439 = extract<23:16>(v2049)
  t440 = extract<15:8>(v2049)
  t441 = extract<63:56>(v2805)
  t442 = extract<55:48>(v2805)
  t443 = extract<47:40>(v2805)
  t444 = extract<39:32>(v2805)
  t445 = extract<31:24>(v2805)
  t446 = extract<23:16>(v2805)
  t447 = extract<15:8>(v2805)
  t448 = extract<63:56>(v2818)
  t449 = extract<55:48>(v2818)
  t450 = extract<47:40>(v2818)
  t451 = extract<39:32>(v2818)
  t452 = extract<31:24>(v2818)
  t453 = extract<23:16>(v2818)
  t454 = extract<15:8>(v2818)
  t455 = extract<63:56>(v2986)
  t456 = extract<55:48>(v2986)
  t457 = extract<47:40>(v2986)
  t458 = extract<39:32>(v2986)
  t459 = extract<31:24>(v2986)
  t460 = extract<23:16>(v2986)
  t461 = extract<15:8>(v2986)
  t462 = extract<63:56>(v3001)
  t463 = extract<55:48>(v3001)
  t464 = extract<47:40>(v3001)
  t465 = extract<39:32>(v3001)
  t466 = extract<31:24>(v3001)
  t467 = extract<23:16>(v3001)
  t468 = extract<15:8>(v3001)
  t469 = extract<63:56>(v3029)
  t470 = extract<55:48>(v3029)
  t471 = extract<47:40>(v3029)
  t472 = extract<39:32>(v3029)
  t473 = extract<31:24>(v3029)
  t474 = extract<23:16>(v3029)
  t475 = extract<15:8>(v3029)
  t476 = extract<63:56>(v3042)
  t477 = extract<55:48>(v3042)
  t478 = extract<47:40>(v3042)
  t479 = extract<39:32>(v3042)
  t480 = extract<31:24>(v3042)
  t481 = extract<23:16>(v3042)
  t482 = extract<15:8>(v3042)
  t483 = extract<63:56>(v3055)
  t484 = extract<55:48>(v3055)
  t485 = extract<47:40>(v3055)
  t486 = extract<39:32>(v3055)
  t487 = extract<31:24>(v3055)
  t488 = extract<23:16>(v3055)
  t489 = extract<15:8>(v3055)
  t490 = extract<63:56>(v3027)
  t491 = extract<55:48>(v3027)
  t492 = extract<47:40>(v3027)
  t493 = extract<39:32>(v3027)
  t494 = extract<31:24>(v3027)
  t495 = extract<23:16>(v3027)
  t496 = extract<15:8>(v3027)
  t497 = extract<63:56>(v2984)
  t498 = extract<55:48>(v2984)
  t499 = extract<47:40>(v2984)
  t500 = extract<39:32>(v2984)
  t501 = extract<31:24>(v2984)
  t502 = extract<23:16>(v2984)
  t503 = extract<15:8>(v2984)
  t504 = extract<63:56>(v3546)
  t505 = extract<55:48>(v3546)
  t506 = extract<47:40>(v3546)
  t507 = extract<39:32>(v3546)
  t508 = extract<31:24>(v3546)
  t509 = extract<23:16>(v3546)
  t510 = extract<15:8>(v3546)
  t511 = extract<63:56>(v3678)
  t512 = extract<55:48>(v3678)
  t513 = extract<47:40>(v3678)
  t514 = extract<39:32>(v3678)
  t515 = extract<31:24>(v3678)
  t516 = extract<23:16>(v3678)
  t517 = extract<15:8>(v3678)
  t518 = extract<63:56>(v3898)
  t519 = extract<55:48>(v3898)
  t520 = extract<47:40>(v3898)
  t521 = extract<39:32>(v3898)
  t522 = extract<31:24>(v3898)
  t523 = extract<23:16>(v3898)
  t524 = extract<15:8>(v3898)
  t525 = extract<63:56>(v4103)
  t526 = extract<55:48>(v4103)
  t527 = extract<47:40>(v4103)
  t528 = extract<39:32>(v4103)
  t529 = extract<31:24>(v4103)
  t530 = extract<23:16>(v4103)
  t531 = extract<15:8>(v4103)
  t532 = extract<63:56>(v4463)
  t533 = extract<55:48>(v4463)
  t534 = extract<47:40>(v4463)
  t535 = extract<39:32>(v4463)
  t536 = extract<31:24>(v4463)
  t537 = extract<23:16>(v4463)
  t538 = extract<15:8>(v4463)
  t539 = extract<63:56>(v4144)
  t540 = extract<55:48>(v4144)
  t541 = extract<47:40>(v4144)
  t542 = extract<39:32>(v4144)
  t543 = extract<31:24>(v4144)
  t544 = extract<23:16>(v4144)
  t545 = extract<15:8>(v4144)
  t546 = extract<63:56>(v4189)
  t547 = extract<55:48>(v4189)
  t548 = extract<47:40>(v4189)
  t549 = extract<39:32>(v4189)
  t550 = extract<31:24>(v4189)
  t551 = extract<23:16>(v4189)
  t552 = extract<15:8>(v4189)
  t553 = zext<?>(v3556)
  t554 = (extract<31:0>(v5743) & 0x1)
  t555 = extract<63:56>(v5746)
  t556 = extract<55:48>(v5746)
  t557 = extract<47:40>(v5746)
  t558 = extract<39:32>(v5746)
  t559 = extract<31:24>(v5745)
  t560 = extract<23:16>(v5745)
  t561 = extract<15:8>(v5745)
  t562 = extract<63:56>(v5817)
  t563 = extract<55:48>(v5817)
  t564 = extract<47:40>(v5817)
  t565 = extract<39:32>(v5817)
  t566 = extract<31:24>(v5817)
  t567 = extract<23:16>(v5817)
  t568 = extract<15:8>(v5817)
  t569 = extract<63:56>(v5988)
  t570 = extract<55:48>(v5988)
  t571 = extract<47:40>(v5988)
  t572 = extract<39:32>(v5988)
  t573 = extract<31:24>(v5988)
  t574 = extract<23:16>(v5988)
  t575 = extract<15:8>(v5988)
  t576 = extract<63:56>(v6068)
  t577 = extract<55:48>(v6068)
  t578 = extract<47:40>(v6068)
  t579 = extract<39:32>(v6068)
  t580 = extract<31:24>(v6068)
  t581 = extract<23:16>(v6068)
  t582 = extract<15:8>(v6068)
  t583 = extract<63:56>(v6204)
  t584 = extract<55:48>(v6204)
  t585 = extract<47:40>(v6204)
  t586 = extract<39:32>(v6204)
  t587 = extract<31:24>(v6204)
  t588 = extract<23:16>(v6204)
  t589 = extract<15:8>(v6204)
  t590 = extract<63:56>(v6297)
  t591 = extract<55:48>(v6297)
  t592 = extract<47:40>(v6297)
  t593 = extract<39:32>(v6297)
  t594 = extract<31:24>(v6297)
  t595 = extract<23:16>(v6297)
  t596 = extract<15:8>(v6297)
  t597 = extract<63:56>(v6389)
  t598 = extract<55:48>(v6389)
  t599 = extract<47:40>(v6389)
  t600 = extract<39:32>(v6389)
  t601 = extract<31:24>(v5738)
  t602 = extract<23:16>(v5738)
  t603 = extract<15:8>(v5738)
  t604 = (v6664 - v6671)
  t605 = extract<63:56>(v6763)
  t606 = extract<55:48>(v6763)
  t607 = extract<47:40>(v6763)
  t608 = extract<39:32>(v6763)
  t609 = extract<31:24>(v6763)
  t610 = extract<23:16>(v6763)
  t611 = extract<15:8>(v6763)
  t612 = extract<63:56>(v6855)
  t613 = extract<55:48>(v6855)
  t614 = extract<47:40>(v6855)
  t615 = extract<39:32>(v6855)
  t616 = extract<31:24>(v6855)
  t617 = extract<23:16>(v6855)
  t618 = extract<15:8>(v6855)
  t619 = extract<31:0>(v6874)
  t620 = (v6876 & 0x5bd9e32)
  t621 = (v6879 + v6879)
  t622 = (v6896 - v6887)
  t623 = (v6901 + 0x45bd9e32)
  t624 = (v6912 | 0x3ff)
  t625 = -(v6887)
  t626 = extract<31:0>((v6899 + v6934))
  t627 = (v6942 + 0x45bda231)
  t628 = (v6945 - v6925)
  t629 = extract<31:0>(v6899)
  t630 = (v6965 & 0x7fffffff)
  t631 = extract<31:24>(v6970)
  t632 = extract<23:16>(v6970)
  t633 = extract<15:8>(v6970)
  t634 = extract<7:0>(v6970)
  t635 = (v6912 & 0x7fffffff)
  t636 = extract<63:56>(v6986)
  t637 = extract<55:48>(v6986)
  t638 = extract<47:40>(v6986)
  t639 = extract<39:32>(v6986)
  t640 = extract<31:24>(v6985)
  t641 = extract<23:16>(v6985)
  t642 = extract<15:8>(v6985)
  t643 = (v6945 & 0x7fffffff)
  t644 = (v6956 & 0x7fffffff)
  t645 = (v7004 - 0x3ff)
  t646 = (v7012 - v7004)
  t647 = extract<31:0>(v7037)
  t648 = (v7056 - extract<31:0>(v7054))
  t649 = extract<31:0>((v6899 + v6910))
  t650 = (v7084 & 0x7fffffff)
  t651 = (v7087 - 0x45bd9e32)
  t652 = extract<31:24>(v7087)
  t653 = extract<23:16>(v7087)
  t654 = extract<15:8>(v7087)
  t655 = extract<7:0>(v7087)
  t656 = (extract<31:0>(v7119) + zext<?>(v7121))
  t657 = extract<63:56>(v7136)
  t658 = extract<55:48>(v7136)
  t659 = extract<47:40>(v7136)
  t660 = extract<39:32>(v7136)
  t661 = extract<31:24>(v7136)
  t662 = extract<23:16>(v7136)
  t663 = extract<15:8>(v7136)
  t664 = extract<31:0>(v7136)
  t665 = (v7154 & 0x3)
  t666 = (v7123 - v7157)
  t667 = (v7167 + extract<31:0>(v7037))
  t668 = (v6985 - v7087)
  t669 = (v7176 - extract<31:0>(v7200))
  t670 = (((~(v7194) & ~(v7198)) == 1) ? 0x1 : 0x0)
  t671 = extract<31:0>(v7200)
  t672 = ~(v7202)
  t673 = (v7220 & 0x7fffffff)
  t674 = extract<63:56>(v7239)
  t675 = extract<55:48>(v7239)
  t676 = extract<47:40>(v7239)
  t677 = extract<39:32>(v7239)
  t678 = extract<31:24>(v7239)
  t679 = extract<23:16>(v7239)
  t680 = extract<15:8>(v7239)
  t681 = (v7202 + 0x1)
  t682 = (v7059 - v7257)
  t683 = (v7157 - v7123)
  t684 = (v7275 + extract<31:0>(v7200))
  t685 = (v7284 - extract<31:0>(v7054))
  t686 = (v7293 - 0x1)
  t687 = ((((v7031 == 1) ? 0x1 : 0x0) & ((v7228 == 1) ? 0x1 : 0x0)) - (((((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0) & ((v7308 == 1) ? 0x1 : 0x0)) | (((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0)))
  t688 = zext<?>(v7334)
  t689 = extract<63:56>(v8009)
  t690 = extract<55:48>(v8009)
  t691 = extract<47:40>(v8009)
  t692 = extract<39:32>(v8009)
  t693 = extract<63:56>(v8053)
  t694 = extract<55:48>(v8053)
  t695 = extract<47:40>(v8053)
  t696 = extract<39:32>(v8053)
  t697 = extract<31:24>(v8053)
  t698 = extract<23:16>(v8053)
  t699 = extract<15:8>(v8053)
  t700 = extract<63:56>(v8158)
  t701 = extract<55:48>(v8158)
  t702 = extract<47:40>(v8158)
  t703 = extract<39:32>(v8158)
  t704 = extract<63:56>(v8180)
  t705 = extract<55:48>(v8180)
  t706 = extract<47:40>(v8180)
  t707 = extract<39:32>(v8180)
  t708 = extract<31:24>(v8180)
  t709 = extract<23:16>(v8180)
  t710 = extract<15:8>(v8180)
  t711 = extract<63:56>(v8236)
  t712 = extract<55:48>(v8236)
  t713 = extract<47:40>(v8236)
  t714 = extract<39:32>(v8236)
  t715 = extract<31:24>(v8236)
  t716 = extract<23:16>(v8236)
  t717 = extract<15:8>(v8236)
  t718 = ((((v8297 == 0) ? 0x1 : 0x0) | 0x1) & 0x33)
  t719 = zext<?>(v8315)
  t720 = extract<63:56>(v8357)
  t721 = extract<55:48>(v8357)
  t722 = extract<47:40>(v8357)
  t723 = extract<39:32>(v8357)
  t724 = extract<31:24>(v8357)
  t725 = extract<23:16>(v8357)
  t726 = extract<15:8>(v8357)
  t727 = extract<63:56>(v8419)
  t728 = extract<55:48>(v8419)
  t729 = extract<47:40>(v8419)
  t730 = extract<39:32>(v8419)
  t731 = extract<31:24>(v8419)
  t732 = extract<23:16>(v8419)
  t733 = extract<15:8>(v8419)
  t734 = extract<31:0>(v8944)
  t735 = (v8946 & 0x7fffffff)
  t736 = (extract<31:0>(v8957) & 0x437f2773)
  t737 = (v7087 - v6970)
  t738 = ((extract<31:0>(v8944) + 0x61bf93b9) + zext<?>(v8971))
  t739 = (v8977 - v8959)
  t740 = (v8990 - v9001)
  t741 = (v9004 & 0x7fffffff)
  t742 = (v8977 & 0x7fffffff)
  t743 = (v8959 + v9001)
  t744 = -(v9065)
  t745 = (v9074 & 0x7fffffff)
  t746 = (v9031 - v9039)
  t747 = (v9039 - v8949)
  t748 = extract<63:56>(v9136)
  t749 = extract<55:48>(v9136)
  t750 = extract<47:40>(v9136)
  t751 = extract<39:32>(v9136)
  t752 = extract<31:24>(v9136)
  t753 = extract<23:16>(v9136)
  t754 = extract<15:8>(v9136)
  t755 = extract<63:56>(v9149)
  t756 = extract<55:48>(v9149)
  t757 = extract<47:40>(v9149)
  t758 = extract<39:32>(v9149)
  t759 = extract<31:24>(v9149)
  t760 = extract<23:16>(v9149)
  t761 = extract<15:8>(v9149)
  t762 = extract<63:56>(v9162)
  t763 = extract<55:48>(v9162)
  t764 = extract<47:40>(v9162)
  t765 = extract<39:32>(v9162)
  t766 = extract<31:24>(v9162)
  t767 = extract<23:16>(v9162)
  t768 = extract<15:8>(v9162)
  t769 = extract<63:56>(v9175)
  t770 = extract<55:48>(v9175)
  t771 = extract<47:40>(v9175)
  t772 = extract<39:32>(v9175)
  t773 = extract<31:24>(v9175)
  t774 = extract<23:16>(v9175)
  t775 = extract<15:8>(v9175)
  t776 = extract<63:56>(v9188)
  t777 = extract<55:48>(v9188)
  t778 = extract<47:40>(v9188)
  t779 = extract<39:32>(v9188)
  t780 = extract<31:24>(v9188)
  t781 = extract<23:16>(v9188)
  t782 = extract<15:8>(v9188)
  t783 = extract<63:56>(v9201)
  t784 = extract<55:48>(v9201)
  t785 = extract<47:40>(v9201)
  t786 = extract<39:32>(v9201)
  t787 = extract<31:24>(v9201)
  t788 = extract<23:16>(v9201)
  t789 = extract<15:8>(v9201)
  t790 = extract<63:56>(v8893)
  t791 = extract<55:48>(v8893)
  t792 = extract<47:40>(v8893)
  t793 = extract<39:32>(v8893)
  t794 = extract<31:24>(v8893)
  t795 = extract<23:16>(v8893)
  t796 = extract<15:8>(v8893)
  t797 = extract<63:56>(v8917)
  t798 = extract<55:48>(v8917)
  t799 = extract<47:40>(v8917)
  t800 = extract<39:32>(v8917)
  t801 = extract<31:24>(v8917)
  t802 = extract<23:16>(v8917)
  t803 = extract<15:8>(v8917)
  t804 = (~((((((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0) | ((((~(v7194) & ~(v7198)) == 1) ? 0x1 : 0x0) & ((v9088 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9058))) + (extract<7:0>(v9051) + zext<?>(v9128)))
  t805 = zext<?>(v9265)
  t806 = (v9648 - v9639)
  t807 = ((extract<31:0>(v9668) + extract<31:0>(v9661)) + zext<?>(v9677))
  t808 = extract<63:56>(v9379)
  t809 = extract<55:48>(v9379)
  t810 = extract<47:40>(v9379)
  t811 = extract<39:32>(v9379)
  t812 = extract<31:24>(v9379)
  t813 = extract<23:16>(v9379)
  t814 = extract<15:8>(v9379)
  t815 = extract<63:56>(v9802)
  t816 = extract<55:48>(v9802)
  t817 = extract<47:40>(v9802)
  t818 = extract<39:32>(v9802)
  t819 = extract<31:24>(v9802)
  t820 = extract<23:16>(v9802)
  t821 = extract<15:8>(v9802)
  t822 = extract<63:56>(v9933)
  t823 = extract<55:48>(v9933)
  t824 = extract<47:40>(v9933)
  t825 = extract<39:32>(v9933)
  t826 = extract<31:24>(v9933)
  t827 = extract<23:16>(v9933)
  t828 = extract<15:8>(v9933)
  t829 = extract<63:56>(v10212)
  t830 = extract<55:48>(v10212)
  t831 = extract<47:40>(v10212)
  t832 = extract<39:32>(v10212)
  t833 = extract<31:24>(v10212)
  t834 = extract<23:16>(v10212)
  t835 = extract<15:8>(v10212)
  t836 = extract<63:56>(v10188)
  t837 = extract<55:48>(v10188)
  t838 = extract<47:40>(v10188)
  t839 = extract<39:32>(v10188)
  t840 = extract<31:24>(v10188)
  t841 = extract<23:16>(v10188)
  t842 = extract<15:8>(v10188)
  t843 = extract<63:56>(v10210)
  t844 = extract<55:48>(v10210)
  t845 = extract<47:40>(v10210)
  t846 = extract<39:32>(v10210)
  t847 = extract<31:24>(v10210)
  t848 = extract<23:16>(v10210)
  t849 = extract<15:8>(v10210)
  t850 = extract<63:56>(v10196)
  t851 = extract<55:48>(v10196)
  t852 = extract<47:40>(v10196)
  t853 = extract<39:32>(v10196)
  t854 = extract<31:24>(v10196)
  t855 = extract<23:16>(v10196)
  t856 = extract<15:8>(v10196)
  t857 = extract<63:56>(v10228)
  t858 = extract<55:48>(v10228)
  t859 = extract<47:40>(v10228)
  t860 = extract<39:32>(v10228)
  t861 = extract<31:24>(v10228)
  t862 = extract<23:16>(v10228)
  t863 = extract<15:8>(v10228)
  t864 = extract<63:56>(v10218)
  t865 = extract<55:48>(v10218)
  t866 = extract<47:40>(v10218)
  t867 = extract<39:32>(v10218)
  t868 = extract<31:24>(v10218)
  t869 = extract<23:16>(v10218)
  t870 = extract<15:8>(v10218)
  t871 = extract<63:56>(v10226)
  t872 = extract<55:48>(v10226)
  t873 = extract<47:40>(v10226)
  t874 = extract<39:32>(v10226)
  t875 = extract<31:24>(v10226)
  t876 = extract<23:16>(v10226)
  t877 = extract<15:8>(v10226)
  t878 = extract<63:56>(v10232)
  t879 = extract<55:48>(v10232)
  t880 = extract<47:40>(v10232)
  t881 = extract<39:32>(v10232)
  t882 = extract<31:24>(v10232)
  t883 = extract<23:16>(v10232)
  t884 = extract<15:8>(v10232)
  t885 = extract<7:0>(v10533)
  t886 = (0x2 * extract<7:0>(v10533))
  t887 = (0x3 * extract<7:0>(v10533))
  t888 = (0x4 * extract<7:0>(v10533))
  t889 = (0x5 * extract<7:0>(v10533))
  t890 = (0x6 * extract<7:0>(v10533))
  t891 = (0x7 * extract<7:0>(v10533))
  t892 = (0x8 * extract<7:0>(v10533))
  t893 = (0x9 * extract<7:0>(v10533))
  t894 = (0xa * extract<7:0>(v10533))
  t895 = (0xb * extract<7:0>(v10533))
  t896 = (0xc * extract<7:0>(v10533))
  t897 = (0xd * extract<7:0>(v10533))
  t898 = (0xe * extract<7:0>(v10533))
  t899 = (0xf * extract<7:0>(v10533))
  t900 = (0x10 * extract<7:0>(v10533))
  t901 = (0x11 * extract<7:0>(v10533))
  t902 = (0x12 * extract<7:0>(v10533))
  t903 = (0x13 * extract<7:0>(v10533))
  t904 = (0x14 * extract<7:0>(v10533))
  t905 = (0x15 * extract<7:0>(v10533))
  t906 = (0x16 * extract<7:0>(v10533))
  t907 = (0x17 * extract<7:0>(v10533))
  t908 = (0x18 * extract<7:0>(v10533))
  t909 = (0x19 * extract<7:0>(v10533))
  t910 = (0x1a * extract<7:0>(v10533))
  t911 = (0x1b * extract<7:0>(v10533))
  t912 = (0x1c * extract<7:0>(v10533))
  t913 = (0x1d * extract<7:0>(v10533))
  t914 = (0x1e * extract<7:0>(v10533))
  t915 = (0x1f * extract<7:0>(v10533))
  t916 = (0x20 * extract<7:0>(v10533))
  t917 = (0x21 * extract<7:0>(v10533))
  t918 = (0x22 * extract<7:0>(v10533))
  t919 = (0x23 * extract<7:0>(v10533))
  t920 = (0x24 * extract<7:0>(v10533))
  t921 = (0x25 * extract<7:0>(v10533))
  t922 = (0x26 * extract<7:0>(v10533))
  t923 = (0x27 * extract<7:0>(v10533))
  t924 = (0x28 * extract<7:0>(v10533))
  t925 = (0x29 * extract<7:0>(v10533))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14158b9f5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407041a2: mov rbp, rsp
    rbp = v2770;

    // 0x1407041ac: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1407041b7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1407041c3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1407041cf: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1407041d7: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1407041ff: mov r8, rsi
    r8 = v2861;

    // 0x14070421c: mov r9, rsi
    r9 = v2893;

    // 0x140704227: mov rdi, rcx
    rdi = v2908;

    // 0x14070422d: mov rax, rdi
    rax = v2912;

    // 0x140704249: imul rsi, r9
    rsi = v2932;

    // 0x14070425a: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x14070425f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14070426b: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140704273: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14070427f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14070428e: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140704296: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1407042a5: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1407042b4: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1407042ff: setb bl
    rbx = t1;

    // 0x140704319: or r8, r15
    r8 = v3143;

    // 0x140704347: sub r8, rdx
    r8 = v3195;

    // 0x14070435a: add rsi, rdx
    rsi = v3221;

    // 0x140704361: add rsi, r9
    rsi = v3229;

    // 0x140704389: mov rsi, rcx
    rsi = v3273;

    // 0x14070439c: or bl, dil
    rbx = t1;

    // 0x1407043a2: imul r8, rsi
    r8 = v3293;

    // 0x1407043c7: mov r8, rcx
    r8 = v3273;

    // 0x1407043da: imul r9, rsi
    r9 = v3364;

    // 0x1407043f2: mov rbx, r13
    rbx = v2984;

    // 0x140704409: mov r8, rcx
    r8 = v3273;

    // 0x14070440c: mov r10, rcx
    r10 = v3273;

    // 0x14070441f: imul r9, rsi
    r9 = v3441;

    // 0x140704433: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2940;

    // 0x140704448: mov rdx, r10
    rdx = v3429;

    // 0x14070445f: imul r8, rsi
    r8 = v3516;

    // 0x140704473: mov r8, qword ptr [rbp - 0x80]
    r8 = v2986;

    // 0x14070447b: mov rcx, r14
    rcx = v2999;

    // 0x14070447e: mov r13, r14
    r13 = v2999;

    // 0x1407044a5: mov r9, qword ptr [rbp - 0x20]
    r9 = v2893;

    // 0x1407044a9: imul rsi, r9
    rsi = v3592;

    // 0x1407044d8: add r12, rsi
    r12 = v3602;

    // 0x1407044db: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3042;

    // 0x1407044e2: sub rdx, rax
    rdx = t2;

    // 0x1407044e9: add rdx, rax
    rdx = v3027;

    // 0x14070450d: imul rdx, r9
    rdx = v3716;

    // 0x140704535: add r14, rdx
    r14 = v3724;

    // 0x140704555: imul rax, r9
    rax = v3794;

    // 0x140704566: mov r9, r13
    r9 = v3561;

    // 0x140704597: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3029;

    // 0x14070459e: mov rsi, r8
    rsi = v3894;

    // 0x1407045a1: shr rsi, cl
    rsi = t3;

    // 0x1407045a4: add rdx, rax
    rdx = v3802;

    // 0x1407045b4: sub rax, rsi
    rax = t4;

    // 0x1407045c8: add r13, rax
    r13 = t5;

    // 0x1407045f4: add rax, rcx
    rax = v3982;

    // 0x140704627: mov rcx, rdi
    rcx = v3184;

    // 0x14070462e: mov rdi, r8
    rdi = v3894;

    // 0x140704631: mov rax, r8
    rax = v3894;

    // 0x140704634: and rax, rbx
    rax = t6;

    // 0x14070463e: sub rdi, rax
    rdi = t7;

    // 0x140704649: add rdi, rax
    rdi = v4103;

    // 0x140704666: add r13, rsi
    r13 = v3898;

    // 0x1407046b2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3070;

    // 0x140704730: mov rax, qword ptr [rbp - 0x58]
    rax = v3678;

    // 0x140704734: mov r11, qword ptr [rbp - 0x90]
    r11 = v4022;

    // 0x140704749: mov rax, qword ptr [rbp - 0x30]
    rax = v3070;

    // 0x14070475c: mov rax, qword ptr [rbp - 0xa0]
    rax = v4055;

    // 0x140704775: mov rax, qword ptr [rbp - 0x98]
    rax = v4154;

    // 0x1407047bb: mov rsi, r13
    rsi = v4651;

    // 0x1407047c5: mov rcx, rsi
    rcx = v4664;

    // 0x1407047cc: mov rax, rsi
    rax = v4664;

    // 0x1407047e0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4001;

    // 0x1407047fe: mov rsi, r13
    rsi = v4651;

    // 0x140704808: mov rcx, rsi
    rcx = v4728;

    // 0x14070480f: mov r12, rsi
    r12 = v4728;

    // 0x14070482d: mov rsi, r13
    rsi = v4651;

    // 0x140704837: mov rcx, rsi
    rcx = v4786;

    // 0x14070483e: mov rdi, rsi
    rdi = v4786;

    // 0x14070488d: mov rsi, r13
    rsi = v4651;

    // 0x140704897: mov rcx, rsi
    rcx = v4894;

    // 0x14070489e: mov rdi, rsi
    rdi = v4894;

    // 0x1407048c9: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4272;

    // 0x1407048d1: mov r10, rcx
    r10 = v4955;

    // 0x1407048e2: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2833;

    // 0x1407048ec: mov r14, qword ptr [rbp - 0x68]
    r14 = v4234;

    // 0x1407048f0: lea rdx, [r14 + rbx]
    rdx = v4992;

    // 0x140704911: mov r8, qword ptr [rbp - 0x88]
    r8 = v2831;

    // 0x140704918: mov rsi, r8
    rsi = v5023;

    // 0x14070491e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3815;

    // 0x140704928: mov r11, qword ptr [rbp - 0x20]
    r11 = v2893;

    // 0x14070492c: imul rax, r11
    rax = v5006;

    // 0x140704940: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3429;

    // 0x140704947: mov r9, qword ptr [rbp - 0x28]
    r9 = v3143;

    // 0x140704952: sub rsi, rcx
    rsi = v5093;

    // 0x140704965: add r14, rbx
    r14 = v5119;

    // 0x14070496b: add r14, rcx
    r14 = v5135;

    // 0x14070496e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3184;

    // 0x140704976: add r14, rsi
    r14 = v5143;

    // 0x1407049a3: imul rdx, r11
    rdx = v5193;

    // 0x1407049a7: mov rsi, r8
    rsi = v5023;

    // 0x1407049aa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3817;

    // 0x1407049b7: mov r8, rcx
    r8 = v5225;

    // 0x1407049de: add rdx, rcx
    rdx = v5263;

    // 0x1407049fc: mov r14, r15
    r14 = v4983;

    // 0x1407049ff: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3042;

    // 0x140704a0a: sub rcx, rdx
    rcx = t8;

    // 0x140704a0d: add rcx, rax
    rcx = t9;

    // 0x140704a1a: add rax, rcx
    rax = t10;

    // 0x140704a27: mov rdx, r13
    rdx = v4651;

    // 0x140704a31: mov rcx, rdx
    rcx = v5348;

    // 0x140704a38: mov rdi, rdx
    rdi = v5348;

    // 0x140704a45: mov r9, rdi
    r9 = v5377;

    // 0x140704a52: mov r15, qword ptr [rbp - 0x80]
    r15 = v2986;

    // 0x140704a56: mov r8, r15
    r8 = v5388;

    // 0x140704a59: xor r8, rdi
    r8 = t11;

    // 0x140704a5c: imul r8, rdi
    r8 = t12;

    // 0x140704a60: mov rcx, r8
    rcx = v5399;

    // 0x140704a63: shr rcx, 0x3c
    rcx = t13;

    // 0x140704a67: mov rdx, r8
    rdx = v5399;

    // 0x140704a6a: shr rdx, 0x20
    rdx = t14;

    // 0x140704a6e: shr rdx, cl
    rdx = t15;

    // 0x140704a78: mov r11, r9
    r11 = v5432;

    // 0x140704a82: xor rdx, r8
    rdx = t16;

    // 0x140704a85: imul rdx, rdi
    rdx = t17;

    // 0x140704a93: mov rdi, r15
    rdi = v5388;

    // 0x140704a96: xor rdi, r8
    rdi = t18;

    // 0x140704a99: imul rdi, r8
    rdi = t19;

    // 0x140704a9d: mov rcx, rdi
    rcx = v5474;

    // 0x140704aa0: shr rcx, 0x3c
    rcx = t20;

    // 0x140704aa4: mov rsi, rdi
    rsi = v5474;

    // 0x140704aa7: shr rsi, 0x20
    rsi = t21;

    // 0x140704aab: shr rsi, cl
    rsi = t22;

    // 0x140704aae: xor rsi, rdi
    rsi = t23;

    // 0x140704ab1: imul rsi, r8
    rsi = t24;

    // 0x140704ab5: xor rsi, rdx
    rsi = t25;

    // 0x140704ac2: mov r8, r15
    r8 = v5388;

    // 0x140704ac5: xor r8, rdi
    r8 = t26;

    // 0x140704ac8: imul r8, rdi
    r8 = t27;

    // 0x140704acc: mov rcx, r8
    rcx = v5532;

    // 0x140704acf: shr rcx, 0x3c
    rcx = t28;

    // 0x140704ad3: mov r9, r8
    r9 = v5532;

    // 0x140704ad6: shr r9, 0x20
    r9 = t29;

    // 0x140704ada: shr r9, cl
    r9 = t30;

    // 0x140704ae7: xor rcx, rsi
    rcx = t31;

    // 0x140704aea: xor r9, r8
    r9 = t32;

    // 0x140704aed: imul r9, rdi
    r9 = t33;

    // 0x140704af1: xor r9, rdx
    r9 = t34;

    // 0x140704afe: xor r8, r9
    r8 = t35;

    // 0x140704b01: or r8, rcx
    r8 = t36;

    // 0x140704b0e: mov rdi, r15
    rdi = v5388;

    // 0x140704b11: xor rdi, rsi
    rdi = t37;

    // 0x140704b14: imul rdi, rsi
    rdi = t38;

    // 0x140704b18: mov rcx, rdi
    rcx = v5615;

    // 0x140704b1b: shr rcx, 0x3c
    rcx = t39;

    // 0x140704b1f: mov r9, rdi
    r9 = v5615;

    // 0x140704b22: shr r9, 0x20
    r9 = t40;

    // 0x140704b26: shr r9, cl
    r9 = t41;

    // 0x140704b29: xor r9, rdi
    r9 = t42;

    // 0x140704b2c: imul r9, rsi
    r9 = t43;

    // 0x140704b30: xor r9, rdx
    r9 = t44;

    // 0x140704b3d: xor rcx, r9
    rcx = t45;

    // 0x140704b55: mov r11, qword ptr [rbp - 0x20]
    r11 = v2893;

    // 0x140704b5c: mov r12, r14
    r12 = v5305;

    // 0x140704b6c: sub rsi, rdi
    rsi = v5702;

    // 0x140704b77: imul rsi, r9
    rsi = v5704;

    // 0x140704b7b: or rcx, r8
    rcx = t46;

    // 0x140704b82: movzx r10d, byte ptr [rax + rcx]
    r10 = t47;

    // 0x140704b8c: sete al
    rax = t48;

    // 0x140704b8f: and eax, r11d
    rax = t49;

    // 0x140704b92: mov r11, rax
    r11 = v5746;

    // 0x140704ba3: mov r8, r15
    r8 = v5388;

    // 0x140704ba6: xor r8, rax
    r8 = t50;

    // 0x140704ba9: imul r8, rax
    r8 = t51;

    // 0x140704bad: mov rcx, r8
    rcx = v5777;

    // 0x140704bb0: shr rcx, 0x3c
    rcx = t52;

    // 0x140704bb4: mov r9, r8
    r9 = v5777;

    // 0x140704bb7: shr r9, 0x20
    r9 = t53;

    // 0x140704bbb: shr r9, cl
    r9 = t54;

    // 0x140704bbe: xor r9, r8
    r9 = t55;

    // 0x140704bc1: imul r9, rax
    r9 = t56;

    // 0x140704bc5: xor r9, rdx
    r9 = t57;

    // 0x140704bcf: add rsi, rdi
    rsi = v5725;

    // 0x140704bd2: mov rax, r9
    rax = v5817;

    // 0x140704bd5: sub rax, rsi
    rax = t58;

    // 0x140704be2: add rdx, rax
    rdx = t59;

    // 0x140704be5: imul rdx, r11
    rdx = t60;

    // 0x140704bf3: mov r9, qword ptr [rbp - 0x70]
    r9 = v3001;

    // 0x140704bf7: mov r8, r9
    r8 = v5869;

    // 0x140704bfa: xor r8, rax
    r8 = t61;

    // 0x140704bfd: imul r8, rax
    r8 = t62;

    // 0x140704c01: mov rcx, r8
    rcx = v5880;

    // 0x140704c04: shr rcx, 0x3c
    rcx = t63;

    // 0x140704c08: mov rdi, r8
    rdi = v5880;

    // 0x140704c0b: shr rdi, 0x20
    rdi = t64;

    // 0x140704c0f: shr rdi, cl
    rdi = t65;

    // 0x140704c12: add rdx, rsi
    rdx = t66;

    // 0x140704c15: xor rdi, r8
    rdi = t67;

    // 0x140704c18: imul rdi, rax
    rdi = t68;

    // 0x140704c26: mov r8, r9
    r8 = v5869;

    // 0x140704c29: xor r8, rsi
    r8 = t69;

    // 0x140704c2c: imul r8, rsi
    r8 = t70;

    // 0x140704c30: mov rcx, r8
    rcx = v5939;

    // 0x140704c33: shr rcx, 0x3c
    rcx = t71;

    // 0x140704c37: mov rax, r8
    rax = v5939;

    // 0x140704c3a: shr rax, 0x20
    rax = t72;

    // 0x140704c3e: shr rax, cl
    rax = t73;

    // 0x140704c41: xor rax, r8
    rax = t74;

    // 0x140704c44: imul rax, rsi
    rax = t75;

    // 0x140704c48: xor rdi, rax
    rdi = t76;

    // 0x140704c55: xor rcx, rdi
    rcx = t77;

    // 0x140704c58: mov r11, rcx
    r11 = v5988;

    // 0x140704c6c: mov rdi, r9
    rdi = v5869;

    // 0x140704c6f: xor rdi, rsi
    rdi = t78;

    // 0x140704c72: imul rdi, rsi
    rdi = t79;

    // 0x140704c76: mov rcx, rdi
    rcx = v6019;

    // 0x140704c79: shr rcx, 0x3c
    rcx = t80;

    // 0x140704c7d: mov r8, rdi
    r8 = v6019;

    // 0x140704c80: shr r8, 0x20
    r8 = t81;

    // 0x140704c84: shr r8, cl
    r8 = t82;

    // 0x140704c87: xor r8, rdi
    r8 = t83;

    // 0x140704c8a: imul r8, rsi
    r8 = t84;

    // 0x140704c8e: xor r8, rax
    r8 = t85;

    // 0x140704c9b: xor rdi, r8
    rdi = t86;

    // 0x140704ca8: mov r8, qword ptr [rbp - 0x28]
    r8 = v3143;

    // 0x140704cb9: sub rsi, rdx
    rsi = t87;

    // 0x140704cc7: mov rcx, r11
    rcx = v5995;

    // 0x140704cca: or rcx, rdi
    rcx = t88;

    // 0x140704ccd: sete bl
    rbx = t89;

    // 0x140704cdd: mov r8, r9
    r8 = v5869;

    // 0x140704ce0: mov r11, r9
    r11 = v5869;

    // 0x140704ce3: xor r8, rdi
    r8 = t90;

    // 0x140704ce6: imul r8, rdi
    r8 = t91;

    // 0x140704cea: mov rcx, r8
    rcx = v6155;

    // 0x140704ced: shr rcx, 0x3c
    rcx = t92;

    // 0x140704cf1: mov r9, r8
    r9 = v6155;

    // 0x140704cf4: shr r9, 0x20
    r9 = t93;

    // 0x140704cf8: shr r9, cl
    r9 = t94;

    // 0x140704cfb: xor r9, r8
    r9 = t95;

    // 0x140704cfe: imul r9, rdi
    r9 = t96;

    // 0x140704d02: xor r9, rax
    r9 = t97;

    // 0x140704d0f: xor rcx, r9
    rcx = t98;

    // 0x140704d1f: sete r15b
    r15 = t99;

    // 0x140704d37: mov r8, r11
    r8 = v6146;

    // 0x140704d3a: xor r8, rdi
    r8 = t100;

    // 0x140704d3d: imul r8, rdi
    r8 = t101;

    // 0x140704d41: mov rcx, r8
    rcx = v6257;

    // 0x140704d44: shr rcx, 0x3c
    rcx = t102;

    // 0x140704d48: mov r9, r8
    r9 = v6257;

    // 0x140704d4b: shr r9, 0x20
    r9 = t103;

    // 0x140704d4f: shr r9, cl
    r9 = t104;

    // 0x140704d52: xor r9, r8
    r9 = t105;

    // 0x140704d55: imul r9, rdi
    r9 = t106;

    // 0x140704d59: xor r9, rax
    r9 = t107;

    // 0x140704d63: mov rcx, r9
    rcx = v6297;

    // 0x140704d66: sub rcx, rdx
    rcx = t108;

    // 0x140704d69: sub rcx, rsi
    rcx = v6317;

    // 0x140704d76: add rax, rcx
    rax = t109;

    // 0x140704d83: mov rbx, r10
    rbx = v5739;

    // 0x140704d86: mov r9, r10
    r9 = v5739;

    // 0x140704d89: xor r9, r8
    r9 = t110;

    // 0x140704d8c: imul r9, r8
    r9 = t111;

    // 0x140704d90: mov rcx, r9
    rcx = v6356;

    // 0x140704d93: shr rcx, 0x3c
    rcx = t112;

    // 0x140704d97: mov rdi, r9
    rdi = v6356;

    // 0x140704d9a: shr rdi, 0x20
    rdi = t113;

    // 0x140704d9e: shr rdi, cl
    rdi = t114;

    // 0x140704dab: mov r11, rbx
    r11 = v6345;

    // 0x140704dae: mov r14, rbx
    r14 = v6345;

    // 0x140704db1: xor r11, r10
    r11 = t115;

    // 0x140704db4: imul r11, r10
    r11 = t116;

    // 0x140704db8: mov rcx, r11
    rcx = v6398;

    // 0x140704dbb: shr rcx, 0x3c
    rcx = t117;

    // 0x140704dbf: mov rbx, r11
    rbx = v6398;

    // 0x140704dc2: shr rbx, 0x20
    rbx = t118;

    // 0x140704dc6: shr rbx, cl
    rbx = t119;

    // 0x140704dc9: xor rdi, r9
    rdi = t120;

    // 0x140704dcc: imul rdi, r8
    rdi = t121;

    // 0x140704dd0: xor rbx, r11
    rbx = t122;

    // 0x140704dd3: imul rbx, r10
    rbx = t123;

    // 0x140704dd7: xor rbx, rdi
    rbx = t124;

    // 0x140704de4: xor r10, rbx
    r10 = t125;

    // 0x140704df1: mov r9, r14
    r9 = v6389;

    // 0x140704df4: xor r9, r8
    r9 = t126;

    // 0x140704df7: imul r9, r8
    r9 = t127;

    // 0x140704dfb: mov rcx, r9
    rcx = v6476;

    // 0x140704dfe: shr rcx, 0x3c
    rcx = t128;

    // 0x140704e02: mov r11, r9
    r11 = v6476;

    // 0x140704e05: shr r11, 0x20
    r11 = t129;

    // 0x140704e09: shr r11, cl
    r11 = t130;

    // 0x140704e0c: xor r11, r9
    r11 = t131;

    // 0x140704e0f: imul r11, r8
    r11 = t132;

    // 0x140704e13: xor r11, rdi
    r11 = t133;

    // 0x140704e20: xor rcx, r11
    rcx = t134;

    // 0x140704e2a: mov r12, qword ptr [rbp - 0x40]
    r12 = v3184;

    // 0x140704e35: add r8, rdx
    r8 = v5909;

    // 0x140704e42: sub r9, r8
    r9 = t135;

    // 0x140704e51: or rcx, r10
    rcx = t136;

    // 0x140704e54: sete bl
    rbx = t137;

    // 0x140704e64: mov r11, r14
    r11 = v6389;

    // 0x140704e67: mov r12, r14
    r12 = v6389;

    // 0x140704e71: xor r11, r10
    r11 = t138;

    // 0x140704e74: imul r11, r10
    r11 = t139;

    // 0x140704e78: mov rcx, r11
    rcx = v6624;

    // 0x140704e7b: shr rcx, 0x3c
    rcx = t140;

    // 0x140704e7f: mov r14, r11
    r14 = v6624;

    // 0x140704e82: shr r14, 0x20
    r14 = t141;

    // 0x140704e86: shr r14, cl
    r14 = t142;

    // 0x140704e89: xor r14, r11
    r14 = t143;

    // 0x140704e8c: imul r14, r10
    r14 = t144;

    // 0x140704e90: xor r14, rdi
    r14 = t145;

    // 0x140704ea3: sete r10b
    r10 = t146;

    // 0x140704ea7: mov r15, r10
    r15 = v6688;

    // 0x140704eb4: mov r11, r12
    r11 = v6604;

    // 0x140704eb7: xor r11, r10
    r11 = t147;

    // 0x140704eba: imul r11, r10
    r11 = t148;

    // 0x140704ebe: mov rcx, r11
    rcx = v6703;

    // 0x140704ec1: shr rcx, 0x3c
    rcx = t149;

    // 0x140704ec5: mov r14, r11
    r14 = v6703;

    // 0x140704ec8: shr r14, 0x20
    r14 = t150;

    // 0x140704ecc: shr r14, cl
    r14 = t151;

    // 0x140704ed9: xor r14, r11
    r14 = t152;

    // 0x140704edc: imul r14, r10
    r14 = t153;

    // 0x140704ee0: xor r14, rdi
    r14 = t154;

    // 0x140704eea: mov rcx, r14
    rcx = v6763;

    // 0x140704eed: sub rcx, rdx
    rcx = t155;

    // 0x140704ef0: sub rcx, rsi
    rcx = v6783;

    // 0x140704ef3: sub rcx, rax
    rcx = v6791;

    // 0x140704ef6: sub rcx, r9
    rcx = v6799;

    // 0x140704f03: add rax, rcx
    rax = t156;

    // 0x140704f06: add r8, qword ptr [rbp - 0x108]
    r8 = t157;

    // 0x140704f0d: add r8, r9
    r8 = v6825;

    // 0x140704f1a: add rcx, r8
    rcx = t158;

    // 0x140704f21: add rcx, rax
    rcx = v6843;

    // 0x140704f28: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2986;

    // 0x140704f2c: mov eax, edx
    rax = t159;

    // 0x140704f2e: and eax, 0x5bd9e32
    rax = t160;

    // 0x140704f33: add eax, eax
    rax = t161;

    // 0x140704f35: mov ecx, edx
    rcx = t162;

    // 0x140704f37: mov r9, rdx
    r9 = v6874;

    // 0x140704f3a: sub ecx, eax
    rcx = t163;

    // 0x140704f41: add ecx, edi
    rcx = t164;

    // 0x140704f43: mov r8d, ecx
    r8 = t164;

    // 0x140704f4b: or ecx, edx
    rcx = t165;

    // 0x140704f4d: neg eax
    rax = t166;

    // 0x140704f4f: lea r11d, [r9 + rax]
    r11 = t167;

    // 0x140704f53: add r11d, 0x45bda231
    r11 = t168;

    // 0x140704f5a: mov esi, r11d
    rsi = t168;

    // 0x140704f5d: sub r11d, ecx
    r11 = t169;

    // 0x140704f60: mov ecx, r9d
    rcx = t170;

    // 0x140704f68: and ecx, eax
    rcx = t171;

    // 0x140704f70: and r8d, eax
    r8 = t172;

    // 0x140704f7a: and esi, eax
    rsi = t173;

    // 0x140704f7c: and r11d, eax
    r11 = t174;

    // 0x140704f89: setb al
    rax = t175;

    // 0x140704f91: seta cl
    rcx = t176;

    // 0x140704f94: mov edx, eax
    rdx = t177;

    // 0x140704f96: sub edx, ecx
    rdx = t178;

    // 0x140704f98: mov rsi, rdx
    rsi = v7060;

    // 0x140704f9b: shl rsi, 0x1f
    rsi = t179;

    // 0x140704f9f: or r11, rsi
    r11 = t180;

    // 0x140704fa2: lea esi, [r9 + rdi]
    rsi = t181;

    // 0x140704fa6: and esi, r15d
    rsi = t182;

    // 0x140704fad: mov r14d, esi
    r14 = t182;

    // 0x140704fb6: setb bl
    rbx = t183;

    // 0x140704fbe: adc ebx, 0
    rbx = t184;

    // 0x140704fc1: mov rsi, r9
    rsi = v6899;

    // 0x140704fc4: mov r10, r9
    r10 = v6899;

    // 0x140704fc7: shr rsi, 0x1e
    rsi = t185;

    // 0x140704fd2: mov edi, esi
    rdi = t186;

    // 0x140704fd4: and edi, 3
    rdi = t187;

    // 0x140704fd7: mov esi, ebx
    rsi = t184;

    // 0x140704fd9: sub esi, edi
    rsi = t188;

    // 0x140704fdb: add esi, eax
    rsi = t189;

    // 0x140704fe3: seta r9b
    r9 = t190;

    // 0x140704fe7: sub esi, r9d
    rsi = t191;

    // 0x140704ff1: mov r8d, esi
    r8 = t191;

    // 0x140704ff4: not r8d
    r8 = t192;

    // 0x140704ffe: sete r8b
    r8 = t193;

    // 0x140705002: and al, r8b
    rax = t194;

    // 0x140705005: shr r10, 0x1f
    r10 = t195;

    // 0x140705010: inc esi
    rsi = t196;

    // 0x140705014: seta dl
    rdx = t197;

    // 0x140705017: sub edi, ebx
    rdi = t198;

    // 0x140705019: add edi, r9d
    rdi = t199;

    // 0x14070501c: sub edi, ecx
    rdi = t200;

    // 0x140705021: sete bl
    rbx = t201;

    // 0x140705024: and cl, bl
    rcx = t202;

    // 0x140705026: or cl, dl
    rcx = t203;

    // 0x140705028: sub al, cl
    rax = t204;

    // 0x14070502a: movzx eax, al
    rax = t205;

    // 0x14070502d: shl rax, 0x3e
    rax = t206;

    // 0x14070503b: and r11, rcx
    r11 = t207;

    // 0x14070503e: or r11, rax
    r11 = t208;

    // 0x14070504b: mov rsi, r13
    rsi = v4651;

    // 0x140705055: mov rcx, rsi
    rcx = v7372;

    // 0x14070505c: mov rdx, rsi
    rdx = v7372;

    // 0x14070507a: mov rcx, r13
    rcx = v7417;

    // 0x140705081: mov rdi, r13
    rdi = v7417;

    // 0x1407050d6: mov rax, qword ptr [rbp - 0x30]
    rax = v3070;

    // 0x14070510a: mov rsi, r9
    rsi = v7490;

    // 0x1407051c1: sub rax, r11
    rax = t209;

    // 0x1407051c9: add rax, r11
    rax = v7354;

    // 0x1407051cc: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3251;

    // 0x1407051d3: sub rcx, rax
    rcx = t210;

    // 0x1407051d6: mov rsi, rcx
    rsi = v7910;

    // 0x1407051d9: mov rdx, rcx
    rdx = v7910;

    // 0x1407051dc: mov r13, qword ptr [rbp - 0x10]
    r13 = v5712;

    // 0x1407051e0: imul rsi, r13
    rsi = v7918;

    // 0x1407051e4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2805;

    // 0x1407051eb: sub rcx, rax
    rcx = t211;

    // 0x1407051ee: sub rcx, rsi
    rcx = t212;

    // 0x1407051f1: sub rdx, rsi
    rdx = t213;

    // 0x1407051f4: add rsi, rax
    rsi = t214;

    // 0x140705206: or r11, qword ptr [rbp - 0xb0]
    r11 = v2861;

    // 0x14070520d: mov r9, qword ptr [rbp - 0x20]
    r9 = v6107;

    // 0x140705211: mov r15, qword ptr [rbp - 0x68]
    r15 = v6567;

    // 0x140705215: or r9, r15
    r9 = v7982;

    // 0x140705218: or r11, r9
    r11 = v7984;

    // 0x14070521b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5746;

    // 0x14070521f: or r9, rbx
    r9 = v7998;

    // 0x140705222: mov r12, qword ptr [rbp - 0x28]
    r12 = v6228;

    // 0x140705226: or r9, r12
    r9 = v8000;

    // 0x140705229: imul rcx, r9
    rcx = t215;

    // 0x140705234: sub rdx, rcx
    rdx = t216;

    // 0x140705237: add rsi, rcx
    rsi = t217;

    // 0x14070523a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6734;

    // 0x140705242: add rsi, rdx
    rsi = v8039;

    // 0x140705256: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2833;

    // 0x14070527e: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2818;

    // 0x140705285: mov rcx, rsi
    rcx = v8103;

    // 0x140705288: imul rcx, rax
    rcx = t218;

    // 0x14070528c: add rdx, rcx
    rdx = t219;

    // 0x140705299: imul rcx, rsi
    rcx = t220;

    // 0x1407052a0: imul rax, rsi
    rax = t221;

    // 0x1407052a4: imul rdx, r13
    rdx = v8111;

    // 0x1407052a8: add rcx, rdx
    rcx = t222;

    // 0x1407052ab: sub rax, rdx
    rax = t223;

    // 0x1407052ae: mov rdx, rdi
    rdx = v8047;

    // 0x1407052b1: or rdx, r9
    rdx = v8009;

    // 0x1407052b8: imul rax, rdx
    rax = t224;

    // 0x1407052bc: add rax, rcx
    rax = t225;

    // 0x1407052c6: mov rax, qword ptr [rbp - 0xd0]
    rax = v2984;

    // 0x1407052cd: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4103;

    // 0x1407052d4: sub rax, rdx
    rax = t226;

    // 0x1407052d7: or r11, rbx
    r11 = v7998;

    // 0x1407052da: or r11, r12
    r11 = v8211;

    // 0x1407052dd: or r11, rdi
    r11 = v8218;

    // 0x1407052e0: imul rax, r11
    rax = t227;

    // 0x1407052e4: add rax, rdx
    rax = t228;

    // 0x1407052ee: mov r12, qword ptr [rbp - 0x138]
    r12 = v6204;

    // 0x1407052f5: or r12, qword ptr [rbp - 0x140]
    r12 = t229;

    // 0x140705316: mov bl, byte ptr [rbp - 1]
    rbx = t230;

    // 0x14070531c: or r12, qword ptr [rbp - 0x148]
    r12 = t231;

    // 0x140705323: setne r12b
    r12 = t232;

    // 0x140705327: or r12b, bl
    r12 = t233;

    // 0x14070532a: and r12b, r8b
    r12 = t234;

    // 0x14070532d: movzx eax, r12b
    rax = t235;

    // 0x140705331: or rax, r15
    rax = v8317;

    // 0x140705334: or rax, rdi
    rax = v8319;

    // 0x140705337: mov r13, rdi
    r13 = v8047;

    // 0x14070533a: imul rax, rdx
    rax = t236;

    // 0x14070534f: add rdx, rax
    rdx = t237;

    // 0x140705363: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3001;

    // 0x140705367: sub rdx, rax
    rdx = t238;

    // 0x140705374: add rcx, rdx
    rcx = t239;

    // 0x140705384: imul rcx, r11
    rcx = t240;

    // 0x140705388: add rdx, rcx
    rdx = t241;

    // 0x14070539d: mov r12, qword ptr [rbp - 0x98]
    r12 = v4607;

    // 0x1407054a4: mov r15, qword ptr [rbp - 0x18]
    r15 = v4955;

    // 0x1407054ac: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3014;

    // 0x1407054b6: lea rcx, [rax + r12]
    rcx = v8489;

    // 0x1407054ba: sub rdi, rax
    rdi = v8855;

    // 0x1407054bd: mov rax, qword ptr [rbp - 0xb0]
    rax = v8009;

    // 0x1407054c4: or rax, qword ptr [rbp - 0x10]
    rax = t242;

    // 0x1407054c8: or rax, r13
    rax = v8875;

    // 0x1407054cb: imul rdi, rax
    rdi = t243;

    // 0x1407054cf: add rdi, rcx
    rdi = t244;

    // 0x1407054d2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3029;

    // 0x1407054d9: mov rax, qword ptr [rbp - 0x180]
    rax = v3898;

    // 0x1407054e0: sub r8, rax
    r8 = t245;

    // 0x1407054e3: imul r8, r11
    r8 = t246;

    // 0x1407054e7: add r8, rax
    r8 = t247;

    // 0x1407054ea: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2833;

    // 0x1407054fa: mov r9, qword ptr [rbp - 0x120]
    r9 = v7239;

    // 0x140705501: mov eax, r9d
    rax = t248;

    // 0x140705504: and eax, ebx
    rax = t249;

    // 0x140705506: mov rsi, qword ptr [rbp - 0x128]
    rsi = v7136;

    // 0x14070550d: and esi, 0x437f2773
    rsi = t250;

    // 0x140705513: mov edx, dword ptr [rbp - 0xe8]
    rdx = t182;

    // 0x14070551f: adc r9d, 0x61bf93b9
    r9 = t251;

    // 0x140705526: mov edx, r9d
    rdx = t251;

    // 0x140705529: mov r12, r9
    r12 = v8978;

    // 0x14070552c: sub edx, esi
    rdx = t252;

    // 0x14070552e: mov r11, rsi
    r11 = v8960;

    // 0x140705531: mov r13d, dword ptr [rbp - 0xe4]
    r13 = t253;

    // 0x140705538: sub edx, r13d
    rdx = t254;

    // 0x14070553b: mov esi, edx
    rsi = t254;

    // 0x14070553d: shl rdx, 0x1f
    rdx = t255;

    // 0x140705541: mov r10, qword ptr [rbp - 0x130]
    r10 = v6986;

    // 0x140705548: or r10, rdx
    r10 = t256;

    // 0x14070554b: and esi, ebx
    rsi = t257;

    // 0x14070554d: and r12d, ebx
    r12 = t258;

    // 0x140705550: mov r9, qword ptr [rbp - 0x80]
    r9 = v2986;

    // 0x140705554: mov rdx, r9
    rdx = v9047;

    // 0x140705557: shr rdx, 0x3e
    rdx = t259;

    // 0x14070555b: shr r9, 0x3d
    r9 = t260;

    // 0x14070555f: add r11d, r13d
    r11 = t261;

    // 0x140705562: neg r11d
    r11 = t262;

    // 0x14070556c: sete bl
    rbx = t263;

    // 0x14070556f: mov r11d, r13d
    r11 = t253;

    // 0x140705572: and r11b, bl
    r11 = t264;

    // 0x140705578: seta bl
    rbx = t265;

    // 0x14070557b: or bl, r11b
    rbx = t266;

    // 0x14070557e: add bl, r9b
    rbx = t267;

    // 0x140705584: mov rax, qword ptr [rbp - 0x100]
    rax = v2673;

    // 0x14070558b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6855;

    // 0x140705592: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8053;

    // 0x14070559d: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8180;

    // 0x1407055a8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8236;

    // 0x1407055b3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8357;

    // 0x1407055be: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8419;

    // 0x1407055d7: adc dl, 0
    rdx = t268;

    // 0x1407055da: not bl
    rbx = t269;

    // 0x1407055dc: add bl, dl
    rbx = t270;

    // 0x1407055de: mov rdx, r10
    rdx = v9024;

    // 0x1407055eb: and rdx, rax
    rdx = t271;

    // 0x1407055ee: movzx eax, bl
    rax = t272;

    // 0x1407055f1: shl rax, 0x3e
    rax = t273;

    // 0x1407055f5: or rdx, rax
    rdx = t274;

    // 0x140705605: shr rdx, cl
    rdx = t275;

    // 0x140705612: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3055;

    // 0x140705619: imul rcx, rsi
    rcx = t276;

    // 0x14070561d: sub rcx, rdx
    rcx = t277;

    // 0x140705624: add rcx, rdx
    rcx = v9292;

    // 0x140705627: sub rax, rcx
    rax = t278;

    // 0x140705634: add rdx, rax
    rdx = t279;

    // 0x140705637: imul rdx, qword ptr [rbp - 0x10]
    rdx = v9337;

    // 0x14070563c: mov rax, rsi
    rax = v9301;

    // 0x14070563f: sub rax, rcx
    rax = t280;

    // 0x140705642: sub rax, rdx
    rax = t281;

    // 0x140705645: imul rax, qword ptr [rbp - 0x30]
    rax = t282;

    // 0x14070564a: add rdx, rcx
    rdx = t283;

    // 0x14070564d: add rdx, rax
    rdx = t284;

    // 0x140705650: mov r12, qword ptr [rbp - 0x108]
    r12 = v2792;

    // 0x140705657: mov r15, qword ptr [rbp - 0x90]
    r15 = v5432;

    // 0x14070566f: imul rdi, qword ptr [rbp - 0x48]
    rdi = t285;

    // 0x140705674: add r15, rdi
    r15 = t286;

    // 0x140705677: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2831;

    // 0x14070567e: sub rsi, r15
    rsi = t287;

    // 0x14070568b: add r14, rsi
    r14 = t288;

    // 0x14070568e: add rdi, rcx
    rdi = t289;

    // 0x140705691: neg r15
    r15 = t290;

    // 0x140705699: add rdi, r14
    rdi = v9435;

    // 0x1407056a6: sub rsi, rdi
    rsi = t291;

    // 0x1407056ae: mov rbx, r15
    rbx = v9443;

    // 0x1407056b1: sub rbx, r14
    rbx = v9477;

    // 0x1407056b4: sub rbx, rsi
    rbx = v9479;

    // 0x1407056c1: mov rax, qword ptr [rbp - 0x150]
    rax = v6389;

    // 0x1407056c8: mov r11, rax
    r11 = v9497;

    // 0x1407056cb: xor r11, r9
    r11 = t292;

    // 0x1407056ce: imul r11, r9
    r11 = t293;

    // 0x1407056d2: mov rcx, r11
    rcx = v9508;

    // 0x1407056d5: shr rcx, 0x3c
    rcx = t294;

    // 0x1407056d9: mov r10, r11
    r10 = v9508;

    // 0x1407056dc: shr r10, 0x20
    r10 = t295;

    // 0x1407056e0: shr r10, cl
    r10 = t296;

    // 0x1407056ed: add r8, rbx
    r8 = t297;

    // 0x1407056fa: xor rax, r13
    rax = t298;

    // 0x1407056fd: imul rax, r13
    rax = t299;

    // 0x140705701: mov rcx, rax
    rcx = v9556;

    // 0x140705704: shr rcx, 0x3c
    rcx = t300;

    // 0x140705708: mov rbx, rax
    rbx = v9556;

    // 0x14070570b: shr rbx, 0x20
    rbx = t301;

    // 0x14070570f: shr rbx, cl
    rbx = t302;

    // 0x140705712: xor r10, r11
    r10 = t303;

    // 0x140705715: imul r10, r9
    r10 = t304;

    // 0x140705719: xor rbx, rax
    rbx = t305;

    // 0x14070571c: imul rbx, r13
    rbx = t306;

    // 0x140705720: xor rbx, r10
    rbx = t307;

    // 0x14070572d: xor r9, rbx
    r9 = t308;

    // 0x14070573a: add rcx, r9
    rcx = t309;

    // 0x140705747: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3042;

    // 0x14070574e: mov r10, rbx
    r10 = v9635;

    // 0x140705751: and r10, r9
    r10 = t310;

    // 0x140705754: lea r11, [rcx + rbx]
    r11 = t311;

    // 0x140705758: and r11, r9
    r11 = t312;

    // 0x14070575b: mov r13, qword ptr [rbp - 0x68]
    r13 = v6567;

    // 0x140705763: shr rbx, 0x25
    rbx = t313;

    // 0x140705767: shr rcx, 0x25
    rcx = t314;

    // 0x14070576e: adc ecx, ebx
    rcx = t315;

    // 0x140705770: mov rbx, qword ptr [rbp - 0x100]
    rbx = v2673;

    // 0x14070577e: shl rcx, 0x25
    rcx = t316;

    // 0x140705782: add rcx, r11
    rcx = t317;

    // 0x140705785: sub r15, r12
    r15 = t318;

    // 0x140705788: add rcx, r15
    rcx = t319;

    // 0x14070578b: sub rcx, r14
    rcx = v9728;

    // 0x14070578e: sub rcx, rsi
    rcx = v9736;

    // 0x140705791: sub rcx, r8
    rcx = v9744;

    // 0x14070579e: add rdx, rcx
    rdx = t320;

    // 0x1407057a1: add rsi, rdi
    rsi = v9455;

    // 0x1407057a4: add rsi, r8
    rsi = v9770;

    // 0x1407057b1: add rax, rsi
    rax = t321;

    // 0x1407057b4: mov r11, qword ptr [rbp - 0x58]
    r11 = v6734;

    // 0x1407057bc: add rax, rdx
    rax = v9788;

    // 0x1407057c6: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5817;

    // 0x1407057cd: mov rax, qword ptr [rbp - 0x160]
    rax = v6297;

    // 0x1407057d4: sub rax, r8
    rax = t322;

    // 0x1407057e1: add rcx, rax
    rcx = t323;

    // 0x1407057e4: mov r9, qword ptr [rbp - 0x28]
    r9 = v6228;

    // 0x1407057f6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4955;

    // 0x1407057fe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2831;

    // 0x140705805: add rax, rdx
    rax = v9857;

    // 0x140705808: sub rdx, r8
    rdx = t324;

    // 0x14070580b: sub rdx, rcx
    rdx = v9867;

    // 0x140705818: add rsi, rdx
    rsi = t325;

    // 0x14070581b: add rsi, qword ptr [rbp - 0x158]
    rsi = t326;

    // 0x140705822: mov rdx, r8
    rdx = v9821;

    // 0x140705825: add rdx, r12
    rdx = t327;

    // 0x140705828: add rdx, rcx
    rdx = v9903;

    // 0x140705835: add rcx, rdx
    rcx = t328;

    // 0x14070583c: add rcx, rsi
    rcx = v9921;

    // 0x14070585e: add rdx, rcx
    rdx = v9958;

    // 0x140705861: imul rdx, qword ptr [rbp - 0x10]
    rdx = v9960;

    // 0x140705876: imul rsi, qword ptr [rbp - 0x48]
    rsi = t329;

    // 0x14070587b: sub rcx, rsi
    rcx = t330;

    // 0x140705888: add rdi, rcx
    rdi = t331;

    // 0x140705890: sub rcx, rdi
    rcx = v9994;

    // 0x14070589d: add r8, rcx
    r8 = t332;

    // 0x1407058a4: sub rcx, r8
    rcx = v10016;

    // 0x1407058b1: add r9, rcx
    r9 = t333;

    // 0x1407058b8: sub rcx, r9
    rcx = v10038;

    // 0x1407058c5: add r10, rcx
    r10 = t334;

    // 0x1407058cf: add rax, rsi
    rax = t335;

    // 0x1407058d2: add rax, rdi
    rax = v10090;

    // 0x1407058d5: add rax, r8
    rax = v10098;

    // 0x1407058d8: add rax, r9
    rax = v10106;

    // 0x1407058db: add rax, r10
    rax = v10114;

    // 0x1407058e8: add rcx, rax
    rcx = t336;

    // 0x1407058eb: add rcx, qword ptr [rbp - 0x40]
    rcx = t337;

    // 0x1407058ef: mov r12, rbx
    r12 = v9692;

    // 0x1407058f9: pop rbp
    rbp = v2057;

    // 0x1404081dc: mov rsp, r12
    rsp = v10148;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9149;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9162;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9175;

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
    r9 = v9201;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8893;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v8917;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9379;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v10206;

    // 0x1401c07ec: mov rsi, r8
    rsi = v10182;

    // 0x1401c07f4: mov r15, rcx
    r15 = v10176;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v4463;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v10377;

    // 0x1401c0827: imul r8, rdx
    r8 = t338;

    // 0x1401c082b: mov r13, r8
    r13 = v10387;

    // 0x1401c082e: shr r13, 0x20
    r13 = t339;

    // 0x1401c0832: mov rcx, r8
    rcx = v10387;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t340;

    // 0x1401c0839: shr r13, cl
    r13 = t341;

    // 0x1401c083c: xor r13, r8
    r13 = t342;

    // 0x1401c083f: imul r13, rdx
    r13 = t343;

    // 0x1401c0843: xor r13, rbx
    r13 = t344;

    // 0x1401c0850: imul rcx, r13
    rcx = t345;

    // 0x1401c085e: xor r14, rcx
    r14 = t346;

    // 0x1401c0861: imul r14, rax
    r14 = t347;

    // 0x1401c086f: imul rax, r13
    rax = t348;

    // 0x1401c087a: neg rax
    rax = t349;

    // 0x1401c088b: imul rax, r13
    rax = t350;

    // 0x1401c0896: neg rax
    rax = t351;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t352;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t353;

    // 0x1401c08b8: xor rbp, rax
    rbp = t354;

    // 0x1401c08bb: mov r9, rcx
    r9 = v10469;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t355;

    // 0x1401c08d0: sub rax, r12
    rax = t356;

    // 0x1401c08d3: mov r8, rbp
    r8 = v10504;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t357;
    *(uint8_t*)0x7fff001fee4e = t358;
    *(uint8_t*)0x7fff001fee4d = t359;
    *(uint8_t*)0x7fff001fee4c = t360;
    *(uint8_t*)0x7fff001fee4b = t361;
    *(uint8_t*)0x7fff001fee4a = t362;
    *(uint8_t*)0x7fff001fee49 = t363;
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
    *(uint8_t*)0x7fff001fee77 = t364;
    *(uint8_t*)0x7fff001fee76 = t365;
    *(uint8_t*)0x7fff001fee75 = t366;
    *(uint8_t*)0x7fff001fee74 = t367;
    *(uint8_t*)0x7fff001fee73 = t368;
    *(uint8_t*)0x7fff001fee72 = t369;
    *(uint8_t*)0x7fff001fee71 = t370;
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
    *(uint8_t*)0x7fff001fee97 = t371;
    *(uint8_t*)0x7fff001fee96 = t372;
    *(uint8_t*)0x7fff001fee95 = t373;
    *(uint8_t*)0x7fff001fee94 = t374;
    *(uint8_t*)0x7fff001fee93 = t375;
    *(uint8_t*)0x7fff001fee92 = t376;
    *(uint8_t*)0x7fff001fee91 = t377;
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
    *(uint8_t*)0x7fff001feecf = t378;
    *(uint8_t*)0x7fff001feece = t379;
    *(uint8_t*)0x7fff001feecd = t380;
    *(uint8_t*)0x7fff001feecc = t381;
    *(uint8_t*)0x7fff001feecb = t382;
    *(uint8_t*)0x7fff001feeca = t383;
    *(uint8_t*)0x7fff001feec9 = t384;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t385;
    *(uint8_t*)0x7fff001fee26 = t386;
    *(uint8_t*)0x7fff001fee25 = t387;
    *(uint8_t*)0x7fff001fee24 = t388;
    *(uint8_t*)0x7fff001fee23 = t389;
    *(uint8_t*)0x7fff001fee22 = t390;
    *(uint8_t*)0x7fff001fee21 = t391;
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
    *(uint8_t*)0x7fff001fef2f = t392;
    *(uint8_t*)0x7fff001fef2e = t393;
    *(uint8_t*)0x7fff001fef2d = t394;
    *(uint8_t*)0x7fff001fef2c = t395;
    *(uint8_t*)0x7fff001fef2b = t396;
    *(uint8_t*)0x7fff001fef2a = t397;
    *(uint8_t*)0x7fff001fef29 = t398;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t399;
    *(uint8_t*)0x7fff001fef3e = t400;
    *(uint8_t*)0x7fff001fef3d = t401;
    *(uint8_t*)0x7fff001fef3c = t402;
    *(uint8_t*)0x7fff001fef3b = t403;
    *(uint8_t*)0x7fff001fef3a = t404;
    *(uint8_t*)0x7fff001fef39 = t405;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t406;
    *(uint8_t*)0x7fff001fef46 = t407;
    *(uint8_t*)0x7fff001fef45 = t408;
    *(uint8_t*)0x7fff001fef44 = t409;
    *(uint8_t*)0x7fff001fef43 = t410;
    *(uint8_t*)0x7fff001fef42 = t411;
    *(uint8_t*)0x7fff001fef41 = t412;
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
    *(uint8_t*)0x7fff001fef67 = t413;
    *(uint8_t*)0x7fff001fef66 = t414;
    *(uint8_t*)0x7fff001fef65 = t415;
    *(uint8_t*)0x7fff001fef64 = t416;
    *(uint8_t*)0x7fff001fef63 = t417;
    *(uint8_t*)0x7fff001fef62 = t418;
    *(uint8_t*)0x7fff001fef61 = t419;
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
    *(uint8_t*)0x7fff001fef97 = t420;
    *(uint8_t*)0x7fff001fef96 = t421;
    *(uint8_t*)0x7fff001fef95 = t422;
    *(uint8_t*)0x7fff001fef94 = t423;
    *(uint8_t*)0x7fff001fef93 = t424;
    *(uint8_t*)0x7fff001fef92 = t425;
    *(uint8_t*)0x7fff001fef91 = t426;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t427;
    *(uint8_t*)0x7fff001fef9e = t428;
    *(uint8_t*)0x7fff001fef9d = t429;
    *(uint8_t*)0x7fff001fef9c = t430;
    *(uint8_t*)0x7fff001fef9b = t431;
    *(uint8_t*)0x7fff001fef9a = t432;
    *(uint8_t*)0x7fff001fef99 = t433;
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
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403dc446: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14158ba06: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14158ba17: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407041a1: push rbp
    *(uint8_t*)0x7fff001fee37 = t413;
    *(uint8_t*)0x7fff001fee36 = t414;
    *(uint8_t*)0x7fff001fee35 = t415;
    *(uint8_t*)0x7fff001fee34 = t416;
    *(uint8_t*)0x7fff001fee33 = t417;
    *(uint8_t*)0x7fff001fee32 = t418;
    *(uint8_t*)0x7fff001fee31 = t419;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407041b0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x6f;
    *(uint8_t*)0x7fff001fed2e = 0x2e;
    *(uint8_t*)0x7fff001fed2d = 0xd;
    *(uint8_t*)0x7fff001fed2c = 0x3e;
    *(uint8_t*)0x7fff001fed2b = 0x7;
    *(uint8_t*)0x7fff001fed2a = 0xa1;
    *(uint8_t*)0x7fff001fed29 = 0x8d;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x1407041bc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t441;
    *(uint8_t*)0x7fff001fed7e = t442;
    *(uint8_t*)0x7fff001fed7d = t443;
    *(uint8_t*)0x7fff001fed7c = t444;
    *(uint8_t*)0x7fff001fed7b = t445;
    *(uint8_t*)0x7fff001fed7a = t446;
    *(uint8_t*)0x7fff001fed79 = t447;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x1407041c8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t448;
    *(uint8_t*)0x7fff001fed76 = t449;
    *(uint8_t*)0x7fff001fed75 = t450;
    *(uint8_t*)0x7fff001fed74 = t451;
    *(uint8_t*)0x7fff001fed73 = t452;
    *(uint8_t*)0x7fff001fed72 = t453;
    *(uint8_t*)0x7fff001fed71 = t454;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x1407041f8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x26d84d941fdea607;

    // 0x140704202: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2861;

    // 0x140704215: cmp r11, rax
    *(bytes<0>*)<sym> = 0x26d84d941fdea608;

    // 0x14070421f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2893;

    // 0x140704245: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x140704250: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x140704267: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t455;
    *(uint8_t*)0x7fff001fedb6 = t456;
    *(uint8_t*)0x7fff001fedb5 = t457;
    *(uint8_t*)0x7fff001fedb4 = t458;
    *(uint8_t*)0x7fff001fedb3 = t459;
    *(uint8_t*)0x7fff001fedb2 = t460;
    *(uint8_t*)0x7fff001fedb1 = t461;
    *(uint64_t*)0x7fff001fedb0 = v2986;

    // 0x14070427b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t462;
    *(uint8_t*)0x7fff001fedc6 = t463;
    *(uint8_t*)0x7fff001fedc5 = t464;
    *(uint8_t*)0x7fff001fedc4 = t465;
    *(uint8_t*)0x7fff001fedc3 = t466;
    *(uint8_t*)0x7fff001fedc2 = t467;
    *(uint8_t*)0x7fff001fedc1 = t468;
    *(uint64_t*)0x7fff001fedc0 = v3001;

    // 0x140704287: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3014;

    // 0x14070429e: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t469;
    *(uint8_t*)0x7fff001fed3e = t470;
    *(uint8_t*)0x7fff001fed3d = t471;
    *(uint8_t*)0x7fff001fed3c = t472;
    *(uint8_t*)0x7fff001fed3b = t473;
    *(uint8_t*)0x7fff001fed3a = t474;
    *(uint8_t*)0x7fff001fed39 = t475;
    *(uint64_t*)0x7fff001fed38 = v3029;

    // 0x1407042ad: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t476;
    *(uint8_t*)0x7fff001fed5e = t477;
    *(uint8_t*)0x7fff001fed5d = t478;
    *(uint8_t*)0x7fff001fed5c = t479;
    *(uint8_t*)0x7fff001fed5b = t480;
    *(uint8_t*)0x7fff001fed5a = t481;
    *(uint8_t*)0x7fff001fed59 = t482;
    *(uint64_t*)0x7fff001fed58 = v3042;

    // 0x1407042bc: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t483;
    *(uint8_t*)0x7fff001feca6 = t484;
    *(uint8_t*)0x7fff001feca5 = t485;
    *(uint8_t*)0x7fff001feca4 = t486;
    *(uint8_t*)0x7fff001feca3 = t487;
    *(uint8_t*)0x7fff001feca2 = t488;
    *(uint8_t*)0x7fff001feca1 = t489;
    *(uint64_t*)0x7fff001feca0 = v3055;

    // 0x1407042d1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3070;

    // 0x1407042fc: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xe120e2f2a842ca19;

    // 0x140704302: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140704312: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xe120e2f2a842ca1a;

    // 0x14070431c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3145;

    // 0x140704330: cmp r11, r8
    *(bytes<0>*)<sym> = 0xa5166e6bfda11c1a;

    // 0x140704372: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3251;

    // 0x1407043b6: mov qword ptr [r8 + rdx], rax
    *(uint8_t*)0x7fff001fedff = t490;
    *(uint8_t*)0x7fff001fedfe = t491;
    *(uint8_t*)0x7fff001fedfd = t492;
    *(uint8_t*)0x7fff001fedfc = t493;
    *(uint8_t*)0x7fff001fedfb = t494;
    *(uint8_t*)0x7fff001fedfa = t495;
    *(uint8_t*)0x7fff001fedf9 = t496;
    *(uint64_t*)0x7fff001fedf8 = v3027;

    // 0x1407043ee: mov qword ptr [r8 + rdx], r13
    *(uint8_t*)0x7fff001fedff = t497;
    *(uint8_t*)0x7fff001fedfe = t498;
    *(uint8_t*)0x7fff001fedfd = t499;
    *(uint8_t*)0x7fff001fedfc = t500;
    *(uint8_t*)0x7fff001fedfb = t501;
    *(uint8_t*)0x7fff001fedfa = t502;
    *(uint8_t*)0x7fff001fedf9 = t503;
    *(uint64_t*)0x7fff001fedf8 = v2984;

    // 0x1407043f5: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t497;
    *(uint8_t*)0x7fff001fed66 = t498;
    *(uint8_t*)0x7fff001fed65 = t499;
    *(uint8_t*)0x7fff001fed64 = t500;
    *(uint8_t*)0x7fff001fed63 = t501;
    *(uint8_t*)0x7fff001fed62 = t502;
    *(uint8_t*)0x7fff001fed61 = t503;
    *(uint64_t*)0x7fff001fed60 = v2984;

    // 0x140704437: mov qword ptr [r8 + rdx], rcx
    *(uint64_t*)0x7fff001fedf8 = v3471;

    // 0x14070444b: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3429;

    // 0x140704477: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fedff = t504;
    *(uint8_t*)0x7fff001fedfe = t505;
    *(uint8_t*)0x7fff001fedfd = t506;
    *(uint8_t*)0x7fff001fedfc = t507;
    *(uint8_t*)0x7fff001fedfb = t508;
    *(uint8_t*)0x7fff001fedfa = t509;
    *(uint8_t*)0x7fff001fedf9 = t510;
    *(uint64_t*)0x7fff001fedf8 = v3546;

    // 0x1407044c0: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1407044ec: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t511;
    *(uint8_t*)0x7fff001fedde = t512;
    *(uint8_t*)0x7fff001feddd = t513;
    *(uint8_t*)0x7fff001feddc = t514;
    *(uint8_t*)0x7fff001feddb = t515;
    *(uint8_t*)0x7fff001fedda = t516;
    *(uint8_t*)0x7fff001fedd9 = t517;
    *(uint64_t*)0x7fff001fedd8 = v3678;

    // 0x14070456c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3817;

    // 0x14070458d: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x7e;
    *(uint8_t*)0x7fff001fecc2 = 0xdb;
    *(uint8_t*)0x7fff001fecc1 = 0xac;
    *(uint64_t*)0x7fff001fecc0 = v3868;

    // 0x1407045b7: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t518;
    *(uint8_t*)0x7fff001fecb6 = t519;
    *(uint8_t*)0x7fff001fecb5 = t520;
    *(uint8_t*)0x7fff001fecb4 = t521;
    *(uint8_t*)0x7fff001fecb3 = t522;
    *(uint8_t*)0x7fff001fecb2 = t523;
    *(uint8_t*)0x7fff001fecb1 = t524;
    *(uint64_t*)0x7fff001fecb0 = v3898;

    // 0x1407045f0: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3815;

    // 0x1407045f7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4001;

    // 0x140704603: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4022;

    // 0x140704619: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4055;

    // 0x14070462a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3184;

    // 0x140704637: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t525;
    *(uint8_t*)0x7fff001fecce = t526;
    *(uint8_t*)0x7fff001feccd = t527;
    *(uint8_t*)0x7fff001feccc = t528;
    *(uint8_t*)0x7fff001feccb = t529;
    *(uint8_t*)0x7fff001fecca = t530;
    *(uint8_t*)0x7fff001fecc9 = t531;
    *(uint64_t*)0x7fff001fecc8 = v4103;

    // 0x140704641: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3143;

    // 0x140704654: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4154;

    // 0x140704669: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x5c;
    *(uint8_t*)0x7fff001fed6e = 0xaa;
    *(uint8_t*)0x7fff001fed6d = 0xcc;
    *(uint8_t*)0x7fff001fed6c = 0x8c;
    *(uint8_t*)0x7fff001fed6b = 0x7e;
    *(uint8_t*)0x7fff001fed6a = 0xdb;
    *(uint8_t*)0x7fff001fed69 = 0xac;
    *(uint64_t*)0x7fff001fed68 = v2833;

    // 0x14070467d: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x927c0;

    // 0x140704690: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4234;

    // 0x1407046ae: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x87;
    *(uint8_t*)0x7fff001fedd6 = 0xf0;
    *(uint8_t*)0x7fff001fedd5 = 0x58;
    *(uint8_t*)0x7fff001fedd4 = 0x99;
    *(uint64_t*)0x7fff001fedd0 = v4272;

    // 0x1407046d4: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x97;
    *(uint32_t*)0x7fff001fede4 = 0x97;

    // 0x140704729: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070473b: mov qword ptr [r12 + r11], rax
    *(uint8_t*)0x7fff001ff03f = t532;
    *(uint8_t*)0x7fff001ff03e = t533;
    *(uint8_t*)0x7fff001ff03d = t534;
    *(uint8_t*)0x7fff001ff03c = t535;
    *(uint8_t*)0x7fff001ff03b = t536;
    *(uint8_t*)0x7fff001ff03a = t537;
    *(uint8_t*)0x7fff001ff039 = t538;
    *(uint64_t*)0x7fff001ff038 = v4463;

    // 0x140704756: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xffffff69;

    // 0x140704763: mov qword ptr [r14 + rax], rdi
    *(uint8_t*)0x7fff001ff037 = t539;
    *(uint8_t*)0x7fff001ff036 = t540;
    *(uint8_t*)0x7fff001ff035 = t541;
    *(uint8_t*)0x7fff001ff034 = t542;
    *(uint8_t*)0x7fff001ff033 = t543;
    *(uint8_t*)0x7fff001ff032 = t544;
    *(uint8_t*)0x7fff001ff031 = t545;
    *(uint64_t*)0x7fff001ff030 = v4144;

    // 0x140704767: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070476e: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4531;

    // 0x14070477c: mov qword ptr [rdx + rax], r13
    *(uint8_t*)0x7fff001ff02f = t546;
    *(uint8_t*)0x7fff001ff02e = t547;
    *(uint8_t*)0x7fff001ff02d = t548;
    *(uint8_t*)0x7fff001ff02c = t549;
    *(uint8_t*)0x7fff001ff02b = t550;
    *(uint8_t*)0x7fff001ff02a = t551;
    *(uint8_t*)0x7fff001ff029 = t552;
    *(uint64_t*)0x7fff001ff028 = v4189;

    // 0x140704796: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070479b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4607;

    // 0x1407047ea: mov dword ptr [rcx + rdi], ebx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x9;
    *(uint8_t*)0x7fff001ff021 = 0x27;
    *(uint8_t*)0x7fff001ff020 = 0xc0;
    *(uint32_t*)0x7fff001ff020 = 0x927c0;

    // 0x140704874: mov dword ptr [rbp - 0xf0], r9d
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x2b;
    *(uint8_t*)0x7fff001fed40 = 0xf;
    *(uint32_t*)0x7fff001fed40 = 0x2b0f;

    // 0x1407048bc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x272ea1908804bd7d;

    // 0x1407048d4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4955;

    // 0x1407049eb: mov qword ptr [rax + r14], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v5275;

    // 0x140704a7b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x8f;
    *(uint8_t*)0x7fff001feda6 = 0xc7;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x9f;
    *(uint8_t*)0x7fff001feda3 = 0x52;
    *(uint8_t*)0x7fff001feda2 = 0x2d;
    *(uint8_t*)0x7fff001feda1 = 0x91;
    *(uint64_t*)0x7fff001feda0 = v5432;

    // 0x140704b73: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5712;

    // 0x140704b82: movzx r10d, byte ptr [rax + rcx]
    *(bytes<0>*)<sym> = t553;

    // 0x140704b8f: and eax, r11d
    *(bytes<0>*)<sym> = t554;

    // 0x140704b95: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t555;
    *(uint8_t*)0x7fff001fedee = t556;
    *(uint8_t*)0x7fff001feded = t557;
    *(uint8_t*)0x7fff001fedec = t558;
    *(uint8_t*)0x7fff001fedeb = t559;
    *(uint8_t*)0x7fff001fedea = t560;
    *(uint8_t*)0x7fff001fede9 = t561;
    *(uint64_t*)0x7fff001fede8 = v5746;

    // 0x140704bc8: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t562;
    *(uint8_t*)0x7fff001fed8e = t563;
    *(uint8_t*)0x7fff001fed8d = t564;
    *(uint8_t*)0x7fff001fed8c = t565;
    *(uint8_t*)0x7fff001fed8b = t566;
    *(uint8_t*)0x7fff001fed8a = t567;
    *(uint8_t*)0x7fff001fed89 = t568;
    *(uint64_t*)0x7fff001fed88 = v5817;

    // 0x140704c5b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t569;
    *(uint8_t*)0x7fff001fecee = t570;
    *(uint8_t*)0x7fff001feced = t571;
    *(uint8_t*)0x7fff001fecec = t572;
    *(uint8_t*)0x7fff001feceb = t573;
    *(uint8_t*)0x7fff001fecea = t574;
    *(uint8_t*)0x7fff001fece9 = t575;
    *(uint64_t*)0x7fff001fece8 = v5988;

    // 0x140704c9e: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t576;
    *(uint8_t*)0x7fff001fecf6 = t577;
    *(uint8_t*)0x7fff001fecf5 = t578;
    *(uint8_t*)0x7fff001fecf4 = t579;
    *(uint8_t*)0x7fff001fecf3 = t580;
    *(uint8_t*)0x7fff001fecf2 = t581;
    *(uint8_t*)0x7fff001fecf1 = t582;
    *(uint64_t*)0x7fff001fecf0 = v6068;

    // 0x140704cbf: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6107;

    // 0x140704d12: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t583;
    *(uint8_t*)0x7fff001fecfe = t584;
    *(uint8_t*)0x7fff001fecfd = t585;
    *(uint8_t*)0x7fff001fecfc = t586;
    *(uint8_t*)0x7fff001fecfb = t587;
    *(uint8_t*)0x7fff001fecfa = t588;
    *(uint8_t*)0x7fff001fecf9 = t589;
    *(uint64_t*)0x7fff001fecf8 = v6204;

    // 0x140704d29: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6228;

    // 0x140704d5c: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t590;
    *(uint8_t*)0x7fff001fecd6 = t591;
    *(uint8_t*)0x7fff001fecd5 = t592;
    *(uint8_t*)0x7fff001fecd4 = t593;
    *(uint8_t*)0x7fff001fecd3 = t594;
    *(uint8_t*)0x7fff001fecd2 = t595;
    *(uint8_t*)0x7fff001fecd1 = t596;
    *(uint64_t*)0x7fff001fecd0 = v6297;

    // 0x140704e49: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6567;

    // 0x140704e6a: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t597;
    *(uint8_t*)0x7fff001fece6 = t598;
    *(uint8_t*)0x7fff001fece5 = t599;
    *(uint8_t*)0x7fff001fece4 = t600;
    *(uint8_t*)0x7fff001fece3 = t601;
    *(uint8_t*)0x7fff001fece2 = t602;
    *(uint8_t*)0x7fff001fece1 = t603;
    *(uint64_t*)0x7fff001fece0 = v6389;

    // 0x140704ea0: cmp r14, rcx
    *(bytes<0>*)<sym> = t604;

    // 0x140704ed5: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6734;

    // 0x140704ee3: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = t605;
    *(uint8_t*)0x7fff001fecde = t606;
    *(uint8_t*)0x7fff001fecdd = t607;
    *(uint8_t*)0x7fff001fecdc = t608;
    *(uint8_t*)0x7fff001fecdb = t609;
    *(uint8_t*)0x7fff001fecda = t610;
    *(uint8_t*)0x7fff001fecd9 = t611;
    *(uint64_t*)0x7fff001fecd8 = v6763;

    // 0x140704f24: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t612;
    *(uint8_t*)0x7fff001fedf6 = t613;
    *(uint8_t*)0x7fff001fedf5 = t614;
    *(uint8_t*)0x7fff001fedf4 = t615;
    *(uint8_t*)0x7fff001fedf3 = t616;
    *(uint8_t*)0x7fff001fedf2 = t617;
    *(uint8_t*)0x7fff001fedf1 = t618;
    *(uint64_t*)0x7fff001fedf0 = v6855;

    // 0x140704f2c: mov eax, edx
    *(bytes<0>*)<sym> = t619;

    // 0x140704f2e: and eax, 0x5bd9e32
    *(bytes<0>*)<sym> = t620;

    // 0x140704f33: add eax, eax
    *(bytes<0>*)<sym> = t621;

    // 0x140704f35: mov ecx, edx
    *(bytes<0>*)<sym> = t619;

    // 0x140704f3a: sub ecx, eax
    *(bytes<0>*)<sym> = t622;

    // 0x140704f41: add ecx, edi
    *(bytes<0>*)<sym> = t623;

    // 0x140704f4b: or ecx, edx
    *(bytes<0>*)<sym> = t624;

    // 0x140704f4d: neg eax
    *(bytes<0>*)<sym> = t625;

    // 0x140704f4f: lea r11d, [r9 + rax]
    *(bytes<0>*)<sym> = t626;

    // 0x140704f53: add r11d, 0x45bda231
    *(bytes<0>*)<sym> = t627;

    // 0x140704f5d: sub r11d, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x140704f60: mov ecx, r9d
    *(bytes<0>*)<sym> = t629;

    // 0x140704f68: and ecx, eax
    *(bytes<0>*)<sym> = t630;

    // 0x140704f6a: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = t631;
    *(uint8_t*)0x7fff001fed46 = t632;
    *(uint8_t*)0x7fff001fed45 = t633;
    *(uint8_t*)0x7fff001fed44 = t634;
    *(uint32_t*)0x7fff001fed44 = v6970;

    // 0x140704f70: and r8d, eax
    *(bytes<0>*)<sym> = t635;

    // 0x140704f73: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t636;
    *(uint8_t*)0x7fff001fed06 = t637;
    *(uint8_t*)0x7fff001fed05 = t638;
    *(uint8_t*)0x7fff001fed04 = t639;
    *(uint8_t*)0x7fff001fed03 = t640;
    *(uint8_t*)0x7fff001fed02 = t641;
    *(uint8_t*)0x7fff001fed01 = t642;
    *(uint64_t*)0x7fff001fed00 = v6986;

    // 0x140704f7a: and esi, eax
    *(bytes<0>*)<sym> = t643;

    // 0x140704f7c: and r11d, eax
    *(bytes<0>*)<sym> = t644;

    // 0x140704f87: cmp esi, edx
    *(bytes<0>*)<sym> = t645;

    // 0x140704f8e: cmp r11d, esi
    *(bytes<0>*)<sym> = t646;

    // 0x140704f94: mov edx, eax
    *(bytes<0>*)<sym> = t647;

    // 0x140704f96: sub edx, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x140704fa2: lea esi, [r9 + rdi]
    *(bytes<0>*)<sym> = t649;

    // 0x140704fa6: and esi, r15d
    *(bytes<0>*)<sym> = t650;

    // 0x140704fab: cmp esi, edi
    *(bytes<0>*)<sym> = t651;

    // 0x140704fb0: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fed4b = t652;
    *(uint8_t*)0x7fff001fed4a = t653;
    *(uint8_t*)0x7fff001fed49 = t654;
    *(uint8_t*)0x7fff001fed48 = t655;
    *(uint32_t*)0x7fff001fed48 = v7087;

    // 0x140704fbe: adc ebx, 0
    *(bytes<0>*)<sym> = t656;

    // 0x140704fcb: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t657;
    *(uint8_t*)0x7fff001fed0e = t658;
    *(uint8_t*)0x7fff001fed0d = t659;
    *(uint8_t*)0x7fff001fed0c = t660;
    *(uint8_t*)0x7fff001fed0b = t661;
    *(uint8_t*)0x7fff001fed0a = t662;
    *(uint8_t*)0x7fff001fed09 = t663;
    *(uint64_t*)0x7fff001fed08 = v7136;

    // 0x140704fd2: mov edi, esi
    *(bytes<0>*)<sym> = t664;

    // 0x140704fd4: and edi, 3
    *(bytes<0>*)<sym> = t665;

    // 0x140704fd9: sub esi, edi
    *(bytes<0>*)<sym> = t666;

    // 0x140704fdb: add esi, eax
    *(bytes<0>*)<sym> = t667;

    // 0x140704fe0: cmp r8d, r14d
    *(bytes<0>*)<sym> = t668;

    // 0x140704fe7: sub esi, r9d
    *(bytes<0>*)<sym> = t669;

    // 0x140704fea: mov dword ptr [rbp - 0xe4], r9d
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t670;
    *(uint32_t*)0x7fff001fed4c = t671;

    // 0x140704ff4: not r8d
    *(bytes<0>*)<sym> = t672;

    // 0x140704ff7: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t673;

    // 0x140705009: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t674;
    *(uint8_t*)0x7fff001fed16 = t675;
    *(uint8_t*)0x7fff001fed15 = t676;
    *(uint8_t*)0x7fff001fed14 = t677;
    *(uint8_t*)0x7fff001fed13 = t678;
    *(uint8_t*)0x7fff001fed12 = t679;
    *(uint8_t*)0x7fff001fed11 = t680;
    *(uint64_t*)0x7fff001fed10 = v7239;

    // 0x140705010: inc esi
    *(bytes<0>*)<sym> = t681;

    // 0x140705012: cmp edx, esi
    *(bytes<0>*)<sym> = t682;

    // 0x140705017: sub edi, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x140705019: add edi, r9d
    *(bytes<0>*)<sym> = t684;

    // 0x14070501c: sub edi, ecx
    *(bytes<0>*)<sym> = t685;

    // 0x14070501e: cmp edi, 1
    *(bytes<0>*)<sym> = t686;

    // 0x14070502a: movzx eax, al
    *(bytes<0>*)<sym> = t687;
    *(bytes<0>*)<sym> = t688;

    // 0x1407050a6: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x41;
    *(uint8_t*)0x7fff001fed26 = 0xe1;
    *(uint8_t*)0x7fff001fed25 = 0x4b;
    *(uint8_t*)0x7fff001fed24 = 0xc7;
    *(uint8_t*)0x7fff001fed23 = 0xca;
    *(uint8_t*)0x7fff001fed22 = 0x5e;
    *(uint8_t*)0x7fff001fed21 = 0xa7;
    *(uint64_t*)0x7fff001fed20 = v7461;

    // 0x1407050e8: mov dword ptr [rbp - 0x60], r10d
    *(uint8_t*)0x7fff001fedd3 = 0x3b;
    *(uint8_t*)0x7fff001fedd2 = 0x5c;
    *(uint8_t*)0x7fff001fedd1 = 0xdc;
    *(uint32_t*)0x7fff001fedd0 = 0x3b5cdc73;

    // 0x140705140: mov dword ptr [rbp - 0xdc], r8d
    *(uint8_t*)0x7fff001fed57 = 0xf7;
    *(uint8_t*)0x7fff001fed56 = 0xb8;
    *(uint8_t*)0x7fff001fed55 = 0x54;
    *(uint8_t*)0x7fff001fed54 = 0x37;
    *(uint32_t*)0x7fff001fed54 = 0xf7b85437;

    // 0x140705172: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0xf2bd8000;

    // 0x140705179: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x20490000;

    // 0x14070517c: mov dword ptr [rbp - 0xe0], ebx
    *(uint8_t*)0x7fff001fed53 = 0x37;
    *(uint8_t*)0x7fff001fed52 = 0xb8;
    *(uint8_t*)0x7fff001fed51 = 0x54;
    *(uint8_t*)0x7fff001fed50 = 0x37;
    *(uint32_t*)0x7fff001fed50 = 0x37b85437;

    // 0x14070518e: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x3b5cdc73;

    // 0x140705194: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140705199: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xd9;
    *(uint8_t*)0x7fff001fed1a = 0x59;
    *(uint8_t*)0x7fff001fed19 = 0x38;
    *(uint64_t*)0x7fff001fed18 = v7833;

    // 0x14070522d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t689;
    *(uint8_t*)0x7fff001fed86 = t690;
    *(uint8_t*)0x7fff001fed85 = t691;
    *(uint8_t*)0x7fff001fed84 = t692;
    *(uint8_t*)0x7fff001fed83 = t559;
    *(uint8_t*)0x7fff001fed82 = t560;
    *(uint8_t*)0x7fff001fed81 = t561;
    *(uint64_t*)0x7fff001fed80 = v8009;

    // 0x140705245: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t693;
    *(uint8_t*)0x7fff001fed7e = t694;
    *(uint8_t*)0x7fff001fed7d = t695;
    *(uint8_t*)0x7fff001fed7c = t696;
    *(uint8_t*)0x7fff001fed7b = t697;
    *(uint8_t*)0x7fff001fed7a = t698;
    *(uint8_t*)0x7fff001fed79 = t699;
    *(uint64_t*)0x7fff001fed78 = v8053;

    // 0x1407052b4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t700;
    *(uint8_t*)0x7fff001fee06 = t701;
    *(uint8_t*)0x7fff001fee05 = t702;
    *(uint8_t*)0x7fff001fee04 = t703;
    *(uint8_t*)0x7fff001fee03 = t559;
    *(uint8_t*)0x7fff001fee02 = t560;
    *(uint8_t*)0x7fff001fee01 = t561;
    *(uint64_t*)0x7fff001fee00 = v8158;

    // 0x1407052bf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t704;
    *(uint8_t*)0x7fff001fed76 = t705;
    *(uint8_t*)0x7fff001fed75 = t706;
    *(uint8_t*)0x7fff001fed74 = t707;
    *(uint8_t*)0x7fff001fed73 = t708;
    *(uint8_t*)0x7fff001fed72 = t709;
    *(uint8_t*)0x7fff001fed71 = t710;
    *(uint64_t*)0x7fff001fed70 = v8180;

    // 0x1407052e7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t711;
    *(uint8_t*)0x7fff001fed66 = t712;
    *(uint8_t*)0x7fff001fed65 = t713;
    *(uint8_t*)0x7fff001fed64 = t714;
    *(uint8_t*)0x7fff001fed63 = t715;
    *(uint8_t*)0x7fff001fed62 = t716;
    *(uint8_t*)0x7fff001fed61 = t717;
    *(uint64_t*)0x7fff001fed60 = v8236;

    // 0x14070532d: movzx eax, r12b
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x140705352: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t720;
    *(uint8_t*)0x7fff001fedbe = t721;
    *(uint8_t*)0x7fff001fedbd = t722;
    *(uint8_t*)0x7fff001fedbc = t723;
    *(uint8_t*)0x7fff001fedbb = t724;
    *(uint8_t*)0x7fff001fedba = t725;
    *(uint8_t*)0x7fff001fedb9 = t726;
    *(uint64_t*)0x7fff001fedb8 = v8357;

    // 0x14070538b: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t727;
    *(uint8_t*)0x7fff001fedc6 = t728;
    *(uint8_t*)0x7fff001fedc5 = t729;
    *(uint8_t*)0x7fff001fedc4 = t730;
    *(uint8_t*)0x7fff001fedc3 = t731;
    *(uint8_t*)0x7fff001fedc2 = t732;
    *(uint8_t*)0x7fff001fedc1 = t733;
    *(uint64_t*)0x7fff001fedc0 = v8419;

    // 0x140705397: cmp dword ptr [rbp - 0x4c], ecx
    *(bytes<0>*)<sym> = 0xffffd588;

    // 0x140705447: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xfa600000;

    // 0x14070544d: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x17550000;

    // 0x14070547a: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x44a3238d;

    // 0x140705501: mov eax, r9d
    *(bytes<0>*)<sym> = t734;

    // 0x140705504: and eax, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x14070550d: and esi, 0x437f2773
    *(bytes<0>*)<sym> = t736;

    // 0x140705519: cmp edx, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t737;

    // 0x14070551f: adc r9d, 0x61bf93b9
    *(bytes<0>*)<sym> = t738;

    // 0x14070552c: sub edx, esi
    *(bytes<0>*)<sym> = t739;

    // 0x140705531: mov r13d, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t671;

    // 0x140705538: sub edx, r13d
    *(bytes<0>*)<sym> = t740;

    // 0x14070554b: and esi, ebx
    *(bytes<0>*)<sym> = t741;

    // 0x14070554d: and r12d, ebx
    *(bytes<0>*)<sym> = t742;

    // 0x14070555f: add r11d, r13d
    *(bytes<0>*)<sym> = t743;

    // 0x140705562: neg r11d
    *(bytes<0>*)<sym> = t744;

    // 0x140705565: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t745;

    // 0x140705575: cmp esi, r12d
    *(bytes<0>*)<sym> = t746;

    // 0x140705581: cmp r12d, eax
    *(bytes<0>*)<sym> = t747;

    // 0x14070558f: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t748;
    *(uint8_t*)0x7fff001fee46 = t749;
    *(uint8_t*)0x7fff001fee45 = t750;
    *(uint8_t*)0x7fff001fee44 = t751;
    *(uint8_t*)0x7fff001fee43 = t752;
    *(uint8_t*)0x7fff001fee42 = t753;
    *(uint8_t*)0x7fff001fee41 = t754;
    *(uint64_t*)0x7fff001fee40 = v9136;

    // 0x140705599: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t755;
    *(uint8_t*)0x7fff001fee4e = t756;
    *(uint8_t*)0x7fff001fee4d = t757;
    *(uint8_t*)0x7fff001fee4c = t758;
    *(uint8_t*)0x7fff001fee4b = t759;
    *(uint8_t*)0x7fff001fee4a = t760;
    *(uint8_t*)0x7fff001fee49 = t761;
    *(uint64_t*)0x7fff001fee48 = v9149;

    // 0x1407055a4: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t762;
    *(uint8_t*)0x7fff001fee76 = t763;
    *(uint8_t*)0x7fff001fee75 = t764;
    *(uint8_t*)0x7fff001fee74 = t765;
    *(uint8_t*)0x7fff001fee73 = t766;
    *(uint8_t*)0x7fff001fee72 = t767;
    *(uint8_t*)0x7fff001fee71 = t768;
    *(uint64_t*)0x7fff001fee70 = v9162;

    // 0x1407055af: mov qword ptr [rax + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t769;
    *(uint8_t*)0x7fff001fee96 = t770;
    *(uint8_t*)0x7fff001fee95 = t771;
    *(uint8_t*)0x7fff001fee94 = t772;
    *(uint8_t*)0x7fff001fee93 = t773;
    *(uint8_t*)0x7fff001fee92 = t774;
    *(uint8_t*)0x7fff001fee91 = t775;
    *(uint64_t*)0x7fff001fee90 = v9175;

    // 0x1407055b7: mov qword ptr [rax + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t776;
    *(uint8_t*)0x7fff001feeee = t777;
    *(uint8_t*)0x7fff001feeed = t778;
    *(uint8_t*)0x7fff001feeec = t779;
    *(uint8_t*)0x7fff001feeeb = t780;
    *(uint8_t*)0x7fff001feeea = t781;
    *(uint8_t*)0x7fff001feee9 = t782;
    *(uint64_t*)0x7fff001feee8 = v9188;

    // 0x1407055c2: mov qword ptr [rax + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t783;
    *(uint8_t*)0x7fff001fef2e = t784;
    *(uint8_t*)0x7fff001fef2d = t785;
    *(uint8_t*)0x7fff001fef2c = t786;
    *(uint8_t*)0x7fff001fef2b = t787;
    *(uint8_t*)0x7fff001fef2a = t788;
    *(uint8_t*)0x7fff001fef29 = t789;
    *(uint64_t*)0x7fff001fef28 = v9201;

    // 0x1407055c9: mov qword ptr [rax + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t790;
    *(uint8_t*)0x7fff001fef36 = t791;
    *(uint8_t*)0x7fff001fef35 = t792;
    *(uint8_t*)0x7fff001fef34 = t793;
    *(uint8_t*)0x7fff001fef33 = t794;
    *(uint8_t*)0x7fff001fef32 = t795;
    *(uint8_t*)0x7fff001fef31 = t796;
    *(uint64_t*)0x7fff001fef30 = v8893;

    // 0x1407055d0: mov qword ptr [rax + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t797;
    *(uint8_t*)0x7fff001fef96 = t798;
    *(uint8_t*)0x7fff001fef95 = t799;
    *(uint8_t*)0x7fff001fef94 = t800;
    *(uint8_t*)0x7fff001fef93 = t801;
    *(uint8_t*)0x7fff001fef92 = t802;
    *(uint8_t*)0x7fff001fef91 = t803;
    *(uint64_t*)0x7fff001fef90 = v8917;

    // 0x1407055ee: movzx eax, bl
    *(bytes<0>*)<sym> = t804;
    *(bytes<0>*)<sym> = t805;

    // 0x14070576b: cmp r11, r10
    *(bytes<0>*)<sym> = t806;

    // 0x14070576e: adc ecx, ebx
    *(bytes<0>*)<sym> = t807;

    // 0x140705777: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t808;
    *(uint8_t*)0x7fff001fefb6 = t809;
    *(uint8_t*)0x7fff001fefb5 = t810;
    *(uint8_t*)0x7fff001fefb4 = t811;
    *(uint8_t*)0x7fff001fefb3 = t812;
    *(uint8_t*)0x7fff001fefb2 = t813;
    *(uint8_t*)0x7fff001fefb1 = t814;
    *(uint64_t*)0x7fff001fefb0 = v9379;

    // 0x1407057bf: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t815;
    *(uint8_t*)0x7fff001fefde = t816;
    *(uint8_t*)0x7fff001fefdd = t817;
    *(uint8_t*)0x7fff001fefdc = t818;
    *(uint8_t*)0x7fff001fefdb = t819;
    *(uint8_t*)0x7fff001fefda = t820;
    *(uint8_t*)0x7fff001fefd9 = t821;
    *(uint64_t*)0x7fff001fefd8 = v9802;

    // 0x14070583f: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t822;
    *(uint8_t*)0x7fff001fefe6 = t823;
    *(uint8_t*)0x7fff001fefe5 = t824;
    *(uint8_t*)0x7fff001fefe4 = t825;
    *(uint8_t*)0x7fff001fefe3 = t826;
    *(uint8_t*)0x7fff001fefe2 = t827;
    *(uint8_t*)0x7fff001fefe1 = t828;
    *(uint64_t*)0x7fff001fefe0 = v9933;

    // 0x1404081df: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1404081e4;

    // 0x1404081ec: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1404081f0;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t829;
    *(uint8_t*)0x7fff001feff6 = t830;
    *(uint8_t*)0x7fff001feff5 = t831;
    *(uint8_t*)0x7fff001feff4 = t832;
    *(uint8_t*)0x7fff001feff3 = t833;
    *(uint8_t*)0x7fff001feff2 = t834;
    *(uint8_t*)0x7fff001feff1 = t835;
    *(uint64_t*)0x7fff001feff0 = v10212;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t836;
    *(uint8_t*)0x7fff001fefee = t837;
    *(uint8_t*)0x7fff001fefed = t838;
    *(uint8_t*)0x7fff001fefec = t839;
    *(uint8_t*)0x7fff001fefeb = t840;
    *(uint8_t*)0x7fff001fefea = t841;
    *(uint8_t*)0x7fff001fefe9 = t842;
    *(uint64_t*)0x7fff001fefe8 = v10188;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t843;
    *(uint8_t*)0x7fff001fefe6 = t844;
    *(uint8_t*)0x7fff001fefe5 = t845;
    *(uint8_t*)0x7fff001fefe4 = t846;
    *(uint8_t*)0x7fff001fefe3 = t847;
    *(uint8_t*)0x7fff001fefe2 = t848;
    *(uint8_t*)0x7fff001fefe1 = t849;
    *(uint64_t*)0x7fff001fefe0 = v10210;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10186;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t850;
    *(uint8_t*)0x7fff001fefd6 = t851;
    *(uint8_t*)0x7fff001fefd5 = t852;
    *(uint8_t*)0x7fff001fefd4 = t853;
    *(uint8_t*)0x7fff001fefd3 = t854;
    *(uint8_t*)0x7fff001fefd2 = t855;
    *(uint8_t*)0x7fff001fefd1 = t856;
    *(uint64_t*)0x7fff001fefd0 = v10196;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t857;
    *(uint8_t*)0x7fff001fefce = t858;
    *(uint8_t*)0x7fff001fefcd = t859;
    *(uint8_t*)0x7fff001fefcc = t860;
    *(uint8_t*)0x7fff001fefcb = t861;
    *(uint8_t*)0x7fff001fefca = t862;
    *(uint8_t*)0x7fff001fefc9 = t863;
    *(uint64_t*)0x7fff001fefc8 = v10228;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t864;
    *(uint8_t*)0x7fff001fefc6 = t865;
    *(uint8_t*)0x7fff001fefc5 = t866;
    *(uint8_t*)0x7fff001fefc4 = t867;
    *(uint8_t*)0x7fff001fefc3 = t868;
    *(uint8_t*)0x7fff001fefc2 = t869;
    *(uint8_t*)0x7fff001fefc1 = t870;
    *(uint64_t*)0x7fff001fefc0 = v10218;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t871;
    *(uint8_t*)0x7fff001fefbe = t872;
    *(uint8_t*)0x7fff001fefbd = t873;
    *(uint8_t*)0x7fff001fefbc = t874;
    *(uint8_t*)0x7fff001fefbb = t875;
    *(uint8_t*)0x7fff001fefba = t876;
    *(uint8_t*)0x7fff001fefb9 = t877;
    *(uint64_t*)0x7fff001fefb8 = v10226;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t878;
    *(uint8_t*)0x7fff001fef16 = t879;
    *(uint8_t*)0x7fff001fef15 = t880;
    *(uint8_t*)0x7fff001fef14 = t881;
    *(uint8_t*)0x7fff001fef13 = t882;
    *(uint8_t*)0x7fff001fef12 = t883;
    *(uint8_t*)0x7fff001fef11 = t884;
    *(uint64_t*)0x7fff001fef10 = v10232;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t885;
    *(uint8_t*)0xc7ac146427047829 = t885;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t886;
    *(uint8_t*)0xc7ac146427047829 = t886;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t887;
    *(uint8_t*)0xc7ac146427047829 = t887;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t888;
    *(uint8_t*)0xc7ac146427047829 = t888;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t889;
    *(uint8_t*)0xc7ac146427047829 = t889;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t890;
    *(uint8_t*)0xc7ac146427047829 = t890;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t891;
    *(uint8_t*)0xc7ac146427047829 = t891;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t892;
    *(uint8_t*)0xc7ac146427047829 = t892;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t893;
    *(uint8_t*)0xc7ac146427047829 = t893;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t894;
    *(uint8_t*)0xc7ac146427047829 = t894;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t895;
    *(uint8_t*)0xc7ac146427047829 = t895;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t896;
    *(uint8_t*)0xc7ac146427047829 = t896;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t897;
    *(uint8_t*)0xc7ac146427047829 = t897;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t898;
    *(uint8_t*)0xc7ac146427047829 = t898;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t899;
    *(uint8_t*)0xc7ac146427047829 = t899;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t900;
    *(uint8_t*)0xc7ac146427047829 = t900;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t901;
    *(uint8_t*)0xc7ac146427047829 = t901;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t902;
    *(uint8_t*)0xc7ac146427047829 = t902;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t903;
    *(uint8_t*)0xc7ac146427047829 = t903;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t904;
    *(uint8_t*)0xc7ac146427047829 = t904;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t905;
    *(uint8_t*)0xc7ac146427047829 = t905;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t906;
    *(uint8_t*)0xc7ac146427047829 = t906;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t907;
    *(uint8_t*)0xc7ac146427047829 = t907;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t908;
    *(uint8_t*)0xc7ac146427047829 = t908;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t909;
    *(uint8_t*)0xc7ac146427047829 = t909;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t910;
    *(uint8_t*)0xc7ac146427047829 = t910;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t911;
    *(uint8_t*)0xc7ac146427047829 = t911;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t912;
    *(uint8_t*)0xc7ac146427047829 = t912;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t913;
    *(uint8_t*)0xc7ac146427047829 = t913;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t914;
    *(uint8_t*)0xc7ac146427047829 = t914;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t915;
    *(uint8_t*)0xc7ac146427047829 = t915;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t916;
    *(uint8_t*)0xc7ac146427047829 = t916;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t917;
    *(uint8_t*)0xc7ac146427047829 = t917;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t918;
    *(uint8_t*)0xc7ac146427047829 = t918;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t919;
    *(uint8_t*)0xc7ac146427047829 = t919;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t920;
    *(uint8_t*)0xc7ac146427047829 = t920;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t921;
    *(uint8_t*)0xc7ac146427047829 = t921;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t922;
    *(uint8_t*)0xc7ac146427047829 = t922;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t923;
    *(uint8_t*)0xc7ac146427047829 = t923;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t924;
    *(uint8_t*)0xc7ac146427047829 = t924;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t925;
    *(uint8_t*)0xc7ac146427047829 = t925;
```
