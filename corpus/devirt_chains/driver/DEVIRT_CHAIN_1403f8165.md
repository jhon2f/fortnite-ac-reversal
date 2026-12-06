# Devirtualized pseudocode — chain driver_1403f8165

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f8165` |
| seed | `0x7603751f4350b4d3` |
| insns_emulated | `3676` |
| expected_insns | `1112` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd93f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1041 |
| raw mem_writes | 6325 |
| stmts after lifting | 2446 |
| constant-only writes before fold | 1088 |
| constant-only writes after fold  | 1088 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 576 |
| CSE duplicate RHS avoided | 94 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd93f2
```

## CSE common sub-expressions

```
    t1 = (v4577 ^ v4573)
    t2 = (v4579 * v4573)
    t3 = (v4590 >> 0x3c)
    t4 = (v4599 >> 0x20)
    t5 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
    t6 = (v4608 ^ v4586)
    t7 = (v4627 * v4573)
    t8 = (v4640 ^ v4638)
    t9 = (v4644 * v4638)
   t10 = (v4655 >> 0x3c)
   t11 = (v4664 >> 0x20)
   t12 = (v4666 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
   t13 = (v4682 ^ v4680)
   t14 = (v4686 * v4680)
   t15 = (v4697 >> 0x3c)
   t16 = (v4706 >> 0x20)
   t17 = (v4708 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
   t18 = (v4673 ^ v4651)
   t19 = (v4722 * v4638)
   t20 = (v4715 ^ v4693)
   t21 = (v4733 * v4680)
   t22 = (v4740 ^ v4729)
   t23 = (v4751 ^ v4744)
   t24 = (v4762 ^ v4760)
   t25 = (v4764 * v4760)
   t26 = (v4775 >> 0x3c)
   t27 = (v4784 >> 0x20)
   t28 = (v4786 >> (zext<64>(extract<7:0>(v4777)) & 0x3f))
   t29 = (v4793 ^ v4771)
   t30 = (v4800 * v4760)
   t31 = (v4807 ^ v4729)
   t32 = (v4818 ^ v4811)
   t33 = (v4829 - v4827)
   t34 = (v4634 ^ v4729)
   t35 = (v4872 + v4854)
   t36 = (v4820 | v4753)
   t37 = concat(0x0, ((v4894 == 1) ? 0x1 : 0x0))
   t38 = (v4900 ^ v4898)
   t39 = (v4902 * v4898)
   t40 = (v4913 >> 0x3c)
   t41 = (v4922 >> 0x20)
   t42 = (v4924 >> (zext<64>(extract<7:0>(v4915)) & 0x3f))
   t43 = (v4931 ^ v4909)
   t44 = (v4938 * v4898)
   t45 = (v4945 ^ v4729)
   t46 = concat(0x0, ((v4964 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4970)
   t48 = (v4995 ^ v4991)
   t49 = (v4997 * v4991)
   t50 = (v5008 >> 0x3c)
   t51 = (v5017 >> 0x20)
   t52 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t53 = (v5035 ^ v5033)
   t54 = (v5037 * v5033)
   t55 = (v5048 >> 0x3c)
   t56 = (v5057 >> 0x20)
   t57 = (v5059 >> (zext<64>(extract<7:0>(v5050)) & 0x3f))
   t58 = (v5026 ^ v5004)
   t59 = (v5073 * v4991)
   t60 = (v5066 ^ v5044)
   t61 = (v5084 * v5033)
   t62 = (v5091 ^ v5080)
   t63 = (v5102 ^ v5095)
   t64 = (v5113 ^ v5111)
   t65 = (v5115 * v5111)
   t66 = (v5126 >> 0x3c)
   t67 = (v5135 >> 0x20)
   t68 = (v5137 >> (zext<64>(extract<7:0>(v5128)) & 0x3f))
   t69 = (v5144 ^ v5122)
   t70 = (v5151 * v5111)
   t71 = (v5158 ^ v5080)
   t72 = (v5169 ^ v5162)
   t73 = (v5180 ^ v5178)
   t74 = (v5182 * v5178)
   t75 = (v5193 >> 0x3c)
   t76 = (v5202 >> 0x20)
   t77 = (v5204 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
   t78 = (v5171 | v5104)
   t79 = (v5211 ^ v5189)
   t80 = (v5225 * v5178)
   t81 = (v5232 ^ v5080)
   t82 = (v5243 ^ v5236)
   t83 = (v4874 * v4978)
   t84 = (v5278 - v5252)
   t85 = (v5245 | v5218)
   t86 = concat(0x0, ((v5304 == 1) ? 0x1 : 0x0))
   t87 = (v5342 ^ v5340)
   t88 = (v5344 * v5340)
   t89 = (v5355 >> 0x3c)
   t90 = (v5364 >> 0x20)
   t91 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
   t92 = zext<?>(v5395)
   t93 = (v5373 ^ v5351)
   t94 = (v5414 * v5340)
   t95 = (v5421 ^ v5080)
   t96 = (v5288 + v5252)
   t97 = (v5425 - v5432)
   t98 = (v5448 + v5440)
   t99 = (v5450 * v5396)
  t100 = (v5458 + v5432)
  t101 = (v5472 ^ v5470)
  t102 = (v5474 * v5470)
  t103 = (v5485 >> 0x3c)
  t104 = (v5494 >> 0x20)
  t105 = (v5496 >> (zext<64>(extract<7:0>(v5487)) & 0x3f))
  t106 = (v5503 ^ v5481)
  t107 = (v5519 ^ v5517)
  t108 = (v5521 * v5517)
  t109 = (v5532 >> 0x3c)
  t110 = (v5541 >> 0x20)
  t111 = (v5543 >> (zext<64>(extract<7:0>(v5534)) & 0x3f))
  t112 = (v5510 * v5470)
  t113 = (v5550 ^ v5528)
  t114 = (v5561 * v5517)
  t115 = (v5568 ^ v5557)
  t116 = (v5581 ^ v5579)
  t117 = (v5583 * v5579)
  t118 = (v5594 >> 0x3c)
  t119 = (v5603 >> 0x20)
  t120 = (v5605 >> (zext<64>(extract<7:0>(v5596)) & 0x3f))
  t121 = (v5619 ^ v5572)
  t122 = (v5612 ^ v5590)
  t123 = (v5628 * v5579)
  t124 = (v5635 ^ v5557)
  t125 = (v5646 ^ v5639)
  t126 = (v5648 | v5621)
  t127 = (v5664 ^ v5662)
  t128 = (v5666 * v5662)
  t129 = (v5677 >> 0x3c)
  t130 = (v5686 >> 0x20)
  t131 = (v5688 >> (zext<64>(extract<7:0>(v5679)) & 0x3f))
  t132 = (v5695 ^ v5673)
  t133 = (v5702 * v5662)
  t134 = (v5709 ^ v5557)
  t135 = (v5720 ^ v5713)
  t136 = (v5751 - v5462)
  t137 = (v5722 | v5655)
  t138 = concat(0x0, ((v5783 == 1) ? 0x1 : 0x0))
  t139 = (v5817 ^ v5815)
  t140 = (v5819 * v5815)
  t141 = (v5830 >> 0x3c)
  t142 = (v5839 >> 0x20)
  t143 = (v5841 >> (zext<64>(extract<7:0>(v5832)) & 0x3f))
  t144 = (v5848 ^ v5826)
  t145 = (v5855 * v5815)
  t146 = (v5862 ^ v5557)
  t147 = (v5884 - v5462)
  t148 = (v5902 + v5894)
  t149 = (v5935 - v5927)
  t150 = zext<?>(v5964)
  t151 = zext<?>(v5967)
  t152 = zext<?>(v5978)
  t153 = zext<?>(v5990)
  t154 = zext<?>(v5999)
  t155 = zext<?>(v6027)
  t156 = zext<?>(v6032)
  t157 = concat(0x0, ((v6052 == 0) ? 0x1 : 0x0))
  t158 = concat(0x0, (((~(v6065) & ~(v6069)) == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v6073)
  t160 = zext<?>(v6084)
  t161 = zext<?>(v6093)
  t162 = zext<?>(v6102)
  t163 = zext<?>(v6110)
  t164 = zext<?>(v6119)
  t165 = zext<?>(v6127)
  t166 = zext<?>(v6135)
  t167 = zext<?>(v6152)
  t168 = zext<?>(v6155)
  t169 = concat(extract<63:8>(v6120), (((~(v6165) & ~(v6169)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v6173)
  t171 = concat(extract<63:8>(v6174), ((v6187 == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, ((((~(v6065) & ~(v6069)) == 1) ? 0x1 : 0x0) & ((v6187 == 1) ? 0x1 : 0x0)))
  t173 = concat(0x0, (((((~(v6065) & ~(v6069)) == 1) ? 0x1 : 0x0) & ((v6187 == 1) ? 0x1 : 0x0)) | (((~(v6165) & ~(v6169)) == 1) ? 0x1 : 0x0)))
  t174 = concat(extract<63:8>(v6103), ((v6210 == 0) ? 0x1 : 0x0))
  t175 = concat(extract<63:8>(v6120), ((v6210 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((v6052 == 0) ? 0x1 : 0x0) & ((v6210 == 1) ? 0x1 : 0x0)))
  t177 = concat(0x0, ((((v6052 == 0) ? 0x1 : 0x0) & ((v6210 == 1) ? 0x1 : 0x0)) | ((v6210 == 0) ? 0x1 : 0x0)))
  t178 = concat(0x0, (((((v6052 == 0) ? 0x1 : 0x0) & ((v6210 == 1) ? 0x1 : 0x0)) | ((v6210 == 0) ? 0x1 : 0x0)) + extract<7:0>(v6155)))
  t179 = concat(0x0, (0x16 - (((((v6052 == 0) ? 0x1 : 0x0) & ((v6210 == 1) ? 0x1 : 0x0)) | ((v6210 == 0) ? 0x1 : 0x0)) + extract<7:0>(v6155))))
  t180 = concat(0x0, ((0x16 - (((((v6052 == 0) ? 0x1 : 0x0) & ((v6210 == 1) ? 0x1 : 0x0)) | ((v6210 == 0) ? 0x1 : 0x0)) + extract<7:0>(v6155))) + (((((~(v6065) & ~(v6069)) == 1) ? 0x1 : 0x0) & ((v6187 == 1) ? 0x1 : 0x0)) | (((~(v6165) & ~(v6169)) == 1) ? 0x1 : 0x0))))
  t181 = zext<?>(v6255)
  t182 = zext<?>(v6258)
  t183 = zext<?>(v6266)
  t184 = zext<?>(v6274)
  t185 = (v6284 ^ v6282)
  t186 = (v6286 * v6282)
  t187 = (v6297 >> 0x3c)
  t188 = (v6306 >> 0x20)
  t189 = (v6308 >> (zext<64>(extract<7:0>(v6299)) & 0x3f))
  t190 = (v6315 ^ v6293)
  t191 = (v6322 * v6282)
  t192 = (v6335 ^ v6333)
  t193 = (v6337 * v6333)
  t194 = (v6348 >> 0x3c)
  t195 = (v6357 >> 0x20)
  t196 = (v6359 >> (zext<64>(extract<7:0>(v6350)) & 0x3f))
  t197 = (v6366 ^ v6344)
  t198 = (v6373 * v6333)
  t199 = (v6329 ^ v6380)
  t200 = (v6393 ^ v6391)
  t201 = (v6395 * v6391)
  t202 = (v6406 >> 0x3c)
  t203 = (v6415 >> 0x20)
  t204 = (v6417 >> (zext<64>(extract<7:0>(v6408)) & 0x3f))
  t205 = (v6431 ^ v6384)
  t206 = (v6424 ^ v6402)
  t207 = (v6440 * v6391)
  t208 = (v6447 ^ v6380)
  t209 = (v6458 ^ v6451)
  t210 = (v6460 | v6433)
  t211 = concat(extract<63:8>(v6467), ((v6472 == 1) ? 0x1 : 0x0))
  t212 = (v6478 ^ v6476)
  t213 = (v6480 * v6476)
  t214 = (v6491 >> 0x3c)
  t215 = (v6500 >> 0x20)
  t216 = (v6502 >> (zext<64>(extract<7:0>(v6493)) & 0x3f))
  t217 = concat(extract<63:8>(v6467), 0x0)
  t218 = (v6509 ^ v6487)
  t219 = (v6523 * v6476)
  t220 = (v6530 ^ v6380)
  t221 = concat(0x0, ((v6556 == 1) ? 0x1 : 0x0))
  t222 = (v6275 ^ v6560)
  t223 = (v6562 * v6560)
  t224 = (v6573 >> 0x3c)
  t225 = (v6582 >> 0x20)
  t226 = (v6584 >> (zext<64>(extract<7:0>(v6575)) & 0x3f))
  t227 = (v6591 ^ v6569)
  t228 = (v6609 * v6560)
  t229 = (v6616 ^ v6380)
  t230 = -(v5927)
  t231 = (v6643 + v6620)
  t232 = (v6645 + v6635)
  t233 = (v5462 + v2792)
  t234 = (v6693 + v6685)
  t235 = (v6797 - v6741)
  t236 = (v6807 * v4971)
  t237 = (v6809 + v6741)
  t238 = (v6815 - v6809)
  t239 = (v6809 + v6833)
  t240 = (v6799 - v6837)
  t241 = zext<?>(v6855)
  t242 = zext<?>(v6858)
  t243 = (v6859 + v6859)
  t244 = (v6874 + v6853)
  t245 = (v6876 - v6866)
  t246 = (v6896 & v6894)
  t247 = (v6884 & v6894)
  t248 = (v6886 & v6894)
  t249 = (v6919 * v5396)
  t250 = (v6823 + v6833)
  t251 = (v6925 + v6921)
  t252 = (v6935 >> 0x24)
  t253 = (v6944 >> 0x23)
  t254 = zext<?>(v6953)
  t255 = concat(0x0, (((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v6978)
  t257 = zext<?>(v6994)
  t258 = zext<?>(v7003)
  t259 = (v6912 - v6823)
  t260 = zext<?>(v7020)
  t261 = (v7021 << 0x24)
  t262 = (v7012 + v7029)
  t263 = (v7036 - v6833)
  t264 = (v7044 - v6921)
  t265 = (v7060 - v6921)
  t266 = zext<?>(v7135)
  t267 = zext<?>(v7138)
  t268 = (v7139 + v7139)
  t269 = (v7133 + v7154)
  t270 = (v7156 & v7158)
  t271 = -(v7146)
  t272 = (v7167 + v7133)
  t273 = (v7175 + 0x1b47eec1)
  t274 = (v7191 >> 0x21)
  t275 = (v7200 >> 0x20)
  t276 = zext<?>(v7209)
  t277 = (v7183 & v7158)
  t278 = concat(0x0, (((~(v7233) & ~(v7237)) == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v7241)
  t280 = zext<?>(v7283)
  t281 = zext<?>(v7292)
  t282 = zext<?>(v7301)
  t283 = (v7302 << 0x21)
  t284 = (v7310 | v7217)
  t285 = (v7341 - v7317)
  t286 = (v7351 * v7355)
  t287 = (v7333 - v7317)
  t288 = (v7361 - v7357)
  t289 = (v7388 + v7380)
  t290 = (v7353 - v7357)
  t291 = (v7357 + v7317)
  t292 = (v7406 + v7410)
  t293 = (v7398 - v7410)
  t294 = (v7466 * v7355)
  t295 = (v7464 - v7470)
  t296 = (v7493 - v7454)
  t297 = (v7485 + v7468)
  t298 = (v7524 + v7495)
  t299 = (v7566 - v7564)
  t300 = (v7576 + v7568)
  t301 = (v7629 - v7133)
  t302 = (v7639 | v7355)
  t303 = (v7641 | v7620)
  t304 = (v7631 * v7655)
  t305 = (v7662 + v7627)
  t306 = (v7627 - v5325)
  t307 = (v7685 * v7355)
  t308 = (v7719 * v7355)
  t309 = (v7355 * v7725)
  t310 = (v7731 + v7721)
  t311 = (v7721 - v7741)
  t312 = (v7764 + v7756)
  t313 = (v7766 * v7611)
  t314 = (v7756 - v7774)
  t315 = (v7797 + v7789)
  t316 = (v7725 + v7822)
  t317 = (v7842 - v7592)
  t318 = (v7864 + v7856)
  t319 = (v7886 * v7880)
  t320 = (v6620 - v7906)
  t321 = (v7922 + v7914)
  t322 = (v7940 + v7932)
  t323 = (v4468 + v7495)
  t324 = (v7967 - v7952)
  t325 = (v7969 * v7620)
  t326 = (v7992 - v7952)
  t327 = (v7994 - v7977)
  t328 = (v8039 * v7433)
  t329 = (v8046 + v7414)
  t330 = (v8145 - v8138)
  t331 = (v8147 * v7655)
  t332 = (v8155 + v8138)
  t333 = (v8178 + v3663)
  t334 = (v8180 + v7952)
  t335 = (v8188 + v7977)
  t336 = (v8256 - v8258)
  t337 = (v8260 * v7655)
  t338 = (v8268 + v8258)
  t339 = (v8300 - v8293)
  t340 = (v8310 + v8302)
  t341 = (v8312 * v7655)
  t342 = (v8326 + v8320)
  t343 = (v8357 - v8365)
  t344 = (v8353 + v8365)
  t345 = (v8365 + v8375)
  t346 = (v8395 - v8387)
  t347 = (v8405 * v5396)
  t348 = (v8411 - v8379)
  t349 = (v8379 + v8375)
  t350 = (v8413 - v8375)
  t351 = (v8429 - v8407)
  t352 = (v8421 + v8407)
  t353 = (v8397 - v8407)
  t354 = (v7906 + v2792)
  t355 = (v8512 + v8504)
  t356 = (v7727 + v2943)
  t357 = (v8541 + v7741)
  t358 = (v8549 + v7774)
  t359 = (v8597 + v8589)
  t360 = (v8599 + v6748)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2050)
  t369 = extract<55:48>(v2050)
  t370 = extract<47:40>(v2050)
  t371 = extract<39:32>(v2050)
  t372 = extract<31:24>(v2050)
  t373 = extract<23:16>(v2050)
  t374 = extract<15:8>(v2050)
  t375 = extract<63:56>(v2054)
  t376 = extract<55:48>(v2054)
  t377 = extract<47:40>(v2054)
  t378 = extract<39:32>(v2054)
  t379 = extract<31:24>(v2054)
  t380 = extract<23:16>(v2054)
  t381 = extract<15:8>(v2054)
  t382 = extract<63:56>(v2058)
  t383 = extract<55:48>(v2058)
  t384 = extract<47:40>(v2058)
  t385 = extract<39:32>(v2058)
  t386 = extract<31:24>(v2058)
  t387 = extract<23:16>(v2058)
  t388 = extract<15:8>(v2058)
  t389 = extract<63:56>(v2056)
  t390 = extract<55:48>(v2056)
  t391 = extract<47:40>(v2056)
  t392 = extract<39:32>(v2056)
  t393 = extract<31:24>(v2056)
  t394 = extract<23:16>(v2056)
  t395 = extract<15:8>(v2056)
  t396 = extract<63:56>(v2051)
  t397 = extract<55:48>(v2051)
  t398 = extract<47:40>(v2051)
  t399 = extract<39:32>(v2051)
  t400 = extract<31:24>(v2051)
  t401 = extract<23:16>(v2051)
  t402 = extract<15:8>(v2051)
  t403 = extract<63:56>(v2053)
  t404 = extract<55:48>(v2053)
  t405 = extract<47:40>(v2053)
  t406 = extract<39:32>(v2053)
  t407 = extract<31:24>(v2053)
  t408 = extract<23:16>(v2053)
  t409 = extract<15:8>(v2053)
  t410 = extract<63:56>(v2055)
  t411 = extract<55:48>(v2055)
  t412 = extract<47:40>(v2055)
  t413 = extract<39:32>(v2055)
  t414 = extract<31:24>(v2055)
  t415 = extract<23:16>(v2055)
  t416 = extract<15:8>(v2055)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = extract<63:56>(v2403)
  t425 = extract<55:48>(v2403)
  t426 = extract<47:40>(v2403)
  t427 = extract<39:32>(v2403)
  t428 = extract<31:24>(v2403)
  t429 = extract<23:16>(v2403)
  t430 = extract<15:8>(v2403)
  t431 = extract<63:56>(v2059)
  t432 = extract<55:48>(v2059)
  t433 = extract<47:40>(v2059)
  t434 = extract<39:32>(v2059)
  t435 = extract<31:24>(v2059)
  t436 = extract<23:16>(v2059)
  t437 = extract<15:8>(v2059)
  t438 = extract<63:56>(v2049)
  t439 = extract<55:48>(v2049)
  t440 = extract<47:40>(v2049)
  t441 = extract<39:32>(v2049)
  t442 = extract<31:24>(v2049)
  t443 = extract<23:16>(v2049)
  t444 = extract<15:8>(v2049)
  t445 = extract<63:56>(v2805)
  t446 = extract<55:48>(v2805)
  t447 = extract<47:40>(v2805)
  t448 = extract<39:32>(v2805)
  t449 = extract<31:24>(v2805)
  t450 = extract<23:16>(v2805)
  t451 = extract<15:8>(v2805)
  t452 = extract<63:56>(v2818)
  t453 = extract<55:48>(v2818)
  t454 = extract<47:40>(v2818)
  t455 = extract<39:32>(v2818)
  t456 = extract<31:24>(v2818)
  t457 = extract<23:16>(v2818)
  t458 = extract<15:8>(v2818)
  t459 = extract<63:56>(v2897)
  t460 = extract<55:48>(v2897)
  t461 = extract<47:40>(v2897)
  t462 = extract<39:32>(v2897)
  t463 = extract<31:24>(v2897)
  t464 = extract<23:16>(v2897)
  t465 = extract<15:8>(v2897)
  t466 = extract<63:56>(v2930)
  t467 = extract<55:48>(v2930)
  t468 = extract<47:40>(v2930)
  t469 = extract<39:32>(v2930)
  t470 = extract<31:24>(v2930)
  t471 = extract<23:16>(v2930)
  t472 = extract<15:8>(v2930)
  t473 = extract<63:56>(v2956)
  t474 = extract<55:48>(v2956)
  t475 = extract<47:40>(v2956)
  t476 = extract<39:32>(v2956)
  t477 = extract<31:24>(v2956)
  t478 = extract<23:16>(v2956)
  t479 = extract<15:8>(v2956)
  t480 = extract<63:56>(v2982)
  t481 = extract<55:48>(v2982)
  t482 = extract<47:40>(v2982)
  t483 = extract<39:32>(v2982)
  t484 = extract<31:24>(v2982)
  t485 = extract<23:16>(v2982)
  t486 = extract<15:8>(v2982)
  t487 = extract<63:56>(v2995)
  t488 = extract<55:48>(v2995)
  t489 = extract<47:40>(v2995)
  t490 = extract<39:32>(v2995)
  t491 = extract<31:24>(v2995)
  t492 = extract<23:16>(v2995)
  t493 = extract<15:8>(v2995)
  t494 = extract<63:56>(v3008)
  t495 = extract<55:48>(v3008)
  t496 = extract<47:40>(v3008)
  t497 = extract<39:32>(v3008)
  t498 = extract<31:24>(v3008)
  t499 = extract<23:16>(v3008)
  t500 = extract<15:8>(v3008)
  t501 = extract<63:56>(v3021)
  t502 = extract<55:48>(v3021)
  t503 = extract<47:40>(v3021)
  t504 = extract<39:32>(v3021)
  t505 = extract<31:24>(v3021)
  t506 = extract<23:16>(v3021)
  t507 = extract<15:8>(v3021)
  t508 = extract<63:56>(v3034)
  t509 = extract<55:48>(v3034)
  t510 = extract<47:40>(v3034)
  t511 = extract<39:32>(v3034)
  t512 = extract<31:24>(v3034)
  t513 = extract<23:16>(v3034)
  t514 = extract<15:8>(v3034)
  t515 = extract<63:56>(v3047)
  t516 = extract<55:48>(v3047)
  t517 = extract<47:40>(v3047)
  t518 = extract<39:32>(v3047)
  t519 = extract<31:24>(v3047)
  t520 = extract<23:16>(v3047)
  t521 = extract<15:8>(v3047)
  t522 = extract<63:56>(v3434)
  t523 = extract<55:48>(v3434)
  t524 = extract<47:40>(v3434)
  t525 = extract<39:32>(v3434)
  t526 = extract<31:24>(v3434)
  t527 = extract<23:16>(v3434)
  t528 = extract<15:8>(v3434)
  t529 = extract<63:56>(v3564)
  t530 = extract<55:48>(v3564)
  t531 = extract<47:40>(v3564)
  t532 = extract<39:32>(v3564)
  t533 = extract<31:24>(v3564)
  t534 = extract<23:16>(v3564)
  t535 = extract<15:8>(v3564)
  t536 = extract<63:56>(v4854)
  t537 = extract<55:48>(v4854)
  t538 = extract<47:40>(v4854)
  t539 = extract<39:32>(v4854)
  t540 = extract<31:24>(v4854)
  t541 = extract<23:16>(v4854)
  t542 = extract<15:8>(v4854)
  t543 = (v4949 - v4956)
  t544 = (extract<31:0>(v4968) & extract<31:0>(v4896))
  t545 = extract<63:56>(v4971)
  t546 = extract<55:48>(v4971)
  t547 = extract<47:40>(v4971)
  t548 = extract<39:32>(v4971)
  t549 = extract<31:24>(v4970)
  t550 = extract<23:16>(v4970)
  t551 = extract<15:8>(v4970)
  t552 = (extract<31:0>(v5393) & 0x1)
  t553 = extract<63:56>(v5396)
  t554 = extract<55:48>(v5396)
  t555 = extract<47:40>(v5396)
  t556 = extract<39:32>(v5396)
  t557 = extract<31:24>(v5395)
  t558 = extract<23:16>(v5395)
  t559 = extract<15:8>(v5395)
  t560 = extract<63:56>(v5866)
  t561 = extract<55:48>(v5866)
  t562 = extract<47:40>(v5866)
  t563 = extract<39:32>(v5866)
  t564 = extract<31:24>(v5866)
  t565 = extract<23:16>(v5866)
  t566 = extract<15:8>(v5866)
  t567 = extract<31:0>(v5962)
  t568 = -(v5964)
  t569 = (v5967 & 0x1fff)
  t570 = (0x582e79c8 - extract<31:0>(v5962))
  t571 = (v5990 & 0x1fff)
  t572 = (v6027 >> 0xd)
  t573 = (extract<15:0>(v5978) - extract<15:0>(v5999))
  t574 = (v6032 + extract<31:0>(v6054))
  t575 = (0x2c173 - v6073)
  t576 = -(v6073)
  t577 = (v6093 & 0x1fff)
  t578 = (v6084 + extract<31:0>(v6071))
  t579 = (0x1fff & v6110)
  t580 = (v6110 << 0xd)
  t581 = (v6127 | v5999)
  t582 = extract<31:0>(v6030)
  t583 = (v6152 >> 0x1a)
  t584 = (extract<15:0>(v6102) - extract<15:0>(v6119))
  t585 = (0x2c173 + extract<31:0>(v6071))
  t586 = (v6173 & 0x1fff)
  t587 = ((0x16 - (((((v6052 == 0) ? 0x1 : 0x0) & ((v6210 == 1) ? 0x1 : 0x0)) | ((v6210 == 0) ? 0x1 : 0x0)) + extract<7:0>(v6155))) + (((((~(v6065) & ~(v6069)) == 1) ? 0x1 : 0x0) & ((v6187 == 1) ? 0x1 : 0x0)) | (((~(v6165) & ~(v6169)) == 1) ? 0x1 : 0x0)))
  t588 = zext<?>(v6254)
  t589 = (v6255 << 0x1a)
  t590 = (v6135 & 0x3ffffff)
  t591 = (v6266 | v6258)
  t592 = (v6534 - v6541)
  t593 = extract<63:56>(v6748)
  t594 = extract<55:48>(v6748)
  t595 = extract<47:40>(v6748)
  t596 = extract<39:32>(v6748)
  t597 = extract<31:24>(v6748)
  t598 = extract<23:16>(v6748)
  t599 = extract<15:8>(v6748)
  t600 = extract<31:0>(v6853)
  t601 = (v6855 & 0xa8d90afb)
  t602 = (extract<31:0>(v6946) & 0x16fee3c)
  t603 = (v6912 - v6905)
  t604 = (extract<31:0>(v6976) | v6953)
  t605 = (v6905 - v6898)
  t606 = (extract<31:0>(v6937) + zext<?>(v6988))
  t607 = (v6994 - v6978)
  t608 = (v7003 + 0x8b7f71e)
  t609 = extract<31:0>(v7133)
  t610 = (v7135 & 0x1b47eec1)
  t611 = (extract<31:0>(v7202) & 0xf1595c2)
  t612 = (v7217 - v7160)
  t613 = (extract<31:0>(v7239) | v7209)
  t614 = (v7160 - v7154)
  t615 = extract<63:56>(v7259)
  t616 = extract<55:48>(v7259)
  t617 = extract<47:40>(v7259)
  t618 = extract<39:32>(v7259)
  t619 = extract<31:24>(v7259)
  t620 = extract<23:16>(v7259)
  t621 = extract<15:8>(v7259)
  t622 = extract<63:56>(v7125)
  t623 = extract<55:48>(v7125)
  t624 = extract<47:40>(v7125)
  t625 = extract<39:32>(v7125)
  t626 = extract<31:24>(v7125)
  t627 = extract<23:16>(v7125)
  t628 = extract<15:8>(v7125)
  t629 = (extract<31:0>(v7193) + zext<?>(v7251))
  t630 = (v7283 - v7241)
  t631 = (v7292 + 0x478acae1)
  t632 = extract<63:56>(v7317)
  t633 = extract<55:48>(v7317)
  t634 = extract<47:40>(v7317)
  t635 = extract<39:32>(v7317)
  t636 = extract<31:24>(v7317)
  t637 = extract<23:16>(v7317)
  t638 = extract<15:8>(v7317)
  t639 = extract<63:56>(v7414)
  t640 = extract<55:48>(v7414)
  t641 = extract<47:40>(v7414)
  t642 = extract<39:32>(v7414)
  t643 = extract<31:24>(v7414)
  t644 = extract<23:16>(v7414)
  t645 = extract<15:8>(v7414)
  t646 = extract<63:56>(v7433)
  t647 = extract<55:48>(v7433)
  t648 = extract<47:40>(v7433)
  t649 = extract<39:32>(v7433)
  t650 = extract<31:24>(v7433)
  t651 = extract<23:16>(v7433)
  t652 = extract<15:8>(v7433)
  t653 = extract<63:56>(v7470)
  t654 = extract<55:48>(v7470)
  t655 = extract<47:40>(v7470)
  t656 = extract<39:32>(v7470)
  t657 = extract<31:24>(v7470)
  t658 = extract<23:16>(v7470)
  t659 = extract<15:8>(v7470)
  t660 = extract<63:56>(v7503)
  t661 = extract<55:48>(v7503)
  t662 = extract<47:40>(v7503)
  t663 = extract<39:32>(v7503)
  t664 = extract<31:24>(v7503)
  t665 = extract<23:16>(v7503)
  t666 = extract<15:8>(v7503)
  t667 = extract<63:56>((v4468 + v7495))
  t668 = extract<55:48>((v4468 + v7495))
  t669 = extract<47:40>((v4468 + v7495))
  t670 = extract<39:32>((v4468 + v7495))
  t671 = extract<31:24>((v4468 + v7495))
  t672 = extract<23:16>((v4468 + v7495))
  t673 = extract<15:8>((v4468 + v7495))
  t674 = extract<63:56>(v7545)
  t675 = extract<55:48>(v7545)
  t676 = extract<47:40>(v7545)
  t677 = extract<39:32>(v7545)
  t678 = extract<31:24>(v7545)
  t679 = extract<23:16>(v7545)
  t680 = extract<15:8>(v7545)
  t681 = extract<63:56>(v7666)
  t682 = extract<55:48>(v7666)
  t683 = extract<47:40>(v7666)
  t684 = extract<39:32>(v7666)
  t685 = extract<31:24>(v7666)
  t686 = extract<23:16>(v7666)
  t687 = extract<15:8>(v7666)
  t688 = extract<63:56>(v7685)
  t689 = extract<55:48>(v7685)
  t690 = extract<47:40>(v7685)
  t691 = extract<39:32>(v7685)
  t692 = extract<31:24>(v7685)
  t693 = extract<23:16>(v7685)
  t694 = extract<15:8>(v7685)
  t695 = extract<63:56>(v7704)
  t696 = extract<55:48>(v7704)
  t697 = extract<47:40>(v7704)
  t698 = extract<39:32>(v7704)
  t699 = extract<31:24>(v7704)
  t700 = extract<23:16>(v7704)
  t701 = extract<15:8>(v7704)
  t702 = extract<63:56>(v7741)
  t703 = extract<55:48>(v7741)
  t704 = extract<47:40>(v7741)
  t705 = extract<39:32>(v7741)
  t706 = extract<31:24>(v7741)
  t707 = extract<23:16>(v7741)
  t708 = extract<15:8>(v7741)
  t709 = extract<63:56>(v7774)
  t710 = extract<55:48>(v7774)
  t711 = extract<47:40>(v7774)
  t712 = extract<39:32>(v7774)
  t713 = extract<31:24>(v7774)
  t714 = extract<23:16>(v7774)
  t715 = extract<15:8>(v7774)
  t716 = extract<63:56>(v7952)
  t717 = extract<55:48>(v7952)
  t718 = extract<47:40>(v7952)
  t719 = extract<39:32>(v7952)
  t720 = extract<31:24>(v7952)
  t721 = extract<23:16>(v7952)
  t722 = extract<15:8>(v7952)
  t723 = extract<63:56>(v7977)
  t724 = extract<55:48>(v7977)
  t725 = extract<47:40>(v7977)
  t726 = extract<39:32>(v7977)
  t727 = extract<31:24>(v7977)
  t728 = extract<23:16>(v7977)
  t729 = extract<15:8>(v7977)
  t730 = extract<63:56>(v8050)
  t731 = extract<55:48>(v8050)
  t732 = extract<47:40>(v8050)
  t733 = extract<39:32>(v8050)
  t734 = extract<31:24>(v8050)
  t735 = extract<23:16>(v8050)
  t736 = extract<15:8>(v8050)
  t737 = extract<63:56>(v8071)
  t738 = extract<55:48>(v8071)
  t739 = extract<47:40>(v8071)
  t740 = extract<39:32>(v8071)
  t741 = extract<31:24>(v8071)
  t742 = extract<23:16>(v8071)
  t743 = extract<15:8>(v8071)
  t744 = extract<63:56>(v8159)
  t745 = extract<55:48>(v8159)
  t746 = extract<47:40>(v8159)
  t747 = extract<39:32>(v8159)
  t748 = extract<31:24>(v8159)
  t749 = extract<23:16>(v8159)
  t750 = extract<15:8>(v8159)
  t751 = extract<63:56>(v8204)
  t752 = extract<55:48>(v8204)
  t753 = extract<47:40>(v8204)
  t754 = extract<39:32>(v8204)
  t755 = extract<31:24>(v8204)
  t756 = extract<23:16>(v8204)
  t757 = extract<15:8>(v8204)
  t758 = extract<63:56>(v8237)
  t759 = extract<55:48>(v8237)
  t760 = extract<47:40>(v8237)
  t761 = extract<39:32>(v8237)
  t762 = extract<31:24>(v8237)
  t763 = extract<23:16>(v8237)
  t764 = extract<15:8>(v8237)
  t765 = extract<63:56>(v8272)
  t766 = extract<55:48>(v8272)
  t767 = extract<47:40>(v8272)
  t768 = extract<39:32>(v8272)
  t769 = extract<31:24>(v8272)
  t770 = extract<23:16>(v8272)
  t771 = extract<15:8>(v8272)
  t772 = extract<63:56>(v8334)
  t773 = extract<55:48>(v8334)
  t774 = extract<47:40>(v8334)
  t775 = extract<39:32>(v8334)
  t776 = extract<31:24>(v8334)
  t777 = extract<23:16>(v8334)
  t778 = extract<15:8>(v8334)
  t779 = extract<63:56>(v8485)
  t780 = extract<55:48>(v8485)
  t781 = extract<47:40>(v8485)
  t782 = extract<39:32>(v8485)
  t783 = extract<31:24>(v8485)
  t784 = extract<23:16>(v8485)
  t785 = extract<15:8>(v8485)
  t786 = extract<63:56>(v8522)
  t787 = extract<55:48>(v8522)
  t788 = extract<47:40>(v8522)
  t789 = extract<39:32>(v8522)
  t790 = extract<31:24>(v8522)
  t791 = extract<23:16>(v8522)
  t792 = extract<15:8>(v8522)
  t793 = extract<7:0>(v8675)
  t794 = (0x2 * extract<7:0>(v8675))
  t795 = (0x3 * extract<7:0>(v8675))
  t796 = (0x4 * extract<7:0>(v8675))
  t797 = (0x5 * extract<7:0>(v8675))
  t798 = (0x6 * extract<7:0>(v8675))
  t799 = (0x7 * extract<7:0>(v8675))
  t800 = (0x8 * extract<7:0>(v8675))
  t801 = (0x9 * extract<7:0>(v8675))
  t802 = (0xa * extract<7:0>(v8675))
  t803 = (0xb * extract<7:0>(v8675))
  t804 = (0xc * extract<7:0>(v8675))
  t805 = (0xd * extract<7:0>(v8675))
  t806 = (0xe * extract<7:0>(v8675))
  t807 = (0xf * extract<7:0>(v8675))
  t808 = (0x10 * extract<7:0>(v8675))
  t809 = (0x11 * extract<7:0>(v8675))
  t810 = (0x12 * extract<7:0>(v8675))
  t811 = (0x13 * extract<7:0>(v8675))
  t812 = (0x14 * extract<7:0>(v8675))
  t813 = (0x15 * extract<7:0>(v8675))
  t814 = (0x16 * extract<7:0>(v8675))
  t815 = (0x17 * extract<7:0>(v8675))
  t816 = (0x18 * extract<7:0>(v8675))
  t817 = (0x19 * extract<7:0>(v8675))
  t818 = (0x1a * extract<7:0>(v8675))
  t819 = (0x1b * extract<7:0>(v8675))
  t820 = (0x1c * extract<7:0>(v8675))
  t821 = (0x1d * extract<7:0>(v8675))
  t822 = (0x1e * extract<7:0>(v8675))
  t823 = (0x1f * extract<7:0>(v8675))
  t824 = (0x20 * extract<7:0>(v8675))
  t825 = (0x21 * extract<7:0>(v8675))
  t826 = (0x22 * extract<7:0>(v8675))
  t827 = (0x23 * extract<7:0>(v8675))
  t828 = (0x24 * extract<7:0>(v8675))
  t829 = (0x25 * extract<7:0>(v8675))
  t830 = (0x26 * extract<7:0>(v8675))
  t831 = (0x27 * extract<7:0>(v8675))
  t832 = (0x28 * extract<7:0>(v8675))
  t833 = (0x29 * extract<7:0>(v8675))
  t834 = (0x2a * extract<7:0>(v8675))
  t835 = (0x2b * extract<7:0>(v8675))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421e188d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404cc7a1: mov rbp, rsp
    rbp = v2770;

    // 0x1404cc7ab: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1404cc7b6: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1404cc7bf: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1404cc7d0: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1404cc7d8: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1404cc808: mov rax, rdx
    rax = v2833;

    // 0x1404cc80e: mov rdx, rcx
    rdx = v2869;

    // 0x1404cc821: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1404cc82d: imul r8, r10
    r8 = v2889;

    // 0x1404cc837: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1404cc846: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1404cc855: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1404cc864: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1404cc870: mov r15, qword ptr [r12 + 0xf8]
    r15 = v2053;

    // 0x1404cc87f: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1404cc88b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1404cc897: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x1404cc8a6: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1404cc8b5: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1404cc8dc: mov r8, rcx
    r8 = v2869;

    // 0x1404cc8ef: imul r9, r10
    r9 = v3094;

    // 0x1404cc914: mov r8, rcx
    r8 = v2869;

    // 0x1404cc927: imul r9, r10
    r9 = v3156;

    // 0x1404cc94c: mov r8, rcx
    r8 = v2869;

    // 0x1404cc95f: imul r9, r10
    r9 = v3218;

    // 0x1404cc984: mov rdi, rcx
    rdi = v2869;

    // 0x1404cc997: imul r8, r10
    r8 = v3280;

    // 0x1404cc9bc: mov rdi, rcx
    rdi = v2869;

    // 0x1404cc9cf: imul r8, r10
    r8 = v3342;

    // 0x1404cc9f4: mov rdi, rcx
    rdi = v2869;

    // 0x1404cca07: imul r8, r10
    r8 = v3404;

    // 0x1404cca1b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3008;

    // 0x1404cca30: mov rsi, rcx
    rsi = v2869;

    // 0x1404cca43: imul rdi, r10
    rdi = v3468;

    // 0x1404cca68: mov rsi, rcx
    rsi = v2869;

    // 0x1404cca7b: imul rdi, r10
    rdi = v3530;

    // 0x1404cca7f: mov rbx, r10
    rbx = v2863;

    // 0x1404cca85: mov r8, rax
    r8 = v2867;

    // 0x1404cca95: mov rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x1404ccac4: mov rdx, rcx
    rdx = v2869;

    // 0x1404ccacd: mov r10, r8
    r10 = v3552;

    // 0x1404ccae5: imul rdx, rbx
    rdx = v3649;

    // 0x1404ccafa: mov r9, rdi
    r9 = v3663;

    // 0x1404ccb18: mov rax, qword ptr [rbp - 0x98]
    rax = v2943;

    // 0x1404ccb22: mov rdi, rdx
    rdi = v3708;

    // 0x1404ccb35: imul r8, rbx
    r8 = v3728;

    // 0x1404ccb5a: mov rdi, rdx
    rdi = v3708;

    // 0x1404ccb6d: imul r8, rbx
    r8 = v3790;

    // 0x1404ccb9c: imul rdi, rbx
    rdi = v3848;

    // 0x1404ccbd0: imul r15, rbx
    r15 = v3915;

    // 0x1404ccc27: sub rcx, r8
    rcx = v4026;

    // 0x1404ccc3a: add r15, r8
    r15 = v4052;

    // 0x1404ccc41: add r15, rdi
    r15 = v4060;

    // 0x1404ccc44: mov rax, qword ptr [rbp - 0x48]
    rax = v2969;

    // 0x1404ccc48: mov rcx, rax
    rcx = v4080;

    // 0x1404ccc78: add rdi, r8
    rdi = v4093;

    // 0x1404ccc88: mov rcx, r11
    rcx = v2835;

    // 0x1404cccbd: mov r9, rdi
    r9 = v4112;

    // 0x1404cccca: mov r14, rdi
    r14 = v4112;

    // 0x1404ccd0c: mov r11, rdi
    r11 = v4112;

    // 0x1404ccd15: mov r10, rcx
    r10 = v4129;

    // 0x1404ccd74: mov rax, qword ptr [rbp - 0x98]
    rax = v2943;

    // 0x1404ccd9b: mov r13, r10
    r13 = v4336;

    // 0x1404ccda1: imul r9, qword ptr [rbp - 0x18]
    r9 = v4506;

    // 0x1404ccdd0: mov r9, qword ptr [rbp - 0x50]
    r9 = v3047;

    // 0x1404ccdd4: mov rdx, r9
    rdx = v4575;

    // 0x1404ccdd7: xor rdx, rax
    rdx = t1;

    // 0x1404ccdda: imul rdx, rax
    rdx = t2;

    // 0x1404ccdde: mov rcx, rdx
    rcx = v4586;

    // 0x1404ccde1: shr rcx, 0x3c
    rcx = t3;

    // 0x1404ccde5: mov r10, rdx
    r10 = v4586;

    // 0x1404ccde8: shr r10, 0x20
    r10 = t4;

    // 0x1404ccdec: shr r10, cl
    r10 = t5;

    // 0x1404ccdf4: add r8, rdi
    r8 = v4565;

    // 0x1404ccdf7: xor r10, rdx
    r10 = t6;

    // 0x1404ccdfa: imul r10, rax
    r10 = t7;

    // 0x1404cce08: mov r11, r9
    r11 = v4575;

    // 0x1404cce0b: mov rbx, r9
    rbx = v4575;

    // 0x1404cce0e: xor r11, rdi
    r11 = t8;

    // 0x1404cce11: imul r11, rdi
    r11 = t9;

    // 0x1404cce15: mov rcx, r11
    rcx = v4651;

    // 0x1404cce18: shr rcx, 0x3c
    rcx = t10;

    // 0x1404cce1c: mov r9, r11
    r9 = v4651;

    // 0x1404cce1f: shr r9, 0x20
    r9 = t11;

    // 0x1404cce23: shr r9, cl
    r9 = t12;

    // 0x1404cce30: mov rdx, rbx
    rdx = v4642;

    // 0x1404cce33: mov r14, rbx
    r14 = v4642;

    // 0x1404cce36: xor rdx, rax
    rdx = t13;

    // 0x1404cce39: imul rdx, rax
    rdx = t14;

    // 0x1404cce3d: mov rcx, rdx
    rcx = v4693;

    // 0x1404cce40: shr rcx, 0x3c
    rcx = t15;

    // 0x1404cce44: mov rbx, rdx
    rbx = v4693;

    // 0x1404cce47: shr rbx, 0x20
    rbx = t16;

    // 0x1404cce4b: shr rbx, cl
    rbx = t17;

    // 0x1404cce4e: xor r9, r11
    r9 = t18;

    // 0x1404cce51: imul r9, rdi
    r9 = t19;

    // 0x1404cce55: xor rbx, rdx
    rbx = t20;

    // 0x1404cce58: imul rbx, rax
    rbx = t21;

    // 0x1404cce5c: xor rbx, r9
    rbx = t22;

    // 0x1404cce69: xor r11, rbx
    r11 = t23;

    // 0x1404cce76: mov rdx, r14
    rdx = v4684;

    // 0x1404cce79: xor rdx, rax
    rdx = t24;

    // 0x1404cce7c: imul rdx, rax
    rdx = t25;

    // 0x1404cce80: mov rcx, rdx
    rcx = v4771;

    // 0x1404cce83: shr rcx, 0x3c
    rcx = t26;

    // 0x1404cce87: mov rdi, rdx
    rdi = v4771;

    // 0x1404cce8a: shr rdi, 0x20
    rdi = t27;

    // 0x1404cce8e: shr rdi, cl
    rdi = t28;

    // 0x1404cce91: xor rdi, rdx
    rdi = t29;

    // 0x1404cce94: imul rdi, rax
    rdi = t30;

    // 0x1404cce98: xor rdi, r9
    rdi = t31;

    // 0x1404ccea5: xor rax, rdi
    rax = t32;

    // 0x1404cceaf: mov rdx, qword ptr [rbp - 8]
    rdx = v2995;

    // 0x1404cceb3: sub rdx, rcx
    rdx = t33;

    // 0x1404ccebf: xor r10, r9
    r10 = t34;

    // 0x1404cced0: add rdi, r10
    rdi = t35;

    // 0x1404cced5: or rax, r11
    rax = t36;

    // 0x1404cced8: sete bl
    rbx = t37;

    // 0x1404ccee5: mov rdx, r14
    rdx = v4684;

    // 0x1404ccee8: xor rdx, rax
    rdx = t38;

    // 0x1404cceeb: imul rdx, rax
    rdx = t39;

    // 0x1404cceef: mov rcx, rdx
    rcx = v4909;

    // 0x1404ccef2: shr rcx, 0x3c
    rcx = t40;

    // 0x1404ccef6: mov r11, rdx
    r11 = v4909;

    // 0x1404ccef9: shr r11, 0x20
    r11 = t41;

    // 0x1404ccefd: shr r11, cl
    r11 = t42;

    // 0x1404ccf00: xor r11, rdx
    r11 = t43;

    // 0x1404ccf03: imul r11, rax
    r11 = t44;

    // 0x1404ccf07: xor r11, r9
    r11 = t45;

    // 0x1404ccf1c: sete al
    rax = t46;

    // 0x1404ccf1f: and eax, ebx
    rax = t47;

    // 0x1404ccf21: mov r10, rax
    r10 = v4971;

    // 0x1404ccf32: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2897;

    // 0x1404ccf39: mov rbx, r12
    rbx = v4993;

    // 0x1404ccf3c: xor rbx, r11
    rbx = t48;

    // 0x1404ccf3f: imul rbx, r11
    rbx = t49;

    // 0x1404ccf43: mov rcx, rbx
    rcx = v5004;

    // 0x1404ccf46: shr rcx, 0x3c
    rcx = t50;

    // 0x1404ccf4a: mov r9, rbx
    r9 = v5004;

    // 0x1404ccf4d: shr r9, 0x20
    r9 = t51;

    // 0x1404ccf51: shr r9, cl
    r9 = t52;

    // 0x1404ccf5e: mov rdx, r12
    rdx = v4993;

    // 0x1404ccf61: xor rdx, rax
    rdx = t53;

    // 0x1404ccf64: imul rdx, rax
    rdx = t54;

    // 0x1404ccf68: mov rcx, rdx
    rcx = v5044;

    // 0x1404ccf6b: shr rcx, 0x3c
    rcx = t55;

    // 0x1404ccf6f: mov r14, rdx
    r14 = v5044;

    // 0x1404ccf72: shr r14, 0x20
    r14 = t56;

    // 0x1404ccf76: shr r14, cl
    r14 = t57;

    // 0x1404ccf79: xor r9, rbx
    r9 = t58;

    // 0x1404ccf7c: imul r9, r11
    r9 = t59;

    // 0x1404ccf80: xor r14, rdx
    r14 = t60;

    // 0x1404ccf83: imul r14, rax
    r14 = t61;

    // 0x1404ccf87: xor r14, r9
    r14 = t62;

    // 0x1404ccf94: xor r11, r14
    r11 = t63;

    // 0x1404ccfa1: mov rdx, r12
    rdx = v4993;

    // 0x1404ccfa4: xor rdx, rax
    rdx = t64;

    // 0x1404ccfa7: imul rdx, rax
    rdx = t65;

    // 0x1404ccfab: mov rcx, rdx
    rcx = v5122;

    // 0x1404ccfae: shr rcx, 0x3c
    rcx = t66;

    // 0x1404ccfb2: mov r14, rdx
    r14 = v5122;

    // 0x1404ccfb5: shr r14, 0x20
    r14 = t67;

    // 0x1404ccfb9: shr r14, cl
    r14 = t68;

    // 0x1404ccfbc: xor r14, rdx
    r14 = t69;

    // 0x1404ccfbf: imul r14, rax
    r14 = t70;

    // 0x1404ccfc3: xor r14, r9
    r14 = t71;

    // 0x1404ccfd0: xor rbx, r14
    rbx = t72;

    // 0x1404ccfdd: mov rdx, r12
    rdx = v4993;

    // 0x1404ccfe0: xor rdx, rax
    rdx = t73;

    // 0x1404ccfe3: imul rdx, rax
    rdx = t74;

    // 0x1404ccfe7: mov rcx, rdx
    rcx = v5189;

    // 0x1404ccfea: shr rcx, 0x3c
    rcx = t75;

    // 0x1404ccfee: mov r14, rdx
    r14 = v5189;

    // 0x1404ccff1: shr r14, 0x20
    r14 = t76;

    // 0x1404ccff5: shr r14, cl
    r14 = t77;

    // 0x1404ccff8: or rbx, r11
    rbx = t78;

    // 0x1404ccffb: xor r14, rdx
    r14 = t79;

    // 0x1404ccffe: imul r14, rax
    r14 = t80;

    // 0x1404cd002: xor r14, r9
    r14 = t81;

    // 0x1404cd00f: xor rax, r14
    rax = t82;

    // 0x1404cd012: imul rdi, r10
    rdi = t83;

    // 0x1404cd019: mov r14, qword ptr [rbp - 0x18]
    r14 = v3542;

    // 0x1404cd02e: sub r11, rdi
    r11 = t84;

    // 0x1404cd031: imul r11, rcx
    r11 = v5280;

    // 0x1404cd038: or rax, rbx
    rax = t85;

    // 0x1404cd045: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3810;

    // 0x1404cd049: mov rax, qword ptr [rax + rcx]
    rax = v3682;

    // 0x1404cd05e: mov rax, qword ptr [rax + rsi]
    rax = v3682;

    // 0x1404cd066: sete r10b
    r10 = t86;

    // 0x1404cd074: mov rdx, r12
    rdx = v4993;

    // 0x1404cd077: xor rdx, rax
    rdx = t87;

    // 0x1404cd07a: imul rdx, rax
    rdx = t88;

    // 0x1404cd07e: mov rcx, rdx
    rcx = v5351;

    // 0x1404cd081: shr rcx, 0x3c
    rcx = t89;

    // 0x1404cd085: mov rsi, rdx
    rsi = v5351;

    // 0x1404cd088: shr rsi, 0x20
    rsi = t90;

    // 0x1404cd08c: shr rsi, cl
    rsi = t91;

    // 0x1404cd09d: mov rcx, r10
    rcx = v5338;

    // 0x1404cd0a0: and ecx, r14d
    rcx = t92;

    // 0x1404cd0a7: xor rsi, rdx
    rsi = t93;

    // 0x1404cd0aa: imul rsi, rax
    rsi = t94;

    // 0x1404cd0ae: xor rsi, r9
    rsi = t95;

    // 0x1404cd0b1: add r11, rdi
    r11 = t96;

    // 0x1404cd0b4: sub rsi, r11
    rsi = t97;

    // 0x1404cd0c1: add r10, rsi
    r10 = t98;

    // 0x1404cd0c4: imul r10, rcx
    r10 = t99;

    // 0x1404cd0c8: add r10, r11
    r10 = t100;

    // 0x1404cd0d5: mov rdx, r12
    rdx = v4993;

    // 0x1404cd0d8: xor rdx, rsi
    rdx = t101;

    // 0x1404cd0db: imul rdx, rsi
    rdx = t102;

    // 0x1404cd0df: mov rcx, rdx
    rcx = v5481;

    // 0x1404cd0e2: shr rcx, 0x3c
    rcx = t103;

    // 0x1404cd0e6: mov rax, rdx
    rax = v5481;

    // 0x1404cd0e9: shr rax, 0x20
    rax = t104;

    // 0x1404cd0ed: shr rax, cl
    rax = t105;

    // 0x1404cd0f0: xor rax, rdx
    rax = t106;

    // 0x1404cd0fd: mov r8, r12
    r8 = v4993;

    // 0x1404cd100: xor r8, rdx
    r8 = t107;

    // 0x1404cd103: imul r8, rdx
    r8 = t108;

    // 0x1404cd107: mov rcx, r8
    rcx = v5528;

    // 0x1404cd10a: shr rcx, 0x3c
    rcx = t109;

    // 0x1404cd10e: mov rdi, r8
    rdi = v5528;

    // 0x1404cd111: shr rdi, 0x20
    rdi = t110;

    // 0x1404cd115: shr rdi, cl
    rdi = t111;

    // 0x1404cd118: imul rax, rsi
    rax = t112;

    // 0x1404cd11c: xor rdi, r8
    rdi = t113;

    // 0x1404cd11f: imul rdi, rdx
    rdi = t114;

    // 0x1404cd123: xor rdi, rax
    rdi = t115;

    // 0x1404cd130: mov rsi, r12
    rsi = v4993;

    // 0x1404cd133: xor rsi, rdx
    rsi = t116;

    // 0x1404cd136: imul rsi, rdx
    rsi = t117;

    // 0x1404cd13a: mov rcx, rsi
    rcx = v5590;

    // 0x1404cd13d: shr rcx, 0x3c
    rcx = t118;

    // 0x1404cd141: mov r8, rsi
    r8 = v5590;

    // 0x1404cd144: shr r8, 0x20
    r8 = t119;

    // 0x1404cd148: shr r8, cl
    r8 = t120;

    // 0x1404cd155: xor rcx, rdi
    rcx = t121;

    // 0x1404cd158: xor r8, rsi
    r8 = t122;

    // 0x1404cd15b: imul r8, rdx
    r8 = t123;

    // 0x1404cd15f: xor r8, rax
    r8 = t124;

    // 0x1404cd16c: xor rsi, r8
    rsi = t125;

    // 0x1404cd16f: or rsi, rcx
    rsi = t126;

    // 0x1404cd17c: mov rdi, r12
    rdi = v4993;

    // 0x1404cd17f: xor rdi, rdx
    rdi = t127;

    // 0x1404cd182: imul rdi, rdx
    rdi = t128;

    // 0x1404cd186: mov rcx, rdi
    rcx = v5673;

    // 0x1404cd189: shr rcx, 0x3c
    rcx = t129;

    // 0x1404cd18d: mov r8, rdi
    r8 = v5673;

    // 0x1404cd190: shr r8, 0x20
    r8 = t130;

    // 0x1404cd194: shr r8, cl
    r8 = t131;

    // 0x1404cd197: xor r8, rdi
    r8 = t132;

    // 0x1404cd19a: imul r8, rdx
    r8 = t133;

    // 0x1404cd19e: xor r8, rax
    r8 = t134;

    // 0x1404cd1ab: xor rcx, r8
    rcx = t135;

    // 0x1404cd1ae: mov r8, qword ptr [rbp - 0x28]
    r8 = v3944;

    // 0x1404cd1c6: sub r9, r10
    r9 = t136;

    // 0x1404cd1d7: or rcx, rsi
    rcx = t137;

    // 0x1404cd1e1: mov rdx, qword ptr [rbp - 8]
    rdx = v4839;

    // 0x1404cd1ee: sete cl
    rcx = t138;

    // 0x1404cd1f4: mov r8, rcx
    r8 = v5795;

    // 0x1404cd208: mov rsi, r12
    rsi = v4993;

    // 0x1404cd20b: xor rsi, rdx
    rsi = t139;

    // 0x1404cd20e: imul rsi, rdx
    rsi = t140;

    // 0x1404cd212: mov rcx, rsi
    rcx = v5826;

    // 0x1404cd215: shr rcx, 0x3c
    rcx = t141;

    // 0x1404cd219: mov r11, rsi
    r11 = v5826;

    // 0x1404cd21c: shr r11, 0x20
    r11 = t142;

    // 0x1404cd220: shr r11, cl
    r11 = t143;

    // 0x1404cd223: xor r11, rsi
    r11 = t144;

    // 0x1404cd226: imul r11, rdx
    r11 = t145;

    // 0x1404cd22a: xor r11, rax
    r11 = t146;

    // 0x1404cd231: mov rax, r11
    rax = v5866;

    // 0x1404cd234: sub rax, r10
    rax = t147;

    // 0x1404cd237: sub rax, r9
    rax = v5886;

    // 0x1404cd244: add rbx, rax
    rbx = t148;

    // 0x1404cd251: lea rdi, [r10 + r9]
    rdi = v5462;

    // 0x1404cd255: add rdi, rbx
    rdi = v5925;

    // 0x1404cd262: sub r8, rdi
    r8 = t149;

    // 0x1404cd270: mov rcx, r12
    rcx = v4993;

    // 0x1404cd273: mov edx, ecx
    rdx = t150;

    // 0x1404cd275: neg edx
    rdx = t151;

    // 0x1404cd27d: and edx, r14d
    rdx = t152;

    // 0x1404cd280: mov rax, r15
    rax = v5789;

    // 0x1404cd286: sub r12d, ecx
    r12 = t153;

    // 0x1404cd289: and r12d, r14d
    r12 = t154;

    // 0x1404cd28c: mov r13, r15
    r13 = v5789;

    // 0x1404cd297: mov r11d, ecx
    r11 = t155;

    // 0x1404cd29a: mov rax, rcx
    rax = v5962;

    // 0x1404cd29d: shr r11d, 0xd
    r11 = t156;

    // 0x1404cd2a5: setne cl
    rcx = t157;

    // 0x1404cd2ae: seta sil
    rsi = t158;

    // 0x1404cd2b2: add r11d, ecx
    r11 = t159;

    // 0x1404cd2b8: sub edx, r11d
    rdx = t160;

    // 0x1404cd2bb: neg r11d
    r11 = t161;

    // 0x1404cd2be: and r11d, r14d
    r11 = t162;

    // 0x1404cd2c1: add edx, esi
    rdx = t163;

    // 0x1404cd2c3: and r14d, edx
    r14 = t164;

    // 0x1404cd2c6: shl edx, 0xd
    rdx = t165;

    // 0x1404cd2c9: or edx, r12d
    rdx = t166;

    // 0x1404cd2d3: mov r13d, eax
    r13 = t167;

    // 0x1404cd2d6: shr r13d, 0x1a
    r13 = t168;

    // 0x1404cd2de: seta r14b
    r14 = t169;

    // 0x1404cd2e2: add r15d, esi
    r15 = t170;

    // 0x1404cd2ec: sete r15b
    r15 = t171;

    // 0x1404cd2f0: and sil, r15b
    rsi = t172;

    // 0x1404cd2f3: or sil, r14b
    rsi = t173;

    // 0x1404cd2f9: setne r11b
    r11 = t174;

    // 0x1404cd2fd: sete r14b
    r14 = t175;

    // 0x1404cd301: and cl, r14b
    rcx = t176;

    // 0x1404cd304: or cl, r11b
    rcx = t177;

    // 0x1404cd307: add cl, r13b
    rcx = t178;

    // 0x1404cd30a: sub r12b, cl
    r12 = t179;

    // 0x1404cd30d: add r12b, sil
    r12 = t180;

    // 0x1404cd310: movzx ecx, r12b
    rcx = t181;

    // 0x1404cd314: shl ecx, 0x1a
    rcx = t182;

    // 0x1404cd317: and edx, 0x3ffffff
    rdx = t183;

    // 0x1404cd31d: or edx, ecx
    rdx = t184;

    // 0x1404cd329: mov r14, rdx
    r14 = v6275;

    // 0x1404cd32c: xor r14, rsi
    r14 = t185;

    // 0x1404cd32f: imul r14, rsi
    r14 = t186;

    // 0x1404cd333: mov rcx, r14
    rcx = v6293;

    // 0x1404cd336: shr rcx, 0x3c
    rcx = t187;

    // 0x1404cd33a: mov r11, r14
    r11 = v6293;

    // 0x1404cd33d: shr r11, 0x20
    r11 = t188;

    // 0x1404cd341: shr r11, cl
    r11 = t189;

    // 0x1404cd344: xor r11, r14
    r11 = t190;

    // 0x1404cd347: imul r11, rsi
    r11 = t191;

    // 0x1404cd355: mov r15, rdx
    r15 = v6275;

    // 0x1404cd358: xor r15, r14
    r15 = t192;

    // 0x1404cd35b: imul r15, r14
    r15 = t193;

    // 0x1404cd35f: mov rcx, r15
    rcx = v6344;

    // 0x1404cd362: shr rcx, 0x3c
    rcx = t194;

    // 0x1404cd366: mov rsi, r15
    rsi = v6344;

    // 0x1404cd369: shr rsi, 0x20
    rsi = t195;

    // 0x1404cd36d: shr rsi, cl
    rsi = t196;

    // 0x1404cd370: xor rsi, r15
    rsi = t197;

    // 0x1404cd373: imul rsi, r14
    rsi = t198;

    // 0x1404cd377: xor r11, rsi
    r11 = t199;

    // 0x1404cd384: mov r15, rdx
    r15 = v6275;

    // 0x1404cd387: xor r15, r14
    r15 = t200;

    // 0x1404cd38a: imul r15, r14
    r15 = t201;

    // 0x1404cd38e: mov rcx, r15
    rcx = v6402;

    // 0x1404cd391: shr rcx, 0x3c
    rcx = t202;

    // 0x1404cd395: mov r12, r15
    r12 = v6402;

    // 0x1404cd398: shr r12, 0x20
    r12 = t203;

    // 0x1404cd39c: shr r12, cl
    r12 = t204;

    // 0x1404cd3a9: xor rcx, r11
    rcx = t205;

    // 0x1404cd3ac: xor r12, r15
    r12 = t206;

    // 0x1404cd3af: imul r12, r14
    r12 = t207;

    // 0x1404cd3b3: xor r12, rsi
    r12 = t208;

    // 0x1404cd3c0: xor r11, r12
    r11 = t209;

    // 0x1404cd3c3: or r11, rcx
    r11 = t210;

    // 0x1404cd3c6: sete r11b
    r11 = t211;

    // 0x1404cd3d4: mov r15, rdx
    r15 = v6275;

    // 0x1404cd3d7: xor r15, r14
    r15 = t212;

    // 0x1404cd3da: imul r15, r14
    r15 = t213;

    // 0x1404cd3de: mov rcx, r15
    rcx = v6487;

    // 0x1404cd3e1: shr rcx, 0x3c
    rcx = t214;

    // 0x1404cd3e5: mov r12, r15
    r12 = v6487;

    // 0x1404cd3e8: shr r12, 0x20
    r12 = t215;

    // 0x1404cd3ec: shr r12, cl
    r12 = t216;

    // 0x1404cd3ef: and r11b, byte ptr [rbp - 0x10]
    r11 = t217;

    // 0x1404cd3f3: xor r12, r15
    r12 = t218;

    // 0x1404cd3f6: imul r12, r14
    r12 = t219;

    // 0x1404cd3fa: xor r12, rsi
    r12 = t220;

    // 0x1404cd40c: sete al
    rax = t221;

    // 0x1404cd419: xor rdx, r14
    rdx = t222;

    // 0x1404cd41c: imul rdx, r14
    rdx = t223;

    // 0x1404cd420: mov rcx, rdx
    rcx = v6569;

    // 0x1404cd423: shr rcx, 0x3c
    rcx = t224;

    // 0x1404cd427: mov r12, rdx
    r12 = v6569;

    // 0x1404cd42a: shr r12, 0x20
    r12 = t225;

    // 0x1404cd42e: shr r12, cl
    r12 = t226;

    // 0x1404cd435: mov r11, rax
    r11 = v6558;

    // 0x1404cd43b: xor r12, rdx
    r12 = t227;

    // 0x1404cd43e: imul r12, r14
    r12 = t228;

    // 0x1404cd442: xor r12, rsi
    r12 = t229;

    // 0x1404cd445: neg rdi
    rdi = t230;

    // 0x1404cd448: sub rdi, r8
    rdi = v6627;

    // 0x1404cd455: add rdx, r12
    rdx = t231;

    // 0x1404cd458: add rdx, rdi
    rdx = t232;

    // 0x1404cd45b: add r10, qword ptr [rbp - 0xe8]
    r10 = t233;

    // 0x1404cd462: add r10, r9
    r10 = v6661;

    // 0x1404cd465: add r10, rbx
    r10 = v6669;

    // 0x1404cd468: add r10, r8
    r10 = v6677;

    // 0x1404cd475: add rax, r10
    rax = t234;

    // 0x1404cd47c: mov rbx, r11
    rbx = v6602;

    // 0x1404cd486: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4523;

    // 0x1404cd492: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5310;

    // 0x1404cd499: shr rsi, cl
    rsi = v6739;

    // 0x1404cd49c: add rax, rdx
    rax = v6695;

    // 0x1404cd4c7: mov r13, qword ptr [rbp - 0x40]
    r13 = v2805;

    // 0x1404cd4cb: sub r13, rsi
    r13 = t235;

    // 0x1404cd4ce: mov rdx, r13
    rdx = v6799;

    // 0x1404cd4d1: imul rdx, qword ptr [rbp - 0x30]
    rdx = t236;

    // 0x1404cd4d6: mov rax, rcx
    rax = v6778;

    // 0x1404cd4dc: lea rcx, [rdx + rsi]
    rcx = t237;

    // 0x1404cd4e0: sub rax, rdx
    rax = t238;

    // 0x1404cd4e3: imul rax, qword ptr [rbp - 0x80]
    rax = v6825;

    // 0x1404cd4e8: add rdx, rax
    rdx = t239;

    // 0x1404cd4eb: sub r13, rdx
    r13 = t240;

    // 0x1404cd4ee: mov r15, qword ptr [rbp - 0x88]
    r15 = v2930;

    // 0x1404cd4f5: mov esi, r15d
    rsi = t241;

    // 0x1404cd4f8: and esi, 0xa8d90afb
    rsi = t242;

    // 0x1404cd4fe: add rsi, rsi
    rsi = t243;

    // 0x1404cd506: add rdx, r15
    rdx = t244;

    // 0x1404cd509: mov r8, rdx
    r8 = v6876;

    // 0x1404cd50c: sub rdx, rsi
    rdx = t245;

    // 0x1404cd519: mov r9, r15
    r9 = v6853;

    // 0x1404cd51c: and r9, rsi
    r9 = t246;

    // 0x1404cd51f: and r8, rsi
    r8 = t247;

    // 0x1404cd522: and rdx, rsi
    rdx = t248;

    // 0x1404cd525: mov rdi, r13
    rdi = v6845;

    // 0x1404cd528: imul rdi, qword ptr [rbp - 0x18]
    rdi = t249;

    // 0x1404cd52d: lea rsi, [rcx + rax]
    rsi = t250;

    // 0x1404cd531: add rsi, rdi
    rsi = t251;

    // 0x1404cd534: mov r10, r15
    r10 = v6853;

    // 0x1404cd537: shr r10, 0x24
    r10 = t252;

    // 0x1404cd53b: mov r11, r15
    r11 = v6853;

    // 0x1404cd53e: shr r11, 0x23
    r11 = t253;

    // 0x1404cd542: and r11d, 0x16fee3c
    r11 = t254;

    // 0x1404cd54f: seta r14b
    r14 = t255;

    // 0x1404cd553: or r14d, r11d
    r14 = t256;

    // 0x1404cd559: adc r10d, 0
    r10 = t257;

    // 0x1404cd55d: sub r10d, r14d
    r10 = t258;

    // 0x1404cd560: sub rdx, rcx
    rdx = t259;

    // 0x1404cd563: add r10d, 0x8b7f71e
    r10 = t260;

    // 0x1404cd56a: shl r10, 0x24
    r10 = t261;

    // 0x1404cd56e: add rdx, r10
    rdx = t262;

    // 0x1404cd571: sub rdx, rax
    rdx = t263;

    // 0x1404cd574: sub rdx, rdi
    rdx = t264;

    // 0x1404cd577: mov r8, r13
    r8 = v6845;

    // 0x1404cd57a: sub r8, rdi
    r8 = t265;

    // 0x1404cd57d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5761;

    // 0x1404cd588: add rsi, rdx
    rsi = v6927;

    // 0x1404cd58b: sub r8, rdx
    r8 = v7062;

    // 0x1404cd58e: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5795;

    // 0x1404cd595: mov rax, r14
    rax = v7092;

    // 0x1404cd598: or rax, qword ptr [rbp - 0x28]
    rax = v5945;

    // 0x1404cd59c: or rax, rbx
    rax = v6707;

    // 0x1404cd5a7: add r8, rsi
    r8 = v7076;

    // 0x1404cd5aa: mov r10, qword ptr [rbp - 0x50]
    r10 = v3047;

    // 0x1404cd5ae: mov eax, r10d
    rax = t266;

    // 0x1404cd5b1: and eax, 0x1b47eec1
    rax = t267;

    // 0x1404cd5b6: add rax, rax
    rax = t268;

    // 0x1404cd5be: lea rdx, [r10 + rcx]
    rdx = t269;

    // 0x1404cd5cc: and rdx, rdi
    rdx = t270;

    // 0x1404cd5cf: neg rax
    rax = t271;

    // 0x1404cd5d2: add rax, r10
    rax = t272;

    // 0x1404cd5d5: add rax, 0x1b47eec1
    rax = t273;

    // 0x1404cd5db: mov r9, r10
    r9 = v7133;

    // 0x1404cd5de: shr r9, 0x21
    r9 = t274;

    // 0x1404cd5e2: mov rsi, r10
    rsi = v7133;

    // 0x1404cd5e5: shr rsi, 0x20
    rsi = t275;

    // 0x1404cd5e9: and esi, 0xf1595c2
    rsi = t276;

    // 0x1404cd5ef: and rax, rdi
    rax = t277;

    // 0x1404cd5f7: seta dil
    rdi = t278;

    // 0x1404cd5fb: or edi, esi
    rdi = t279;

    // 0x1404cd600: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2673;

    // 0x1404cd607: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6748;

    // 0x1404cd615: adc r9d, 0
    r9 = t280;

    // 0x1404cd619: sub r9d, edi
    r9 = t281;

    // 0x1404cd61c: add r9d, 0x478acae1
    r9 = t282;

    // 0x1404cd623: shl r9, 0x21
    r9 = t283;

    // 0x1404cd627: or r9, rax
    r9 = t284;

    // 0x1404cd63c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2818;

    // 0x1404cd643: sub rdx, r9
    rdx = t285;

    // 0x1404cd646: mov rcx, rdx
    rcx = v7343;

    // 0x1404cd649: mov rsi, rdx
    rsi = v7343;

    // 0x1404cd64c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4971;

    // 0x1404cd650: imul rcx, rdi
    rcx = t286;

    // 0x1404cd654: sub rax, r9
    rax = t287;

    // 0x1404cd65e: sub rax, rcx
    rax = t288;

    // 0x1404cd66b: add rdx, rax
    rdx = t289;

    // 0x1404cd66e: sub rsi, rcx
    rsi = t290;

    // 0x1404cd671: lea rax, [rcx + r9]
    rax = t291;

    // 0x1404cd675: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5260;

    // 0x1404cd679: imul rdx, rbx
    rdx = v7390;

    // 0x1404cd67d: add rax, rdx
    rax = t292;

    // 0x1404cd684: sub rsi, rdx
    rsi = t293;

    // 0x1404cd68e: mov rax, qword ptr [rbp - 0x48]
    rax = v2969;

    // 0x1404cd692: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3615;

    // 0x1404cd6a7: mov rdx, rax
    rdx = v7456;

    // 0x1404cd6aa: imul r8, rdi
    r8 = t294;

    // 0x1404cd6b2: sub rcx, r8
    rcx = t295;

    // 0x1404cd6b5: mov rax, rcx
    rax = v7485;

    // 0x1404cd6b8: sub rax, rsi
    rax = t296;

    // 0x1404cd6bb: add rcx, rdx
    rcx = t297;

    // 0x1404cd6d5: add rcx, rax
    rcx = t298;

    // 0x1404cd6dc: mov rax, qword ptr [rbp - 0x60]
    rax = v4854;

    // 0x1404cd6e0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5866;

    // 0x1404cd6e4: sub rcx, rax
    rcx = t299;

    // 0x1404cd6f1: add r9, rcx
    r9 = t300;

    // 0x1404cd6f4: mov rcx, r14
    rcx = v7092;

    // 0x1404cd6fb: add r9, rax
    r9 = v7564;

    // 0x1404cd6fe: mov r8, r11
    r8 = v7070;

    // 0x1404cd701: mov r14, qword ptr [rbp - 0x28]
    r14 = v5945;

    // 0x1404cd705: or r8, r14
    r8 = v7602;

    // 0x1404cd708: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5396;

    // 0x1404cd70c: or r8, rsi
    r8 = v7611;

    // 0x1404cd70f: or r8, rcx
    r8 = v7613;

    // 0x1404cd712: mov rax, r10
    rax = v7133;

    // 0x1404cd715: mov rcx, r15
    rcx = v6853;

    // 0x1404cd718: sub rcx, r10
    rcx = t301;

    // 0x1404cd71b: mov r10, rbx
    r10 = v7408;

    // 0x1404cd71e: or r10, rdi
    r10 = t302;

    // 0x1404cd721: or r10, r8
    r10 = t303;

    // 0x1404cd724: or r10, qword ptr [rbp - 0xa8]
    r10 = v7648;

    // 0x1404cd72b: imul rcx, r10
    rcx = t304;

    // 0x1404cd72f: add rcx, rax
    rcx = t305;

    // 0x1404cd739: sub rax, qword ptr [rbp - 0x38]
    rax = t306;

    // 0x1404cd741: imul rax, rdi
    rax = t307;

    // 0x1404cd753: imul rax, rdi
    rax = t308;

    // 0x1404cd761: imul rdi, r13
    rdi = t309;

    // 0x1404cd76f: add rcx, rax
    rcx = t310;

    // 0x1404cd772: imul rcx, rbx
    rcx = v7733;

    // 0x1404cd77a: sub rax, rcx
    rax = t311;

    // 0x1404cd787: add rcx, rax
    rcx = t312;

    // 0x1404cd78a: imul rcx, rsi
    rcx = t313;

    // 0x1404cd792: sub rax, rcx
    rax = t314;

    // 0x1404cd79f: add rcx, rax
    rcx = t315;

    // 0x1404cd7aa: sub rax, rcx
    rax = v7789;

    // 0x1404cd7ad: add r13, rax
    r13 = t316;

    // 0x1404cd7c2: sub rsi, r9
    rsi = t317;

    // 0x1404cd7c9: sub rax, r13
    rax = v7822;

    // 0x1404cd7d6: add r15, rax
    r15 = t318;

    // 0x1404cd7dd: mov r11, r14
    r11 = v7602;

    // 0x1404cd7e0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2982;

    // 0x1404cd7f5: imul rcx, rdx
    rcx = t319;

    // 0x1404cd807: add rdx, rcx
    rdx = v7888;

    // 0x1404cd80a: add rsi, r9
    rsi = v7592;

    // 0x1404cd80d: sub r12, rsi
    r12 = t320;

    // 0x1404cd81a: add rcx, r12
    rcx = t321;

    // 0x1404cd81d: sub rax, r15
    rax = v7856;

    // 0x1404cd82a: add r12, rax
    r12 = t322;

    // 0x1404cd82d: mov r9, qword ptr [rbp - 0x20]
    r9 = t323;

    // 0x1404cd831: imul r9, rbx
    r9 = v7950;

    // 0x1404cd839: mov rax, qword ptr [rbp - 0x10]
    rax = v7503;

    // 0x1404cd83d: sub rax, r9
    rax = t324;

    // 0x1404cd840: imul rax, r8
    rax = t325;

    // 0x1404cd848: mov rbx, qword ptr [rbp - 8]
    rbx = v7545;

    // 0x1404cd84c: sub rbx, r9
    rbx = t326;

    // 0x1404cd84f: sub rbx, rax
    rbx = t327;

    // 0x1404cd852: mov rax, qword ptr [rbp - 0xa8]
    rax = v6602;

    // 0x1404cd86d: or rax, r8
    rax = v7620;

    // 0x1404cd870: imul rax, qword ptr [rbp - 0x90]
    rax = t328;

    // 0x1404cd878: add rax, qword ptr [rbp - 0x68]
    rax = t329;

    // 0x1404cd87c: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2673;

    // 0x1404cd887: mov rax, qword ptr [rbp - 0x88]
    rax = v7666;

    // 0x1404cd895: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5310;

    // 0x1404cd89c: mov rax, r8
    rax = v8084;

    // 0x1404cd8c9: mov rax, qword ptr [rbp - 0x118]
    rax = v2956;

    // 0x1404cd8d0: sub rax, r8
    rax = t330;

    // 0x1404cd8d3: imul rax, r10
    rax = t331;

    // 0x1404cd8d7: add rax, r8
    rax = t332;

    // 0x1404cd8e1: mov rax, qword ptr [rbp - 0x48]
    rax = v7470;

    // 0x1404cd8e5: add rax, qword ptr [rbp - 0x100]
    rax = t333;

    // 0x1404cd8ec: add rax, qword ptr [rbp - 0x20]
    rax = t334;

    // 0x1404cd8f0: add rax, qword ptr [rbp - 0x10]
    rax = t335;

    // 0x1404cd8f4: add rax, qword ptr [rbp - 8]
    rax = v8196;

    // 0x1404cd90d: add rax, qword ptr [rbp - 0xe0]
    rax = v2982;

    // 0x1404cd914: add rdx, rax
    rdx = v8229;

    // 0x1404cd91e: mov rax, qword ptr [rbp - 0x108]
    rax = v3021;

    // 0x1404cd925: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7317;

    // 0x1404cd92c: sub rax, rdx
    rax = t336;

    // 0x1404cd92f: imul rax, r10
    rax = t337;

    // 0x1404cd933: add rax, rdx
    rax = t338;

    // 0x1404cd94b: mov r8, qword ptr [rbp - 0x110]
    r8 = v3034;

    // 0x1404cd952: sub r8, rax
    r8 = t339;

    // 0x1404cd95f: add rdx, r8
    rdx = t340;

    // 0x1404cd962: imul rdx, r10
    rdx = t341;

    // 0x1404cd973: add r8, rdx
    r8 = t342;

    // 0x1404cd97d: mov rax, qword ptr [rbp - 0x38]
    rax = v5325;

    // 0x1404cd981: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6778;

    // 0x1404cd98b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7704;

    // 0x1404cd98f: sub r10, rdx
    r10 = t343;

    // 0x1404cd992: imul r10, qword ptr [rbp - 0x80]
    r10 = v8367;

    // 0x1404cd997: add rax, rdx
    rax = t344;

    // 0x1404cd99a: add rdx, r10
    rdx = t345;

    // 0x1404cd99d: mov r9, qword ptr [rbp - 0x50]
    r9 = v7685;

    // 0x1404cd9a1: sub r9, rdx
    r9 = t346;

    // 0x1404cd9a4: mov rdx, r9
    rdx = v8397;

    // 0x1404cd9a7: imul rdx, qword ptr [rbp - 0x18]
    rdx = t347;

    // 0x1404cd9ac: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2897;

    // 0x1404cd9b3: sub r8, rax
    r8 = t348;

    // 0x1404cd9b6: add rax, r10
    rax = t349;

    // 0x1404cd9b9: sub r8, r10
    r8 = t350;

    // 0x1404cd9bc: sub r8, rdx
    r8 = t351;

    // 0x1404cd9c7: add rax, rdx
    rax = t352;

    // 0x1404cd9ca: sub r9, rdx
    r9 = t353;

    // 0x1404cd9cd: add rax, r8
    rax = v8449;

    // 0x1404cd9d0: sub r9, r8
    r9 = v8457;

    // 0x1404cd9d8: add r9, rax
    r9 = v8465;

    // 0x1404cd9e2: add rsi, qword ptr [rbp - 0xe8]
    rsi = t354;

    // 0x1404cd9f3: add rax, rsi
    rax = t355;

    // 0x1404cd9f6: add rax, rcx
    rax = v8514;

    // 0x1404cda00: add rdi, qword ptr [rbp - 0x98]
    rdi = t356;

    // 0x1404cda07: add rdi, qword ptr [rbp - 0x30]
    rdi = t357;

    // 0x1404cda0b: add rdi, qword ptr [rbp - 0x60]
    rdi = t358;

    // 0x1404cda0f: add rdi, qword ptr [rbp - 0x58]
    rdi = v8557;

    // 0x1404cda13: add rdi, r13
    rdi = v8565;

    // 0x1404cda16: add rdi, r15
    rdi = v8573;

    // 0x1404cda19: add rdi, r12
    rdi = v8581;

    // 0x1404cda26: add rax, rdi
    rax = t359;

    // 0x1404cda29: add rax, qword ptr [rbp - 0xc0]
    rax = t360;

    // 0x1404cda30: mov r12, rbx
    r12 = v8058;

    // 0x1404cda3a: pop rbp
    rbp = v2057;

    // 0x1403fd97c: mov rsp, r12
    rsp = v8615;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7125;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8050;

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
    rsi = v8071;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8159;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8204;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8237;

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
    rbx = v8272;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8334;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8485;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fd98c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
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
    *(uint8_t*)0x7fff001fee77 = t368;
    *(uint8_t*)0x7fff001fee76 = t369;
    *(uint8_t*)0x7fff001fee75 = t370;
    *(uint8_t*)0x7fff001fee74 = t371;
    *(uint8_t*)0x7fff001fee73 = t372;
    *(uint8_t*)0x7fff001fee72 = t373;
    *(uint8_t*)0x7fff001fee71 = t374;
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
    *(uint8_t*)0x7fff001fee97 = t375;
    *(uint8_t*)0x7fff001fee96 = t376;
    *(uint8_t*)0x7fff001fee95 = t377;
    *(uint8_t*)0x7fff001fee94 = t378;
    *(uint8_t*)0x7fff001fee93 = t379;
    *(uint8_t*)0x7fff001fee92 = t380;
    *(uint8_t*)0x7fff001fee91 = t381;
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
    *(uint8_t*)0x7fff001feecf = t382;
    *(uint8_t*)0x7fff001feece = t383;
    *(uint8_t*)0x7fff001feecd = t384;
    *(uint8_t*)0x7fff001feecc = t385;
    *(uint8_t*)0x7fff001feecb = t386;
    *(uint8_t*)0x7fff001feeca = t387;
    *(uint8_t*)0x7fff001feec9 = t388;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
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
    *(uint8_t*)0x7fff001fef2f = t396;
    *(uint8_t*)0x7fff001fef2e = t397;
    *(uint8_t*)0x7fff001fef2d = t398;
    *(uint8_t*)0x7fff001fef2c = t399;
    *(uint8_t*)0x7fff001fef2b = t400;
    *(uint8_t*)0x7fff001fef2a = t401;
    *(uint8_t*)0x7fff001fef29 = t402;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t403;
    *(uint8_t*)0x7fff001fef3e = t404;
    *(uint8_t*)0x7fff001fef3d = t405;
    *(uint8_t*)0x7fff001fef3c = t406;
    *(uint8_t*)0x7fff001fef3b = t407;
    *(uint8_t*)0x7fff001fef3a = t408;
    *(uint8_t*)0x7fff001fef39 = t409;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t410;
    *(uint8_t*)0x7fff001fef46 = t411;
    *(uint8_t*)0x7fff001fef45 = t412;
    *(uint8_t*)0x7fff001fef44 = t413;
    *(uint8_t*)0x7fff001fef43 = t414;
    *(uint8_t*)0x7fff001fef42 = t415;
    *(uint8_t*)0x7fff001fef41 = t416;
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
    *(uint8_t*)0x7fff001fef67 = t417;
    *(uint8_t*)0x7fff001fef66 = t418;
    *(uint8_t*)0x7fff001fef65 = t419;
    *(uint8_t*)0x7fff001fef64 = t420;
    *(uint8_t*)0x7fff001fef63 = t421;
    *(uint8_t*)0x7fff001fef62 = t422;
    *(uint8_t*)0x7fff001fef61 = t423;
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
    *(uint8_t*)0x7fff001fef97 = t424;
    *(uint8_t*)0x7fff001fef96 = t425;
    *(uint8_t*)0x7fff001fef95 = t426;
    *(uint8_t*)0x7fff001fef94 = t427;
    *(uint8_t*)0x7fff001fef93 = t428;
    *(uint8_t*)0x7fff001fef92 = t429;
    *(uint8_t*)0x7fff001fef91 = t430;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t431;
    *(uint8_t*)0x7fff001fef9e = t432;
    *(uint8_t*)0x7fff001fef9d = t433;
    *(uint8_t*)0x7fff001fef9c = t434;
    *(uint8_t*)0x7fff001fef9b = t435;
    *(uint8_t*)0x7fff001fef9a = t436;
    *(uint8_t*)0x7fff001fef99 = t437;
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
    *(uint8_t*)0x7fff001fefb7 = t438;
    *(uint8_t*)0x7fff001fefb6 = t439;
    *(uint8_t*)0x7fff001fefb5 = t440;
    *(uint8_t*)0x7fff001fefb4 = t441;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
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

    // 0x1403f817c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421e189e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421e18af: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404cc7a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404cc7af: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x3e;
    *(uint8_t*)0x7fff001fed4e = 0xbc;
    *(uint8_t*)0x7fff001fed4d = 0xb9;
    *(uint8_t*)0x7fff001fed4c = 0xd6;
    *(uint8_t*)0x7fff001fed4b = 0xa5;
    *(uint8_t*)0x7fff001fed4a = 0x17;
    *(uint8_t*)0x7fff001fed49 = 0x67;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1404cc7bb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t445;
    *(uint8_t*)0x7fff001fedf6 = t446;
    *(uint8_t*)0x7fff001fedf5 = t447;
    *(uint8_t*)0x7fff001fedf4 = t448;
    *(uint8_t*)0x7fff001fedf3 = t449;
    *(uint8_t*)0x7fff001fedf2 = t450;
    *(uint8_t*)0x7fff001fedf1 = t451;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1404cc7c4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t452;
    *(uint8_t*)0x7fff001feda6 = t453;
    *(uint8_t*)0x7fff001feda5 = t454;
    *(uint8_t*)0x7fff001feda4 = t455;
    *(uint8_t*)0x7fff001feda3 = t456;
    *(uint8_t*)0x7fff001feda2 = t457;
    *(uint8_t*)0x7fff001feda1 = t458;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x1404cc7fa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x266502a00928bf08;

    // 0x1404cc826: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t459;
    *(uint8_t*)0x7fff001fed6e = t460;
    *(uint8_t*)0x7fff001fed6d = t461;
    *(uint8_t*)0x7fff001fed6c = t462;
    *(uint8_t*)0x7fff001fed6b = t463;
    *(uint8_t*)0x7fff001fed6a = t464;
    *(uint8_t*)0x7fff001fed69 = t465;
    *(uint64_t*)0x7fff001fed68 = v2897;

    // 0x1404cc83f: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t466;
    *(uint8_t*)0x7fff001fedae = t467;
    *(uint8_t*)0x7fff001fedad = t468;
    *(uint8_t*)0x7fff001fedac = t469;
    *(uint8_t*)0x7fff001fedab = t470;
    *(uint8_t*)0x7fff001fedaa = t471;
    *(uint8_t*)0x7fff001feda9 = t472;
    *(uint64_t*)0x7fff001feda8 = v2930;

    // 0x1404cc84e: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2943;

    // 0x1404cc85d: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t473;
    *(uint8_t*)0x7fff001fed1e = t474;
    *(uint8_t*)0x7fff001fed1d = t475;
    *(uint8_t*)0x7fff001fed1c = t476;
    *(uint8_t*)0x7fff001fed1b = t477;
    *(uint8_t*)0x7fff001fed1a = t478;
    *(uint8_t*)0x7fff001fed19 = t479;
    *(uint64_t*)0x7fff001fed18 = v2956;

    // 0x1404cc86c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2969;

    // 0x1404cc878: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t480;
    *(uint8_t*)0x7fff001fed56 = t481;
    *(uint8_t*)0x7fff001fed55 = t482;
    *(uint8_t*)0x7fff001fed54 = t483;
    *(uint8_t*)0x7fff001fed53 = t484;
    *(uint8_t*)0x7fff001fed52 = t485;
    *(uint8_t*)0x7fff001fed51 = t486;
    *(uint64_t*)0x7fff001fed50 = v2982;

    // 0x1404cc887: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t487;
    *(uint8_t*)0x7fff001fee2e = t488;
    *(uint8_t*)0x7fff001fee2d = t489;
    *(uint8_t*)0x7fff001fee2c = t490;
    *(uint8_t*)0x7fff001fee2b = t491;
    *(uint8_t*)0x7fff001fee2a = t492;
    *(uint8_t*)0x7fff001fee29 = t493;
    *(uint64_t*)0x7fff001fee28 = v2995;

    // 0x1404cc893: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t494;
    *(uint8_t*)0x7fff001fee16 = t495;
    *(uint8_t*)0x7fff001fee15 = t496;
    *(uint8_t*)0x7fff001fee14 = t497;
    *(uint8_t*)0x7fff001fee13 = t498;
    *(uint8_t*)0x7fff001fee12 = t499;
    *(uint8_t*)0x7fff001fee11 = t500;
    *(uint64_t*)0x7fff001fee10 = v3008;

    // 0x1404cc89f: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t501;
    *(uint8_t*)0x7fff001fed2e = t502;
    *(uint8_t*)0x7fff001fed2d = t503;
    *(uint8_t*)0x7fff001fed2c = t504;
    *(uint8_t*)0x7fff001fed2b = t505;
    *(uint8_t*)0x7fff001fed2a = t506;
    *(uint8_t*)0x7fff001fed29 = t507;
    *(uint64_t*)0x7fff001fed28 = v3021;

    // 0x1404cc8ae: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t508;
    *(uint8_t*)0x7fff001fed26 = t509;
    *(uint8_t*)0x7fff001fed25 = t510;
    *(uint8_t*)0x7fff001fed24 = t511;
    *(uint8_t*)0x7fff001fed23 = t512;
    *(uint8_t*)0x7fff001fed22 = t513;
    *(uint8_t*)0x7fff001fed21 = t514;
    *(uint64_t*)0x7fff001fed20 = v3034;

    // 0x1404cc8bd: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t515;
    *(uint8_t*)0x7fff001fede6 = t516;
    *(uint8_t*)0x7fff001fede5 = t517;
    *(uint8_t*)0x7fff001fede4 = t518;
    *(uint8_t*)0x7fff001fede3 = t519;
    *(uint8_t*)0x7fff001fede2 = t520;
    *(uint8_t*)0x7fff001fede1 = t521;
    *(uint64_t*)0x7fff001fede0 = v3047;

    // 0x1404cc8cb: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fed97 = t487;
    *(uint8_t*)0x7fff001fed96 = t488;
    *(uint8_t*)0x7fff001fed95 = t489;
    *(uint8_t*)0x7fff001fed94 = t490;
    *(uint8_t*)0x7fff001fed93 = t491;
    *(uint8_t*)0x7fff001fed92 = t492;
    *(uint8_t*)0x7fff001fed91 = t493;
    *(uint64_t*)0x7fff001fed90 = v2995;

    // 0x1404cc903: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001fed97 = t459;
    *(uint8_t*)0x7fff001fed96 = t460;
    *(uint8_t*)0x7fff001fed95 = t461;
    *(uint8_t*)0x7fff001fed94 = t462;
    *(uint8_t*)0x7fff001fed93 = t463;
    *(uint8_t*)0x7fff001fed92 = t464;
    *(uint8_t*)0x7fff001fed91 = t465;
    *(uint64_t*)0x7fff001fed90 = v2897;

    // 0x1404cc93b: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fed97 = t480;
    *(uint8_t*)0x7fff001fed96 = t481;
    *(uint8_t*)0x7fff001fed95 = t482;
    *(uint8_t*)0x7fff001fed94 = t483;
    *(uint8_t*)0x7fff001fed93 = t484;
    *(uint8_t*)0x7fff001fed92 = t485;
    *(uint8_t*)0x7fff001fed91 = t486;
    *(uint64_t*)0x7fff001fed90 = v2982;

    // 0x1404cc973: mov qword ptr [r8 + rdi], r13
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x1404cc9ab: mov qword ptr [rdi + rsi], rbx
    *(uint8_t*)0x7fff001fed97 = t466;
    *(uint8_t*)0x7fff001fed96 = t467;
    *(uint8_t*)0x7fff001fed95 = t468;
    *(uint8_t*)0x7fff001fed94 = t469;
    *(uint8_t*)0x7fff001fed93 = t470;
    *(uint8_t*)0x7fff001fed92 = t471;
    *(uint8_t*)0x7fff001fed91 = t472;
    *(uint64_t*)0x7fff001fed90 = v2930;

    // 0x1404cc9e3: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x7fff001fed97 = t508;
    *(uint8_t*)0x7fff001fed96 = t509;
    *(uint8_t*)0x7fff001fed95 = t510;
    *(uint8_t*)0x7fff001fed94 = t511;
    *(uint8_t*)0x7fff001fed93 = t512;
    *(uint8_t*)0x7fff001fed92 = t513;
    *(uint8_t*)0x7fff001fed91 = t514;
    *(uint64_t*)0x7fff001fed90 = v3034;

    // 0x1404cca1f: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x7fff001fed97 = t522;
    *(uint8_t*)0x7fff001fed96 = t523;
    *(uint8_t*)0x7fff001fed95 = t524;
    *(uint8_t*)0x7fff001fed94 = t525;
    *(uint8_t*)0x7fff001fed93 = t526;
    *(uint8_t*)0x7fff001fed92 = t527;
    *(uint8_t*)0x7fff001fed91 = t528;
    *(uint64_t*)0x7fff001fed90 = v3434;

    // 0x1404cca57: mov qword ptr [rsi + rdx], r14
    *(uint8_t*)0x7fff001fed97 = t501;
    *(uint8_t*)0x7fff001fed96 = t502;
    *(uint8_t*)0x7fff001fed95 = t503;
    *(uint8_t*)0x7fff001fed94 = t504;
    *(uint8_t*)0x7fff001fed93 = t505;
    *(uint8_t*)0x7fff001fed92 = t506;
    *(uint8_t*)0x7fff001fed91 = t507;
    *(uint64_t*)0x7fff001fed90 = v3021;

    // 0x1404cca99: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fed97 = t529;
    *(uint8_t*)0x7fff001fed96 = t530;
    *(uint8_t*)0x7fff001fed95 = t531;
    *(uint8_t*)0x7fff001fed94 = t532;
    *(uint8_t*)0x7fff001fed93 = t533;
    *(uint8_t*)0x7fff001fed92 = t534;
    *(uint8_t*)0x7fff001fed91 = t535;
    *(uint64_t*)0x7fff001fed90 = v3564;

    // 0x1404ccad0: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3552;

    // 0x1404ccad4: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3615;

    // 0x1404ccaf6: mov qword ptr [rdx + rdi], rsi
    *(uint64_t*)0x7fff001fed90 = v3588;

    // 0x1404ccafd: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xd;
    *(uint8_t*)0x7fff001fed36 = 0x35;
    *(uint8_t*)0x7fff001fed35 = 0x98;
    *(uint8_t*)0x7fff001fed34 = 0x15;
    *(uint8_t*)0x7fff001fed33 = 0x58;
    *(uint8_t*)0x7fff001fed32 = 0x2e;
    *(uint8_t*)0x7fff001fed31 = 0x79;
    *(uint64_t*)0x7fff001fed30 = v3663;

    // 0x1404ccb49: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fed97 = 0xd;
    *(uint8_t*)0x7fff001fed96 = 0x35;
    *(uint8_t*)0x7fff001fed95 = 0x98;
    *(uint8_t*)0x7fff001fed94 = 0x15;
    *(uint8_t*)0x7fff001fed93 = 0x58;
    *(uint8_t*)0x7fff001fed92 = 0x2e;
    *(uint8_t*)0x7fff001fed91 = 0x79;
    *(uint64_t*)0x7fff001fed90 = v3682;

    // 0x1404ccb77: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3810;

    // 0x1404ccb98: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3542;

    // 0x1404ccbe0: cmp r11, r8
    *(bytes<0>*)<sym> = 0xe9f416fb3354bea6;

    // 0x1404ccbe6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3944;

    // 0x1404ccc1a: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xb6e80091f8dbf7c8;

    // 0x1404ccc20: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4013;

    // 0x1404cccd8: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1404ccce2: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ccce9: cmp eax, r13d
    *(bytes<0>*)<sym> = 0xcd8064;

    // 0x1404ccd2e: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ccd4b: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x59925;

    // 0x1404ccd70: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4468;

    // 0x1404ccebb: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4839;

    // 0x1404ccec2: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t536;
    *(uint8_t*)0x7fff001fedd6 = t537;
    *(uint8_t*)0x7fff001fedd5 = t538;
    *(uint8_t*)0x7fff001fedd4 = t539;
    *(uint8_t*)0x7fff001fedd3 = t540;
    *(uint8_t*)0x7fff001fedd2 = t541;
    *(uint8_t*)0x7fff001fedd1 = t542;
    *(uint64_t*)0x7fff001fedd0 = v4854;

    // 0x1404ccf14: cmp r11, rax
    *(bytes<0>*)<sym> = t543;

    // 0x1404ccf1f: and eax, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x1404ccf24: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t545;
    *(uint8_t*)0x7fff001fee06 = t546;
    *(uint8_t*)0x7fff001fee05 = t547;
    *(uint8_t*)0x7fff001fee04 = t548;
    *(uint8_t*)0x7fff001fee03 = t549;
    *(uint8_t*)0x7fff001fee02 = t550;
    *(uint8_t*)0x7fff001fee01 = t551;
    *(uint64_t*)0x7fff001fee00 = v4971;

    // 0x1404cd020: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5260;

    // 0x1404cd04d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xd;
    *(uint8_t*)0x7fff001fed66 = 0x35;
    *(uint8_t*)0x7fff001fed65 = 0x98;
    *(uint8_t*)0x7fff001fed64 = 0x15;
    *(uint8_t*)0x7fff001fed63 = 0x58;
    *(uint8_t*)0x7fff001fed62 = 0x2e;
    *(uint8_t*)0x7fff001fed61 = 0x79;
    *(uint64_t*)0x7fff001fed60 = v5310;

    // 0x1404cd062: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xd;
    *(uint8_t*)0x7fff001fedfe = 0x35;
    *(uint8_t*)0x7fff001fedfd = 0x98;
    *(uint8_t*)0x7fff001fedfc = 0x15;
    *(uint8_t*)0x7fff001fedfb = 0x58;
    *(uint8_t*)0x7fff001fedfa = 0x2e;
    *(uint8_t*)0x7fff001fedf9 = 0x79;
    *(uint64_t*)0x7fff001fedf8 = v5325;

    // 0x1404cd099: mov qword ptr [rcx + r15], r8
    *(uint8_t*)0x7fff001ff00f = 0x84;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0x5;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x25;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v4619;

    // 0x1404cd0a0: and ecx, r14d
    *(bytes<0>*)<sym> = t552;

    // 0x1404cd0a3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t553;
    *(uint8_t*)0x7fff001fee1e = t554;
    *(uint8_t*)0x7fff001fee1d = t555;
    *(uint8_t*)0x7fff001fee1c = t556;
    *(uint8_t*)0x7fff001fee1b = t557;
    *(uint8_t*)0x7fff001fee1a = t558;
    *(uint8_t*)0x7fff001fee19 = t559;
    *(uint64_t*)0x7fff001fee18 = v5396;

    // 0x1404cd1b5: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x31;
    *(uint8_t*)0x7fff001fedbe = 0x29;
    *(uint8_t*)0x7fff001fedbd = 0xcb;
    *(uint8_t*)0x7fff001fedbc = 0x29;
    *(uint8_t*)0x7fff001fedbb = 0xf6;
    *(uint8_t*)0x7fff001fedba = 0x10;
    *(uint8_t*)0x7fff001fedb9 = 0x7e;
    *(uint64_t*)0x7fff001fedb8 = v4523;

    // 0x1404cd1cc: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5761;

    // 0x1404cd1f7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5795;

    // 0x1404cd22d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t560;
    *(uint8_t*)0x7fff001fedde = t561;
    *(uint8_t*)0x7fff001feddd = t562;
    *(uint8_t*)0x7fff001feddc = t563;
    *(uint8_t*)0x7fff001feddb = t564;
    *(uint8_t*)0x7fff001fedda = t565;
    *(uint8_t*)0x7fff001fedd9 = t566;
    *(uint64_t*)0x7fff001fedd8 = v5866;

    // 0x1404cd268: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5945;

    // 0x1404cd273: mov edx, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x1404cd275: neg edx
    *(bytes<0>*)<sym> = t568;

    // 0x1404cd27d: and edx, r14d
    *(bytes<0>*)<sym> = t569;

    // 0x1404cd286: sub r12d, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x1404cd289: and r12d, r14d
    *(bytes<0>*)<sym> = t571;

    // 0x1404cd28f: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v5789;

    // 0x1404cd297: mov r11d, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x1404cd29d: shr r11d, 0xd
    *(bytes<0>*)<sym> = t572;

    // 0x1404cd2a3: test edx, edx
    *(bytes<0>*)<sym> = v5978;

    // 0x1404cd2aa: cmp dx, r12w
    *(bytes<0>*)<sym> = t573;

    // 0x1404cd2b2: add r11d, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x1404cd2b8: sub edx, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x1404cd2bb: neg r11d
    *(bytes<0>*)<sym> = t576;

    // 0x1404cd2be: and r11d, r14d
    *(bytes<0>*)<sym> = t577;

    // 0x1404cd2c1: add edx, esi
    *(bytes<0>*)<sym> = t578;

    // 0x1404cd2c3: and r14d, edx
    *(bytes<0>*)<sym> = t579;

    // 0x1404cd2c6: shl edx, 0xd
    *(bytes<0>*)<sym> = t580;

    // 0x1404cd2c9: or edx, r12d
    *(bytes<0>*)<sym> = t581;

    // 0x1404cd2d3: mov r13d, eax
    *(bytes<0>*)<sym> = t582;

    // 0x1404cd2d6: shr r13d, 0x1a
    *(bytes<0>*)<sym> = t583;

    // 0x1404cd2da: cmp r11w, r14w
    *(bytes<0>*)<sym> = t584;

    // 0x1404cd2e2: add r15d, esi
    *(bytes<0>*)<sym> = t585;

    // 0x1404cd2e5: test r15d, 0x1fff
    *(bytes<0>*)<sym> = t586;

    // 0x1404cd2f6: test r11d, r11d
    *(bytes<0>*)<sym> = v6102;

    // 0x1404cd310: movzx ecx, r12b
    *(bytes<0>*)<sym> = t587;
    *(bytes<0>*)<sym> = t588;

    // 0x1404cd314: shl ecx, 0x1a
    *(bytes<0>*)<sym> = t589;

    // 0x1404cd317: and edx, 0x3ffffff
    *(bytes<0>*)<sym> = t590;

    // 0x1404cd31d: or edx, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1404cd409: cmp r12, rcx
    *(bytes<0>*)<sym> = t592;

    // 0x1404cd47f: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6602;

    // 0x1404cd49f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t593;
    *(uint8_t*)0x7fff001fed76 = t594;
    *(uint8_t*)0x7fff001fed75 = t595;
    *(uint8_t*)0x7fff001fed74 = t596;
    *(uint8_t*)0x7fff001fed73 = t597;
    *(uint8_t*)0x7fff001fed72 = t598;
    *(uint8_t*)0x7fff001fed71 = t599;
    *(uint64_t*)0x7fff001fed70 = v6748;

    // 0x1404cd4c0: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6778;

    // 0x1404cd4f5: mov esi, r15d
    *(bytes<0>*)<sym> = t600;

    // 0x1404cd4f8: and esi, 0xa8d90afb
    *(bytes<0>*)<sym> = t601;

    // 0x1404cd542: and r11d, 0x16fee3c
    *(bytes<0>*)<sym> = t602;

    // 0x1404cd54c: cmp rdx, r8
    *(bytes<0>*)<sym> = t603;

    // 0x1404cd553: or r14d, r11d
    *(bytes<0>*)<sym> = t604;

    // 0x1404cd556: cmp r8, r9
    *(bytes<0>*)<sym> = t605;

    // 0x1404cd559: adc r10d, 0
    *(bytes<0>*)<sym> = t606;

    // 0x1404cd55d: sub r10d, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x1404cd563: add r10d, 0x8b7f71e
    *(bytes<0>*)<sym> = t608;

    // 0x1404cd59f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7103;

    // 0x1404cd5ae: mov eax, r10d
    *(bytes<0>*)<sym> = t609;

    // 0x1404cd5b1: and eax, 0x1b47eec1
    *(bytes<0>*)<sym> = t610;

    // 0x1404cd5e9: and esi, 0xf1595c2
    *(bytes<0>*)<sym> = t611;

    // 0x1404cd5f4: cmp rax, rdx
    *(bytes<0>*)<sym> = t612;

    // 0x1404cd5fb: or edi, esi
    *(bytes<0>*)<sym> = t613;

    // 0x1404cd5fd: cmp rdx, rcx
    *(bytes<0>*)<sym> = t614;

    // 0x1404cd60e: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t615;
    *(uint8_t*)0x7fff001fee46 = t616;
    *(uint8_t*)0x7fff001fee45 = t617;
    *(uint8_t*)0x7fff001fee44 = t618;
    *(uint8_t*)0x7fff001fee43 = t619;
    *(uint8_t*)0x7fff001fee42 = t620;
    *(uint8_t*)0x7fff001fee41 = t621;
    *(uint64_t*)0x7fff001fee40 = v7259;

    // 0x1404cd611: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t622;
    *(uint8_t*)0x7fff001fee4e = t623;
    *(uint8_t*)0x7fff001fee4d = t624;
    *(uint8_t*)0x7fff001fee4c = t625;
    *(uint8_t*)0x7fff001fee4b = t626;
    *(uint8_t*)0x7fff001fee4a = t627;
    *(uint8_t*)0x7fff001fee49 = t628;
    *(uint64_t*)0x7fff001fee48 = v7125;

    // 0x1404cd615: adc r9d, 0
    *(bytes<0>*)<sym> = t629;

    // 0x1404cd619: sub r9d, edi
    *(bytes<0>*)<sym> = t630;

    // 0x1404cd61c: add r9d, 0x478acae1
    *(bytes<0>*)<sym> = t631;

    // 0x1404cd657: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t632;
    *(uint8_t*)0x7fff001fed46 = t633;
    *(uint8_t*)0x7fff001fed45 = t634;
    *(uint8_t*)0x7fff001fed44 = t635;
    *(uint8_t*)0x7fff001fed43 = t636;
    *(uint8_t*)0x7fff001fed42 = t637;
    *(uint8_t*)0x7fff001fed41 = t638;
    *(uint64_t*)0x7fff001fed40 = v7317;

    // 0x1404cd680: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t639;
    *(uint8_t*)0x7fff001fedce = t640;
    *(uint8_t*)0x7fff001fedcd = t641;
    *(uint8_t*)0x7fff001fedcc = t642;
    *(uint8_t*)0x7fff001fedcb = t643;
    *(uint8_t*)0x7fff001fedca = t644;
    *(uint8_t*)0x7fff001fedc9 = t645;
    *(uint64_t*)0x7fff001fedc8 = v7414;

    // 0x1404cd687: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t646;
    *(uint8_t*)0x7fff001feda6 = t647;
    *(uint8_t*)0x7fff001feda5 = t648;
    *(uint8_t*)0x7fff001feda4 = t649;
    *(uint8_t*)0x7fff001feda3 = t650;
    *(uint8_t*)0x7fff001feda2 = t651;
    *(uint8_t*)0x7fff001feda1 = t652;
    *(uint64_t*)0x7fff001feda0 = v7433;

    // 0x1404cd6ae: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t653;
    *(uint8_t*)0x7fff001fedee = t654;
    *(uint8_t*)0x7fff001feded = t655;
    *(uint8_t*)0x7fff001fedec = t656;
    *(uint8_t*)0x7fff001fedeb = t657;
    *(uint8_t*)0x7fff001fedea = t658;
    *(uint8_t*)0x7fff001fede9 = t659;
    *(uint64_t*)0x7fff001fede8 = v7470;

    // 0x1404cd6be: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t660;
    *(uint8_t*)0x7fff001fee26 = t661;
    *(uint8_t*)0x7fff001fee25 = t662;
    *(uint8_t*)0x7fff001fee24 = t663;
    *(uint8_t*)0x7fff001fee23 = t664;
    *(uint8_t*)0x7fff001fee22 = t665;
    *(uint8_t*)0x7fff001fee21 = t666;
    *(uint64_t*)0x7fff001fee20 = v7503;

    // 0x1404cd6d1: add qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t667;
    *(uint8_t*)0x7fff001fee16 = t668;
    *(uint8_t*)0x7fff001fee15 = t669;
    *(uint8_t*)0x7fff001fee14 = t670;
    *(uint8_t*)0x7fff001fee13 = t671;
    *(uint8_t*)0x7fff001fee12 = t672;
    *(uint8_t*)0x7fff001fee11 = t673;
    *(uint64_t*)0x7fff001fee10 = t323;

    // 0x1404cd6d8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t674;
    *(uint8_t*)0x7fff001fee2e = t675;
    *(uint8_t*)0x7fff001fee2d = t676;
    *(uint8_t*)0x7fff001fee2c = t677;
    *(uint8_t*)0x7fff001fee2b = t678;
    *(uint8_t*)0x7fff001fee2a = t679;
    *(uint8_t*)0x7fff001fee29 = t680;
    *(uint64_t*)0x7fff001fee28 = v7545;

    // 0x1404cd732: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t681;
    *(uint8_t*)0x7fff001fedae = t682;
    *(uint8_t*)0x7fff001fedad = t683;
    *(uint8_t*)0x7fff001fedac = t684;
    *(uint8_t*)0x7fff001fedab = t685;
    *(uint8_t*)0x7fff001fedaa = t686;
    *(uint8_t*)0x7fff001feda9 = t687;
    *(uint64_t*)0x7fff001feda8 = v7666;

    // 0x1404cd73d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t688;
    *(uint8_t*)0x7fff001fede6 = t689;
    *(uint8_t*)0x7fff001fede5 = t690;
    *(uint8_t*)0x7fff001fede4 = t691;
    *(uint8_t*)0x7fff001fede3 = t692;
    *(uint8_t*)0x7fff001fede2 = t693;
    *(uint8_t*)0x7fff001fede1 = t694;
    *(uint64_t*)0x7fff001fede0 = v7685;

    // 0x1404cd745: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t695;
    *(uint8_t*)0x7fff001fedc6 = t696;
    *(uint8_t*)0x7fff001fedc5 = t697;
    *(uint8_t*)0x7fff001fedc4 = t698;
    *(uint8_t*)0x7fff001fedc3 = t699;
    *(uint8_t*)0x7fff001fedc2 = t700;
    *(uint8_t*)0x7fff001fedc1 = t701;
    *(uint64_t*)0x7fff001fedc0 = v7704;

    // 0x1404cd776: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t702;
    *(uint8_t*)0x7fff001fee06 = t703;
    *(uint8_t*)0x7fff001fee05 = t704;
    *(uint8_t*)0x7fff001fee04 = t705;
    *(uint8_t*)0x7fff001fee03 = t706;
    *(uint8_t*)0x7fff001fee02 = t707;
    *(uint8_t*)0x7fff001fee01 = t708;
    *(uint64_t*)0x7fff001fee00 = v7741;

    // 0x1404cd78e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t709;
    *(uint8_t*)0x7fff001fedd6 = t710;
    *(uint8_t*)0x7fff001fedd5 = t711;
    *(uint8_t*)0x7fff001fedd4 = t712;
    *(uint8_t*)0x7fff001fedd3 = t713;
    *(uint8_t*)0x7fff001fedd2 = t714;
    *(uint8_t*)0x7fff001fedd1 = t715;
    *(uint64_t*)0x7fff001fedd0 = v7774;

    // 0x1404cd7a6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7807;

    // 0x1404cd835: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t716;
    *(uint8_t*)0x7fff001fee16 = t717;
    *(uint8_t*)0x7fff001fee15 = t718;
    *(uint8_t*)0x7fff001fee14 = t719;
    *(uint8_t*)0x7fff001fee13 = t720;
    *(uint8_t*)0x7fff001fee12 = t721;
    *(uint8_t*)0x7fff001fee11 = t722;
    *(uint64_t*)0x7fff001fee10 = v7952;

    // 0x1404cd844: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t723;
    *(uint8_t*)0x7fff001fee26 = t724;
    *(uint8_t*)0x7fff001fee25 = t725;
    *(uint8_t*)0x7fff001fee24 = t726;
    *(uint8_t*)0x7fff001fee23 = t727;
    *(uint8_t*)0x7fff001fee22 = t728;
    *(uint8_t*)0x7fff001fee21 = t729;
    *(uint64_t*)0x7fff001fee20 = v7977;

    // 0x1404cd85d: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8012;

    // 0x1404cd883: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t730;
    *(uint8_t*)0x7fff001fee76 = t731;
    *(uint8_t*)0x7fff001fee75 = t732;
    *(uint8_t*)0x7fff001fee74 = t733;
    *(uint8_t*)0x7fff001fee73 = t734;
    *(uint8_t*)0x7fff001fee72 = t735;
    *(uint8_t*)0x7fff001fee71 = t736;
    *(uint64_t*)0x7fff001fee70 = v8050;

    // 0x1404cd88e: mov qword ptr [rbx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t737;
    *(uint8_t*)0x7fff001feece = t738;
    *(uint8_t*)0x7fff001feecd = t739;
    *(uint8_t*)0x7fff001feecc = t740;
    *(uint8_t*)0x7fff001feecb = t741;
    *(uint8_t*)0x7fff001feeca = t742;
    *(uint8_t*)0x7fff001feec9 = t743;
    *(uint64_t*)0x7fff001feec8 = v8071;

    // 0x1404cd8da: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t744;
    *(uint8_t*)0x7fff001fef2e = t745;
    *(uint8_t*)0x7fff001fef2d = t746;
    *(uint8_t*)0x7fff001fef2c = t747;
    *(uint8_t*)0x7fff001fef2b = t748;
    *(uint8_t*)0x7fff001fef2a = t749;
    *(uint8_t*)0x7fff001fef29 = t750;
    *(uint64_t*)0x7fff001fef28 = v8159;

    // 0x1404cd8f8: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t751;
    *(uint8_t*)0x7fff001fef36 = t752;
    *(uint8_t*)0x7fff001fef35 = t753;
    *(uint8_t*)0x7fff001fef34 = t754;
    *(uint8_t*)0x7fff001fef33 = t755;
    *(uint8_t*)0x7fff001fef32 = t756;
    *(uint8_t*)0x7fff001fef31 = t757;
    *(uint64_t*)0x7fff001fef30 = v8204;

    // 0x1404cd917: mov qword ptr [rbx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t758;
    *(uint8_t*)0x7fff001fef3e = t759;
    *(uint8_t*)0x7fff001fef3d = t760;
    *(uint8_t*)0x7fff001fef3c = t761;
    *(uint8_t*)0x7fff001fef3b = t762;
    *(uint8_t*)0x7fff001fef3a = t763;
    *(uint8_t*)0x7fff001fef39 = t764;
    *(uint64_t*)0x7fff001fef38 = v8237;

    // 0x1404cd936: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t765;
    *(uint8_t*)0x7fff001fef96 = t766;
    *(uint8_t*)0x7fff001fef95 = t767;
    *(uint8_t*)0x7fff001fef94 = t768;
    *(uint8_t*)0x7fff001fef93 = t769;
    *(uint8_t*)0x7fff001fef92 = t770;
    *(uint8_t*)0x7fff001fef91 = t771;
    *(uint64_t*)0x7fff001fef90 = v8272;

    // 0x1404cd976: mov qword ptr [rbx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t772;
    *(uint8_t*)0x7fff001fef9e = t773;
    *(uint8_t*)0x7fff001fef9d = t774;
    *(uint8_t*)0x7fff001fef9c = t775;
    *(uint8_t*)0x7fff001fef9b = t776;
    *(uint8_t*)0x7fff001fef9a = t777;
    *(uint8_t*)0x7fff001fef99 = t778;
    *(uint64_t*)0x7fff001fef98 = v8334;

    // 0x1404cd9db: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t779;
    *(uint8_t*)0x7fff001fefb6 = t780;
    *(uint8_t*)0x7fff001fefb5 = t781;
    *(uint8_t*)0x7fff001fefb4 = t782;
    *(uint8_t*)0x7fff001fefb3 = t783;
    *(uint8_t*)0x7fff001fefb2 = t784;
    *(uint8_t*)0x7fff001fefb1 = t785;
    *(uint64_t*)0x7fff001fefb0 = v8485;

    // 0x1404cd9f9: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t786;
    *(uint8_t*)0x7fff001fefde = t787;
    *(uint8_t*)0x7fff001fefdd = t788;
    *(uint8_t*)0x7fff001fefdc = t789;
    *(uint8_t*)0x7fff001fefdb = t790;
    *(uint8_t*)0x7fff001fefda = t791;
    *(uint8_t*)0x7fff001fefd9 = t792;
    *(uint64_t*)0x7fff001fefd8 = v8522;

    // 0x1403fd97f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1403fd984;

    // 0x1403fd98c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x1403fd990;

    // 0x843e059925cd8064: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t793;
    *(uint8_t*)0x843e059925cd8064 = t793;

    // 0x843e059925cd8066: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t794;
    *(uint8_t*)0x843e059925cd8064 = t794;

    // 0x843e059925cd8068: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t795;
    *(uint8_t*)0x843e059925cd8064 = t795;

    // 0x843e059925cd806a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t796;
    *(uint8_t*)0x843e059925cd8064 = t796;

    // 0x843e059925cd806c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t797;
    *(uint8_t*)0x843e059925cd8064 = t797;

    // 0x843e059925cd806e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t798;
    *(uint8_t*)0x843e059925cd8064 = t798;

    // 0x843e059925cd8070: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t799;
    *(uint8_t*)0x843e059925cd8064 = t799;

    // 0x843e059925cd8072: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t800;
    *(uint8_t*)0x843e059925cd8064 = t800;

    // 0x843e059925cd8074: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t801;
    *(uint8_t*)0x843e059925cd8064 = t801;

    // 0x843e059925cd8076: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t802;
    *(uint8_t*)0x843e059925cd8064 = t802;

    // 0x843e059925cd8078: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t803;
    *(uint8_t*)0x843e059925cd8064 = t803;

    // 0x843e059925cd807a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t804;
    *(uint8_t*)0x843e059925cd8064 = t804;

    // 0x843e059925cd807c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t805;
    *(uint8_t*)0x843e059925cd8064 = t805;

    // 0x843e059925cd807e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t806;
    *(uint8_t*)0x843e059925cd8064 = t806;

    // 0x843e059925cd8080: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t807;
    *(uint8_t*)0x843e059925cd8064 = t807;

    // 0x843e059925cd8082: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t808;
    *(uint8_t*)0x843e059925cd8064 = t808;

    // 0x843e059925cd8084: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t809;
    *(uint8_t*)0x843e059925cd8064 = t809;

    // 0x843e059925cd8086: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t810;
    *(uint8_t*)0x843e059925cd8064 = t810;

    // 0x843e059925cd8088: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t811;
    *(uint8_t*)0x843e059925cd8064 = t811;

    // 0x843e059925cd808a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t812;
    *(uint8_t*)0x843e059925cd8064 = t812;

    // 0x843e059925cd808c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t813;
    *(uint8_t*)0x843e059925cd8064 = t813;

    // 0x843e059925cd808e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t814;
    *(uint8_t*)0x843e059925cd8064 = t814;

    // 0x843e059925cd8090: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t815;
    *(uint8_t*)0x843e059925cd8064 = t815;

    // 0x843e059925cd8092: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t816;
    *(uint8_t*)0x843e059925cd8064 = t816;

    // 0x843e059925cd8094: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t817;
    *(uint8_t*)0x843e059925cd8064 = t817;

    // 0x843e059925cd8096: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t818;
    *(uint8_t*)0x843e059925cd8064 = t818;

    // 0x843e059925cd8098: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t819;
    *(uint8_t*)0x843e059925cd8064 = t819;

    // 0x843e059925cd809a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t820;
    *(uint8_t*)0x843e059925cd8064 = t820;

    // 0x843e059925cd809c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t821;
    *(uint8_t*)0x843e059925cd8064 = t821;

    // 0x843e059925cd809e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t822;
    *(uint8_t*)0x843e059925cd8064 = t822;

    // 0x843e059925cd80a0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t823;
    *(uint8_t*)0x843e059925cd8064 = t823;

    // 0x843e059925cd80a2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t824;
    *(uint8_t*)0x843e059925cd8064 = t824;

    // 0x843e059925cd80a4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t825;
    *(uint8_t*)0x843e059925cd8064 = t825;

    // 0x843e059925cd80a6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t826;
    *(uint8_t*)0x843e059925cd8064 = t826;

    // 0x843e059925cd80a8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t827;
    *(uint8_t*)0x843e059925cd8064 = t827;

    // 0x843e059925cd80aa: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t828;
    *(uint8_t*)0x843e059925cd8064 = t828;

    // 0x843e059925cd80ac: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t829;
    *(uint8_t*)0x843e059925cd8064 = t829;

    // 0x843e059925cd80ae: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t830;
    *(uint8_t*)0x843e059925cd8064 = t830;

    // 0x843e059925cd80b0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t831;
    *(uint8_t*)0x843e059925cd8064 = t831;

    // 0x843e059925cd80b2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t832;
    *(uint8_t*)0x843e059925cd8064 = t832;

    // 0x843e059925cd80b4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t833;
    *(uint8_t*)0x843e059925cd8064 = t833;

    // 0x843e059925cd80b6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t834;
    *(uint8_t*)0x843e059925cd8064 = t834;

    // 0x843e059925cd80b8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t835;
    *(uint8_t*)0x843e059925cd8064 = t835;
```
