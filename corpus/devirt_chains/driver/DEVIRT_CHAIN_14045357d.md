# Devirtualized pseudocode — chain driver_14045357d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045357d` |
| seed | `0x602d2045e1a835eb` |
| insns_emulated | `3915` |
| expected_insns | `1248` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ceed` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1165 |
| raw mem_writes | 6517 |
| stmts after lifting | 2556 |
| constant-only writes before fold | 1389 |
| constant-only writes after fold  | 1389 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 769 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ceef
```

## CSE common sub-expressions

```
    t1 = (v5256 ^ v5254)
    t2 = (v5258 * v5254)
    t3 = (v5269 >> 0x3c)
    t4 = (v5278 >> 0x20)
    t5 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
    t6 = (v5287 ^ v5265)
    t7 = (v5303 ^ v5301)
    t8 = (v5307 * v5301)
    t9 = (v5318 >> 0x3c)
   t10 = (v5327 >> 0x20)
   t11 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t12 = (v5294 * v5254)
   t13 = (v5336 ^ v5314)
   t14 = (v5347 * v5301)
   t15 = (v5354 ^ v5343)
   t16 = (v5367 ^ v5365)
   t17 = (v5369 * v5365)
   t18 = (v5380 >> 0x3c)
   t19 = (v5389 >> 0x20)
   t20 = (v5391 >> (zext<64>(extract<7:0>(v5382)) & 0x3f))
   t21 = (v5405 ^ v5358)
   t22 = (v5398 ^ v5376)
   t23 = (v5414 * v5365)
   t24 = (v5421 ^ v5343)
   t25 = (v5432 ^ v5425)
   t26 = (v5434 | v5407)
   t27 = concat(0x0, ((v5503 == 1) ? 0x1 : 0x0))
   t28 = (v5509 ^ v5507)
   t29 = (v5511 * v5507)
   t30 = (v5522 >> 0x3c)
   t31 = (v5531 >> 0x20)
   t32 = (v5533 >> (zext<64>(extract<7:0>(v5524)) & 0x3f))
   t33 = (v5540 ^ v5518)
   t34 = (v5547 * v5507)
   t35 = concat(0x0, (0x1 & ((v5503 == 1) ? 0x1 : 0x0)))
   t36 = (v5554 ^ v5343)
   t37 = concat(0x0, ((v5587 == 1) ? 0x1 : 0x0))
   t38 = (v5595 ^ v5593)
   t39 = (v5597 * v5593)
   t40 = (v5608 >> 0x3c)
   t41 = (v5617 >> 0x20)
   t42 = (v5619 >> (zext<64>(extract<7:0>(v5610)) & 0x3f))
   t43 = zext<?>(v5634)
   t44 = zext<?>(v5637)
   t45 = (v5626 ^ v5604)
   t46 = (v5656 * v5593)
   t47 = (v5663 ^ v5343)
   t48 = (v5667 - v5674)
   t49 = (v5690 + v5682)
   t50 = (v5692 * v5638)
   t51 = (v5700 + v5674)
   t52 = (v5716 ^ v5714)
   t53 = (v5718 * v5714)
   t54 = (v5729 >> 0x3c)
   t55 = (v5738 >> 0x20)
   t56 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
   t57 = (v5747 ^ v5725)
   t58 = (v5763 ^ v5761)
   t59 = (v5765 * v5761)
   t60 = (v5776 >> 0x3c)
   t61 = (v5785 >> 0x20)
   t62 = (v5787 >> (zext<64>(extract<7:0>(v5778)) & 0x3f))
   t63 = (v5754 * v5714)
   t64 = (v5794 ^ v5772)
   t65 = (v5805 * v5761)
   t66 = (v5812 ^ v5801)
   t67 = (v5825 ^ v5823)
   t68 = (v5827 * v5823)
   t69 = (v5838 >> 0x3c)
   t70 = (v5847 >> 0x20)
   t71 = (v5849 >> (zext<64>(extract<7:0>(v5840)) & 0x3f))
   t72 = (v5863 ^ v5816)
   t73 = (v5856 ^ v5834)
   t74 = (v5872 * v5823)
   t75 = (v5879 ^ v5801)
   t76 = (v5890 ^ v5883)
   t77 = (v5910 - v5712)
   t78 = (v5892 | v5865)
   t79 = concat(extract<63:8>(v5941), ((v5946 == 1) ? 0x1 : 0x0))
   t80 = concat(extract<63:8>(v5941), (((v5946 == 1) ? 0x1 : 0x0) & 0x1))
   t81 = (v5959 ^ v5957)
   t82 = (v5972 * v5957)
   t83 = (v5983 >> 0x3c)
   t84 = (v5992 >> 0x20)
   t85 = (v5994 >> (zext<64>(extract<7:0>(v5985)) & 0x3f))
   t86 = (v6001 ^ v5979)
   t87 = (v6008 * v5957)
   t88 = (v6015 ^ v5801)
   t89 = concat(0x0, ((v6034 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v6064)
   t91 = zext<?>(v6067)
   t92 = (v6090 ^ v6088)
   t93 = (v6092 * v6088)
   t94 = (v6103 >> 0x3c)
   t95 = (v6112 >> 0x20)
   t96 = (v6114 >> (zext<64>(extract<7:0>(v6105)) & 0x3f))
   t97 = (v6121 ^ v6099)
   t98 = (v6128 * v6088)
   t99 = (v6135 ^ v5801)
  t100 = (v6157 - v5920)
  t101 = (v6159 - v5939)
  t102 = (v6179 + v6169)
  t103 = (v6181 * v6075)
  t104 = (v6177 + v6376)
  t105 = (v6419 + v6167)
  t106 = (v6453 - v6432)
  t107 = (v6668 - v6440)
  t108 = (v6670 - v6406)
  t109 = (v6678 - v6376)
  t110 = (v6702 + v6694)
  t111 = (v6741 ^ v6737)
  t112 = (v6743 * v6737)
  t113 = (v6754 >> 0x3c)
  t114 = (v6763 >> 0x20)
  t115 = (v6765 >> (zext<64>(extract<7:0>(v6756)) & 0x3f))
  t116 = (v6779 - v6729)
  t117 = (v6772 ^ v6750)
  t118 = (v6789 * v6737)
  t119 = (v6802 ^ v6800)
  t120 = (v6804 * v6800)
  t121 = (v6815 >> 0x3c)
  t122 = (v6824 >> 0x20)
  t123 = (v6826 >> (zext<64>(extract<7:0>(v6817)) & 0x3f))
  t124 = (v6833 ^ v6811)
  t125 = (v6840 * v6800)
  t126 = (v6847 ^ v6796)
  t127 = (v6860 ^ v6858)
  t128 = (v6862 * v6858)
  t129 = (v6873 >> 0x3c)
  t130 = (v6882 >> 0x20)
  t131 = (v6884 >> (zext<64>(extract<7:0>(v6875)) & 0x3f))
  t132 = (v6898 ^ v6851)
  t133 = (v6891 ^ v6869)
  t134 = (v6907 * v6858)
  t135 = (v6914 ^ v6796)
  t136 = (v6925 ^ v6918)
  t137 = (v6927 | v6900)
  t138 = concat(extract<63:8>(v6964), ((v6969 == 1) ? 0x1 : 0x0))
  t139 = (v6975 ^ v6973)
  t140 = (v6977 * v6973)
  t141 = (v6988 >> 0x3c)
  t142 = (v6997 >> 0x20)
  t143 = (v6999 >> (zext<64>(extract<7:0>(v6990)) & 0x3f))
  t144 = concat(extract<63:8>(v6964), 0x0)
  t145 = (v7006 ^ v6984)
  t146 = (v7020 * v6973)
  t147 = (v7027 ^ v6796)
  t148 = concat(0x0, ((v7046 == 1) ? 0x1 : 0x0))
  t149 = (v6739 ^ v7078)
  t150 = (v7080 * v7078)
  t151 = (v7091 >> 0x3c)
  t152 = (v7100 >> 0x20)
  t153 = (v7102 >> (zext<64>(extract<7:0>(v7093)) & 0x3f))
  t154 = (v7109 ^ v7087)
  t155 = (v7116 * v7078)
  t156 = (v7123 ^ v6796)
  t157 = (v7145 - v7147)
  t158 = (v7149 - v6177)
  t159 = (v7157 - v6376)
  t160 = (v7197 + v7189)
  t161 = (v7207 + v5101)
  t162 = (v7209 + v6419)
  t163 = concat(extract<63:8>(v7258), 0x0)
  t164 = concat(extract<63:8>(v7258), 0x34)
  t165 = zext<?>(v7323)
  t166 = zext<?>(v7333)
  t167 = (v7341 - v7343)
  t168 = zext<?>(v7353)
  t169 = zext<?>(v7363)
  t170 = (v7364 * v7345)
  t171 = -(v7343)
  t172 = (v7403 - v7399)
  t173 = (v7345 - v7399)
  t174 = (v7399 + v7343)
  t175 = (v7520 - v7522)
  t176 = (v7568 + v7522)
  t177 = (v7593 | v7319)
  t178 = (v7600 * v7618)
  t179 = (v7626 * v7624)
  t180 = (v7628 + v2800)
  t181 = (v7620 * v7640)
  t182 = (v7648 + v7642)
  t183 = (v7660 + v7642)
  t184 = (v7652 * v7361)
  t185 = (v7632 + v7672)
  t186 = (v7664 - v7672)
  t187 = zext<?>(v7733)
  t188 = zext<?>(v7741)
  t189 = zext<?>(v7756)
  t190 = zext<?>(v7759)
  t191 = zext<?>(v7767)
  t192 = (v7731 >> 0x1d)
  t193 = zext<?>(v7789)
  t194 = zext<?>(v7792)
  t195 = zext<?>(v7809)
  t196 = zext<?>(v7812)
  t197 = concat(0x0, (((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v7881)
  t199 = zext<?>(v7897)
  t200 = zext<?>(v7906)
  t201 = (v7898 << 0x1d)
  t202 = (v7928 >> 0x3a)
  t203 = concat(0x0, extract<7:0>(v7930))
  t204 = concat(extract<63:8>(v7793), 0x0)
  t205 = (0xfffffffffffc2f4b + (v8004 + v8006))
  t206 = concat(extract<63:8>(v8047), (((~(v7998) & ~(v8002)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v8073)
  t208 = zext<?>(v8082)
  t209 = concat(extract<63:8>(v8083), ((v8096 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, ((((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0) & ((v8096 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, (((((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0) & ((v8096 == 1) ? 0x1 : 0x0)) | (((~(v7998) & ~(v8002)) == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, ((((((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0) & ((v8096 == 1) ? 0x1 : 0x0)) | (((~(v7998) & ~(v8002)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7930)))
  t213 = concat(0x0, (extract<7:0>(v7930) - ((((((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0) & ((v8096 == 1) ? 0x1 : 0x0)) | (((~(v7998) & ~(v8002)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7930))))
  t214 = (v8146 & v7921)
  t215 = zext<?>(v8156)
  t216 = (v8157 << 0x3a)
  t217 = (v8148 | v8159)
  t218 = (v8173 - v8166)
  t219 = (v8183 + v8166)
  t220 = (v8265 * v8267)
  t221 = (v8234 + v8269)
  t222 = -(v8273)
  t223 = (v8281 + v4033)
  t224 = -(v8289)
  t225 = (v8269 + v8315)
  t226 = (v8305 - v8315)
  t227 = (v8238 + v8319)
  t228 = (v8257 - v8319)
  t229 = (v8327 * v8351)
  t230 = (v8335 + v8353)
  t231 = (v8343 - v8353)
  t232 = (v8417 | v8351)
  t233 = zext<?>(v8428)
  t234 = zext<?>(v8436)
  t235 = (v8446 * v8409)
  t236 = (v8419 * v8478)
  t237 = (v8478 - v8486)
  t238 = (v8166 - v8490)
  t239 = (v8578 - v8570)
  t240 = (v8580 + v8588)
  t241 = (v8609 | v8351)
  t242 = (v8616 | v8267)
  t243 = (v8623 * v8590)
  t244 = (v8640 - v8632)
  t245 = (v8648 + v8588)
  t246 = (v8590 - v8632)
  t247 = (v8632 + v8570)
  t248 = (v8704 + v8696)
  t249 = (v8733 + v6139)
  t250 = (v8735 + v8747)
  t251 = (v8755 * v8351)
  t252 = (v8763 - v8771)
  t253 = (v8783 + v8775)
  t254 = (v8802 - v8771)
  t255 = (v8842 + v8834)
  t256 = (v8908 + v7127)
  t257 = (v8946 + v8938)
  t258 = (v9016 | v8630)
  t259 = (v9025 * v9018)
  t260 = (v9018 * v9031)
  t261 = (v9037 + v9033)
  t262 = (v9033 - v9047)
  t263 = (v9051 + v8004)
  t264 = (v9059 * v8351)
  t265 = (v9051 - v9061)
  t266 = (v9073 + v9065)
  t267 = (v8004 + v9087)
  t268 = (v9117 + v9115)
  t269 = (v9027 + v8886)
  t270 = (v9131 + v9047)
  t271 = (v9139 + v9061)
  t272 = (v9179 + v9171)
  t273 = (v9181 + v8008)
  t274 = extract<63:56>(v2048)
  t275 = extract<55:48>(v2048)
  t276 = extract<47:40>(v2048)
  t277 = extract<39:32>(v2048)
  t278 = extract<31:24>(v2048)
  t279 = extract<23:16>(v2048)
  t280 = extract<15:8>(v2048)
  t281 = extract<63:56>(v2050)
  t282 = extract<55:48>(v2050)
  t283 = extract<47:40>(v2050)
  t284 = extract<39:32>(v2050)
  t285 = extract<31:24>(v2050)
  t286 = extract<23:16>(v2050)
  t287 = extract<15:8>(v2050)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2051)
  t310 = extract<55:48>(v2051)
  t311 = extract<47:40>(v2051)
  t312 = extract<39:32>(v2051)
  t313 = extract<31:24>(v2051)
  t314 = extract<23:16>(v2051)
  t315 = extract<15:8>(v2051)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2057)
  t331 = extract<55:48>(v2057)
  t332 = extract<47:40>(v2057)
  t333 = extract<39:32>(v2057)
  t334 = extract<31:24>(v2057)
  t335 = extract<23:16>(v2057)
  t336 = extract<15:8>(v2057)
  t337 = extract<63:56>(v2403)
  t338 = extract<55:48>(v2403)
  t339 = extract<47:40>(v2403)
  t340 = extract<39:32>(v2403)
  t341 = extract<31:24>(v2403)
  t342 = extract<23:16>(v2403)
  t343 = extract<15:8>(v2403)
  t344 = extract<63:56>(v2059)
  t345 = extract<55:48>(v2059)
  t346 = extract<47:40>(v2059)
  t347 = extract<39:32>(v2059)
  t348 = extract<31:24>(v2059)
  t349 = extract<23:16>(v2059)
  t350 = extract<15:8>(v2059)
  t351 = extract<63:56>(v2049)
  t352 = extract<55:48>(v2049)
  t353 = extract<47:40>(v2049)
  t354 = extract<39:32>(v2049)
  t355 = extract<31:24>(v2049)
  t356 = extract<23:16>(v2049)
  t357 = extract<15:8>(v2049)
  t358 = extract<63:56>(v5114)
  t359 = extract<55:48>(v5114)
  t360 = extract<47:40>(v5114)
  t361 = extract<39:32>(v5114)
  t362 = extract<31:24>(v5114)
  t363 = extract<23:16>(v5114)
  t364 = extract<15:8>(v5114)
  t365 = extract<63:56>(v5127)
  t366 = extract<55:48>(v5127)
  t367 = extract<47:40>(v5127)
  t368 = extract<39:32>(v5127)
  t369 = extract<31:24>(v5127)
  t370 = extract<23:16>(v5127)
  t371 = extract<15:8>(v5127)
  t372 = extract<63:56>(v5140)
  t373 = extract<55:48>(v5140)
  t374 = extract<47:40>(v5140)
  t375 = extract<39:32>(v5140)
  t376 = extract<31:24>(v5140)
  t377 = extract<23:16>(v5140)
  t378 = extract<15:8>(v5140)
  t379 = extract<63:56>(v5153)
  t380 = extract<55:48>(v5153)
  t381 = extract<47:40>(v5153)
  t382 = extract<39:32>(v5153)
  t383 = extract<31:24>(v5153)
  t384 = extract<23:16>(v5153)
  t385 = extract<15:8>(v5153)
  t386 = extract<63:56>(v5166)
  t387 = extract<55:48>(v5166)
  t388 = extract<47:40>(v5166)
  t389 = extract<39:32>(v5166)
  t390 = extract<31:24>(v5166)
  t391 = extract<23:16>(v5166)
  t392 = extract<15:8>(v5166)
  t393 = extract<63:56>(v5181)
  t394 = extract<55:48>(v5181)
  t395 = extract<47:40>(v5181)
  t396 = extract<39:32>(v5181)
  t397 = extract<31:24>(v5181)
  t398 = extract<23:16>(v5181)
  t399 = extract<15:8>(v5181)
  t400 = (v5565 - v5572)
  t401 = (0x1 & ((v5503 == 1) ? 0x1 : 0x0))
  t402 = zext<?>(v5633)
  t403 = (extract<31:0>(v5591) & v5634)
  t404 = extract<63:56>(v5638)
  t405 = extract<55:48>(v5638)
  t406 = extract<47:40>(v5638)
  t407 = extract<39:32>(v5638)
  t408 = extract<31:24>(v5637)
  t409 = extract<23:16>(v5637)
  t410 = extract<15:8>(v5637)
  t411 = extract<63:56>(v5305)
  t412 = extract<55:48>(v5305)
  t413 = extract<47:40>(v5305)
  t414 = extract<39:32>(v5305)
  t415 = extract<31:24>(v5305)
  t416 = extract<23:16>(v5305)
  t417 = extract<15:8>(v5305)
  t418 = (v6019 - v6026)
  t419 = (((v5946 == 1) ? 0x1 : 0x0) & 0x1)
  t420 = zext<?>(v6063)
  t421 = (extract<31:0>(v6061) & v6064)
  t422 = extract<63:56>(v6068)
  t423 = extract<55:48>(v6068)
  t424 = extract<47:40>(v6068)
  t425 = extract<39:32>(v6068)
  t426 = extract<31:24>(v6067)
  t427 = extract<23:16>(v6067)
  t428 = extract<15:8>(v6067)
  t429 = extract<63:56>(v6139)
  t430 = extract<55:48>(v6139)
  t431 = extract<47:40>(v6139)
  t432 = extract<39:32>(v6139)
  t433 = extract<31:24>(v6139)
  t434 = extract<23:16>(v6139)
  t435 = extract<15:8>(v6139)
  t436 = extract<63:56>(v6177)
  t437 = extract<55:48>(v6177)
  t438 = extract<47:40>(v6177)
  t439 = extract<39:32>(v6177)
  t440 = extract<31:24>(v6177)
  t441 = extract<23:16>(v6177)
  t442 = extract<15:8>(v6177)
  t443 = extract<63:56>(v6419)
  t444 = extract<55:48>(v6419)
  t445 = extract<47:40>(v6419)
  t446 = extract<39:32>(v6419)
  t447 = extract<31:24>(v6419)
  t448 = extract<23:16>(v6419)
  t449 = extract<15:8>(v6419)
  t450 = extract<63:56>(v6167)
  t451 = extract<55:48>(v6167)
  t452 = extract<47:40>(v6167)
  t453 = extract<39:32>(v6167)
  t454 = extract<31:24>(v6167)
  t455 = extract<23:16>(v6167)
  t456 = extract<15:8>(v6167)
  t457 = (v7031 - v7038)
  t458 = extract<63:56>(v7127)
  t459 = extract<55:48>(v7127)
  t460 = extract<47:40>(v7127)
  t461 = extract<39:32>(v7127)
  t462 = extract<31:24>(v7127)
  t463 = extract<23:16>(v7127)
  t464 = extract<15:8>(v7127)
  t465 = extract<63:56>(v7258)
  t466 = extract<55:48>(v7258)
  t467 = extract<47:40>(v7258)
  t468 = extract<39:32>(v7258)
  t469 = extract<31:24>(v7258)
  t470 = extract<23:16>(v7258)
  t471 = extract<15:8>(v7258)
  t472 = (v5637 | 0x34)
  t473 = (0x34 & v7323)
  t474 = (v7333 & 0x1)
  t475 = (v7353 | v6067)
  t476 = extract<63:56>(v7494)
  t477 = extract<55:48>(v7494)
  t478 = extract<47:40>(v7494)
  t479 = extract<39:32>(v7494)
  t480 = extract<31:24>(v7494)
  t481 = extract<23:16>(v7494)
  t482 = extract<15:8>(v7494)
  t483 = extract<63:56>(v7572)
  t484 = extract<55:48>(v7572)
  t485 = extract<47:40>(v7572)
  t486 = extract<39:32>(v7572)
  t487 = extract<31:24>(v7572)
  t488 = extract<23:16>(v7572)
  t489 = extract<15:8>(v7572)
  t490 = extract<63:56>(v7600)
  t491 = extract<55:48>(v7600)
  t492 = extract<47:40>(v7600)
  t493 = extract<39:32>(v7600)
  t494 = extract<31:24>(v7600)
  t495 = extract<23:16>(v7600)
  t496 = extract<15:8>(v7600)
  t497 = extract<31:0>(v7731)
  t498 = (v7756 & 0x1fffffff)
  t499 = (v7741 & 0x1fffffff)
  t500 = extract<31:0>(v7782)
  t501 = (v7789 & 0x1fffffff)
  t502 = -(v7767)
  t503 = (v7809 & 0x1fffffff)
  t504 = -(extract<31:0>(v7852))
  t505 = (0x1fffffff & v7897)
  t506 = (v7906 - v7881)
  t507 = extract<63:56>(v8008)
  t508 = extract<55:48>(v8008)
  t509 = extract<47:40>(v8008)
  t510 = extract<39:32>(v8008)
  t511 = extract<31:24>(v8008)
  t512 = extract<23:16>(v8008)
  t513 = extract<15:8>(v8008)
  t514 = extract<63:56>(v8034)
  t515 = extract<55:48>(v8034)
  t516 = extract<47:40>(v8034)
  t517 = extract<39:32>(v8034)
  t518 = extract<31:24>(v8034)
  t519 = extract<23:16>(v8034)
  t520 = extract<15:8>(v8034)
  t521 = extract<63:56>(v8047)
  t522 = extract<55:48>(v8047)
  t523 = extract<47:40>(v8047)
  t524 = extract<39:32>(v8047)
  t525 = extract<31:24>(v8047)
  t526 = extract<23:16>(v8047)
  t527 = extract<15:8>(v8047)
  t528 = extract<63:56>(v7721)
  t529 = extract<55:48>(v7721)
  t530 = extract<47:40>(v7721)
  t531 = extract<39:32>(v7721)
  t532 = extract<31:24>(v7721)
  t533 = extract<23:16>(v7721)
  t534 = extract<15:8>(v7721)
  t535 = (v7812 + extract<31:0>(v7852))
  t536 = -(v8073)
  t537 = (v8082 & 0x1fffffff)
  t538 = (extract<7:0>(v7930) - ((((((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0) & ((v8096 == 1) ? 0x1 : 0x0)) | (((~(v7998) & ~(v8002)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7930)))
  t539 = zext<?>(v8155)
  t540 = extract<63:56>(v8187)
  t541 = extract<55:48>(v8187)
  t542 = extract<47:40>(v8187)
  t543 = extract<39:32>(v8187)
  t544 = extract<31:24>(v8187)
  t545 = extract<23:16>(v8187)
  t546 = extract<15:8>(v8187)
  t547 = extract<63:56>(v8377)
  t548 = extract<55:48>(v8377)
  t549 = extract<47:40>(v8377)
  t550 = extract<39:32>(v8377)
  t551 = extract<31:24>(v8377)
  t552 = extract<23:16>(v8377)
  t553 = extract<15:8>(v8377)
  t554 = (0x35 & extract<31:0>(v8419))
  t555 = (v8428 & 0x1)
  t556 = extract<63:56>(v8457)
  t557 = extract<55:48>(v8457)
  t558 = extract<47:40>(v8457)
  t559 = extract<39:32>(v8457)
  t560 = extract<31:24>(v8457)
  t561 = extract<23:16>(v8457)
  t562 = extract<15:8>(v8457)
  t563 = extract<63:56>(v8540)
  t564 = extract<55:48>(v8540)
  t565 = extract<47:40>(v8540)
  t566 = extract<39:32>(v8540)
  t567 = extract<31:24>(v8540)
  t568 = extract<23:16>(v8540)
  t569 = extract<15:8>(v8540)
  t570 = extract<63:56>(v8714)
  t571 = extract<55:48>(v8714)
  t572 = extract<47:40>(v8714)
  t573 = extract<39:32>(v8714)
  t574 = extract<31:24>(v8714)
  t575 = extract<23:16>(v8714)
  t576 = extract<15:8>(v8714)
  t577 = extract<63:56>(v8858)
  t578 = extract<55:48>(v8858)
  t579 = extract<47:40>(v8858)
  t580 = extract<39:32>(v8858)
  t581 = extract<31:24>(v8858)
  t582 = extract<23:16>(v8858)
  t583 = extract<15:8>(v8858)
  t584 = extract<7:0>(v9255)
  t585 = (0x2 * extract<7:0>(v9255))
  t586 = (0x3 * extract<7:0>(v9255))
  t587 = (0x4 * extract<7:0>(v9255))
  t588 = (0x5 * extract<7:0>(v9255))
  t589 = (0x6 * extract<7:0>(v9255))
  t590 = (0x7 * extract<7:0>(v9255))
  t591 = (0x8 * extract<7:0>(v9255))
  t592 = (0x9 * extract<7:0>(v9255))
  t593 = (0xa * extract<7:0>(v9255))
  t594 = (0xb * extract<7:0>(v9255))
  t595 = (0xc * extract<7:0>(v9255))
  t596 = (0xd * extract<7:0>(v9255))
  t597 = (0xe * extract<7:0>(v9255))
  t598 = (0xf * extract<7:0>(v9255))
  t599 = (0x10 * extract<7:0>(v9255))
  t600 = (0x11 * extract<7:0>(v9255))
  t601 = (0x12 * extract<7:0>(v9255))
  t602 = (0x13 * extract<7:0>(v9255))
  t603 = (0x14 * extract<7:0>(v9255))
  t604 = (0x15 * extract<7:0>(v9255))
  t605 = (0x16 * extract<7:0>(v9255))
  t606 = (0x17 * extract<7:0>(v9255))
  t607 = (0x18 * extract<7:0>(v9255))
  t608 = (0x19 * extract<7:0>(v9255))
  t609 = (0x1a * extract<7:0>(v9255))
  t610 = (0x1b * extract<7:0>(v9255))
  t611 = (0x1c * extract<7:0>(v9255))
  t612 = (0x1d * extract<7:0>(v9255))
  t613 = (0x1e * extract<7:0>(v9255))
  t614 = (0x1f * extract<7:0>(v9255))
  t615 = (0x20 * extract<7:0>(v9255))
  t616 = (0x21 * extract<7:0>(v9255))
  t617 = (0x22 * extract<7:0>(v9255))
  t618 = (0x23 * extract<7:0>(v9255))
  t619 = (0x24 * extract<7:0>(v9255))
  t620 = (0x25 * extract<7:0>(v9255))
  t621 = (0x26 * extract<7:0>(v9255))
  t622 = (0x27 * extract<7:0>(v9255))
  t623 = (0x28 * extract<7:0>(v9255))
  t624 = (0x29 * extract<7:0>(v9255))
  t625 = (0x2a * extract<7:0>(v9255))
  t626 = (0x2b * extract<7:0>(v9255))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008cb3a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cca441: mov rbp, rsp
    rbp = v2770;

    // 0x140cca44b: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140cca453: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140cca47f: mov rax, rcx
    rax = v2800;

    // 0x140cca48d: mov r8, r12
    r8 = v2673;

    // 0x140cca497: mov r12, rcx
    r12 = v2800;

    // 0x140cca4b2: mov rdi, rcx
    rdi = v2904;

    // 0x140cca4d8: mov rdx, rcx
    rdx = v2944;

    // 0x140cca4f9: mov rax, r9
    rax = v2792;

    // 0x140cca502: imul rcx, rdx
    rcx = v2988;

    // 0x140cca509: mov r9, rdi
    r9 = v3000;

    // 0x140cca55b: imul rax, rdi
    rax = v3092;

    // 0x140cca55f: mov rdi, rax
    rdi = v3100;

    // 0x140cca598: mov r10, rcx
    r10 = v3175;

    // 0x140cca59f: mov r14, qword ptr [r8 + 0xf0]
    r14 = v2406;

    // 0x140cca5a6: mov rsi, r14
    rsi = v3190;

    // 0x140cca5b7: mov rax, rsi
    rax = v3194;

    // 0x140cca5bd: mov rcx, rax
    rcx = v3205;

    // 0x140cca601: mov r10, rax
    r10 = v3277;

    // 0x140cca604: add r10, rcx
    r10 = v3210;

    // 0x140cca634: mov rcx, r10
    rcx = v3284;

    // 0x140cca641: mov rdi, r10
    rdi = v3284;

    // 0x140cca673: mov rax, r10
    rax = v3284;

    // 0x140cca6d0: mov r10, rax
    r10 = v3642;

    // 0x140cca6df: mov rsi, r14
    rsi = v3190;

    // 0x140cca6e5: mov rbx, r14
    rbx = v3190;

    // 0x140cca6fd: mov rdx, rcx
    rdx = v3700;

    // 0x140cca70b: add rdx, r15
    rdx = v3713;

    // 0x140cca715: mov rax, r11
    rax = v3725;

    // 0x140cca71c: add rax, rdx
    rax = v3717;

    // 0x140cca72c: add r9, r9
    r9 = v3748;

    // 0x140cca739: add rdi, rax
    rdi = v3763;

    // 0x140cca73c: mov r8, rdi
    r8 = v3765;

    // 0x140cca73f: sub rdi, r9
    rdi = v3765;

    // 0x140cca77c: imul r11, qword ptr [rbp - 8]
    r11 = v3858;

    // 0x140cca781: mov r9, rdx
    r9 = v3717;

    // 0x140cca794: mov rbx, rax
    rbx = v3738;

    // 0x140cca7a7: mov r14, rdx
    r14 = v3875;

    // 0x140cca809: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4059;

    // 0x140cca815: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2800;

    // 0x140cca845: mov rcx, r10
    rcx = v4155;

    // 0x140cca848: mov r9, qword ptr [rbp - 8]
    r9 = v2944;

    // 0x140cca84c: imul rcx, r9
    rcx = v4163;

    // 0x140cca85a: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2794;

    // 0x140cca87e: mov r11, qword ptr [rbp - 0x60]
    r11 = v3175;

    // 0x140cca886: add rsi, r8
    rsi = v4216;

    // 0x140cca8a3: sub r10, r8
    r10 = v4268;

    // 0x140cca8ae: mov rbx, rdi
    rbx = v4266;

    // 0x140cca8d0: mov rax, r13
    rax = v4342;

    // 0x140cca8d6: mov rcx, rax
    rcx = v4346;

    // 0x140cca8d9: imul rcx, r9
    rcx = v4354;

    // 0x140cca8ea: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2673;

    // 0x140cca8f1: mov r10, qword ptr [r8 + 0xc0]
    r10 = v2390;

    // 0x140cca918: mov r14, r11
    r14 = v4224;

    // 0x140cca91b: add rsi, r8
    rsi = v4407;

    // 0x140cca925: sub rax, r8
    rax = v4415;

    // 0x140cca953: mov rsi, r13
    rsi = v4342;

    // 0x140cca959: mov rcx, rsi
    rcx = v4514;

    // 0x140cca95c: mov r8, rsi
    r8 = v4514;

    // 0x140cca95f: imul rcx, r9
    rcx = v4522;

    // 0x140cca96d: mov r11, r15
    r11 = v4173;

    // 0x140cca99b: add rsi, rdi
    rsi = v4586;

    // 0x140cca9a5: sub r8, rdi
    r8 = v4588;

    // 0x140cca9a8: mov r15, r8
    r15 = v4619;

    // 0x140cca9b8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2792;

    // 0x140cca9cf: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3134;

    // 0x140cca9d6: or rsi, rbx
    rsi = v4666;

    // 0x140cca9d9: mov r12, rbx
    r12 = v4299;

    // 0x140cca9e3: imul rcx, rsi
    rcx = v4658;

    // 0x140ccaa01: mov r13, r11
    r13 = v4532;

    // 0x140ccaa25: mov r9, qword ptr [rbp - 0x40]
    r9 = v2800;

    // 0x140ccaa29: mov r8, r9
    r8 = v4761;

    // 0x140ccaa33: mov rcx, r8
    rcx = v4772;

    // 0x140ccaa3a: mov rsi, r8
    rsi = v4772;

    // 0x140ccaa51: mov rbx, r9
    rbx = v4761;

    // 0x140ccaa54: mov r11, r9
    r11 = v4761;

    // 0x140ccaa5e: mov rcx, rbx
    rcx = v4821;

    // 0x140ccaa65: mov r9, rbx
    r9 = v4821;

    // 0x140ccaa87: mov rbx, r11
    rbx = v4812;

    // 0x140ccaa91: mov rcx, rbx
    rcx = v4883;

    // 0x140ccaa98: mov r14, rbx
    r14 = v4883;

    // 0x140ccaad0: mov rbx, r11
    rbx = v4812;

    // 0x140ccaada: mov rcx, rbx
    rcx = v4960;

    // 0x140ccaae1: mov r14, rbx
    r14 = v4960;

    // 0x140ccab20: mov rbx, r11
    rbx = v4812;

    // 0x140ccab2a: mov rcx, rbx
    rcx = v5058;

    // 0x140ccab31: mov r14, rbx
    r14 = v5058;

    // 0x140ccab3b: mov rax, qword ptr [rbp - 0x38]
    rax = v3000;

    // 0x140ccab3f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3100;

    // 0x140ccab46: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2673;

    // 0x140ccab4d: mov r12, qword ptr [r15]
    r12 = v2710;

    // 0x140ccab57: mov r11, qword ptr [r15 + 8]
    r11 = v2048;

    // 0x140ccab5f: mov r11, qword ptr [r15 + 0x30]
    r11 = v2050;

    // 0x140ccab67: mov r11, qword ptr [r15 + 0x88]
    r11 = v2058;

    // 0x140ccab75: mov rax, qword ptr [r15 + 0xe8]
    rax = v2051;

    // 0x140ccab83: mov r11, qword ptr [r15 + 0x150]
    r11 = v2403;

    // 0x140ccab91: mov r11, qword ptr [r15 + 0x158]
    r11 = v2059;

    // 0x140ccab98: mov r12, qword ptr [r15 + 0x170]
    r12 = v2049;

    // 0x140ccaba6: mov r15, qword ptr [rbp - 0x28]
    r15 = v3242;

    // 0x140ccabaa: mov rax, qword ptr [rbp - 0x58]
    rax = v4089;

    // 0x140ccabd7: mov rbx, rax
    rbx = v5248;

    // 0x140ccabe4: mov rdi, r11
    rdi = v5179;

    // 0x140ccabe7: xor rdi, rsi
    rdi = t1;

    // 0x140ccabea: imul rdi, rsi
    rdi = t2;

    // 0x140ccabee: mov rcx, rdi
    rcx = v5265;

    // 0x140ccabf1: shr rcx, 0x3c
    rcx = t3;

    // 0x140ccabf5: mov rax, rdi
    rax = v5265;

    // 0x140ccabf8: shr rax, 0x20
    rax = t4;

    // 0x140ccabfc: shr rax, cl
    rax = t5;

    // 0x140ccabff: xor rax, rdi
    rax = t6;

    // 0x140ccac0c: mov r9, r11
    r9 = v5179;

    // 0x140ccac0f: mov r15, r11
    r15 = v5179;

    // 0x140ccac12: xor r9, r8
    r9 = t7;

    // 0x140ccac15: imul r9, r8
    r9 = t8;

    // 0x140ccac19: mov rcx, r9
    rcx = v5314;

    // 0x140ccac1c: shr rcx, 0x3c
    rcx = t9;

    // 0x140ccac20: mov rdi, r9
    rdi = v5314;

    // 0x140ccac23: shr rdi, 0x20
    rdi = t10;

    // 0x140ccac27: shr rdi, cl
    rdi = t11;

    // 0x140ccac2a: imul rax, rsi
    rax = t12;

    // 0x140ccac2e: xor rdi, r9
    rdi = t13;

    // 0x140ccac31: imul rdi, r8
    rdi = t14;

    // 0x140ccac35: xor rdi, rax
    rdi = t15;

    // 0x140ccac42: mov r8, r11
    r8 = v5179;

    // 0x140ccac45: xor r8, rsi
    r8 = t16;

    // 0x140ccac48: imul r8, rsi
    r8 = t17;

    // 0x140ccac4c: mov rcx, r8
    rcx = v5376;

    // 0x140ccac4f: shr rcx, 0x3c
    rcx = t18;

    // 0x140ccac53: mov r9, r8
    r9 = v5376;

    // 0x140ccac56: shr r9, 0x20
    r9 = t19;

    // 0x140ccac5a: shr r9, cl
    r9 = t20;

    // 0x140ccac67: xor rcx, rdi
    rcx = t21;

    // 0x140ccac6a: xor r9, r8
    r9 = t22;

    // 0x140ccac6d: imul r9, rsi
    r9 = t23;

    // 0x140ccac71: xor r9, rax
    r9 = t24;

    // 0x140ccac7e: xor rdi, r9
    rdi = t25;

    // 0x140ccac84: mov r11, qword ptr [rbp - 8]
    r11 = v2944;

    // 0x140ccac99: sub rsi, rbx
    rsi = v5463;

    // 0x140ccac9c: mov r14, rbx
    r14 = v5252;

    // 0x140ccacad: imul rsi, r8
    rsi = v5486;

    // 0x140ccacb1: or rdi, rcx
    rdi = t26;

    // 0x140ccacb4: sete bl
    rbx = t27;

    // 0x140ccacc1: mov r8, r15
    r8 = v5305;

    // 0x140ccacc4: xor r8, rdi
    r8 = t28;

    // 0x140ccacc7: imul r8, rdi
    r8 = t29;

    // 0x140ccaccb: mov rcx, r8
    rcx = v5518;

    // 0x140ccacce: shr rcx, 0x3c
    rcx = t30;

    // 0x140ccacd2: mov r9, r8
    r9 = v5518;

    // 0x140ccacd5: shr r9, 0x20
    r9 = t31;

    // 0x140ccacd9: shr r9, cl
    r9 = t32;

    // 0x140ccacdc: xor r9, r8
    r9 = t33;

    // 0x140ccacdf: imul r9, rdi
    r9 = t34;

    // 0x140ccace3: and r11b, bl
    r11 = t35;

    // 0x140ccace6: xor r9, rax
    r9 = t36;

    // 0x140ccacf8: sete dil
    rdi = t37;

    // 0x140ccacfc: mov rbx, rdi
    rbx = v5589;

    // 0x140ccad09: mov r8, r15
    r8 = v5305;

    // 0x140ccad0c: xor r8, rdi
    r8 = t38;

    // 0x140ccad0f: imul r8, rdi
    r8 = t39;

    // 0x140ccad13: mov rcx, r8
    rcx = v5604;

    // 0x140ccad16: shr rcx, 0x3c
    rcx = t40;

    // 0x140ccad1a: mov r9, r8
    r9 = v5604;

    // 0x140ccad1d: shr r9, 0x20
    r9 = t41;

    // 0x140ccad21: shr r9, cl
    r9 = t42;

    // 0x140ccad24: movzx ecx, r11b
    rcx = t43;

    // 0x140ccad28: and ebx, ecx
    rbx = t44;

    // 0x140ccad2e: xor r9, r8
    r9 = t45;

    // 0x140ccad31: imul r9, rdi
    r9 = t46;

    // 0x140ccad35: xor r9, rax
    r9 = t47;

    // 0x140ccad38: add rsi, r14
    rsi = v5494;

    // 0x140ccad3b: sub r9, rsi
    r9 = t48;

    // 0x140ccad48: add rax, r9
    rax = t49;

    // 0x140ccad4b: imul rax, rbx
    rax = t50;

    // 0x140ccad4f: add rax, rsi
    rax = t51;

    // 0x140ccad52: mov r10, rax
    r10 = v5704;

    // 0x140ccad5f: mov rdi, r15
    rdi = v5305;

    // 0x140ccad62: xor rdi, rsi
    rdi = t52;

    // 0x140ccad65: imul rdi, rsi
    rdi = t53;

    // 0x140ccad69: mov rcx, rdi
    rcx = v5725;

    // 0x140ccad6c: shr rcx, 0x3c
    rcx = t54;

    // 0x140ccad70: mov rax, rdi
    rax = v5725;

    // 0x140ccad73: shr rax, 0x20
    rax = t55;

    // 0x140ccad77: shr rax, cl
    rax = t56;

    // 0x140ccad7a: xor rax, rdi
    rax = t57;

    // 0x140ccad87: mov r9, r15
    r9 = v5305;

    // 0x140ccad8a: xor r9, r8
    r9 = t58;

    // 0x140ccad8d: imul r9, r8
    r9 = t59;

    // 0x140ccad91: mov rcx, r9
    rcx = v5772;

    // 0x140ccad94: shr rcx, 0x3c
    rcx = t60;

    // 0x140ccad98: mov rdi, r9
    rdi = v5772;

    // 0x140ccad9b: shr rdi, 0x20
    rdi = t61;

    // 0x140ccad9f: shr rdi, cl
    rdi = t62;

    // 0x140ccada2: imul rax, rsi
    rax = t63;

    // 0x140ccada6: xor rdi, r9
    rdi = t64;

    // 0x140ccada9: imul rdi, r8
    rdi = t65;

    // 0x140ccadad: xor rdi, rax
    rdi = t66;

    // 0x140ccadba: mov r8, r15
    r8 = v5305;

    // 0x140ccadbd: xor r8, rsi
    r8 = t67;

    // 0x140ccadc0: imul r8, rsi
    r8 = t68;

    // 0x140ccadc4: mov rcx, r8
    rcx = v5834;

    // 0x140ccadc7: shr rcx, 0x3c
    rcx = t69;

    // 0x140ccadcb: mov r9, r8
    r9 = v5834;

    // 0x140ccadce: shr r9, 0x20
    r9 = t70;

    // 0x140ccadd2: shr r9, cl
    r9 = t71;

    // 0x140ccaddf: xor rcx, rdi
    rcx = t72;

    // 0x140ccade2: xor r9, r8
    r9 = t73;

    // 0x140ccade5: imul r9, rsi
    r9 = t74;

    // 0x140ccade9: xor r9, rax
    r9 = t75;

    // 0x140ccadf6: xor rsi, r9
    rsi = t76;

    // 0x140ccadfc: mov r8, qword ptr [rbp - 0x20]
    r8 = v3052;

    // 0x140ccae0d: sub rdx, r10
    rdx = t77;

    // 0x140ccae10: mov r11, r10
    r11 = v5712;

    // 0x140ccae1b: imul rdx, rdi
    rdx = v5912;

    // 0x140ccae1f: mov rbx, rdx
    rbx = v5935;

    // 0x140ccae22: or rsi, rcx
    rsi = t78;

    // 0x140ccae25: sete sil
    rsi = t79;

    // 0x140ccae29: and sil, r8b
    rsi = t80;

    // 0x140ccae36: mov r8, r15
    r8 = v5305;

    // 0x140ccae40: xor r8, rdi
    r8 = t81;

    // 0x140ccae43: imul r8, rdi
    r8 = t82;

    // 0x140ccae47: mov rcx, r8
    rcx = v5979;

    // 0x140ccae4a: shr rcx, 0x3c
    rcx = t83;

    // 0x140ccae4e: mov r9, r8
    r9 = v5979;

    // 0x140ccae51: shr r9, 0x20
    r9 = t84;

    // 0x140ccae55: shr r9, cl
    r9 = t85;

    // 0x140ccae58: xor r9, r8
    r9 = t86;

    // 0x140ccae5b: imul r9, rdi
    r9 = t87;

    // 0x140ccae5f: xor r9, rax
    r9 = t88;

    // 0x140ccae6f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4230;

    // 0x140ccae73: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4284;

    // 0x140ccae82: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4429;

    // 0x140ccae89: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4467;

    // 0x140ccae99: sete dl
    rdx = t89;

    // 0x140ccae9c: movzx ecx, sil
    rcx = t90;

    // 0x140ccaea0: and edx, ecx
    rdx = t91;

    // 0x140ccaea2: mov r10, rdx
    r10 = v6068;

    // 0x140ccaeb3: mov rsi, r15
    rsi = v5305;

    // 0x140ccaeb6: xor rsi, rdx
    rsi = t92;

    // 0x140ccaeb9: imul rsi, rdx
    rsi = t93;

    // 0x140ccaebd: mov rcx, rsi
    rcx = v6099;

    // 0x140ccaec0: shr rcx, 0x3c
    rcx = t94;

    // 0x140ccaec4: mov rdi, rsi
    rdi = v6099;

    // 0x140ccaec7: shr rdi, 0x20
    rdi = t95;

    // 0x140ccaecb: shr rdi, cl
    rdi = t96;

    // 0x140ccaece: xor rdi, rsi
    rdi = t97;

    // 0x140ccaed1: imul rdi, rdx
    rdi = t98;

    // 0x140ccaed5: xor rdi, rax
    rdi = t99;

    // 0x140ccaedf: mov rax, rdi
    rax = v6139;

    // 0x140ccaee2: sub rax, r11
    rax = t100;

    // 0x140ccaee5: mov r14, r11
    r14 = v5920;

    // 0x140ccaee8: sub rax, rbx
    rax = t101;

    // 0x140ccaeeb: mov r11, rbx
    r11 = v5939;

    // 0x140ccaef8: add r15, rax
    r15 = t102;

    // 0x140ccaf05: mov rax, r9
    rax = v6057;

    // 0x140ccaf08: xor rax, rsi
    rax = v6189;

    // 0x140ccaf0f: mov rcx, rax
    rcx = v6200;

    // 0x140ccaf16: mov rdx, rax
    rdx = v6200;

    // 0x140ccaf2d: mov r8, r9
    r8 = v6057;

    // 0x140ccaf30: xor r8, rdi
    r8 = v6236;

    // 0x140ccaf37: mov rcx, r8
    rcx = v6247;

    // 0x140ccaf3e: mov rax, r8
    rax = v6247;

    // 0x140ccaf60: mov rdi, r9
    rdi = v6057;

    // 0x140ccaf63: mov rbx, r9
    rbx = v6057;

    // 0x140ccaf66: xor rdi, rsi
    rdi = v6298;

    // 0x140ccaf6d: mov rcx, rdi
    rcx = v6311;

    // 0x140ccaf74: mov r8, rdi
    r8 = v6311;

    // 0x140ccafa2: imul r15, r10
    r15 = t103;

    // 0x140ccafa6: mov rsi, r13
    rsi = v4728;

    // 0x140ccafb6: mov r12, qword ptr [rbp - 0x60]
    r12 = v3175;

    // 0x140ccafbd: mov r10, r11
    r10 = v6177;

    // 0x140ccafc7: lea rsi, [r11 + r15]
    rsi = t104;

    // 0x140ccafcf: add rsi, r14
    rsi = t105;

    // 0x140ccafd2: mov r13, r14
    r13 = v6167;

    // 0x140ccafe3: sub r11, rsi
    r11 = t106;

    // 0x140ccb009: xor r9, r8
    r9 = v6489;

    // 0x140ccb010: mov rcx, r9
    rcx = v6509;

    // 0x140ccb017: mov r14, r9
    r14 = v6509;

    // 0x140ccb049: mov r9, rdi
    r9 = v6579;

    // 0x140ccb05a: mov r8, rbx
    r8 = v6302;

    // 0x140ccb05d: xor r8, rdx
    r8 = v6599;

    // 0x140ccb064: mov rcx, r8
    rcx = v6610;

    // 0x140ccb06b: mov rdi, r8
    rdi = v6610;

    // 0x140ccb083: mov rax, rdi
    rax = v6650;

    // 0x140ccb086: sub rax, r13
    rax = t107;

    // 0x140ccb089: sub rax, r10
    rax = t108;

    // 0x140ccb08c: sub rax, r15
    rax = t109;

    // 0x140ccb08f: sub rax, r11
    rax = v6686;

    // 0x140ccb09c: add r13, rax
    r13 = t110;

    // 0x140ccb0ab: add rsi, rax
    rsi = v6432;

    // 0x140ccb0b8: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5153;

    // 0x140ccb0bf: mov r9, rdi
    r9 = v6739;

    // 0x140ccb0c2: xor r9, r8
    r9 = t111;

    // 0x140ccb0c5: imul r9, r8
    r9 = t112;

    // 0x140ccb0c9: mov rcx, r9
    rcx = v6750;

    // 0x140ccb0cc: shr rcx, 0x3c
    rcx = t113;

    // 0x140ccb0d0: mov rax, r9
    rax = v6750;

    // 0x140ccb0d3: shr rax, 0x20
    rax = t114;

    // 0x140ccb0d7: shr rax, cl
    rax = t115;

    // 0x140ccb0e4: sub r10, rsi
    r10 = t116;

    // 0x140ccb0e7: xor rax, r9
    rax = t117;

    // 0x140ccb0ea: imul rax, r8
    rax = t118;

    // 0x140ccb0f8: mov r9, rdi
    r9 = v6739;

    // 0x140ccb0fb: xor r9, r8
    r9 = t119;

    // 0x140ccb0fe: imul r9, r8
    r9 = t120;

    // 0x140ccb102: mov rcx, r9
    rcx = v6811;

    // 0x140ccb105: shr rcx, 0x3c
    rcx = t121;

    // 0x140ccb109: mov rsi, r9
    rsi = v6811;

    // 0x140ccb10c: shr rsi, 0x20
    rsi = t122;

    // 0x140ccb110: shr rsi, cl
    rsi = t123;

    // 0x140ccb113: xor rsi, r9
    rsi = t124;

    // 0x140ccb116: imul rsi, r8
    rsi = t125;

    // 0x140ccb11a: xor rsi, rax
    rsi = t126;

    // 0x140ccb127: mov r9, rdi
    r9 = v6739;

    // 0x140ccb12a: xor r9, r8
    r9 = t127;

    // 0x140ccb12d: imul r9, r8
    r9 = t128;

    // 0x140ccb131: mov rcx, r9
    rcx = v6869;

    // 0x140ccb134: shr rcx, 0x3c
    rcx = t129;

    // 0x140ccb138: mov r12, r9
    r12 = v6869;

    // 0x140ccb13b: shr r12, 0x20
    r12 = t130;

    // 0x140ccb13f: shr r12, cl
    r12 = t131;

    // 0x140ccb14c: xor rcx, rsi
    rcx = t132;

    // 0x140ccb14f: xor r12, r9
    r12 = t133;

    // 0x140ccb152: imul r12, r8
    r12 = t134;

    // 0x140ccb156: xor r12, rax
    r12 = t135;

    // 0x140ccb163: xor rsi, r12
    rsi = t136;

    // 0x140ccb166: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2794;

    // 0x140ccb170: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4299;

    // 0x140ccb189: or rsi, rcx
    rsi = t137;

    // 0x140ccb18c: sete sil
    rsi = t138;

    // 0x140ccb19a: mov r9, rdi
    r9 = v6739;

    // 0x140ccb19d: xor r9, r8
    r9 = t139;

    // 0x140ccb1a0: imul r9, r8
    r9 = t140;

    // 0x140ccb1a4: mov rcx, r9
    rcx = v6984;

    // 0x140ccb1a7: shr rcx, 0x3c
    rcx = t141;

    // 0x140ccb1ab: mov r12, r9
    r12 = v6984;

    // 0x140ccb1ae: shr r12, 0x20
    r12 = t142;

    // 0x140ccb1b2: shr r12, cl
    r12 = t143;

    // 0x140ccb1b5: and sil, dl
    rsi = t144;

    // 0x140ccb1b8: xor r12, r9
    r12 = t145;

    // 0x140ccb1bb: imul r12, r8
    r12 = t146;

    // 0x140ccb1bf: xor r12, rax
    r12 = t147;

    // 0x140ccb1cf: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4600;

    // 0x140ccb1d6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5016;

    // 0x140ccb1ed: sete dl
    rdx = t148;

    // 0x140ccb200: xor rdi, rsi
    rdi = t149;

    // 0x140ccb203: imul rdi, rsi
    rdi = t150;

    // 0x140ccb207: mov rcx, rdi
    rcx = v7087;

    // 0x140ccb20a: shr rcx, 0x3c
    rcx = t151;

    // 0x140ccb20e: mov r9, rdi
    r9 = v7087;

    // 0x140ccb211: shr r9, 0x20
    r9 = t152;

    // 0x140ccb215: shr r9, cl
    r9 = t153;

    // 0x140ccb218: xor r9, rdi
    r9 = t154;

    // 0x140ccb21b: imul r9, rsi
    r9 = t155;

    // 0x140ccb21f: xor r9, rax
    r9 = t156;

    // 0x140ccb229: mov rax, r9
    rax = v7127;

    // 0x140ccb22c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6167;

    // 0x140ccb230: sub rax, rsi
    rax = t157;

    // 0x140ccb233: sub rax, qword ptr [rbp - 0x100]
    rax = t158;

    // 0x140ccb23a: sub rax, r15
    rax = t159;

    // 0x140ccb23d: sub rax, r11
    rax = v7165;

    // 0x140ccb240: sub rax, r13
    rax = v7173;

    // 0x140ccb243: sub rax, r10
    rax = v7181;

    // 0x140ccb250: add rcx, rax
    rcx = t160;

    // 0x140ccb253: mov rax, rsi
    rax = v7147;

    // 0x140ccb256: add rax, qword ptr [rbp - 0xf0]
    rax = t161;

    // 0x140ccb25d: add rax, qword ptr [rbp - 0x78]
    rax = t162;

    // 0x140ccb261: add rax, qword ptr [rbp - 0x70]
    rax = v7217;

    // 0x140ccb265: add rax, r10
    rax = v7225;

    // 0x140ccb268: mov r10, rdx
    r10 = v7071;

    // 0x140ccb276: add rax, rcx
    rax = v7233;

    // 0x140ccb289: mov al, byte ptr [rbp - 0xc]
    rax = t163;

    // 0x140ccb28c: or al, cl
    rax = t164;

    // 0x140ccb28e: mov r15, rcx
    r15 = v7277;

    // 0x140ccb29b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5638;

    // 0x140ccb29f: mov ecx, esi
    rcx = t44;

    // 0x140ccb2a1: or ecx, eax
    rcx = t165;

    // 0x140ccb2a6: and eax, ecx
    rax = t166;

    // 0x140ccb2a8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5114;

    // 0x140ccb2ac: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5166;

    // 0x140ccb2b3: sub rdi, r8
    rdi = t167;

    // 0x140ccb2b6: and eax, 1
    rax = t168;

    // 0x140ccb2b9: mov r9, qword ptr [rbp - 0x48]
    r9 = v6068;

    // 0x140ccb2bd: or eax, r9d
    rax = t169;

    // 0x140ccb2c8: mov r13, qword ptr [rbp - 0x108]
    r13 = v6057;

    // 0x140ccb2cf: mov rdx, r13
    rdx = v7388;

    // 0x140ccb2d5: imul rax, rdi
    rax = t170;

    // 0x140ccb2d9: sub rdx, r8
    rdx = t171;

    // 0x140ccb2dc: sub rdx, rax
    rdx = t172;

    // 0x140ccb2df: sub rdi, rax
    rdi = t173;

    // 0x140ccb2e2: add rax, r8
    rax = t174;

    // 0x140ccb2e5: mov r8, qword ptr [rbp - 0x50]
    r8 = v6463;

    // 0x140ccb2ed: add rax, rdx
    rax = v7427;

    // 0x140ccb2f0: sub rdi, rdx
    rdi = v7419;

    // 0x140ccb2f3: mov rcx, rdi
    rcx = v7449;

    // 0x140ccb2f6: mov rdi, r10
    rdi = v7241;

    // 0x140ccb2f9: or rdi, r14
    rdi = v6947;

    // 0x140ccb2fc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6579;

    // 0x140ccb300: mov r10, rdx
    r10 = v7468;

    // 0x140ccb303: or r10, rdi
    r10 = v7461;

    // 0x140ccb30e: add rcx, rax
    rcx = v7441;

    // 0x140ccb319: mov rax, qword ptr [rbp - 0x38]
    rax = v5127;

    // 0x140ccb31d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5140;

    // 0x140ccb324: sub rax, rcx
    rax = t175;

    // 0x140ccb327: or r15, qword ptr [rbp - 0xd8]
    r15 = v3134;

    // 0x140ccb32e: or r15, rdi
    r15 = v7532;

    // 0x140ccb331: mov r10, rdi
    r10 = v7461;

    // 0x140ccb33b: or r15, rdx
    r15 = v7539;

    // 0x140ccb33e: mov r11, rdx
    r11 = v7468;

    // 0x140ccb341: imul rax, r15
    rax = v7524;

    // 0x140ccb345: add rax, rcx
    rax = t176;

    // 0x140ccb34c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5445;

    // 0x140ccb354: or rcx, rsi
    rcx = t177;

    // 0x140ccb35b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2792;

    // 0x140ccb35f: imul rcx, rdi
    rcx = t178;

    // 0x140ccb36d: mov rax, rcx
    rax = v7620;

    // 0x140ccb370: imul rax, rsi
    rax = t179;

    // 0x140ccb374: add rax, qword ptr [rbp - 0x40]
    rax = t180;

    // 0x140ccb382: imul rcx, rdx
    rcx = t181;

    // 0x140ccb394: add rdx, rcx
    rdx = t182;

    // 0x140ccb39b: add rsi, rcx
    rsi = t183;

    // 0x140ccb39e: imul rdx, r9
    rdx = t184;

    // 0x140ccb3a2: add rax, rdx
    rax = t185;

    // 0x140ccb3a5: sub rsi, rdx
    rsi = t186;

    // 0x140ccb3a8: or r10, r8
    r10 = v7435;

    // 0x140ccb3ab: or r10, r11
    r10 = v7566;

    // 0x140ccb3b9: add rsi, rax
    rsi = v7676;

    // 0x140ccb3bf: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5305;

    // 0x140ccb3c6: or eax, ebx
    rax = t187;

    // 0x140ccb3c8: lea r8d, [rbx + r13]
    r8 = t188;

    // 0x140ccb3cc: mov edx, r8d
    rdx = t188;

    // 0x140ccb3d8: mov eax, ebx
    rax = t189;

    // 0x140ccb3da: and eax, r10d
    rax = t190;

    // 0x140ccb3dd: and edx, r10d
    rdx = t191;

    // 0x140ccb3e3: shr rbx, 0x1d
    rbx = t192;

    // 0x140ccb3e7: mov r14d, ebx
    r14 = t193;

    // 0x140ccb3ea: and r14d, r10d
    r14 = t194;

    // 0x140ccb3ed: mov r12, r13
    r12 = v7388;

    // 0x140ccb3f4: lea edi, [r12 + rbx]
    rdi = t195;

    // 0x140ccb3f8: or ebx, r12d
    rbx = t196;

    // 0x140ccb407: seta al
    rax = t197;

    // 0x140ccb414: mov r9, qword ptr [rbp - 0x120]
    r9 = v4700;

    // 0x140ccb41b: mov r11, qword ptr [rbp - 0x118]
    r11 = v4740;

    // 0x140ccb426: add edi, ecx
    rdi = t195;

    // 0x140ccb428: mov edx, edi
    rdx = t195;

    // 0x140ccb42a: and edx, r10d
    rdx = t198;

    // 0x140ccb42f: sub edi, eax
    rdi = t199;

    // 0x140ccb431: and r10d, edi
    r10 = t200;

    // 0x140ccb434: shl rdi, 0x1d
    rdi = t201;

    // 0x140ccb438: or r8, rdi
    r8 = v7914;

    // 0x140ccb43b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5305;

    // 0x140ccb442: shr rdi, 0x3a
    rdi = t202;

    // 0x140ccb446: mov r11, r13
    r11 = v7388;

    // 0x140ccb450: or r9b, dil
    r9 = t203;

    // 0x140ccb456: seta r14b
    r14 = t204;

    // 0x140ccb47b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7258;

    // 0x140ccb47f: lea rdx, [r14 + rdx - 0x3d0b5]
    rdx = t205;

    // 0x140ccb48b: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x140ccb496: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7494;

    // 0x140ccb49f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7572;

    // 0x140ccb4b0: seta dl
    rdx = t206;

    // 0x140ccb4b3: add ebx, eax
    rbx = t207;

    // 0x140ccb4b5: neg ebx
    rbx = t208;

    // 0x140ccb4bd: sete bl
    rbx = t209;

    // 0x140ccb4c0: add r11b, dil
    r11 = t203;

    // 0x140ccb4c3: add r11b, cl
    r11 = t203;

    // 0x140ccb4c6: and al, bl
    rax = t210;

    // 0x140ccb4c8: or al, dl
    rax = t211;

    // 0x140ccb4ca: add al, r9b
    rax = t212;

    // 0x140ccb4cd: sub r11b, al
    r11 = t213;

    // 0x140ccb4da: and rdx, r8
    rdx = t214;

    // 0x140ccb4dd: movzx eax, r11b
    rax = t215;

    // 0x140ccb4e1: shl rax, 0x3a
    rax = t216;

    // 0x140ccb4e5: or rdx, rax
    rdx = t217;

    // 0x140ccb4e8: mov rax, qword ptr [rbp - 0xe0]
    rax = v5153;

    // 0x140ccb4ef: sub rax, rdx
    rax = t218;

    // 0x140ccb4f2: imul rax, r15
    rax = v8175;

    // 0x140ccb4f6: add rax, rdx
    rax = t219;

    // 0x140ccb50b: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3190;

    // 0x140ccb520: mov rsi, rdi
    rsi = v8208;

    // 0x140ccb523: mov r9, rdi
    r9 = v8208;

    // 0x140ccb52a: mov r8, qword ptr [rbp - 0x148]
    r8 = v3642;

    // 0x140ccb531: add r8, rsi
    r8 = v8224;

    // 0x140ccb534: imul r8, qword ptr [rbp - 0x18]
    r8 = v8226;

    // 0x140ccb539: add rax, r8
    rax = v8234;

    // 0x140ccb546: mov rdi, rcx
    rdi = v8257;

    // 0x140ccb549: mov r10, qword ptr [rbp - 0x58]
    r10 = v5638;

    // 0x140ccb54d: imul rdi, r10
    rdi = t220;

    // 0x140ccb551: add r8, rdi
    r8 = t221;

    // 0x140ccb554: sub rsi, r8
    rsi = t222;

    // 0x140ccb557: mov r11, r8
    r11 = v8273;

    // 0x140ccb55a: add rsi, qword ptr [rbp - 0x138]
    rsi = t223;

    // 0x140ccb56f: sub r8, r11
    r8 = t224;

    // 0x140ccb572: mov r9, qword ptr [rbp - 8]
    r9 = v5922;

    // 0x140ccb576: imul rsi, r9
    rsi = v8291;

    // 0x140ccb57a: add rdi, rsi
    rdi = t225;

    // 0x140ccb57d: sub r8, rsi
    r8 = t226;

    // 0x140ccb580: add rax, rdi
    rax = t227;

    // 0x140ccb583: sub rcx, rdi
    rcx = t228;

    // 0x140ccb586: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6068;

    // 0x140ccb58a: imul r8, rbx
    r8 = t229;

    // 0x140ccb58e: add rax, r8
    rax = t230;

    // 0x140ccb591: sub rcx, r8
    rcx = t231;

    // 0x140ccb59c: add rcx, rax
    rcx = v8357;

    // 0x140ccb5a7: mov rax, qword ptr [rbp - 0xd8]
    rax = v3134;

    // 0x140ccb5b1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6040;

    // 0x140ccb5b8: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5166;

    // 0x140ccb5bf: sub rsi, rcx
    rsi = v8407;

    // 0x140ccb5c2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7600;

    // 0x140ccb5c6: or rdi, rbx
    rdi = t232;

    // 0x140ccb5cc: and eax, edi
    rax = t233;

    // 0x140ccb5ce: and eax, 1
    rax = t234;

    // 0x140ccb5d1: mov r11, qword ptr [rbp - 0x80]
    r11 = v7472;

    // 0x140ccb5d5: or rax, r11
    rax = v8437;

    // 0x140ccb5d8: imul rax, rsi
    rax = t235;

    // 0x140ccb5dc: add rax, rcx
    rax = v8453;

    // 0x140ccb5e7: mov rax, qword ptr [rbp - 0xc8]
    rax = v5305;

    // 0x140ccb5ee: sub rax, r13
    rax = v8476;

    // 0x140ccb5f1: imul rdi, rax
    rdi = t236;

    // 0x140ccb5f5: add r13, rdi
    r13 = v8486;

    // 0x140ccb5f8: sub rax, rdi
    rax = t237;

    // 0x140ccb5fb: sub rdx, r13
    rdx = t238;

    // 0x140ccb5fe: mov r15, qword ptr [rbp - 0x50]
    r15 = v6463;

    // 0x140ccb606: add r13, rdx
    r13 = v8490;

    // 0x140ccb609: sub rax, rdx
    rax = v8498;

    // 0x140ccb610: add rax, r13
    rax = v8520;

    // 0x140ccb625: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2794;

    // 0x140ccb633: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5181;

    // 0x140ccb63a: sub rdi, rax
    rdi = t239;

    // 0x140ccb647: add rdi, rdx
    rdi = t240;

    // 0x140ccb656: or rcx, rbx
    rcx = t241;

    // 0x140ccb659: or rcx, r10
    rcx = t242;

    // 0x140ccb65c: mov r9, r10
    r9 = v8267;

    // 0x140ccb65f: imul rcx, rdi
    rcx = t243;

    // 0x140ccb663: mov r13, qword ptr [rbp - 0x98]
    r13 = v7052;

    // 0x140ccb66a: mov rsi, r13
    rsi = v8636;

    // 0x140ccb670: sub rsi, rcx
    rsi = t244;

    // 0x140ccb673: add rsi, rdx
    rsi = t245;

    // 0x140ccb67a: sub rdi, rcx
    rdi = t246;

    // 0x140ccb67d: sub rdi, rsi
    rdi = v8668;

    // 0x140ccb684: add rcx, rax
    rcx = t247;

    // 0x140ccb687: add rcx, rsi
    rcx = v8688;

    // 0x140ccb694: add rax, rcx
    rax = t248;

    // 0x140ccb697: add rax, rdi
    rax = v8706;

    // 0x140ccb6ac: add rax, qword ptr [rbp - 0xb0]
    rax = t249;

    // 0x140ccb6b3: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5101;

    // 0x140ccb6ba: mov rcx, rdi
    rcx = v8743;

    // 0x140ccb6bd: sub rcx, r13
    rcx = v8745;

    // 0x140ccb6c0: add rax, rcx
    rax = t250;

    // 0x140ccb6c7: imul rax, rbx
    rax = t251;

    // 0x140ccb6cb: sub rcx, rax
    rcx = t252;

    // 0x140ccb6d8: add rdx, rcx
    rdx = t253;

    // 0x140ccb6e8: sub rcx, r13
    rcx = v8795;

    // 0x140ccb6eb: lea rsi, [rax + r13]
    rsi = v8771;

    // 0x140ccb6ef: sub rcx, rax
    rcx = t254;

    // 0x140ccb6f2: mov r10, qword ptr [rbp - 0x20]
    r10 = v6579;

    // 0x140ccb6fa: add rsi, rdx
    rsi = v8810;

    // 0x140ccb6fd: sub rcx, rdx
    rcx = v8812;

    // 0x140ccb70a: add rax, rcx
    rax = t255;

    // 0x140ccb70d: mov r13, qword ptr [rbp - 0xb8]
    r13 = v7461;

    // 0x140ccb718: add rax, rsi
    rax = v8826;

    // 0x140ccb730: mov r8, qword ptr [rbp - 0x140]
    r8 = v4371;

    // 0x140ccb737: mov rdx, rdi
    rdx = v8743;

    // 0x140ccb762: add rdx, qword ptr [rbp - 0xa8]
    rdx = t256;

    // 0x140ccb769: sub rdx, rsi
    rdx = v8930;

    // 0x140ccb776: add rdi, rdx
    rdi = t257;

    // 0x140ccb781: add rsi, rax
    rsi = v8879;

    // 0x140ccb791: add rax, rdi
    rax = v8970;

    // 0x140ccb79c: add rcx, qword ptr [rbp - 0x128]
    rcx = v8900;

    // 0x140ccb7ab: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5445;

    // 0x140ccb7af: or rdi, r9
    rdi = t258;

    // 0x140ccb7bc: imul rax, rdi
    rax = t259;

    // 0x140ccb7ca: imul rdi, rcx
    rdi = t260;

    // 0x140ccb7d8: add rcx, rdi
    rcx = t261;

    // 0x140ccb7db: imul rcx, qword ptr [rbp - 8]
    rcx = v9039;

    // 0x140ccb7e0: sub rdi, rcx
    rdi = t262;

    // 0x140ccb7e3: lea rdx, [rdi + r14]
    rdx = t263;

    // 0x140ccb7e7: imul rdx, rbx
    rdx = t264;

    // 0x140ccb7eb: sub rdi, rdx
    rdi = t265;

    // 0x140ccb7f8: add rsi, rdi
    rsi = t266;

    // 0x140ccb7ff: sub rdi, rsi
    rdi = v9065;

    // 0x140ccb802: add r14, rdi
    r14 = t267;

    // 0x140ccb809: sub rdi, r14
    rdi = v9087;

    // 0x140ccb80c: mov r9, rdi
    r9 = v9107;

    // 0x140ccb819: add rdi, r9
    rdi = t268;

    // 0x140ccb820: add rax, r8
    rax = t269;

    // 0x140ccb823: add rax, rcx
    rax = t270;

    // 0x140ccb826: add rax, rdx
    rax = t271;

    // 0x140ccb829: add rax, rsi
    rax = v9147;

    // 0x140ccb82c: add rax, r14
    rax = v9155;

    // 0x140ccb82f: add rax, rdi
    rax = v9163;

    // 0x140ccb83c: add rcx, rax
    rcx = t272;

    // 0x140ccb83f: add rcx, qword ptr [rbp - 0x40]
    rcx = t273;

    // 0x140ccb84a: pop rbp
    rbp = v2057;

    // 0x140489327: mov rsp, r12
    rsp = v8021;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8034;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8047;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v8187;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8377;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8457;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8540;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8714;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140489337: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t274;
    *(uint8_t*)0x7fff001fee4e = t275;
    *(uint8_t*)0x7fff001fee4d = t276;
    *(uint8_t*)0x7fff001fee4c = t277;
    *(uint8_t*)0x7fff001fee4b = t278;
    *(uint8_t*)0x7fff001fee4a = t279;
    *(uint8_t*)0x7fff001fee49 = t280;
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
    *(uint8_t*)0x7fff001fee77 = t281;
    *(uint8_t*)0x7fff001fee76 = t282;
    *(uint8_t*)0x7fff001fee75 = t283;
    *(uint8_t*)0x7fff001fee74 = t284;
    *(uint8_t*)0x7fff001fee73 = t285;
    *(uint8_t*)0x7fff001fee72 = t286;
    *(uint8_t*)0x7fff001fee71 = t287;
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
    *(uint8_t*)0x7fff001fee97 = t288;
    *(uint8_t*)0x7fff001fee96 = t289;
    *(uint8_t*)0x7fff001fee95 = t290;
    *(uint8_t*)0x7fff001fee94 = t291;
    *(uint8_t*)0x7fff001fee93 = t292;
    *(uint8_t*)0x7fff001fee92 = t293;
    *(uint8_t*)0x7fff001fee91 = t294;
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
    *(uint8_t*)0x7fff001feecf = t295;
    *(uint8_t*)0x7fff001feece = t296;
    *(uint8_t*)0x7fff001feecd = t297;
    *(uint8_t*)0x7fff001feecc = t298;
    *(uint8_t*)0x7fff001feecb = t299;
    *(uint8_t*)0x7fff001feeca = t300;
    *(uint8_t*)0x7fff001feec9 = t301;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001fef2f = t309;
    *(uint8_t*)0x7fff001fef2e = t310;
    *(uint8_t*)0x7fff001fef2d = t311;
    *(uint8_t*)0x7fff001fef2c = t312;
    *(uint8_t*)0x7fff001fef2b = t313;
    *(uint8_t*)0x7fff001fef2a = t314;
    *(uint8_t*)0x7fff001fef29 = t315;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t316;
    *(uint8_t*)0x7fff001fef3e = t317;
    *(uint8_t*)0x7fff001fef3d = t318;
    *(uint8_t*)0x7fff001fef3c = t319;
    *(uint8_t*)0x7fff001fef3b = t320;
    *(uint8_t*)0x7fff001fef3a = t321;
    *(uint8_t*)0x7fff001fef39 = t322;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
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
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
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
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t344;
    *(uint8_t*)0x7fff001fef9e = t345;
    *(uint8_t*)0x7fff001fef9d = t346;
    *(uint8_t*)0x7fff001fef9c = t347;
    *(uint8_t*)0x7fff001fef9b = t348;
    *(uint8_t*)0x7fff001fef9a = t349;
    *(uint8_t*)0x7fff001fef99 = t350;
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
    *(uint8_t*)0x7fff001fefb7 = t351;
    *(uint8_t*)0x7fff001fefb6 = t352;
    *(uint8_t*)0x7fff001fefb5 = t353;
    *(uint8_t*)0x7fff001fefb4 = t354;
    *(uint8_t*)0x7fff001fefb3 = t355;
    *(uint8_t*)0x7fff001fefb2 = t356;
    *(uint8_t*)0x7fff001fefb1 = t357;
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

    // 0x140453594: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008cb4b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008cb5c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cca440: push rbp
    *(uint8_t*)0x7fff001fee37 = t330;
    *(uint8_t*)0x7fff001fee36 = t331;
    *(uint8_t*)0x7fff001fee35 = t332;
    *(uint8_t*)0x7fff001fee34 = t333;
    *(uint8_t*)0x7fff001fee33 = t334;
    *(uint8_t*)0x7fff001fee32 = t335;
    *(uint8_t*)0x7fff001fee31 = t336;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cca46d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2800;

    // 0x140cca471: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140cca485: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2830;

    // 0x140cca490: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140cca4a1: cmp rax, 0x48
    *(bytes<0>*)<sym> = 0x2a6b49d7000;

    // 0x140cca4bf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x254e012677b11023;

    // 0x140cca4d2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x254e012677b11024;

    // 0x140cca4db: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2944;

    // 0x140cca50c: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3000;

    // 0x140cca51a: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x5e8c33e3773a905;

    // 0x140cca530: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x5e8c33e3773a906;

    // 0x140cca537: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3052;

    // 0x140cca562: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3100;

    // 0x140cca572: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe7c4c8cf3cb90fdd;

    // 0x140cca578: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3134;

    // 0x140cca58b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe7c4c8cf3cb90fde;

    // 0x140cca58e: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xb0;
    *(uint8_t*)0x7fff001fed76 = 0x5f;
    *(uint8_t*)0x7fff001fed75 = 0xf;
    *(uint8_t*)0x7fff001fed74 = 0x7d;
    *(uint8_t*)0x7fff001fed73 = 0xdf;
    *(uint8_t*)0x7fff001fed72 = 0x20;
    *(uint8_t*)0x7fff001fed71 = 0x25;
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x140cca59b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3175;

    // 0x140cca5d6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3242;

    // 0x140cca651: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cca658: cmp eax, esi
    *(bytes<0>*)<sym> = 0x2cb724;

    // 0x140cca695: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cca6a3: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cca6ae: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x74f059;

    // 0x140cca6d3: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x88;
    *(uint8_t*)0x7fff001fecee = 0xfe;
    *(uint8_t*)0x7fff001feced = 0x3a;
    *(uint8_t*)0x7fff001fecec = 0x78;
    *(uint8_t*)0x7fff001feceb = 0x2c;
    *(uint8_t*)0x7fff001fecea = 0xac;
    *(uint8_t*)0x7fff001fece9 = 0xb7;
    *(uint64_t*)0x7fff001fece8 = v3642;

    // 0x140cca6e8: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3190;

    // 0x140cca7b0: cmp r15, r9
    *(bytes<0>*)<sym> = v3713;

    // 0x140cca7b6: cmp rdx, r9
    *(bytes<0>*)<sym> = v3875;

    // 0x140cca7cf: cmp r8, rbx
    *(bytes<0>*)<sym> = v3893;

    // 0x140cca7d8: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cca7ec: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0xb4;
    *(uint8_t*)0x7fff001fecfe = 0x73;
    *(uint8_t*)0x7fff001fecfd = 0xee;
    *(uint8_t*)0x7fff001fecfc = 0x7a;
    *(uint8_t*)0x7fff001fecfb = 0xc7;
    *(uint8_t*)0x7fff001fecfa = 0xc8;
    *(uint8_t*)0x7fff001fecf9 = 0xba;
    *(uint64_t*)0x7fff001fecf8 = v4033;

    // 0x140cca811: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4089;

    // 0x140cca82a: cmp rcx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x50;

    // 0x140cca889: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4230;

    // 0x140cca899: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xd2c4c8c29360ec1a;

    // 0x140cca8aa: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4284;

    // 0x140cca8b8: cmp rcx, 0x58
    *(bytes<0>*)<sym> = 0x2a6b49d7000;

    // 0x140cca91e: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4429;

    // 0x140cca93d: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4467;

    // 0x140cca944: cmp rcx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x60;

    // 0x140cca973: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v4371;

    // 0x140cca99e: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4600;

    // 0x140cca9dc: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v4299;

    // 0x140cca9ed: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x49;
    *(uint8_t*)0x7fff001fed16 = 0xb1;
    *(uint8_t*)0x7fff001fed15 = 0xc0;
    *(uint8_t*)0x7fff001fed14 = 0xf7;
    *(uint8_t*)0x7fff001fed13 = 0xaa;
    *(uint8_t*)0x7fff001fed12 = 0xd9;
    *(uint8_t*)0x7fff001fed11 = 0x24;
    *(uint64_t*)0x7fff001fed10 = v4700;

    // 0x140ccaa14: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x21;
    *(uint8_t*)0x7fff001fed1e = 0xf8;
    *(uint8_t*)0x7fff001fed1d = 0xb1;
    *(uint8_t*)0x7fff001fed1c = 0x9f;
    *(uint8_t*)0x7fff001fed1b = 0x57;
    *(uint8_t*)0x7fff001fed1a = 0x11;
    *(uint8_t*)0x7fff001fed19 = 0xbb;
    *(uint64_t*)0x7fff001fed18 = v4740;

    // 0x140ccab06: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v5016;

    // 0x140ccab50: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xe2;
    *(uint8_t*)0x7fff001fed46 = 0xe3;
    *(uint8_t*)0x7fff001fed45 = 0x8;
    *(uint8_t*)0x7fff001fed44 = 0x12;
    *(uint8_t*)0x7fff001fed43 = 0x53;
    *(uint8_t*)0x7fff001fed42 = 0xf7;
    *(uint8_t*)0x7fff001fed41 = 0x36;
    *(uint64_t*)0x7fff001fed40 = v5101;

    // 0x140ccab5b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t358;
    *(uint8_t*)0x7fff001fee06 = t359;
    *(uint8_t*)0x7fff001fee05 = t360;
    *(uint8_t*)0x7fff001fee04 = t361;
    *(uint8_t*)0x7fff001fee03 = t362;
    *(uint8_t*)0x7fff001fee02 = t363;
    *(uint8_t*)0x7fff001fee01 = t364;
    *(uint64_t*)0x7fff001fee00 = v5114;

    // 0x140ccab63: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t365;
    *(uint8_t*)0x7fff001fedfe = t366;
    *(uint8_t*)0x7fff001fedfd = t367;
    *(uint8_t*)0x7fff001fedfc = t368;
    *(uint8_t*)0x7fff001fedfb = t369;
    *(uint8_t*)0x7fff001fedfa = t370;
    *(uint8_t*)0x7fff001fedf9 = t371;
    *(uint64_t*)0x7fff001fedf8 = v5127;

    // 0x140ccab6e: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t372;
    *(uint8_t*)0x7fff001fed96 = t373;
    *(uint8_t*)0x7fff001fed95 = t374;
    *(uint8_t*)0x7fff001fed94 = t375;
    *(uint8_t*)0x7fff001fed93 = t376;
    *(uint8_t*)0x7fff001fed92 = t377;
    *(uint8_t*)0x7fff001fed91 = t378;
    *(uint64_t*)0x7fff001fed90 = v5140;

    // 0x140ccab7c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t379;
    *(uint8_t*)0x7fff001fed56 = t380;
    *(uint8_t*)0x7fff001fed55 = t381;
    *(uint8_t*)0x7fff001fed54 = t382;
    *(uint8_t*)0x7fff001fed53 = t383;
    *(uint8_t*)0x7fff001fed52 = t384;
    *(uint8_t*)0x7fff001fed51 = t385;
    *(uint64_t*)0x7fff001fed50 = v5153;

    // 0x140ccab8a: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t386;
    *(uint8_t*)0x7fff001fed4e = t387;
    *(uint8_t*)0x7fff001fed4d = t388;
    *(uint8_t*)0x7fff001fed4c = t389;
    *(uint8_t*)0x7fff001fed4b = t390;
    *(uint8_t*)0x7fff001fed4a = t391;
    *(uint8_t*)0x7fff001fed49 = t392;
    *(uint64_t*)0x7fff001fed48 = v5166;

    // 0x140ccab9f: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t393;
    *(uint8_t*)0x7fff001fed06 = t394;
    *(uint8_t*)0x7fff001fed05 = t395;
    *(uint8_t*)0x7fff001fed04 = t396;
    *(uint8_t*)0x7fff001fed03 = t397;
    *(uint8_t*)0x7fff001fed02 = t398;
    *(uint8_t*)0x7fff001fed01 = t399;
    *(uint64_t*)0x7fff001fed00 = v5181;

    // 0x140ccabae: mov qword ptr [r15 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5196;

    // 0x140ccabc6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9187a49e42ce063f;

    // 0x140ccac8b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5445;

    // 0x140ccac9f: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5252;

    // 0x140ccacf5: cmp r9, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x140ccad24: movzx ecx, r11b
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x140ccad28: and ebx, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x140ccad2a: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t404;
    *(uint8_t*)0x7fff001fedde = t405;
    *(uint8_t*)0x7fff001feddd = t406;
    *(uint8_t*)0x7fff001feddc = t407;
    *(uint8_t*)0x7fff001feddb = t408;
    *(uint8_t*)0x7fff001fedda = t409;
    *(uint8_t*)0x7fff001fedd9 = t410;
    *(uint64_t*)0x7fff001fedd8 = v5638;

    // 0x140ccae17: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5922;

    // 0x140ccae39: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t411;
    *(uint8_t*)0x7fff001fed6e = t412;
    *(uint8_t*)0x7fff001fed6d = t413;
    *(uint8_t*)0x7fff001fed6c = t414;
    *(uint8_t*)0x7fff001fed6b = t415;
    *(uint8_t*)0x7fff001fed6a = t416;
    *(uint8_t*)0x7fff001fed69 = t417;
    *(uint64_t*)0x7fff001fed68 = v5305;

    // 0x140ccae6c: cmp r9, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x140ccae7b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6040;

    // 0x140ccae9c: movzx ecx, sil
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x140ccaea0: and edx, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x140ccaea5: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t422;
    *(uint8_t*)0x7fff001fedee = t423;
    *(uint8_t*)0x7fff001feded = t424;
    *(uint8_t*)0x7fff001fedec = t425;
    *(uint8_t*)0x7fff001fedeb = t426;
    *(uint8_t*)0x7fff001fedea = t427;
    *(uint8_t*)0x7fff001fede9 = t428;
    *(uint64_t*)0x7fff001fede8 = v6068;

    // 0x140ccaed8: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t429;
    *(uint8_t*)0x7fff001fed86 = t430;
    *(uint8_t*)0x7fff001fed85 = t431;
    *(uint8_t*)0x7fff001fed84 = t432;
    *(uint8_t*)0x7fff001fed83 = t433;
    *(uint8_t*)0x7fff001fed82 = t434;
    *(uint8_t*)0x7fff001fed81 = t435;
    *(uint64_t*)0x7fff001fed80 = v6139;

    // 0x140ccafc0: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t436;
    *(uint8_t*)0x7fff001fed36 = t437;
    *(uint8_t*)0x7fff001fed35 = t438;
    *(uint8_t*)0x7fff001fed34 = t439;
    *(uint8_t*)0x7fff001fed33 = t440;
    *(uint8_t*)0x7fff001fed32 = t441;
    *(uint8_t*)0x7fff001fed31 = t442;
    *(uint64_t*)0x7fff001fed30 = v6177;

    // 0x140ccafcb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t443;
    *(uint8_t*)0x7fff001fedbe = t444;
    *(uint8_t*)0x7fff001fedbd = t445;
    *(uint8_t*)0x7fff001fedbc = t446;
    *(uint8_t*)0x7fff001fedbb = t447;
    *(uint8_t*)0x7fff001fedba = t448;
    *(uint8_t*)0x7fff001fedb9 = t449;
    *(uint64_t*)0x7fff001fedb8 = v6419;

    // 0x140ccafd5: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t450;
    *(uint8_t*)0x7fff001fee0e = t451;
    *(uint8_t*)0x7fff001fee0d = t452;
    *(uint8_t*)0x7fff001fee0c = t453;
    *(uint8_t*)0x7fff001fee0b = t454;
    *(uint8_t*)0x7fff001fee0a = t455;
    *(uint8_t*)0x7fff001fee09 = t456;
    *(uint64_t*)0x7fff001fee08 = v6167;

    // 0x140ccafea: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6463;

    // 0x140ccb002: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6057;

    // 0x140ccb038: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1c889c6773da78d6;

    // 0x140ccb04c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6579;

    // 0x140ccb07f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xdf;
    *(uint8_t*)0x7fff001fedd6 = 0x2a;
    *(uint8_t*)0x7fff001fedd5 = 0x94;
    *(uint8_t*)0x7fff001fedd4 = 0xb;
    *(uint8_t*)0x7fff001fedd3 = 0xe4;
    *(uint8_t*)0x7fff001fedd2 = 0xdc;
    *(uint8_t*)0x7fff001fedd1 = 0xd5;
    *(uint64_t*)0x7fff001fedd0 = v6650;

    // 0x140ccb0a7: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6716;

    // 0x140ccb182: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6947;

    // 0x140ccb1cc: cmp r12, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x140ccb1e1: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7052;

    // 0x140ccb222: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t458;
    *(uint8_t*)0x7fff001fed8e = t459;
    *(uint8_t*)0x7fff001fed8d = t460;
    *(uint8_t*)0x7fff001fed8c = t461;
    *(uint8_t*)0x7fff001fed8b = t462;
    *(uint8_t*)0x7fff001fed8a = t463;
    *(uint8_t*)0x7fff001fed89 = t464;
    *(uint64_t*)0x7fff001fed88 = v7127;

    // 0x140ccb26b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7071;

    // 0x140ccb279: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t465;
    *(uint8_t*)0x7fff001fee0e = t466;
    *(uint8_t*)0x7fff001fee0d = t467;
    *(uint8_t*)0x7fff001fee0c = t468;
    *(uint8_t*)0x7fff001fee0b = t469;
    *(uint8_t*)0x7fff001fee0a = t470;
    *(uint8_t*)0x7fff001fee09 = t471;
    *(uint64_t*)0x7fff001fee08 = v7258;

    // 0x140ccb291: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7277;

    // 0x140ccb298: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x34;
    *(uint32_t*)0x7fff001fee24 = 0x34;

    // 0x140ccb2a1: or ecx, eax
    *(bytes<0>*)<sym> = t472;

    // 0x140ccb2a6: and eax, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x140ccb2b6: and eax, 1
    *(bytes<0>*)<sym> = t474;

    // 0x140ccb2bd: or eax, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x140ccb306: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7472;

    // 0x140ccb311: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t476;
    *(uint8_t*)0x7fff001fee06 = t477;
    *(uint8_t*)0x7fff001fee05 = t478;
    *(uint8_t*)0x7fff001fee04 = t479;
    *(uint8_t*)0x7fff001fee03 = t480;
    *(uint8_t*)0x7fff001fee02 = t481;
    *(uint8_t*)0x7fff001fee01 = t482;
    *(uint64_t*)0x7fff001fee00 = v7494;

    // 0x140ccb334: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7461;

    // 0x140ccb348: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t483;
    *(uint8_t*)0x7fff001fedfe = t484;
    *(uint8_t*)0x7fff001fedfd = t485;
    *(uint8_t*)0x7fff001fedfc = t486;
    *(uint8_t*)0x7fff001fedfb = t487;
    *(uint8_t*)0x7fff001fedfa = t488;
    *(uint8_t*)0x7fff001fedf9 = t489;
    *(uint64_t*)0x7fff001fedf8 = v7572;

    // 0x140ccb357: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t490;
    *(uint8_t*)0x7fff001fedc6 = t491;
    *(uint8_t*)0x7fff001fedc5 = t492;
    *(uint8_t*)0x7fff001fedc4 = t493;
    *(uint8_t*)0x7fff001fedc3 = t494;
    *(uint8_t*)0x7fff001fedc2 = t495;
    *(uint8_t*)0x7fff001fedc1 = t496;
    *(uint64_t*)0x7fff001fedc0 = v7600;

    // 0x140ccb3ae: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7699;

    // 0x140ccb3c6: or eax, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x140ccb3c8: lea r8d, [rbx + r13]
    *(bytes<0>*)<sym> = t497;

    // 0x140ccb3d8: mov eax, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x140ccb3da: and eax, r10d
    *(bytes<0>*)<sym> = t498;

    // 0x140ccb3dd: and edx, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x140ccb3e7: mov r14d, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x140ccb3ea: and r14d, r10d
    *(bytes<0>*)<sym> = t501;

    // 0x140ccb3f4: lea edi, [r12 + rbx]
    *(bytes<0>*)<sym> = t500;

    // 0x140ccb3f8: or ebx, r12d
    *(bytes<0>*)<sym> = t500;

    // 0x140ccb3fd: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ccb404: cmp r8d, edx
    *(bytes<0>*)<sym> = t502;

    // 0x140ccb422: mov qword ptr [rdx + r9], r11
    *(uint8_t*)0x7fff001fed3f = 0x21;
    *(uint8_t*)0x7fff001fed3e = 0xf8;
    *(uint8_t*)0x7fff001fed3d = 0xb1;
    *(uint8_t*)0x7fff001fed3c = 0x9f;
    *(uint8_t*)0x7fff001fed3b = 0x57;
    *(uint8_t*)0x7fff001fed3a = 0x11;
    *(uint8_t*)0x7fff001fed39 = 0xbb;
    *(uint64_t*)0x7fff001fed38 = v7858;

    // 0x140ccb42a: and edx, r10d
    *(bytes<0>*)<sym> = t503;

    // 0x140ccb42f: sub edi, eax
    *(bytes<0>*)<sym> = t504;

    // 0x140ccb431: and r10d, edi
    *(bytes<0>*)<sym> = t505;

    // 0x140ccb453: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ccb45d: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ccb46e: cmp r10d, edx
    *(bytes<0>*)<sym> = t506;

    // 0x140ccb487: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t507;
    *(uint8_t*)0x7fff001fedf6 = t508;
    *(uint8_t*)0x7fff001fedf5 = t509;
    *(uint8_t*)0x7fff001fedf4 = t510;
    *(uint8_t*)0x7fff001fedf3 = t511;
    *(uint8_t*)0x7fff001fedf2 = t512;
    *(uint8_t*)0x7fff001fedf1 = t513;
    *(uint64_t*)0x7fff001fedf0 = v8008;

    // 0x140ccb492: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t507;
    *(uint8_t*)0x7fff001fee46 = t508;
    *(uint8_t*)0x7fff001fee45 = t509;
    *(uint8_t*)0x7fff001fee44 = t510;
    *(uint8_t*)0x7fff001fee43 = t511;
    *(uint8_t*)0x7fff001fee42 = t512;
    *(uint8_t*)0x7fff001fee41 = t513;
    *(uint64_t*)0x7fff001fee40 = v8008;

    // 0x140ccb49a: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t514;
    *(uint8_t*)0x7fff001fee4e = t515;
    *(uint8_t*)0x7fff001fee4d = t516;
    *(uint8_t*)0x7fff001fee4c = t517;
    *(uint8_t*)0x7fff001fee4b = t518;
    *(uint8_t*)0x7fff001fee4a = t519;
    *(uint8_t*)0x7fff001fee49 = t520;
    *(uint64_t*)0x7fff001fee48 = v8034;

    // 0x140ccb4a3: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t521;
    *(uint8_t*)0x7fff001fee76 = t522;
    *(uint8_t*)0x7fff001fee75 = t523;
    *(uint8_t*)0x7fff001fee74 = t524;
    *(uint8_t*)0x7fff001fee73 = t525;
    *(uint8_t*)0x7fff001fee72 = t526;
    *(uint8_t*)0x7fff001fee71 = t527;
    *(uint64_t*)0x7fff001fee70 = v8047;

    // 0x140ccb4a8: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t528;
    *(uint8_t*)0x7fff001feeee = t529;
    *(uint8_t*)0x7fff001feeed = t530;
    *(uint8_t*)0x7fff001feeec = t531;
    *(uint8_t*)0x7fff001feeeb = t532;
    *(uint8_t*)0x7fff001feeea = t533;
    *(uint8_t*)0x7fff001feee9 = t534;
    *(uint64_t*)0x7fff001feee8 = v7721;

    // 0x140ccb4b3: add ebx, eax
    *(bytes<0>*)<sym> = t535;

    // 0x140ccb4b5: neg ebx
    *(bytes<0>*)<sym> = t536;

    // 0x140ccb4b7: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t537;

    // 0x140ccb4dd: movzx eax, r11b
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x140ccb4f9: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t540;
    *(uint8_t*)0x7fff001fef2e = t541;
    *(uint8_t*)0x7fff001fef2d = t542;
    *(uint8_t*)0x7fff001fef2c = t543;
    *(uint8_t*)0x7fff001fef2b = t544;
    *(uint8_t*)0x7fff001fef2a = t545;
    *(uint8_t*)0x7fff001fef29 = t546;
    *(uint64_t*)0x7fff001fef28 = v8187;

    // 0x140ccb59f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t547;
    *(uint8_t*)0x7fff001fef36 = t548;
    *(uint8_t*)0x7fff001fef35 = t549;
    *(uint8_t*)0x7fff001fef34 = t550;
    *(uint8_t*)0x7fff001fef33 = t551;
    *(uint8_t*)0x7fff001fef32 = t552;
    *(uint8_t*)0x7fff001fef31 = t553;
    *(uint64_t*)0x7fff001fef30 = v8377;

    // 0x140ccb5cc: and eax, edi
    *(bytes<0>*)<sym> = t554;

    // 0x140ccb5ce: and eax, 1
    *(bytes<0>*)<sym> = t555;

    // 0x140ccb5df: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t556;
    *(uint8_t*)0x7fff001fef96 = t557;
    *(uint8_t*)0x7fff001fef95 = t558;
    *(uint8_t*)0x7fff001fef94 = t559;
    *(uint8_t*)0x7fff001fef93 = t560;
    *(uint8_t*)0x7fff001fef92 = t561;
    *(uint8_t*)0x7fff001fef91 = t562;
    *(uint64_t*)0x7fff001fef90 = v8457;

    // 0x140ccb613: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t563;
    *(uint8_t*)0x7fff001fef9e = t564;
    *(uint8_t*)0x7fff001fef9d = t565;
    *(uint8_t*)0x7fff001fef9c = t566;
    *(uint8_t*)0x7fff001fef9b = t567;
    *(uint8_t*)0x7fff001fef9a = t568;
    *(uint8_t*)0x7fff001fef99 = t569;
    *(uint64_t*)0x7fff001fef98 = v8540;

    // 0x140ccb69a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t570;
    *(uint8_t*)0x7fff001fefb6 = t571;
    *(uint8_t*)0x7fff001fefb5 = t572;
    *(uint8_t*)0x7fff001fefb4 = t573;
    *(uint8_t*)0x7fff001fefb3 = t574;
    *(uint8_t*)0x7fff001fefb2 = t575;
    *(uint8_t*)0x7fff001fefb1 = t576;
    *(uint64_t*)0x7fff001fefb0 = v8714;

    // 0x140ccb71b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t577;
    *(uint8_t*)0x7fff001fefde = t578;
    *(uint8_t*)0x7fff001fefdd = t579;
    *(uint8_t*)0x7fff001fefdc = t580;
    *(uint8_t*)0x7fff001fefdb = t581;
    *(uint8_t*)0x7fff001fefda = t582;
    *(uint8_t*)0x7fff001fefd9 = t583;
    *(uint64_t*)0x7fff001fefd8 = v8858;

    // 0x140ccb794: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x4e;
    *(uint8_t*)0x7fff001fefe6 = 0xe7;
    *(uint8_t*)0x7fff001fefe5 = 0xd8;
    *(uint8_t*)0x7fff001fefe4 = 0xad;
    *(uint8_t*)0x7fff001fefe3 = 0x10;
    *(uint8_t*)0x7fff001fefe2 = 0x97;
    *(uint8_t*)0x7fff001fefe1 = 0xab;
    *(uint64_t*)0x7fff001fefe0 = v8978;

    // 0x140ccb7a3: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0x40;
    *(uint64_t*)0x7fff001fefe8 = v8997;

    // 0x14048932a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x93;
    *(uint64_t*)0x7fff001fee38 = 0x14048932f;

    // 0x140489337: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x14048933b;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t584;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t584;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t585;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t585;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t586;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t586;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t587;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t587;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t600;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t600;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t601;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t601;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t602;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t602;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t603;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t603;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t604;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t604;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t605;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t605;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t606;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t606;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t607;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t607;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t608;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t608;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t609;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t609;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t610;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t610;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t611;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t611;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t612;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t612;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t613;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t613;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t614;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t614;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t615;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t615;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t616;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t616;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t617;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t617;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t618;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t618;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t619;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t619;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t620;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t620;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t621;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t621;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t622;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t622;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t623;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t623;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t624;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t624;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t625;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t625;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t626;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t626;
```
