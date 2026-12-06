# Devirtualized pseudocode — chain bdll_1803b1005

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b1005` |
| seed | `0x1b357bf15388d488` |
| insns_emulated | `3752` |
| expected_insns | `1214` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f1107c8385f009f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1203 |
| raw mem_writes | 6262 |
| stmts after lifting | 2733 |
| constant-only writes before fold | 1192 |
| constant-only writes after fold  | 1192 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 675 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x81e7ae07cd24c47e
   rcx = 0x34f2b5e16b0afe5c
   rdx = 0x57a8e29b34673f76
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef28
   rip = 0x3f1107c8385f00a1
```

## CSE common sub-expressions

```
    t1 = (v3996 - v3989)
    t2 = (v4006 + v3998)
    t3 = (v4052 + v4018)
    t4 = (v4384 ^ v4380)
    t5 = (v4386 * v4380)
    t6 = (v4397 >> 0x3c)
    t7 = (v4406 >> 0x20)
    t8 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
    t9 = (v4415 ^ v4393)
   t10 = (v4431 ^ v4429)
   t11 = (v4435 * v4429)
   t12 = (v4446 >> 0x3c)
   t13 = (v4455 >> 0x20)
   t14 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
   t15 = (v4422 * v4380)
   t16 = (v4464 ^ v4442)
   t17 = (v4475 * v4429)
   t18 = (v4471 ^ v4482)
   t19 = (v4495 ^ v4493)
   t20 = (v4497 * v4493)
   t21 = (v4508 >> 0x3c)
   t22 = (v4517 >> 0x20)
   t23 = (v4519 >> (zext<64>(extract<7:0>(v4510)) & 0x3f))
   t24 = (v4533 ^ v4486)
   t25 = (v4526 ^ v4504)
   t26 = (v4542 * v4493)
   t27 = (v4549 ^ v4482)
   t28 = (v4560 ^ v4553)
   t29 = (v4562 | v4535)
   t30 = concat(0x0, ((v4589 == 1) ? 0x1 : 0x0))
   t31 = (v4597 ^ v4593)
   t32 = (v4599 * v4593)
   t33 = (v4610 >> 0x3c)
   t34 = (v4619 >> 0x20)
   t35 = (v4621 >> (zext<64>(extract<7:0>(v4612)) & 0x3f))
   t36 = (v4628 ^ v4606)
   t37 = (v4635 * v4593)
   t38 = (v4642 ^ v4482)
   t39 = zext<?>(v4665)
   t40 = concat(0x0, ((v4661 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4674)
   t42 = (v4595 ^ v4695)
   t43 = (v4697 * v4695)
   t44 = (v4708 >> 0x3c)
   t45 = (v4717 >> 0x20)
   t46 = (v4719 >> (zext<64>(extract<7:0>(v4710)) & 0x3f))
   t47 = (v4726 ^ v4704)
   t48 = (v4733 * v4695)
   t49 = (v4740 ^ v4482)
   t50 = (v4762 - v4573)
   t51 = (v4772 + v4764)
   t52 = (v4774 * v4682)
   t53 = (v4782 + v4573)
   t54 = (v5098 - v4786)
   t55 = (v4786 + v5119)
   t56 = (v5147 - v5134)
   t57 = zext<?>(v5231)
   t58 = zext<?>(v5234)
   t59 = zext<?>(v5245)
   t60 = zext<?>(v5255)
   t61 = zext<?>(v5264)
   t62 = zext<?>(v5272)
   t63 = zext<?>(v5275)
   t64 = concat(extract<63:16>(v5276), (extract<15:0>(v5275) - (0xffff + zext<?>(v5285))))
   t65 = zext<?>(v5299)
   t66 = concat(extract<63:16>(v5265), (extract<15:0>(v5264) + zext<?>(v5309)))
   t67 = zext<?>(v5323)
   t68 = zext<?>(v5334)
   t69 = zext<?>(v5342)
   t70 = zext<?>(v5345)
   t71 = zext<?>(v5354)
   t72 = (v5364 ^ v5362)
   t73 = (v5368 * v5362)
   t74 = (v5379 >> 0x3c)
   t75 = (v5388 >> 0x20)
   t76 = (v5390 >> (zext<64>(extract<7:0>(v5381)) & 0x3f))
   t77 = (v5397 ^ v5375)
   t78 = (v5355 ^ v5411)
   t79 = (v5413 * v5411)
   t80 = (v5424 >> 0x3c)
   t81 = (v5433 >> 0x20)
   t82 = (v5435 >> (zext<64>(extract<7:0>(v5426)) & 0x3f))
   t83 = (v5404 * v5362)
   t84 = (v5442 ^ v5420)
   t85 = (v5453 * v5411)
   t86 = (v5460 ^ v5449)
   t87 = (v5473 ^ v5471)
   t88 = (v5475 * v5471)
   t89 = (v5486 >> 0x3c)
   t90 = (v5495 >> 0x20)
   t91 = (v5497 >> (zext<64>(extract<7:0>(v5488)) & 0x3f))
   t92 = (v5511 ^ v5464)
   t93 = (v5504 ^ v5482)
   t94 = (v5520 * v5471)
   t95 = (v5527 ^ v5449)
   t96 = (v5538 ^ v5531)
   t97 = (v5549 ^ v5547)
   t98 = (v5551 * v5547)
   t99 = (v5562 >> 0x3c)
  t100 = (v5571 >> 0x20)
  t101 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
  t102 = (v5580 ^ v5558)
  t103 = (v5587 * v5547)
  t104 = (v5594 ^ v5449)
  t105 = (v5605 ^ v5598)
  t106 = zext<?>(v5614)
  t107 = zext<?>(v5622)
  t108 = zext<?>(v5645)
  t109 = concat(0x0, ((v5666 == 0) ? 0x1 : 0x0))
  t110 = zext<?>(v5670)
  t111 = zext<?>(v5689)
  t112 = concat(0x0, ((v5696 == 0) ? 0x1 : 0x0))
  t113 = concat(0x0, ((v5696 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5702)
  t115 = zext<?>(v5710)
  t116 = zext<?>(v5720)
  t117 = zext<?>(v5731)
  t118 = concat(0x0, ((v5750 == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, ((v5771 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v5775)
  t121 = zext<?>(v5783)
  t122 = (v5540 | v5513)
  t123 = zext<?>(v5799)
  t124 = (v5792 | v5607)
  t125 = concat(extract<63:8>(v5800), ~(extract<7:0>(v5799)))
  t126 = concat(0x0, ((v5819 == 0) ? 0x1 : 0x0))
  t127 = zext<?>(v5826)
  t128 = zext<?>(v5829)
  t129 = zext<?>(v5848)
  t130 = zext<?>(v5853)
  t131 = zext<?>(v5871)
  t132 = zext<?>(v5881)
  t133 = zext<?>(v5886)
  t134 = zext<?>(v5895)
  t135 = zext<?>(v5906)
  t136 = zext<?>(v5921)
  t137 = zext<?>(v5931)
  t138 = zext<?>(v5941)
  t139 = zext<?>(v5949)
  t140 = zext<?>(v5958)
  t141 = concat(0x0, ((v5979 == 0) ? 0x1 : 0x0))
  t142 = zext<?>(v5983)
  t143 = concat(0x0, (((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, (extract<15:0>(v5981) + zext<?>(v6010)))
  t145 = concat(0x0, (extract<15:0>(v6006) + zext<?>(v6026)))
  t146 = zext<?>(v6040)
  t147 = zext<?>(v6050)
  t148 = zext<?>(v6053)
  t149 = concat(extract<63:8>(v6054), (extract<7:0>(v6053) ^ 0x1))
  t150 = zext<?>(v6080)
  t151 = zext<?>(v6083)
  t152 = (v6182 * v6091)
  t153 = (v6175 - v4786)
  t154 = (v6188 - v5119)
  t155 = (v6196 - v6184)
  t156 = (v6229 ^ v6225)
  t157 = (v6231 * v6225)
  t158 = (v6242 >> 0x3c)
  t159 = (v6251 >> 0x20)
  t160 = (v6253 >> (zext<64>(extract<7:0>(v6244)) & 0x3f))
  t161 = (v6267 + v6204)
  t162 = (v6212 + v6277)
  t163 = (v6283 + v6281)
  t164 = (v6293 - v6285)
  t165 = (v6260 ^ v6238)
  t166 = (v6303 * v6225)
  t167 = (v6316 ^ v6314)
  t168 = (v6320 * v6314)
  t169 = (v6331 >> 0x3c)
  t170 = (v6340 >> 0x20)
  t171 = (v6342 >> (zext<64>(extract<7:0>(v6333)) & 0x3f))
  t172 = (v6349 ^ v6327)
  t173 = (v6356 * v6314)
  t174 = (v6310 ^ v6363)
  t175 = (v6376 ^ v6374)
  t176 = (v6378 * v6374)
  t177 = (v6389 >> 0x3c)
  t178 = (v6398 >> 0x20)
  t179 = (v6400 >> (zext<64>(extract<7:0>(v6391)) & 0x3f))
  t180 = (v6414 ^ v6367)
  t181 = (v6407 ^ v6385)
  t182 = (v6423 * v6374)
  t183 = (v6430 ^ v6363)
  t184 = (v6441 ^ v6434)
  t185 = (v6443 | v6416)
  t186 = concat(extract<63:8>(v6478), ((v6483 == 1) ? 0x1 : 0x0))
  t187 = (v6489 ^ v6487)
  t188 = (v6491 * v6487)
  t189 = (v6502 >> 0x3c)
  t190 = (v6511 >> 0x20)
  t191 = (v6513 >> (zext<64>(extract<7:0>(v6504)) & 0x3f))
  t192 = concat(extract<63:8>(v6478), 0x0)
  t193 = (v6520 ^ v6498)
  t194 = (v6534 * v6487)
  t195 = (v6541 ^ v6363)
  t196 = concat(0x0, ((v6560 == 1) ? 0x1 : 0x0))
  t197 = (v6318 ^ v6577)
  t198 = (v6579 * v6577)
  t199 = (v6590 >> 0x3c)
  t200 = (v6599 >> 0x20)
  t201 = (v6601 >> (zext<64>(extract<7:0>(v6592)) & 0x3f))
  t202 = (v6608 ^ v6586)
  t203 = (v6615 * v6577)
  t204 = (v6622 ^ v6363)
  t205 = (v6644 - v4786)
  t206 = (v6646 - v5119)
  t207 = (v6654 - v6184)
  t208 = (v6662 - v6277)
  t209 = (v6686 + v6678)
  t210 = (v6696 + v3257)
  t211 = (v6698 + v6281)
  t212 = (v6724 + v6722)
  t213 = (v6782 | v4675)
  t214 = (v6774 * v6784)
  t215 = (v6772 + v6791)
  t216 = zext<?>(v6807)
  t217 = zext<?>(v6815)
  t218 = concat(0x0, ((v6836 == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, (((~(v6853) & ~(v6857)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v6861)
  t221 = zext<?>(v6864)
  t222 = (v6873 << 0x17)
  t223 = (v6816 | v6875)
  t224 = zext<?>(v6893)
  t225 = zext<?>(v6902)
  t226 = zext<?>(v6910)
  t227 = zext<?>(v6923)
  t228 = zext<?>(v6932)
  t229 = zext<?>(v6949)
  t230 = concat(0x0, ((v6956 == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v6960)
  t232 = concat(0x0, (((~(v6977) & ~(v6981)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v6992)
  t234 = concat(0x0, ((v6999 == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v7003)
  t236 = zext<?>(v7011)
  t237 = zext<?>(v7019)
  t238 = (v7028 & v6882)
  t239 = (v7020 << 0x2e)
  t240 = (v7030 | v7037)
  t241 = (v7051 * v7044)
  t242 = (v7044 - v6797)
  t243 = (v7053 - v7057)
  t244 = (v7081 - v7057)
  t245 = (v7057 + v7069)
  t246 = (v7073 - v7069)
  t247 = (v7107 + v7069)
  t248 = (v7083 - v7069)
  t249 = (v7099 * v7125)
  t250 = (v7091 + v7127)
  t251 = (v7109 + v7127)
  t252 = (v7117 - v7127)
  t253 = -(v7139)
  t254 = (v7131 + v7165)
  t255 = (v7147 - v7165)
  t256 = (v7210 & v7206)
  t257 = (0x28 + v7208)
  t258 = (v7219 & v7206)
  t259 = (v7208 >> 0x22)
  t260 = zext<?>(v7256)
  t261 = (v7257 << 0x22)
  t262 = (v7276 | v7221)
  t263 = (v7311 - v7283)
  t264 = (v7313 * v6795)
  t265 = -(v7283)
  t266 = (v7351 - v7332)
  t267 = (v7332 + v7283)
  t268 = (v7390 - v7367)
  t269 = (v7400 - v7367)
  t270 = (v7367 + v7386)
  t271 = (v7392 - v7386)
  t272 = (v7402 - v7386)
  t273 = (v7428 * v7412)
  t274 = (v7410 + v7430)
  t275 = (v7420 - v7430)
  t276 = (v7412 - v7430)
  t277 = (v7434 + v7460)
  t278 = (v7458 - v7460)
  t279 = (v7505 - v7507)
  t280 = (v7509 * v6795)
  t281 = -(v7507)
  t282 = (v7517 + v7507)
  t283 = (v7523 - v7517)
  t284 = (v7545 * v7547)
  t285 = (v7549 - v7531)
  t286 = (v7561 + v7563)
  t287 = (v7563 - v7531)
  t288 = (v7547 - v7531)
  t289 = (v7531 + v7541)
  t290 = (v7553 - v7541)
  t291 = (v7573 - v7541)
  t292 = (v7581 - v7541)
  t293 = (v7591 * v7615)
  t294 = (v7589 + v7617)
  t295 = (v7599 - v7617)
  t296 = (v7607 - v7617)
  t297 = (v7621 + v7645)
  t298 = (v7637 - v7645)
  t299 = (v7706 * v7688)
  t300 = (v7714 - v7702)
  t301 = (v7722 * v7615)
  t302 = (v7730 + v7702)
  t303 = -(v7734)
  t304 = (v7776 + v7742)
  t305 = (v7565 + v7811)
  t306 = (v7894 | v7901)
  t307 = (v7903 * v7815)
  t308 = (v7916 + v7910)
  t309 = (v7712 - v7949)
  t310 = (v7964 + v7956)
  t311 = (v7974 * v7966)
  t312 = zext<?>(v8005)
  t313 = -(v8015)
  t314 = zext<?>(v8026)
  t315 = (v8027 | v8029)
  t316 = (v8031 * v8017)
  t317 = (v8038 + v8015)
  t318 = (v8061 - v8063)
  t319 = (v8065 * v8073)
  t320 = (v8063 + v8075)
  t321 = (v8087 - v8079)
  t322 = (v8097 + v8089)
  t323 = (v8099 + v7976)
  t324 = (v8107 + v7949)
  t325 = (v8127 * v8125)
  t326 = (v8129 - v8079)
  t327 = (v8139 - v8135)
  t328 = (v8155 + v8147)
  t329 = (v8079 + v8135)
  t330 = (v8135 + v8075)
  t331 = (v8157 * v7615)
  t332 = (v8165 + v8181)
  t333 = (v8173 + v8181)
  t334 = -(v8193)
  t335 = (v8209 + v8185)
  t336 = (v8234 - v8232)
  t337 = (v8236 * v8073)
  t338 = -(v8232)
  t339 = (v8252 - v8244)
  t340 = (v8268 + v8244)
  t341 = (v8299 * v4675)
  t342 = (v8232 + v8274)
  t343 = -(v8274)
  t344 = (v8357 | v7615)
  t345 = (v8448 * v7615)
  t346 = (v8293 - v8307)
  t347 = (v8468 + v8460)
  t348 = (v8460 - v8478)
  t349 = (v8490 + v8482)
  t350 = (v8492 * v7615)
  t351 = (v7615 | v8504)
  t352 = (v8506 * v8341)
  t353 = (v8513 + v8322)
  t354 = (v8538 - v8349)
  t355 = (v8548 + v8540)
  t356 = (v8371 * v8550)
  t357 = (v8564 + v8558)
  t358 = (v8438 + v6626)
  t359 = (v8430 + v8456)
  t360 = (v8653 - v8456)
  t361 = (v8677 - v8661)
  t362 = (v8701 + v8693)
  t363 = (v8719 + v8711)
  t364 = (v8754 - v8756)
  t365 = (v8756 + v8766)
  t366 = (v8872 + v8776)
  t367 = (v8482 - v8500)
  t368 = (v8919 + v8911)
  t369 = (v8911 - v8929)
  t370 = (v8941 + v8933)
  t371 = (v8963 + v8955)
  t372 = (v8977 + v8307)
  t373 = (v8985 + v8478)
  t374 = (v8993 + v8500)
  t375 = (v9001 + v8929)
  t376 = (v9033 + v9025)
  t377 = (v9035 + v6749)
  t378 = (v9083 * v9263)
  t379 = (v9269 >> 0x20)
  t380 = (v9278 >> 0x3c)
  t381 = (v9271 >> (zext<64>(extract<7:0>(v9280)) & 0x3f))
  t382 = (v9287 ^ v9265)
  t383 = (v9296 * v9263)
  t384 = (v9303 ^ v9259)
  t385 = (v9348 * v9307)
  t386 = (v9354 ^ v9350)
  t387 = extract<63:0>(bvsdiv(0x0, sext<?>(v9356)))
  t388 = extract<63:0>(bvsmod(0x0, sext<?>(v9356)))
  t389 = (v9371 * v9307)
  t390 = (v9377 ^ v9373)
  t391 = (v9386 >> (zext<64>(extract<7:0>(v9379)) & 0x3f))
  t392 = (v9368 + v9379)
  t393 = (v9397 * v9307)
  t394 = (v9403 ^ v9399)
  t395 = (v9412 - v9388)
  t396 = (v9388 + v9368)
  t397 = (((v9432 | v9436) == 1) ? v9395 : v9422)
  t398 = (((~(v9453) & ~(v9457)) == 1) ? v9405 : v9449)
  t399 = (v9356 * v9459)
  t400 = (v9476 * v9307)
  t401 = (v9482 ^ v9259)
  t402 = (v9484 ^ v9478)
  t403 = (v9498 * v9307)
  t404 = (v9504 - v9500)
  t405 = extract<63:56>(v2059)
  t406 = extract<55:48>(v2059)
  t407 = extract<47:40>(v2059)
  t408 = extract<39:32>(v2059)
  t409 = extract<31:24>(v2059)
  t410 = extract<23:16>(v2059)
  t411 = extract<15:8>(v2059)
  t412 = extract<63:56>(v2050)
  t413 = extract<55:48>(v2050)
  t414 = extract<47:40>(v2050)
  t415 = extract<39:32>(v2050)
  t416 = extract<31:24>(v2050)
  t417 = extract<23:16>(v2050)
  t418 = extract<15:8>(v2050)
  t419 = extract<63:56>(v2056)
  t420 = extract<55:48>(v2056)
  t421 = extract<47:40>(v2056)
  t422 = extract<39:32>(v2056)
  t423 = extract<31:24>(v2056)
  t424 = extract<23:16>(v2056)
  t425 = extract<15:8>(v2056)
  t426 = extract<63:56>(v2048)
  t427 = extract<55:48>(v2048)
  t428 = extract<47:40>(v2048)
  t429 = extract<39:32>(v2048)
  t430 = extract<31:24>(v2048)
  t431 = extract<23:16>(v2048)
  t432 = extract<15:8>(v2048)
  t433 = extract<63:56>(v2049)
  t434 = extract<55:48>(v2049)
  t435 = extract<47:40>(v2049)
  t436 = extract<39:32>(v2049)
  t437 = extract<31:24>(v2049)
  t438 = extract<23:16>(v2049)
  t439 = extract<15:8>(v2049)
  t440 = extract<63:56>(v2055)
  t441 = extract<55:48>(v2055)
  t442 = extract<47:40>(v2055)
  t443 = extract<39:32>(v2055)
  t444 = extract<31:24>(v2055)
  t445 = extract<23:16>(v2055)
  t446 = extract<15:8>(v2055)
  t447 = extract<63:56>(v2054)
  t448 = extract<55:48>(v2054)
  t449 = extract<47:40>(v2054)
  t450 = extract<39:32>(v2054)
  t451 = extract<31:24>(v2054)
  t452 = extract<23:16>(v2054)
  t453 = extract<15:8>(v2054)
  t454 = extract<63:56>(v2051)
  t455 = extract<55:48>(v2051)
  t456 = extract<47:40>(v2051)
  t457 = extract<39:32>(v2051)
  t458 = extract<31:24>(v2051)
  t459 = extract<23:16>(v2051)
  t460 = extract<15:8>(v2051)
  t461 = extract<63:56>(v2247)
  t462 = extract<55:48>(v2247)
  t463 = extract<47:40>(v2247)
  t464 = extract<39:32>(v2247)
  t465 = extract<31:24>(v2247)
  t466 = extract<23:16>(v2247)
  t467 = extract<15:8>(v2247)
  t468 = extract<63:56>(v2058)
  t469 = extract<55:48>(v2058)
  t470 = extract<47:40>(v2058)
  t471 = extract<39:32>(v2058)
  t472 = extract<31:24>(v2058)
  t473 = extract<23:16>(v2058)
  t474 = extract<15:8>(v2058)
  t475 = extract<63:56>(v2053)
  t476 = extract<55:48>(v2053)
  t477 = extract<47:40>(v2053)
  t478 = extract<39:32>(v2053)
  t479 = extract<31:24>(v2053)
  t480 = extract<23:16>(v2053)
  t481 = extract<15:8>(v2053)
  t482 = extract<63:56>(v2057)
  t483 = extract<55:48>(v2057)
  t484 = extract<47:40>(v2057)
  t485 = extract<39:32>(v2057)
  t486 = extract<31:24>(v2057)
  t487 = extract<23:16>(v2057)
  t488 = extract<15:8>(v2057)
  t489 = extract<63:56>(v3270)
  t490 = extract<55:48>(v3270)
  t491 = extract<47:40>(v3270)
  t492 = extract<39:32>(v3270)
  t493 = extract<31:24>(v3270)
  t494 = extract<23:16>(v3270)
  t495 = extract<15:8>(v3270)
  t496 = extract<63:56>(v3296)
  t497 = extract<55:48>(v3296)
  t498 = extract<47:40>(v3296)
  t499 = extract<39:32>(v3296)
  t500 = extract<31:24>(v3296)
  t501 = extract<23:16>(v3296)
  t502 = extract<15:8>(v3296)
  t503 = extract<63:56>(v3309)
  t504 = extract<55:48>(v3309)
  t505 = extract<47:40>(v3309)
  t506 = extract<39:32>(v3309)
  t507 = extract<31:24>(v3309)
  t508 = extract<23:16>(v3309)
  t509 = extract<15:8>(v3309)
  t510 = extract<63:56>(v3335)
  t511 = extract<55:48>(v3335)
  t512 = extract<47:40>(v3335)
  t513 = extract<39:32>(v3335)
  t514 = extract<31:24>(v3335)
  t515 = extract<23:16>(v3335)
  t516 = extract<15:8>(v3335)
  t517 = extract<63:56>(v3348)
  t518 = extract<55:48>(v3348)
  t519 = extract<47:40>(v3348)
  t520 = extract<39:32>(v3348)
  t521 = extract<31:24>(v3348)
  t522 = extract<23:16>(v3348)
  t523 = extract<15:8>(v3348)
  t524 = extract<63:56>(v3361)
  t525 = extract<55:48>(v3361)
  t526 = extract<47:40>(v3361)
  t527 = extract<39:32>(v3361)
  t528 = extract<31:24>(v3361)
  t529 = extract<23:16>(v3361)
  t530 = extract<15:8>(v3361)
  t531 = extract<63:56>(v3374)
  t532 = extract<55:48>(v3374)
  t533 = extract<47:40>(v3374)
  t534 = extract<39:32>(v3374)
  t535 = extract<31:24>(v3374)
  t536 = extract<23:16>(v3374)
  t537 = extract<15:8>(v3374)
  t538 = extract<63:56>(v3400)
  t539 = extract<55:48>(v3400)
  t540 = extract<47:40>(v3400)
  t541 = extract<39:32>(v3400)
  t542 = extract<31:24>(v3400)
  t543 = extract<23:16>(v3400)
  t544 = extract<15:8>(v3400)
  t545 = extract<63:56>(v3413)
  t546 = extract<55:48>(v3413)
  t547 = extract<47:40>(v3413)
  t548 = extract<39:32>(v3413)
  t549 = extract<31:24>(v3413)
  t550 = extract<23:16>(v3413)
  t551 = extract<15:8>(v3413)
  t552 = extract<63:56>(v4056)
  t553 = extract<55:48>(v4056)
  t554 = extract<47:40>(v4056)
  t555 = extract<39:32>(v4056)
  t556 = extract<31:24>(v4056)
  t557 = extract<23:16>(v4056)
  t558 = extract<15:8>(v4056)
  t559 = (v4646 - v4653)
  t560 = extract<31:0>(v4056)
  t561 = (extract<31:0>(v4672) & extract<31:0>(v4591))
  t562 = extract<63:56>(v4675)
  t563 = extract<55:48>(v4675)
  t564 = extract<47:40>(v4675)
  t565 = extract<39:32>(v4675)
  t566 = extract<31:24>(v4674)
  t567 = extract<23:16>(v4674)
  t568 = extract<15:8>(v4674)
  t569 = extract<63:56>(v4744)
  t570 = extract<55:48>(v4744)
  t571 = extract<47:40>(v4744)
  t572 = extract<39:32>(v4744)
  t573 = extract<31:24>(v4744)
  t574 = extract<23:16>(v4744)
  t575 = extract<15:8>(v4744)
  t576 = extract<63:56>(v4786)
  t577 = extract<55:48>(v4786)
  t578 = extract<47:40>(v4786)
  t579 = extract<39:32>(v4786)
  t580 = extract<31:24>(v4786)
  t581 = extract<23:16>(v4786)
  t582 = extract<15:8>(v4786)
  t583 = extract<63:56>(v5119)
  t584 = extract<55:48>(v5119)
  t585 = extract<47:40>(v5119)
  t586 = extract<39:32>(v5119)
  t587 = extract<31:24>(v5119)
  t588 = extract<23:16>(v5119)
  t589 = extract<15:8>(v5119)
  t590 = extract<63:56>(v5134)
  t591 = extract<55:48>(v5134)
  t592 = extract<47:40>(v5134)
  t593 = extract<39:32>(v5134)
  t594 = extract<31:24>(v5134)
  t595 = extract<23:16>(v5134)
  t596 = extract<15:8>(v5134)
  t597 = extract<63:56>(v5149)
  t598 = extract<55:48>(v5149)
  t599 = extract<47:40>(v5149)
  t600 = extract<39:32>(v5149)
  t601 = extract<31:24>(v5149)
  t602 = extract<23:16>(v5149)
  t603 = extract<15:8>(v5149)
  t604 = extract<63:56>(v4668)
  t605 = extract<55:48>(v4668)
  t606 = extract<47:40>(v4668)
  t607 = extract<39:32>(v4668)
  t608 = extract<31:24>(v4668)
  t609 = extract<23:16>(v4668)
  t610 = extract<15:8>(v4668)
  t611 = extract<31:0>(v4668)
  t612 = -(v5231)
  t613 = (v5234 & 0xfffff)
  t614 = (v4665 - extract<31:0>(v4668))
  t615 = (v4665 >> 0x14)
  t616 = (v5272 >> 0x14)
  t617 = (v5245 - 0x1)
  t618 = (v5255 & 0xfffff)
  t619 = (v5299 - v5245)
  t620 = (extract<31:0>(v5315) - extract<31:0>(v5291))
  t621 = (v5323 << 0x14)
  t622 = extract<31:0>((v5335 + v5300))
  t623 = (v5342 + 0x7f8024)
  t624 = (v5334 | v5299)
  t625 = (v5323 & 0xff8)
  t626 = (v5614 >> 0x3)
  t627 = extract<63:56>(v5366)
  t628 = extract<55:48>(v5366)
  t629 = extract<47:40>(v5366)
  t630 = extract<39:32>(v5366)
  t631 = extract<31:24>(v5354)
  t632 = extract<23:16>(v5354)
  t633 = extract<15:8>(v5354)
  t634 = -(v5354)
  t635 = (v5645 & 0x7fffff)
  t636 = extract<31:0>((v5668 + v5623))
  t637 = -(v5670)
  t638 = (extract<31:0>(v5700) & extract<31:0>(v5668))
  t639 = (v5702 | extract<31:0>(v5698))
  t640 = (0x7fdc - v5354)
  t641 = (v5720 & 0x7fffff)
  t642 = (v5731 - 0x7fdc)
  t643 = (extract<31:0>(v5756) - v5670)
  t644 = (extract<31:0>(v5773) & extract<31:0>(v5756))
  t645 = (v5775 - v5710)
  t646 = (v5783 >> 0x11)
  t647 = ~(extract<7:0>(v5799))
  t648 = zext<?>(v5825)
  t649 = (v5826 & extract<31:0>(v5823))
  t650 = extract<63:56>(v5830)
  t651 = extract<55:48>(v5830)
  t652 = extract<47:40>(v5830)
  t653 = extract<39:32>(v5830)
  t654 = extract<31:24>(v5829)
  t655 = extract<23:16>(v5829)
  t656 = extract<15:8>(v5829)
  t657 = (v5345 * v5829)
  t658 = extract<31:0>((0x803f + v5849))
  t659 = extract<63:56>(v5849)
  t660 = extract<55:48>(v5849)
  t661 = extract<47:40>(v5849)
  t662 = extract<39:32>(v5849)
  t663 = extract<31:24>(v5848)
  t664 = extract<23:16>(v5848)
  t665 = extract<15:8>(v5848)
  t666 = (v5853 | 0xffc0)
  t667 = extract<31:0>((0x17fff + v5849))
  t668 = (v5881 - v5871)
  t669 = (v5871 - v5853)
  t670 = (v5853 & 0x7fffff)
  t671 = extract<31:24>(v5906)
  t672 = extract<23:16>(v5906)
  t673 = extract<15:8>(v5906)
  t674 = extract<7:0>(v5906)
  t675 = (v5853 & 0xfffff)
  t676 = (v5881 & 0xfffff)
  t677 = (v5895 & 0xfffff)
  t678 = (v5895 + 0xf0241)
  t679 = (v5949 & 0xfffff)
  t680 = (v5941 - 0xffc0)
  t681 = (0xfffff & v5886)
  t682 = (v5983 - v5931)
  t683 = (v5931 - v5921)
  t684 = (v5958 - 0x201)
  t685 = (extract<31:0>(v6032) - extract<31:0>(v6016))
  t686 = extract<15:0>(v6040)
  t687 = zext<?>(v6049)
  t688 = (v6050 >> 0xf)
  t689 = extract<63:56>(v6054)
  t690 = extract<55:48>(v6054)
  t691 = extract<47:40>(v6054)
  t692 = extract<39:32>(v6054)
  t693 = extract<31:24>(v6053)
  t694 = extract<23:16>(v6053)
  t695 = extract<15:8>(v6053)
  t696 = (extract<7:0>(v6053) ^ 0x1)
  t697 = zext<?>(v6079)
  t698 = (v6080 & 0x1)
  t699 = extract<63:56>(v6084)
  t700 = extract<55:48>(v6084)
  t701 = extract<47:40>(v6084)
  t702 = extract<39:32>(v6084)
  t703 = extract<31:24>(v6083)
  t704 = extract<23:16>(v6083)
  t705 = extract<15:8>(v6083)
  t706 = extract<63:56>(v6184)
  t707 = extract<55:48>(v6184)
  t708 = extract<47:40>(v6184)
  t709 = extract<39:32>(v6184)
  t710 = extract<31:24>(v6184)
  t711 = extract<23:16>(v6184)
  t712 = extract<15:8>(v6184)
  t713 = (v6545 - v6552)
  t714 = extract<63:56>(v6626)
  t715 = extract<55:48>(v6626)
  t716 = extract<47:40>(v6626)
  t717 = extract<39:32>(v6626)
  t718 = extract<31:24>(v6626)
  t719 = extract<23:16>(v6626)
  t720 = extract<15:8>(v6626)
  t721 = extract<63:56>(v6749)
  t722 = extract<55:48>(v6749)
  t723 = extract<47:40>(v6749)
  t724 = extract<39:32>(v6749)
  t725 = extract<31:24>(v6749)
  t726 = extract<23:16>(v6749)
  t727 = extract<15:8>(v6749)
  t728 = (v5881 & 0x7fffff)
  t729 = (v5886 & 0x7fffff)
  t730 = (v6807 - 0xffc0)
  t731 = (v6815 - v6807)
  t732 = extract<31:0>(v6842)
  t733 = (v6861 - extract<31:0>(v6859))
  t734 = (v5848 + 0x7fdc)
  t735 = (v6893 & 0x7fffff)
  t736 = (v5622 * v5829)
  t737 = (v5906 - v6902)
  t738 = (v6910 + zext<?>(v6917))
  t739 = (v6923 & 0x1ff)
  t740 = (v6932 + extract<31:0>(v6842))
  t741 = (extract<31:0>(v6958) & extract<31:0>(v6842))
  t742 = (v6864 - v6949)
  t743 = (v6932 + extract<31:0>(v6859))
  t744 = (extract<31:0>(v7001) & extract<31:0>(v6859))
  t745 = (v7003 | extract<31:0>(v6983))
  t746 = (v6960 - v7011)
  t747 = (v7221 - v7212)
  t748 = extract<63:56>(v6757)
  t749 = extract<55:48>(v6757)
  t750 = extract<47:40>(v6757)
  t751 = extract<39:32>(v6757)
  t752 = extract<31:24>(v6757)
  t753 = extract<23:16>(v6757)
  t754 = extract<15:8>(v6757)
  t755 = (extract<31:0>(v7228) + zext<?>(v7237))
  t756 = extract<63:56>(v7198)
  t757 = extract<55:48>(v7198)
  t758 = extract<47:40>(v7198)
  t759 = extract<39:32>(v7198)
  t760 = extract<31:24>(v7198)
  t761 = extract<23:16>(v7198)
  t762 = extract<15:8>(v7198)
  t763 = extract<63:56>(v6795)
  t764 = extract<55:48>(v6795)
  t765 = extract<47:40>(v6795)
  t766 = extract<39:32>(v6795)
  t767 = extract<31:24>(v6795)
  t768 = extract<23:16>(v6795)
  t769 = extract<15:8>(v6795)
  t770 = extract<63:56>(v7283)
  t771 = extract<55:48>(v7283)
  t772 = extract<47:40>(v7283)
  t773 = extract<39:32>(v7283)
  t774 = extract<31:24>(v7283)
  t775 = extract<23:16>(v7283)
  t776 = extract<15:8>(v7283)
  t777 = extract<63:56>(v7486)
  t778 = extract<55:48>(v7486)
  t779 = extract<47:40>(v7486)
  t780 = extract<39:32>(v7486)
  t781 = extract<31:24>(v7486)
  t782 = extract<23:16>(v7486)
  t783 = extract<15:8>(v7486)
  t784 = extract<63:56>(v7669)
  t785 = extract<55:48>(v7669)
  t786 = extract<47:40>(v7669)
  t787 = extract<39:32>(v7669)
  t788 = extract<31:24>(v7669)
  t789 = extract<23:16>(v7669)
  t790 = extract<15:8>(v7669)
  t791 = extract<63:56>(v7780)
  t792 = extract<55:48>(v7780)
  t793 = extract<47:40>(v7780)
  t794 = extract<39:32>(v7780)
  t795 = extract<31:24>(v7780)
  t796 = extract<23:16>(v7780)
  t797 = extract<15:8>(v7780)
  t798 = extract<63:56>(v7924)
  t799 = extract<55:48>(v7924)
  t800 = extract<47:40>(v7924)
  t801 = extract<39:32>(v7924)
  t802 = extract<31:24>(v7924)
  t803 = extract<23:16>(v7924)
  t804 = extract<15:8>(v7924)
  t805 = (0x6 & v6053)
  t806 = extract<7:0>(v8005)
  t807 = zext<?>(v8025)
  t808 = extract<63:56>(v8042)
  t809 = extract<55:48>(v8042)
  t810 = extract<47:40>(v8042)
  t811 = extract<39:32>(v8042)
  t812 = extract<31:24>(v8042)
  t813 = extract<23:16>(v8042)
  t814 = extract<15:8>(v8042)
  t815 = extract<63:56>(v8213)
  t816 = extract<55:48>(v8213)
  t817 = extract<47:40>(v8213)
  t818 = extract<39:32>(v8213)
  t819 = extract<31:24>(v8213)
  t820 = extract<23:16>(v8213)
  t821 = extract<15:8>(v8213)
  t822 = extract<63:56>(v8307)
  t823 = extract<55:48>(v8307)
  t824 = extract<47:40>(v8307)
  t825 = extract<39:32>(v8307)
  t826 = extract<31:24>(v8307)
  t827 = extract<23:16>(v8307)
  t828 = extract<15:8>(v8307)
  t829 = extract<63:56>(v8322)
  t830 = extract<55:48>(v8322)
  t831 = extract<47:40>(v8322)
  t832 = extract<39:32>(v8322)
  t833 = extract<31:24>(v8322)
  t834 = extract<23:16>(v8322)
  t835 = extract<15:8>(v8322)
  t836 = extract<63:56>(v8517)
  t837 = extract<55:48>(v8517)
  t838 = extract<47:40>(v8517)
  t839 = extract<39:32>(v8517)
  t840 = extract<31:24>(v8517)
  t841 = extract<23:16>(v8517)
  t842 = extract<15:8>(v8517)
  t843 = extract<63:56>(v8572)
  t844 = extract<55:48>(v8572)
  t845 = extract<47:40>(v8572)
  t846 = extract<39:32>(v8572)
  t847 = extract<31:24>(v8572)
  t848 = extract<23:16>(v8572)
  t849 = extract<15:8>(v8572)
  t850 = extract<63:56>(v8638)
  t851 = extract<55:48>(v8638)
  t852 = extract<47:40>(v8638)
  t853 = extract<39:32>(v8638)
  t854 = extract<31:24>(v8638)
  t855 = extract<23:16>(v8638)
  t856 = extract<15:8>(v8638)
  t857 = extract<63:56>(v8735)
  t858 = extract<55:48>(v8735)
  t859 = extract<47:40>(v8735)
  t860 = extract<39:32>(v8735)
  t861 = extract<31:24>(v8735)
  t862 = extract<23:16>(v8735)
  t863 = extract<15:8>(v8735)
  t864 = extract<63:56>(v8886)
  t865 = extract<55:48>(v8886)
  t866 = extract<47:40>(v8886)
  t867 = extract<39:32>(v8886)
  t868 = extract<31:24>(v8886)
  t869 = extract<23:16>(v8886)
  t870 = extract<15:8>(v8886)
  t871 = extract<63:56>(v9099)
  t872 = extract<55:48>(v9099)
  t873 = extract<47:40>(v9099)
  t874 = extract<39:32>(v9099)
  t875 = extract<31:24>(v9099)
  t876 = extract<23:16>(v9099)
  t877 = extract<15:8>(v9099)
  t878 = extract<63:56>(v9103)
  t879 = extract<55:48>(v9103)
  t880 = extract<47:40>(v9103)
  t881 = extract<39:32>(v9103)
  t882 = extract<31:24>(v9103)
  t883 = extract<23:16>(v9103)
  t884 = extract<15:8>(v9103)
  t885 = extract<63:56>(v9123)
  t886 = extract<55:48>(v9123)
  t887 = extract<47:40>(v9123)
  t888 = extract<39:32>(v9123)
  t889 = extract<31:24>(v9123)
  t890 = extract<23:16>(v9123)
  t891 = extract<15:8>(v9123)
  t892 = extract<63:56>(v9119)
  t893 = extract<55:48>(v9119)
  t894 = extract<47:40>(v9119)
  t895 = extract<39:32>(v9119)
  t896 = extract<31:24>(v9119)
  t897 = extract<23:16>(v9119)
  t898 = extract<15:8>(v9119)
  t899 = extract<63:56>(v9077)
  t900 = extract<55:48>(v9077)
  t901 = extract<47:40>(v9077)
  t902 = extract<39:32>(v9077)
  t903 = extract<31:24>(v9077)
  t904 = extract<23:16>(v9077)
  t905 = extract<15:8>(v9077)
  t906 = extract<63:56>(v9133)
  t907 = extract<55:48>(v9133)
  t908 = extract<47:40>(v9133)
  t909 = extract<39:32>(v9133)
  t910 = extract<31:24>(v9133)
  t911 = extract<23:16>(v9133)
  t912 = extract<15:8>(v9133)
  t913 = extract<63:56>(v9111)
  t914 = extract<55:48>(v9111)
  t915 = extract<47:40>(v9111)
  t916 = extract<39:32>(v9111)
  t917 = extract<31:24>(v9111)
  t918 = extract<23:16>(v9111)
  t919 = extract<15:8>(v9111)
  t920 = (v9422 - v9395)
  t921 = extract<63:56>(v9395)
  t922 = extract<55:48>(v9395)
  t923 = extract<47:40>(v9395)
  t924 = extract<39:32>(v9395)
  t925 = extract<31:24>(v9395)
  t926 = extract<23:16>(v9395)
  t927 = extract<15:8>(v9395)
  t928 = (v9368 - v9414)
  t929 = extract<63:56>(v9459)
  t930 = extract<55:48>(v9459)
  t931 = extract<47:40>(v9459)
  t932 = extract<39:32>(v9459)
  t933 = extract<31:24>(v9459)
  t934 = extract<23:16>(v9459)
  t935 = extract<15:8>(v9459)
  t936 = extract<7:0>(v9500)
  t937 = (0x2 * extract<7:0>(v9500))
  t938 = (0x3 * extract<7:0>(v9500))
  t939 = (0x4 * extract<7:0>(v9500))
  t940 = (0x5 * extract<7:0>(v9500))
  t941 = (0x6 * extract<7:0>(v9500))
  t942 = (0x7 * extract<7:0>(v9500))
  t943 = (0x8 * extract<7:0>(v9500))
  t944 = (0x9 * extract<7:0>(v9500))
  t945 = (0xa * extract<7:0>(v9500))
  t946 = (0xb * extract<7:0>(v9500))
  t947 = (0xc * extract<7:0>(v9500))
  t948 = (0xd * extract<7:0>(v9500))
  t949 = (0xe * extract<7:0>(v9500))
  t950 = (0xf * extract<7:0>(v9500))
  t951 = (0x10 * extract<7:0>(v9500))
  t952 = (0x11 * extract<7:0>(v9500))
  t953 = (0x12 * extract<7:0>(v9500))
  t954 = (0x13 * extract<7:0>(v9500))
  t955 = (0x14 * extract<7:0>(v9500))
  t956 = (0x15 * extract<7:0>(v9500))
  t957 = (0x16 * extract<7:0>(v9500))
  t958 = (0x17 * extract<7:0>(v9500))
  t959 = (0x18 * extract<7:0>(v9500))
  t960 = (0x19 * extract<7:0>(v9500))
  t961 = (0x1a * extract<7:0>(v9500))
  t962 = (0x1b * extract<7:0>(v9500))
  t963 = (0x1c * extract<7:0>(v9500))
  t964 = (0x1d * extract<7:0>(v9500))
  t965 = (0x1e * extract<7:0>(v9500))
  t966 = (0x1f * extract<7:0>(v9500))
  t967 = (0x20 * extract<7:0>(v9500))
  t968 = (0x21 * extract<7:0>(v9500))
  t969 = (0x22 * extract<7:0>(v9500))
  t970 = (0x23 * extract<7:0>(v9500))
  t971 = (0x24 * extract<7:0>(v9500))
  t972 = (0x25 * extract<7:0>(v9500))
  t973 = (0x26 * extract<7:0>(v9500))
  t974 = (0x27 * extract<7:0>(v9500))
  t975 = (0x28 * extract<7:0>(v9500))
  t976 = (0x29 * extract<7:0>(v9500))
  t977 = (0x2a * extract<7:0>(v9500))
  t978 = (0x2b * extract<7:0>(v9500))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18104e24a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180805b4e: mov rbp, rsp
    rbp = v2770;

    // 0x180805b58: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x180805b60: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180805b6f: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180805baf: mov r8, rdx
    r8 = v2849;

    // 0x180805bb2: xor r8, rdi
    r8 = v2851;

    // 0x180805bb9: mov rcx, r8
    rcx = v2862;

    // 0x180805bc0: mov r14, r8
    r14 = v2862;

    // 0x180805bde: mov r8, rdx
    r8 = v2849;

    // 0x180805be1: xor r8, rdi
    r8 = v2910;

    // 0x180805be8: mov rcx, r8
    rcx = v2921;

    // 0x180805bef: mov r9, r8
    r9 = v2921;

    // 0x180805c1a: mov r9, rdx
    r9 = v2849;

    // 0x180805c1d: xor r9, rdi
    r9 = v2977;

    // 0x180805c24: mov rcx, r9
    rcx = v2988;

    // 0x180805c2b: mov r10, r9
    r10 = v2988;

    // 0x180805c4e: or rcx, r8
    rcx = v2970;

    // 0x180805c5f: mov r9, rdx
    r9 = v2849;

    // 0x180805c62: xor r9, r8
    r9 = v3060;

    // 0x180805c69: mov rcx, r9
    rcx = v3071;

    // 0x180805c70: mov r10, r9
    r10 = v3071;

    // 0x180805c77: shr r10, cl
    r10 = v3086;

    // 0x180805ca7: imul rsi, r8
    rsi = v2891;

    // 0x180805cef: imul rcx, rax
    rcx = v3237;

    // 0x180805cf3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180805cfb: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180805d07: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180805d13: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180805d1f: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180805d3d: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180805d4c: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180805d58: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180805d67: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180805d82: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180805d8e: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180805db7: mov rsi, r15
    rsi = v2792;

    // 0x180805dc1: mov r9, rbx
    r9 = v2847;

    // 0x180805dce: mov rax, r11
    rax = v2807;

    // 0x180805df8: mov rcx, r9
    rcx = v3541;

    // 0x180805e1c: mov rdi, rdx
    rdi = v2849;

    // 0x180805e1f: mov r13, rdx
    r13 = v2849;

    // 0x180805e22: xor r13, r12
    r13 = v3580;

    // 0x180805e29: mov rcx, r13
    rcx = v3593;

    // 0x180805e30: mov r15, r13
    r15 = v3593;

    // 0x180805e44: mov rax, rdx
    rax = v2849;

    // 0x180805e47: xor rax, rsi
    rax = v3622;

    // 0x180805e4e: mov rcx, rax
    rcx = v3633;

    // 0x180805e55: mov rdx, rax
    rdx = v3633;

    // 0x180805e70: mov r13, rdx
    r13 = v3680;

    // 0x180805e8e: mov r15, rdi
    r15 = v3582;

    // 0x180805e91: xor r15, rdx
    r15 = v3702;

    // 0x180805e98: mov rcx, r15
    rcx = v3724;

    // 0x180805e9f: mov r12, r15
    r12 = v3724;

    // 0x180805ec7: imul r10, r8
    r10 = v3524;

    // 0x180805ece: or rcx, rax
    rcx = v3695;

    // 0x180805edf: xor rdi, rax
    rdi = v3811;

    // 0x180805ee6: mov rcx, rdi
    rcx = v3820;

    // 0x180805eed: mov r12, rdi
    r12 = v3820;

    // 0x180805f19: imul rbx, rax
    rbx = v3561;

    // 0x180805f1d: mov r15, rax
    r15 = v3881;

    // 0x180805f20: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3471;

    // 0x180805f3a: mov r12, qword ptr [rbp - 0x18]
    r12 = v3203;

    // 0x180805f3e: imul rax, r12
    rax = v3922;

    // 0x180805f5c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2807;

    // 0x180805f67: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3218;

    // 0x180805f7e: mov r10, qword ptr [rbp - 0x48]
    r10 = v3374;

    // 0x180805f82: sub r10, rax
    r10 = t1;

    // 0x180805f8f: add r11, r10
    r11 = t2;

    // 0x180805fae: imul r11, r12
    r11 = v4008;

    // 0x180805fb2: add r11, r8
    r11 = t3;

    // 0x180805fe5: imul rcx, r15
    rcx = v4094;

    // 0x180805fe9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3173;

    // 0x180805fed: or rdx, rsi
    rdx = v3967;

    // 0x180805ff0: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2792;

    // 0x180806007: add r10, rax
    r10 = v4160;

    // 0x180806047: imul rdx, r15
    rdx = v4222;

    // 0x18080604e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3134;

    // 0x180806052: imul rcx, rbx
    rcx = v4195;

    // 0x180806069: mov r15, qword ptr [rbp - 0x28]
    r15 = v3218;

    // 0x180806070: imul rsi, r12
    rsi = v4266;

    // 0x18080607e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3582;

    // 0x180806082: xor rdx, rax
    rdx = v4296;

    // 0x180806089: mov rcx, rdx
    rcx = v4307;

    // 0x180806090: mov r8, rdx
    r8 = v4307;

    // 0x1808060c1: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3348;

    // 0x1808060c5: mov rdx, rsi
    rdx = v4382;

    // 0x1808060c8: xor rdx, r9
    rdx = t4;

    // 0x1808060cb: imul rdx, r9
    rdx = t5;

    // 0x1808060cf: mov rcx, rdx
    rcx = v4393;

    // 0x1808060d2: shr rcx, 0x3c
    rcx = t6;

    // 0x1808060d6: mov r8, rdx
    r8 = v4393;

    // 0x1808060d9: shr r8, 0x20
    r8 = t7;

    // 0x1808060dd: shr r8, cl
    r8 = t8;

    // 0x1808060e0: xor r8, rdx
    r8 = t9;

    // 0x1808060ed: mov r11, rsi
    r11 = v4382;

    // 0x1808060f0: mov r14, rsi
    r14 = v4382;

    // 0x1808060f3: xor r11, rdx
    r11 = t10;

    // 0x1808060f6: imul r11, rdx
    r11 = t11;

    // 0x1808060fa: mov rcx, r11
    rcx = v4442;

    // 0x1808060fd: shr rcx, 0x3c
    rcx = t12;

    // 0x180806101: mov rsi, r11
    rsi = v4442;

    // 0x180806104: shr rsi, 0x20
    rsi = t13;

    // 0x180806108: shr rsi, cl
    rsi = t14;

    // 0x18080610b: imul r8, r9
    r8 = t15;

    // 0x18080610f: xor rsi, r11
    rsi = t16;

    // 0x180806112: imul rsi, rdx
    rsi = t17;

    // 0x180806116: xor r8, rsi
    r8 = t18;

    // 0x180806123: mov r9, r14
    r9 = v4433;

    // 0x180806126: xor r9, rdx
    r9 = t19;

    // 0x180806129: imul r9, rdx
    r9 = t20;

    // 0x18080612d: mov rcx, r9
    rcx = v4504;

    // 0x180806130: shr rcx, 0x3c
    rcx = t21;

    // 0x180806134: mov r11, r9
    r11 = v4504;

    // 0x180806137: shr r11, 0x20
    r11 = t22;

    // 0x18080613b: shr r11, cl
    r11 = t23;

    // 0x180806148: xor rcx, r8
    rcx = t24;

    // 0x18080614b: xor r11, r9
    r11 = t25;

    // 0x18080614e: imul r11, rdx
    r11 = t26;

    // 0x180806152: xor r11, rsi
    r11 = t27;

    // 0x18080615f: xor rdx, r11
    rdx = t28;

    // 0x180806167: imul rax, rbx
    rax = v4372;

    // 0x18080616d: or rdx, rcx
    rdx = t29;

    // 0x180806170: sete bl
    rbx = t30;

    // 0x18080617d: mov rdi, r14
    rdi = v4433;

    // 0x180806180: mov r8, r14
    r8 = v4433;

    // 0x180806183: xor r8, rdx
    r8 = t31;

    // 0x180806186: imul r8, rdx
    r8 = t32;

    // 0x18080618a: mov rcx, r8
    rcx = v4606;

    // 0x18080618d: shr rcx, 0x3c
    rcx = t33;

    // 0x180806191: mov r9, r8
    r9 = v4606;

    // 0x180806194: shr r9, 0x20
    r9 = t34;

    // 0x180806198: shr r9, cl
    r9 = t35;

    // 0x18080619b: xor r9, r8
    r9 = t36;

    // 0x18080619e: imul r9, rdx
    r9 = t37;

    // 0x1808061a2: xor r9, rsi
    r9 = t38;

    // 0x1808061bc: mov r12d, dword ptr [rcx + r10]
    r12 = t39;

    // 0x1808061c0: mov r14, qword ptr [r15 + r13]
    r14 = v4056;

    // 0x1808061c9: sete cl
    rcx = t40;

    // 0x1808061cc: and ecx, ebx
    rcx = t41;

    // 0x1808061ce: mov r9, rcx
    r9 = v4675;

    // 0x1808061e2: xor rdi, rdx
    rdi = t42;

    // 0x1808061e5: imul rdi, rdx
    rdi = t43;

    // 0x1808061e9: mov rcx, rdi
    rcx = v4704;

    // 0x1808061ec: shr rcx, 0x3c
    rcx = t44;

    // 0x1808061f0: mov r8, rdi
    r8 = v4704;

    // 0x1808061f3: shr r8, 0x20
    r8 = t45;

    // 0x1808061f7: shr r8, cl
    r8 = t46;

    // 0x1808061fa: xor r8, rdi
    r8 = t47;

    // 0x1808061fd: imul r8, rdx
    r8 = t48;

    // 0x180806201: xor r8, rsi
    r8 = t49;

    // 0x18080620b: mov rcx, r8
    rcx = v4744;

    // 0x18080620e: sub rcx, rax
    rcx = t50;

    // 0x18080621b: add r11, rcx
    r11 = t51;

    // 0x18080621e: imul r11, r9
    r11 = t52;

    // 0x180806222: add r11, rax
    r11 = t53;

    // 0x18080622f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2794;

    // 0x180806236: mov rsi, r9
    rsi = v4796;

    // 0x180806239: xor rsi, rdx
    rsi = v4794;

    // 0x180806240: mov rcx, rsi
    rcx = v4807;

    // 0x180806247: mov rax, rsi
    rax = v4807;

    // 0x18080625b: mov r8, r9
    r8 = v4796;

    // 0x18080625e: xor r8, rdi
    r8 = v4836;

    // 0x180806265: mov rcx, r8
    rcx = v4847;

    // 0x18080626c: mov r10, r8
    r10 = v4847;

    // 0x18080629e: mov rdi, r9
    rdi = v4796;

    // 0x1808062a1: xor rdi, rsi
    rdi = v4914;

    // 0x1808062a8: mov rcx, rdi
    rcx = v4925;

    // 0x1808062af: mov r8, rdi
    r8 = v4925;

    // 0x1808062d0: mov r10, rcx
    r10 = v4974;

    // 0x1808062dd: mov rdi, r9
    rdi = v4796;

    // 0x1808062e0: xor rdi, rsi
    rdi = v4983;

    // 0x1808062e7: mov rcx, rdi
    rcx = v4994;

    // 0x1808062ee: mov r8, rdi
    r8 = v4994;

    // 0x1808062f8: mov r9, r10
    r9 = v4981;

    // 0x18080630f: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x18080631d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3203;

    // 0x180806335: sub rsi, r11
    rsi = t54;

    // 0x180806338: imul rsi, rcx
    rsi = v5111;

    // 0x180806340: lea rax, [r11 + rsi]
    rax = t55;

    // 0x180806355: sub rcx, rax
    rcx = t56;

    // 0x180806389: mov ecx, r14d
    rcx = t57;

    // 0x18080638c: neg ecx
    rcx = t58;

    // 0x180806393: and ecx, edi
    rcx = t59;

    // 0x180806395: mov edx, r12d
    rdx = t39;

    // 0x180806398: sub edx, r14d
    rdx = t60;

    // 0x18080639b: shr r12d, 0x14
    r12 = t61;

    // 0x18080639f: mov esi, r14d
    rsi = t62;

    // 0x1808063a2: shr esi, 0x14
    rsi = t63;

    // 0x1808063a8: sbb si, -1
    rsi = t64;

    // 0x1808063ac: and edx, edi
    rdx = t65;

    // 0x1808063b0: adc r12w, 0
    r12 = t66;

    // 0x1808063b5: sub r12d, esi
    r12 = t67;

    // 0x1808063b8: mov r15d, r12d
    r15 = t67;

    // 0x1808063bb: shl r12d, 0x14
    r12 = t68;

    // 0x1808063bf: lea r9d, [r12 + rdx]
    r9 = t69;

    // 0x1808063c3: add r9d, 0x7f8024
    r9 = t70;

    // 0x1808063ca: or r12d, edx
    r12 = t71;

    // 0x1808063d7: mov rsi, r12
    rsi = v5355;

    // 0x1808063da: mov rax, r12
    rax = v5355;

    // 0x1808063dd: xor rsi, rdx
    rsi = t72;

    // 0x1808063e0: imul rsi, rdx
    rsi = t73;

    // 0x1808063e4: mov rcx, rsi
    rcx = v5375;

    // 0x1808063e7: shr rcx, 0x3c
    rcx = t74;

    // 0x1808063eb: mov rbx, rsi
    rbx = v5375;

    // 0x1808063ee: shr rbx, 0x20
    rbx = t75;

    // 0x1808063f2: shr rbx, cl
    rbx = t76;

    // 0x1808063f5: xor rbx, rsi
    rbx = t77;

    // 0x180806402: xor r12, r14
    r12 = t78;

    // 0x180806405: imul r12, r14
    r12 = t79;

    // 0x180806409: mov rcx, r12
    rcx = v5420;

    // 0x18080640c: shr rcx, 0x3c
    rcx = t80;

    // 0x180806410: mov rsi, r12
    rsi = v5420;

    // 0x180806413: shr rsi, 0x20
    rsi = t81;

    // 0x180806417: shr rsi, cl
    rsi = t82;

    // 0x18080641a: imul rbx, rdx
    rbx = t83;

    // 0x18080641e: xor rsi, r12
    rsi = t84;

    // 0x180806421: imul rsi, r14
    rsi = t85;

    // 0x180806425: xor rsi, rbx
    rsi = t86;

    // 0x180806432: mov r12, rax
    r12 = v5366;

    // 0x180806435: xor r12, r14
    r12 = t87;

    // 0x180806438: imul r12, r14
    r12 = t88;

    // 0x18080643c: mov rcx, r12
    rcx = v5482;

    // 0x18080643f: shr rcx, 0x3c
    rcx = t89;

    // 0x180806443: mov r13, r12
    r13 = v5482;

    // 0x180806446: shr r13, 0x20
    r13 = t90;

    // 0x18080644a: shr r13, cl
    r13 = t91;

    // 0x180806457: xor rdx, rsi
    rdx = t92;

    // 0x18080645a: xor r13, r12
    r13 = t93;

    // 0x18080645d: imul r13, r14
    r13 = t94;

    // 0x180806461: xor r13, rbx
    r13 = t95;

    // 0x18080646e: xor rsi, r13
    rsi = t96;

    // 0x18080647b: mov r12, rax
    r12 = v5366;

    // 0x18080647e: xor r12, r14
    r12 = t97;

    // 0x180806481: imul r12, r14
    r12 = t98;

    // 0x180806485: mov rcx, r12
    rcx = v5558;

    // 0x180806488: shr rcx, 0x3c
    rcx = t99;

    // 0x18080648c: mov r13, r12
    r13 = v5558;

    // 0x18080648f: shr r13, 0x20
    r13 = t100;

    // 0x180806493: shr r13, cl
    r13 = t101;

    // 0x180806496: xor r13, r12
    r13 = t102;

    // 0x180806499: imul r13, r14
    r13 = t103;

    // 0x18080649d: xor r13, rbx
    r13 = t104;

    // 0x1808064aa: xor rcx, r13
    rcx = t105;

    // 0x1808064ad: and r15d, 0xff8
    r15 = t106;

    // 0x1808064b4: shr r15d, 3
    r15 = t107;

    // 0x1808064b8: mov ebx, eax
    rbx = t71;

    // 0x1808064ba: mov r8, rax
    r8 = v5366;

    // 0x1808064c4: neg ebx
    rbx = t108;

    // 0x1808064cf: setne r14b
    r14 = t109;

    // 0x1808064d3: lea eax, [r14 + r15]
    rax = t110;

    // 0x1808064dc: mov r12d, eax
    r12 = t110;

    // 0x1808064df: neg r12d
    r12 = t111;

    // 0x1808064e2: setne r13b
    r13 = t112;

    // 0x1808064e6: sete bl
    rbx = t113;

    // 0x1808064e9: and ebx, r14d
    rbx = t114;

    // 0x1808064ec: or ebx, r13d
    rbx = t115;

    // 0x1808064f5: sub r14d, r8d
    r14 = t116;

    // 0x1808064fe: and r14d, r8d
    r14 = t117;

    // 0x18080650d: setb r12b
    r12 = t118;

    // 0x180806517: sete r14b
    r14 = t119;

    // 0x18080651b: and r14d, r12d
    r14 = t120;

    // 0x18080651e: sub r14d, ebx
    r14 = t121;

    // 0x180806521: or rsi, rdx
    rsi = t122;

    // 0x180806524: shr r14d, 0x11
    r14 = t123;

    // 0x18080652a: or rsi, rcx
    rsi = t124;

    // 0x18080652d: not r14b
    r14 = t125;

    // 0x180806530: setne al
    rax = t126;

    // 0x180806533: movzx ecx, r14b
    rcx = t127;

    // 0x180806537: and ecx, eax
    rcx = t128;

    // 0x180806540: imul r9d, ecx
    r9 = t129;

    // 0x180806544: lea eax, [r9 + 0x803f]
    rax = t130;

    // 0x180806557: mov ecx, eax
    rcx = t130;

    // 0x180806559: or ecx, edx
    rcx = t131;

    // 0x180806560: lea r11d, [r9 + 0x17fff]
    r11 = t132;

    // 0x180806567: mov ebx, r11d
    rbx = t132;

    // 0x18080656a: sub ebx, ecx
    rbx = t133;

    // 0x18080656c: sub ecx, eax
    rcx = t134;

    // 0x18080656e: mov edx, eax
    rdx = t130;

    // 0x180806570: and eax, r8d
    rax = t135;

    // 0x180806579: and edx, edi
    rdx = t136;

    // 0x18080657b: mov eax, r11d
    rax = t132;

    // 0x18080657e: and eax, edi
    rax = t137;

    // 0x180806580: mov r14d, ecx
    r14 = t134;

    // 0x180806583: and r14d, edi
    r14 = t138;

    // 0x180806586: add ecx, 0xf0241
    rcx = t139;

    // 0x18080658c: and ecx, edi
    rcx = t140;

    // 0x180806594: setne r12b
    r12 = t141;

    // 0x180806598: and edi, ebx
    rdi = t142;

    // 0x18080659f: seta r14b
    r14 = t143;

    // 0x1808065a5: adc r12w, 0
    r12 = t144;

    // 0x1808065b0: adc r14w, 0
    r14 = t145;

    // 0x1808065b5: sub r14d, r12d
    r14 = t146;

    // 0x1808065b8: movzx eax, r14w
    rax = t147;

    // 0x1808065bc: shr eax, 0xf
    rax = t148;

    // 0x1808065c6: xor al, 1
    rax = t149;

    // 0x1808065c8: movzx eax, al
    rax = t150;

    // 0x1808065cb: and eax, r10d
    rax = t151;

    // 0x1808065ce: mov r8, rax
    r8 = v6084;

    // 0x1808065d8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3892;

    // 0x1808065ed: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3582;

    // 0x1808065f1: xor rsi, rdx
    rsi = v6124;

    // 0x1808065f8: mov rcx, rsi
    rcx = v6135;

    // 0x1808065ff: mov rax, rsi
    rax = v6135;

    // 0x180806617: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5149;

    // 0x18080661b: imul rcx, r8
    rcx = t152;

    // 0x18080661f: sub rax, qword ptr [rbp - 0x50]
    rax = t153;

    // 0x180806623: sub rax, qword ptr [rbp - 0x58]
    rax = t154;

    // 0x180806627: sub rax, rcx
    rax = t155;

    // 0x18080662a: mov rsi, rcx
    rsi = v6184;

    // 0x18080663b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3400;

    // 0x18080663f: mov r12, rdx
    r12 = v6227;

    // 0x180806642: xor r12, r10
    r12 = t156;

    // 0x180806645: imul r12, r10
    r12 = t157;

    // 0x180806649: mov rcx, r12
    rcx = v6238;

    // 0x18080664c: shr rcx, 0x3c
    rcx = t158;

    // 0x180806650: mov r13, r12
    r13 = v6238;

    // 0x180806653: shr r13, 0x20
    r13 = t159;

    // 0x180806657: shr r13, cl
    r13 = t160;

    // 0x180806664: add r8, rax
    r8 = t161;

    // 0x180806667: imul r8, rdi
    r8 = v6269;

    // 0x18080666b: lea r14, [rsi + r8]
    r14 = t162;

    // 0x18080666f: mov rax, qword ptr [rbp - 0x98]
    rax = v5134;

    // 0x180806676: add rax, r14
    rax = t163;

    // 0x180806683: sub r9, rax
    r9 = t164;

    // 0x180806686: xor r13, r12
    r13 = t165;

    // 0x180806689: imul r13, r10
    r13 = t166;

    // 0x180806697: mov r12, rdx
    r12 = v6227;

    // 0x18080669a: mov rdi, rdx
    rdi = v6227;

    // 0x18080669d: xor r12, r10
    r12 = t167;

    // 0x1808066a0: imul r12, r10
    r12 = t168;

    // 0x1808066a4: mov rcx, r12
    rcx = v6327;

    // 0x1808066a7: shr rcx, 0x3c
    rcx = t169;

    // 0x1808066ab: mov rdx, r12
    rdx = v6327;

    // 0x1808066ae: shr rdx, 0x20
    rdx = t170;

    // 0x1808066b2: shr rdx, cl
    rdx = t171;

    // 0x1808066b5: xor rdx, r12
    rdx = t172;

    // 0x1808066b8: imul rdx, r10
    rdx = t173;

    // 0x1808066bc: xor r13, rdx
    r13 = t174;

    // 0x1808066c9: mov rax, rdi
    rax = v6318;

    // 0x1808066cc: xor rax, r10
    rax = t175;

    // 0x1808066cf: imul rax, r10
    rax = t176;

    // 0x1808066d3: mov rcx, rax
    rcx = v6385;

    // 0x1808066d6: shr rcx, 0x3c
    rcx = t177;

    // 0x1808066da: mov r12, rax
    r12 = v6385;

    // 0x1808066dd: shr r12, 0x20
    r12 = t178;

    // 0x1808066e1: shr r12, cl
    r12 = t179;

    // 0x1808066ee: xor rcx, r13
    rcx = t180;

    // 0x1808066f1: xor r12, rax
    r12 = t181;

    // 0x1808066f4: imul r12, r10
    r12 = t182;

    // 0x1808066f8: xor r12, rdx
    r12 = t183;

    // 0x180806705: xor rax, r12
    rax = t184;

    // 0x180806708: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3967;

    // 0x18080671f: or rax, rcx
    rax = t185;

    // 0x180806722: sete al
    rax = t186;

    // 0x18080672f: mov r12, rdi
    r12 = v6318;

    // 0x180806732: xor r12, r10
    r12 = t187;

    // 0x180806735: imul r12, r10
    r12 = t188;

    // 0x180806739: mov rcx, r12
    rcx = v6498;

    // 0x18080673c: shr rcx, 0x3c
    rcx = t189;

    // 0x180806740: mov r13, r12
    r13 = v6498;

    // 0x180806743: shr r13, 0x20
    r13 = t190;

    // 0x180806747: shr r13, cl
    r13 = t191;

    // 0x18080674a: and al, sil
    rax = t192;

    // 0x18080674d: xor r13, r12
    r13 = t193;

    // 0x180806750: imul r13, r10
    r13 = t194;

    // 0x180806754: xor r13, rdx
    r13 = t195;

    // 0x180806769: sete cl
    rcx = t196;

    // 0x180806771: mov r12, rcx
    r12 = v6568;

    // 0x18080677e: xor rdi, rax
    rdi = t197;

    // 0x180806781: imul rdi, rax
    rdi = t198;

    // 0x180806785: mov rcx, rdi
    rcx = v6586;

    // 0x180806788: shr rcx, 0x3c
    rcx = t199;

    // 0x18080678c: mov rsi, rdi
    rsi = v6586;

    // 0x18080678f: shr rsi, 0x20
    rsi = t200;

    // 0x180806793: shr rsi, cl
    rsi = t201;

    // 0x180806796: xor rsi, rdi
    rsi = t202;

    // 0x180806799: imul rsi, rax
    rsi = t203;

    // 0x18080679d: xor rsi, rdx
    rsi = t204;

    // 0x1808067a4: mov rax, rsi
    rax = v6626;

    // 0x1808067a7: sub rax, qword ptr [rbp - 0x50]
    rax = t205;

    // 0x1808067ab: sub rax, qword ptr [rbp - 0x58]
    rax = t206;

    // 0x1808067af: sub rax, qword ptr [rbp - 0x10]
    rax = t207;

    // 0x1808067b3: sub rax, r8
    rax = t208;

    // 0x1808067b6: sub rax, r9
    rax = v6670;

    // 0x1808067c3: add rcx, rax
    rcx = t209;

    // 0x1808067c6: mov rax, qword ptr [rbp - 0x98]
    rax = v5134;

    // 0x1808067cd: add rax, qword ptr [rbp - 0x80]
    rax = t210;

    // 0x1808067d1: add rax, r14
    rax = t211;

    // 0x1808067d4: add rax, r9
    rax = v6706;

    // 0x1808067d7: mov rdx, rax
    rdx = v6714;

    // 0x1808067e4: add rax, rdx
    rax = t212;

    // 0x1808067ef: add rax, rcx
    rax = v6726;

    // 0x1808067f2: mov rcx, rax
    rcx = v6749;

    // 0x1808067f9: mov r10, qword ptr [rbp - 0x120]
    r10 = v2828;

    // 0x180806800: mov r14, qword ptr [rbp - 0x110]
    r14 = v3387;

    // 0x18080680a: mov rax, qword ptr [rbp - 0x70]
    rax = v3134;

    // 0x18080680e: or rax, qword ptr [rbp - 0xc0]
    rax = t213;

    // 0x180806815: imul r10, rax
    r10 = t214;

    // 0x180806819: mov r13, rax
    r13 = v6784;

    // 0x18080681c: add r14, r10
    r14 = t215;

    // 0x180806824: and r11d, eax
    r11 = t216;

    // 0x180806827: and ebx, eax
    rbx = t217;

    // 0x180806838: setb dl
    rdx = t218;

    // 0x180806840: seta al
    rax = t219;

    // 0x180806843: mov r11d, edx
    r11 = t220;

    // 0x180806846: sub r11d, eax
    r11 = t221;

    // 0x180806849: mov rsi, r11
    rsi = v6865;

    // 0x18080684c: shl rsi, 0x17
    rsi = t222;

    // 0x180806850: or rbx, rsi
    rbx = t223;

    // 0x180806858: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5849;

    // 0x18080685f: add r8d, esi
    r8 = t224;

    // 0x180806862: and r8d, edi
    r8 = t225;

    // 0x180806865: imul r15d, dword ptr [rbp - 0xa0]
    r15 = t226;

    // 0x180806874: adc r15d, 0
    r15 = t227;

    // 0x180806878: and r15d, 0x1ff
    r15 = t228;

    // 0x180806881: mov esi, r15d
    rsi = t228;

    // 0x180806884: add esi, edx
    rsi = t229;

    // 0x180806886: sete dil
    rdi = t230;

    // 0x18080688a: and edi, edx
    rdi = t231;

    // 0x180806891: seta dl
    rdx = t232;

    // 0x180806896: add r15d, eax
    r15 = t233;

    // 0x180806899: sete sil
    rsi = t234;

    // 0x18080689d: and esi, eax
    rsi = t235;

    // 0x18080689f: or esi, edx
    rsi = t236;

    // 0x1808068a1: sub edi, esi
    rdi = t237;

    // 0x1808068ad: and rdx, rbx
    rdx = t238;

    // 0x1808068b0: shl rdi, 0x2e
    rdi = t239;

    // 0x1808068b4: or rdx, rdi
    rdx = t240;

    // 0x1808068c1: imul rax, rdx
    rax = t241;

    // 0x1808068c5: mov rsi, r14
    rsi = v6797;

    // 0x1808068c8: sub rdx, r14
    rdx = t242;

    // 0x1808068cb: mov r14, qword ptr [rbp - 0x28]
    r14 = v5080;

    // 0x1808068cf: imul rdx, r14
    rdx = v7059;

    // 0x1808068d3: sub rax, rsi
    rax = t243;

    // 0x1808068d6: mov r8, qword ptr [rbp - 0x118]
    r8 = v3270;

    // 0x1808068dd: sub r8, rsi
    r8 = t244;

    // 0x1808068e0: add rsi, rdx
    rsi = t245;

    // 0x1808068e3: sub rax, rdx
    rax = t246;

    // 0x1808068e6: mov rdi, r10
    rdi = v6791;

    // 0x1808068e9: add rdi, rdx
    rdi = t247;

    // 0x1808068ec: sub r8, rdx
    r8 = t248;

    // 0x1808068ef: mov r9, qword ptr [rbp - 0x90]
    r9 = v6084;

    // 0x1808068f6: imul rax, r9
    rax = t249;

    // 0x1808068fa: add rsi, rax
    rsi = t250;

    // 0x1808068fd: add rdi, rax
    rdi = t251;

    // 0x180806900: sub r8, rax
    r8 = t252;

    // 0x180806903: neg rdi
    rdi = t253;

    // 0x180806906: mov r10, qword ptr [rbp - 0x40]
    r10 = v6106;

    // 0x18080690a: imul rdi, r10
    rdi = v7155;

    // 0x18080690e: add rsi, rdi
    rsi = t254;

    // 0x180806911: sub r8, rdi
    r8 = t255;

    // 0x180806914: mov r15, r12
    r15 = v6575;

    // 0x180806917: or r15, qword ptr [rbp - 0x18]
    r15 = v6461;

    // 0x18080691f: add r8, rsi
    r8 = v7169;

    // 0x18080692c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3348;

    // 0x180806930: mov rdx, rbx
    rdx = v7208;

    // 0x180806933: and rdx, rax
    rdx = t256;

    // 0x180806936: lea rsi, [rbx + 0x28]
    rsi = t257;

    // 0x18080693a: and rsi, rax
    rsi = t258;

    // 0x18080693d: shr rbx, 0x22
    rbx = t259;

    // 0x180806944: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x18080694e: adc ebx, 0
    rbx = t260;

    // 0x180806955: shl rbx, 0x22
    rbx = t261;

    // 0x180806959: or rbx, rsi
    rbx = t262;

    // 0x180806966: mov r12, qword ptr [rbp - 0x20]
    r12 = v2807;

    // 0x18080697a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4018;

    // 0x180806981: sub rcx, rbx
    rcx = t263;

    // 0x180806988: imul rcx, r13
    rcx = t264;

    // 0x18080698c: mov rax, rdx
    rax = v7303;

    // 0x18080698f: mov r8, rdx
    r8 = v7303;

    // 0x180806996: sub rax, rbx
    rax = t265;

    // 0x180806999: sub rax, rcx
    rax = t266;

    // 0x18080699c: add rcx, rbx
    rcx = t267;

    // 0x1808069a3: imul rax, r14
    rax = v7359;

    // 0x1808069a7: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3296;

    // 0x1808069ae: sub rdi, rcx
    rdi = t268;

    // 0x1808069b1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3374;

    // 0x1808069b5: sub rdx, rcx
    rdx = t269;

    // 0x1808069b8: lea rsi, [rcx + rax]
    rsi = t270;

    // 0x1808069bc: sub rdi, rax
    rdi = t271;

    // 0x1808069bf: sub rdx, rax
    rdx = t272;

    // 0x1808069c2: mov rax, r9
    rax = v7125;

    // 0x1808069c5: imul rax, rdi
    rax = t273;

    // 0x1808069c9: add rsi, rax
    rsi = t274;

    // 0x1808069cc: sub rdx, rax
    rdx = t275;

    // 0x1808069cf: sub rdi, rax
    rdi = t276;

    // 0x1808069d2: mov rax, rdi
    rax = v7450;

    // 0x1808069d5: imul rdx, r10
    rdx = v7442;

    // 0x1808069d9: mov r12, r10
    r12 = v7163;

    // 0x1808069dc: add rsi, rdx
    rsi = t277;

    // 0x1808069df: sub rax, rdx
    rax = t278;

    // 0x1808069e6: add rax, rsi
    rax = v7466;

    // 0x1808069ed: mov rax, rbx
    rax = v7283;

    // 0x1808069f0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3400;

    // 0x1808069f4: sub rax, rsi
    rax = t279;

    // 0x1808069f7: imul rax, r13
    rax = t280;

    // 0x1808069fb: mov rdx, r8
    rdx = v7338;

    // 0x1808069fe: sub rdx, rsi
    rdx = t281;

    // 0x180806a01: lea r10, [rax + rsi]
    r10 = t282;

    // 0x180806a05: sub rdx, rax
    rdx = t283;

    // 0x180806a08: imul rdx, r14
    rdx = v7533;

    // 0x180806a16: mov r9, qword ptr [rbp - 0x130]
    r9 = v3309;

    // 0x180806a1d: imul r8, r9
    r8 = t284;

    // 0x180806a21: sub r8, r10
    r8 = t285;

    // 0x180806a2e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3335;

    // 0x180806a35: add rax, rsi
    rax = t286;

    // 0x180806a38: sub rsi, r10
    rsi = t287;

    // 0x180806a3b: sub r9, r10
    r9 = t288;

    // 0x180806a3e: lea rdi, [r10 + rdx]
    rdi = t289;

    // 0x180806a42: sub r8, rdx
    r8 = t290;

    // 0x180806a45: sub rsi, rdx
    rsi = t291;

    // 0x180806a48: sub r9, rdx
    r9 = t292;

    // 0x180806a4b: mov r13, qword ptr [rbp - 0x90]
    r13 = v6084;

    // 0x180806a52: imul r8, r13
    r8 = t293;

    // 0x180806a56: add rdi, r8
    rdi = t294;

    // 0x180806a59: sub rsi, r8
    rsi = t295;

    // 0x180806a5c: sub r9, r8
    r9 = t296;

    // 0x180806a5f: imul rsi, r12
    rsi = v7629;

    // 0x180806a63: add rdi, rsi
    rdi = t297;

    // 0x180806a66: sub r9, rsi
    r9 = t298;

    // 0x180806a6d: add r9, rdi
    r9 = v7649;

    // 0x180806a77: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5366;

    // 0x180806a7e: mov rdx, rcx
    rdx = v7688;

    // 0x180806a81: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3322;

    // 0x180806a88: sub rdx, rdi
    rdx = v7690;

    // 0x180806a8b: imul rdx, r14
    rdx = v7694;

    // 0x180806a99: imul rsi, rcx
    rsi = t299;

    // 0x180806a9d: mov r9, rcx
    r9 = v7688;

    // 0x180806aa0: sub rsi, rdi
    rsi = v7708;

    // 0x180806aa3: sub rsi, rdx
    rsi = t300;

    // 0x180806aa6: imul rsi, r13
    rsi = t301;

    // 0x180806aaa: add rsi, rdx
    rsi = t302;

    // 0x180806aad: add rdi, rsi
    rdi = v7734;

    // 0x180806ab0: or r15, r12
    r15 = v7464;

    // 0x180806ab7: neg rsi
    rsi = t303;

    // 0x180806aba: imul rsi, r15
    rsi = v7768;

    // 0x180806abe: add rsi, rdi
    rsi = t304;

    // 0x180806ac8: mov rdi, r11
    rdi = v7243;

    // 0x180806ad5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2792;

    // 0x180806aee: add rax, rdx
    rax = t305;

    // 0x180806af1: mov r10, qword ptr [rbp - 0x18]
    r10 = v6461;

    // 0x180806af5: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3173;

    // 0x180806af9: or r10, rsi
    r10 = v7825;

    // 0x180806b09: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5184;

    // 0x180806b12: or r10, qword ptr [rbp - 0x30]
    r10 = v6575;

    // 0x180806b21: or rbx, r10
    rbx = v7860;

    // 0x180806b24: mov rdx, rcx
    rdx = v7853;

    // 0x180806b27: or r10, rcx
    r10 = v7853;

    // 0x180806b2a: or r10, r12
    r10 = v7464;

    // 0x180806b2d: mov r15, qword ptr [rbp - 0xe0]
    r15 = v6054;

    // 0x180806b34: or r10, r15
    r10 = t306;

    // 0x180806b37: imul r10, rax
    r10 = t307;

    // 0x180806b48: add rax, r10
    rax = t308;

    // 0x180806b4b: mov r14, rdi
    r14 = v7799;

    // 0x180806b5f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x180806b66: sub r9, r8
    r9 = t309;

    // 0x180806b73: add rax, r9
    rax = t310;

    // 0x180806b76: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5830;

    // 0x180806b7d: imul r10, rax
    r10 = t311;

    // 0x180806b81: mov rax, rsi
    rax = v7825;

    // 0x180806b89: or edx, r15d
    rdx = t148;

    // 0x180806b90: and eax, edx
    rax = t312;

    // 0x180806b92: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3426;

    // 0x180806b99: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4668;

    // 0x180806ba0: sub rdx, rsi
    rdx = t313;

    // 0x180806ba3: movzx eax, al
    rax = t314;

    // 0x180806ba6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7750;

    // 0x180806baa: or rax, rdi
    rax = t315;

    // 0x180806bad: imul rax, rdx
    rax = t316;

    // 0x180806bb1: add rax, rsi
    rax = t317;

    // 0x180806bb8: mov rax, rsi
    rax = v8015;

    // 0x180806bbb: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3361;

    // 0x180806bc2: sub rax, rsi
    rax = t318;

    // 0x180806bc5: mov r11, qword ptr [rbp - 0x50]
    r11 = v6795;

    // 0x180806bc9: imul rax, r11
    rax = t319;

    // 0x180806bcd: add rsi, rax
    rsi = t320;

    // 0x180806bd0: mov rdx, r8
    rdx = v7949;

    // 0x180806bd3: sub rdx, rsi
    rdx = t321;

    // 0x180806be0: add r9, rdx
    r9 = t322;

    // 0x180806be3: mov rdx, r10
    rdx = v7976;

    // 0x180806be6: add r9, r10
    r9 = t323;

    // 0x180806be9: add rdx, r8
    rdx = t324;

    // 0x180806bec: mov r8, rdx
    r8 = v8117;

    // 0x180806bf9: imul rdx, r8
    rdx = t325;

    // 0x180806bfd: mov r10, qword ptr [rbp - 0x28]
    r10 = v5080;

    // 0x180806c01: imul r9, r10
    r9 = v8109;

    // 0x180806c05: sub rdx, rsi
    rdx = t326;

    // 0x180806c08: sub rdx, r9
    rdx = t327;

    // 0x180806c15: add r8, rdx
    r8 = t328;

    // 0x180806c18: add rsi, r9
    rsi = t329;

    // 0x180806c1b: add r9, rax
    r9 = t330;

    // 0x180806c1e: imul r8, r13
    r8 = t331;

    // 0x180806c22: add rsi, r8
    rsi = t332;

    // 0x180806c25: add r9, r8
    r9 = t333;

    // 0x180806c28: neg r9
    r9 = t334;

    // 0x180806c2b: imul r9, rdi
    r9 = v8201;

    // 0x180806c2f: add r9, rsi
    r9 = t335;

    // 0x180806c39: mov r9, qword ptr [rbp - 0x48]
    r9 = v3374;

    // 0x180806c3d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7283;

    // 0x180806c41: sub rdx, r9
    rdx = t336;

    // 0x180806c44: imul rdx, r11
    rdx = t337;

    // 0x180806c48: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7303;

    // 0x180806c4c: mov r8, rdi
    r8 = v8248;

    // 0x180806c4f: sub r8, r9
    r8 = t338;

    // 0x180806c52: sub r8, rdx
    r8 = t339;

    // 0x180806c55: imul r8, r10
    r8 = v8260;

    // 0x180806c59: mov r11, r10
    r11 = v8133;

    // 0x180806c5c: add r8, rdx
    r8 = t340;

    // 0x180806c76: imul r10, qword ptr [rbp - 0x70]
    r10 = v8291;

    // 0x180806c88: imul rsi, qword ptr [rbp - 0xc0]
    rsi = t341;

    // 0x180806c94: add r9, r8
    r9 = t342;

    // 0x180806c9b: neg r8
    r8 = t343;

    // 0x180806ca5: or rbx, qword ptr [rbp - 0x40]
    rbx = v6106;

    // 0x180806ca9: or rbx, r13
    rbx = t344;

    // 0x180806cac: mov r9, rbx
    r9 = v8364;

    // 0x180806caf: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2794;

    // 0x180806cb6: sub rdi, rdx
    rdi = v8248;

    // 0x180806cbd: mov rcx, rdi
    rcx = v8383;

    // 0x180806cd2: mov rdi, rdx
    rdi = v8373;

    // 0x180806cd5: sub rax, rcx
    rax = v8402;

    // 0x180806ce9: imul r14, r11
    r14 = v8422;

    // 0x180806ced: mov rdx, r11
    rdx = v8272;

    // 0x180806cf0: mov r15, qword ptr [rbp - 0x80]
    r15 = v3257;

    // 0x180806d04: imul rcx, r13
    rcx = t345;

    // 0x180806d08: sub r10, rsi
    r10 = t346;

    // 0x180806d15: add r11, r10
    r11 = t347;

    // 0x180806d18: imul r11, rdx
    r11 = v8470;

    // 0x180806d1c: sub r10, r11
    r10 = t348;

    // 0x180806d29: add rbx, r10
    rbx = t349;

    // 0x180806d2c: imul rbx, r13
    rbx = t350;

    // 0x180806d30: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7750;

    // 0x180806d34: or r13, rdx
    r13 = t351;

    // 0x180806d37: imul r13, r8
    r13 = t352;

    // 0x180806d3b: add r13, qword ptr [rbp - 0x48]
    r13 = t353;

    // 0x180806d3f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x180806d4d: mov r13, qword ptr [rbp - 0x160]
    r13 = v3413;

    // 0x180806d54: sub r13, r12
    r13 = t354;

    // 0x180806d61: add r8, r13
    r8 = t355;

    // 0x180806d64: imul r9, r8
    r9 = t356;

    // 0x180806d75: add r8, r9
    r8 = t357;

    // 0x180806d7f: add rax, qword ptr [rbp - 0x10]
    rax = v8383;

    // 0x180806d83: add rdi, rax
    rdi = v8591;

    // 0x180806d8d: add rax, rdi
    rax = v8599;

    // 0x180806d97: mov rax, qword ptr [rbp - 0x68]
    rax = v8042;

    // 0x180806da2: mov r12, rsi
    r12 = v8525;

    // 0x180806da5: add r15, qword ptr [rbp - 0x60]
    r15 = t358;

    // 0x180806da9: add r14, rcx
    r14 = t359;

    // 0x180806dac: sub r15, rcx
    r15 = t360;

    // 0x180806db9: sub rax, r14
    rax = t361;

    // 0x180806dbc: mov r13, qword ptr [rbp - 0x18]
    r13 = v6461;

    // 0x180806dc4: sub r15, rax
    r15 = v8669;

    // 0x180806dd1: add rcx, r15
    rcx = t362;

    // 0x180806dd4: add rax, r14
    rax = v8661;

    // 0x180806de1: add rdx, rax
    rdx = t363;

    // 0x180806de4: mov r15, qword ptr [rbp - 0x30]
    r15 = v6575;

    // 0x180806dec: add rdx, rcx
    rdx = v8721;

    // 0x180806e00: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4744;

    // 0x180806e07: sub rax, rdx
    rax = t364;

    // 0x180806e0a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3257;

    // 0x180806e0e: add rdx, rcx
    rdx = t365;

    // 0x180806e11: mov r8, rdx
    r8 = v8768;

    // 0x180806e14: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3283;

    // 0x180806e2b: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8790;

    // 0x180806e4e: add rsi, rcx
    rsi = v8814;

    // 0x180806e71: add rdx, rcx
    rdx = v8851;

    // 0x180806e86: add rcx, r8
    rcx = t366;

    // 0x180806e8d: add rcx, rax
    rcx = v8874;

    // 0x180806ea2: imul rax, qword ptr [rbp - 0x70]
    rax = v8905;

    // 0x180806ea7: sub r10, rbx
    r10 = t367;

    // 0x180806eb4: add rcx, r10
    rcx = t368;

    // 0x180806eb7: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8921;

    // 0x180806ebc: sub r10, rcx
    r10 = t369;

    // 0x180806ec9: add rdx, r10
    rdx = t370;

    // 0x180806ed0: sub r10, rdx
    r10 = v8933;

    // 0x180806edd: add rsi, r10
    rsi = t371;

    // 0x180806ee7: add rax, qword ptr [rbp - 0x20]
    rax = t372;

    // 0x180806eeb: add rax, r11
    rax = t373;

    // 0x180806eee: add rax, rbx
    rax = t374;

    // 0x180806ef1: add rax, rcx
    rax = t375;

    // 0x180806ef4: add rax, rdx
    rax = v9009;

    // 0x180806ef7: add rax, rsi
    rax = v9017;

    // 0x180806f04: add rcx, rax
    rcx = t376;

    // 0x180806f07: add rcx, qword ptr [rbp - 0x58]
    rcx = t377;

    // 0x180806f12: pop rbp
    rbp = v2057;

    // 0x1803e3a0d: mov rsp, r12
    rsp = v8651;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7198;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7486;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7669;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7780;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7924;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8213;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8517;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8572;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8619;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8638;

    // 0x18004b707: mov rsi, r8
    rsi = v9083;

    // 0x18004b70a: mov r15, rcx
    r15 = v9091;

    // 0x18004b717: imul r8, rax
    r8 = t378;

    // 0x18004b71b: mov r14, r8
    r14 = v9265;

    // 0x18004b71e: shr r14, 0x20
    r14 = t379;

    // 0x18004b722: mov rcx, r8
    rcx = v9265;

    // 0x18004b725: shr rcx, 0x3c
    rcx = t380;

    // 0x18004b729: shr r14, cl
    r14 = t381;

    // 0x18004b72c: mov rdi, rdx
    rdi = v9093;

    // 0x18004b72f: xor r14, r8
    r14 = t382;

    // 0x18004b732: imul r14, rax
    r14 = t383;

    // 0x18004b736: xor r14, rsi
    r14 = t384;

    // 0x18004b796: mov rbx, qword ptr [rsp + 0x38]
    rbx = v9314;

    // 0x18004b79b: mov r13, rbx
    r13 = v9336;

    // 0x18004b79e: sub r13, qword ptr [rdi]
    r13 = v9338;

    // 0x18004b7ab: imul rax, r14
    rax = t385;

    // 0x18004b7b9: xor r8, rax
    r8 = t386;

    // 0x18004b7bc: mov rax, r13
    rax = v9340;

    // 0x18004b7c1: idiv r8
    rax = t387;
    rdx = t388;

    // 0x18004b7ce: imul rdx, r14
    rdx = t389;

    // 0x18004b7dc: xor rcx, rdx
    rcx = t390;

    // 0x18004b7df: mov r9, rax
    r9 = v9368;

    // 0x18004b7e2: shr r9, cl
    r9 = t391;

    // 0x18004b7e5: lea r10, [rax + rcx]
    r10 = t392;

    // 0x18004b7f3: imul rcx, r14
    rcx = t393;

    // 0x18004b801: xor rdx, rcx
    rdx = t394;

    // 0x18004b804: mov rcx, rdx
    rcx = v9405;

    // 0x18004b807: sub rcx, r9
    rcx = t395;

    // 0x18004b80a: add r9, rax
    r9 = t396;

    // 0x18004b815: cmovbe r9, r10
    r9 = t397;

    // 0x18004b81c: cmova r9, rdx
    r9 = t398;

    // 0x18004b825: imul r8, r9
    r8 = t399;

    // 0x18004b833: imul rax, r14
    rax = t400;

    // 0x18004b841: xor rcx, rsi
    rcx = t401;

    // 0x18004b844: xor rcx, rax
    rcx = t402;

    // 0x18004b851: imul rax, r14
    rax = t403;

    // 0x18004b85c: sub r9, rax
    r9 = t404;

    // 0x18004b85f: mov rdx, r8
    rdx = v9472;

    // 0x18004b862: call r9
    rsp = 0x7fff001fef28;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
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
    *(uint8_t*)0x7fff001fee7f = t412;
    *(uint8_t*)0x7fff001fee7e = t413;
    *(uint8_t*)0x7fff001fee7d = t414;
    *(uint8_t*)0x7fff001fee7c = t415;
    *(uint8_t*)0x7fff001fee7b = t416;
    *(uint8_t*)0x7fff001fee7a = t417;
    *(uint8_t*)0x7fff001fee79 = t418;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t419;
    *(uint8_t*)0x7fff001fee26 = t420;
    *(uint8_t*)0x7fff001fee25 = t421;
    *(uint8_t*)0x7fff001fee24 = t422;
    *(uint8_t*)0x7fff001fee23 = t423;
    *(uint8_t*)0x7fff001fee22 = t424;
    *(uint8_t*)0x7fff001fee21 = t425;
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
    *(uint8_t*)0x7fff001feebf = t426;
    *(uint8_t*)0x7fff001feebe = t427;
    *(uint8_t*)0x7fff001feebd = t428;
    *(uint8_t*)0x7fff001feebc = t429;
    *(uint8_t*)0x7fff001feebb = t430;
    *(uint8_t*)0x7fff001feeba = t431;
    *(uint8_t*)0x7fff001feeb9 = t432;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t433;
    *(uint8_t*)0x7fff001feec6 = t434;
    *(uint8_t*)0x7fff001feec5 = t435;
    *(uint8_t*)0x7fff001feec4 = t436;
    *(uint8_t*)0x7fff001feec3 = t437;
    *(uint8_t*)0x7fff001feec2 = t438;
    *(uint8_t*)0x7fff001feec1 = t439;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t440;
    *(uint8_t*)0x7fff001feee6 = t441;
    *(uint8_t*)0x7fff001feee5 = t442;
    *(uint8_t*)0x7fff001feee4 = t443;
    *(uint8_t*)0x7fff001feee3 = t444;
    *(uint8_t*)0x7fff001feee2 = t445;
    *(uint8_t*)0x7fff001feee1 = t446;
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
    *(uint8_t*)0x7fff001feeff = t447;
    *(uint8_t*)0x7fff001feefe = t448;
    *(uint8_t*)0x7fff001feefd = t449;
    *(uint8_t*)0x7fff001feefc = t450;
    *(uint8_t*)0x7fff001feefb = t451;
    *(uint8_t*)0x7fff001feefa = t452;
    *(uint8_t*)0x7fff001feef9 = t453;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t454;
    *(uint8_t*)0x7fff001fef0e = t455;
    *(uint8_t*)0x7fff001fef0d = t456;
    *(uint8_t*)0x7fff001fef0c = t457;
    *(uint8_t*)0x7fff001fef0b = t458;
    *(uint8_t*)0x7fff001fef0a = t459;
    *(uint8_t*)0x7fff001fef09 = t460;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t461;
    *(uint8_t*)0x7fff001fef36 = t462;
    *(uint8_t*)0x7fff001fef35 = t463;
    *(uint8_t*)0x7fff001fef34 = t464;
    *(uint8_t*)0x7fff001fef33 = t465;
    *(uint8_t*)0x7fff001fef32 = t466;
    *(uint8_t*)0x7fff001fef31 = t467;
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
    *(uint8_t*)0x7fff001fef67 = t468;
    *(uint8_t*)0x7fff001fef66 = t469;
    *(uint8_t*)0x7fff001fef65 = t470;
    *(uint8_t*)0x7fff001fef64 = t471;
    *(uint8_t*)0x7fff001fef63 = t472;
    *(uint8_t*)0x7fff001fef62 = t473;
    *(uint8_t*)0x7fff001fef61 = t474;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t475;
    *(uint8_t*)0x7fff001fef7e = t476;
    *(uint8_t*)0x7fff001fef7d = t477;
    *(uint8_t*)0x7fff001fef7c = t478;
    *(uint8_t*)0x7fff001fef7b = t479;
    *(uint8_t*)0x7fff001fef7a = t480;
    *(uint8_t*)0x7fff001fef79 = t481;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t482;
    *(uint8_t*)0x7fff001fefbe = t483;
    *(uint8_t*)0x7fff001fefbd = t484;
    *(uint8_t*)0x7fff001fefbc = t485;
    *(uint8_t*)0x7fff001fefbb = t486;
    *(uint8_t*)0x7fff001fefba = t487;
    *(uint8_t*)0x7fff001fefb9 = t488;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b101c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18104e25b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18104e26c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180805b4d: push rbp
    *(uint8_t*)0x7fff001fee37 = t482;
    *(uint8_t*)0x7fff001fee36 = t483;
    *(uint8_t*)0x7fff001fee35 = t484;
    *(uint8_t*)0x7fff001fee34 = t485;
    *(uint8_t*)0x7fff001fee33 = t486;
    *(uint8_t*)0x7fff001fee32 = t487;
    *(uint8_t*)0x7fff001fee31 = t488;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180805b68: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x180805b94: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xdf;
    *(uint8_t*)0x7fff001fed16 = 0x97;
    *(uint8_t*)0x7fff001fed15 = 0x64;
    *(uint8_t*)0x7fff001fed14 = 0x31;
    *(uint8_t*)0x7fff001fed13 = 0xfb;
    *(uint8_t*)0x7fff001fed12 = 0xf1;
    *(uint8_t*)0x7fff001fed11 = 0x37;
    *(uint64_t*)0x7fff001fed10 = v2828;

    // 0x180805c97: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180805cab: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3134;

    // 0x180805cbb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x17c5e0b6b12002eb;

    // 0x180805cc1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3173;

    // 0x180805cd1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x17c5e0b6b12002ec;

    // 0x180805cd7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3203;

    // 0x180805ce5: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3218;

    // 0x180805cf7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x7a;
    *(uint8_t*)0x7fff001fedb6 = 0x20;
    *(uint8_t*)0x7fff001fedb5 = 0xa5;
    *(uint8_t*)0x7fff001fedb4 = 0xd5;
    *(uint8_t*)0x7fff001fedb3 = 0x6b;
    *(uint8_t*)0x7fff001fedb2 = 0x6f;
    *(uint8_t*)0x7fff001fedb1 = 0x3a;
    *(uint64_t*)0x7fff001fedb0 = v3257;

    // 0x180805d00: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t489;
    *(uint8_t*)0x7fff001fed1e = t490;
    *(uint8_t*)0x7fff001fed1d = t491;
    *(uint8_t*)0x7fff001fed1c = t492;
    *(uint8_t*)0x7fff001fed1b = t493;
    *(uint8_t*)0x7fff001fed1a = t494;
    *(uint8_t*)0x7fff001fed19 = t495;
    *(uint64_t*)0x7fff001fed18 = v3270;

    // 0x180805d0c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v3283;

    // 0x180805d18: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t496;
    *(uint8_t*)0x7fff001fed0e = t497;
    *(uint8_t*)0x7fff001fed0d = t498;
    *(uint8_t*)0x7fff001fed0c = t499;
    *(uint8_t*)0x7fff001fed0b = t500;
    *(uint8_t*)0x7fff001fed0a = t501;
    *(uint8_t*)0x7fff001fed09 = t502;
    *(uint64_t*)0x7fff001fed08 = v3296;

    // 0x180805d27: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t503;
    *(uint8_t*)0x7fff001fed06 = t504;
    *(uint8_t*)0x7fff001fed05 = t505;
    *(uint8_t*)0x7fff001fed04 = t506;
    *(uint8_t*)0x7fff001fed03 = t507;
    *(uint8_t*)0x7fff001fed02 = t508;
    *(uint8_t*)0x7fff001fed01 = t509;
    *(uint64_t*)0x7fff001fed00 = v3309;

    // 0x180805d36: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3322;

    // 0x180805d45: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t510;
    *(uint8_t*)0x7fff001fecfe = t511;
    *(uint8_t*)0x7fff001fecfd = t512;
    *(uint8_t*)0x7fff001fecfc = t513;
    *(uint8_t*)0x7fff001fecfb = t514;
    *(uint8_t*)0x7fff001fecfa = t515;
    *(uint8_t*)0x7fff001fecf9 = t516;
    *(uint64_t*)0x7fff001fecf8 = v3335;

    // 0x180805d54: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t517;
    *(uint8_t*)0x7fff001fedbe = t518;
    *(uint8_t*)0x7fff001fedbd = t519;
    *(uint8_t*)0x7fff001fedbc = t520;
    *(uint8_t*)0x7fff001fedbb = t521;
    *(uint8_t*)0x7fff001fedba = t522;
    *(uint8_t*)0x7fff001fedb9 = t523;
    *(uint64_t*)0x7fff001fedb8 = v3348;

    // 0x180805d60: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t524;
    *(uint8_t*)0x7fff001fecde = t525;
    *(uint8_t*)0x7fff001fecdd = t526;
    *(uint8_t*)0x7fff001fecdc = t527;
    *(uint8_t*)0x7fff001fecdb = t528;
    *(uint8_t*)0x7fff001fecda = t529;
    *(uint8_t*)0x7fff001fecd9 = t530;
    *(uint64_t*)0x7fff001fecd8 = v3361;

    // 0x180805d6f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t531;
    *(uint8_t*)0x7fff001fedee = t532;
    *(uint8_t*)0x7fff001feded = t533;
    *(uint8_t*)0x7fff001fedec = t534;
    *(uint8_t*)0x7fff001fedeb = t535;
    *(uint8_t*)0x7fff001fedea = t536;
    *(uint8_t*)0x7fff001fede9 = t537;
    *(uint64_t*)0x7fff001fede8 = v3374;

    // 0x180805d7b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3387;

    // 0x180805d8a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t538;
    *(uint8_t*)0x7fff001fedfe = t539;
    *(uint8_t*)0x7fff001fedfd = t540;
    *(uint8_t*)0x7fff001fedfc = t541;
    *(uint8_t*)0x7fff001fedfb = t542;
    *(uint8_t*)0x7fff001fedfa = t543;
    *(uint8_t*)0x7fff001fedf9 = t544;
    *(uint64_t*)0x7fff001fedf8 = v3400;

    // 0x180805d96: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t545;
    *(uint8_t*)0x7fff001fecd6 = t546;
    *(uint8_t*)0x7fff001fecd5 = t547;
    *(uint8_t*)0x7fff001fecd4 = t548;
    *(uint8_t*)0x7fff001fecd3 = t549;
    *(uint8_t*)0x7fff001fecd2 = t550;
    *(uint8_t*)0x7fff001fecd1 = t551;
    *(uint64_t*)0x7fff001fecd0 = v3413;

    // 0x180805da5: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3426;

    // 0x180805dac: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x180805db0: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x180805dbd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3471;

    // 0x180805dd1: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x180805e0b: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x180805e8a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3582;

    // 0x180805eb3: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x67;
    *(uint8_t*)0x7fff001fed4e = 0xf;
    *(uint8_t*)0x7fff001fed4d = 0xd5;
    *(uint8_t*)0x7fff001fed4c = 0xc8;
    *(uint8_t*)0x7fff001fed4b = 0x58;
    *(uint8_t*)0x7fff001fed4a = 0x12;
    *(uint8_t*)0x7fff001fed49 = 0x8a;
    *(uint64_t*)0x7fff001fed48 = v3691;

    // 0x180805f0b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180805f60: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xe22b039fa3a7026e;

    // 0x180805f9f: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0xdf;
    *(uint8_t*)0x7fff001fed2e = 0x99;
    *(uint8_t*)0x7fff001fed2d = 0x9b;
    *(uint8_t*)0x7fff001fed2c = 0xb2;
    *(uint8_t*)0x7fff001fed2b = 0xfc;
    *(uint8_t*)0x7fff001fed2a = 0x2c;
    *(uint8_t*)0x7fff001fed29 = 0xc8;
    *(uint64_t*)0x7fff001fed28 = v4018;

    // 0x180805faa: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3967;

    // 0x180805fb5: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001fecc7 = t552;
    *(uint8_t*)0x7fff001fecc6 = t553;
    *(uint8_t*)0x7fff001fecc5 = t554;
    *(uint8_t*)0x7fff001fecc4 = t555;
    *(uint8_t*)0x7fff001fecc3 = t556;
    *(uint8_t*)0x7fff001fecc2 = t557;
    *(uint8_t*)0x7fff001fecc1 = t558;
    *(uint64_t*)0x7fff001fecc0 = v4056;

    // 0x180805fe1: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3892;

    // 0x1808061af: cmp r9, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x1808061bc: mov r12d, dword ptr [rcx + r10]
    *(bytes<0>*)<sym> = t560;

    // 0x1808061cc: and ecx, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x1808061d1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t562;
    *(uint8_t*)0x7fff001fed76 = t563;
    *(uint8_t*)0x7fff001fed75 = t564;
    *(uint8_t*)0x7fff001fed74 = t565;
    *(uint8_t*)0x7fff001fed73 = t566;
    *(uint8_t*)0x7fff001fed72 = t567;
    *(uint8_t*)0x7fff001fed71 = t568;
    *(uint64_t*)0x7fff001fed70 = v4675;

    // 0x180806204: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t569;
    *(uint8_t*)0x7fff001fecee = t570;
    *(uint8_t*)0x7fff001feced = t571;
    *(uint8_t*)0x7fff001fecec = t572;
    *(uint8_t*)0x7fff001feceb = t573;
    *(uint8_t*)0x7fff001fecea = t574;
    *(uint8_t*)0x7fff001fece9 = t575;
    *(uint64_t*)0x7fff001fece8 = v4744;

    // 0x1808062fe: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xf2;
    *(uint8_t*)0x7fff001fed46 = 0x5f;
    *(uint8_t*)0x7fff001fed45 = 0xeb;
    *(uint8_t*)0x7fff001fed44 = 0xc7;
    *(uint8_t*)0x7fff001fed43 = 0xcf;
    *(uint8_t*)0x7fff001fed42 = 0xf3;
    *(uint8_t*)0x7fff001fed41 = 0xfe;
    *(uint64_t*)0x7fff001fed40 = v5025;

    // 0x180806318: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x6;

    // 0x180806323: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5080;

    // 0x180806331: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t576;
    *(uint8_t*)0x7fff001fede6 = t577;
    *(uint8_t*)0x7fff001fede5 = t578;
    *(uint8_t*)0x7fff001fede4 = t579;
    *(uint8_t*)0x7fff001fede3 = t580;
    *(uint8_t*)0x7fff001fede2 = t581;
    *(uint8_t*)0x7fff001fede1 = t582;
    *(uint64_t*)0x7fff001fede0 = v4786;

    // 0x18080633c: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t583;
    *(uint8_t*)0x7fff001fedde = t584;
    *(uint8_t*)0x7fff001feddd = t585;
    *(uint8_t*)0x7fff001feddc = t586;
    *(uint8_t*)0x7fff001feddb = t587;
    *(uint8_t*)0x7fff001fedda = t588;
    *(uint8_t*)0x7fff001fedd9 = t589;
    *(uint64_t*)0x7fff001fedd8 = v5119;

    // 0x180806344: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t590;
    *(uint8_t*)0x7fff001fed9e = t591;
    *(uint8_t*)0x7fff001fed9d = t592;
    *(uint8_t*)0x7fff001fed9c = t593;
    *(uint8_t*)0x7fff001fed9b = t594;
    *(uint8_t*)0x7fff001fed9a = t595;
    *(uint8_t*)0x7fff001fed99 = t596;
    *(uint64_t*)0x7fff001fed98 = v5134;

    // 0x180806358: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t597;
    *(uint8_t*)0x7fff001fee26 = t598;
    *(uint8_t*)0x7fff001fee25 = t599;
    *(uint8_t*)0x7fff001fee24 = t600;
    *(uint8_t*)0x7fff001fee23 = t601;
    *(uint8_t*)0x7fff001fee22 = t602;
    *(uint8_t*)0x7fff001fee21 = t603;
    *(uint64_t*)0x7fff001fee20 = v5149;

    // 0x18080636e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5184;

    // 0x180806382: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t604;
    *(uint8_t*)0x7fff001fed36 = t605;
    *(uint8_t*)0x7fff001fed35 = t606;
    *(uint8_t*)0x7fff001fed34 = t607;
    *(uint8_t*)0x7fff001fed33 = t608;
    *(uint8_t*)0x7fff001fed32 = t609;
    *(uint8_t*)0x7fff001fed31 = t610;
    *(uint64_t*)0x7fff001fed30 = v4668;

    // 0x180806389: mov ecx, r14d
    *(bytes<0>*)<sym> = t611;

    // 0x18080638c: neg ecx
    *(bytes<0>*)<sym> = t612;

    // 0x180806393: and ecx, edi
    *(bytes<0>*)<sym> = t613;

    // 0x180806398: sub edx, r14d
    *(bytes<0>*)<sym> = t614;

    // 0x18080639b: shr r12d, 0x14
    *(bytes<0>*)<sym> = t615;

    // 0x18080639f: mov esi, r14d
    *(bytes<0>*)<sym> = t611;

    // 0x1808063a2: shr esi, 0x14
    *(bytes<0>*)<sym> = t616;

    // 0x1808063a5: cmp ecx, 1
    *(bytes<0>*)<sym> = t617;

    // 0x1808063ac: and edx, edi
    *(bytes<0>*)<sym> = t618;

    // 0x1808063ae: cmp edx, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x1808063b5: sub r12d, esi
    *(bytes<0>*)<sym> = t620;

    // 0x1808063bb: shl r12d, 0x14
    *(bytes<0>*)<sym> = t621;

    // 0x1808063bf: lea r9d, [r12 + rdx]
    *(bytes<0>*)<sym> = t622;

    // 0x1808063c3: add r9d, 0x7f8024
    *(bytes<0>*)<sym> = t623;

    // 0x1808063ca: or r12d, edx
    *(bytes<0>*)<sym> = t624;

    // 0x1808064ad: and r15d, 0xff8
    *(bytes<0>*)<sym> = t625;

    // 0x1808064b4: shr r15d, 3
    *(bytes<0>*)<sym> = t626;

    // 0x1808064bd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t627;
    *(uint8_t*)0x7fff001fed5e = t628;
    *(uint8_t*)0x7fff001fed5d = t629;
    *(uint8_t*)0x7fff001fed5c = t630;
    *(uint8_t*)0x7fff001fed5b = t631;
    *(uint8_t*)0x7fff001fed5a = t632;
    *(uint8_t*)0x7fff001fed59 = t633;
    *(uint64_t*)0x7fff001fed58 = v5366;

    // 0x1808064c4: neg ebx
    *(bytes<0>*)<sym> = t634;

    // 0x1808064c9: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = t635;

    // 0x1808064d3: lea eax, [r14 + r15]
    *(bytes<0>*)<sym> = t636;

    // 0x1808064df: neg r12d
    *(bytes<0>*)<sym> = t637;

    // 0x1808064e9: and ebx, r14d
    *(bytes<0>*)<sym> = t638;

    // 0x1808064ec: or ebx, r13d
    *(bytes<0>*)<sym> = t639;

    // 0x1808064f5: sub r14d, r8d
    *(bytes<0>*)<sym> = t640;

    // 0x1808064fe: and r14d, r8d
    *(bytes<0>*)<sym> = t641;

    // 0x18080650a: cmp r14d, r13d
    *(bytes<0>*)<sym> = t642;

    // 0x180806514: cmp r12d, eax
    *(bytes<0>*)<sym> = t643;

    // 0x18080651b: and r14d, r12d
    *(bytes<0>*)<sym> = t644;

    // 0x18080651e: sub r14d, ebx
    *(bytes<0>*)<sym> = t645;

    // 0x180806524: shr r14d, 0x11
    *(bytes<0>*)<sym> = t646;

    // 0x180806533: movzx ecx, r14b
    *(bytes<0>*)<sym> = t647;
    *(bytes<0>*)<sym> = t648;

    // 0x180806537: and ecx, eax
    *(bytes<0>*)<sym> = t649;

    // 0x180806539: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t650;
    *(uint8_t*)0x7fff001fed96 = t651;
    *(uint8_t*)0x7fff001fed95 = t652;
    *(uint8_t*)0x7fff001fed94 = t653;
    *(uint8_t*)0x7fff001fed93 = t654;
    *(uint8_t*)0x7fff001fed92 = t655;
    *(uint8_t*)0x7fff001fed91 = t656;
    *(uint64_t*)0x7fff001fed90 = v5830;

    // 0x180806540: imul r9d, ecx
    *(bytes<0>*)<sym> = t657;

    // 0x180806544: lea eax, [r9 + 0x803f]
    *(bytes<0>*)<sym> = t658;

    // 0x18080654b: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t659;
    *(uint8_t*)0x7fff001fed66 = t660;
    *(uint8_t*)0x7fff001fed65 = t661;
    *(uint8_t*)0x7fff001fed64 = t662;
    *(uint8_t*)0x7fff001fed63 = t663;
    *(uint8_t*)0x7fff001fed62 = t664;
    *(uint8_t*)0x7fff001fed61 = t665;
    *(uint64_t*)0x7fff001fed60 = v5849;

    // 0x180806559: or ecx, edx
    *(bytes<0>*)<sym> = t666;

    // 0x180806560: lea r11d, [r9 + 0x17fff]
    *(bytes<0>*)<sym> = t667;

    // 0x18080656a: sub ebx, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x18080656c: sub ecx, eax
    *(bytes<0>*)<sym> = t669;

    // 0x180806570: and eax, r8d
    *(bytes<0>*)<sym> = t670;

    // 0x180806573: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = t671;
    *(uint8_t*)0x7fff001fedae = t672;
    *(uint8_t*)0x7fff001fedad = t673;
    *(uint8_t*)0x7fff001fedac = t674;
    *(uint32_t*)0x7fff001fedac = v5906;

    // 0x180806579: and edx, edi
    *(bytes<0>*)<sym> = t675;

    // 0x18080657e: and eax, edi
    *(bytes<0>*)<sym> = t676;

    // 0x180806583: and r14d, edi
    *(bytes<0>*)<sym> = t677;

    // 0x180806586: add ecx, 0xf0241
    *(bytes<0>*)<sym> = t678;

    // 0x18080658c: and ecx, edi
    *(bytes<0>*)<sym> = t679;

    // 0x180806591: cmp r14d, esi
    *(bytes<0>*)<sym> = t680;

    // 0x180806598: and edi, ebx
    *(bytes<0>*)<sym> = t681;

    // 0x18080659d: cmp edi, eax
    *(bytes<0>*)<sym> = t682;

    // 0x1808065a3: cmp eax, edx
    *(bytes<0>*)<sym> = t683;

    // 0x1808065aa: cmp ecx, 0x201
    *(bytes<0>*)<sym> = t684;

    // 0x1808065b5: sub r14d, r12d
    *(bytes<0>*)<sym> = t685;

    // 0x1808065b8: movzx eax, r14w
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

    // 0x1808065bc: shr eax, 0xf
    *(bytes<0>*)<sym> = t688;

    // 0x1808065bf: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t689;
    *(uint8_t*)0x7fff001fed56 = t690;
    *(uint8_t*)0x7fff001fed55 = t691;
    *(uint8_t*)0x7fff001fed54 = t692;
    *(uint8_t*)0x7fff001fed53 = t693;
    *(uint8_t*)0x7fff001fed52 = t694;
    *(uint8_t*)0x7fff001fed51 = t695;
    *(uint64_t*)0x7fff001fed50 = v6054;

    // 0x1808065c8: movzx eax, al
    *(bytes<0>*)<sym> = t696;
    *(bytes<0>*)<sym> = t697;

    // 0x1808065cb: and eax, r10d
    *(bytes<0>*)<sym> = t698;

    // 0x1808065d1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t699;
    *(uint8_t*)0x7fff001feda6 = t700;
    *(uint8_t*)0x7fff001feda5 = t701;
    *(uint8_t*)0x7fff001feda4 = t702;
    *(uint8_t*)0x7fff001feda3 = t703;
    *(uint8_t*)0x7fff001feda2 = t704;
    *(uint8_t*)0x7fff001feda1 = t705;
    *(uint64_t*)0x7fff001feda0 = v6084;

    // 0x1808065df: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6106;

    // 0x18080662d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t706;
    *(uint8_t*)0x7fff001fee26 = t707;
    *(uint8_t*)0x7fff001fee25 = t708;
    *(uint8_t*)0x7fff001fee24 = t709;
    *(uint8_t*)0x7fff001fee23 = t710;
    *(uint8_t*)0x7fff001fee22 = t711;
    *(uint8_t*)0x7fff001fee21 = t712;
    *(uint64_t*)0x7fff001fee20 = v6184;

    // 0x180806717: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6461;

    // 0x180806761: cmp r13, rcx
    *(bytes<0>*)<sym> = t713;

    // 0x1808067a0: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t714;
    *(uint8_t*)0x7fff001fedd6 = t715;
    *(uint8_t*)0x7fff001fedd5 = t716;
    *(uint8_t*)0x7fff001fedd4 = t717;
    *(uint8_t*)0x7fff001fedd3 = t718;
    *(uint8_t*)0x7fff001fedd2 = t719;
    *(uint8_t*)0x7fff001fedd1 = t720;
    *(uint64_t*)0x7fff001fedd0 = v6626;

    // 0x1808067eb: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6575;

    // 0x1808067f5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t721;
    *(uint8_t*)0x7fff001fedde = t722;
    *(uint8_t*)0x7fff001feddd = t723;
    *(uint8_t*)0x7fff001feddc = t724;
    *(uint8_t*)0x7fff001feddb = t725;
    *(uint8_t*)0x7fff001fedda = t726;
    *(uint8_t*)0x7fff001fedd9 = t727;
    *(uint64_t*)0x7fff001fedd8 = v6749;

    // 0x180806824: and r11d, eax
    *(bytes<0>*)<sym> = t728;

    // 0x180806827: and ebx, eax
    *(bytes<0>*)<sym> = t729;

    // 0x180806835: cmp r11d, eax
    *(bytes<0>*)<sym> = t730;

    // 0x18080683d: cmp ebx, r11d
    *(bytes<0>*)<sym> = t731;

    // 0x180806843: mov r11d, edx
    *(bytes<0>*)<sym> = t732;

    // 0x180806846: sub r11d, eax
    *(bytes<0>*)<sym> = t733;

    // 0x18080685f: add r8d, esi
    *(bytes<0>*)<sym> = t734;

    // 0x180806862: and r8d, edi
    *(bytes<0>*)<sym> = t735;

    // 0x180806865: imul r15d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t736;

    // 0x18080686d: cmp dword ptr [rbp - 0x84], r8d
    *(bytes<0>*)<sym> = t737;

    // 0x180806874: adc r15d, 0
    *(bytes<0>*)<sym> = t738;

    // 0x180806878: and r15d, 0x1ff
    *(bytes<0>*)<sym> = t739;

    // 0x180806884: add esi, edx
    *(bytes<0>*)<sym> = t740;

    // 0x18080688a: and edi, edx
    *(bytes<0>*)<sym> = t741;

    // 0x18080688e: cmp r11d, esi
    *(bytes<0>*)<sym> = t742;

    // 0x180806896: add r15d, eax
    *(bytes<0>*)<sym> = t743;

    // 0x18080689d: and esi, eax
    *(bytes<0>*)<sym> = t744;

    // 0x18080689f: or esi, edx
    *(bytes<0>*)<sym> = t745;

    // 0x1808068a1: sub edi, esi
    *(bytes<0>*)<sym> = t746;

    // 0x180806941: cmp rsi, rdx
    *(bytes<0>*)<sym> = t747;

    // 0x18080694b: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t748;
    *(uint8_t*)0x7fff001fee46 = t749;
    *(uint8_t*)0x7fff001fee45 = t750;
    *(uint8_t*)0x7fff001fee44 = t751;
    *(uint8_t*)0x7fff001fee43 = t752;
    *(uint8_t*)0x7fff001fee42 = t753;
    *(uint8_t*)0x7fff001fee41 = t754;
    *(uint64_t*)0x7fff001fee40 = v6757;

    // 0x18080694e: adc ebx, 0
    *(bytes<0>*)<sym> = t755;

    // 0x180806951: mov qword ptr [r11 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t756;
    *(uint8_t*)0x7fff001fee7e = t757;
    *(uint8_t*)0x7fff001fee7d = t758;
    *(uint8_t*)0x7fff001fee7c = t759;
    *(uint8_t*)0x7fff001fee7b = t760;
    *(uint8_t*)0x7fff001fee7a = t761;
    *(uint8_t*)0x7fff001fee79 = t762;
    *(uint64_t*)0x7fff001fee78 = v7198;

    // 0x180806984: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t763;
    *(uint8_t*)0x7fff001fede6 = t764;
    *(uint8_t*)0x7fff001fede5 = t765;
    *(uint8_t*)0x7fff001fede4 = t766;
    *(uint8_t*)0x7fff001fede3 = t767;
    *(uint8_t*)0x7fff001fede2 = t768;
    *(uint8_t*)0x7fff001fede1 = t769;
    *(uint64_t*)0x7fff001fede0 = v6795;

    // 0x180806992: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7303;

    // 0x18080699f: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t770;
    *(uint8_t*)0x7fff001fedbe = t771;
    *(uint8_t*)0x7fff001fedbd = t772;
    *(uint8_t*)0x7fff001fedbc = t773;
    *(uint8_t*)0x7fff001fedbb = t774;
    *(uint8_t*)0x7fff001fedba = t775;
    *(uint8_t*)0x7fff001fedb9 = t776;
    *(uint64_t*)0x7fff001fedb8 = v7283;

    // 0x1808069e9: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t777;
    *(uint8_t*)0x7fff001feebe = t778;
    *(uint8_t*)0x7fff001feebd = t779;
    *(uint8_t*)0x7fff001feebc = t780;
    *(uint8_t*)0x7fff001feebb = t781;
    *(uint8_t*)0x7fff001feeba = t782;
    *(uint8_t*)0x7fff001feeb9 = t783;
    *(uint64_t*)0x7fff001feeb8 = v7486;

    // 0x180806a70: mov qword ptr [r11 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t784;
    *(uint8_t*)0x7fff001feec6 = t785;
    *(uint8_t*)0x7fff001feec5 = t786;
    *(uint8_t*)0x7fff001feec4 = t787;
    *(uint8_t*)0x7fff001feec3 = t788;
    *(uint8_t*)0x7fff001feec2 = t789;
    *(uint8_t*)0x7fff001feec1 = t790;
    *(uint64_t*)0x7fff001feec0 = v7669;

    // 0x180806ab3: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7750;

    // 0x180806ac1: mov qword ptr [r11 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t791;
    *(uint8_t*)0x7fff001feece = t792;
    *(uint8_t*)0x7fff001feecd = t793;
    *(uint8_t*)0x7fff001feecc = t794;
    *(uint8_t*)0x7fff001feecb = t795;
    *(uint8_t*)0x7fff001feeca = t796;
    *(uint8_t*)0x7fff001feec9 = t797;
    *(uint64_t*)0x7fff001feec8 = v7780;

    // 0x180806afe: cmp qword ptr [rbp - 0xf0], 0
    *(bytes<0>*)<sym> = v5025;

    // 0x180806b4e: mov qword ptr [rdi + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t798;
    *(uint8_t*)0x7fff001feee6 = t799;
    *(uint8_t*)0x7fff001feee5 = t800;
    *(uint8_t*)0x7fff001feee4 = t801;
    *(uint8_t*)0x7fff001feee3 = t802;
    *(uint8_t*)0x7fff001feee2 = t803;
    *(uint8_t*)0x7fff001feee1 = t804;
    *(uint64_t*)0x7fff001feee0 = v7924;

    // 0x180806b90: and eax, edx
    *(bytes<0>*)<sym> = t805;

    // 0x180806ba3: movzx eax, al
    *(bytes<0>*)<sym> = t806;
    *(bytes<0>*)<sym> = t807;

    // 0x180806bb4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t808;
    *(uint8_t*)0x7fff001fedce = t809;
    *(uint8_t*)0x7fff001fedcd = t810;
    *(uint8_t*)0x7fff001fedcc = t811;
    *(uint8_t*)0x7fff001fedcb = t812;
    *(uint8_t*)0x7fff001fedca = t813;
    *(uint8_t*)0x7fff001fedc9 = t814;
    *(uint64_t*)0x7fff001fedc8 = v8042;

    // 0x180806c32: mov qword ptr [r14 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t815;
    *(uint8_t*)0x7fff001fef0e = t816;
    *(uint8_t*)0x7fff001fef0d = t817;
    *(uint8_t*)0x7fff001fef0c = t818;
    *(uint8_t*)0x7fff001fef0b = t819;
    *(uint8_t*)0x7fff001fef0a = t820;
    *(uint8_t*)0x7fff001fef09 = t821;
    *(uint64_t*)0x7fff001fef08 = v8213;

    // 0x180806c90: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t822;
    *(uint8_t*)0x7fff001fee16 = t823;
    *(uint8_t*)0x7fff001fee15 = t824;
    *(uint8_t*)0x7fff001fee14 = t825;
    *(uint8_t*)0x7fff001fee13 = t826;
    *(uint8_t*)0x7fff001fee12 = t827;
    *(uint8_t*)0x7fff001fee11 = t828;
    *(uint64_t*)0x7fff001fee10 = v8307;

    // 0x180806c97: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t829;
    *(uint8_t*)0x7fff001fedee = t830;
    *(uint8_t*)0x7fff001feded = t831;
    *(uint8_t*)0x7fff001fedec = t832;
    *(uint8_t*)0x7fff001fedeb = t833;
    *(uint8_t*)0x7fff001fedea = t834;
    *(uint8_t*)0x7fff001fede9 = t835;
    *(uint64_t*)0x7fff001fede8 = v8322;

    // 0x180806cc0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8383;

    // 0x180806d46: mov qword ptr [rsi + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t836;
    *(uint8_t*)0x7fff001fef36 = t837;
    *(uint8_t*)0x7fff001fef35 = t838;
    *(uint8_t*)0x7fff001fef34 = t839;
    *(uint8_t*)0x7fff001fef33 = t840;
    *(uint8_t*)0x7fff001fef32 = t841;
    *(uint8_t*)0x7fff001fef31 = t842;
    *(uint64_t*)0x7fff001fef30 = v8517;

    // 0x180806d78: mov qword ptr [rsi + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t843;
    *(uint8_t*)0x7fff001fef7e = t844;
    *(uint8_t*)0x7fff001fef7d = t845;
    *(uint8_t*)0x7fff001fef7c = t846;
    *(uint8_t*)0x7fff001fef7b = t847;
    *(uint8_t*)0x7fff001fef7a = t848;
    *(uint8_t*)0x7fff001fef79 = t849;
    *(uint64_t*)0x7fff001fef78 = v8572;

    // 0x180806d90: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8619;

    // 0x180806d9b: mov qword ptr [rsi + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = t850;
    *(uint8_t*)0x7fff001fefd6 = t851;
    *(uint8_t*)0x7fff001fefd5 = t852;
    *(uint8_t*)0x7fff001fefd4 = t853;
    *(uint8_t*)0x7fff001fefd3 = t854;
    *(uint8_t*)0x7fff001fefd2 = t855;
    *(uint8_t*)0x7fff001fefd1 = t856;
    *(uint64_t*)0x7fff001fefd0 = v8638;

    // 0x180806def: mov qword ptr [rsi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t857;
    *(uint8_t*)0x7fff001fefde = t858;
    *(uint8_t*)0x7fff001fefdd = t859;
    *(uint8_t*)0x7fff001fefdc = t860;
    *(uint8_t*)0x7fff001fefdb = t861;
    *(uint8_t*)0x7fff001fefda = t862;
    *(uint8_t*)0x7fff001fefd9 = t863;
    *(uint64_t*)0x7fff001fefd8 = v8735;

    // 0x180806e51: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v8826;

    // 0x180806e74: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8853;

    // 0x180806e90: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t864;
    *(uint8_t*)0x7fff001feff6 = t865;
    *(uint8_t*)0x7fff001feff5 = t866;
    *(uint8_t*)0x7fff001feff4 = t867;
    *(uint8_t*)0x7fff001feff3 = t868;
    *(uint8_t*)0x7fff001feff2 = t869;
    *(uint8_t*)0x7fff001feff1 = t870;
    *(uint64_t*)0x7fff001feff0 = v8886;

    // 0x1803e3a10: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x1803e3a15;

    // 0x1803e3a1d: call 0x18004b6f4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x1803e3a22;

    // 0x18004b6f4: push r15
    *(uint8_t*)0x7fff001feff7 = t871;
    *(uint8_t*)0x7fff001feff6 = t872;
    *(uint8_t*)0x7fff001feff5 = t873;
    *(uint8_t*)0x7fff001feff4 = t874;
    *(uint8_t*)0x7fff001feff3 = t875;
    *(uint8_t*)0x7fff001feff2 = t876;
    *(uint8_t*)0x7fff001feff1 = t877;
    *(uint64_t*)0x7fff001feff0 = v9099;

    // 0x18004b6f6: push r14
    *(uint8_t*)0x7fff001fefef = t878;
    *(uint8_t*)0x7fff001fefee = t879;
    *(uint8_t*)0x7fff001fefed = t880;
    *(uint8_t*)0x7fff001fefec = t881;
    *(uint8_t*)0x7fff001fefeb = t882;
    *(uint8_t*)0x7fff001fefea = t883;
    *(uint8_t*)0x7fff001fefe9 = t884;
    *(uint64_t*)0x7fff001fefe8 = v9103;

    // 0x18004b6f8: push r13
    *(uint8_t*)0x7fff001fefe7 = t885;
    *(uint8_t*)0x7fff001fefe6 = t886;
    *(uint8_t*)0x7fff001fefe5 = t887;
    *(uint8_t*)0x7fff001fefe4 = t888;
    *(uint8_t*)0x7fff001fefe3 = t889;
    *(uint8_t*)0x7fff001fefe2 = t890;
    *(uint8_t*)0x7fff001fefe1 = t891;
    *(uint64_t*)0x7fff001fefe0 = v9123;

    // 0x18004b6fa: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9113;

    // 0x18004b6fc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t892;
    *(uint8_t*)0x7fff001fefd6 = t893;
    *(uint8_t*)0x7fff001fefd5 = t894;
    *(uint8_t*)0x7fff001fefd4 = t895;
    *(uint8_t*)0x7fff001fefd3 = t896;
    *(uint8_t*)0x7fff001fefd2 = t897;
    *(uint8_t*)0x7fff001fefd1 = t898;
    *(uint64_t*)0x7fff001fefd0 = v9119;

    // 0x18004b6fd: push rdi
    *(uint8_t*)0x7fff001fefcf = t899;
    *(uint8_t*)0x7fff001fefce = t900;
    *(uint8_t*)0x7fff001fefcd = t901;
    *(uint8_t*)0x7fff001fefcc = t902;
    *(uint8_t*)0x7fff001fefcb = t903;
    *(uint8_t*)0x7fff001fefca = t904;
    *(uint8_t*)0x7fff001fefc9 = t905;
    *(uint64_t*)0x7fff001fefc8 = v9077;

    // 0x18004b6fe: push rbp
    *(uint8_t*)0x7fff001fefc7 = t906;
    *(uint8_t*)0x7fff001fefc6 = t907;
    *(uint8_t*)0x7fff001fefc5 = t908;
    *(uint8_t*)0x7fff001fefc4 = t909;
    *(uint8_t*)0x7fff001fefc3 = t910;
    *(uint8_t*)0x7fff001fefc2 = t911;
    *(uint8_t*)0x7fff001fefc1 = t912;
    *(uint64_t*)0x7fff001fefc0 = v9133;

    // 0x18004b6ff: push rbx
    *(uint8_t*)0x7fff001fefbf = t913;
    *(uint8_t*)0x7fff001fefbe = t914;
    *(uint8_t*)0x7fff001fefbd = t915;
    *(uint8_t*)0x7fff001fefbc = t916;
    *(uint8_t*)0x7fff001fefbb = t917;
    *(uint8_t*)0x7fff001fefba = t918;
    *(uint8_t*)0x7fff001fefb9 = t919;
    *(uint64_t*)0x7fff001fefb8 = v9111;

    // 0x18004b73d: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9314;

    // 0x18004b742: cmp rax, qword ptr [rdx + 0x10]
    *(bytes<0>*)<sym> = v9314;

    // 0x18004b7bf: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x18004b80d: cmp r9, r10
    *(bytes<0>*)<sym> = t920;

    // 0x18004b810: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fefa7 = t921;
    *(uint8_t*)0x7fff001fefa6 = t922;
    *(uint8_t*)0x7fff001fefa5 = t923;
    *(uint8_t*)0x7fff001fefa4 = t924;
    *(uint8_t*)0x7fff001fefa3 = t925;
    *(uint8_t*)0x7fff001fefa2 = t926;
    *(uint8_t*)0x7fff001fefa1 = t927;
    *(uint64_t*)0x7fff001fefa0 = v9395;

    // 0x18004b819: cmp rax, rcx
    *(bytes<0>*)<sym> = t928;

    // 0x18004b820: mov qword ptr [rsp + 0x78], r9
    *(uint8_t*)0x7fff001fefaf = t929;
    *(uint8_t*)0x7fff001fefae = t930;
    *(uint8_t*)0x7fff001fefad = t931;
    *(uint8_t*)0x7fff001fefac = t932;
    *(uint8_t*)0x7fff001fefab = t933;
    *(uint8_t*)0x7fff001fefaa = t934;
    *(uint8_t*)0x7fff001fefa9 = t935;
    *(uint64_t*)0x7fff001fefa8 = v9459;

    // 0x18004b862: call r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x80;
    *(uint8_t*)0x7fff001fef2a = 0x4;
    *(uint8_t*)0x7fff001fef29 = 0xb8;
    *(uint64_t*)0x7fff001fef28 = 0x18004b865;

    // 0x3f1107c8385eedcf: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t936;
    *(uint8_t*)0x81e7ae07cd24c47e = t936;

    // 0x3f1107c8385eedd1: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t937;
    *(uint8_t*)0x81e7ae07cd24c47e = t937;

    // 0x3f1107c8385eedd3: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t938;
    *(uint8_t*)0x81e7ae07cd24c47e = t938;

    // 0x3f1107c8385eedd5: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t939;
    *(uint8_t*)0x81e7ae07cd24c47e = t939;

    // 0x3f1107c8385eedd7: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t940;
    *(uint8_t*)0x81e7ae07cd24c47e = t940;

    // 0x3f1107c8385eedd9: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t941;
    *(uint8_t*)0x81e7ae07cd24c47e = t941;

    // 0x3f1107c8385eeddb: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t942;
    *(uint8_t*)0x81e7ae07cd24c47e = t942;

    // 0x3f1107c8385eeddd: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t943;
    *(uint8_t*)0x81e7ae07cd24c47e = t943;

    // 0x3f1107c8385eeddf: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t944;
    *(uint8_t*)0x81e7ae07cd24c47e = t944;

    // 0x3f1107c8385eede1: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t945;
    *(uint8_t*)0x81e7ae07cd24c47e = t945;

    // 0x3f1107c8385eede3: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t946;
    *(uint8_t*)0x81e7ae07cd24c47e = t946;

    // 0x3f1107c8385eede5: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t947;
    *(uint8_t*)0x81e7ae07cd24c47e = t947;

    // 0x3f1107c8385eede7: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t948;
    *(uint8_t*)0x81e7ae07cd24c47e = t948;

    // 0x3f1107c8385eede9: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t949;
    *(uint8_t*)0x81e7ae07cd24c47e = t949;

    // 0x3f1107c8385eedeb: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t950;
    *(uint8_t*)0x81e7ae07cd24c47e = t950;

    // 0x3f1107c8385eeded: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t951;
    *(uint8_t*)0x81e7ae07cd24c47e = t951;

    // 0x3f1107c8385eedef: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t952;
    *(uint8_t*)0x81e7ae07cd24c47e = t952;

    // 0x3f1107c8385eedf1: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t953;
    *(uint8_t*)0x81e7ae07cd24c47e = t953;

    // 0x3f1107c8385eedf3: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t954;
    *(uint8_t*)0x81e7ae07cd24c47e = t954;

    // 0x3f1107c8385eedf5: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t955;
    *(uint8_t*)0x81e7ae07cd24c47e = t955;

    // 0x3f1107c8385eedf7: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t956;
    *(uint8_t*)0x81e7ae07cd24c47e = t956;

    // 0x3f1107c8385eedf9: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t957;
    *(uint8_t*)0x81e7ae07cd24c47e = t957;

    // 0x3f1107c8385eedfb: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t958;
    *(uint8_t*)0x81e7ae07cd24c47e = t958;

    // 0x3f1107c8385eedfd: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t959;
    *(uint8_t*)0x81e7ae07cd24c47e = t959;

    // 0x3f1107c8385eedff: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t960;
    *(uint8_t*)0x81e7ae07cd24c47e = t960;

    // 0x3f1107c8385eee01: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t961;
    *(uint8_t*)0x81e7ae07cd24c47e = t961;

    // 0x3f1107c8385eee03: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t962;
    *(uint8_t*)0x81e7ae07cd24c47e = t962;

    // 0x3f1107c8385eee05: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t963;
    *(uint8_t*)0x81e7ae07cd24c47e = t963;

    // 0x3f1107c8385eee07: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t964;
    *(uint8_t*)0x81e7ae07cd24c47e = t964;

    // 0x3f1107c8385eee09: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t965;
    *(uint8_t*)0x81e7ae07cd24c47e = t965;

    // 0x3f1107c8385eee0b: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t966;
    *(uint8_t*)0x81e7ae07cd24c47e = t966;

    // 0x3f1107c8385eee0d: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t967;
    *(uint8_t*)0x81e7ae07cd24c47e = t967;

    // 0x3f1107c8385eee0f: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t968;
    *(uint8_t*)0x81e7ae07cd24c47e = t968;

    // 0x3f1107c8385eee11: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t969;
    *(uint8_t*)0x81e7ae07cd24c47e = t969;

    // 0x3f1107c8385eee13: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t970;
    *(uint8_t*)0x81e7ae07cd24c47e = t970;

    // 0x3f1107c8385eee15: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t971;
    *(uint8_t*)0x81e7ae07cd24c47e = t971;

    // 0x3f1107c8385eee17: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t972;
    *(uint8_t*)0x81e7ae07cd24c47e = t972;

    // 0x3f1107c8385eee19: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t973;
    *(uint8_t*)0x81e7ae07cd24c47e = t973;

    // 0x3f1107c8385eee1b: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t974;
    *(uint8_t*)0x81e7ae07cd24c47e = t974;

    // 0x3f1107c8385eee1d: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t975;
    *(uint8_t*)0x81e7ae07cd24c47e = t975;

    // 0x3f1107c8385eee1f: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t976;
    *(uint8_t*)0x81e7ae07cd24c47e = t976;

    // 0x3f1107c8385eee21: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t977;
    *(uint8_t*)0x81e7ae07cd24c47e = t977;

    // 0x3f1107c8385eee23: add byte ptr [rax], al
    *(uint8_t*)0x81e7ae07cd24c47e = t978;
    *(uint8_t*)0x81e7ae07cd24c47e = t978;
```
