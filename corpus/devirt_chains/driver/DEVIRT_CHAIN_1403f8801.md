# Devirtualized pseudocode — chain driver_1403f8801

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f8801` |
| seed | `0x2b295d5c4ff70374` |
| insns_emulated | `4000` |
| expected_insns | `1176` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140dd4c3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3709 |
| raw mem_writes | 2794 |
| stmts after lifting | 6503 |
| constant-only writes before fold | 4307 |
| constant-only writes after fold  | 4307 |
| byte-stores coalesced | 273 |
| stmts killed by DCE | 3312 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffff
   rcx = 0x0
   rdx = 0x6cd996b4276d6f71
   r12 = 0x7986384665a334aa
   r13 = 0x2c41031484e0454e
   rsp = 0x7fff001febd0
   rip = 0x140dd4c40
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = zext<?>(v2946)
    t3 = concat(extract<63:8>(v2947), 0x1)
    t4 = (v5351 ^ v5347)
    t5 = (v5353 * v5347)
    t6 = (v5364 >> 0x3c)
    t7 = (v5373 >> 0x32)
    t8 = zext<?>(v5384)
    t9 = (v5377 >> (zext<64>(extract<7:0>(v5366)) & 0x3f))
   t10 = (v5414 ^ v5412)
   t11 = (v5418 * v5412)
   t12 = (v5429 >> 0x3c)
   t13 = (v5438 >> 0x32)
   t14 = zext<?>(v5449)
   t15 = (v5442 >> (zext<64>(extract<7:0>(v5431)) & 0x3f))
   t16 = (v5387 ^ v5360)
   t17 = (v5459 * v5347)
   t18 = (v5452 ^ v5425)
   t19 = (v5470 * v5412)
   t20 = (v5477 ^ v5466)
   t21 = (v5492 ^ v5488)
   t22 = (v5494 * v5488)
   t23 = (v5505 >> 0x3c)
   t24 = (v5514 >> 0x32)
   t25 = zext<?>(v5525)
   t26 = (v5518 >> (zext<64>(extract<7:0>(v5507)) & 0x3f))
   t27 = (v5535 ^ v5481)
   t28 = (v5528 ^ v5501)
   t29 = (v5557 * v5488)
   t30 = (v5564 ^ v5466)
   t31 = (v5577 ^ v5575)
   t32 = (v5579 * v5575)
   t33 = (v5590 >> 0x3c)
   t34 = (v5599 >> 0x32)
   t35 = zext<?>(v5610)
   t36 = (v5603 >> (zext<64>(extract<7:0>(v5592)) & 0x3f))
   t37 = (v5620 ^ v5568)
   t38 = (v5613 ^ v5586)
   t39 = (v5642 * v5575)
   t40 = (v5649 ^ v5466)
   t41 = (v5660 ^ v5653)
   t42 = (v5735 | v5544)
   t43 = (v5737 | v5669)
   t44 = concat(extract<63:8>(v5744), ((v5749 == 0) ? 0x1 : 0x0))
   t45 = concat(0x0, (0x1 & ((v5749 == 0) ? 0x1 : 0x0)))
   t46 = zext<?>(v5761)
   t47 = (v5788 ^ v5784)
   t48 = (v5790 * v5784)
   t49 = (v5801 >> 0x3c)
   t50 = (v5838 >> 0x2a)
   t51 = zext<?>(v5849)
   t52 = (v5842 >> (zext<64>(extract<7:0>(v5803)) & 0x3f))
   t53 = (v5869 ^ v5867)
   t54 = (v5871 * v5867)
   t55 = (v5882 >> 0x3c)
   t56 = (v5891 >> 0x2a)
   t57 = zext<?>(v5902)
   t58 = (v5895 >> (zext<64>(extract<7:0>(v5884)) & 0x3f))
   t59 = (v5852 ^ v5797)
   t60 = (v5912 * v5784)
   t61 = (v5905 ^ v5878)
   t62 = (v5923 * v5867)
   t63 = (v5930 ^ v5919)
   t64 = (v5943 ^ v5941)
   t65 = (v5945 * v5941)
   t66 = (v5956 >> 0x3c)
   t67 = (v5965 >> 0x2a)
   t68 = zext<?>(v5976)
   t69 = (v5969 >> (zext<64>(extract<7:0>(v5958)) & 0x3f))
   t70 = (v5986 ^ v5934)
   t71 = (v5979 ^ v5952)
   t72 = (v5995 * v5941)
   t73 = (v6002 ^ v5919)
   t74 = (v6013 ^ v6006)
   t75 = (v6015 | v5988)
   t76 = concat(0xb08ba4, ((v6113 == 1) ? 0x1 : 0x0))
   t77 = (v6136 ^ v6134)
   t78 = (v6138 * v6134)
   t79 = (v6149 >> 0x3c)
   t80 = (v6158 >> 0x2a)
   t81 = zext<?>(v6169)
   t82 = (v6162 >> (zext<64>(extract<7:0>(v6151)) & 0x3f))
   t83 = concat(0xb08ba4, (((v6113 == 1) ? 0x1 : 0x0) & 0x1))
   t84 = (v6172 ^ v6145)
   t85 = (v6203 * v6134)
   t86 = (v6210 ^ v5919)
   t87 = concat(0x0, ((v6236 == 1) ? 0x1 : 0x0))
   t88 = (v6244 ^ v6242)
   t89 = (v6246 * v6242)
   t90 = (v6257 >> 0x3c)
   t91 = (v6266 >> 0x2a)
   t92 = zext<?>(v6279)
   t93 = (v6272 >> (zext<64>(extract<7:0>(v6259)) & 0x3f))
   t94 = zext<?>(v6290)
   t95 = zext<?>(v6293)
   t96 = (v6282 ^ v6268)
   t97 = (v6312 * v6242)
   t98 = (v6319 ^ v5919)
   t99 = (v6341 - v5859)
  t100 = (v6351 - v6359)
  t101 = (v6369 + v6361)
  t102 = (v6371 * v6294)
  t103 = (v6359 + v6379)
  t104 = (v6072 - v6383)
  t105 = (v6408 ^ v6404)
  t106 = (v6410 * v6404)
  t107 = (v6421 >> 0x3c)
  t108 = (v6448 >> 0x20)
  t109 = zext<?>(v6459)
  t110 = (v6452 >> (zext<64>(extract<7:0>(v6423)) & 0x3f))
  t111 = (v6469 + v6396)
  t112 = (v6481 ^ v6479)
  t113 = (v6483 * v6479)
  t114 = (v6494 >> 0x3c)
  t115 = (v6503 >> 0x20)
  t116 = zext<?>(v6514)
  t117 = (v6507 >> (zext<64>(extract<7:0>(v6496)) & 0x3f))
  t118 = (v6462 ^ v6417)
  t119 = (v6524 * v6404)
  t120 = (v6517 ^ v6490)
  t121 = (v6535 * v6479)
  t122 = (v6531 ^ v6542)
  t123 = (v6555 ^ v6553)
  t124 = (v6557 * v6553)
  t125 = (v6568 >> 0x3c)
  t126 = (v6577 >> 0x20)
  t127 = zext<?>(v6588)
  t128 = (v6581 >> (zext<64>(extract<7:0>(v6570)) & 0x3f))
  t129 = (v6598 ^ v6546)
  t130 = (v6591 ^ v6564)
  t131 = (v6607 * v6553)
  t132 = (v6614 ^ v6542)
  t133 = (v6625 ^ v6618)
  t134 = (v6627 | v6600)
  t135 = concat(0xab22c68cbaa32a, ((v6667 == 1) ? 0x1 : 0x0))
  t136 = (v6673 ^ v6671)
  t137 = (v6675 * v6671)
  t138 = (v6686 >> 0x3c)
  t139 = (v6695 >> 0x20)
  t140 = zext<?>(v6706)
  t141 = (v6699 >> (zext<64>(extract<7:0>(v6688)) & 0x3f))
  t142 = concat(0xab22c68cbaa32a, (((v6667 == 1) ? 0x1 : 0x0) & 0x1))
  t143 = (v6709 ^ v6682)
  t144 = (v6723 * v6671)
  t145 = (v6730 ^ v6542)
  t146 = concat(0x0, ((v6749 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6756)
  t148 = zext<?>(v6759)
  t149 = (v6406 ^ v6769)
  t150 = (v6771 * v6769)
  t151 = (v6782 >> 0x3c)
  t152 = (v6791 >> 0x20)
  t153 = zext<?>(v6802)
  t154 = (v6795 >> (zext<64>(extract<7:0>(v6784)) & 0x3f))
  t155 = (v6805 ^ v6778)
  t156 = (v6812 * v6769)
  t157 = (v6819 ^ v6542)
  t158 = (v6841 - v5859)
  t159 = (v6853 - v6093)
  t160 = (v6861 - v6379)
  t161 = (v6869 - v6658)
  t162 = (v6885 + v6877)
  t163 = (v6903 + v6383)
  t164 = (v6911 + v6658)
  t165 = (v6927 + v6919)
  t166 = (v6887 * v6767)
  t167 = (v6929 + v6937)
  t168 = concat(extract<63:8>(v6937), 0x30)
  t169 = (v7112 - v7096)
  t170 = (v7122 * v7126)
  t171 = (v7104 - v7128)
  t172 = (v7140 + v7132)
  t173 = (v7150 + v7128)
  t174 = (v7166 - v7128)
  t175 = (v7158 + v7178)
  t176 = (v7168 - v7178)
  t177 = (v7190 * v6941)
  t178 = (v7198 + v7182)
  t179 = -(v7225)
  t180 = -(v7257)
  t181 = (v7261 * v7126)
  t182 = (v7253 - v7257)
  t183 = (v7273 - v7269)
  t184 = (v7295 - v7257)
  t185 = (v7257 + v7225)
  t186 = (v7303 - v7327)
  t187 = (v7331 - v7269)
  t188 = (v7319 + v7269)
  t189 = (v7347 + v7327)
  t190 = (v7339 * v7202)
  t191 = (v7355 + v7365)
  t192 = (v7377 | v5622)
  t193 = (v7388 * v7390)
  t194 = (v7398 | v7126)
  t195 = (v7379 | v5537)
  t196 = concat(extract<63:8>(v7365), ((v7419 == 1) ? 0x1 : 0x0))
  t197 = concat(extract<63:8>(v7369), 0x1)
  t198 = concat(extract<63:8>(v7369), (0x1 | ((v7419 == 1) ? 0x1 : 0x0)))
  t199 = concat(0x0, (0x30 & (0x1 | ((v7419 == 1) ? 0x1 : 0x0))))
  t200 = zext<?>(v7522)
  t201 = (v7523 | v7405)
  t202 = (v7525 * v7390)
  t203 = (v7536 * v7532)
  t204 = (v7538 + v7392)
  t205 = (v7550 * v7390)
  t206 = (v7532 * v7386)
  t207 = (v7556 + v7552)
  t208 = (v7560 * v7363)
  t209 = (v7570 + v7542)
  t210 = (v7604 - v7606)
  t211 = (v7608 - v7597)
  t212 = (v7624 + v7616)
  t213 = concat(extract<63:8>(v7616), 0x30)
  t214 = (v7652 * v7626)
  t215 = (v7597 + v7659)
  t216 = (v7665 - v7672)
  t217 = (v7682 + v7674)
  t218 = (v7694 - v7672)
  t219 = (v7698 - v7708)
  t220 = (v7720 + v7712)
  t221 = (v7730 + v7659)
  t222 = (v7738 + v7708)
  t223 = (v7754 + v7746)
  t224 = (v7722 * v7568)
  t225 = (v7756 + v7764)
  t226 = (v7948 * v7412)
  t227 = (v7960 - v7956)
  t228 = (v7976 + v7968)
  t229 = (v8002 + v7956)
  t230 = (v8010 - v7956)
  t231 = (v8018 + v8034)
  t232 = (v8026 - v8034)
  t233 = (v8054 + v8046)
  t234 = (v8056 * v7568)
  t235 = (v8064 + v8038)
  t236 = (v8091 - v8144)
  t237 = (v8160 + v6323)
  t238 = (v8176 * v7412)
  t239 = (v8184 - v8192)
  t240 = (v8204 + v8196)
  t241 = (v8152 * v7412)
  t242 = (v8292 * v7412)
  t243 = (v8282 - v8300)
  t244 = (v8312 + v8304)
  t245 = (v8304 - v8324)
  t246 = (v8336 + v8328)
  t247 = (v8206 * v8346)
  t248 = (v8338 * v8346)
  t249 = (v8346 | v8322)
  t250 = (v8382 - v8278)
  t251 = (v8398 + v8390)
  t252 = (v8400 * v8356)
  t253 = (v8412 + v8278)
  t254 = (v8420 + v8408)
  t255 = (v8455 + v8192)
  t256 = (v8471 + v8463)
  t257 = (v8473 + v8348)
  t258 = (v8530 + v8300)
  t259 = (v8538 + v8324)
  t260 = (v8546 + v8352)
  t261 = (v8562 + v8554)
  t262 = (v8564 + v6943)
  t263 = (v8792 * v8790)
  t264 = (v8798 >> 0x20)
  t265 = (v8807 >> 0x3c)
  t266 = (v8800 >> (zext<64>(extract<7:0>(v8809)) & 0x3f))
  t267 = zext<?>(v11002)
  t268 = zext<?>(v11005)
  t269 = zext<?>(v11013)
  t270 = zext<?>(v11016)
  t271 = (v11024 >> 0x18)
  t272 = zext<?>(v11033)
  t273 = zext<?>(v11036)
  t274 = zext<?>(v11052)
  t275 = (v11053 << 0x18)
  t276 = (v11017 | v11063)
  t277 = zext<?>(v11077)
  t278 = (v11085 >> 0x30)
  t279 = concat(extract<63:16>(v11087), (extract<15:0>(v11087) + zext<?>(v11096)))
  t280 = (v11070 & v11118)
  t281 = (v11110 + v11120)
  t282 = zext<?>(v11136)
  t283 = (v11137 << 0x30)
  t284 = (v11127 + v11139)
  t285 = (v11146 - v10858)
  t286 = (v10193 - v11295)
  t287 = (v12034 ^ v12030)
  t288 = (v12036 * v12030)
  t289 = (v12047 >> 0x3c)
  t290 = (v12056 >> 0x20)
  t291 = zext<?>(v12067)
  t292 = (v12060 >> (zext<64>(extract<7:0>(v12049)) & 0x3f))
  t293 = (v12070 ^ v12043)
  t294 = (v12077 * v12030)
  t295 = (v12090 ^ v12088)
  t296 = (v12092 * v12088)
  t297 = (v12103 >> 0x3c)
  t298 = (v12112 >> 0x20)
  t299 = zext<?>(v12123)
  t300 = (v12116 >> (zext<64>(extract<7:0>(v12105)) & 0x3f))
  t301 = (v12126 ^ v12099)
  t302 = (v12133 * v12088)
  t303 = (v12084 ^ v12140)
  t304 = (v12155 ^ v12148)
  t305 = concat(0x0, ((v12169 == 0) ? 0x1 : 0x0))
  t306 = (v12186 ^ v12184)
  t307 = (v12188 * v12184)
  t308 = (v12199 >> 0x3c)
  t309 = (v12208 >> 0x20)
  t310 = zext<?>(v12219)
  t311 = (v12212 >> (zext<64>(extract<7:0>(v12201)) & 0x3f))
  t312 = (v12222 ^ v12195)
  t313 = (v12229 * v12184)
  t314 = (v12236 ^ v12140)
  t315 = (v12247 ^ v12240)
  t316 = concat(0x0, ((v12261 == 0) ? 0x1 : 0x0))
  t317 = (v12256 | v12164)
  t318 = concat(0x0, ((v12288 == 1) ? 0x1 : 0x0))
  t319 = (v12294 ^ v12292)
  t320 = (v12296 * v12292)
  t321 = (v12307 >> 0x3c)
  t322 = (v12316 >> 0x20)
  t323 = zext<?>(v12327)
  t324 = (v12320 >> (zext<64>(extract<7:0>(v12309)) & 0x3f))
  t325 = (v12330 ^ v12303)
  t326 = (v12337 * v12292)
  t327 = (v12344 ^ v12140)
  t328 = concat(0x0, ((v12377 == 0) ? 0x1 : 0x0))
  t329 = concat(0x0, ((v12377 == 1) ? 0x1 : 0x0))
  t330 = (v12032 ^ v12394)
  t331 = (v12396 * v12394)
  t332 = (v12407 >> 0x3c)
  t333 = (v12416 >> 0x20)
  t334 = zext<?>(v12427)
  t335 = (v12420 >> (zext<64>(extract<7:0>(v12409)) & 0x3f))
  t336 = (v12430 ^ v12403)
  t337 = (v12437 * v12394)
  t338 = (v12444 ^ v12140)
  t339 = (v12522 + v12468)
  t340 = zext<?>(v12532)
  t341 = (v12524 * v12533)
  t342 = (v12708 - v12632)
  t343 = (v12710 + v12718)
  t344 = (v12632 + v12728)
  t345 = (v12767 - v12754)
  t346 = (v13086 - v12632)
  t347 = (v13088 - v12728)
  t348 = (v13114 + v13106)
  t349 = (v13195 - v12632)
  t350 = (v13197 - v12728)
  t351 = (v13264 + v13256)
  t352 = (v13297 + v13289)
  t353 = (v16329 + v10154)
  t354 = (v16365 + v16363)
  t355 = concat(extract<63:8>(v16363), 0x1)
  t356 = (v16540 | v16542)
  t357 = (v16544 | v16551)
  t358 = (v16562 | v16520)
  t359 = (v16583 * v16576)
  t360 = (v16576 * v16589)
  t361 = extract<127:64>((zext<?>(v16576) * 0xc6b2eff761c8b290))
  t362 = (v16592 + v16585)
  t363 = (v16596 + v16606)
  t364 = ((v16616 + v16598) + zext<?>(v16610))
  t365 = concat(0x0, (((v12261 == 0) ? 0x1 : 0x0) | ((v12169 == 0) ? 0x1 : 0x0)))
  t366 = zext<?>(v16693)
  t367 = (v16698 | v16694)
  t368 = (v16712 | v16721)
  t369 = (v16739 * v16730)
  t370 = (v16745 + v16741)
  t371 = (v16747 * v10180)
  t372 = concat(extract<63:8>(v16694), (v16692 | ((v12377 == 0) ? 0x1 : 0x0)))
  t373 = zext<?>(v16796)
  t374 = zext<?>(v16799)
  t375 = zext<?>(v16807)
  t376 = (v16808 * v16815)
  t377 = (v16821 * v16817)
  t378 = (v16827 * v16817)
  t379 = (v16823 + v16815)
  t380 = (v16841 * v16815)
  t381 = (v16847 * v16815)
  t382 = (v16843 + v16829)
  t383 = (v16849 + v16867)
  t384 = (v17079 * v16730)
  t385 = (v17085 + v17081)
  t386 = (v17087 * v10247)
  t387 = extract<63:56>(v2048)
  t388 = extract<55:48>(v2048)
  t389 = extract<47:40>(v2048)
  t390 = extract<39:32>(v2048)
  t391 = extract<31:24>(v2048)
  t392 = extract<23:16>(v2048)
  t393 = extract<15:8>(v2048)
  t394 = extract<63:56>(v2050)
  t395 = extract<55:48>(v2050)
  t396 = extract<47:40>(v2050)
  t397 = extract<39:32>(v2050)
  t398 = extract<31:24>(v2050)
  t399 = extract<23:16>(v2050)
  t400 = extract<15:8>(v2050)
  t401 = extract<63:56>(v2054)
  t402 = extract<55:48>(v2054)
  t403 = extract<47:40>(v2054)
  t404 = extract<39:32>(v2054)
  t405 = extract<31:24>(v2054)
  t406 = extract<23:16>(v2054)
  t407 = extract<15:8>(v2054)
  t408 = extract<63:56>(v2058)
  t409 = extract<55:48>(v2058)
  t410 = extract<47:40>(v2058)
  t411 = extract<39:32>(v2058)
  t412 = extract<31:24>(v2058)
  t413 = extract<23:16>(v2058)
  t414 = extract<15:8>(v2058)
  t415 = extract<63:56>(v2056)
  t416 = extract<55:48>(v2056)
  t417 = extract<47:40>(v2056)
  t418 = extract<39:32>(v2056)
  t419 = extract<31:24>(v2056)
  t420 = extract<23:16>(v2056)
  t421 = extract<15:8>(v2056)
  t422 = extract<63:56>(v2051)
  t423 = extract<55:48>(v2051)
  t424 = extract<47:40>(v2051)
  t425 = extract<39:32>(v2051)
  t426 = extract<31:24>(v2051)
  t427 = extract<23:16>(v2051)
  t428 = extract<15:8>(v2051)
  t429 = extract<63:56>(v2053)
  t430 = extract<55:48>(v2053)
  t431 = extract<47:40>(v2053)
  t432 = extract<39:32>(v2053)
  t433 = extract<31:24>(v2053)
  t434 = extract<23:16>(v2053)
  t435 = extract<15:8>(v2053)
  t436 = extract<63:56>(v2055)
  t437 = extract<55:48>(v2055)
  t438 = extract<47:40>(v2055)
  t439 = extract<39:32>(v2055)
  t440 = extract<31:24>(v2055)
  t441 = extract<23:16>(v2055)
  t442 = extract<15:8>(v2055)
  t443 = extract<63:56>(v2057)
  t444 = extract<55:48>(v2057)
  t445 = extract<47:40>(v2057)
  t446 = extract<39:32>(v2057)
  t447 = extract<31:24>(v2057)
  t448 = extract<23:16>(v2057)
  t449 = extract<15:8>(v2057)
  t450 = extract<63:56>(v2403)
  t451 = extract<55:48>(v2403)
  t452 = extract<47:40>(v2403)
  t453 = extract<39:32>(v2403)
  t454 = extract<31:24>(v2403)
  t455 = extract<23:16>(v2403)
  t456 = extract<15:8>(v2403)
  t457 = extract<63:56>(v2059)
  t458 = extract<55:48>(v2059)
  t459 = extract<47:40>(v2059)
  t460 = extract<39:32>(v2059)
  t461 = extract<31:24>(v2059)
  t462 = extract<23:16>(v2059)
  t463 = extract<15:8>(v2059)
  t464 = extract<63:56>(v2049)
  t465 = extract<55:48>(v2049)
  t466 = extract<47:40>(v2049)
  t467 = extract<39:32>(v2049)
  t468 = extract<31:24>(v2049)
  t469 = extract<23:16>(v2049)
  t470 = extract<15:8>(v2049)
  t471 = extract<63:56>(v2805)
  t472 = extract<55:48>(v2805)
  t473 = extract<47:40>(v2805)
  t474 = extract<39:32>(v2805)
  t475 = extract<31:24>(v2805)
  t476 = extract<23:16>(v2805)
  t477 = extract<15:8>(v2805)
  t478 = extract<31:0>(v2906)
  t479 = extract<63:56>(v2991)
  t480 = extract<55:48>(v2991)
  t481 = extract<47:40>(v2991)
  t482 = extract<39:32>(v2991)
  t483 = extract<31:24>(v2991)
  t484 = extract<23:16>(v2991)
  t485 = extract<15:8>(v2991)
  t486 = extract<63:56>(v3019)
  t487 = extract<55:48>(v3019)
  t488 = extract<47:40>(v3019)
  t489 = extract<39:32>(v3019)
  t490 = extract<31:24>(v3019)
  t491 = extract<23:16>(v3019)
  t492 = extract<15:8>(v3019)
  t493 = extract<63:56>(v3032)
  t494 = extract<55:48>(v3032)
  t495 = extract<47:40>(v3032)
  t496 = extract<39:32>(v3032)
  t497 = extract<31:24>(v3032)
  t498 = extract<23:16>(v3032)
  t499 = extract<15:8>(v3032)
  t500 = extract<63:56>(v3058)
  t501 = extract<55:48>(v3058)
  t502 = extract<47:40>(v3058)
  t503 = extract<39:32>(v3058)
  t504 = extract<31:24>(v3058)
  t505 = extract<23:16>(v3058)
  t506 = extract<15:8>(v3058)
  t507 = extract<63:56>(v3084)
  t508 = extract<55:48>(v3084)
  t509 = extract<47:40>(v3084)
  t510 = extract<39:32>(v3084)
  t511 = extract<31:24>(v3084)
  t512 = extract<23:16>(v3084)
  t513 = extract<15:8>(v3084)
  t514 = extract<63:56>(v3097)
  t515 = extract<55:48>(v3097)
  t516 = extract<47:40>(v3097)
  t517 = extract<39:32>(v3097)
  t518 = extract<31:24>(v3097)
  t519 = extract<23:16>(v3097)
  t520 = extract<15:8>(v3097)
  t521 = extract<31:0>(v5366)
  t522 = extract<31:0>(v5431)
  t523 = extract<31:0>(v5507)
  t524 = extract<63:56>(v5537)
  t525 = extract<55:48>(v5537)
  t526 = extract<47:40>(v5537)
  t527 = extract<39:32>(v5537)
  t528 = extract<31:24>(v5537)
  t529 = extract<23:16>(v5537)
  t530 = extract<15:8>(v5537)
  t531 = extract<31:0>(v5592)
  t532 = extract<63:56>(v5622)
  t533 = extract<55:48>(v5622)
  t534 = extract<47:40>(v5622)
  t535 = extract<39:32>(v5622)
  t536 = extract<31:24>(v5622)
  t537 = extract<23:16>(v5622)
  t538 = extract<15:8>(v5622)
  t539 = extract<63:56>(v5662)
  t540 = extract<55:48>(v5662)
  t541 = extract<47:40>(v5662)
  t542 = extract<39:32>(v5662)
  t543 = extract<31:24>(v5662)
  t544 = extract<23:16>(v5662)
  t545 = extract<15:8>(v5662)
  t546 = (0x1 & ((v5749 == 0) ? 0x1 : 0x0))
  t547 = zext<?>(v5760)
  t548 = extract<31:0>(v5803)
  t549 = extract<31:0>(v5884)
  t550 = extract<31:0>(v5958)
  t551 = extract<31:0>(v6151)
  t552 = (v6214 - v6221)
  t553 = extract<31:0>(v6259)
  t554 = (((v6113 == 1) ? 0x1 : 0x0) & 0x1)
  t555 = zext<?>(v6289)
  t556 = (extract<31:0>(v6240) & v6290)
  t557 = extract<63:56>(v6294)
  t558 = extract<55:48>(v6294)
  t559 = extract<47:40>(v6294)
  t560 = extract<39:32>(v6294)
  t561 = extract<31:24>(v6293)
  t562 = extract<23:16>(v6293)
  t563 = extract<15:8>(v6293)
  t564 = extract<63:56>(v6323)
  t565 = extract<55:48>(v6323)
  t566 = extract<47:40>(v6323)
  t567 = extract<39:32>(v6323)
  t568 = extract<31:24>(v6323)
  t569 = extract<23:16>(v6323)
  t570 = extract<15:8>(v6323)
  t571 = extract<63:56>(v6383)
  t572 = extract<55:48>(v6383)
  t573 = extract<47:40>(v6383)
  t574 = extract<39:32>(v6383)
  t575 = extract<31:24>(v6383)
  t576 = extract<23:16>(v6383)
  t577 = extract<15:8>(v6383)
  t578 = extract<31:0>(v6423)
  t579 = extract<31:0>(v6496)
  t580 = extract<31:0>(v6570)
  t581 = extract<31:0>(v6688)
  t582 = (v6734 - v6741)
  t583 = (((v6667 == 1) ? 0x1 : 0x0) & 0x1)
  t584 = zext<?>(v6755)
  t585 = (extract<31:0>(v6753) & v6756)
  t586 = extract<31:0>(v6784)
  t587 = extract<63:56>(v6823)
  t588 = extract<55:48>(v6823)
  t589 = extract<47:40>(v6823)
  t590 = extract<39:32>(v6823)
  t591 = extract<31:24>(v6823)
  t592 = extract<23:16>(v6823)
  t593 = extract<15:8>(v6823)
  t594 = extract<63:56>(v6943)
  t595 = extract<55:48>(v6943)
  t596 = extract<47:40>(v6943)
  t597 = extract<39:32>(v6943)
  t598 = extract<31:24>(v6943)
  t599 = extract<23:16>(v6943)
  t600 = extract<15:8>(v6943)
  t601 = extract<63:56>(v7204)
  t602 = extract<55:48>(v7204)
  t603 = extract<47:40>(v7204)
  t604 = extract<39:32>(v7204)
  t605 = extract<31:24>(v7204)
  t606 = extract<23:16>(v7204)
  t607 = extract<15:8>(v7204)
  t608 = extract<63:56>(v7459)
  t609 = extract<55:48>(v7459)
  t610 = extract<47:40>(v7459)
  t611 = extract<39:32>(v7459)
  t612 = extract<31:24>(v7459)
  t613 = extract<23:16>(v7459)
  t614 = extract<15:8>(v7459)
  t615 = extract<63:56>(v7472)
  t616 = extract<55:48>(v7472)
  t617 = extract<47:40>(v7472)
  t618 = extract<39:32>(v7472)
  t619 = extract<31:24>(v7472)
  t620 = extract<23:16>(v7472)
  t621 = extract<15:8>(v7472)
  t622 = extract<63:56>(v7369)
  t623 = extract<55:48>(v7369)
  t624 = extract<47:40>(v7369)
  t625 = extract<39:32>(v7369)
  t626 = extract<31:24>(v7369)
  t627 = extract<23:16>(v7369)
  t628 = extract<15:8>(v7369)
  t629 = (0x30 & (0x1 | ((v7419 == 1) ? 0x1 : 0x0)))
  t630 = zext<?>(v7521)
  t631 = extract<63:56>(v7574)
  t632 = extract<55:48>(v7574)
  t633 = extract<47:40>(v7574)
  t634 = extract<39:32>(v7574)
  t635 = extract<31:24>(v7574)
  t636 = extract<23:16>(v7574)
  t637 = extract<15:8>(v7574)
  t638 = extract<63:56>(v7568)
  t639 = extract<55:48>(v7568)
  t640 = extract<47:40>(v7568)
  t641 = extract<39:32>(v7568)
  t642 = extract<31:24>(v6759)
  t643 = extract<23:16>(v6759)
  t644 = extract<15:8>(v6759)
  t645 = extract<63:56>(v7779)
  t646 = extract<55:48>(v7779)
  t647 = extract<47:40>(v7779)
  t648 = extract<39:32>(v7779)
  t649 = extract<31:24>(v7779)
  t650 = extract<23:16>(v7779)
  t651 = extract<15:8>(v7779)
  t652 = extract<63:56>(v8068)
  t653 = extract<55:48>(v8068)
  t654 = extract<47:40>(v8068)
  t655 = extract<39:32>(v8068)
  t656 = extract<31:24>(v8068)
  t657 = extract<23:16>(v8068)
  t658 = extract<15:8>(v8068)
  t659 = extract<63:56>(v8428)
  t660 = extract<55:48>(v8428)
  t661 = extract<47:40>(v8428)
  t662 = extract<39:32>(v8428)
  t663 = extract<31:24>(v8428)
  t664 = extract<23:16>(v8428)
  t665 = extract<15:8>(v8428)
  t666 = extract<63:56>(v8481)
  t667 = extract<55:48>(v8481)
  t668 = extract<47:40>(v8481)
  t669 = extract<39:32>(v8481)
  t670 = extract<31:24>(v8481)
  t671 = extract<23:16>(v8481)
  t672 = extract<15:8>(v8481)
  t673 = extract<63:56>(v8642)
  t674 = extract<55:48>(v8642)
  t675 = extract<47:40>(v8642)
  t676 = extract<39:32>(v8642)
  t677 = extract<31:24>(v8642)
  t678 = extract<23:16>(v8642)
  t679 = extract<15:8>(v8642)
  t680 = extract<63:56>(v8618)
  t681 = extract<55:48>(v8618)
  t682 = extract<47:40>(v8618)
  t683 = extract<39:32>(v8618)
  t684 = extract<31:24>(v8618)
  t685 = extract<23:16>(v8618)
  t686 = extract<15:8>(v8618)
  t687 = extract<63:56>(v8640)
  t688 = extract<55:48>(v8640)
  t689 = extract<47:40>(v8640)
  t690 = extract<39:32>(v8640)
  t691 = extract<31:24>(v8640)
  t692 = extract<23:16>(v8640)
  t693 = extract<15:8>(v8640)
  t694 = extract<63:56>(v8626)
  t695 = extract<55:48>(v8626)
  t696 = extract<47:40>(v8626)
  t697 = extract<39:32>(v8626)
  t698 = extract<31:24>(v8626)
  t699 = extract<23:16>(v8626)
  t700 = extract<15:8>(v8626)
  t701 = extract<63:56>(v8658)
  t702 = extract<55:48>(v8658)
  t703 = extract<47:40>(v8658)
  t704 = extract<39:32>(v8658)
  t705 = extract<31:24>(v8658)
  t706 = extract<23:16>(v8658)
  t707 = extract<15:8>(v8658)
  t708 = extract<63:56>(v8648)
  t709 = extract<55:48>(v8648)
  t710 = extract<47:40>(v8648)
  t711 = extract<39:32>(v8648)
  t712 = extract<31:24>(v8648)
  t713 = extract<23:16>(v8648)
  t714 = extract<15:8>(v8648)
  t715 = extract<63:56>(v8656)
  t716 = extract<55:48>(v8656)
  t717 = extract<47:40>(v8656)
  t718 = extract<39:32>(v8656)
  t719 = extract<31:24>(v8656)
  t720 = extract<23:16>(v8656)
  t721 = extract<15:8>(v8656)
  t722 = extract<63:56>(v8809)
  t723 = extract<55:48>(v8809)
  t724 = extract<47:40>(v8809)
  t725 = extract<39:32>(v8809)
  t726 = extract<31:24>(v8809)
  t727 = extract<23:16>(v8809)
  t728 = extract<15:8>(v8809)
  t729 = extract<63:56>(v8612)
  t730 = extract<55:48>(v8612)
  t731 = extract<47:40>(v8612)
  t732 = extract<39:32>(v8612)
  t733 = extract<31:24>(v8612)
  t734 = extract<23:16>(v8612)
  t735 = extract<15:8>(v8612)
  t736 = extract<63:56>(v8867)
  t737 = extract<55:48>(v8867)
  t738 = extract<47:40>(v8867)
  t739 = extract<39:32>(v8867)
  t740 = extract<31:24>(v8867)
  t741 = extract<23:16>(v8867)
  t742 = extract<15:8>(v8867)
  t743 = extract<63:56>(v8858)
  t744 = extract<55:48>(v8858)
  t745 = extract<47:40>(v8858)
  t746 = extract<39:32>(v8858)
  t747 = extract<31:24>(v8858)
  t748 = extract<23:16>(v8858)
  t749 = extract<15:8>(v8858)
  t750 = extract<63:56>(v8849)
  t751 = extract<55:48>(v8849)
  t752 = extract<47:40>(v8849)
  t753 = extract<39:32>(v8849)
  t754 = extract<31:24>(v8849)
  t755 = extract<23:16>(v8849)
  t756 = extract<15:8>(v8849)
  t757 = extract<63:56>(v8636)
  t758 = extract<55:48>(v8636)
  t759 = extract<47:40>(v8636)
  t760 = extract<39:32>(v8636)
  t761 = extract<31:24>(v8636)
  t762 = extract<23:16>(v8636)
  t763 = extract<15:8>(v8636)
  t764 = extract<63:56>(v8864)
  t765 = extract<55:48>(v8864)
  t766 = extract<47:40>(v8864)
  t767 = extract<39:32>(v8864)
  t768 = extract<31:24>(v8864)
  t769 = extract<23:16>(v8864)
  t770 = extract<15:8>(v8864)
  t771 = extract<63:56>(v8870)
  t772 = extract<55:48>(v8870)
  t773 = extract<47:40>(v8870)
  t774 = extract<39:32>(v8870)
  t775 = extract<31:24>(v8870)
  t776 = extract<23:16>(v8870)
  t777 = extract<15:8>(v8870)
  t778 = extract<63:56>(v8852)
  t779 = extract<55:48>(v8852)
  t780 = extract<47:40>(v8852)
  t781 = extract<39:32>(v8852)
  t782 = extract<31:24>(v8852)
  t783 = extract<23:16>(v8852)
  t784 = extract<15:8>(v8852)
  t785 = extract<63:56>(v8816)
  t786 = extract<55:48>(v8816)
  t787 = extract<47:40>(v8816)
  t788 = extract<39:32>(v8816)
  t789 = extract<31:24>(v8816)
  t790 = extract<23:16>(v8816)
  t791 = extract<15:8>(v8816)
  t792 = extract<63:56>(v9218)
  t793 = extract<55:48>(v9218)
  t794 = extract<47:40>(v9218)
  t795 = extract<39:32>(v9218)
  t796 = extract<31:24>(v9218)
  t797 = extract<23:16>(v9218)
  t798 = extract<15:8>(v9218)
  t799 = extract<63:56>(v8855)
  t800 = extract<55:48>(v8855)
  t801 = extract<47:40>(v8855)
  t802 = extract<39:32>(v8855)
  t803 = extract<31:24>(v8855)
  t804 = extract<23:16>(v8855)
  t805 = extract<15:8>(v8855)
  t806 = extract<63:56>(v8662)
  t807 = extract<55:48>(v8662)
  t808 = extract<47:40>(v8662)
  t809 = extract<39:32>(v8662)
  t810 = extract<31:24>(v8662)
  t811 = extract<23:16>(v8662)
  t812 = extract<15:8>(v8662)
  t813 = extract<63:56>(v10195)
  t814 = extract<55:48>(v10195)
  t815 = extract<47:40>(v10195)
  t816 = extract<39:32>(v10195)
  t817 = extract<31:24>(v10195)
  t818 = extract<23:16>(v10195)
  t819 = extract<15:8>(v10195)
  t820 = extract<63:56>(v10247)
  t821 = extract<55:48>(v10247)
  t822 = extract<47:40>(v10247)
  t823 = extract<39:32>(v10247)
  t824 = extract<31:24>(v10247)
  t825 = extract<23:16>(v10247)
  t826 = extract<15:8>(v10247)
  t827 = extract<63:56>(v10286)
  t828 = extract<55:48>(v10286)
  t829 = extract<47:40>(v10286)
  t830 = extract<39:32>(v10286)
  t831 = extract<31:24>(v10286)
  t832 = extract<23:16>(v10286)
  t833 = extract<15:8>(v10286)
  t834 = extract<31:0>(v10193)
  t835 = (v11002 & 0xffffff)
  t836 = extract<31:0>((0x18 + v10193))
  t837 = (v11013 & 0xffffff)
  t838 = extract<31:0>(v11026)
  t839 = (v11033 & 0xffffff)
  t840 = (v11016 - v11005)
  t841 = (extract<31:0>(v11026) + zext<?>(v11046))
  t842 = (v11052 & 0xffffff)
  t843 = (v11077 - v11036)
  t844 = (extract<15:0>(v11087) + zext<?>(v11096))
  t845 = zext<?>(v11135)
  t846 = extract<31:0>(v12049)
  t847 = extract<31:0>(v12105)
  t848 = extract<31:0>(v12201)
  t849 = extract<31:0>(v12309)
  t850 = (v12348 - v12355)
  t851 = extract<31:0>(v12409)
  t852 = extract<63:56>(v12448)
  t853 = extract<55:48>(v12448)
  t854 = extract<47:40>(v12448)
  t855 = extract<39:32>(v12448)
  t856 = extract<31:24>(v12448)
  t857 = extract<23:16>(v12448)
  t858 = extract<15:8>(v12448)
  t859 = (extract<31:0>(v12392) & extract<31:0>(v12290))
  t860 = extract<63:56>(v12533)
  t861 = extract<55:48>(v12533)
  t862 = extract<47:40>(v12533)
  t863 = extract<39:32>(v12533)
  t864 = extract<31:24>(v12532)
  t865 = extract<23:16>(v12532)
  t866 = extract<15:8>(v12532)
  t867 = extract<63:56>(v12754)
  t868 = extract<55:48>(v12754)
  t869 = extract<47:40>(v12754)
  t870 = extract<39:32>(v12754)
  t871 = extract<31:24>(v12754)
  t872 = extract<23:16>(v12754)
  t873 = extract<15:8>(v12754)
  t874 = extract<63:56>(v13299)
  t875 = extract<55:48>(v13299)
  t876 = extract<47:40>(v13299)
  t877 = extract<39:32>(v13299)
  t878 = extract<31:24>(v13299)
  t879 = extract<23:16>(v13299)
  t880 = extract<15:8>(v13299)
  t881 = extract<63:56>(v16419)
  t882 = extract<55:48>(v16419)
  t883 = extract<47:40>(v16419)
  t884 = extract<39:32>(v16419)
  t885 = extract<31:24>(v16419)
  t886 = extract<23:16>(v16419)
  t887 = extract<15:8>(v16419)
  t888 = (((v12261 == 0) ? 0x1 : 0x0) | ((v12169 == 0) ? 0x1 : 0x0))
  t889 = zext<?>(v16692)
  t890 = extract<63:56>(v16755)
  t891 = extract<55:48>(v16755)
  t892 = extract<47:40>(v16755)
  t893 = extract<39:32>(v16755)
  t894 = extract<31:24>(v16755)
  t895 = extract<23:16>(v16755)
  t896 = extract<15:8>(v16755)
  t897 = (v16692 | ((v12377 == 0) ? 0x1 : 0x0))
  t898 = zext<?>(v16795)
  t899 = (0x1 & v16796)
  t900 = (v16799 | 0x1)
  t901 = extract<63:56>(v16954)
  t902 = extract<55:48>(v16954)
  t903 = extract<47:40>(v16954)
  t904 = extract<39:32>(v16954)
  t905 = extract<31:24>(v16954)
  t906 = extract<23:16>(v16954)
  t907 = extract<15:8>(v16954)
  t908 = extract<63:56>(v17095)
  t909 = extract<55:48>(v17095)
  t910 = extract<47:40>(v17095)
  t911 = extract<39:32>(v17095)
  t912 = extract<31:24>(v17095)
  t913 = extract<23:16>(v17095)
  t914 = extract<15:8>(v17095)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426f8f05: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141376495: mov rbp, rsp
    rbp = v2770;

    // 0x14137649f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413764aa: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1413764b6: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1413764be: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1413764f7: mov rdi, rsi
    rdi = v2862;

    // 0x14137651e: setb bl
    rbx = t1;

    // 0x14137652b: mov rcx, rdx
    rcx = v2912;

    // 0x14137652e: mov r8, rdx
    r8 = v2912;

    // 0x141376534: mov rdx, rcx
    rdx = v2918;

    // 0x141376547: mov edx, ebx
    rdx = t2;

    // 0x141376549: or dl, dil
    rdx = t3;

    // 0x14137654c: mov r10, rdi
    r10 = v2864;

    // 0x141376556: imul rsi, rdx
    rsi = v2938;

    // 0x141376560: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14137657e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14137658a: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141376599: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1413765a8: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1413765b7: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1413765c6: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1413765d2: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141376613: imul rsi, rdx
    rsi = v3144;

    // 0x14137664b: mov rcx, r9
    rcx = v2818;

    // 0x141376654: mov rsi, rcx
    rsi = v3206;

    // 0x141376664: imul rcx, r15
    rcx = v3226;

    // 0x141376690: imul rdx, r15
    rdx = v3278;

    // 0x1413766b5: imul rcx, r15
    rcx = v3313;

    // 0x1413766ff: imul rcx, r10
    rcx = v3401;

    // 0x141376773: mov rax, rcx
    rax = v3538;

    // 0x1413767b0: mov r14, rdi
    r14 = v3174;

    // 0x1413767b3: xor r14, rbx
    r14 = v3619;

    // 0x1413767ba: mov rdx, r14
    rdx = v3630;

    // 0x1413767cc: mov r11, r14
    r11 = v3630;

    // 0x1413767eb: xor r11, r14
    r11 = v3630;

    // 0x1413767fc: mov r14, rdi
    r14 = v3174;

    // 0x1413767ff: xor r14, r10
    r14 = v3712;

    // 0x141376806: mov rdx, r14
    rdx = v3723;

    // 0x14137680d: mov rbx, r14
    rbx = v3723;

    // 0x141376826: imul r8, r15
    r8 = v3374;

    // 0x141376846: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3451;

    // 0x14137684a: imul rcx, r15
    rcx = v3818;

    // 0x141376852: imul rsi, r15
    rsi = v3509;

    // 0x141376882: mov rdx, rdi
    rdx = v3174;

    // 0x141376885: xor rdx, r10
    rdx = v3887;

    // 0x14137688c: mov r15, rdx
    r15 = v3898;

    // 0x141376893: mov r11, rdx
    r11 = v3898;

    // 0x1413768ce: xor rdi, r10
    rdi = v3971;

    // 0x1413768d5: mov rdx, rdi
    rdx = v3980;

    // 0x1413768dc: mov r15, rdi
    r15 = v3980;

    // 0x1413768e7: shr r15, cl
    r15 = v3997;

    // 0x14137692e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3112;

    // 0x141376935: mov r8, r9
    r8 = v4087;

    // 0x141376938: xor r8, r10
    r8 = v4085;

    // 0x14137693f: mov rdx, r8
    rdx = v4098;

    // 0x141376946: mov rdi, r8
    rdi = v4098;

    // 0x141376961: mov r14, r9
    r14 = v4087;

    // 0x141376964: xor r14, r8
    r14 = v4138;

    // 0x14137696b: mov rdx, r14
    rdx = v4149;

    // 0x141376972: mov rbx, r14
    rbx = v4149;

    // 0x141376998: mov r10, r9
    r10 = v4087;

    // 0x14137699b: xor r10, r8
    r10 = v4204;

    // 0x1413769a2: mov rdx, r10
    rdx = v4215;

    // 0x1413769a9: mov r14, r10
    r14 = v4215;

    // 0x141376a03: mov r11, r9
    r11 = v4087;

    // 0x141376a06: xor r11, r8
    r11 = v4327;

    // 0x141376a0d: mov rdx, r11
    rdx = v4338;

    // 0x141376a14: mov r14, r11
    r14 = v4338;

    // 0x141376a1f: shr r14, cl
    r14 = v4355;

    // 0x141376a4d: mov r10, qword ptr [rbp - 0x88]
    r10 = v3222;

    // 0x141376a54: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3572;

    // 0x141376a68: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3682;

    // 0x141376a74: add rcx, rdx
    rcx = v4441;

    // 0x141376a77: mov r15, qword ptr [rbp - 0x40]
    r15 = v2883;

    // 0x141376a7b: imul rcx, r15
    rcx = v4466;

    // 0x141376ab5: mov r9, qword ptr [rbp - 0x48]
    r9 = v2864;

    // 0x141376ab9: imul r8, r9
    r8 = v4507;

    // 0x141376ae5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3592;

    // 0x141376b0d: add rcx, r8
    rcx = v4641;

    // 0x141376b10: imul rcx, r15
    rcx = v4653;

    // 0x141376b44: mov rax, rsi
    rax = v4013;

    // 0x141376b4d: imul r8, r9
    r8 = v4692;

    // 0x141376b96: imul rsi, r9
    rsi = v4815;

    // 0x141376bd1: mov rax, qword ptr [rbp - 0x50]
    rax = v3193;

    // 0x141376bd5: imul r8, rax
    r8 = v4854;

    // 0x141376bed: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3006;

    // 0x141376bf1: mov r10, rdi
    r10 = v4915;

    // 0x141376bfb: mov rsi, r10
    rsi = v4926;

    // 0x141376c0b: mov r8, r10
    r8 = v4926;

    // 0x141376c18: xor r8, r10
    r8 = v4926;

    // 0x141376c29: mov r10, rdi
    r10 = v4915;

    // 0x141376c33: mov rsi, r10
    rsi = v4998;

    // 0x141376c3a: mov r11, r10
    r11 = v4998;

    // 0x141376c68: mov r11, rdi
    r11 = v4915;

    // 0x141376c72: mov rsi, r11
    rsi = v5070;

    // 0x141376c79: mov rbx, r11
    rbx = v5070;

    // 0x141376c86: xor rbx, r11
    rbx = v5070;

    // 0x141376ca7: mov rbx, rdi
    rbx = v4915;

    // 0x141376cb1: mov rsi, rbx
    rsi = v5141;

    // 0x141376cb8: mov r14, rbx
    r14 = v5141;

    // 0x141376cdc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4583;

    // 0x141376ce0: imul rsi, rax
    rsi = v5201;

    // 0x141376ce8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4768;

    // 0x141376cec: imul rsi, rax
    rsi = v5218;

    // 0x141376d0d: mov rsi, rdi
    rsi = v5260;

    // 0x141376d14: mov r11, rdi
    r11 = v5260;

    // 0x141376d25: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3820;

    // 0x141376d29: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3839;

    // 0x141376d31: xor r11, rdi
    r11 = v5260;

    // 0x141376d57: mov r11, qword ptr [rbp - 0x68]
    r11 = v3084;

    // 0x141376d5b: mov r10, r11
    r10 = v5349;

    // 0x141376d5e: xor r10, r8
    r10 = t4;

    // 0x141376d61: imul r10, r8
    r10 = t5;

    // 0x141376d65: mov rdx, r10
    rdx = v5360;

    // 0x141376d68: shr rdx, 0x3c
    rdx = t6;

    // 0x141376d6c: mov rsi, r10
    rsi = v5360;

    // 0x141376d72: shr rsi, cl
    rsi = t7;

    // 0x141376d75: mov ecx, edx
    rcx = t8;

    // 0x141376d77: shr rsi, cl
    rsi = t9;

    // 0x141376d8a: mov r14, r11
    r14 = v5349;

    // 0x141376d8d: mov rdi, r11
    rdi = v5349;

    // 0x141376d90: xor r14, rbx
    r14 = t10;

    // 0x141376d93: imul r14, rbx
    r14 = t11;

    // 0x141376d97: mov rdx, r14
    rdx = v5425;

    // 0x141376d9a: shr rdx, 0x3c
    rdx = t12;

    // 0x141376d9e: mov r11, r14
    r11 = v5425;

    // 0x141376da4: shr r11, cl
    r11 = t13;

    // 0x141376da7: mov ecx, edx
    rcx = t14;

    // 0x141376da9: shr r11, cl
    r11 = t15;

    // 0x141376dac: xor rsi, r10
    rsi = t16;

    // 0x141376daf: imul rsi, r8
    rsi = t17;

    // 0x141376db3: xor r11, r14
    r11 = t18;

    // 0x141376db6: imul r11, rbx
    r11 = t19;

    // 0x141376dba: xor r11, rsi
    r11 = t20;

    // 0x141376dc7: mov r14, rdi
    r14 = v5416;

    // 0x141376dca: mov rbx, rdi
    rbx = v5416;

    // 0x141376dcd: xor rbx, r10
    rbx = t21;

    // 0x141376dd0: imul rbx, r10
    rbx = t22;

    // 0x141376dd4: mov rdx, rbx
    rdx = v5501;

    // 0x141376dd7: shr rdx, 0x3c
    rdx = t23;

    // 0x141376ddb: mov r8, rbx
    r8 = v5501;

    // 0x141376de1: shr r8, cl
    r8 = t24;

    // 0x141376de4: mov ecx, edx
    rcx = t25;

    // 0x141376de6: shr r8, cl
    r8 = t26;

    // 0x141376df3: xor rcx, r11
    rcx = t27;

    // 0x141376df6: mov rdi, rcx
    rdi = v5537;

    // 0x141376e00: xor r8, rbx
    r8 = t28;

    // 0x141376e03: imul r8, r10
    r8 = t29;

    // 0x141376e07: xor r8, rsi
    r8 = t30;

    // 0x141376e14: mov r11, r14
    r11 = v5490;

    // 0x141376e17: xor r11, r10
    r11 = t31;

    // 0x141376e1a: imul r11, r10
    r11 = t32;

    // 0x141376e1e: mov rdx, r11
    rdx = v5586;

    // 0x141376e21: shr rdx, 0x3c
    rdx = t33;

    // 0x141376e25: mov rbx, r11
    rbx = v5586;

    // 0x141376e2b: shr rbx, cl
    rbx = t34;

    // 0x141376e2e: mov ecx, edx
    rcx = t35;

    // 0x141376e30: shr rbx, cl
    rbx = t36;

    // 0x141376e3d: xor rcx, r8
    rcx = t37;

    // 0x141376e40: mov rdx, rcx
    rdx = v5622;

    // 0x141376e47: xor rbx, r11
    rbx = t38;

    // 0x141376e4a: imul rbx, r10
    rbx = t39;

    // 0x141376e4e: xor rbx, rsi
    rbx = t40;

    // 0x141376e5b: xor rcx, rbx
    rcx = t41;

    // 0x141376e5e: mov r8, rcx
    r8 = v5662;

    // 0x141376e77: mov rcx, r15
    rcx = v4474;

    // 0x141376e8a: sub r15, r9
    r15 = v5721;

    // 0x141376e8d: imul r15, rax
    r15 = v5723;

    // 0x141376e91: mov rax, rdx
    rax = v5629;

    // 0x141376e94: or rax, rdi
    rax = t42;

    // 0x141376e97: or rax, r8
    rax = t43;

    // 0x141376e9a: setne al
    rax = t44;

    // 0x141376e9d: and cl, al
    rcx = t45;

    // 0x141376e9f: movzx eax, cl
    rax = t46;

    // 0x141376ea5: mov rsi, rax
    rsi = v5764;

    // 0x141376eb6: mov r14, qword ptr [rbp - 0x90]
    r14 = v3019;

    // 0x141376ebd: mov r10, r14
    r10 = v5786;

    // 0x141376ec0: xor r10, rdi
    r10 = t47;

    // 0x141376ec3: imul r10, rdi
    r10 = t48;

    // 0x141376ec7: mov rdx, r10
    rdx = v5797;

    // 0x141376eca: shr rdx, 0x3c
    rdx = t49;

    // 0x141376ed9: mov r8, r10
    r8 = v5797;

    // 0x141376ede: shr r8, cl
    r8 = t50;

    // 0x141376ee1: mov ecx, edx
    rcx = t51;

    // 0x141376ee3: shr r8, cl
    r8 = t52;

    // 0x141376ee6: add r15, r9
    r15 = v5731;

    // 0x141376ef3: mov rbx, r14
    rbx = v5786;

    // 0x141376ef6: xor rbx, r11
    rbx = t53;

    // 0x141376ef9: imul rbx, r11
    rbx = t54;

    // 0x141376efd: mov rdx, rbx
    rdx = v5878;

    // 0x141376f00: shr rdx, 0x3c
    rdx = t55;

    // 0x141376f04: mov r9, rbx
    r9 = v5878;

    // 0x141376f09: shr r9, cl
    r9 = t56;

    // 0x141376f0c: mov ecx, edx
    rcx = t57;

    // 0x141376f0e: shr r9, cl
    r9 = t58;

    // 0x141376f11: xor r8, r10
    r8 = t59;

    // 0x141376f14: imul r8, rdi
    r8 = t60;

    // 0x141376f18: xor r9, rbx
    r9 = t61;

    // 0x141376f1b: imul r9, r11
    r9 = t62;

    // 0x141376f1f: xor r9, r8
    r9 = t63;

    // 0x141376f2c: mov r10, r14
    r10 = v5786;

    // 0x141376f2f: xor r10, rdi
    r10 = t64;

    // 0x141376f32: imul r10, rdi
    r10 = t65;

    // 0x141376f36: mov rdx, r10
    rdx = v5952;

    // 0x141376f39: shr rdx, 0x3c
    rdx = t66;

    // 0x141376f3d: mov r11, r10
    r11 = v5952;

    // 0x141376f42: shr r11, cl
    r11 = t67;

    // 0x141376f45: mov ecx, edx
    rcx = t68;

    // 0x141376f47: shr r11, cl
    r11 = t69;

    // 0x141376f54: xor rcx, r9
    rcx = t70;

    // 0x141376f57: xor r11, r10
    r11 = t71;

    // 0x141376f5a: imul r11, rdi
    r11 = t72;

    // 0x141376f5e: xor r11, r8
    r11 = t73;

    // 0x141376f6b: xor rdx, r11
    rdx = t74;

    // 0x141376f82: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2864;

    // 0x141376f89: lea r13, [r15 + rdi]
    r13 = v5859;

    // 0x141376f8d: mov r12, rdi
    r12 = v6032;

    // 0x141376fae: imul r9, rdi
    r9 = v6064;

    // 0x141376fb6: or rdx, rcx
    rdx = t75;

    // 0x141376fb9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4554;

    // 0x141376fbd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5203;

    // 0x141376fc9: sete bl
    rbx = t76;

    // 0x141376fd6: mov r10, r14
    r10 = v5786;

    // 0x141376fd9: xor r10, rdi
    r10 = t77;

    // 0x141376fdc: imul r10, rdi
    r10 = t78;

    // 0x141376fe0: mov rdx, r10
    rdx = v6145;

    // 0x141376fe3: shr rdx, 0x3c
    rdx = t79;

    // 0x141376fe7: mov r11, r10
    r11 = v6145;

    // 0x141376fec: shr r11, cl
    r11 = t80;

    // 0x141376fef: mov ecx, edx
    rcx = t81;

    // 0x141376ff1: shr r11, cl
    r11 = t82;

    // 0x141376ff4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4739;

    // 0x141376ff8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5220;

    // 0x141376ffc: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4894;

    // 0x141377007: and bl, sil
    rbx = t83;

    // 0x14137700a: xor r11, r10
    r11 = t84;

    // 0x14137700d: imul r11, rdi
    r11 = t85;

    // 0x141377011: xor r11, r8
    r11 = t86;

    // 0x141377023: sete dl
    rdx = t87;

    // 0x141377026: mov r11, rdx
    r11 = v6238;

    // 0x141377033: mov rcx, r14
    rcx = v5786;

    // 0x141377036: xor rcx, rdi
    rcx = t88;

    // 0x141377039: imul rcx, rdi
    rcx = t89;

    // 0x14137703d: mov rdx, rcx
    rdx = v6253;

    // 0x141377040: shr rdx, 0x3c
    rdx = t90;

    // 0x141377044: mov r14, rcx
    r14 = v6253;

    // 0x141377047: mov r10, rcx
    r10 = v6253;

    // 0x14137704c: shr r14, cl
    r14 = t91;

    // 0x14137704f: mov ecx, edx
    rcx = t92;

    // 0x141377051: shr r14, cl
    r14 = t93;

    // 0x141377054: movzx eax, bl
    rax = t94;

    // 0x141377057: and r11d, eax
    r11 = t95;

    // 0x141377061: xor r14, r10
    r14 = t96;

    // 0x141377064: imul r14, rdi
    r14 = t97;

    // 0x141377068: xor r14, r8
    r14 = t98;

    // 0x14137706f: mov rax, r14
    rax = v6323;

    // 0x141377072: sub rax, r15
    rax = t99;

    // 0x141377075: sub rax, r12
    rax = v6343;

    // 0x141377078: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6093;

    // 0x14137707c: sub rax, rcx
    rax = t100;

    // 0x141377089: add r12, rax
    r12 = t101;

    // 0x14137708c: imul r12, r11
    r12 = t102;

    // 0x141377090: lea rax, [rcx + r12]
    rax = t103;

    // 0x141377098: sub r13, rax
    r13 = t104;

    // 0x1413770a5: mov r9, qword ptr [rbp - 0x68]
    r9 = v3084;

    // 0x1413770a9: mov r10, r9
    r10 = v6406;

    // 0x1413770ac: xor r10, r14
    r10 = t105;

    // 0x1413770af: imul r10, r14
    r10 = t106;

    // 0x1413770b3: mov rdx, r10
    rdx = v6417;

    // 0x1413770b6: shr rdx, 0x3c
    rdx = t107;

    // 0x1413770ba: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2820;

    // 0x1413770c4: mov r8, r10
    r8 = v6417;

    // 0x1413770c9: shr r8, cl
    r8 = t108;

    // 0x1413770cc: mov ecx, edx
    rcx = t109;

    // 0x1413770ce: shr r8, cl
    r8 = t110;

    // 0x1413770db: add rbx, r13
    rbx = t111;

    // 0x1413770e8: mov rdx, r9
    rdx = v6406;

    // 0x1413770eb: xor rdx, r13
    rdx = t112;

    // 0x1413770ee: imul rdx, r13
    rdx = t113;

    // 0x1413770f2: mov r11, rdx
    r11 = v6490;

    // 0x1413770f5: shr r11, 0x3c
    r11 = t114;

    // 0x1413770f9: mov rdi, rdx
    rdi = v6490;

    // 0x1413770fe: shr rdi, cl
    rdi = t115;

    // 0x141377101: mov ecx, r11d
    rcx = t116;

    // 0x141377104: shr rdi, cl
    rdi = t117;

    // 0x141377107: xor r8, r10
    r8 = t118;

    // 0x14137710a: imul r8, r14
    r8 = t119;

    // 0x14137710e: xor rdi, rdx
    rdi = t120;

    // 0x141377111: imul rdi, r13
    rdi = t121;

    // 0x141377115: xor r8, rdi
    r8 = t122;

    // 0x141377122: mov r11, r9
    r11 = v6406;

    // 0x141377125: xor r11, r10
    r11 = t123;

    // 0x141377128: imul r11, r10
    r11 = t124;

    // 0x14137712c: mov rdx, r11
    rdx = v6564;

    // 0x14137712f: shr rdx, 0x3c
    rdx = t125;

    // 0x141377133: mov r14, r11
    r14 = v6564;

    // 0x141377138: shr r14, cl
    r14 = t126;

    // 0x14137713b: mov ecx, edx
    rcx = t127;

    // 0x14137713d: shr r14, cl
    r14 = t128;

    // 0x14137714a: xor rcx, r8
    rcx = t129;

    // 0x14137714d: xor r14, r11
    r14 = t130;

    // 0x141377150: imul r14, r10
    r14 = t131;

    // 0x141377154: xor r14, rdi
    r14 = t132;

    // 0x141377161: xor rdx, r14
    rdx = t133;

    // 0x141377167: mov r13, qword ptr [rbp - 0x50]
    r13 = v3193;

    // 0x141377176: imul rbx, rsi
    rbx = v6471;

    // 0x14137717a: or rdx, rcx
    rdx = t134;

    // 0x14137717d: sete r10b
    r10 = t135;

    // 0x14137718b: mov r11, r9
    r11 = v6406;

    // 0x14137718e: xor r11, r8
    r11 = t136;

    // 0x141377191: imul r11, r8
    r11 = t137;

    // 0x141377195: mov rdx, r11
    rdx = v6682;

    // 0x141377198: shr rdx, 0x3c
    rdx = t138;

    // 0x14137719c: mov r14, r11
    r14 = v6682;

    // 0x1413771a1: shr r14, cl
    r14 = t139;

    // 0x1413771a4: mov ecx, edx
    rcx = t140;

    // 0x1413771a6: shr r14, cl
    r14 = t141;

    // 0x1413771a9: and r10b, r13b
    r10 = t142;

    // 0x1413771ac: xor r14, r11
    r14 = t143;

    // 0x1413771af: imul r14, r8
    r14 = t144;

    // 0x1413771b3: xor r14, rdi
    r14 = t145;

    // 0x1413771c8: sete dl
    rdx = t146;

    // 0x1413771cb: movzx ecx, r10b
    rcx = t147;

    // 0x1413771cf: and edx, ecx
    rdx = t148;

    // 0x1413771d1: mov r13, rdx
    r13 = v6760;

    // 0x1413771de: xor r9, r10
    r9 = t149;

    // 0x1413771e1: imul r9, r10
    r9 = t150;

    // 0x1413771e5: mov rdx, r9
    rdx = v6778;

    // 0x1413771e8: shr rdx, 0x3c
    rdx = t151;

    // 0x1413771ec: mov r8, r9
    r8 = v6778;

    // 0x1413771f1: shr r8, cl
    r8 = t152;

    // 0x1413771f4: mov ecx, edx
    rcx = t153;

    // 0x1413771f6: shr r8, cl
    r8 = t154;

    // 0x1413771f9: xor r8, r9
    r8 = t155;

    // 0x1413771fc: imul r8, r10
    r8 = t156;

    // 0x141377200: xor r8, rdi
    r8 = t157;

    // 0x141377207: mov rax, r8
    rax = v6823;

    // 0x14137720a: sub rax, r15
    rax = t158;

    // 0x14137720d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6032;

    // 0x141377214: sub rax, rdx
    rax = v6843;

    // 0x141377217: sub rax, qword ptr [rbp - 0x38]
    rax = t159;

    // 0x14137721b: sub rax, r12
    rax = t160;

    // 0x14137721e: sub rax, rbx
    rax = t161;

    // 0x14137722b: add rcx, rax
    rcx = t162;

    // 0x141377235: add r15, rdx
    r15 = v6895;

    // 0x141377238: add r15, qword ptr [rbp - 0x10]
    r15 = t163;

    // 0x14137723c: add r15, rbx
    r15 = t164;

    // 0x141377249: add rax, r15
    rax = t165;

    // 0x14137724c: imul rcx, r13
    rcx = t166;

    // 0x141377250: mov rbx, r13
    rbx = v6767;

    // 0x141377253: add rax, rcx
    rax = t167;

    // 0x14137725a: mov r11, qword ptr [rbp - 0x98]
    r11 = v2805;

    // 0x141377261: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6119;

    // 0x141377265: sub r11, rdx
    r11 = v6962;

    // 0x141377268: mov cl, byte ptr [rbp - 0x58]
    rcx = t168;

    // 0x14137726b: or cl, byte ptr [rbp - 1]
    rcx = t168;

    // 0x141377278: mov r8, qword ptr [rbp - 0x20]
    r8 = v5764;

    // 0x14137727c: or rsi, r8
    rsi = v6994;

    // 0x141377291: mov rax, qword ptr [rbp - 0x30]
    rax = v2820;

    // 0x141377298: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2818;

    // 0x14137729f: sub r9, rdx
    r9 = v7029;

    // 0x1413772a5: sub rdi, rsi
    rdi = v7039;

    // 0x1413772c5: mov rax, qword ptr [rbp - 0x40]
    rax = v6080;

    // 0x1413772c9: imul r10, rax
    r10 = v7057;

    // 0x1413772cd: sub rdi, rsi
    rdi = v7074;

    // 0x1413772d0: add rsi, r10
    rsi = v7084;

    // 0x1413772d6: mov r10, r11
    r10 = v6966;

    // 0x1413772d9: sub r10, rsi
    r10 = t169;

    // 0x1413772dc: mov r9, r10
    r9 = v7114;

    // 0x1413772df: mov r14, r10
    r14 = v7114;

    // 0x1413772e2: mov r12, qword ptr [rbp - 0x90]
    r12 = v6294;

    // 0x1413772e9: imul r9, r12
    r9 = t170;

    // 0x1413772ed: sub rdi, r9
    rdi = t171;

    // 0x1413772fa: add r10, rdi
    r10 = t172;

    // 0x1413772fd: add rsi, rdx
    rsi = v7096;

    // 0x141377300: add rsi, r9
    rsi = t173;

    // 0x141377303: mov rdi, r14
    rdi = v7124;

    // 0x141377306: sub rdi, r9
    rdi = t174;

    // 0x141377309: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6645;

    // 0x14137730d: imul r10, rcx
    r10 = v7142;

    // 0x141377311: add rsi, r10
    rsi = t175;

    // 0x141377314: sub rdi, r10
    rdi = t176;

    // 0x141377317: imul rdi, rbx
    rdi = t177;

    // 0x14137731b: mov r14, rbx
    r14 = v6941;

    // 0x14137731e: add rdi, rsi
    rdi = t178;

    // 0x141377328: mov rsi, r8
    rsi = v6994;

    // 0x14137732b: mov r15, qword ptr [rbp - 0x118]
    r15 = v2991;

    // 0x141377352: mov r11, rdi
    r11 = v7239;

    // 0x141377355: sub r11, r15
    r11 = t179;

    // 0x141377358: lea r10, [r11 + rdx]
    r10 = v7245;

    // 0x14137735c: mov rsi, r10
    rsi = v7253;

    // 0x14137735f: imul rsi, rax
    rsi = v7255;

    // 0x141377363: sub rdi, rsi
    rdi = t180;

    // 0x141377366: imul rdi, r12
    rdi = t181;

    // 0x14137736a: sub r10, rsi
    r10 = t182;

    // 0x14137736d: sub r10, rdi
    r10 = t183;

    // 0x14137737e: add rbx, r11
    rbx = v7245;

    // 0x141377381: sub rbx, rsi
    rbx = t184;

    // 0x141377384: add rsi, r15
    rsi = t185;

    // 0x141377387: add rsi, r9
    rsi = v7311;

    // 0x14137738a: imul r10, rcx
    r10 = v7281;

    // 0x14137738e: sub rbx, r10
    rbx = t186;

    // 0x141377391: sub rbx, rdi
    rbx = t187;

    // 0x141377394: add rsi, rdi
    rsi = t188;

    // 0x141377397: add rsi, r10
    rsi = t189;

    // 0x14137739a: mov rdi, r14
    rdi = v7202;

    // 0x14137739d: imul rbx, r14
    rbx = t190;

    // 0x1413773a1: add rsi, rbx
    rsi = t191;

    // 0x1413773a4: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5662;

    // 0x1413773ab: or r11, qword ptr [rbp - 0x80]
    r11 = t192;

    // 0x1413773bd: mov r15, qword ptr [rbp - 0x120]
    r15 = v3032;

    // 0x1413773c4: imul r9, r15
    r9 = t193;

    // 0x1413773c8: mov r10, rcx
    r10 = v7176;

    // 0x1413773ce: or r10, r12
    r10 = t194;

    // 0x1413773d1: mov r8, r12
    r8 = v7126;

    // 0x1413773d4: or r11, qword ptr [rbp - 0x88]
    r11 = t195;

    // 0x1413773db: sete bl
    rbx = t196;

    // 0x1413773de: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4056;

    // 0x1413773ec: or bl, byte ptr [rbp - 1]
    rbx = t196;

    // 0x1413773fa: mov rax, qword ptr [rbp - 0xe8]
    rax = v4391;

    // 0x141377408: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x14137740f: mov r12, qword ptr [rbp - 0x10]
    r12 = v6943;

    // 0x141377416: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7204;

    // 0x141377425: mov rcx, rax
    rcx = v7457;

    // 0x141377428: setne sil
    rsi = t197;

    // 0x14137742c: and sil, r11b
    rsi = t197;

    // 0x14137742f: or sil, bl
    rsi = t198;

    // 0x141377432: and r13b, sil
    r13 = t199;

    // 0x141377435: movzx edx, r13b
    rdx = t200;

    // 0x141377439: or rdx, r10
    rdx = t201;

    // 0x14137743c: imul rdx, r15
    rdx = t202;

    // 0x14137744a: imul rsi, rdx
    rsi = t203;

    // 0x14137744e: add rsi, r9
    rsi = t204;

    // 0x14137745b: imul r9, r15
    r9 = t205;

    // 0x14137745f: imul rdx, r14
    rdx = t206;

    // 0x141377463: add rdx, r9
    rdx = t207;

    // 0x141377466: mov r12, rdi
    r12 = v7363;

    // 0x141377469: imul rdx, rdi
    rdx = t208;

    // 0x14137746d: add rdx, rsi
    rdx = t209;

    // 0x141377481: mov r9, qword ptr [rbp - 0x30]
    r9 = v2820;

    // 0x141377488: mov rax, qword ptr [rbp - 0x128]
    rax = v3058;

    // 0x14137748f: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2818;

    // 0x141377496: sub rax, r11
    rax = t210;

    // 0x141377499: sub rax, rdx
    rax = t211;

    // 0x1413774a6: add rdi, rax
    rdi = t212;

    // 0x1413774a9: mov al, byte ptr [rbp - 0x58]
    rax = t213;

    // 0x1413774ac: or al, byte ptr [rbp - 2]
    rax = t213;

    // 0x1413774b5: or rsi, r8
    rsi = v7412;

    // 0x1413774b8: imul rsi, rdi
    rsi = t214;

    // 0x1413774c9: lea r9, [rdx + rsi]
    r9 = t215;

    // 0x1413774cd: sub rdi, r9
    rdi = t216;

    // 0x1413774da: add r10, rdi
    r10 = t217;

    // 0x1413774eb: sub rdi, r9
    rdi = t218;

    // 0x1413774ee: mov r13, qword ptr [rbp - 0x18]
    r13 = v6645;

    // 0x1413774f2: imul r10, r13
    r10 = v7684;

    // 0x1413774f6: sub rdi, r10
    rdi = t219;

    // 0x141377503: add r9, rdi
    r9 = t220;

    // 0x141377509: add rdx, rsi
    rdx = t221;

    // 0x14137750c: add rdx, r10
    rdx = t222;

    // 0x141377519: add rsi, rdx
    rsi = t223;

    // 0x14137751c: imul r9, r12
    r9 = t224;

    // 0x141377524: add rsi, r9
    rsi = t225;

    // 0x14137753a: mov rax, qword ptr [rbp - 0x138]
    rax = v3071;

    // 0x141377541: mov rdi, rax
    rdi = v7807;

    // 0x14137754e: sub rdi, rax
    rdi = v7811;

    // 0x141377551: add rdi, rdx
    rdi = v7818;

    // 0x141377567: sub rsi, rdi
    rsi = v7842;

    // 0x14137756a: mov r14, qword ptr [rbp - 0x20]
    r14 = v5764;

    // 0x141377576: add rdx, rsi
    rdx = v7856;

    // 0x141377579: add rsi, rdi
    rsi = v7836;

    // 0x14137757c: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3538;

    // 0x141377583: sub rbx, rsi
    rbx = v7878;

    // 0x141377586: sub rbx, rax
    rbx = v7880;

    // 0x141377593: mov r9, r11
    r9 = v7606;

    // 0x14137759a: sub r9, rsi
    r9 = v7898;

    // 0x14137759d: sub r9, rax
    r9 = v7904;

    // 0x1413775a7: mov r15, qword ptr [rbp - 0x40]
    r15 = v6080;

    // 0x1413775ab: imul rbx, r15
    rbx = v7888;

    // 0x1413775bd: sub r10, rsi
    r10 = v7936;

    // 0x1413775c3: imul r10, r8
    r10 = t226;

    // 0x1413775ca: sub r9, r10
    r9 = t227;

    // 0x1413775d7: add r11, r9
    r11 = t228;

    // 0x1413775da: sub rdi, rsi
    rdi = v7900;

    // 0x1413775dd: sub rdi, rax
    rdi = v7986;

    // 0x1413775e0: add rdx, rbx
    rdx = v7930;

    // 0x1413775e6: add rdx, r10
    rdx = t229;

    // 0x1413775e9: sub rdi, r10
    rdi = t230;

    // 0x1413775ec: imul r11, r13
    r11 = v7978;

    // 0x1413775f0: add rdx, r11
    rdx = t231;

    // 0x1413775f3: sub rdi, r11
    rdi = t232;

    // 0x141377600: add rsi, rdi
    rsi = t233;

    // 0x141377603: imul rsi, r12
    rsi = t234;

    // 0x141377607: add rsi, rdx
    rsi = t235;

    // 0x141377611: mov r13, qword ptr [rbp - 0x140]
    r13 = v3097;

    // 0x141377618: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3112;

    // 0x14137761f: sub r13, r12
    r13 = v8087;

    // 0x141377622: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6996;

    // 0x141377638: add r12, rcx
    r12 = v8101;

    // 0x14137763b: sub rsi, r12
    rsi = v8107;

    // 0x14137764b: imul rdx, r15
    rdx = v8132;

    // 0x14137764f: add rcx, rdx
    rcx = v8140;

    // 0x141377652: sub r13, rcx
    r13 = t236;

    // 0x14137765f: add rcx, qword ptr [rbp - 0x48]
    rcx = t237;

    // 0x141377671: add rcx, rdi
    rcx = v8162;

    // 0x141377674: add rdi, qword ptr [rbp - 0x68]
    rdi = v6823;

    // 0x141377678: imul rcx, r8
    rcx = t238;

    // 0x14137767c: sub rdi, rcx
    rdi = t239;

    // 0x141377689: add rsi, rdi
    rsi = t240;

    // 0x1413776a5: add rdi, r10
    rdi = v8220;

    // 0x1413776a8: imul rdi, qword ptr [rbp - 0x60]
    rdi = v8222;

    // 0x1413776c1: sub r10, r9
    r10 = v8234;

    // 0x1413776d1: imul rbx, r15
    rbx = v8266;

    // 0x1413776d5: imul r13, r8
    r13 = t241;

    // 0x1413776e9: imul r14, r8
    r14 = t242;

    // 0x1413776ed: sub r10, r14
    r10 = t243;

    // 0x1413776fa: add r11, r10
    r11 = t244;

    // 0x1413776fd: mov rax, qword ptr [rbp - 0x18]
    rax = v6645;

    // 0x141377701: imul r11, rax
    r11 = v8314;

    // 0x141377705: sub r10, r11
    r10 = t245;

    // 0x141377712: add r15, r10
    r15 = t246;

    // 0x141377715: mov r8, qword ptr [rbp - 0x70]
    r8 = v7568;

    // 0x141377719: imul rsi, r8
    rsi = t247;

    // 0x14137771d: imul r15, r8
    r15 = t248;

    // 0x141377721: or r8, rax
    r8 = t249;

    // 0x141377732: mov rax, r12
    rax = v8114;

    // 0x141377735: sub r10, r12
    r10 = v8365;

    // 0x14137773b: sub r10, r13
    r10 = t250;

    // 0x141377748: add r12, r10
    r12 = t251;

    // 0x14137774b: imul r12, r8
    r12 = t252;

    // 0x14137774f: add rdx, rax
    rdx = v8140;

    // 0x141377752: add rdx, r13
    rdx = t253;

    // 0x141377755: add rdx, r12
    rdx = t254;

    // 0x141377758: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x141377776: add rdx, qword ptr [rbp - 0xc8]
    rdx = v2792;

    // 0x14137777d: add rdx, rcx
    rdx = t255;

    // 0x14137778a: add rcx, rdx
    rcx = t256;

    // 0x14137778d: add rcx, rsi
    rcx = t257;

    // 0x1413777a7: add rcx, qword ptr [rbp - 0xc0]
    rcx = v3045;

    // 0x1413777b1: add rcx, r9
    rcx = v8514;

    // 0x1413777b7: add rcx, r14
    rcx = t258;

    // 0x1413777ba: add rcx, r11
    rcx = t259;

    // 0x1413777bd: add rcx, r15
    rcx = t260;

    // 0x1413777ca: add rdx, rcx
    rdx = t261;

    // 0x1413777cd: add rdx, qword ptr [rbp - 0x10]
    rdx = t262;

    // 0x1413777d8: pop rbp
    rbp = v2057;

    // 0x140423ad8: mov rsp, r12
    rsp = v8436;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7472;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7369;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7574;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7779;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8068;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8428;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14021171a: mov rsi, rcx
    rsi = v8606;

    // 0x140211727: mov r15, r8
    r15 = v8612;

    // 0x14021172a: imul r15, rax
    r15 = t263;

    // 0x14021172e: mov r10, r15
    r10 = v8794;

    // 0x140211731: shr r10, 0x20
    r10 = t264;

    // 0x140211735: mov rcx, r15
    rcx = v8794;

    // 0x140211738: shr rcx, 0x3c
    rcx = t265;

    // 0x14021173c: shr r10, cl
    r10 = t266;

    // 0x14021192d: pop rbx
    rbx = v8656;

    // 0x14021192e: pop rbp
    rbp = v8648;

    // 0x14021192f: pop rdi
    rdi = v8658;

    // 0x140211930: pop rsi
    rsi = v8626;

    // 0x140211931: pop r12
    r12 = v8616;

    // 0x140211933: pop r13
    r13 = v8640;

    // 0x140211935: pop r14
    r14 = v8618;

    // 0x140211937: pop r15
    r15 = v8642;

    // 0x14038d0ae: pop rax
    rax = v8839;

    // 0x14038d0c9: pop rax
    rax = v9096;

    // 0x14038d18b: pop rbx
    rbx = v8849;

    // 0x14038d18c: pop rax
    rax = v9143;

    // 0x142b6c5af: mov rax, qword ptr [r12]
    rax = v9492;

    // 0x140dd2331: mov rbp, rsp
    rbp = v9585;

    // 0x140dd2334: sub rsp, 0x260
    rsp = 0x7fff001febd0;

    // 0x140dd233b: mov r13, qword ptr [r12 + 0xa8]
    r13 = v9130;

    // 0x140dd2343: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9221;

    // 0x140dd2352: mov rdi, qword ptr [r12 + 0x198]
    rdi = v9546;

    // 0x140dd237f: mov r10, rax
    r10 = v9646;

    // 0x140dd2382: xor r10, r8
    r10 = v9648;

    // 0x140dd2389: mov rdx, r10
    rdx = v9659;

    // 0x140dd239a: mov r9, r10
    r9 = v9659;

    // 0x140dd23bb: mov r10, rax
    r10 = v9646;

    // 0x140dd23be: xor r10, r8
    r10 = v9728;

    // 0x140dd23c5: mov rdx, r10
    rdx = v9739;

    // 0x140dd23cc: mov r15, r10
    r15 = v9739;

    // 0x140dd2415: mov r15, rax
    r15 = v9646;

    // 0x140dd241c: xor r15, r8
    r15 = v9830;

    // 0x140dd2423: mov rdx, r15
    rdx = v9852;

    // 0x140dd2431: mov r12, r15
    r12 = v9852;

    // 0x140dd246f: xor rax, rdi
    rax = v9945;

    // 0x140dd2476: mov rdx, rax
    rdx = v9954;

    // 0x140dd247d: mov r12, rax
    r12 = v9954;

    // 0x140dd24bc: imul rdx, rcx
    rdx = v10042;

    // 0x140dd24c0: mov rsi, rcx
    rsi = v10035;

    // 0x140dd24cd: mov r12, qword ptr [rbp - 0x68]
    r12 = v9622;

    // 0x140dd2505: add r14, r10
    r14 = v10119;

    // 0x140dd2508: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9488;

    // 0x140dd251a: mov rdx, qword ptr [r9]
    rdx = v9525;

    // 0x140dd252f: mov rax, qword ptr [r9 + 0x48]
    rax = v8861;

    // 0x140dd2537: mov r10, qword ptr [r9 + 0x50]
    r10 = v8867;

    // 0x140dd253b: mov rax, qword ptr [r9 + 0x88]
    rax = v8858;

    // 0x140dd2546: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v9205;

    // 0x140dd256a: mov rax, qword ptr [r9 + 0x150]
    rax = v9218;

    // 0x140dd258e: mov rax, qword ptr [r9 + 0x170]
    rax = v8662;

    // 0x140dd25e4: imul r15, rsi
    r15 = v10348;

    // 0x140dd25f8: add r8, r14
    r8 = v10378;

    // 0x140dd2627: imul r14, rsi
    r14 = v10430;

    // 0x140dd263b: add rdx, r8
    rdx = v10460;

    // 0x140dd2648: mov rdx, qword ptr [r8 + rdx]
    rdx = v10327;

    // 0x140dd266a: imul r15, rsi
    r15 = v10503;

    // 0x140dd267e: add r8, r14
    r8 = v10533;

    // 0x140dd2699: mov rax, r12
    rax = v10052;

    // 0x140dd26b0: imul r14, rsi
    r14 = v10587;

    // 0x140dd26c4: add rdx, r8
    rdx = v10617;

    // 0x140dd26d1: movdqu xmm1, xmmword ptr [r8 + rdx]
    zmm1 = 0x0;

    // 0x140dd26f5: imul r8, rsi
    r8 = v10660;

    // 0x140dd2709: add r12, rdx
    r12 = v10690;

    // 0x140dd272a: imul r14, rsi
    r14 = v10729;

    // 0x140dd2745: mov r9, rdi
    r9 = v10083;

    // 0x140dd2748: add rdx, r8
    rdx = v10770;

    // 0x140dd2755: movdqu xmm0, xmmword ptr [r8 + r12]
    zmm0 = 0x0;

    // 0x140dd2778: mov rdi, rax
    rdi = v10568;

    // 0x140dd279c: imul r15, rsi
    r15 = v10856;

    // 0x140dd27d8: imul rbx, rsi
    rbx = v10924;

    // 0x140dd27ed: add r8, r12
    r8 = v10960;

    // 0x140dd2803: mov eax, r10d
    rax = t267;

    // 0x140dd2806: and eax, esi
    rax = t268;

    // 0x140dd2808: lea ecx, [r10 + 0x18]
    rcx = t269;

    // 0x140dd280c: and ecx, esi
    rcx = t270;

    // 0x140dd280e: mov r8, r10
    r8 = v10193;

    // 0x140dd2811: shr r8, 0x18
    r8 = t271;

    // 0x140dd2815: mov ebx, r8d
    rbx = t272;

    // 0x140dd2818: and ebx, esi
    rbx = t273;

    // 0x140dd281c: adc r8d, 0
    r8 = t274;

    // 0x140dd2820: mov eax, r8d
    rax = t274;

    // 0x140dd2823: shl r8, 0x18
    r8 = t275;

    // 0x140dd2827: or rcx, r8
    rcx = t276;

    // 0x140dd282a: and eax, esi
    rax = t277;

    // 0x140dd282c: mov r8, r10
    r8 = v10193;

    // 0x140dd282f: shr r8, 0x30
    r8 = t278;

    // 0x140dd2835: adc r8w, 0
    r8 = t279;

    // 0x140dd2847: and rcx, rax
    rcx = t280;

    // 0x140dd284a: add rdx, rcx
    rdx = t281;

    // 0x140dd284d: movzx eax, r8w
    rax = t282;

    // 0x140dd2851: shl rax, 0x30
    rax = t283;

    // 0x140dd2855: add rdx, rax
    rdx = t284;

    // 0x140dd2858: sub rdx, r15
    rdx = t285;

    // 0x140dd286d: mov r14, r11
    r14 = v11166;

    // 0x140dd2870: xor r14, rax
    r14 = v11168;

    // 0x140dd2877: mov rdx, r14
    rdx = v11179;

    // 0x140dd2883: add bl, 0x25
    rbx = 0x7d088bbe;

    // 0x140dd2886: mov rsi, r14
    rsi = v11179;

    // 0x140dd2893: xor rsi, r14
    rsi = v11179;

    // 0x140dd28a4: mov r14, r11
    r14 = v11166;

    // 0x140dd28a7: xor r14, rax
    r14 = v11240;

    // 0x140dd28ae: mov rdx, r14
    rdx = v11251;

    // 0x140dd28b5: mov r15, r14
    r15 = v11251;

    // 0x140dd28c2: xor r15, r14
    r15 = v11251;

    // 0x140dd28d0: sub r10, r8
    r10 = t286;

    // 0x140dd28e0: mov rdi, rsi
    rdi = v11236;

    // 0x140dd290e: mov r14, r11
    r14 = v11166;

    // 0x140dd2911: xor r14, rax
    r14 = v11362;

    // 0x140dd2918: mov rdx, r14
    rdx = v11373;

    // 0x140dd291f: mov r15, r14
    r15 = v11373;

    // 0x140dd292c: xor r15, r14
    r15 = v11373;

    // 0x140dd2936: mov r9, rdi
    r9 = v11322;

    // 0x140dd2959: mov rdi, rcx
    rdi = v11464;

    // 0x140dd296d: mov r14, r11
    r14 = v11166;

    // 0x140dd2970: xor r14, rax
    r14 = v11479;

    // 0x140dd2977: mov rdx, r14
    rdx = v11490;

    // 0x140dd297e: mov r15, r14
    r15 = v11490;

    // 0x140dd298b: xor r15, r14
    r15 = v11490;

    // 0x140dd29c5: add r10, r8
    r10 = v11307;

    // 0x140dd29d2: mov r9, r11
    r9 = v11166;

    // 0x140dd29d5: xor r9, rax
    r9 = v11611;

    // 0x140dd29dc: mov rdx, r9
    rdx = v11622;

    // 0x140dd29e3: mov rsi, r9
    rsi = v11622;

    // 0x140dd2a06: mov rax, r11
    rax = v11166;

    // 0x140dd2a09: xor rax, r9
    rax = v11668;

    // 0x140dd2a10: mov rdx, rax
    rdx = v11679;

    // 0x140dd2a17: mov r14, rax
    r14 = v11679;

    // 0x140dd2a32: mov r15, r11
    r15 = v11166;

    // 0x140dd2a35: xor r15, rax
    r15 = v11719;

    // 0x140dd2a3c: mov rdx, r15
    rdx = v11730;

    // 0x140dd2a43: mov r12, r15
    r12 = v11730;

    // 0x140dd2a69: mov r9, r11
    r9 = v11166;

    // 0x140dd2a6c: xor r9, rax
    r9 = v11785;

    // 0x140dd2a73: mov rdx, r9
    rdx = v11796;

    // 0x140dd2a7a: mov r15, r9
    r15 = v11796;

    // 0x140dd2ae3: mov rdx, r11
    rdx = v11166;

    // 0x140dd2ae6: xor rdx, rsi
    rdx = v11924;

    // 0x140dd2aed: mov rax, rdx
    rax = v11935;

    // 0x140dd2af4: mov r15, rdx
    r15 = v11935;

    // 0x140dd2b2b: mov r15, rax
    r15 = v12010;

    // 0x140dd2b3f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10195;

    // 0x140dd2b43: mov rsi, rdi
    rsi = v12032;

    // 0x140dd2b46: xor rsi, rax
    rsi = t287;

    // 0x140dd2b49: imul rsi, rax
    rsi = t288;

    // 0x140dd2b4d: mov rdx, rsi
    rdx = v12043;

    // 0x140dd2b50: shr rdx, 0x3c
    rdx = t289;

    // 0x140dd2b54: mov r12, rsi
    r12 = v12043;

    // 0x140dd2b5a: shr r12, cl
    r12 = t290;

    // 0x140dd2b5d: mov ecx, edx
    rcx = t291;

    // 0x140dd2b5f: shr r12, cl
    r12 = t292;

    // 0x140dd2b62: xor r12, rsi
    r12 = t293;

    // 0x140dd2b65: imul r12, rax
    r12 = t294;

    // 0x140dd2b73: mov rsi, rdi
    rsi = v12032;

    // 0x140dd2b76: xor rsi, rax
    rsi = t295;

    // 0x140dd2b79: imul rsi, rax
    rsi = t296;

    // 0x140dd2b7d: mov rdx, rsi
    rdx = v12099;

    // 0x140dd2b80: shr rdx, 0x3c
    rdx = t297;

    // 0x140dd2b84: mov r14, rsi
    r14 = v12099;

    // 0x140dd2b8a: shr r14, cl
    r14 = t298;

    // 0x140dd2b8d: mov ecx, edx
    rcx = t299;

    // 0x140dd2b8f: shr r14, cl
    r14 = t300;

    // 0x140dd2b92: xor r14, rsi
    r14 = t301;

    // 0x140dd2b95: imul r14, rax
    r14 = t302;

    // 0x140dd2b9d: xor r12, r14
    r12 = t303;

    // 0x140dd2bac: xor r15, r12
    r15 = t304;

    // 0x140dd2baf: setne al
    rax = t305;

    // 0x140dd2bc3: mov rsi, rdi
    rsi = v12032;

    // 0x140dd2bc6: xor rsi, rax
    rsi = t306;

    // 0x140dd2bc9: imul rsi, rax
    rsi = t307;

    // 0x140dd2bcd: mov rdx, rsi
    rdx = v12195;

    // 0x140dd2bd0: shr rdx, 0x3c
    rdx = t308;

    // 0x140dd2bd4: mov r12, rsi
    r12 = v12195;

    // 0x140dd2bda: shr r12, cl
    r12 = t309;

    // 0x140dd2bdd: mov ecx, edx
    rcx = t310;

    // 0x140dd2bdf: shr r12, cl
    r12 = t311;

    // 0x140dd2be2: xor r12, rsi
    r12 = t312;

    // 0x140dd2be5: imul r12, rax
    r12 = t313;

    // 0x140dd2be9: xor r12, r14
    r12 = t314;

    // 0x140dd2bf8: xor rax, r12
    rax = t315;

    // 0x140dd2bfb: setne cl
    rcx = t316;

    // 0x140dd2c08: or rax, r15
    rax = t317;

    // 0x140dd2c0b: sete r12b
    r12 = t318;

    // 0x140dd2c19: mov rsi, rdi
    rsi = v12032;

    // 0x140dd2c1c: xor rsi, rax
    rsi = t319;

    // 0x140dd2c1f: imul rsi, rax
    rsi = t320;

    // 0x140dd2c23: mov rdx, rsi
    rdx = v12303;

    // 0x140dd2c26: shr rdx, 0x3c
    rdx = t321;

    // 0x140dd2c2a: mov r15, rsi
    r15 = v12303;

    // 0x140dd2c30: shr r15, cl
    r15 = t322;

    // 0x140dd2c33: mov ecx, edx
    rcx = t323;

    // 0x140dd2c35: shr r15, cl
    r15 = t324;

    // 0x140dd2c38: xor r15, rsi
    r15 = t325;

    // 0x140dd2c3b: imul r15, rax
    r15 = t326;

    // 0x140dd2c3f: xor r15, r14
    r15 = t327;

    // 0x140dd2c54: setne dl
    rdx = t328;

    // 0x140dd2c5e: sete r8b
    r8 = t329;

    // 0x140dd2c6c: xor rdi, rax
    rdi = t330;

    // 0x140dd2c6f: imul rdi, rax
    rdi = t331;

    // 0x140dd2c73: mov rdx, rdi
    rdx = v12403;

    // 0x140dd2c76: shr rdx, 0x3c
    rdx = t332;

    // 0x140dd2c7a: mov r15, rdi
    r15 = v12403;

    // 0x140dd2c80: shr r15, cl
    r15 = t333;

    // 0x140dd2c83: mov ecx, edx
    rcx = t334;

    // 0x140dd2c85: shr r15, cl
    r15 = t335;

    // 0x140dd2c88: xor r15, rdi
    r15 = t336;

    // 0x140dd2c8b: imul r15, rax
    r15 = t337;

    // 0x140dd2c8f: xor r15, r14
    r15 = t338;

    // 0x140dd2c99: mov rax, r15
    rax = v12448;

    // 0x140dd2c9c: sub rax, r9
    rax = v12466;

    // 0x140dd2ca9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9646;

    // 0x140dd2cad: xor rcx, rsi
    rcx = v12476;

    // 0x140dd2cb4: mov rdx, rcx
    rdx = v12487;

    // 0x140dd2cbb: mov r14, rcx
    r14 = v12487;

    // 0x140dd2cbe: mov rdi, rcx
    rdi = v12487;

    // 0x140dd2cd6: add rdx, rax
    rdx = t339;

    // 0x140dd2cd9: and r8d, r12d
    r8 = t340;

    // 0x140dd2ceb: mov r15, r14
    r15 = v12562;

    // 0x140dd2cff: mov r12, qword ptr [rbp - 0x38]
    r12 = v10180;

    // 0x140dd2d03: mov r14, r12
    r14 = v12584;

    // 0x140dd2d0d: mov rax, r14
    rax = v12595;

    // 0x140dd2d14: mov rdi, r14
    rdi = v12595;

    // 0x140dd2d21: imul rdx, r8
    rdx = t341;

    // 0x140dd2d25: add rdx, r9
    rdx = v12628;

    // 0x140dd2d28: xor rdi, r14
    rdi = v12595;

    // 0x140dd2d39: mov r9, r12
    r9 = v12584;

    // 0x140dd2d3c: mov r8, r12
    r8 = v12584;

    // 0x140dd2d46: mov rax, r9
    rax = v12664;

    // 0x140dd2d4d: mov r14, r9
    r14 = v12664;

    // 0x140dd2d5a: xor r14, r9
    r14 = v12664;

    // 0x140dd2d61: mov rsi, r15
    rsi = v12569;

    // 0x140dd2d64: sub rsi, rdx
    rsi = t342;

    // 0x140dd2d71: add rsi, rax
    rsi = t343;

    // 0x140dd2d74: imul rsi, qword ptr [rbp - 0xb8]
    rsi = v12720;

    // 0x140dd2d7c: mov rax, qword ptr [rbp - 0x68]
    rax = v9622;

    // 0x140dd2d80: mov r12, qword ptr [rbp - 0x20]
    r12 = v10782;

    // 0x140dd2d8b: lea r9, [rdx + rsi]
    r9 = t344;

    // 0x140dd2da0: sub rcx, r9
    rcx = t345;

    // 0x140dd2dcc: mov r15, r8
    r15 = v12655;

    // 0x140dd2dd6: mov rax, r15
    rax = v12829;

    // 0x140dd2ddd: mov r13, r15
    r13 = v12829;

    // 0x140dd2df7: xor r13, r15
    r13 = v12829;

    // 0x140dd2e22: mov r15, r8
    r15 = v12655;

    // 0x140dd2e2c: mov rax, r15
    rax = v12921;

    // 0x140dd2e33: mov r13, r15
    r13 = v12921;

    // 0x140dd2e40: xor r13, r15
    r13 = v12921;

    // 0x140dd2e65: mov r15, rax
    r15 = v12993;

    // 0x140dd2e76: mov r10, r8
    r10 = v12655;

    // 0x140dd2e80: mov rax, r10
    rax = v13024;

    // 0x140dd2e87: mov r14, r10
    r14 = v13024;

    // 0x140dd2e94: xor r14, r10
    r14 = v13024;

    // 0x140dd2ea5: mov rax, r14
    rax = v13068;

    // 0x140dd2ea8: sub rax, rdx
    rax = t346;

    // 0x140dd2eab: sub rax, rsi
    rax = t347;

    // 0x140dd2eae: mov r8, qword ptr [rbp - 0x30]
    r8 = v12777;

    // 0x140dd2eb2: sub rax, r8
    rax = v13096;

    // 0x140dd2ebf: add r10, rax
    r10 = t348;

    // 0x140dd2ecc: xor r11, rdi
    r11 = v13124;

    // 0x140dd2ed3: mov rax, r11
    rax = v13133;

    // 0x140dd2eda: mov r9, r11
    r9 = v13133;

    // 0x140dd2ee7: xor r9, r11
    r9 = v13133;

    // 0x140dd2efc: mov rax, r9
    rax = v13177;

    // 0x140dd2eff: sub rax, rdx
    rax = t349;

    // 0x140dd2f02: sub rax, rsi
    rax = t350;

    // 0x140dd2f10: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11581;

    // 0x140dd2f1b: sub rax, r8
    rax = v13205;

    // 0x140dd2f1e: sub rax, r10
    rax = v13248;

    // 0x140dd2f2b: add rdx, rax
    rdx = t351;

    // 0x140dd2f39: sub rax, rdx
    rax = v13256;

    // 0x140dd2f46: add rcx, rax
    rcx = t352;

    // 0x140dd2f50: pshufd xmm3, xmm2, 0xee
    zmm3 = 0x0;

    // 0x140dd2f55: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10234;

    // 0x140dd2f59: mov rax, rsi
    rax = v13320;

    // 0x140dd2f65: mov rdx, r14
    rdx = v13331;

    // 0x140dd2f73: mov rcx, rsi
    rcx = v13320;

    // 0x140dd2f76: mov r13, rsi
    r13 = v13320;

    // 0x140dd2f7d: mov rsi, r14
    rsi = v13331;

    // 0x140dd2f84: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9622;

    // 0x140dd305d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10221;

    // 0x140dd3087: mov r10, rdx
    r10 = v13750;

    // 0x140dd30db: or rdi, rdx
    rdi = v13944;

    // 0x140dd3124: or rdi, rax
    rdi = v14049;

    // 0x140dd3150: or rdi, rcx
    rdi = v14108;

    // 0x140dd318b: or rdi, rax
    rdi = v14199;

    // 0x140dd318e: mov rcx, r10
    rcx = v13812;

    // 0x140dd319a: mov rsi, r8
    rsi = v13754;

    // 0x140dd31aa: mov r10, rsi
    r10 = v14248;

    // 0x140dd31be: or rdi, rdx
    rdi = v14260;

    // 0x140dd31c1: mov r12, r14
    r12 = v13331;

    // 0x140dd31d6: mov rdx, r14
    rdx = v13331;

    // 0x140dd31e1: mov rdx, r8
    rdx = v13754;

    // 0x140dd320b: or rdi, rax
    rdi = v14382;

    // 0x140dd320e: mov rdx, r13
    rdx = v13367;

    // 0x140dd3215: mov rax, r14
    rax = v13331;

    // 0x140dd3223: mov rdx, rsi
    rdx = v14433;

    // 0x140dd3226: mov r10, rsi
    r10 = v14433;

    // 0x140dd323a: or rdi, rdx
    rdi = v14439;

    // 0x140dd3244: mov rdx, r13
    rdx = v13367;

    // 0x140dd324b: mov r13, r14
    r13 = v13331;

    // 0x140dd3284: or rdi, rax
    rdi = v14565;

    // 0x140dd3291: mov r10, rdi
    r10 = v14581;

    // 0x140dd3294: xor r10, r13
    r10 = v14588;

    // 0x140dd329b: mov rax, r10
    rax = v14599;

    // 0x140dd32a2: mov rdx, r10
    rdx = v14599;

    // 0x140dd32af: xor rdx, r10
    rdx = v14599;

    // 0x140dd32c0: mov rsi, rdi
    rsi = v14581;

    // 0x140dd32c3: xor rsi, r10
    rsi = v14643;

    // 0x140dd32ca: mov rax, rsi
    rax = v14654;

    // 0x140dd32d1: mov r13, rsi
    r13 = v14654;

    // 0x140dd32de: xor r13, rsi
    r13 = v14654;

    // 0x140dd3303: mov r10, rdi
    r10 = v14581;

    // 0x140dd3306: xor r10, rsi
    r10 = v14719;

    // 0x140dd330d: mov rax, r10
    rax = v14730;

    // 0x140dd3314: mov r13, r10
    r13 = v14730;

    // 0x140dd3321: xor r13, r10
    r13 = v14730;

    // 0x140dd3346: xor rdi, rsi
    rdi = v14795;

    // 0x140dd334d: mov rax, rdi
    rax = v14804;

    // 0x140dd3354: mov r10, rdi
    r10 = v14804;

    // 0x140dd3361: xor r10, rdi
    r10 = v14804;

    // 0x140dd337c: mov r13, qword ptr [rbp - 0x18]
    r13 = v10221;

    // 0x140dd3380: mov rcx, r13
    rcx = v14869;

    // 0x140dd338e: mov rax, r8
    rax = v13754;

    // 0x140dd339e: mov rsi, r8
    rsi = v13754;

    // 0x140dd33b2: mov r10, qword ptr [rbp - 0x28]
    r10 = v10234;

    // 0x140dd33b6: mov rdx, r10
    rdx = v14967;

    // 0x140dd33c2: mov rdi, r14
    rdi = v13331;

    // 0x140dd33f0: mov rcx, r14
    rcx = v13331;

    // 0x140dd3414: mov rcx, r10
    rcx = v14967;

    // 0x140dd349e: mov rcx, r14
    rcx = v13331;

    // 0x140dd34a5: mov rdi, r8
    rdi = v13754;

    // 0x140dd34d6: mov rax, rsi
    rax = v15432;

    // 0x140dd34dd: or rdx, rax
    rdx = v15436;

    // 0x140dd351e: or rdx, rax
    rdx = v15546;

    // 0x140dd3545: or rdx, rsi
    rdx = v15585;

    // 0x140dd3579: or rdx, rax
    rdx = v15676;

    // 0x140dd357c: mov r11, qword ptr [rbp - 0x18]
    r11 = v10221;

    // 0x140dd3580: mov rcx, r11
    rcx = v15690;

    // 0x140dd3587: mov rax, r8
    rax = v13754;

    // 0x140dd3593: mov rcx, rdi
    rcx = v15718;

    // 0x140dd35a7: or rdx, rcx
    rdx = v15722;

    // 0x140dd35ae: mov rcx, r11
    rcx = v15690;

    // 0x140dd35b5: mov rsi, r8
    rsi = v13754;

    // 0x140dd35ee: or rdx, rax
    rdx = v15850;

    // 0x140dd35f1: mov rsi, r11
    rsi = v15690;

    // 0x140dd35f8: mov rax, r8
    rax = v13754;

    // 0x140dd3608: mov rsi, r9
    rsi = v15892;

    // 0x140dd361c: or rdx, rsi
    rdx = v15896;

    // 0x140dd361f: mov rsi, r11
    rsi = v15690;

    // 0x140dd366d: or rdx, rax
    rdx = v16033;

    // 0x140dd367a: mov r8, rdx
    r8 = v16040;

    // 0x140dd367d: xor r8, rdi
    r8 = v16047;

    // 0x140dd3684: mov rax, r8
    rax = v16058;

    // 0x140dd368b: mov rsi, r8
    rsi = v16058;

    // 0x140dd3698: xor rsi, r8
    rsi = v16058;

    // 0x140dd36a5: mov r11, rdx
    r11 = v16040;

    // 0x140dd36a8: xor r11, r9
    r11 = v16098;

    // 0x140dd36af: mov rax, r11
    rax = v16109;

    // 0x140dd36b6: mov r8, r11
    r8 = v16109;

    // 0x140dd36c7: xor r8, r11
    r8 = v16109;

    // 0x140dd36db: mov r9, rdx
    r9 = v16040;

    // 0x140dd36de: xor r9, rdi
    r9 = v16164;

    // 0x140dd36e5: mov rax, r9
    rax = v16175;

    // 0x140dd36ec: mov r11, r9
    r11 = v16175;

    // 0x140dd3706: xor r11, r9
    r11 = v16175;

    // 0x140dd3727: xor rdx, r8
    rdx = v16244;

    // 0x140dd372e: mov rax, rdx
    rax = v16253;

    // 0x140dd3735: mov r9, rdx
    r9 = v16253;

    // 0x140dd3745: xor r9, rdx
    r9 = v16253;

    // 0x140dd3762: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12754;

    // 0x140dd3769: add rcx, qword ptr [rbp - 0x100]
    rcx = t353;

    // 0x140dd3770: add rcx, qword ptr [rbp - 0x30]
    rcx = v16331;

    // 0x140dd3774: add rcx, qword ptr [rbp - 0x110]
    rcx = v16339;

    // 0x140dd377b: add rcx, qword ptr [rbp - 0x108]
    rcx = v16347;

    // 0x140dd3782: mov rdx, rcx
    rdx = v16355;

    // 0x140dd378f: add rcx, rdx
    rcx = t354;

    // 0x140dd3795: mov dl, byte ptr [rbp - 1]
    rdx = t355;

    // 0x140dd3798: or dl, byte ptr [rbp - 3]
    rdx = t355;

    // 0x140dd379b: or dl, al
    rdx = t355;

    // 0x140dd37a0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v13230;

    // 0x140dd37a8: mov rsi, qword ptr [rbp - 0x118]
    rsi = v13299;

    // 0x140dd37b3: mov r9, rdx
    r9 = v16404;

    // 0x140dd37b6: add rcx, rsi
    rcx = v16367;

    // 0x140dd37c6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11464;

    // 0x140dd37d5: mov rdx, rcx
    rdx = v16456;

    // 0x140dd37eb: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v9817;

    // 0x140dd37fd: mov rcx, r11
    rcx = v16489;

    // 0x140dd3800: mov r13, qword ptr [rbp - 0x58]
    r13 = v12736;

    // 0x140dd3804: or rcx, r13
    rcx = v16516;

    // 0x140dd380b: mov r10, qword ptr [rbp - 0x160]
    r10 = v12171;

    // 0x140dd3812: mov rax, r10
    rax = v16538;

    // 0x140dd3815: mov r15, qword ptr [rbp - 0x140]
    r15 = v12379;

    // 0x140dd381c: or rax, r15
    rax = t356;

    // 0x140dd381f: mov r14, qword ptr [rbp - 0x158]
    r14 = v12263;

    // 0x140dd3826: or rax, r14
    rax = t357;

    // 0x140dd3829: mov r8, qword ptr [rbp - 0x48]
    r8 = v12993;

    // 0x140dd382d: or rax, r8
    rax = v16553;

    // 0x140dd3830: or rax, rcx
    rax = t358;

    // 0x140dd3833: or rax, rdx
    rax = v16569;

    // 0x140dd3840: imul rsi, rax
    rsi = t359;

    // 0x140dd384e: mul rcx
    rax = t360;
    rdx = t361;

    // 0x140dd3851: mov rcx, rax
    rcx = v16591;

    // 0x140dd3854: add rdx, rsi
    rdx = t362;

    // 0x140dd3861: add rcx, rax
    rcx = t363;

    // 0x140dd386e: adc rsi, rdx
    rsi = t364;

    // 0x140dd3871: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v10167;

    // 0x140dd387c: mov rax, rcx
    rax = v16608;

    // 0x140dd3886: mov rax, qword ptr [rbp - 0x98]
    rax = v10141;

    // 0x140dd3891: add rdx, rax
    rdx = v16652;

    // 0x140dd3894: add rdx, rsi
    rdx = v16628;

    // 0x140dd389e: mov rax, r14
    rax = v16551;

    // 0x140dd38a1: or al, r10b
    rax = t365;

    // 0x140dd38a4: movzx ecx, al
    rcx = t366;

    // 0x140dd38a7: mov rax, r13
    rax = v16518;

    // 0x140dd38aa: or rax, r15
    rax = v16542;

    // 0x140dd38ad: or rax, rcx
    rax = t367;

    // 0x140dd38b0: or rax, r8
    rax = v16705;

    // 0x140dd38b3: mov r14, r8
    r14 = v16560;

    // 0x140dd38b6: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v10048;

    // 0x140dd38bd: or rax, rsi
    rax = t368;

    // 0x140dd38c0: or rax, rdi
    rax = v16723;

    // 0x140dd38c3: mov r10, rdi
    r10 = v16400;

    // 0x140dd38d0: imul rdx, rax
    rdx = t369;

    // 0x140dd38de: add rdi, rdx
    rdi = t370;

    // 0x140dd38e1: imul rdi, qword ptr [rbp - 0x38]
    rdi = t371;

    // 0x140dd38ec: mov rdi, qword ptr [rbp - 0x180]
    rdi = v11988;

    // 0x140dd38fd: or cl, r15b
    rcx = t372;

    // 0x140dd3900: movzx ecx, cl
    rcx = t373;

    // 0x140dd3903: and edx, ecx
    rdx = t374;

    // 0x140dd3905: or edx, esi
    rdx = t375;

    // 0x140dd3907: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10195;

    // 0x140dd390b: imul rdx, rdi
    rdx = t376;

    // 0x140dd3919: imul rcx, rdx
    rcx = t377;

    // 0x140dd3927: imul rsi, rdx
    rsi = t378;

    // 0x140dd392b: add rcx, rdi
    rcx = t379;

    // 0x140dd3938: imul r8, rdi
    r8 = t380;

    // 0x140dd3946: imul rdx, rdi
    rdx = t381;

    // 0x140dd394a: add r8, rsi
    r8 = t382;

    // 0x140dd394d: mov rdi, r8
    rdi = v16853;

    // 0x140dd3954: sub rsi, rdi
    rsi = v16829;

    // 0x140dd3957: add rdx, rsi
    rdx = t383;

    // 0x140dd395e: add rdi, rsi
    rdi = v16883;

    // 0x140dd3961: sub rdx, rsi
    rdx = v16875;

    // 0x140dd3964: add rcx, rdi
    rcx = v16833;

    // 0x140dd3967: sub r8, rdi
    r8 = v16853;

    // 0x140dd396e: add rcx, rdx
    rcx = v16903;

    // 0x140dd3971: sub r8, rdx
    r8 = v16911;

    // 0x140dd397f: add r8, rcx
    r8 = v16923;

    // 0x140dd3986: mov rcx, r13
    rcx = v16518;

    // 0x140dd3989: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9609;

    // 0x140dd39b0: add rdx, rsi
    rdx = v16989;

    // 0x140dd39b3: mov rdi, r10
    rdi = v16737;

    // 0x140dd39b6: or rdi, r14
    rdi = v16719;

    // 0x140dd39cb: add rcx, r8
    rcx = v16975;

    // 0x140dd39d2: add r8, rsi
    r8 = v16989;

    // 0x140dd39d5: add rcx, rdi
    rcx = v17010;

    // 0x140dd39d8: sub r8, rdi
    r8 = v17032;

    // 0x140dd39df: add r8, rcx
    r8 = v17040;

    // 0x140dd39f3: imul rcx, rax
    rcx = t384;

    // 0x140dd3a01: add rax, rcx
    rax = t385;

    // 0x140dd3a04: imul rax, qword ptr [rbp - 0x70]
    rax = t386;

    // 0x140dd3a0d: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x140dd3a1a: mov r9, r10
    r9 = v17112;

    // 0x140dd3a25: sbb r8, r15
    r8 = v17114;

    // 0x140dd3a32: mov r14, qword ptr [rbp - 0x78]
    r14 = v10273;

    // 0x140dd3a44: mov rax, r14
    rax = v17143;

    // 0x140dd3a4a: add rdx, rdi
    rdx = v17145;

    // 0x140dd3a4d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10260;

    // 0x140dd3a58: add rcx, rdx
    rcx = v17158;

    // 0x140dd3a5b: sub rax, r10
    rax = v17153;

    // 0x140dd3a5e: sbb rcx, r15
    rcx = v17172;

    // 0x140dd3a61: mov rdx, qword ptr [rbp - 0x50]
    rdx = v12533;

    // 0x140dd3a6d: add r10, rax
    r10 = v17202;

    // 0x140dd3a73: sub r9, rax
    r9 = v17123;

    // 0x140dd3a76: sbb r8, rcx
    r8 = v17133;

    // 0x140dd3a79: mov rdi, r9
    rdi = v17222;

    // 0x140dd3a7c: add rdi, r14
    rdi = v17143;

    // 0x140dd3a7f: mov rcx, r8
    rcx = v17230;

    // 0x140dd3a8d: add r10, rdi
    r10 = v17262;

    // 0x140dd3a90: mov r12, r10
    r12 = v17266;

    // 0x140dd3aa0: mov r10, r14
    r10 = v17143;

    // 0x140dd3ab1: mov rax, r14
    rax = v17143;

    // 0x140dd3ab7: add rdx, r10
    rdx = v17288;

    // 0x140dd3abe: add rsi, rdx
    rsi = v17301;

    // 0x140dd3ac1: sub r9, rdi
    r9 = v17222;

    // 0x140dd3ac4: sbb r8, rcx
    r8 = v17230;

    // 0x140dd3ac7: add rax, r9
    rax = v17321;

    // 0x140dd3ad5: add r12, rax
    r12 = v17357;

    // 0x140dd3ae6: sub r9, rax
    r9 = v17321;

    // 0x140dd3ae9: sbb r8, rsi
    r8 = v17329;

    // 0x140dd3b08: mov r11, rdx
    r11 = v17432;

    // 0x140dd3b0b: xor r11, r10
    r11 = v17434;

    // 0x140dd3b12: mov rax, r11
    rax = v17445;

    // 0x140dd3b19: mov rdi, r11
    rdi = v17445;

    // 0x140dd3b26: xor rdi, r11
    rdi = v17445;

    // 0x140dd3b37: mov r11, rdx
    r11 = v17432;

    // 0x140dd3b3a: xor r11, r10
    r11 = v17489;

    // 0x140dd3b41: mov rax, r11
    rax = v17500;

    // 0x140dd3b48: mov r14, r11
    r14 = v17500;

    // 0x140dd3b55: xor r14, r11
    r14 = v17500;

    // 0x140dd3b76: mov r14, rdx
    r14 = v17432;

    // 0x140dd3b79: xor r14, r10
    r14 = v17560;

    // 0x140dd3b80: mov rax, r14
    rax = v17571;

    // 0x140dd3b87: mov r15, r14
    r15 = v17571;

    // 0x140dd3b94: xor r15, r14
    r15 = v17571;

    // 0x140dd3bb8: xor rdx, r11
    rdx = v17638;

    // 0x140dd3bbf: mov rax, rdx
    rax = v17647;

    // 0x140dd3bc6: mov r14, rdx
    r14 = v17647;

    // 0x140dd3bd3: xor r14, rdx
    r14 = v17647;

    // 0x140dd3bf0: mov rax, qword ptr [rbp - 0x120]
    rax = v14186;

    // 0x140dd3c0d: mov r14, rdi
    r14 = v17733;

    // 0x140dd3c10: xor r14, r10
    r14 = v17735;

    // 0x140dd3c17: mov rax, r14
    rax = v17746;

    // 0x140dd3c1e: mov r11, r14
    r11 = v17746;

    // 0x140dd3c2b: xor r11, r14
    r11 = v17746;

    // 0x140dd3c3c: mov r15, rdi
    r15 = v17733;

    // 0x140dd3c3f: xor r15, r14
    r15 = v17790;

    // 0x140dd3c46: mov rax, r15
    rax = v17801;

    // 0x140dd3c4d: mov r10, r15
    r10 = v17801;

    // 0x140dd3c5a: xor r10, r15
    r10 = v17801;

    // 0x140dd3c7b: mov r15, rdi
    r15 = v17733;

    // 0x140dd3c7e: xor r15, r11
    r15 = v17861;

    // 0x140dd3c85: mov rax, r15
    rax = v17872;

    // 0x140dd3c8c: mov r12, r15
    r12 = v17872;

    // 0x140dd3c99: xor r12, r15
    r12 = v17872;

    // 0x140dd3cbd: xor rdi, r14
    rdi = v17939;

    // 0x140dd3cc4: mov rax, rdi
    rax = v17948;

    // 0x140dd3ccb: mov r15, rdi
    r15 = v17948;

    // 0x140dd3cd8: xor r15, rdi
    r15 = v17948;

    // 0x140dd3cfb: mov rax, qword ptr [rbp - 0x148]
    rax = v14036;

    // 0x140dd3d1c: mov r13, rdi
    r13 = v18056;

    // 0x140dd3d1f: xor r13, r14
    r13 = v18058;

    // 0x140dd3d26: mov rax, r13
    rax = v18069;

    // 0x140dd3d2d: mov r11, r13
    r11 = v18069;

    // 0x140dd3d4b: mov r15, rdi
    r15 = v18056;

    // 0x140dd3d4e: xor r15, rdx
    r15 = v18112;

    // 0x140dd3d55: mov rax, r15
    rax = v18123;

    // 0x140dd3d5c: mov r12, r15
    r12 = v18123;

    // 0x140dd3d69: xor r11, r13
    r11 = v18069;

    // 0x140dd3d70: xor r12, r15
    r12 = v18123;

    // 0x140dd3d84: mov r13, rdi
    r13 = v18056;

    // 0x140dd3d87: xor r13, r15
    r13 = v18185;

    // 0x140dd3d8e: mov rax, r13
    rax = v18196;

    // 0x140dd3d95: mov rdx, r13
    rdx = v18196;

    // 0x140dd3daf: xor rdx, r13
    rdx = v18196;

    // 0x140dd3dc3: xor rdi, r15
    rdi = v18256;

    // 0x140dd3dca: mov rax, rdi
    rax = v18265;

    // 0x140dd3dd1: mov r12, rdi
    r12 = v18265;

    // 0x140dd3dee: xor r12, rdi
    r12 = v18265;

    // 0x140dd3e37: mov r14, rdx
    r14 = v18398;

    // 0x140dd3e3a: xor r14, r11
    r14 = v18400;

    // 0x140dd3e41: mov rax, r14
    rax = v18411;

    // 0x140dd3e48: mov rdi, r14
    rdi = v18411;

    // 0x140dd3e55: xor rdi, r14
    rdi = v18411;

    // 0x140dd3e66: mov r14, rdx
    r14 = v18398;

    // 0x140dd3e69: xor r14, r11
    r14 = v18455;

    // 0x140dd3e70: mov rax, r14
    rax = v18466;

    // 0x140dd3e77: mov r15, r14
    r15 = v18466;

    // 0x140dd3e84: xor r15, r14
    r15 = v18466;

    // 0x140dd3ea5: mov r15, rdx
    r15 = v18398;

    // 0x140dd3ea8: xor r15, r14
    r15 = v18526;

    // 0x140dd3eaf: mov rax, r15
    rax = v18537;

    // 0x140dd3eb6: mov r12, r15
    r12 = v18537;

    // 0x140dd3ec3: xor r12, r15
    r12 = v18537;

    // 0x140dd3ee7: xor rdx, r11
    rdx = v18604;

    // 0x140dd3eee: mov rax, rdx
    rax = v18613;

    // 0x140dd3ef5: mov r15, rdx
    r15 = v18613;

    // 0x140dd3f02: xor r15, rdx
    r15 = v18613;

    // 0x140dd3f23: mov rax, qword ptr [rbp - 0x170]
    rax = v14369;

    // 0x140dd3f33: mov rcx, rax
    rcx = v18698;

    // 0x140dd3f4f: mov r15, rdx
    r15 = v18724;

    // 0x140dd3f52: xor r15, r14
    r15 = v18726;

    // 0x140dd3f59: mov rax, r15
    rax = v18737;

    // 0x140dd3f60: mov rdi, r15
    rdi = v18737;

    // 0x140dd3f7a: mov r13, rdx
    r13 = v18724;

    // 0x140dd3f7d: xor r13, r11
    r13 = v18778;

    // 0x140dd3f84: mov rax, r13
    rax = v18789;

    // 0x140dd3f8b: mov r12, r13
    r12 = v18789;

    // 0x140dd3f98: xor rdi, r15
    rdi = v18737;

    // 0x140dd3f9f: xor r12, r13
    r12 = v18789;

    // 0x140dd3fb3: mov r13, rdx
    r13 = v18724;

    // 0x140dd3fb6: xor r13, r15
    r13 = v18851;

    // 0x140dd3fbd: mov rax, r13
    rax = v18862;

    // 0x140dd3fc4: mov r11, r13
    r11 = v18862;

    // 0x140dd3fde: xor r11, r13
    r11 = v18862;

    // 0x140dd3ff2: xor rdx, r15
    rdx = v18922;

    // 0x140dd3ff9: mov rax, rdx
    rax = v18931;

    // 0x140dd4000: mov r12, rdx
    r12 = v18931;

    // 0x140dd401d: xor r12, rdx
    r12 = v18931;

    // 0x140dd4042: or r10, rdx
    r10 = v19031;

    // 0x140dd404f: mov rsi, qword ptr [rbp - 0x168]
    rsi = v15037;

    // 0x140dd4056: mov r11, rsi
    r11 = v19047;

    // 0x140dd4059: xor r11, rdi
    r11 = v19045;

    // 0x140dd4060: mov rax, r11
    rax = v19058;

    // 0x140dd4067: mov rdx, r11
    rdx = v19058;

    // 0x140dd4074: xor rdx, r11
    rdx = v19058;

    // 0x140dd4081: mov r15, rsi
    r15 = v19047;

    // 0x140dd4084: xor r15, r14
    r15 = v19098;

    // 0x140dd408b: mov rax, r15
    rax = v19109;

    // 0x140dd4092: mov r11, r15
    r11 = v19109;

    // 0x140dd40a3: xor r11, r15
    r11 = v19109;

    // 0x140dd40b7: mov r14, rsi
    r14 = v19047;

    // 0x140dd40ba: xor r14, rdi
    r14 = v19164;

    // 0x140dd40c1: mov rax, r14
    rax = v19175;

    // 0x140dd40c8: mov r15, r14
    r15 = v19175;

    // 0x140dd40e2: xor r15, r14
    r15 = v19175;

    // 0x140dd4103: mov rcx, rsi
    rcx = v19047;

    // 0x140dd4106: xor rcx, r11
    rcx = v19244;

    // 0x140dd410d: mov rax, rcx
    rax = v19255;

    // 0x140dd4114: mov r14, rcx
    r14 = v19255;

    // 0x140dd4117: mov rsi, rcx
    rsi = v19255;

    // 0x140dd4127: xor r14, rsi
    r14 = v19270;

    // 0x140dd4159: or r10, rcx
    r10 = v19348;

    // 0x140dd415c: mov rax, qword ptr [rbp - 0x128]
    rax = v15837;

    // 0x140dd4179: mov r14, rdx
    r14 = v19388;

    // 0x140dd417c: xor r14, rdi
    r14 = v19390;

    // 0x140dd4183: mov rax, r14
    rax = v19401;

    // 0x140dd418a: mov r11, r14
    r11 = v19401;

    // 0x140dd4197: xor r11, r14
    r11 = v19401;

    // 0x140dd41a8: mov r15, rdx
    r15 = v19388;

    // 0x140dd41ab: xor r15, r14
    r15 = v19445;

    // 0x140dd41b2: mov rax, r15
    rax = v19456;

    // 0x140dd41b9: mov rdi, r15
    rdi = v19456;

    // 0x140dd41c6: xor rdi, r15
    rdi = v19456;

    // 0x140dd41e7: mov r14, rdx
    r14 = v19388;

    // 0x140dd41ea: xor r14, r11
    r14 = v19516;

    // 0x140dd41f1: mov rax, r14
    rax = v19527;

    // 0x140dd41f8: mov r12, r14
    r12 = v19527;

    // 0x140dd4205: xor r12, r14
    r12 = v19527;

    // 0x140dd4229: xor rdx, r11
    rdx = v19594;

    // 0x140dd4230: mov rax, rdx
    rax = v19603;

    // 0x140dd4237: mov r15, rdx
    r15 = v19603;

    // 0x140dd4244: xor r15, rdx
    r15 = v19603;

    // 0x140dd4265: mov rax, qword ptr [rbp - 0x138]
    rax = v16020;

    // 0x140dd4289: mov r15, rdx
    r15 = v19711;

    // 0x140dd428c: xor r15, r14
    r15 = v19713;

    // 0x140dd4293: mov rax, r15
    rax = v19724;

    // 0x140dd429a: mov rdi, r15
    rdi = v19724;

    // 0x140dd42b4: or r10, r11
    r10 = v19704;

    // 0x140dd42b7: xor rdi, r15
    rdi = v19724;

    // 0x140dd42c8: mov r14, rdx
    r14 = v19711;

    // 0x140dd42cb: xor r14, r11
    r14 = v19784;

    // 0x140dd42d2: mov rax, r14
    rax = v19795;

    // 0x140dd42d9: mov r15, r14
    r15 = v19795;

    // 0x140dd42e6: xor r15, r14
    r15 = v19795;

    // 0x140dd4307: mov r15, rdx
    r15 = v19711;

    // 0x140dd430a: xor r15, r11
    r15 = v19855;

    // 0x140dd4311: mov rax, r15
    rax = v19866;

    // 0x140dd4318: mov r12, r15
    r12 = v19866;

    // 0x140dd4325: xor r12, r15
    r12 = v19866;

    // 0x140dd4349: xor rdx, r14
    rdx = v19933;

    // 0x140dd4350: mov rax, rdx
    rax = v19942;

    // 0x140dd4357: mov r15, rdx
    r15 = v19942;

    // 0x140dd4364: xor r15, rdx
    r15 = v19942;

    // 0x140dd43b5: mov r15, rdx
    r15 = v20061;

    // 0x140dd43b8: xor r15, r14
    r15 = v20063;

    // 0x140dd43bf: mov rax, r15
    rax = v20074;

    // 0x140dd43c6: mov r11, r15
    r11 = v20074;

    // 0x140dd43d3: or r10, rdi
    r10 = v20045;

    // 0x140dd43e0: mov r13, rdx
    r13 = v20061;

    // 0x140dd43e3: xor r13, r12
    r13 = v20114;

    // 0x140dd43ea: mov rax, r13
    rax = v20125;

    // 0x140dd43f1: mov rdi, r13
    rdi = v20125;

    // 0x140dd43fe: xor r11, r15
    r11 = v20074;

    // 0x140dd4405: xor rdi, r13
    rdi = v20125;

    // 0x140dd4419: mov r13, rdx
    r13 = v20061;

    // 0x140dd441c: xor r13, r12
    r13 = v20187;

    // 0x140dd4423: mov rax, r13
    rax = v20198;

    // 0x140dd442a: mov r14, r13
    r14 = v20198;

    // 0x140dd4444: xor r14, r13
    r14 = v20198;

    // 0x140dd4458: xor rdx, r11
    rdx = v20258;

    // 0x140dd445f: mov rax, rdx
    rax = v20267;

    // 0x140dd4466: mov r12, rdx
    r12 = v20267;

    // 0x140dd4483: xor r12, rdx
    r12 = v20267;

    // 0x140dd44be: mov r12, rdi
    r12 = v20376;

    // 0x140dd44c1: xor r12, rsi
    r12 = v20378;

    // 0x140dd44c8: mov rax, r12
    rax = v20389;

    // 0x140dd44cf: mov r14, r12
    r14 = v20389;

    // 0x140dd44e6: mov rax, rdi
    rax = v20376;

    // 0x140dd44e9: xor rax, r13
    rax = v20422;

    // 0x140dd44f0: mov r15, rax
    r15 = v20433;

    // 0x140dd44f7: mov r11, rax
    r11 = v20433;

    // 0x140dd4505: xor r14, r12
    r14 = v20389;

    // 0x140dd450c: xor r11, rax
    r11 = v20433;

    // 0x140dd4520: mov r13, rdi
    r13 = v20376;

    // 0x140dd4523: xor r13, rsi
    r13 = v20495;

    // 0x140dd452a: mov rax, r13
    rax = v20506;

    // 0x140dd4531: mov r15, r13
    r15 = v20506;

    // 0x140dd454b: xor r15, r13
    r15 = v20506;

    // 0x140dd455f: xor rdi, rsi
    rdi = v20566;

    // 0x140dd4566: mov rax, rdi
    rax = v20575;

    // 0x140dd456d: mov r14, rdi
    r14 = v20575;

    // 0x140dd458a: xor r14, rdi
    r14 = v20575;

    // 0x140dd45ad: mov rax, qword ptr [rbp - 0x190]
    rax = v15533;

    // 0x140dd45d4: mov r12, rdx
    r12 = v20709;

    // 0x140dd45d7: xor r12, r15
    r12 = v20711;

    // 0x140dd45de: mov rax, r12
    rax = v20722;

    // 0x140dd45e5: mov r14, r12
    r14 = v20722;

    // 0x140dd45ff: mov r13, rdx
    r13 = v20709;

    // 0x140dd4602: xor r13, rsi
    r13 = v20762;

    // 0x140dd4609: mov rax, r13
    rax = v20773;

    // 0x140dd4610: mov r11, r13
    r11 = v20773;

    // 0x140dd461d: xor r14, r12
    r14 = v20722;

    // 0x140dd4624: xor r11, r13
    r11 = v20773;

    // 0x140dd4638: mov r13, rdx
    r13 = v20709;

    // 0x140dd463b: xor r13, rsi
    r13 = v20835;

    // 0x140dd4642: mov rax, r13
    rax = v20846;

    // 0x140dd4649: mov r15, r13
    r15 = v20846;

    // 0x140dd4663: xor r15, r13
    r15 = v20846;

    // 0x140dd4677: xor rdx, rsi
    rdx = v20906;

    // 0x140dd467e: mov rax, rdx
    rax = v20915;

    // 0x140dd4685: mov r14, rdx
    r14 = v20915;

    // 0x140dd46a2: xor r14, rdx
    r14 = v20915;

    // 0x140dd46cf: mov rax, qword ptr [rbp - 0x1a0]
    rax = v15663;

    // 0x140dd46e9: mov rsi, rdx
    rsi = v21055;

    // 0x140dd46ec: xor rsi, r14
    rsi = v21057;

    // 0x140dd46f3: mov rax, rsi
    rax = v21068;

    // 0x140dd46fa: mov r11, rsi
    r11 = v21068;

    // 0x140dd4707: xor r11, rsi
    r11 = v21068;

    // 0x140dd4714: mov r12, rdx
    r12 = v21055;

    // 0x140dd4717: xor r12, rsi
    r12 = v21108;

    // 0x140dd471e: mov rax, r12
    rax = v21119;

    // 0x140dd4725: mov r15, r12
    r15 = v21119;

    // 0x140dd4736: xor r15, r12
    r15 = v21119;

    // 0x140dd474a: mov r14, rdx
    r14 = v21055;

    // 0x140dd474d: xor r14, rsi
    r14 = v21174;

    // 0x140dd4754: mov rax, r14
    rax = v21185;

    // 0x140dd475b: mov r12, r14
    r12 = v21185;

    // 0x140dd4775: xor r12, r14
    r12 = v21185;

    // 0x140dd4796: xor rdx, rsi
    rdx = v21254;

    // 0x140dd479d: mov rax, rdx
    rax = v21263;

    // 0x140dd47a4: mov r15, rdx
    r15 = v21263;

    // 0x140dd47b4: xor r15, rdx
    r15 = v21263;

    // 0x140dd47fa: mov r14, rdx
    r14 = v21394;

    // 0x140dd47fd: xor r14, rsi
    r14 = v21396;

    // 0x140dd4804: mov rax, r14
    rax = v21407;

    // 0x140dd480b: mov r11, r14
    r11 = v21407;

    // 0x140dd4818: xor r11, r14
    r11 = v21407;

    // 0x140dd4829: mov r14, rdx
    r14 = v21394;

    // 0x140dd482c: xor r14, rsi
    r14 = v21451;

    // 0x140dd4833: mov rax, r14
    rax = v21462;

    // 0x140dd483a: mov r15, r14
    r15 = v21462;

    // 0x140dd4847: xor r15, r14
    r15 = v21462;

    // 0x140dd4868: mov r15, rdx
    r15 = v21394;

    // 0x140dd486b: xor r15, r14
    r15 = v21522;

    // 0x140dd4872: mov rax, r15
    rax = v21533;

    // 0x140dd4879: mov r12, r15
    r12 = v21533;

    // 0x140dd4886: xor r12, r15
    r12 = v21533;

    // 0x140dd48aa: xor rdx, rsi
    rdx = v21600;

    // 0x140dd48b1: mov rax, rdx
    rax = v21609;

    // 0x140dd48b8: mov r15, rdx
    r15 = v21609;

    // 0x140dd48c5: xor r15, rdx
    r15 = v21609;

    // 0x140dd48e6: mov rax, qword ptr [rbp - 0x1c0]
    rax = v14552;

    // 0x140dd490a: mov r12, rdx
    r12 = v21717;

    // 0x140dd490d: xor r12, r15
    r12 = v21719;

    // 0x140dd4914: mov rax, r12
    rax = v21730;

    // 0x140dd491b: mov r14, r12
    r14 = v21730;

    // 0x140dd4928: or rdi, r11
    rdi = v21710;

    // 0x140dd4935: mov r13, rdx
    r13 = v21717;

    // 0x140dd4938: xor r13, rsi
    r13 = v21770;

    // 0x140dd493f: mov rax, r13
    rax = v21781;

    // 0x140dd4946: mov r11, r13
    r11 = v21781;

    // 0x140dd4953: xor r14, r12
    r14 = v21730;

    // 0x140dd495a: xor r11, r13
    r11 = v21781;

    // 0x140dd496e: mov r13, rdx
    r13 = v21717;

    // 0x140dd4971: xor r13, rsi
    r13 = v21843;

    // 0x140dd4978: mov rax, r13
    rax = v21854;

    // 0x140dd497f: mov r15, r13
    r15 = v21854;

    // 0x140dd4999: xor r15, r13
    r15 = v21854;

    // 0x140dd49ad: xor rdx, rsi
    rdx = v21914;

    // 0x140dd49b4: mov rax, rdx
    rax = v21923;

    // 0x140dd49bb: mov r14, rdx
    r14 = v21923;

    // 0x140dd49d8: xor r14, rdx
    r14 = v21923;

    // 0x140dd4a17: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v13520;

    // 0x140dd4a1e: mov r14, r13
    r14 = v22041;

    // 0x140dd4a21: xor r14, r11
    r14 = v22039;

    // 0x140dd4a28: mov rax, r14
    rax = v22052;

    // 0x140dd4a2f: mov rdx, r14
    rdx = v22052;

    // 0x140dd4a3c: or rdi, r15
    rdi = v22032;

    // 0x140dd4a49: mov r12, r13
    r12 = v22041;

    // 0x140dd4a4c: xor r12, rsi
    r12 = v22092;

    // 0x140dd4a53: mov rax, r12
    rax = v22103;

    // 0x140dd4a5a: mov r15, r12
    r15 = v22103;

    // 0x140dd4a67: xor rdx, r14
    rdx = v22052;

    // 0x140dd4a6e: xor r15, r12
    r15 = v22103;

    // 0x140dd4a82: mov r12, r13
    r12 = v22041;

    // 0x140dd4a85: xor r12, rsi
    r12 = v22165;

    // 0x140dd4a8c: mov rax, r12
    rax = v22176;

    // 0x140dd4a93: mov r11, r12
    r11 = v22176;

    // 0x140dd4aad: xor r11, r12
    r11 = v22176;

    // 0x140dd4ac1: mov rcx, r13
    rcx = v22041;

    // 0x140dd4ac4: xor rcx, rsi
    rcx = v22236;

    // 0x140dd4acb: mov rax, rcx
    rax = v22247;

    // 0x140dd4ad2: mov r15, rcx
    r15 = v22247;

    // 0x140dd4ad5: mov r12, rcx
    r12 = v22247;

    // 0x140dd4af2: xor r15, r12
    r15 = v22262;

    // 0x140dd4b24: or rdi, rdx
    rdi = v22358;

    // 0x140dd4b43: mov rsi, rdx
    rsi = v22389;

    // 0x140dd4b46: xor rsi, r14
    rsi = v22391;

    // 0x140dd4b4d: mov rax, rsi
    rax = v22402;

    // 0x140dd4b54: mov r11, rsi
    r11 = v22402;

    // 0x140dd4b61: xor r11, rsi
    r11 = v22402;

    // 0x140dd4b6e: mov r12, rdx
    r12 = v22389;

    // 0x140dd4b71: xor r12, rsi
    r12 = v22442;

    // 0x140dd4b78: mov rax, r12
    rax = v22453;

    // 0x140dd4b7f: mov r15, r12
    r15 = v22453;

    // 0x140dd4b8c: imul r11, r14
    r11 = 0xd543cb0693d09669;

    // 0x140dd4b90: xor r15, r12
    r15 = v22453;

    // 0x140dd4ba4: mov r14, rdx
    r14 = v22389;

    // 0x140dd4ba7: xor r14, rsi
    r14 = v22508;

    // 0x140dd4bae: mov rax, r14
    rax = v22519;

    // 0x140dd4bb5: mov r12, r14
    r12 = v22519;

    // 0x140dd4bcc: xor r13, r15
    r13 = 0x2c41031484e0454e;

    // 0x140dd4bcf: xor r12, r14
    r12 = v22519;

    // 0x140dd4bd6: xor r12, r11
    r12 = 0x7986384665a334aa;

    // 0x140dd4be6: movabs rsi, 0xd9c6e5a898e2e567
    rsi = 0xd9c6e5a898e2e567;

    // 0x140dd4bf0: xor rdx, rsi
    rdx = v22588;

    // 0x140dd4bf3: imul rdx, rsi
    rdx = 0x6cd996b4276d6f71;

    // 0x140dd4bf7: mov rax, rdx
    rax = v22597;

    // 0x140dd4bfe: mov r15, rdx
    r15 = v22597;

    // 0x140dd4c0b: or r14, r13
    r14 = 0x3c4f5337eded7dcf;

    // 0x140dd4c0e: xor r15, rdx
    r15 = v22597;

    // 0x140dd4c15: xor r15, r11
    r15 = 0xe5f602b6a8a97d1e;

    // 0x140dd4c2d: movabs rax, 0xffffffffffffff
    rax = 0xffffffffffffff;

    // 0x140dd4c37: and rdi, rax
    rdi = 0x0;

    // 0x140dd4c3c: shl rcx, 0x38
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t394;
    *(uint8_t*)0x7fff001fee76 = t395;
    *(uint8_t*)0x7fff001fee75 = t396;
    *(uint8_t*)0x7fff001fee74 = t397;
    *(uint8_t*)0x7fff001fee73 = t398;
    *(uint8_t*)0x7fff001fee72 = t399;
    *(uint8_t*)0x7fff001fee71 = t400;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t401;
    *(uint8_t*)0x7fff001fee96 = t402;
    *(uint8_t*)0x7fff001fee95 = t403;
    *(uint8_t*)0x7fff001fee94 = t404;
    *(uint8_t*)0x7fff001fee93 = t405;
    *(uint8_t*)0x7fff001fee92 = t406;
    *(uint8_t*)0x7fff001fee91 = t407;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t408;
    *(uint8_t*)0x7fff001feece = t409;
    *(uint8_t*)0x7fff001feecd = t410;
    *(uint8_t*)0x7fff001feecc = t411;
    *(uint8_t*)0x7fff001feecb = t412;
    *(uint8_t*)0x7fff001feeca = t413;
    *(uint8_t*)0x7fff001feec9 = t414;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t415;
    *(uint8_t*)0x7fff001fee26 = t416;
    *(uint8_t*)0x7fff001fee25 = t417;
    *(uint8_t*)0x7fff001fee24 = t418;
    *(uint8_t*)0x7fff001fee23 = t419;
    *(uint8_t*)0x7fff001fee22 = t420;
    *(uint8_t*)0x7fff001fee21 = t421;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t422;
    *(uint8_t*)0x7fff001fef2e = t423;
    *(uint8_t*)0x7fff001fef2d = t424;
    *(uint8_t*)0x7fff001fef2c = t425;
    *(uint8_t*)0x7fff001fef2b = t426;
    *(uint8_t*)0x7fff001fef2a = t427;
    *(uint8_t*)0x7fff001fef29 = t428;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t429;
    *(uint8_t*)0x7fff001fef3e = t430;
    *(uint8_t*)0x7fff001fef3d = t431;
    *(uint8_t*)0x7fff001fef3c = t432;
    *(uint8_t*)0x7fff001fef3b = t433;
    *(uint8_t*)0x7fff001fef3a = t434;
    *(uint8_t*)0x7fff001fef39 = t435;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t436;
    *(uint8_t*)0x7fff001fef46 = t437;
    *(uint8_t*)0x7fff001fef45 = t438;
    *(uint8_t*)0x7fff001fef44 = t439;
    *(uint8_t*)0x7fff001fef43 = t440;
    *(uint8_t*)0x7fff001fef42 = t441;
    *(uint8_t*)0x7fff001fef41 = t442;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t450;
    *(uint8_t*)0x7fff001fef96 = t451;
    *(uint8_t*)0x7fff001fef95 = t452;
    *(uint8_t*)0x7fff001fef94 = t453;
    *(uint8_t*)0x7fff001fef93 = t454;
    *(uint8_t*)0x7fff001fef92 = t455;
    *(uint8_t*)0x7fff001fef91 = t456;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t457;
    *(uint8_t*)0x7fff001fef9e = t458;
    *(uint8_t*)0x7fff001fef9d = t459;
    *(uint8_t*)0x7fff001fef9c = t460;
    *(uint8_t*)0x7fff001fef9b = t461;
    *(uint8_t*)0x7fff001fef9a = t462;
    *(uint8_t*)0x7fff001fef99 = t463;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t464;
    *(uint8_t*)0x7fff001fefb6 = t465;
    *(uint8_t*)0x7fff001fefb5 = t466;
    *(uint8_t*)0x7fff001fefb4 = t467;
    *(uint8_t*)0x7fff001fefb3 = t468;
    *(uint8_t*)0x7fff001fefb2 = t469;
    *(uint8_t*)0x7fff001fefb1 = t470;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403f8818: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426f8f16: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426f8f27: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141376494: push rbp
    *(uint8_t*)0x7fff001fee37 = t443;
    *(uint8_t*)0x7fff001fee36 = t444;
    *(uint8_t*)0x7fff001fee35 = t445;
    *(uint8_t*)0x7fff001fee34 = t446;
    *(uint8_t*)0x7fff001fee33 = t447;
    *(uint8_t*)0x7fff001fee32 = t448;
    *(uint8_t*)0x7fff001fee31 = t449;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413764a3: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1413764af: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t471;
    *(uint8_t*)0x7fff001fed9e = t472;
    *(uint8_t*)0x7fff001fed9d = t473;
    *(uint8_t*)0x7fff001fed9c = t474;
    *(uint8_t*)0x7fff001fed9b = t475;
    *(uint8_t*)0x7fff001fed9a = t476;
    *(uint8_t*)0x7fff001fed99 = t477;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x1413764dd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7af1a04cbf83f50d;

    // 0x1413764f0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7af1a04cbf83f50e;

    // 0x141376506: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaaedb8ef64457eb6;

    // 0x14137650d: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2883;

    // 0x14137651b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaaedb8ef64457eb5;

    // 0x141376547: mov edx, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x14137654f: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2864;

    // 0x141376565: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t479;
    *(uint8_t*)0x7fff001fed1e = t480;
    *(uint8_t*)0x7fff001fed1d = t481;
    *(uint8_t*)0x7fff001fed1c = t482;
    *(uint8_t*)0x7fff001fed1b = t483;
    *(uint8_t*)0x7fff001fed1a = t484;
    *(uint8_t*)0x7fff001fed19 = t485;
    *(uint64_t*)0x7fff001fed18 = v2991;

    // 0x14137657a: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3006;

    // 0x141376583: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t486;
    *(uint8_t*)0x7fff001feda6 = t487;
    *(uint8_t*)0x7fff001feda5 = t488;
    *(uint8_t*)0x7fff001feda4 = t489;
    *(uint8_t*)0x7fff001feda3 = t490;
    *(uint8_t*)0x7fff001feda2 = t491;
    *(uint8_t*)0x7fff001feda1 = t492;
    *(uint64_t*)0x7fff001feda0 = v3019;

    // 0x141376592: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t493;
    *(uint8_t*)0x7fff001fed16 = t494;
    *(uint8_t*)0x7fff001fed15 = t495;
    *(uint8_t*)0x7fff001fed14 = t496;
    *(uint8_t*)0x7fff001fed13 = t497;
    *(uint8_t*)0x7fff001fed12 = t498;
    *(uint8_t*)0x7fff001fed11 = t499;
    *(uint64_t*)0x7fff001fed10 = v3032;

    // 0x1413765a1: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3045;

    // 0x1413765b0: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t500;
    *(uint8_t*)0x7fff001fed0e = t501;
    *(uint8_t*)0x7fff001fed0d = t502;
    *(uint8_t*)0x7fff001fed0c = t503;
    *(uint8_t*)0x7fff001fed0b = t504;
    *(uint8_t*)0x7fff001fed0a = t505;
    *(uint8_t*)0x7fff001fed09 = t506;
    *(uint64_t*)0x7fff001fed08 = v3058;

    // 0x1413765bf: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v3071;

    // 0x1413765ce: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t507;
    *(uint8_t*)0x7fff001fedce = t508;
    *(uint8_t*)0x7fff001fedcd = t509;
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint8_t*)0x7fff001fedcb = t511;
    *(uint8_t*)0x7fff001fedca = t512;
    *(uint8_t*)0x7fff001fedc9 = t513;
    *(uint64_t*)0x7fff001fedc8 = v3084;

    // 0x1413765da: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t514;
    *(uint8_t*)0x7fff001fecf6 = t515;
    *(uint8_t*)0x7fff001fecf5 = t516;
    *(uint8_t*)0x7fff001fecf4 = t517;
    *(uint8_t*)0x7fff001fecf3 = t518;
    *(uint8_t*)0x7fff001fecf2 = t519;
    *(uint8_t*)0x7fff001fecf1 = t520;
    *(uint64_t*)0x7fff001fecf0 = v3097;

    // 0x1413765ef: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3112;

    // 0x141376637: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2c97574864711d78;

    // 0x14137666f: mov byte ptr [rcx + r8], al
    *(uint8_t*)0x7fff001ff500 = 0x0;

    // 0x141376694: mov byte ptr [rdx + r8], al
    *(uint8_t*)0x7fff001ff51f = 0x0;

    // 0x1413766b9: movups xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x7fff001ff5ef = 0x0;
    *(uint8_t*)0x7fff001ff5ee = 0x0;
    *(uint8_t*)0x7fff001ff5ed = 0x0;
    *(uint8_t*)0x7fff001ff5ec = 0x0;
    *(uint8_t*)0x7fff001ff5eb = 0x0;
    *(uint8_t*)0x7fff001ff5ea = 0x0;
    *(uint8_t*)0x7fff001ff5e9 = 0x0;
    *(uint8_t*)0x7fff001ff5e8 = 0x0;
    *(uint8_t*)0x7fff001ff5e7 = 0x0;
    *(uint8_t*)0x7fff001ff5e6 = 0x0;
    *(uint8_t*)0x7fff001ff5e5 = 0x0;
    *(uint8_t*)0x7fff001ff5e4 = 0x0;
    *(uint8_t*)0x7fff001ff5e3 = 0x0;
    *(uint8_t*)0x7fff001ff5e2 = 0x0;
    *(uint8_t*)0x7fff001ff5e1 = 0x0;
    *(uint128_t*)0x7fff001ff5e0 = 0x0;

    // 0x1413766ce: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3222;

    // 0x141376703: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3409;

    // 0x141376727: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3451;

    // 0x141376745: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3481;

    // 0x141376766: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x141376776: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3538;

    // 0x14137677d: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x141376791: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3572;

    // 0x14137679f: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3592;

    // 0x1413767e7: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3682;

    // 0x141376822: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3193;

    // 0x14137684e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3820;

    // 0x141376859: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3839;

    // 0x14137686d: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3867;

    // 0x1413768b9: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3951;

    // 0x1413768f1: mov dword ptr [r8 + rsi], r14d
    *(uint8_t*)0x7fff001ff5f3 = 0x0;
    *(uint8_t*)0x7fff001ff5f2 = 0x0;
    *(uint8_t*)0x7fff001ff5f1 = 0x0;
    *(uint8_t*)0x7fff001ff5f0 = 0x0;
    *(uint32_t*)0x7fff001ff5f0 = 0x0;

    // 0x141376911: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4056;

    // 0x14137691e: mov dword ptr [rbp - 0x9c], ecx
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1413769df: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1413769ee: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4307;

    // 0x141376a39: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4391;

    // 0x141376a70: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4420;

    // 0x141376ac0: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4554;

    // 0x141376ad4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4583;

    // 0x141376b54: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4739;

    // 0x141376b68: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4768;

    // 0x141376bdc: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4894;

    // 0x141376ce4: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5203;

    // 0x141376cf0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5220;

    // 0x141376d2d: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf7;
    *(uint64_t*)0x7fff001ff020 = v5297;

    // 0x141376d47: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb29c4d6523cada36;

    // 0x141376d75: mov ecx, edx
    *(bytes<0>*)<sym> = t521;

    // 0x141376d7c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5394;

    // 0x141376da7: mov ecx, edx
    *(bytes<0>*)<sym> = t522;

    // 0x141376de4: mov ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x141376df9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t524;
    *(uint8_t*)0x7fff001fedae = t525;
    *(uint8_t*)0x7fff001fedad = t526;
    *(uint8_t*)0x7fff001fedac = t527;
    *(uint8_t*)0x7fff001fedab = t528;
    *(uint8_t*)0x7fff001fedaa = t529;
    *(uint8_t*)0x7fff001feda9 = t530;
    *(uint64_t*)0x7fff001feda8 = v5537;

    // 0x141376e2e: mov ecx, edx
    *(bytes<0>*)<sym> = t531;

    // 0x141376e43: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t532;
    *(uint8_t*)0x7fff001fedb6 = t533;
    *(uint8_t*)0x7fff001fedb5 = t534;
    *(uint8_t*)0x7fff001fedb4 = t535;
    *(uint8_t*)0x7fff001fedb3 = t536;
    *(uint8_t*)0x7fff001fedb2 = t537;
    *(uint8_t*)0x7fff001fedb1 = t538;
    *(uint64_t*)0x7fff001fedb0 = v5622;

    // 0x141376e61: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t539;
    *(uint8_t*)0x7fff001fed56 = t540;
    *(uint8_t*)0x7fff001fed55 = t541;
    *(uint8_t*)0x7fff001fed54 = t542;
    *(uint8_t*)0x7fff001fed53 = t543;
    *(uint8_t*)0x7fff001fed52 = t544;
    *(uint8_t*)0x7fff001fed51 = t545;
    *(uint64_t*)0x7fff001fed50 = v5662;

    // 0x141376e7c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5703;

    // 0x141376e9f: movzx eax, cl
    *(bytes<0>*)<sym> = t546;
    *(bytes<0>*)<sym> = t547;

    // 0x141376ea8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5764;

    // 0x141376ed1: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x141376ee1: mov ecx, edx
    *(bytes<0>*)<sym> = t548;

    // 0x141376f0c: mov ecx, edx
    *(bytes<0>*)<sym> = t549;

    // 0x141376f45: mov ecx, edx
    *(bytes<0>*)<sym> = t550;

    // 0x141376f90: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v6032;

    // 0x141376faa: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6080;

    // 0x141376fb2: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6093;

    // 0x141376fc5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6119;

    // 0x141376fef: mov ecx, edx
    *(bytes<0>*)<sym> = t551;

    // 0x141377003: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x17;
    *(uint64_t*)0x7fff001ff008 = v6183;

    // 0x141377020: cmp r11, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x14137704f: mov ecx, edx
    *(bytes<0>*)<sym> = t553;

    // 0x141377054: movzx eax, bl
    *(bytes<0>*)<sym> = t554;
    *(bytes<0>*)<sym> = t555;

    // 0x141377057: and r11d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x14137705a: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t557;
    *(uint8_t*)0x7fff001feda6 = t558;
    *(uint8_t*)0x7fff001feda5 = t559;
    *(uint8_t*)0x7fff001feda4 = t560;
    *(uint8_t*)0x7fff001feda3 = t561;
    *(uint8_t*)0x7fff001feda2 = t562;
    *(uint8_t*)0x7fff001feda1 = t563;
    *(uint64_t*)0x7fff001feda0 = v6294;

    // 0x14137706b: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t564;
    *(uint8_t*)0x7fff001fedee = t565;
    *(uint8_t*)0x7fff001feded = t566;
    *(uint8_t*)0x7fff001fedec = t567;
    *(uint8_t*)0x7fff001fedeb = t568;
    *(uint8_t*)0x7fff001fedea = t569;
    *(uint8_t*)0x7fff001fede9 = t570;
    *(uint64_t*)0x7fff001fede8 = v6323;

    // 0x141377094: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t571;
    *(uint8_t*)0x7fff001fee26 = t572;
    *(uint8_t*)0x7fff001fee25 = t573;
    *(uint8_t*)0x7fff001fee24 = t574;
    *(uint8_t*)0x7fff001fee23 = t575;
    *(uint8_t*)0x7fff001fee22 = t576;
    *(uint8_t*)0x7fff001fee21 = t577;
    *(uint64_t*)0x7fff001fee20 = v6383;

    // 0x1413770cc: mov ecx, edx
    *(bytes<0>*)<sym> = t578;

    // 0x141377101: mov ecx, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x14137713b: mov ecx, edx
    *(bytes<0>*)<sym> = t580;

    // 0x141377172: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6645;

    // 0x1413771a4: mov ecx, edx
    *(bytes<0>*)<sym> = t581;

    // 0x1413771c0: cmp r14, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x1413771cb: movzx ecx, r10b
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x1413771cf: and edx, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x1413771f4: mov ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x141377203: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t587;
    *(uint8_t*)0x7fff001fedce = t588;
    *(uint8_t*)0x7fff001fedcd = t589;
    *(uint8_t*)0x7fff001fedcc = t590;
    *(uint8_t*)0x7fff001fedcb = t591;
    *(uint8_t*)0x7fff001fedca = t592;
    *(uint8_t*)0x7fff001fedc9 = t593;
    *(uint64_t*)0x7fff001fedc8 = v6823;

    // 0x141377256: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t594;
    *(uint8_t*)0x7fff001fee26 = t595;
    *(uint8_t*)0x7fff001fee25 = t596;
    *(uint8_t*)0x7fff001fee24 = t597;
    *(uint8_t*)0x7fff001fee23 = t598;
    *(uint8_t*)0x7fff001fee22 = t599;
    *(uint8_t*)0x7fff001fee21 = t600;
    *(uint64_t*)0x7fff001fee20 = v6943;

    // 0x14137727f: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6996;

    // 0x141377321: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t601;
    *(uint8_t*)0x7fff001fed9e = t602;
    *(uint8_t*)0x7fff001fed9d = t603;
    *(uint8_t*)0x7fff001fed9c = t604;
    *(uint8_t*)0x7fff001fed9b = t605;
    *(uint8_t*)0x7fff001fed9a = t606;
    *(uint8_t*)0x7fff001fed99 = t607;
    *(uint64_t*)0x7fff001fed98 = v7204;

    // 0x141377413: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t608;
    *(uint8_t*)0x7fff001fee46 = t609;
    *(uint8_t*)0x7fff001fee45 = t610;
    *(uint8_t*)0x7fff001fee44 = t611;
    *(uint8_t*)0x7fff001fee43 = t612;
    *(uint8_t*)0x7fff001fee42 = t613;
    *(uint8_t*)0x7fff001fee41 = t614;
    *(uint64_t*)0x7fff001fee40 = v7459;

    // 0x14137741d: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t615;
    *(uint8_t*)0x7fff001fee4e = t616;
    *(uint8_t*)0x7fff001fee4d = t617;
    *(uint8_t*)0x7fff001fee4c = t618;
    *(uint8_t*)0x7fff001fee4b = t619;
    *(uint8_t*)0x7fff001fee4a = t620;
    *(uint8_t*)0x7fff001fee49 = t621;
    *(uint64_t*)0x7fff001fee48 = v7472;

    // 0x141377421: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t622;
    *(uint8_t*)0x7fff001fee76 = t623;
    *(uint8_t*)0x7fff001fee75 = t624;
    *(uint8_t*)0x7fff001fee74 = t625;
    *(uint8_t*)0x7fff001fee73 = t626;
    *(uint8_t*)0x7fff001fee72 = t627;
    *(uint8_t*)0x7fff001fee71 = t628;
    *(uint64_t*)0x7fff001fee70 = v7369;

    // 0x141377435: movzx edx, r13b
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x141377470: mov qword ptr [rax + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t631;
    *(uint8_t*)0x7fff001feece = t632;
    *(uint8_t*)0x7fff001feecd = t633;
    *(uint8_t*)0x7fff001feecc = t634;
    *(uint8_t*)0x7fff001feecb = t635;
    *(uint8_t*)0x7fff001feeca = t636;
    *(uint8_t*)0x7fff001feec9 = t637;
    *(uint64_t*)0x7fff001feec8 = v7574;

    // 0x141377520: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t638;
    *(uint8_t*)0x7fff001fedc6 = t639;
    *(uint8_t*)0x7fff001fedc5 = t640;
    *(uint8_t*)0x7fff001fedc4 = t641;
    *(uint8_t*)0x7fff001fedc3 = t642;
    *(uint8_t*)0x7fff001fedc2 = t643;
    *(uint8_t*)0x7fff001fedc1 = t644;
    *(uint64_t*)0x7fff001fedc0 = v7568;

    // 0x141377527: mov qword ptr [rcx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t645;
    *(uint8_t*)0x7fff001fef2e = t646;
    *(uint8_t*)0x7fff001fef2d = t647;
    *(uint8_t*)0x7fff001fef2c = t648;
    *(uint8_t*)0x7fff001fef2b = t649;
    *(uint8_t*)0x7fff001fef2a = t650;
    *(uint8_t*)0x7fff001fef29 = t651;
    *(uint64_t*)0x7fff001fef28 = v7779;

    // 0x14137760a: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t652;
    *(uint8_t*)0x7fff001fef36 = t653;
    *(uint8_t*)0x7fff001fef35 = t654;
    *(uint8_t*)0x7fff001fef34 = t655;
    *(uint8_t*)0x7fff001fef33 = t656;
    *(uint8_t*)0x7fff001fef32 = t657;
    *(uint8_t*)0x7fff001fef31 = t658;
    *(uint64_t*)0x7fff001fef30 = v8068;

    // 0x14137775f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t659;
    *(uint8_t*)0x7fff001fefb6 = t660;
    *(uint8_t*)0x7fff001fefb5 = t661;
    *(uint8_t*)0x7fff001fefb4 = t662;
    *(uint8_t*)0x7fff001fefb3 = t663;
    *(uint8_t*)0x7fff001fefb2 = t664;
    *(uint8_t*)0x7fff001fefb1 = t665;
    *(uint64_t*)0x7fff001fefb0 = v8428;

    // 0x141377790: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t666;
    *(uint8_t*)0x7fff001fefde = t667;
    *(uint8_t*)0x7fff001fefdd = t668;
    *(uint8_t*)0x7fff001fefdc = t669;
    *(uint8_t*)0x7fff001fefdb = t670;
    *(uint8_t*)0x7fff001fefda = t671;
    *(uint8_t*)0x7fff001fefd9 = t672;
    *(uint64_t*)0x7fff001fefd8 = v8481;

    // 0x140423ae8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x140423aec;

    // 0x14021170a: push r15
    *(uint8_t*)0x7fff001feff7 = t673;
    *(uint8_t*)0x7fff001feff6 = t674;
    *(uint8_t*)0x7fff001feff5 = t675;
    *(uint8_t*)0x7fff001feff4 = t676;
    *(uint8_t*)0x7fff001feff3 = t677;
    *(uint8_t*)0x7fff001feff2 = t678;
    *(uint8_t*)0x7fff001feff1 = t679;
    *(uint64_t*)0x7fff001feff0 = v8642;

    // 0x14021170c: push r14
    *(uint8_t*)0x7fff001fefef = t680;
    *(uint8_t*)0x7fff001fefee = t681;
    *(uint8_t*)0x7fff001fefed = t682;
    *(uint8_t*)0x7fff001fefec = t683;
    *(uint8_t*)0x7fff001fefeb = t684;
    *(uint8_t*)0x7fff001fefea = t685;
    *(uint8_t*)0x7fff001fefe9 = t686;
    *(uint64_t*)0x7fff001fefe8 = v8618;

    // 0x14021170e: push r13
    *(uint8_t*)0x7fff001fefe7 = t687;
    *(uint8_t*)0x7fff001fefe6 = t688;
    *(uint8_t*)0x7fff001fefe5 = t689;
    *(uint8_t*)0x7fff001fefe4 = t690;
    *(uint8_t*)0x7fff001fefe3 = t691;
    *(uint8_t*)0x7fff001fefe2 = t692;
    *(uint8_t*)0x7fff001fefe1 = t693;
    *(uint64_t*)0x7fff001fefe0 = v8640;

    // 0x140211710: push r12
    *(uint64_t*)0x7fff001fefd8 = v8616;

    // 0x140211712: push rsi
    *(uint8_t*)0x7fff001fefd7 = t694;
    *(uint8_t*)0x7fff001fefd6 = t695;
    *(uint8_t*)0x7fff001fefd5 = t696;
    *(uint8_t*)0x7fff001fefd4 = t697;
    *(uint8_t*)0x7fff001fefd3 = t698;
    *(uint8_t*)0x7fff001fefd2 = t699;
    *(uint8_t*)0x7fff001fefd1 = t700;
    *(uint64_t*)0x7fff001fefd0 = v8626;

    // 0x140211713: push rdi
    *(uint8_t*)0x7fff001fefcf = t701;
    *(uint8_t*)0x7fff001fefce = t702;
    *(uint8_t*)0x7fff001fefcd = t703;
    *(uint8_t*)0x7fff001fefcc = t704;
    *(uint8_t*)0x7fff001fefcb = t705;
    *(uint8_t*)0x7fff001fefca = t706;
    *(uint8_t*)0x7fff001fefc9 = t707;
    *(uint64_t*)0x7fff001fefc8 = v8658;

    // 0x140211714: push rbp
    *(uint8_t*)0x7fff001fefc7 = t708;
    *(uint8_t*)0x7fff001fefc6 = t709;
    *(uint8_t*)0x7fff001fefc5 = t710;
    *(uint8_t*)0x7fff001fefc4 = t711;
    *(uint8_t*)0x7fff001fefc3 = t712;
    *(uint8_t*)0x7fff001fefc2 = t713;
    *(uint8_t*)0x7fff001fefc1 = t714;
    *(uint64_t*)0x7fff001fefc0 = v8648;

    // 0x140211715: push rbx
    *(uint8_t*)0x7fff001fefbf = t715;
    *(uint8_t*)0x7fff001fefbe = t716;
    *(uint8_t*)0x7fff001fefbd = t717;
    *(uint8_t*)0x7fff001fefbc = t718;
    *(uint8_t*)0x7fff001fefbb = t719;
    *(uint8_t*)0x7fff001fefba = t720;
    *(uint8_t*)0x7fff001fefb9 = t721;
    *(uint64_t*)0x7fff001fefb8 = v8656;

    // 0x14021173f: cmp qword ptr [r9], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140423af4: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x140423af9;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t722;
    *(uint8_t*)0x7fff001fee4e = t723;
    *(uint8_t*)0x7fff001fee4d = t724;
    *(uint8_t*)0x7fff001fee4c = t725;
    *(uint8_t*)0x7fff001fee4b = t726;
    *(uint8_t*)0x7fff001fee4a = t727;
    *(uint8_t*)0x7fff001fee49 = t728;
    *(uint64_t*)0x7fff001fee48 = v8809;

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
    *(uint8_t*)0x7fff001fee77 = t729;
    *(uint8_t*)0x7fff001fee76 = t730;
    *(uint8_t*)0x7fff001fee75 = t731;
    *(uint8_t*)0x7fff001fee74 = t732;
    *(uint8_t*)0x7fff001fee73 = t733;
    *(uint8_t*)0x7fff001fee72 = t734;
    *(uint8_t*)0x7fff001fee71 = t735;
    *(uint64_t*)0x7fff001fee70 = v8612;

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
    *(uint64_t*)0x7fff001fee88 = v8861;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t736;
    *(uint8_t*)0x7fff001fee96 = t737;
    *(uint8_t*)0x7fff001fee95 = t738;
    *(uint8_t*)0x7fff001fee94 = t739;
    *(uint8_t*)0x7fff001fee93 = t740;
    *(uint8_t*)0x7fff001fee92 = t741;
    *(uint8_t*)0x7fff001fee91 = t742;
    *(uint64_t*)0x7fff001fee90 = v8867;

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
    *(uint8_t*)0x7fff001feecf = t743;
    *(uint8_t*)0x7fff001feece = t744;
    *(uint8_t*)0x7fff001feecd = t745;
    *(uint8_t*)0x7fff001feecc = t746;
    *(uint8_t*)0x7fff001feecb = t747;
    *(uint8_t*)0x7fff001feeca = t748;
    *(uint8_t*)0x7fff001feec9 = t749;
    *(uint64_t*)0x7fff001feec8 = v8858;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8839;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v9082;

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
    *(uint64_t*)0x7fff001fee30 = v9096;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9130;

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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9143;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t750;
    *(uint8_t*)0x7fff001fee26 = t751;
    *(uint8_t*)0x7fff001fee25 = t752;
    *(uint8_t*)0x7fff001fee24 = t753;
    *(uint8_t*)0x7fff001fee23 = t754;
    *(uint8_t*)0x7fff001fee22 = t755;
    *(uint8_t*)0x7fff001fee21 = t756;
    *(uint64_t*)0x7fff001fee20 = v8849;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v9205;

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
    *(uint8_t*)0x7fff001fef2f = t757;
    *(uint8_t*)0x7fff001fef2e = t758;
    *(uint8_t*)0x7fff001fef2d = t759;
    *(uint8_t*)0x7fff001fef2c = t760;
    *(uint8_t*)0x7fff001fef2b = t761;
    *(uint8_t*)0x7fff001fef2a = t762;
    *(uint8_t*)0x7fff001fef29 = t763;
    *(uint64_t*)0x7fff001fef28 = v8636;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9221;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t764;
    *(uint8_t*)0x7fff001fef3e = t765;
    *(uint8_t*)0x7fff001fef3d = t766;
    *(uint8_t*)0x7fff001fef3c = t767;
    *(uint8_t*)0x7fff001fef3b = t768;
    *(uint8_t*)0x7fff001fef3a = t769;
    *(uint8_t*)0x7fff001fef39 = t770;
    *(uint64_t*)0x7fff001fef38 = v8864;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t771;
    *(uint8_t*)0x7fff001fef46 = t772;
    *(uint8_t*)0x7fff001fef45 = t773;
    *(uint8_t*)0x7fff001fef44 = t774;
    *(uint8_t*)0x7fff001fef43 = t775;
    *(uint8_t*)0x7fff001fef42 = t776;
    *(uint8_t*)0x7fff001fef41 = t777;
    *(uint64_t*)0x7fff001fef40 = v8870;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8644;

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
    *(uint8_t*)0x7fff001fef67 = t778;
    *(uint8_t*)0x7fff001fef66 = t779;
    *(uint8_t*)0x7fff001fef65 = t780;
    *(uint8_t*)0x7fff001fef64 = t781;
    *(uint8_t*)0x7fff001fef63 = t782;
    *(uint8_t*)0x7fff001fef62 = t783;
    *(uint8_t*)0x7fff001fef61 = t784;
    *(uint64_t*)0x7fff001fef60 = v8852;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = t785;
    *(uint8_t*)0x7fff001fef6e = t786;
    *(uint8_t*)0x7fff001fef6d = t787;
    *(uint8_t*)0x7fff001fef6c = t788;
    *(uint8_t*)0x7fff001fef6b = t789;
    *(uint8_t*)0x7fff001fef6a = t790;
    *(uint8_t*)0x7fff001fef69 = t791;
    *(uint64_t*)0x7fff001fef68 = v8816;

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
    *(uint8_t*)0x7fff001fef97 = t792;
    *(uint8_t*)0x7fff001fef96 = t793;
    *(uint8_t*)0x7fff001fef95 = t794;
    *(uint8_t*)0x7fff001fef94 = t795;
    *(uint8_t*)0x7fff001fef93 = t796;
    *(uint8_t*)0x7fff001fef92 = t797;
    *(uint8_t*)0x7fff001fef91 = t798;
    *(uint64_t*)0x7fff001fef90 = v9218;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t799;
    *(uint8_t*)0x7fff001fef9e = t800;
    *(uint8_t*)0x7fff001fef9d = t801;
    *(uint8_t*)0x7fff001fef9c = t802;
    *(uint8_t*)0x7fff001fef9b = t803;
    *(uint8_t*)0x7fff001fef9a = t804;
    *(uint8_t*)0x7fff001fef99 = t805;
    *(uint64_t*)0x7fff001fef98 = v8855;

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
    *(uint8_t*)0x7fff001fefb7 = t806;
    *(uint8_t*)0x7fff001fefb6 = t807;
    *(uint8_t*)0x7fff001fefb5 = t808;
    *(uint8_t*)0x7fff001fefb4 = t809;
    *(uint8_t*)0x7fff001fefb3 = t810;
    *(uint8_t*)0x7fff001fefb2 = t811;
    *(uint8_t*)0x7fff001fefb1 = t812;
    *(uint64_t*)0x7fff001fefb0 = v8662;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140423b03: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9492;

    // 0x142b6c5c0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xbc;
    *(uint8_t*)0x7fff001fee46 = 0x51;
    *(uint8_t*)0x7fff001fee45 = 0x97;
    *(uint8_t*)0x7fff001fee44 = 0x7d;
    *(uint8_t*)0x7fff001fee43 = 0xcc;
    *(uint8_t*)0x7fff001fee42 = 0x16;
    *(uint8_t*)0x7fff001fee41 = 0xde;
    *(uint64_t*)0x7fff001fee40 = v9525;

    // 0x142b6c5d1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x87;
    *(uint8_t*)0x7fff001fefde = 0x7f;
    *(uint8_t*)0x7fff001fefdd = 0xc9;
    *(uint8_t*)0x7fff001fefdc = 0x8e;
    *(uint8_t*)0x7fff001fefdb = 0x7d;
    *(uint8_t*)0x7fff001fefda = 0x8;
    *(uint8_t*)0x7fff001fefd9 = 0x8b;
    *(uint64_t*)0x7fff001fefd8 = v9546;

    // 0x140dd2330: push rbp
    *(uint8_t*)0x7fff001fee37 = t778;
    *(uint8_t*)0x7fff001fee36 = t779;
    *(uint8_t*)0x7fff001fee35 = t780;
    *(uint8_t*)0x7fff001fee34 = t781;
    *(uint8_t*)0x7fff001fee33 = t782;
    *(uint8_t*)0x7fff001fee32 = t783;
    *(uint8_t*)0x7fff001fee31 = t784;
    *(uint64_t*)0x7fff001fee30 = v8852;

    // 0x140dd234b: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v9609;

    // 0x140dd2367: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x87;
    *(uint8_t*)0x7fff001fedce = 0x7f;
    *(uint8_t*)0x7fff001fedcd = 0xc9;
    *(uint8_t*)0x7fff001fedcc = 0x8e;
    *(uint8_t*)0x7fff001fedcb = 0x7d;
    *(uint8_t*)0x7fff001fedca = 0x8;
    *(uint8_t*)0x7fff001fedc9 = 0x8b;
    *(uint64_t*)0x7fff001fedc8 = v9622;

    // 0x140dd23fd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd2404: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v9817;

    // 0x140dd2418: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9646;

    // 0x140dd242a: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v9488;

    // 0x140dd244c: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v9724;

    // 0x140dd245a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd2461: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140dd24a1: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd24ac: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x140dd24d1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf180f7a869e65c87;

    // 0x140dd24d4: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140dd24e4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf180f7a869e65c88;

    // 0x140dd2513: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v10141;

    // 0x140dd251d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xbc;
    *(uint8_t*)0x7fff001fed36 = 0x51;
    *(uint8_t*)0x7fff001fed35 = 0x97;
    *(uint8_t*)0x7fff001fed34 = 0x7d;
    *(uint8_t*)0x7fff001fed33 = 0xcc;
    *(uint8_t*)0x7fff001fed32 = 0x16;
    *(uint8_t*)0x7fff001fed31 = 0xde;
    *(uint64_t*)0x7fff001fed30 = v10154;

    // 0x140dd2528: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10167;

    // 0x140dd2533: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10180;

    // 0x140dd2542: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t813;
    *(uint8_t*)0x7fff001fedf6 = t814;
    *(uint8_t*)0x7fff001fedf5 = t815;
    *(uint8_t*)0x7fff001fedf4 = t816;
    *(uint8_t*)0x7fff001fedf3 = t817;
    *(uint8_t*)0x7fff001fedf2 = t818;
    *(uint8_t*)0x7fff001fedf1 = t819;
    *(uint64_t*)0x7fff001fedf0 = v10195;

    // 0x140dd254d: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint8_t*)0x7fff001febfb = 0x40;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x3d;
    *(uint64_t*)0x7fff001febf8 = v10208;

    // 0x140dd255b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10221;

    // 0x140dd2566: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10234;

    // 0x140dd2571: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t820;
    *(uint8_t*)0x7fff001fedc6 = t821;
    *(uint8_t*)0x7fff001fedc5 = t822;
    *(uint8_t*)0x7fff001fedc4 = t823;
    *(uint8_t*)0x7fff001fedc3 = t824;
    *(uint8_t*)0x7fff001fedc2 = t825;
    *(uint8_t*)0x7fff001fedc1 = t826;
    *(uint64_t*)0x7fff001fedc0 = v10247;

    // 0x140dd257c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10260;

    // 0x140dd258a: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10273;

    // 0x140dd2595: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t827;
    *(uint8_t*)0x7fff001fec16 = t828;
    *(uint8_t*)0x7fff001fec15 = t829;
    *(uint8_t*)0x7fff001fec14 = t830;
    *(uint8_t*)0x7fff001fec13 = t831;
    *(uint8_t*)0x7fff001fec12 = t832;
    *(uint8_t*)0x7fff001fec11 = t833;
    *(uint64_t*)0x7fff001fec10 = v10286;

    // 0x140dd25a3: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v10299;

    // 0x140dd25b1: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10312;

    // 0x140dd2605: mov qword ptr [r14 + r8], rdx
    *(uint64_t*)0x7fff001febd0 = v10327;

    // 0x140dd268b: mov qword ptr [r14 + r8], rdx
    *(uint64_t*)0x7fff001febd0 = v10482;

    // 0x140dd272e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10048;

    // 0x140dd27ae: movdqu xmmword ptr [rax + r14], xmm1
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint128_t*)0x7fff001febd0 = 0x0;

    // 0x140dd27e9: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v10782;

    // 0x140dd27fa: mov dword ptr [rcx + r8], eax
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x140dd2803: mov eax, r10d
    *(bytes<0>*)<sym> = t834;

    // 0x140dd2806: and eax, esi
    *(bytes<0>*)<sym> = t835;

    // 0x140dd2808: lea ecx, [r10 + 0x18]
    *(bytes<0>*)<sym> = t836;

    // 0x140dd280c: and ecx, esi
    *(bytes<0>*)<sym> = t837;

    // 0x140dd2815: mov ebx, r8d
    *(bytes<0>*)<sym> = t838;

    // 0x140dd2818: and ebx, esi
    *(bytes<0>*)<sym> = t839;

    // 0x140dd281a: cmp ecx, eax
    *(bytes<0>*)<sym> = t840;

    // 0x140dd281c: adc r8d, 0
    *(bytes<0>*)<sym> = t841;

    // 0x140dd282a: and eax, esi
    *(bytes<0>*)<sym> = t842;

    // 0x140dd2833: cmp eax, ebx
    *(bytes<0>*)<sym> = t843;

    // 0x140dd284d: movzx eax, r8w
    *(bytes<0>*)<sym> = t844;
    *(bytes<0>*)<sym> = t845;

    // 0x140dd28f2: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x82;
    *(uint8_t*)0x7fff001fec1e = 0xb;
    *(uint8_t*)0x7fff001fec1d = 0x15;
    *(uint8_t*)0x7fff001fec1c = 0xe6;
    *(uint8_t*)0x7fff001fec1b = 0xe1;
    *(uint8_t*)0x7fff001fec1a = 0xc;
    *(uint8_t*)0x7fff001fec19 = 0x4f;
    *(uint64_t*)0x7fff001fec18 = v11333;

    // 0x140dd28fe: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140dd2939: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v11322;

    // 0x140dd294f: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x60;
    *(uint8_t*)0x7fff001fec26 = 0x5b;
    *(uint8_t*)0x7fff001fec25 = 0x73;
    *(uint8_t*)0x7fff001fec24 = 0xe7;
    *(uint8_t*)0x7fff001fec23 = 0x8e;
    *(uint8_t*)0x7fff001fec22 = 0xdf;
    *(uint8_t*)0x7fff001fec21 = 0x62;
    *(uint64_t*)0x7fff001fec20 = v11446;

    // 0x140dd295c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v11464;

    // 0x140dd29a6: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x4f;
    *(uint8_t*)0x7fff001fec2e = 0xe2;
    *(uint8_t*)0x7fff001fec2d = 0x25;
    *(uint8_t*)0x7fff001fec2c = 0x6b;
    *(uint8_t*)0x7fff001fec2b = 0xdd;
    *(uint8_t*)0x7fff001fec2a = 0xae;
    *(uint8_t*)0x7fff001fec29 = 0x89;
    *(uint64_t*)0x7fff001fec28 = v11552;

    // 0x140dd29b5: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x140dd29bd: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v11581;

    // 0x140dd2ab4: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0xad;
    *(uint8_t*)0x7fff001fec36 = 0x10;
    *(uint8_t*)0x7fff001fec35 = 0x90;
    *(uint8_t*)0x7fff001fec34 = 0xeb;
    *(uint8_t*)0x7fff001fec33 = 0xe9;
    *(uint8_t*)0x7fff001fec32 = 0xd8;
    *(uint8_t*)0x7fff001fec31 = 0x78;
    *(uint64_t*)0x7fff001fec30 = v11869;

    // 0x140dd2ace: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x5b;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0x6a;
    *(uint8_t*)0x7fff001fecac = 0x99;
    *(uint8_t*)0x7fff001fecab = 0x5f;
    *(uint8_t*)0x7fff001fecaa = 0xa7;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint64_t*)0x7fff001feca8 = v11904;

    // 0x140dd2b19: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x3f;
    *(uint8_t*)0x7fff001fecb6 = 0x96;
    *(uint8_t*)0x7fff001fecb5 = 0xad;
    *(uint8_t*)0x7fff001fecb4 = 0xa3;
    *(uint8_t*)0x7fff001fecb3 = 0xf2;
    *(uint8_t*)0x7fff001fecb2 = 0x3d;
    *(uint8_t*)0x7fff001fecb1 = 0x67;
    *(uint64_t*)0x7fff001fecb0 = v11988;

    // 0x140dd2b2e: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v12010;

    // 0x140dd2b5d: mov ecx, edx
    *(bytes<0>*)<sym> = t846;

    // 0x140dd2b8d: mov ecx, edx
    *(bytes<0>*)<sym> = t847;

    // 0x140dd2bb2: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12171;

    // 0x140dd2bdd: mov ecx, edx
    *(bytes<0>*)<sym> = t848;

    // 0x140dd2bfe: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12263;

    // 0x140dd2c33: mov ecx, edx
    *(bytes<0>*)<sym> = t849;

    // 0x140dd2c51: cmp r15, rax
    *(bytes<0>*)<sym> = t850;

    // 0x140dd2c57: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12379;

    // 0x140dd2c83: mov ecx, edx
    *(bytes<0>*)<sym> = t851;

    // 0x140dd2c92: mov qword ptr [rbp - 0x1f0], r15
    *(uint8_t*)0x7fff001fec47 = t852;
    *(uint8_t*)0x7fff001fec46 = t853;
    *(uint8_t*)0x7fff001fec45 = t854;
    *(uint8_t*)0x7fff001fec44 = t855;
    *(uint8_t*)0x7fff001fec43 = t856;
    *(uint8_t*)0x7fff001fec42 = t857;
    *(uint8_t*)0x7fff001fec41 = t858;
    *(uint64_t*)0x7fff001fec40 = v12448;

    // 0x140dd2cd9: and r8d, r12d
    *(bytes<0>*)<sym> = t859;

    // 0x140dd2cdc: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t860;
    *(uint8_t*)0x7fff001fede6 = t861;
    *(uint8_t*)0x7fff001fede5 = t862;
    *(uint8_t*)0x7fff001fede4 = t863;
    *(uint8_t*)0x7fff001fede3 = t864;
    *(uint8_t*)0x7fff001fede2 = t865;
    *(uint8_t*)0x7fff001fede1 = t866;
    *(uint64_t*)0x7fff001fede0 = v12533;

    // 0x140dd2cee: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = 0x17;
    *(uint8_t*)0x7fff001fec4e = 0x81;
    *(uint8_t*)0x7fff001fec4d = 0x36;
    *(uint8_t*)0x7fff001fec4c = 0x8a;
    *(uint8_t*)0x7fff001fec4b = 0xfe;
    *(uint8_t*)0x7fff001fec4a = 0x7;
    *(uint8_t*)0x7fff001fec49 = 0x3d;
    *(uint64_t*)0x7fff001fec48 = v12562;

    // 0x140dd2d87: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12736;

    // 0x140dd2d8f: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t867;
    *(uint8_t*)0x7fff001feda6 = t868;
    *(uint8_t*)0x7fff001feda5 = t869;
    *(uint8_t*)0x7fff001feda4 = t870;
    *(uint8_t*)0x7fff001feda3 = t871;
    *(uint8_t*)0x7fff001feda2 = t872;
    *(uint8_t*)0x7fff001feda1 = t873;
    *(uint64_t*)0x7fff001feda0 = v12754;

    // 0x140dd2da7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12777;

    // 0x140dd2dbb: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd3549ef8d028231e;

    // 0x140dd2e11: cmp r13, rax
    *(bytes<0>*)<sym> = 0x916ae7b84c2bad28;

    // 0x140dd2e54: cmp r13, rax
    *(bytes<0>*)<sym> = 0x643ef7e5f5ae6395;

    // 0x140dd2e68: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12993;

    // 0x140dd2e9e: mov qword ptr [rbp - 0x1e0], r14
    *(uint8_t*)0x7fff001fec57 = 0x11;
    *(uint8_t*)0x7fff001fec56 = 0xc2;
    *(uint8_t*)0x7fff001fec55 = 0xa7;
    *(uint8_t*)0x7fff001fec54 = 0x79;
    *(uint8_t*)0x7fff001fec53 = 0x13;
    *(uint8_t*)0x7fff001fec52 = 0x37;
    *(uint8_t*)0x7fff001fec51 = 0x44;
    *(uint64_t*)0x7fff001fec50 = v13068;

    // 0x140dd2ef5: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x13;
    *(uint8_t*)0x7fff001fed96 = 0x9a;
    *(uint8_t*)0x7fff001fed95 = 0x59;
    *(uint8_t*)0x7fff001fed94 = 0x2d;
    *(uint8_t*)0x7fff001fed93 = 0x57;
    *(uint8_t*)0x7fff001fed92 = 0xec;
    *(uint8_t*)0x7fff001fed91 = 0x4b;
    *(uint64_t*)0x7fff001fed90 = v13177;

    // 0x140dd2f09: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13213;

    // 0x140dd2f17: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13230;

    // 0x140dd2f32: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13274;

    // 0x140dd2f49: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t874;
    *(uint8_t*)0x7fff001fed1e = t875;
    *(uint8_t*)0x7fff001fed1d = t876;
    *(uint8_t*)0x7fff001fed1c = t877;
    *(uint8_t*)0x7fff001fed1b = t878;
    *(uint8_t*)0x7fff001fed1a = t879;
    *(uint8_t*)0x7fff001fed19 = t880;
    *(uint64_t*)0x7fff001fed18 = v13299;

    // 0x140dd2f98: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd2f9d: cmp r15b, dl
    *(bytes<0>*)<sym> = 0x1e;

    // 0x140dd2fcb: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fed4f = 0x7d;
    *(uint8_t*)0x7fff001fed4e = 0x8;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x7d080000;

    // 0x140dd2fd7: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13520;

    // 0x140dd2fe9: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd2ff1: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x140dd3033: mov dword ptr [rbp - 0xec], r8d
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x140dd3043: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd304b: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140dd3097: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140dd309d: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd30a3: cmp r15b, al
    *(bytes<0>*)<sym> = 0x1e;

    // 0x140dd30ab: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140dd30ec: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140dd3104: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd310c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14036;

    // 0x140dd315c: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x140dd316b: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd3173: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14186;

    // 0x140dd31cf: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v14299;

    // 0x140dd31dd: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14319;

    // 0x140dd31eb: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd31f3: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v14369;

    // 0x140dd3256: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v14502;

    // 0x140dd325d: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd3263: cmp r15b, al
    *(bytes<0>*)<sym> = 0x1e;

    // 0x140dd326c: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v14552;

    // 0x140dd32f2: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9b53658cc371f2fc;

    // 0x140dd32f5: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140dd3335: cmp r13, rax
    *(bytes<0>*)<sym> = 0x698c92f44e76410c;

    // 0x140dd3338: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140dd3375: cmp r10, rax
    *(bytes<0>*)<sym> = 0xde45f7460be2bc9a;

    // 0x140dd3378: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140dd33a8: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd33da: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v15012;

    // 0x140dd33e7: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v15037;

    // 0x140dd33fa: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd3409: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140dd343d: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v15178;

    // 0x140dd3447: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd3457: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140dd3497: mov dword ptr [rbp - 0xc0], r13d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140dd34af: cmp r13b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd34bf: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140dd34f1: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v15474;

    // 0x140dd34f8: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd34fd: cmp r15b, r11b
    *(bytes<0>*)<sym> = 0x1e;

    // 0x140dd3513: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v15533;

    // 0x140dd3552: mov dword ptr [rbp - 0xc], r12d
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x140dd3559: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd356e: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v15663;

    // 0x140dd35c0: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v15778;

    // 0x140dd35c7: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd35cd: cmp r15b, al
    *(bytes<0>*)<sym> = 0x1e;

    // 0x140dd35e3: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15837;

    // 0x140dd3639: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v15959;

    // 0x140dd3640: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd3647: cmp r15b, al
    *(bytes<0>*)<sym> = 0x1e;

    // 0x140dd3662: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16020;

    // 0x140dd37b9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t881;
    *(uint8_t*)0x7fff001fee1e = t882;
    *(uint8_t*)0x7fff001fee1d = t883;
    *(uint8_t*)0x7fff001fee1c = t884;
    *(uint8_t*)0x7fff001fee1b = t885;
    *(uint8_t*)0x7fff001fee1a = t886;
    *(uint8_t*)0x7fff001fee19 = t887;
    *(uint64_t*)0x7fff001fee18 = v16419;

    // 0x140dd37d8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16456;

    // 0x140dd37f9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16498;

    // 0x140dd3807: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16520;

    // 0x140dd3882: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16634;

    // 0x140dd3897: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v16664;

    // 0x140dd38a4: movzx ecx, al
    *(bytes<0>*)<sym> = t888;
    *(bytes<0>*)<sym> = t889;

    // 0x140dd38e6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t890;
    *(uint8_t*)0x7fff001fedfe = t891;
    *(uint8_t*)0x7fff001fedfd = t892;
    *(uint8_t*)0x7fff001fedfc = t893;
    *(uint8_t*)0x7fff001fedfb = t894;
    *(uint8_t*)0x7fff001fedfa = t895;
    *(uint8_t*)0x7fff001fedf9 = t896;
    *(uint64_t*)0x7fff001fedf8 = v16755;

    // 0x140dd3900: movzx ecx, cl
    *(bytes<0>*)<sym> = t897;
    *(bytes<0>*)<sym> = t898;

    // 0x140dd3903: and edx, ecx
    *(bytes<0>*)<sym> = t899;

    // 0x140dd3905: or edx, esi
    *(bytes<0>*)<sym> = t900;

    // 0x140dd3974: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v16417;

    // 0x140dd3982: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t901;
    *(uint8_t*)0x7fff001fedf6 = t902;
    *(uint8_t*)0x7fff001fedf5 = t903;
    *(uint8_t*)0x7fff001fedf4 = t904;
    *(uint8_t*)0x7fff001fedf3 = t905;
    *(uint8_t*)0x7fff001fedf2 = t906;
    *(uint8_t*)0x7fff001fedf1 = t907;
    *(uint64_t*)0x7fff001fedf0 = v16954;

    // 0x140dd39e2: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v17060;

    // 0x140dd3a09: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t908;
    *(uint8_t*)0x7fff001fedc6 = t909;
    *(uint8_t*)0x7fff001fedc5 = t910;
    *(uint8_t*)0x7fff001fedc4 = t911;
    *(uint8_t*)0x7fff001fedc3 = t912;
    *(uint8_t*)0x7fff001fedc2 = t913;
    *(uint8_t*)0x7fff001fedc1 = t914;
    *(uint64_t*)0x7fff001fedc0 = v17095;

    // 0x140dd3ad8: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17361;

    // 0x140dd3adf: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17380;
```
