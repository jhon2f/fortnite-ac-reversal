# Devirtualized pseudocode — chain driver_1403f701b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f701b` |
| seed | `0xb02710ae19b553f1` |
| insns_emulated | `4000` |
| expected_insns | `1455` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4342c173192a0588` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1385 |
| raw mem_writes | 6444 |
| stmts after lifting | 3007 |
| constant-only writes before fold | 1202 |
| constant-only writes after fold  | 1202 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 657 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x4c2d82e58ce2e8d0
   rcx = 0x280f876e6a9c7d1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x4342c173192a058a
```

## CSE common sub-expressions

```
    t1 = (v2862 - v2792)
    t2 = (v2939 - v2928)
    t3 = (v2971 - v2932)
    t4 = (v2981 + v2973)
    t5 = (v3333 - v2792)
    t6 = (v3335 + v2932)
    t7 = (v3343 - v2883)
    t8 = (v3359 + v3351)
    t9 = (v3361 + v3420)
   t10 = (v3620 >> 0x21)
   t11 = (v3640 >> 0x20)
   t12 = (v3796 ^ v3794)
   t13 = (v3798 * v3794)
   t14 = (v3809 >> 0x3c)
   t15 = (v3818 >> 0x20)
   t16 = (v3820 >> (zext<64>(extract<7:0>(v3811)) & 0x3f))
   t17 = (v3836 ^ v3834)
   t18 = (v3838 * v3834)
   t19 = (v3849 >> 0x3c)
   t20 = (v3858 >> 0x20)
   t21 = (v3860 >> (zext<64>(extract<7:0>(v3851)) & 0x3f))
   t22 = (v3827 ^ v3805)
   t23 = (v3874 * v3794)
   t24 = (v3867 ^ v3845)
   t25 = (v3885 * v3834)
   t26 = (v3881 ^ v3892)
   t27 = concat(extract<63:8>(v3845), ((v3944 == 1) ? 0x1 : 0x0))
   t28 = (v3954 ^ v3952)
   t29 = (v3956 * v3952)
   t30 = (v3967 >> 0x3c)
   t31 = (v3976 >> 0x20)
   t32 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t33 = (v3985 ^ v3963)
   t34 = (v3992 * v3952)
   t35 = (v3999 ^ v3892)
   t36 = concat(0x0, ((v4029 == 1) ? 0x1 : 0x0))
   t37 = (v4039 ^ v4037)
   t38 = (v4041 * v4037)
   t39 = (v4052 >> 0x3c)
   t40 = (v4061 >> 0x20)
   t41 = (v4063 >> (zext<64>(extract<7:0>(v4054)) & 0x3f))
   t42 = (v4070 ^ v4048)
   t43 = (v4077 * v4037)
   t44 = (v4084 ^ v3892)
   t45 = concat(0xbb34698c531d95, ((v4103 == 1) ? 0x1 : 0x0))
   t46 = concat(0x0, (((v4029 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)))
   t47 = concat(0x0, ((((v4029 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)) & ((v4103 == 1) ? 0x1 : 0x0)))
   t48 = zext<?>(v4126)
   t49 = zext<?>(v4265)
   t50 = zext<?>(v4268)
   t51 = (v4269 + v4269)
   t52 = (v3618 + v4284)
   t53 = (v4286 - v4276)
   t54 = (v4288 & v4315)
   t55 = zext<?>(v4326)
   t56 = zext<?>(v4329)
   t57 = zext<?>(v4347)
   t58 = (v4290 & v4315)
   t59 = zext<?>(v4371)
   t60 = zext<?>(v4380)
   t61 = (v4381 << 0x21)
   t62 = (v4389 | v4356)
   t63 = (v4416 + v4414)
   t64 = (v4396 * v4420)
   t65 = (v4422 + v2053)
   t66 = (v4616 * v4414)
   t67 = (v4667 & v4315)
   t68 = (v4624 >> 0x21)
   t69 = zext<?>(v4698)
   t70 = (v4699 << 0x21)
   t71 = (v4707 | v4669)
   t72 = (v4723 ^ v4721)
   t73 = (v4727 * v4721)
   t74 = (v4738 >> 0x3c)
   t75 = (v4747 >> 0x20)
   t76 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
   t77 = (v4765 ^ v4763)
   t78 = (v4767 * v4763)
   t79 = (v4778 >> 0x3c)
   t80 = (v4787 >> 0x20)
   t81 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t82 = (v4756 ^ v4734)
   t83 = (v4803 * v4721)
   t84 = (v4796 ^ v4774)
   t85 = (v4814 * v4763)
   t86 = (v4810 ^ v4821)
   t87 = concat(extract<63:8>(v4825), ((v4840 == 1) ? 0x1 : 0x0))
   t88 = (v4857 ^ v4844)
   t89 = (v4859 * v4844)
   t90 = (v4870 >> 0x3c)
   t91 = (v4879 >> 0x20)
   t92 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
   t93 = (v4888 ^ v4866)
   t94 = (v4895 * v4844)
   t95 = (v4902 ^ v4821)
   t96 = concat(0x2d9466c45aa733, ((v4932 == 1) ? 0x1 : 0x0))
   t97 = (v4938 ^ v4936)
   t98 = (v4940 * v4936)
   t99 = (v4951 >> 0x3c)
  t100 = (v4960 >> 0x20)
  t101 = (v4962 >> (zext<64>(extract<7:0>(v4953)) & 0x3f))
  t102 = (v4969 ^ v4947)
  t103 = (v4976 * v4936)
  t104 = concat(0x2d9466c45aa733, (((v4932 == 1) ? 0x1 : 0x0) & ((v4840 == 1) ? 0x1 : 0x0)))
  t105 = (v4983 ^ v4821)
  t106 = concat(0x0, ((v5009 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v5023)
  t108 = zext<?>(v5033)
  t109 = (v4639 + v5041)
  t110 = (v5043 * v5034)
  t111 = (v5051 - v5053)
  t112 = (v4639 + v5055)
  t113 = (v5063 - v5045)
  t114 = (v4630 + v5053)
  t115 = (v5079 + v5045)
  t116 = (v5087 + v5097)
  t117 = (v5120 + v5041)
  t118 = (v5128 * v5049)
  t119 = (v5120 + v5055)
  t120 = (v5147 - v5130)
  t121 = (v5111 + v5053)
  t122 = (v5163 + v5130)
  t123 = (v5171 + v5179)
  t124 = zext<?>(v5193)
  t125 = zext<?>(v5196)
  t126 = (v5197 + v5197)
  t127 = zext<?>(v5212)
  t128 = (v5213 - v5204)
  t129 = (v5223 + v5215)
  t130 = (v5233 & v5235)
  t131 = (v5225 | 0xfffffff)
  t132 = -(v5244)
  t133 = (v5215 + v5251)
  t134 = (v5259 + 0x5988206d)
  t135 = (v5215 + 0x5988206d)
  t136 = (v5269 & v5235)
  t137 = concat(0x0, (((~(v5293) & ~(v5297)) == 1) ? 0x1 : 0x0))
  t138 = (v5261 & v5235)
  t139 = zext<?>(v5316)
  t140 = (v5317 << 0x21)
  t141 = (v5338 | v5301)
  t142 = (v5363 + v5371)
  t143 = (v5373 * v5134)
  t144 = (v5363 + v5055)
  t145 = (v5379 - v5375)
  t146 = (v5354 + v5053)
  t147 = (v5395 + v5375)
  t148 = (v5403 + v5411)
  t149 = (v5423 + v5425)
  t150 = (v5427 - v5204)
  t151 = (v5458 & v5235)
  t152 = (v5429 & v5235)
  t153 = zext<?>(v5476)
  t154 = zext<?>(v5479)
  t155 = (v5431 & v5235)
  t156 = concat(0x0, (((~(v5503) & ~(v5507)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5524)
  t158 = zext<?>(v5544)
  t159 = zext<?>(v5553)
  t160 = zext<?>(v5562)
  t161 = (v5563 << 0x21)
  t162 = (v5571 | v5487)
  t163 = (v5596 + v5371)
  t164 = (v5604 * v5049)
  t165 = (v5596 + v5055)
  t166 = (v5610 - v5606)
  t167 = (v5587 + v2928)
  t168 = (v5626 + v5606)
  t169 = (v5634 + v5642)
  t170 = zext<?>(v5656)
  t171 = zext<?>(v5659)
  t172 = (v5660 + v5660)
  t173 = (v5675 + v5654)
  t174 = (v5685 + v5677)
  t175 = (v5687 - v5667)
  t176 = (v5695 & v5714)
  t177 = zext<?>(v5723)
  t178 = zext<?>(v5728)
  t179 = (v5697 & v5714)
  t180 = concat(0x0, (((~(v5752) & ~(v5756)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v5773)
  t182 = zext<?>(v5791)
  t183 = zext<?>(v5794)
  t184 = zext<?>(v5803)
  t185 = zext<?>(v5812)
  t186 = (v5813 << 0x21)
  t187 = (v5821 | v5736)
  t188 = (v5859 + v5867)
  t189 = (v5869 * v5871)
  t190 = (v5859 + v5055)
  t191 = (v5888 - v5873)
  t192 = (v5850 + v5904)
  t193 = (v5906 + v5873)
  t194 = (v5914 + v5924)
  t195 = zext<?>(v5938)
  t196 = zext<?>(v5941)
  t197 = (v5942 + v5942)
  t198 = (v5677 - v5949)
  t199 = (v5957 & v5967)
  t200 = zext<?>(v5976)
  t201 = zext<?>(v5979)
  t202 = (v5987 >> 0x2)
  t203 = (v5959 & v5967)
  t204 = concat(0x0, (((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6020)
  t206 = zext<?>(v6036)
  t207 = zext<?>(v6039)
  t208 = zext<?>(v6048)
  t209 = zext<?>(v6057)
  t210 = (v6058 << 0x21)
  t211 = (v6066 | v5996)
  t212 = (v6106 + v5867)
  t213 = (v6114 * v5871)
  t214 = (v6129 - v6116)
  t215 = (v6145 + v6137)
  t216 = (v6106 + v5055)
  t217 = (v6161 - v6155)
  t218 = (v6169 - v6116)
  t219 = (v6097 + v5904)
  t220 = (v6185 + v6116)
  t221 = (v6195 + v6155)
  t222 = (v6229 - v5936)
  t223 = (v6246 + v6236)
  t224 = (v6269 + v5867)
  t225 = (v6277 * v5871)
  t226 = (v6285 - v6279)
  t227 = (v6293 - v6193)
  t228 = (v6312 + v6320)
  t229 = (v6269 + v5055)
  t230 = (v6336 - v6344)
  t231 = (v6348 - v6279)
  t232 = (v6258 + v6193)
  t233 = (v6364 + v6279)
  t234 = (v6372 + v6344)
  t235 = zext<?>(v6400)
  t236 = zext<?>(v6403)
  t237 = (v6404 + v6404)
  t238 = (v6419 + v6244)
  t239 = (v6421 & v6423)
  t240 = -(v6411)
  t241 = (v6432 + v6244)
  t242 = (v6440 + 0x4f2e9f57)
  t243 = (v6448 & v6423)
  t244 = (v6463 + v6244)
  t245 = zext<?>(v6477)
  t246 = concat(0x0, (((~(v6494) & ~(v6498)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v6502)
  t248 = zext<?>(v6520)
  t249 = zext<?>(v6542)
  t250 = zext<?>(v6551)
  t251 = (v6552 << 0x21)
  t252 = (v6560 | v6456)
  t253 = (v6583 - v6567)
  t254 = (v6610 + v6591)
  t255 = (v6631 - v6622)
  t256 = (v6641 + v6633)
  t257 = (v6651 - v6653)
  t258 = (v6622 + v6655)
  t259 = (v6671 + v6663)
  t260 = (v6673 + v6683)
  t261 = (v6706 - v6699)
  t262 = (v6716 + v6708)
  t263 = (v6699 + v6655)
  t264 = (v6738 + v6730)
  t265 = (v6750 ^ v6748)
  t266 = (v6752 * v6748)
  t267 = (v6763 >> 0x3c)
  t268 = (v6772 >> 0x20)
  t269 = (v6774 >> (zext<64>(extract<7:0>(v6765)) & 0x3f))
  t270 = (v6740 + v6726)
  t271 = (v6781 ^ v6759)
  t272 = (v6796 * v6748)
  t273 = (v6803 ^ v4821)
  t274 = (v6829 ^ v6827)
  t275 = (v6831 * v6827)
  t276 = (v6842 >> 0x3c)
  t277 = (v6851 >> 0x20)
  t278 = (v6853 >> (zext<64>(extract<7:0>(v6844)) & 0x3f))
  t279 = (v6869 ^ v6867)
  t280 = (v6871 * v6867)
  t281 = (v6882 >> 0x3c)
  t282 = (v6891 >> 0x20)
  t283 = (v6893 >> (zext<64>(extract<7:0>(v6884)) & 0x3f))
  t284 = (v6860 ^ v6838)
  t285 = (v6907 * v6827)
  t286 = (v6900 ^ v6878)
  t287 = (v6918 * v6867)
  t288 = (v6925 ^ v6914)
  t289 = (v6936 ^ v6929)
  t290 = (v6960 ^ v6958)
  t291 = (v6962 * v6958)
  t292 = (v6973 >> 0x3c)
  t293 = (v6982 >> 0x20)
  t294 = (v6984 >> (zext<64>(extract<7:0>(v6975)) & 0x3f))
  t295 = (v6991 ^ v6969)
  t296 = (v6998 * v6958)
  t297 = (v7005 ^ v6914)
  t298 = (v7016 ^ v7009)
  t299 = (v7038 + v6567)
  t300 = (v7071 + v6814)
  t301 = (v7073 * v7081)
  t302 = (v7094 | v6945)
  t303 = concat(0x0, ((v7101 == 1) ? 0x1 : 0x0))
  t304 = (v7107 ^ v7105)
  t305 = (v7109 * v7105)
  t306 = (v7120 >> 0x3c)
  t307 = (v7129 >> 0x20)
  t308 = (v7131 >> (zext<64>(extract<7:0>(v7122)) & 0x3f))
  t309 = (v7138 ^ v7116)
  t310 = (v7158 * v7105)
  t311 = (v7165 ^ v6914)
  t312 = (v7176 ^ v7169)
  t313 = concat(0x0, ((v7190 == 1) ? 0x1 : 0x0))
  t314 = (v7209 ^ v7207)
  t315 = (v7211 * v7207)
  t316 = (v7222 >> 0x3c)
  t317 = (v7231 >> 0x20)
  t318 = (v7233 >> (zext<64>(extract<7:0>(v7224)) & 0x3f))
  t319 = zext<?>(v7247)
  t320 = (v7240 ^ v7218)
  t321 = (v7255 * v7207)
  t322 = (v7262 ^ v6914)
  t323 = (v7284 - v7083)
  t324 = (v7294 + v7286)
  t325 = (v7296 * v7248)
  t326 = (v7344 + v7083)
  t327 = (v7398 - v7361)
  t328 = (v7412 - v7361)
  t329 = (v7414 - v7408)
  t330 = (v7470 + v7422)
  t331 = (v7486 - v7484)
  t332 = (v7488 - v7361)
  t333 = (v7537 - v7361)
  t334 = (v7539 - v7408)
  t335 = (v7573 ^ v7571)
  t336 = (v7575 * v7571)
  t337 = (v7586 >> 0x3c)
  t338 = (v7595 >> 0x20)
  t339 = (v7597 >> (zext<64>(extract<7:0>(v7588)) & 0x3f))
  t340 = (v7611 + v7563)
  t341 = (v7604 ^ v7582)
  t342 = (v7621 * v7571)
  t343 = (v7628 ^ v3892)
  t344 = (v7632 - v7361)
  t345 = (v7639 - v7408)
  t346 = (v7683 + v7675)
  t347 = (v7361 + v4445)
  t348 = (v7693 + v7484)
  t349 = (v7725 + v7717)
  t350 = (v7760 * v7767)
  t351 = (v7773 | v7348)
  t352 = (v7775 * v7767)
  t353 = (v7799 * v7797)
  t354 = (v7801 + v7769)
  t355 = (v7813 * v7767)
  t356 = zext<?>(v7821)
  t357 = zext<?>(v7824)
  t358 = zext<?>(v7832)
  t359 = zext<?>(v7843)
  t360 = zext<?>(v7848)
  t361 = zext<?>(v7856)
  t362 = zext<?>(v7865)
  t363 = zext<?>(v7868)
  t364 = zext<?>(v7877)
  t365 = (v7885 >> 0x1b)
  t366 = (v7894 >> 0x1a)
  t367 = zext<?>(v7903)
  t368 = concat(0x0, ((v7920 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v7947)
  t370 = concat(0x0, (((~(v7937) & ~(v7941)) == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v7970)
  t372 = zext<?>(v7981)
  t373 = zext<?>(v7986)
  t374 = zext<?>(v7994)
  t375 = zext<?>(v8003)
  t376 = zext<?>(v8012)
  t377 = (v8004 << 0x1b)
  t378 = (v7878 | v8020)
  t379 = (v8034 >> 0x36)
  t380 = (v7819 >> 0x35)
  t381 = zext<?>(v8050)
  t382 = concat(0x0, ((v8070 == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v8074)
  t384 = concat(0x0, ((v8091 == 1) ? 0x1 : 0x0))
  t385 = zext<?>(v8099)
  t386 = concat(0x0, (((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0))
  t387 = zext<?>(v8124)
  t388 = zext<?>(v8133)
  t389 = concat(0x0, ((v8154 == 1) ? 0x1 : 0x0))
  t390 = zext<?>(v8158)
  t391 = zext<?>(v8166)
  t392 = zext<?>(v8174)
  t393 = zext<?>(v8182)
  t394 = zext<?>(v8191)
  t395 = (v8200 & v8027)
  t396 = (v8202 + v7815)
  t397 = zext<?>(v8217)
  t398 = (v8218 << 0x36)
  t399 = (v8209 + v8226)
  t400 = (v7793 * v8241)
  t401 = (v8247 * v8249)
  t402 = (v8233 + v8243)
  t403 = (v8251 + v8243)
  t404 = (v7805 + v8273)
  t405 = (v8263 - v8273)
  t406 = (v8530 - v8523)
  t407 = (v8540 + v8532)
  t408 = (v8550 | v6938)
  t409 = (v8552 | v7018)
  t410 = concat(0x0, ((v8571 == 0) ? 0x1 : 0x0))
  t411 = zext<?>(v8629)
  t412 = (v8630 | v4220)
  t413 = (v8637 * v8542)
  t414 = (v8650 + v8644)
  t415 = concat(0x9757502e960e49, ((v4029 == 1) ? 0x1 : 0x0))
  t416 = concat(0x9757502e960e49, (((v4029 == 1) ? 0x1 : 0x0) & ((v4103 == 1) ? 0x1 : 0x0)))
  t417 = concat(0x9757502e960e49, ((((v4029 == 1) ? 0x1 : 0x0) & ((v4103 == 1) ? 0x1 : 0x0)) & ((v3944 == 1) ? 0x1 : 0x0)))
  t418 = zext<?>(v8742)
  t419 = zext<?>(v8766)
  t420 = concat(0x0, (((v8571 == 0) ? 0x1 : 0x0) & v5030))
  t421 = zext<?>(v8825)
  t422 = zext<?>(v8828)
  t423 = zext<?>(v8836)
  t424 = (v8844 * v8699)
  t425 = extract<127:64>((zext<?>(v8844) * 0x21bd91f31854cedc))
  t426 = (v8846 + v8668)
  t427 = ((v8855 + v8685) + zext<?>(v8865))
  t428 = (v8879 + v8863)
  t429 = ((v8889 + v8871) + zext<?>(v8883))
  t430 = (v8910 + v8912)
  t431 = (v8922 - v8912)
  t432 = (v8914 + v8934)
  t433 = (v8924 - v8934)
  t434 = (v8957 + v8949)
  t435 = zext<?>(v9037)
  t436 = zext<?>(v9107)
  t437 = zext<?>(v9112)
  t438 = (v9113 | v9067)
  t439 = (v9129 * v9136)
  t440 = (v9120 + v9138)
  t441 = (v9152 * v9154)
  t442 = (v9170 * v9166)
  t443 = (v9176 * v8625)
  t444 = (v9188 * v9168)
  t445 = (v9195 - v9184)
  t446 = (v9199 * v9207)
  t447 = (v9172 - v9184)
  t448 = (v9213 + v9038)
  t449 = (v9221 - v9209)
  t450 = (v9237 * v9136)
  t451 = (v9239 * v9243)
  t452 = (v9142 + v9256)
  t453 = (v9294 * v8625)
  t454 = (v9302 + v9298)
  t455 = (v9304 * v9207)
  t456 = (v9298 - v9312)
  t457 = (v9335 + v9327)
  t458 = (v9368 * v9366)
  t459 = (v9370 + v9156)
  t460 = (v9362 * v9382)
  t461 = (v9388 * v9360)
  t462 = (v9360 * v9366)
  t463 = (v9390 + v9384)
  t464 = (v9394 + v9384)
  t465 = (v9461 * v6567)
  t466 = (v9463 + v9184)
  t467 = (v9477 * v9475)
  t468 = (v9479 + v9213)
  t469 = (v9467 + v9209)
  t470 = (v9485 - v9209)
  t471 = (v9491 - v9209)
  t472 = (v9499 - v9209)
  t473 = (v9507 + v9233)
  t474 = (v9515 - v9233)
  t475 = (v9523 - v9233)
  t476 = (v9531 - v9233)
  t477 = (v9676 * v9678)
  t478 = (v9686 * v9678)
  t479 = (v9703 + v6807)
  t480 = (v9719 * v9296)
  t481 = (v9727 * v9296)
  t482 = (v9711 * v9296)
  t483 = (v9737 * v9721)
  t484 = (v9721 * v9743)
  t485 = (v9680 + v9745)
  t486 = (v9697 - v9745)
  t487 = (v9743 - v9745)
  t488 = (v9757 * v9773)
  t489 = (v9749 + v9775)
  t490 = (v9765 - v9775)
  t491 = (v9797 + v9779)
  t492 = (v9870 * v9872)
  t493 = (v9880 * v9878)
  t494 = (v9882 + v9874)
  t495 = (v9872 * v9878)
  t496 = (v9894 + v9256)
  t497 = (v9886 + v9906)
  t498 = (v9898 - v9906)
  t499 = (v9947 + v7266)
  t500 = (v9729 + v9701)
  t501 = (v9949 + v9957)
  t502 = (v9961 * v9773)
  t503 = (v9729 - v9969)
  t504 = (v9981 + v9973)
  t505 = (v9957 - v9969)
  t506 = (v10015 + v10007)
  t507 = (v9997 + v7515)
  t508 = (v10053 + v10045)
  t509 = (v9969 + v9723)
  t510 = (v10091 + v10083)
  t511 = (v10120 - v9733)
  t512 = (v10130 + v9733)
  t513 = (v9327 - v10227)
  t514 = (v10237 + v10229)
  t515 = (v10259 + v10251)
  t516 = (v10281 + v10273)
  t517 = (v9739 + v4510)
  t518 = (v10295 + v9312)
  t519 = (v10303 + v10227)
  t520 = (v10343 + v10335)
  t521 = (v10345 + v7739)
  t522 = zext<?>(v10417)
  t523 = (v10518 * v10516)
  t524 = (v10524 >> 0x20)
  t525 = (v10533 >> 0x3c)
  t526 = (v10526 >> (zext<64>(extract<7:0>(v10535)) & 0x3f))
  t527 = (v10542 ^ v10520)
  t528 = (v10549 * v10516)
  t529 = (v10556 ^ v10514)
  t530 = (v10567 * v10560)
  t531 = (v10573 ^ v10514)
  t532 = (v10575 ^ v10569)
  t533 = (v10589 * v10560)
  t534 = (v10595 ^ v10591)
  t535 = (v10604 * v10560)
  t536 = (v10610 - v10606)
  t537 = extract<63:56>(v2048)
  t538 = extract<55:48>(v2048)
  t539 = extract<47:40>(v2048)
  t540 = extract<39:32>(v2048)
  t541 = extract<31:24>(v2048)
  t542 = extract<23:16>(v2048)
  t543 = extract<15:8>(v2048)
  t544 = extract<63:56>(v2050)
  t545 = extract<55:48>(v2050)
  t546 = extract<47:40>(v2050)
  t547 = extract<39:32>(v2050)
  t548 = extract<31:24>(v2050)
  t549 = extract<23:16>(v2050)
  t550 = extract<15:8>(v2050)
  t551 = extract<63:56>(v2054)
  t552 = extract<55:48>(v2054)
  t553 = extract<47:40>(v2054)
  t554 = extract<39:32>(v2054)
  t555 = extract<31:24>(v2054)
  t556 = extract<23:16>(v2054)
  t557 = extract<15:8>(v2054)
  t558 = extract<63:56>(v2058)
  t559 = extract<55:48>(v2058)
  t560 = extract<47:40>(v2058)
  t561 = extract<39:32>(v2058)
  t562 = extract<31:24>(v2058)
  t563 = extract<23:16>(v2058)
  t564 = extract<15:8>(v2058)
  t565 = extract<63:56>(v2056)
  t566 = extract<55:48>(v2056)
  t567 = extract<47:40>(v2056)
  t568 = extract<39:32>(v2056)
  t569 = extract<31:24>(v2056)
  t570 = extract<23:16>(v2056)
  t571 = extract<15:8>(v2056)
  t572 = extract<63:56>(v2051)
  t573 = extract<55:48>(v2051)
  t574 = extract<47:40>(v2051)
  t575 = extract<39:32>(v2051)
  t576 = extract<31:24>(v2051)
  t577 = extract<23:16>(v2051)
  t578 = extract<15:8>(v2051)
  t579 = extract<63:56>(v2053)
  t580 = extract<55:48>(v2053)
  t581 = extract<47:40>(v2053)
  t582 = extract<39:32>(v2053)
  t583 = extract<31:24>(v2053)
  t584 = extract<23:16>(v2053)
  t585 = extract<15:8>(v2053)
  t586 = extract<63:56>(v2055)
  t587 = extract<55:48>(v2055)
  t588 = extract<47:40>(v2055)
  t589 = extract<39:32>(v2055)
  t590 = extract<31:24>(v2055)
  t591 = extract<23:16>(v2055)
  t592 = extract<15:8>(v2055)
  t593 = extract<63:56>(v2057)
  t594 = extract<55:48>(v2057)
  t595 = extract<47:40>(v2057)
  t596 = extract<39:32>(v2057)
  t597 = extract<31:24>(v2057)
  t598 = extract<23:16>(v2057)
  t599 = extract<15:8>(v2057)
  t600 = extract<63:56>(v2403)
  t601 = extract<55:48>(v2403)
  t602 = extract<47:40>(v2403)
  t603 = extract<39:32>(v2403)
  t604 = extract<31:24>(v2403)
  t605 = extract<23:16>(v2403)
  t606 = extract<15:8>(v2403)
  t607 = extract<63:56>(v2059)
  t608 = extract<55:48>(v2059)
  t609 = extract<47:40>(v2059)
  t610 = extract<39:32>(v2059)
  t611 = extract<31:24>(v2059)
  t612 = extract<23:16>(v2059)
  t613 = extract<15:8>(v2059)
  t614 = extract<63:56>(v2049)
  t615 = extract<55:48>(v2049)
  t616 = extract<47:40>(v2049)
  t617 = extract<39:32>(v2049)
  t618 = extract<31:24>(v2049)
  t619 = extract<23:16>(v2049)
  t620 = extract<15:8>(v2049)
  t621 = extract<63:56>(v2792)
  t622 = extract<55:48>(v2792)
  t623 = extract<47:40>(v2792)
  t624 = extract<39:32>(v2792)
  t625 = extract<31:24>(v2792)
  t626 = extract<23:16>(v2792)
  t627 = extract<15:8>(v2792)
  t628 = extract<63:56>(v2883)
  t629 = extract<55:48>(v2883)
  t630 = extract<47:40>(v2883)
  t631 = extract<39:32>(v2883)
  t632 = extract<31:24>(v2883)
  t633 = extract<23:16>(v2883)
  t634 = extract<15:8>(v2883)
  t635 = extract<63:56>(v2941)
  t636 = extract<55:48>(v2941)
  t637 = extract<47:40>(v2941)
  t638 = extract<39:32>(v2941)
  t639 = extract<31:24>(v2941)
  t640 = extract<23:16>(v2941)
  t641 = extract<15:8>(v2941)
  t642 = extract<63:56>(v2928)
  t643 = extract<55:48>(v2928)
  t644 = extract<47:40>(v2928)
  t645 = extract<39:32>(v2928)
  t646 = extract<31:24>(v2928)
  t647 = extract<23:16>(v2928)
  t648 = extract<15:8>(v2928)
  t649 = extract<63:56>(v3622)
  t650 = extract<55:48>(v3622)
  t651 = extract<47:40>(v3622)
  t652 = extract<39:32>(v3622)
  t653 = extract<31:24>(v3622)
  t654 = extract<23:16>(v3622)
  t655 = extract<15:8>(v3622)
  t656 = extract<63:56>(v3642)
  t657 = extract<55:48>(v3642)
  t658 = extract<47:40>(v3642)
  t659 = extract<39:32>(v3642)
  t660 = extract<31:24>(v3642)
  t661 = extract<23:16>(v3642)
  t662 = extract<15:8>(v3642)
  t663 = (v3929 - v3936)
  t664 = ((v3944 == 1) ? 0x1 : 0x0)
  t665 = extract<63:56>(v3892)
  t666 = extract<55:48>(v3892)
  t667 = extract<47:40>(v3892)
  t668 = extract<39:32>(v3892)
  t669 = extract<31:24>(v3892)
  t670 = extract<23:16>(v3892)
  t671 = extract<15:8>(v3892)
  t672 = (v4003 - v4021)
  t673 = ((v4029 == 1) ? 0x1 : 0x0)
  t674 = (v4088 - v4095)
  t675 = ((v4103 == 1) ? 0x1 : 0x0)
  t676 = ((((v4029 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)) & ((v4103 == 1) ? 0x1 : 0x0))
  t677 = zext<?>(v4125)
  t678 = extract<63:56>(v3618)
  t679 = extract<55:48>(v3618)
  t680 = extract<47:40>(v3618)
  t681 = extract<39:32>(v3618)
  t682 = extract<31:24>(v3618)
  t683 = extract<23:16>(v3618)
  t684 = extract<15:8>(v3618)
  t685 = extract<31:0>(v3618)
  t686 = (v4265 & 0x23d6f9e5)
  t687 = extract<63:56>(v4300)
  t688 = extract<55:48>(v4300)
  t689 = extract<47:40>(v4300)
  t690 = extract<39:32>(v4300)
  t691 = extract<31:24>(v4300)
  t692 = extract<23:16>(v4300)
  t693 = extract<15:8>(v4300)
  t694 = extract<31:0>(v4324)
  t695 = (v4326 & 0x2a856109)
  t696 = (v4317 - v4284)
  t697 = (extract<31:0>(v4345) + zext<?>(v4339))
  t698 = (v4317 - v4356)
  t699 = (v4347 - (v4329 + zext<?>(v4365)))
  t700 = (v4371 + 0x1542b084)
  t701 = extract<63:56>(v4396)
  t702 = extract<55:48>(v4396)
  t703 = extract<47:40>(v4396)
  t704 = extract<39:32>(v4396)
  t705 = extract<31:24>(v4396)
  t706 = extract<23:16>(v4396)
  t707 = extract<15:8>(v4396)
  t708 = extract<63:56>(v4426)
  t709 = extract<55:48>(v4426)
  t710 = extract<47:40>(v4426)
  t711 = extract<39:32>(v4426)
  t712 = extract<31:24>(v4426)
  t713 = extract<23:16>(v4426)
  t714 = extract<15:8>(v4426)
  t715 = extract<63:56>(v4458)
  t716 = extract<55:48>(v4458)
  t717 = extract<47:40>(v4458)
  t718 = extract<39:32>(v4458)
  t719 = extract<31:24>(v4458)
  t720 = extract<23:16>(v4458)
  t721 = extract<15:8>(v4458)
  t722 = extract<63:56>(v4484)
  t723 = extract<55:48>(v4484)
  t724 = extract<47:40>(v4484)
  t725 = extract<39:32>(v4484)
  t726 = extract<31:24>(v4484)
  t727 = extract<23:16>(v4484)
  t728 = extract<15:8>(v4484)
  t729 = extract<63:56>(v4549)
  t730 = extract<55:48>(v4549)
  t731 = extract<47:40>(v4549)
  t732 = extract<39:32>(v4549)
  t733 = extract<31:24>(v4549)
  t734 = extract<23:16>(v4549)
  t735 = extract<15:8>(v4549)
  t736 = extract<63:56>(v4562)
  t737 = extract<55:48>(v4562)
  t738 = extract<47:40>(v4562)
  t739 = extract<39:32>(v4562)
  t740 = extract<31:24>(v4562)
  t741 = extract<23:16>(v4562)
  t742 = extract<15:8>(v4562)
  t743 = extract<63:56>(v4575)
  t744 = extract<55:48>(v4575)
  t745 = extract<47:40>(v4575)
  t746 = extract<39:32>(v4575)
  t747 = extract<31:24>(v4575)
  t748 = extract<23:16>(v4575)
  t749 = extract<15:8>(v4575)
  t750 = extract<63:56>(v4588)
  t751 = extract<55:48>(v4588)
  t752 = extract<47:40>(v4588)
  t753 = extract<39:32>(v4588)
  t754 = extract<31:24>(v4588)
  t755 = extract<23:16>(v4588)
  t756 = extract<15:8>(v4588)
  t757 = (extract<31:0>(v4683) + zext<?>(v4692))
  t758 = (v4825 - v4832)
  t759 = extract<63:56>(v4725)
  t760 = extract<55:48>(v4725)
  t761 = extract<47:40>(v4725)
  t762 = extract<39:32>(v4725)
  t763 = extract<31:24>(v4725)
  t764 = extract<23:16>(v4725)
  t765 = extract<15:8>(v4725)
  t766 = extract<63:56>(v4821)
  t767 = extract<55:48>(v4821)
  t768 = extract<47:40>(v4821)
  t769 = extract<39:32>(v4821)
  t770 = extract<31:24>(v4821)
  t771 = extract<23:16>(v4821)
  t772 = extract<15:8>(v4821)
  t773 = (v4906 - v4924)
  t774 = (v4994 - v5001)
  t775 = ((v5009 == 1) ? 0x1 : 0x0)
  t776 = extract<31:0>(v5013)
  t777 = (((v4932 == 1) ? 0x1 : 0x0) & ((v4840 == 1) ? 0x1 : 0x0))
  t778 = zext<?>(v5022)
  t779 = extract<31:24>(v5023)
  t780 = extract<23:16>(v5023)
  t781 = extract<15:8>(v5023)
  t782 = (v5023 & extract<31:0>(v5013))
  t783 = extract<63:56>(v5049)
  t784 = extract<55:48>(v5049)
  t785 = extract<47:40>(v5049)
  t786 = extract<39:32>(v5049)
  t787 = extract<31:24>(v5033)
  t788 = extract<23:16>(v5033)
  t789 = extract<15:8>(v5033)
  t790 = extract<31:0>(v5191)
  t791 = (v5193 & 0x4988206e)
  t792 = (v5237 - v5277)
  t793 = (v5277 - v5301)
  t794 = (extract<31:0>(v5299) - zext<?>(v5310))
  t795 = extract<31:0>(v5474)
  t796 = (v5476 & 0x69517b26)
  t797 = (v5487 - v5467)
  t798 = extract<63:56>(v5345)
  t799 = extract<55:48>(v5345)
  t800 = extract<47:40>(v5345)
  t801 = extract<39:32>(v5345)
  t802 = extract<31:24>(v5345)
  t803 = extract<23:16>(v5345)
  t804 = extract<15:8>(v5345)
  t805 = (extract<31:0>(v5509) | v5479)
  t806 = (v5467 - v5532)
  t807 = (extract<31:0>(v5542) + zext<?>(v5536))
  t808 = (v5544 - v5524)
  t809 = (v5553 + 0x74a8bd93)
  t810 = extract<31:0>(v5654)
  t811 = (v5656 & 0x98503d3f)
  t812 = (v5723 & 0x6bfe873c)
  t813 = (v5736 - v5716)
  t814 = extract<63:56>(v5707)
  t815 = extract<55:48>(v5707)
  t816 = extract<47:40>(v5707)
  t817 = extract<39:32>(v5707)
  t818 = extract<31:24>(v5707)
  t819 = extract<23:16>(v5707)
  t820 = extract<15:8>(v5707)
  t821 = (extract<31:0>(v5758) | v5728)
  t822 = (v5716 - v5460)
  t823 = extract<31:0>(v5789)
  t824 = (v5791 + zext<?>(v5783))
  t825 = (v5794 - v5773)
  t826 = (v5803 + 0x75ff439e)
  t827 = extract<63:56>(v5828)
  t828 = extract<55:48>(v5828)
  t829 = extract<47:40>(v5828)
  t830 = extract<39:32>(v5828)
  t831 = extract<31:24>(v5828)
  t832 = extract<23:16>(v5828)
  t833 = extract<15:8>(v5828)
  t834 = extract<63:56>(v5055)
  t835 = extract<55:48>(v5055)
  t836 = extract<47:40>(v5055)
  t837 = extract<39:32>(v5055)
  t838 = extract<31:24>(v5055)
  t839 = extract<23:16>(v5055)
  t840 = extract<15:8>(v5055)
  t841 = extract<31:0>(v5936)
  t842 = (v5938 & 0xe9cf2c64)
  t843 = extract<31:0>(v5726)
  t844 = (v5976 & 0x2e0361ac)
  t845 = (v5996 - v5969)
  t846 = (extract<31:0>(v6018) | v5979)
  t847 = (extract<31:0>(v5989) - 0x3a73cb19)
  t848 = (v6036 + zext<?>(v6030))
  t849 = (v6039 - v6020)
  t850 = (v6048 + 0x1701b0d6)
  t851 = extract<63:56>(v6073)
  t852 = extract<55:48>(v6073)
  t853 = extract<47:40>(v6073)
  t854 = extract<39:32>(v6073)
  t855 = extract<31:24>(v6073)
  t856 = extract<23:16>(v6073)
  t857 = extract<15:8>(v6073)
  t858 = extract<31:0>(v6244)
  t859 = (v6400 & 0x4f2e9f57)
  t860 = (extract<31:0>(v6475) & 0x2afe494a)
  t861 = (v6456 - v6425)
  t862 = (extract<31:0>(v6500) | v6477)
  t863 = (v6425 - v6419)
  t864 = (extract<31:0>(v6518) + zext<?>(v6512))
  t865 = extract<63:56>(v6467)
  t866 = extract<55:48>(v6467)
  t867 = extract<47:40>(v6467)
  t868 = extract<39:32>(v6467)
  t869 = extract<31:24>(v6467)
  t870 = extract<23:16>(v6467)
  t871 = extract<15:8>(v6467)
  t872 = (v6520 - v6502)
  t873 = (v6542 + 0x157f24a5)
  t874 = extract<63:56>(v6567)
  t875 = extract<55:48>(v6567)
  t876 = extract<47:40>(v6567)
  t877 = extract<39:32>(v6567)
  t878 = extract<31:24>(v6567)
  t879 = extract<23:16>(v6567)
  t880 = extract<15:8>(v6567)
  t881 = extract<63:56>(v6807)
  t882 = extract<55:48>(v6807)
  t883 = extract<47:40>(v6807)
  t884 = extract<39:32>(v6807)
  t885 = extract<31:24>(v6807)
  t886 = extract<23:16>(v6807)
  t887 = extract<15:8>(v6807)
  t888 = extract<63:56>(v6938)
  t889 = extract<55:48>(v6938)
  t890 = extract<47:40>(v6938)
  t891 = extract<39:32>(v6938)
  t892 = extract<31:24>(v6938)
  t893 = extract<23:16>(v6938)
  t894 = extract<15:8>(v6938)
  t895 = extract<63:56>(v7018)
  t896 = extract<55:48>(v7018)
  t897 = extract<47:40>(v7018)
  t898 = extract<39:32>(v7018)
  t899 = extract<31:24>(v7018)
  t900 = extract<23:16>(v7018)
  t901 = extract<15:8>(v7018)
  t902 = extract<63:56>(v7042)
  t903 = extract<55:48>(v7042)
  t904 = extract<47:40>(v7042)
  t905 = extract<39:32>(v7042)
  t906 = extract<31:24>(v7042)
  t907 = extract<23:16>(v7042)
  t908 = extract<15:8>(v7042)
  t909 = extract<63:56>(v7185)
  t910 = extract<55:48>(v7185)
  t911 = extract<47:40>(v7185)
  t912 = extract<39:32>(v7185)
  t913 = extract<31:24>(v7185)
  t914 = extract<23:16>(v7185)
  t915 = extract<15:8>(v7185)
  t916 = (extract<31:0>(v7205) & extract<31:0>(v7103))
  t917 = extract<63:56>(v7266)
  t918 = extract<55:48>(v7266)
  t919 = extract<47:40>(v7266)
  t920 = extract<39:32>(v7266)
  t921 = extract<31:24>(v7266)
  t922 = extract<23:16>(v7266)
  t923 = extract<15:8>(v7266)
  t924 = extract<63:56>(v7248)
  t925 = extract<55:48>(v7248)
  t926 = extract<47:40>(v7248)
  t927 = extract<39:32>(v7248)
  t928 = extract<31:24>(v7247)
  t929 = extract<23:16>(v7247)
  t930 = extract<15:8>(v7247)
  t931 = extract<63:56>(v7739)
  t932 = extract<55:48>(v7739)
  t933 = extract<47:40>(v7739)
  t934 = extract<39:32>(v7739)
  t935 = extract<31:24>(v7739)
  t936 = extract<23:16>(v7739)
  t937 = extract<15:8>(v7739)
  t938 = extract<63:56>(v7775)
  t939 = extract<55:48>(v7775)
  t940 = extract<47:40>(v7775)
  t941 = extract<39:32>(v7775)
  t942 = extract<31:24>(v7775)
  t943 = extract<23:16>(v7775)
  t944 = extract<15:8>(v7775)
  t945 = extract<31:0>(v7819)
  t946 = (v7821 & 0x378d5e4)
  t947 = (v7824 + v7824)
  t948 = extract<31:0>((v7841 + v6244))
  t949 = (v7843 & 0x7ffffff)
  t950 = -(v7832)
  t951 = extract<31:0>((v7819 + v7857))
  t952 = (v7865 + 0x778d5e4)
  t953 = (v7868 & 0x7ffffff)
  t954 = (extract<31:0>(v7896) & 0x5014a9b)
  t955 = (v7848 - 0x778d5e4)
  t956 = (v7877 - v7848)
  t957 = extract<31:0>(v6073)
  t958 = extract<63:56>(v7948)
  t959 = extract<55:48>(v7948)
  t960 = extract<47:40>(v7948)
  t961 = extract<39:32>(v7948)
  t962 = (extract<31:0>(v7887) + extract<31:0>(v7926))
  t963 = extract<31:0>((v7971 + v7979))
  t964 = (v7981 & 0x7ffffff)
  t965 = (v7981 - v7903)
  t966 = (v7994 - extract<31:0>(v7961))
  t967 = (0x7ffffff & v8003)
  t968 = (extract<31:0>(v8043) & 0x37a)
  t969 = (v7970 & 0x7ffffff)
  t970 = (extract<31:0>(v8072) & extract<31:0>(v7926))
  t971 = (v7986 - 0x280a54d)
  t972 = (extract<31:0>(v8097) | v8074)
  t973 = (v8012 - v7986)
  t974 = (v7903 + extract<31:0>(v7961))
  t975 = -(v8124)
  t976 = (v8133 & 0x7ffffff)
  t977 = (extract<31:0>(v8156) & extract<31:0>(v7961))
  t978 = (v8158 | extract<31:0>(v8122))
  t979 = (v8166 | v8050)
  t980 = (v8099 + extract<31:0>(v8036))
  t981 = (v8182 - v8174)
  t982 = (v8191 + 0x1bd)
  t983 = extract<63:56>(v8575)
  t984 = extract<55:48>(v8575)
  t985 = extract<47:40>(v8575)
  t986 = extract<39:32>(v8575)
  t987 = extract<31:24>(v8575)
  t988 = extract<23:16>(v8575)
  t989 = extract<15:8>(v8575)
  t990 = extract<63:56>(v8305)
  t991 = extract<55:48>(v8305)
  t992 = extract<47:40>(v8305)
  t993 = extract<39:32>(v8305)
  t994 = extract<31:24>(v8305)
  t995 = extract<23:16>(v8305)
  t996 = extract<15:8>(v8305)
  t997 = extract<63:56>(v8599)
  t998 = extract<55:48>(v8599)
  t999 = extract<47:40>(v8599)
  t1000 = extract<39:32>(v8599)
  t1001 = extract<31:24>(v8599)
  t1002 = extract<23:16>(v8599)
  t1003 = extract<15:8>(v8599)
  t1004 = (v5033 & extract<31:0>(v8623))
  t1005 = extract<63:56>(v8658)
  t1006 = extract<55:48>(v8658)
  t1007 = extract<47:40>(v8658)
  t1008 = extract<39:32>(v8658)
  t1009 = extract<31:24>(v8658)
  t1010 = extract<23:16>(v8658)
  t1011 = extract<15:8>(v8658)
  t1012 = extract<31:0>(v8735)
  t1013 = ((((v4029 == 1) ? 0x1 : 0x0) & ((v4103 == 1) ? 0x1 : 0x0)) & ((v3944 == 1) ? 0x1 : 0x0))
  t1014 = zext<?>(v8765)
  t1015 = (((v8571 == 0) ? 0x1 : 0x0) & v5030)
  t1016 = zext<?>(v8824)
  t1017 = (v8825 & extract<31:0>(v5013))
  t1018 = (v8828 | 0x1)
  t1019 = extract<63:56>(v8891)
  t1020 = extract<55:48>(v8891)
  t1021 = extract<47:40>(v8891)
  t1022 = extract<39:32>(v8891)
  t1023 = extract<31:24>(v8891)
  t1024 = extract<23:16>(v8891)
  t1025 = extract<15:8>(v8891)
  t1026 = (extract<31:0>(v8941) >> 0x4)
  t1027 = extract<63:56>(v8881)
  t1028 = extract<55:48>(v8881)
  t1029 = extract<47:40>(v8881)
  t1030 = extract<39:32>(v8881)
  t1031 = extract<31:24>(v8881)
  t1032 = extract<23:16>(v8881)
  t1033 = extract<15:8>(v8881)
  t1034 = (0x3c8f * v9037)
  t1035 = (v9107 & 0x3ffc)
  t1036 = extract<63:56>(v9239)
  t1037 = extract<55:48>(v9239)
  t1038 = extract<47:40>(v9239)
  t1039 = extract<39:32>(v9239)
  t1040 = extract<31:24>(v9239)
  t1041 = extract<23:16>(v9239)
  t1042 = extract<15:8>(v9239)
  t1043 = extract<63:56>(v9256)
  t1044 = extract<55:48>(v9256)
  t1045 = extract<47:40>(v9256)
  t1046 = extract<39:32>(v9256)
  t1047 = extract<31:24>(v9256)
  t1048 = extract<23:16>(v9256)
  t1049 = extract<15:8>(v9256)
  t1050 = extract<63:56>(v9279)
  t1051 = extract<55:48>(v9279)
  t1052 = extract<47:40>(v9279)
  t1053 = extract<39:32>(v9279)
  t1054 = extract<31:24>(v9279)
  t1055 = extract<23:16>(v9279)
  t1056 = extract<15:8>(v9279)
  t1057 = extract<63:56>(v9312)
  t1058 = extract<55:48>(v9312)
  t1059 = extract<47:40>(v9312)
  t1060 = extract<39:32>(v9312)
  t1061 = extract<31:24>(v9312)
  t1062 = extract<23:16>(v9312)
  t1063 = extract<15:8>(v9312)
  t1064 = extract<63:56>(v9345)
  t1065 = extract<55:48>(v9345)
  t1066 = extract<47:40>(v9345)
  t1067 = extract<39:32>(v9345)
  t1068 = extract<31:24>(v9345)
  t1069 = extract<23:16>(v9345)
  t1070 = extract<15:8>(v9345)
  t1071 = extract<63:56>(v9440)
  t1072 = extract<55:48>(v9440)
  t1073 = extract<47:40>(v9440)
  t1074 = extract<39:32>(v9440)
  t1075 = extract<31:24>(v9440)
  t1076 = extract<23:16>(v9440)
  t1077 = extract<15:8>(v9440)
  t1078 = extract<63:56>(v9655)
  t1079 = extract<55:48>(v9655)
  t1080 = extract<47:40>(v9655)
  t1081 = extract<39:32>(v9655)
  t1082 = extract<31:24>(v9655)
  t1083 = extract<23:16>(v9655)
  t1084 = extract<15:8>(v9655)
  t1085 = extract<63:56>(v9801)
  t1086 = extract<55:48>(v9801)
  t1087 = extract<47:40>(v9801)
  t1088 = extract<39:32>(v9801)
  t1089 = extract<31:24>(v9801)
  t1090 = extract<23:16>(v9801)
  t1091 = extract<15:8>(v9801)
  t1092 = extract<63:56>(v9836)
  t1093 = extract<55:48>(v9836)
  t1094 = extract<47:40>(v9836)
  t1095 = extract<39:32>(v9836)
  t1096 = extract<31:24>(v9836)
  t1097 = extract<23:16>(v9836)
  t1098 = extract<15:8>(v9836)
  t1099 = extract<63:56>(v9029)
  t1100 = extract<55:48>(v9029)
  t1101 = extract<47:40>(v9029)
  t1102 = extract<39:32>(v9029)
  t1103 = extract<31:24>(v9029)
  t1104 = extract<23:16>(v9029)
  t1105 = extract<15:8>(v9029)
  t1106 = extract<63:56>(v9928)
  t1107 = extract<55:48>(v9928)
  t1108 = extract<47:40>(v9928)
  t1109 = extract<39:32>(v9928)
  t1110 = extract<31:24>(v9928)
  t1111 = extract<23:16>(v9928)
  t1112 = extract<15:8>(v9928)
  t1113 = extract<63:56>(v10101)
  t1114 = extract<55:48>(v10101)
  t1115 = extract<47:40>(v10101)
  t1116 = extract<39:32>(v10101)
  t1117 = extract<31:24>(v10101)
  t1118 = extract<23:16>(v10101)
  t1119 = extract<15:8>(v10101)
  t1120 = extract<63:56>(v10144)
  t1121 = extract<55:48>(v10144)
  t1122 = extract<47:40>(v10144)
  t1123 = extract<39:32>(v10144)
  t1124 = extract<31:24>(v10144)
  t1125 = extract<23:16>(v10144)
  t1126 = extract<15:8>(v10144)
  t1127 = concat(v8900, v8901, v8902, v8903, v8904, v8905, v8906, v8907, v9046, v9047, v9048, v9049, v9050, v9051, v9052, v9053)
  t1128 = extract<63:56>(v10409)
  t1129 = extract<55:48>(v10409)
  t1130 = extract<47:40>(v10409)
  t1131 = extract<39:32>(v10409)
  t1132 = extract<31:24>(v10409)
  t1133 = extract<23:16>(v10409)
  t1134 = extract<15:8>(v10409)
  t1135 = extract<63:56>(v10442)
  t1136 = extract<55:48>(v10442)
  t1137 = extract<47:40>(v10442)
  t1138 = extract<39:32>(v10442)
  t1139 = extract<31:24>(v10442)
  t1140 = extract<23:16>(v10442)
  t1141 = extract<15:8>(v10442)
  t1142 = extract<63:56>(v10440)
  t1143 = extract<55:48>(v10440)
  t1144 = extract<47:40>(v10440)
  t1145 = extract<39:32>(v10440)
  t1146 = extract<31:24>(v10440)
  t1147 = extract<23:16>(v10440)
  t1148 = extract<15:8>(v10440)
  t1149 = extract<7:0>(v10606)
  t1150 = (0x2 * extract<7:0>(v10606))
  t1151 = (0x3 * extract<7:0>(v10606))
  t1152 = (0x4 * extract<7:0>(v10606))
  t1153 = (0x5 * extract<7:0>(v10606))
  t1154 = (0x6 * extract<7:0>(v10606))
  t1155 = (0x7 * extract<7:0>(v10606))
  t1156 = (0x8 * extract<7:0>(v10606))
  t1157 = (0x9 * extract<7:0>(v10606))
  t1158 = (0xa * extract<7:0>(v10606))
  t1159 = (0xb * extract<7:0>(v10606))
  t1160 = (0xc * extract<7:0>(v10606))
  t1161 = (0xd * extract<7:0>(v10606))
  t1162 = (0xe * extract<7:0>(v10606))
  t1163 = (0xf * extract<7:0>(v10606))
  t1164 = (0x10 * extract<7:0>(v10606))
  t1165 = (0x11 * extract<7:0>(v10606))
  t1166 = (0x12 * extract<7:0>(v10606))
  t1167 = (0x13 * extract<7:0>(v10606))
  t1168 = (0x14 * extract<7:0>(v10606))
  t1169 = (0x15 * extract<7:0>(v10606))
  t1170 = (0x16 * extract<7:0>(v10606))
  t1171 = (0x17 * extract<7:0>(v10606))
  t1172 = (0x18 * extract<7:0>(v10606))
  t1173 = (0x19 * extract<7:0>(v10606))
  t1174 = (0x1a * extract<7:0>(v10606))
  t1175 = (0x1b * extract<7:0>(v10606))
  t1176 = (0x1c * extract<7:0>(v10606))
  t1177 = (0x1d * extract<7:0>(v10606))
  t1178 = (0x1e * extract<7:0>(v10606))
  t1179 = (0x1f * extract<7:0>(v10606))
  t1180 = (0x20 * extract<7:0>(v10606))
  t1181 = (0x21 * extract<7:0>(v10606))
  t1182 = (0x22 * extract<7:0>(v10606))
  t1183 = (0x23 * extract<7:0>(v10606))
  t1184 = (0x24 * extract<7:0>(v10606))
  t1185 = (0x25 * extract<7:0>(v10606))
  t1186 = (0x26 * extract<7:0>(v10606))
  t1187 = (0x27 * extract<7:0>(v10606))
  t1188 = (0x28 * extract<7:0>(v10606))
  t1189 = (0x29 * extract<7:0>(v10606))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140226fd1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14211d993: mov rbp, rsp
    rbp = v2770;

    // 0x14211d99d: mov r13, qword ptr [r12 + 0x100]
    r13 = v2055;

    // 0x14211d9a5: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14211d9ea: sub rbx, r13
    rbx = t1;

    // 0x14211d9f1: imul rbx, rax
    rbx = v2864;

    // 0x14211da0f: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x14211da2b: sub rdx, r15
    rdx = t2;

    // 0x14211da36: mov rcx, rdx
    rcx = v2941;

    // 0x14211da39: sub rcx, rax
    rcx = t3;

    // 0x14211da46: add r8, rcx
    r8 = t4;

    // 0x14211da49: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14211da62: mov rdi, rdx
    rdi = v3004;

    // 0x14211da65: xor rdi, rsi
    rdi = v3006;

    // 0x14211da6c: mov rcx, rdi
    rcx = v3017;

    // 0x14211da73: mov r9, rdi
    r9 = v3017;

    // 0x14211da8a: mov r10, rdx
    r10 = v3004;

    // 0x14211da8d: mov r14, rdx
    r14 = v3004;

    // 0x14211da90: xor r10, rdi
    r10 = v3053;

    // 0x14211da97: mov rcx, r10
    rcx = v3066;

    // 0x14211da9e: mov r11, r10
    r11 = v3066;

    // 0x14211dad9: mov rdi, r14
    rdi = v3057;

    // 0x14211dadc: xor rdi, rsi
    rdi = v3136;

    // 0x14211dae3: mov rcx, rdi
    rcx = v3158;

    // 0x14211daea: mov r10, rdi
    r10 = v3158;

    // 0x14211db22: mov r10, r14
    r10 = v3057;

    // 0x14211db25: xor r10, rdi
    r10 = v3235;

    // 0x14211db2c: mov rcx, r10
    rcx = v3246;

    // 0x14211db33: mov r11, r10
    r11 = v3246;

    // 0x14211db68: mov rcx, r15
    rcx = v2928;

    // 0x14211db6b: sub rcx, r13
    rcx = t5;

    // 0x14211db6e: add rcx, rax
    rcx = t6;

    // 0x14211db71: sub rcx, rbx
    rcx = t7;

    // 0x14211db7e: add r15, rcx
    r15 = t8;

    // 0x14211db91: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2991;

    // 0x14211db95: mov rdi, rbx
    rdi = v3380;

    // 0x14211db98: xor rdi, rsi
    rdi = v3378;

    // 0x14211db9f: mov rcx, rdi
    rcx = v3391;

    // 0x14211dba6: mov rax, rdi
    rax = v3391;

    // 0x14211dbb0: imul r8, r13
    r8 = v2983;

    // 0x14211dbb8: add r15, r8
    r15 = t9;

    // 0x14211dbcc: mov r8, rbx
    r8 = v3380;

    // 0x14211dbcf: xor r8, rdi
    r8 = v3454;

    // 0x14211dbd6: mov rcx, r8
    rcx = v3465;

    // 0x14211dbdd: mov rsi, r8
    rsi = v3465;

    // 0x14211dbfb: mov r8, rbx
    r8 = v3380;

    // 0x14211dbfe: mov r11, rbx
    r11 = v3380;

    // 0x14211dc01: xor r8, rdi
    r8 = v3512;

    // 0x14211dc08: mov rcx, r8
    rcx = v3525;

    // 0x14211dc0f: mov r10, r8
    r10 = v3525;

    // 0x14211dc44: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2915;

    // 0x14211dc53: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x14211dc5b: mov rdi, r14
    rdi = v3618;

    // 0x14211dc5e: shr rdi, 0x21
    rdi = t10;

    // 0x14211dc66: mov rdi, r14
    rdi = v3618;

    // 0x14211dc69: shr rdi, 0x20
    rdi = t11;

    // 0x14211dc71: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x14211dc78: mov r10, qword ptr [rbp - 0x10]
    r10 = v2849;

    // 0x14211dc96: mov rdi, r11
    rdi = v3516;

    // 0x14211dc99: xor rdi, rsi
    rdi = v3693;

    // 0x14211dca0: mov rcx, rdi
    rcx = v3704;

    // 0x14211dca7: mov r8, rdi
    r8 = v3704;

    // 0x14211dcd9: mov r12, rsi
    r12 = v3774;

    // 0x14211dcea: mov r8, r14
    r8 = v3618;

    // 0x14211dced: xor r8, rdi
    r8 = t12;

    // 0x14211dcf0: imul r8, rdi
    r8 = t13;

    // 0x14211dcf4: mov rcx, r8
    rcx = v3805;

    // 0x14211dcf7: shr rcx, 0x3c
    rcx = t14;

    // 0x14211dcfb: mov rsi, r8
    rsi = v3805;

    // 0x14211dcfe: shr rsi, 0x20
    rsi = t15;

    // 0x14211dd02: shr rsi, cl
    rsi = t16;

    // 0x14211dd0f: mov r11, r14
    r11 = v3618;

    // 0x14211dd12: xor r11, r10
    r11 = t17;

    // 0x14211dd15: imul r11, r10
    r11 = t18;

    // 0x14211dd19: mov rcx, r11
    rcx = v3845;

    // 0x14211dd1c: shr rcx, 0x3c
    rcx = t19;

    // 0x14211dd20: mov rax, r11
    rax = v3845;

    // 0x14211dd23: shr rax, 0x20
    rax = t20;

    // 0x14211dd27: shr rax, cl
    rax = t21;

    // 0x14211dd2a: xor rsi, r8
    rsi = t22;

    // 0x14211dd2d: imul rsi, rdi
    rsi = t23;

    // 0x14211dd31: xor rax, r11
    rax = t24;

    // 0x14211dd34: imul rax, r10
    rax = t25;

    // 0x14211dd42: mov r9, rdx
    r9 = v3601;

    // 0x14211dd45: mov r10, rcx
    r10 = v3907;

    // 0x14211dd4c: xor rsi, rax
    rsi = t26;

    // 0x14211dd5c: sete r11b
    r11 = t27;

    // 0x14211dd6e: mov rdi, r14
    rdi = v3618;

    // 0x14211dd71: xor rdi, rsi
    rdi = t28;

    // 0x14211dd74: imul rdi, rsi
    rdi = t29;

    // 0x14211dd78: mov rcx, rdi
    rcx = v3963;

    // 0x14211dd7b: shr rcx, 0x3c
    rcx = t30;

    // 0x14211dd7f: mov r8, rdi
    r8 = v3963;

    // 0x14211dd82: shr r8, 0x20
    r8 = t31;

    // 0x14211dd86: shr r8, cl
    r8 = t32;

    // 0x14211dd89: xor r8, rdi
    r8 = t33;

    // 0x14211dd8c: imul r8, rsi
    r8 = t34;

    // 0x14211dd90: xor r8, rax
    r8 = t35;

    // 0x14211dda7: sete dl
    rdx = t36;

    // 0x14211ddb7: mov rdi, r14
    rdi = v3618;

    // 0x14211ddba: xor rdi, rsi
    rdi = t37;

    // 0x14211ddbd: imul rdi, rsi
    rdi = t38;

    // 0x14211ddc1: mov rcx, rdi
    rcx = v4048;

    // 0x14211ddc4: shr rcx, 0x3c
    rcx = t39;

    // 0x14211ddc8: mov r8, rdi
    r8 = v4048;

    // 0x14211ddcb: shr r8, 0x20
    r8 = t40;

    // 0x14211ddcf: shr r8, cl
    r8 = t41;

    // 0x14211ddd2: xor r8, rdi
    r8 = t42;

    // 0x14211ddd5: imul r8, rsi
    r8 = t43;

    // 0x14211ddd9: xor r8, rax
    r8 = t44;

    // 0x14211dde9: sete sil
    rsi = t45;

    // 0x14211ddf1: and dl, r11b
    rdx = t46;

    // 0x14211ddf4: and dl, sil
    rdx = t47;

    // 0x14211ddf7: movzx eax, dl
    rax = t48;

    // 0x14211de0b: mov rsi, r10
    rsi = v3916;

    // 0x14211de0e: or rsi, rdi
    rsi = v4147;

    // 0x14211de18: or rsi, rax
    rsi = v4129;

    // 0x14211de22: mov rcx, rsi
    rcx = v4180;

    // 0x14211de25: or rcx, r12
    rcx = v3781;

    // 0x14211de2f: mov rsi, rcx
    rsi = v4200;

    // 0x14211de32: or rsi, qword ptr [rbp - 0xc0]
    rsi = v3666;

    // 0x14211de4a: imul rcx, rsi
    rcx = v4238;

    // 0x14211de5f: mov ecx, r14d
    rcx = t49;

    // 0x14211de62: and ecx, 0x23d6f9e5
    rcx = t50;

    // 0x14211de68: add rcx, rcx
    rcx = t51;

    // 0x14211de75: lea rdi, [r14 + rsi]
    rdi = t52;

    // 0x14211de79: mov r8, rdi
    r8 = v4286;

    // 0x14211de7c: sub rdi, rcx
    rdi = t53;

    // 0x14211de7f: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2673;

    // 0x14211de86: imul rax, qword ptr [r14 + 0x30]
    rax = v2050;

    // 0x14211de9c: and r8, rbx
    r8 = t54;

    // 0x14211de9f: mov rax, qword ptr [rbp - 0x30]
    rax = v3642;

    // 0x14211dea3: mov ecx, eax
    rcx = t55;

    // 0x14211dea5: and ecx, 0x2a856109
    rcx = t56;

    // 0x14211deae: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3622;

    // 0x14211deb2: adc edx, 0
    rdx = t57;

    // 0x14211deb5: and rdi, rbx
    rdi = t58;

    // 0x14211debb: sbb edx, ecx
    rdx = t59;

    // 0x14211debd: add edx, 0x1542b084
    rdx = t60;

    // 0x14211dec3: shl rdx, 0x21
    rdx = t61;

    // 0x14211dec7: or rdx, rdi
    rdx = t62;

    // 0x14211ded1: mov r8, qword ptr [rbp - 0x38]
    r8 = v2792;

    // 0x14211ded5: mov rax, qword ptr [rbp - 0x58]
    rax = v2883;

    // 0x14211ded9: lea rcx, [rax + r8]
    rcx = t63;

    // 0x14211dee7: imul rdx, rdi
    rdx = t64;

    // 0x14211deeb: add rdx, qword ptr [r14 + 0xf8]
    rdx = t65;

    // 0x14211def9: mov rdx, qword ptr [r14]
    rdx = v2710;

    // 0x14211df03: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x14211df19: mov r10, qword ptr [r14 + 0x50]
    r10 = v2054;

    // 0x14211df24: mov rax, qword ptr [r14 + 0xa8]
    rax = v2315;

    // 0x14211df32: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2390;

    // 0x14211df59: mov rdx, qword ptr [r14 + 0xe8]
    rdx = v2051;

    // 0x14211df67: mov rdx, qword ptr [r14 + 0x150]
    rdx = v2403;

    // 0x14211df75: mov rdx, qword ptr [r14 + 0x158]
    rdx = v2059;

    // 0x14211df83: mov rdx, qword ptr [r14 + 0x170]
    rdx = v2049;

    // 0x14211df9f: mov r12, qword ptr [rbp - 0x20]
    r12 = v2794;

    // 0x14211dfb3: imul rdi, r8
    rdi = t66;

    // 0x14211dfd8: mov rax, rdx
    rax = v4601;

    // 0x14211dfde: lea rcx, [rdi + rdx]
    rcx = v4624;

    // 0x14211dfe2: and rcx, rbx
    rcx = t67;

    // 0x14211dfe9: shr rdi, 0x21
    rdi = t68;

    // 0x14211dff0: adc edi, edx
    rdi = t69;

    // 0x14211dff2: shl rdi, 0x21
    rdi = t70;

    // 0x14211dff6: or rdi, rcx
    rdi = t71;

    // 0x14211e003: mov rsi, rdi
    rsi = v4714;

    // 0x14211e006: mov r14, rdi
    r14 = v4714;

    // 0x14211e009: xor rsi, rdx
    rsi = t72;

    // 0x14211e00c: imul rsi, rdx
    rsi = t73;

    // 0x14211e010: mov rcx, rsi
    rcx = v4734;

    // 0x14211e013: shr rcx, 0x3c
    rcx = t74;

    // 0x14211e017: mov rax, rsi
    rax = v4734;

    // 0x14211e01a: shr rax, 0x20
    rax = t75;

    // 0x14211e01e: shr rax, cl
    rax = t76;

    // 0x14211e02b: mov r8, r14
    r8 = v4725;

    // 0x14211e02e: xor r8, rdi
    r8 = t77;

    // 0x14211e031: imul r8, rdi
    r8 = t78;

    // 0x14211e035: mov rcx, r8
    rcx = v4774;

    // 0x14211e038: shr rcx, 0x3c
    rcx = t79;

    // 0x14211e03c: mov rbx, r8
    rbx = v4774;

    // 0x14211e03f: shr rbx, 0x20
    rbx = t80;

    // 0x14211e043: shr rbx, cl
    rbx = t81;

    // 0x14211e046: xor rax, rsi
    rax = t82;

    // 0x14211e049: imul rax, rdx
    rax = t83;

    // 0x14211e04d: xor rbx, r8
    rbx = t84;

    // 0x14211e050: imul rbx, rdi
    rbx = t85;

    // 0x14211e054: xor rax, rbx
    rax = t86;

    // 0x14211e064: sete al
    rax = t87;

    // 0x14211e078: mov rsi, r14
    rsi = v4725;

    // 0x14211e07b: xor rsi, rdx
    rsi = t88;

    // 0x14211e07e: imul rsi, rdx
    rsi = t89;

    // 0x14211e082: mov rcx, rsi
    rcx = v4866;

    // 0x14211e085: shr rcx, 0x3c
    rcx = t90;

    // 0x14211e089: mov rdi, rsi
    rdi = v4866;

    // 0x14211e08c: shr rdi, 0x20
    rdi = t91;

    // 0x14211e090: shr rdi, cl
    rdi = t92;

    // 0x14211e093: xor rdi, rsi
    rdi = t93;

    // 0x14211e096: imul rdi, rdx
    rdi = t94;

    // 0x14211e09a: xor rdi, rbx
    rdi = t95;

    // 0x14211e0b1: sete dl
    rdx = t96;

    // 0x14211e0be: mov rdi, r14
    rdi = v4725;

    // 0x14211e0c1: xor rdi, rsi
    rdi = t97;

    // 0x14211e0c4: imul rdi, rsi
    rdi = t98;

    // 0x14211e0c8: mov rcx, rdi
    rcx = v4947;

    // 0x14211e0cb: shr rcx, 0x3c
    rcx = t99;

    // 0x14211e0cf: mov r8, rdi
    r8 = v4947;

    // 0x14211e0d2: shr r8, 0x20
    r8 = t100;

    // 0x14211e0d6: shr r8, cl
    r8 = t101;

    // 0x14211e0d9: xor r8, rdi
    r8 = t102;

    // 0x14211e0dc: imul r8, rsi
    r8 = t103;

    // 0x14211e0e0: and dl, al
    rdx = t104;

    // 0x14211e0e2: xor r8, rbx
    r8 = t105;

    // 0x14211e0f7: sete al
    rax = t106;

    // 0x14211e100: movzx ecx, dl
    rcx = t107;

    // 0x14211e109: and ecx, eax
    rcx = t108;

    // 0x14211e10b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2941;

    // 0x14211e10f: lea rax, [r9 + rdi]
    rax = t109;

    // 0x14211e113: imul rax, rcx
    rax = t110;

    // 0x14211e117: mov rsi, rcx
    rsi = v5034;

    // 0x14211e121: mov r14, qword ptr [rbp - 0x48]
    r14 = v2928;

    // 0x14211e125: sub rbx, r14
    rbx = t111;

    // 0x14211e128: add r9, rbx
    r9 = t112;

    // 0x14211e12b: sub r9, rax
    r9 = t113;

    // 0x14211e12e: add r11, r14
    r11 = t114;

    // 0x14211e131: add r11, rax
    r11 = t115;

    // 0x14211e134: mov r13, qword ptr [rbp - 0x10]
    r13 = v2849;

    // 0x14211e138: imul r9, r13
    r9 = v5071;

    // 0x14211e13c: add r11, r9
    r11 = t116;

    // 0x14211e159: lea rcx, [rax + rdi]
    rcx = t117;

    // 0x14211e15d: imul rcx, rsi
    rcx = t118;

    // 0x14211e161: mov rdi, rsi
    rdi = v5049;

    // 0x14211e168: add rax, rbx
    rax = t119;

    // 0x14211e16b: sub rax, rcx
    rax = t120;

    // 0x14211e16e: add r9, r14
    r9 = t121;

    // 0x14211e171: add r9, rcx
    r9 = t122;

    // 0x14211e174: imul rax, r13
    rax = v5155;

    // 0x14211e178: add r9, rax
    r9 = t123;

    // 0x14211e17b: mov rax, qword ptr [rbp - 0x60]
    rax = v3618;

    // 0x14211e17f: mov r15d, eax
    r15 = t124;

    // 0x14211e182: and r15d, 0x4988206e
    r15 = t125;

    // 0x14211e189: add r15, r15
    r15 = t126;

    // 0x14211e18c: mov eax, eax
    rax = t127;

    // 0x14211e18e: sub rax, r15
    rax = t128;

    // 0x14211e196: add rcx, rax
    rcx = t129;

    // 0x14211e199: mov rdx, rcx
    rdx = v5225;

    // 0x14211e1a6: and rdx, r8
    rdx = t130;

    // 0x14211e1a9: or rcx, 0xfffffff
    rcx = t131;

    // 0x14211e1b0: neg rcx
    rcx = t132;

    // 0x14211e1b3: lea rsi, [rax + rcx]
    rsi = t133;

    // 0x14211e1b7: add rsi, 0x5988206d
    rsi = t134;

    // 0x14211e1be: add rax, 0x5988206d
    rax = t135;

    // 0x14211e1c4: and rax, r8
    rax = t136;

    // 0x14211e1cc: seta cl
    rcx = t137;

    // 0x14211e1cf: and rsi, r8
    rsi = t138;

    // 0x14211e1d5: sbb ecx, 0
    rcx = t139;

    // 0x14211e1e6: shl rcx, 0x21
    rcx = t140;

    // 0x14211e1ea: or rcx, rsi
    rcx = t141;

    // 0x14211e207: mov r11, qword ptr [rbp - 0x18]
    r11 = v2941;

    // 0x14211e20b: lea rdx, [rax + r11]
    rdx = t142;

    // 0x14211e20f: imul rdx, rdi
    rdx = t143;

    // 0x14211e213: add rax, rbx
    rax = t144;

    // 0x14211e216: sub rax, rdx
    rax = t145;

    // 0x14211e219: add r10, r14
    r10 = t146;

    // 0x14211e21c: add r10, rdx
    r10 = t147;

    // 0x14211e21f: imul rax, r13
    rax = v5387;

    // 0x14211e223: add r10, rax
    r10 = t148;

    // 0x14211e226: mov rax, qword ptr [rbp - 0x60]
    rax = v3618;

    // 0x14211e22f: lea rsi, [rax + rdx]
    rsi = t149;

    // 0x14211e233: mov rdi, rsi
    rdi = v5427;

    // 0x14211e236: sub rsi, r15
    rsi = t150;

    // 0x14211e23c: mov r13, r12
    r13 = v4605;

    // 0x14211e247: mov r12, rax
    r12 = v5423;

    // 0x14211e24a: and r12, r8
    r12 = t151;

    // 0x14211e24d: and rdi, r8
    rdi = t152;

    // 0x14211e250: mov r14, qword ptr [rbp - 0x30]
    r14 = v3642;

    // 0x14211e254: mov edx, r14d
    rdx = t153;

    // 0x14211e257: and edx, 0x69517b26
    rdx = t154;

    // 0x14211e25d: and rsi, r8
    rsi = t155;

    // 0x14211e265: seta al
    rax = t156;

    // 0x14211e276: or eax, edx
    rax = t157;

    // 0x14211e280: mov r8, qword ptr [rbp - 0x28]
    r8 = v3622;

    // 0x14211e284: adc r8d, 0
    r8 = t158;

    // 0x14211e288: sub r8d, eax
    r8 = t159;

    // 0x14211e28b: add r8d, 0x74a8bd93
    r8 = t160;

    // 0x14211e292: shl r8, 0x21
    r8 = t161;

    // 0x14211e296: or r8, rsi
    r8 = t162;

    // 0x14211e2b3: lea rdx, [rcx + r11]
    rdx = t163;

    // 0x14211e2b7: imul rdx, qword ptr [rbp - 0x38]
    rdx = t164;

    // 0x14211e2bc: add rcx, rbx
    rcx = t165;

    // 0x14211e2bf: sub rcx, rdx
    rcx = t166;

    // 0x14211e2c2: add rax, qword ptr [rbp - 0x48]
    rax = t167;

    // 0x14211e2c6: add rax, rdx
    rax = t168;

    // 0x14211e2c9: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5618;

    // 0x14211e2ce: add rax, rcx
    rax = t169;

    // 0x14211e2d1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3618;

    // 0x14211e2d5: mov ecx, esi
    rcx = t170;

    // 0x14211e2d7: and ecx, 0x98503d3f
    rcx = t171;

    // 0x14211e2dd: add rcx, rcx
    rcx = t172;

    // 0x14211e2e5: add rdx, rsi
    rdx = t173;

    // 0x14211e2f2: add r9, rdx
    r9 = t174;

    // 0x14211e2f5: mov rsi, r9
    rsi = v5687;

    // 0x14211e2f8: sub r9, rcx
    r9 = t175;

    // 0x14211e2fe: shr r8, cl
    r8 = v5578;

    // 0x14211e30b: and rsi, rdi
    rsi = t176;

    // 0x14211e30e: mov ecx, r14d
    rcx = t177;

    // 0x14211e311: mov r13, r14
    r13 = v5474;

    // 0x14211e314: and ecx, 0x6bfe873c
    rcx = t178;

    // 0x14211e31a: and r9, rdi
    r9 = t179;

    // 0x14211e322: seta dil
    rdi = t180;

    // 0x14211e334: or edi, ecx
    rdi = t181;

    // 0x14211e339: mov r11, qword ptr [rbp - 0x28]
    r11 = v3622;

    // 0x14211e33d: mov ecx, r11d
    rcx = t182;

    // 0x14211e340: adc ecx, 0
    rcx = t183;

    // 0x14211e343: sub ecx, edi
    rcx = t184;

    // 0x14211e345: add ecx, 0x75ff439e
    rcx = t185;

    // 0x14211e34b: shl rcx, 0x21
    rcx = t186;

    // 0x14211e34f: or rcx, r9
    rcx = t187;

    // 0x14211e37b: mov r12, qword ptr [rbp - 0x18]
    r12 = v2941;

    // 0x14211e37f: lea rsi, [rcx + r12]
    rsi = t188;

    // 0x14211e383: mov r9, qword ptr [rbp - 0x38]
    r9 = v5049;

    // 0x14211e387: imul rsi, r9
    rsi = t189;

    // 0x14211e392: add rcx, rbx
    rcx = t190;

    // 0x14211e395: sub rcx, rsi
    rcx = t191;

    // 0x14211e398: mov r15, qword ptr [rbp - 0x48]
    r15 = v2928;

    // 0x14211e39c: add rax, r15
    rax = t192;

    // 0x14211e39f: add rax, rsi
    rax = t193;

    // 0x14211e3a2: mov r10, qword ptr [rbp - 0x10]
    r10 = v2849;

    // 0x14211e3a6: imul rcx, r10
    rcx = v5896;

    // 0x14211e3aa: add rax, rcx
    rax = t194;

    // 0x14211e3ad: mov r14, qword ptr [rbp - 0x60]
    r14 = v3618;

    // 0x14211e3b1: mov ecx, r14d
    rcx = t195;

    // 0x14211e3b4: and ecx, 0xe9cf2c64
    rcx = t196;

    // 0x14211e3ba: add rcx, rcx
    rcx = t197;

    // 0x14211e3bd: mov rsi, rdx
    rsi = v5677;

    // 0x14211e3c0: sub rdx, rcx
    rdx = t198;

    // 0x14211e3cd: and rsi, r8
    rsi = t199;

    // 0x14211e3d0: mov ecx, r13d
    rcx = t200;

    // 0x14211e3d3: and ecx, 0x2e0361ac
    rcx = t201;

    // 0x14211e3d9: mov rdi, rsi
    rdi = v5969;

    // 0x14211e3dc: shr rdi, 2
    rdi = t202;

    // 0x14211e3e0: and rdx, r8
    rdx = t203;

    // 0x14211e3e9: seta r8b
    r8 = t204;

    // 0x14211e3ed: or r8d, ecx
    r8 = t205;

    // 0x14211e3f6: mov ecx, r11d
    rcx = t206;

    // 0x14211e3f9: adc ecx, 0
    rcx = t207;

    // 0x14211e3fc: sub ecx, r8d
    rcx = t208;

    // 0x14211e3ff: add ecx, 0x1701b0d6
    rcx = t209;

    // 0x14211e405: shl rcx, 0x21
    rcx = t210;

    // 0x14211e409: or rcx, rdx
    rcx = t211;

    // 0x14211e424: mov r8, qword ptr [rbp - 0x20]
    r8 = v2794;

    // 0x14211e438: lea rdx, [rax + r12]
    rdx = t212;

    // 0x14211e43c: imul rdx, r9
    rdx = t213;

    // 0x14211e450: sub rsi, rdx
    rsi = t214;

    // 0x14211e45d: add rdi, rsi
    rdi = t215;

    // 0x14211e460: imul rdi, r10
    rdi = v6147;

    // 0x14211e464: mov r11, r10
    r11 = v5922;

    // 0x14211e467: add rax, rbx
    rax = t216;

    // 0x14211e46a: sub rax, rdi
    rax = t217;

    // 0x14211e46d: sub rax, rdx
    rax = t218;

    // 0x14211e470: add rcx, r15
    rcx = t219;

    // 0x14211e473: mov r10, r15
    r10 = v5904;

    // 0x14211e476: add rcx, rdx
    rcx = t220;

    // 0x14211e479: add rcx, rdi
    rcx = t221;

    // 0x14211e47c: mov r15, qword ptr [rbp - 0x40]
    r15 = v2915;

    // 0x14211e484: add rcx, rax
    rcx = v6203;

    // 0x14211e491: mov rdx, r8
    rdx = v6095;

    // 0x14211e497: sub rax, r14
    rax = t222;

    // 0x14211e49a: mov r13, r14
    r13 = v5936;

    // 0x14211e4a7: add r8, rax
    r8 = t223;

    // 0x14211e4b7: mov r14, rdx
    r14 = v6227;

    // 0x14211e4c7: lea rsi, [rdx + r12]
    rsi = t224;

    // 0x14211e4cb: imul rsi, r9
    rsi = t225;

    // 0x14211e4cf: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4497;

    // 0x14211e4d9: sub rbx, rsi
    rbx = t226;

    // 0x14211e4f6: sub rbx, r10
    rbx = t227;

    // 0x14211e4f9: add r9, rbx
    r9 = t228;

    // 0x14211e4fc: add rdx, qword ptr [rbp - 0x88]
    rdx = t229;

    // 0x14211e503: imul r9, r11
    r9 = v6328;

    // 0x14211e507: sub rdx, r9
    rdx = t230;

    // 0x14211e50a: sub rdx, rsi
    rdx = t231;

    // 0x14211e50d: add rax, r10
    rax = t232;

    // 0x14211e510: add rax, rsi
    rax = t233;

    // 0x14211e513: add rax, r9
    rax = t234;

    // 0x14211e51a: add rax, rdx
    rax = v6380;

    // 0x14211e51d: mov edx, r13d
    rdx = t235;

    // 0x14211e520: and edx, 0x4f2e9f57
    rdx = t236;

    // 0x14211e526: add rdx, rdx
    rdx = t237;

    // 0x14211e52e: lea rdi, [rsi + r13]
    rdi = t238;

    // 0x14211e53c: and rdi, r9
    rdi = t239;

    // 0x14211e53f: neg rdx
    rdx = t240;

    // 0x14211e542: add rdx, r13
    rdx = t241;

    // 0x14211e545: add rdx, 0x4f2e9f57
    rdx = t242;

    // 0x14211e54c: and rdx, r9
    rdx = t243;

    // 0x14211e54f: imul r8, r11
    r8 = v6248;

    // 0x14211e553: add r8, r13
    r8 = t244;

    // 0x14211e556: mov r9, qword ptr [rbp - 0x30]
    r9 = v3642;

    // 0x14211e55a: and r9d, 0x2afe494a
    r9 = t245;

    // 0x14211e566: seta bl
    rbx = t246;

    // 0x14211e569: or ebx, r9d
    rbx = t247;

    // 0x14211e56f: mov r15, qword ptr [rbp - 0x28]
    r15 = v3622;

    // 0x14211e573: adc r15d, 0
    r15 = t248;

    // 0x14211e585: sub r15d, ebx
    r15 = t249;

    // 0x14211e588: add r15d, 0x157f24a5
    r15 = t250;

    // 0x14211e58f: shl r15, 0x21
    r15 = t251;

    // 0x14211e593: or r15, rdx
    r15 = t252;

    // 0x14211e5a7: sub rcx, r15
    rcx = t253;

    // 0x14211e5b8: add rbx, rcx
    rbx = t254;

    // 0x14211e5c8: mov r9, r12
    r9 = v5867;

    // 0x14211e5cb: mov rdx, r12
    rdx = v5867;

    // 0x14211e5ce: sub rdx, rcx
    rdx = t255;

    // 0x14211e5db: add rsi, rdx
    rsi = t256;

    // 0x14211e5de: mov rdx, r10
    rdx = v6193;

    // 0x14211e5e8: sub rdx, rdi
    rdx = t257;

    // 0x14211e5eb: add rcx, rdx
    rcx = t258;

    // 0x14211e5f8: add rdi, rcx
    rdi = t259;

    // 0x14211e5fb: mov r8, qword ptr [rbp - 0x50]
    r8 = v3371;

    // 0x14211e5ff: imul rsi, r8
    rsi = v6643;

    // 0x14211e603: add rdi, rsi
    rdi = t260;

    // 0x14211e606: mov r12, rdi
    r12 = v6687;

    // 0x14211e616: mov rdi, r9
    rdi = v6629;

    // 0x14211e619: sub rdi, rcx
    rdi = t261;

    // 0x14211e626: add rsi, rdi
    rsi = t262;

    // 0x14211e629: imul rsi, r8
    rsi = v6718;

    // 0x14211e62d: add rcx, rdx
    rcx = t263;

    // 0x14211e63a: add r11, rcx
    r11 = t264;

    // 0x14211e647: mov r8, qword ptr [rbp - 0x90]
    r8 = v4725;

    // 0x14211e64e: xor r8, rdx
    r8 = t265;

    // 0x14211e651: imul r8, rdx
    r8 = t266;

    // 0x14211e655: mov rcx, r8
    rcx = v6759;

    // 0x14211e658: shr rcx, 0x3c
    rcx = t267;

    // 0x14211e65c: mov rdi, r8
    rdi = v6759;

    // 0x14211e65f: shr rdi, 0x20
    rdi = t268;

    // 0x14211e663: shr rdi, cl
    rdi = t269;

    // 0x14211e666: add r11, rsi
    r11 = t270;

    // 0x14211e669: xor rdi, r8
    rdi = t271;

    // 0x14211e66c: imul rdi, rdx
    rdi = t272;

    // 0x14211e670: xor rdi, qword ptr [rbp - 0xb0]
    rdi = t273;

    // 0x14211e677: mov r14, rdi
    r14 = v6807;

    // 0x14211e68b: mov rdi, r13
    rdi = v6244;

    // 0x14211e68e: xor rdi, rdx
    rdi = t274;

    // 0x14211e691: imul rdi, rdx
    rdi = t275;

    // 0x14211e695: mov rcx, rdi
    rcx = v6838;

    // 0x14211e698: shr rcx, 0x3c
    rcx = t276;

    // 0x14211e69c: mov rsi, rdi
    rsi = v6838;

    // 0x14211e69f: shr rsi, 0x20
    rsi = t277;

    // 0x14211e6a3: shr rsi, cl
    rsi = t278;

    // 0x14211e6b0: mov r9, r13
    r9 = v6244;

    // 0x14211e6b3: xor r9, r8
    r9 = t279;

    // 0x14211e6b6: imul r9, r8
    r9 = t280;

    // 0x14211e6ba: mov rcx, r9
    rcx = v6878;

    // 0x14211e6bd: shr rcx, 0x3c
    rcx = t281;

    // 0x14211e6c1: mov r10, r9
    r10 = v6878;

    // 0x14211e6c4: shr r10, 0x20
    r10 = t282;

    // 0x14211e6c8: shr r10, cl
    r10 = t283;

    // 0x14211e6cb: xor rsi, rdi
    rsi = t284;

    // 0x14211e6ce: imul rsi, rdx
    rsi = t285;

    // 0x14211e6d2: xor r10, r9
    r10 = t286;

    // 0x14211e6d5: imul r10, r8
    r10 = t287;

    // 0x14211e6d9: xor r10, rsi
    r10 = t288;

    // 0x14211e6e6: xor rcx, r10
    rcx = t289;

    // 0x14211e6e9: mov r10, rcx
    r10 = v6938;

    // 0x14211e6fd: mov rdi, r13
    rdi = v6244;

    // 0x14211e700: xor rdi, rdx
    rdi = t290;

    // 0x14211e703: imul rdi, rdx
    rdi = t291;

    // 0x14211e707: mov rcx, rdi
    rcx = v6969;

    // 0x14211e70a: shr rcx, 0x3c
    rcx = t292;

    // 0x14211e70e: mov r8, rdi
    r8 = v6969;

    // 0x14211e711: shr r8, 0x20
    r8 = t293;

    // 0x14211e715: shr r8, cl
    r8 = t294;

    // 0x14211e718: xor r8, rdi
    r8 = t295;

    // 0x14211e71b: imul r8, rdx
    r8 = t296;

    // 0x14211e71f: xor r8, rsi
    r8 = t297;

    // 0x14211e72c: xor rcx, r8
    rcx = t298;

    // 0x14211e72f: mov rdi, rcx
    rdi = v7018;

    // 0x14211e739: imul rbx, qword ptr [rbp - 0x10]
    rbx = v6612;

    // 0x14211e73e: add rbx, r15
    rbx = t299;

    // 0x14211e741: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2915;

    // 0x14211e75e: add r9, r14
    r9 = t300;

    // 0x14211e761: mov r15, qword ptr [rbp - 0x38]
    r15 = v5049;

    // 0x14211e765: imul r9, r15
    r9 = t301;

    // 0x14211e76b: mov rcx, rdi
    rcx = v7025;

    // 0x14211e76e: or rcx, r10
    rcx = t302;

    // 0x14211e771: sete dl
    rdx = t303;

    // 0x14211e77e: mov r8, r13
    r8 = v6244;

    // 0x14211e781: xor r8, rdi
    r8 = t304;

    // 0x14211e784: imul r8, rdi
    r8 = t305;

    // 0x14211e788: mov rcx, r8
    rcx = v7116;

    // 0x14211e78b: shr rcx, 0x3c
    rcx = t306;

    // 0x14211e78f: mov r10, r8
    r10 = v7116;

    // 0x14211e792: shr r10, 0x20
    r10 = t307;

    // 0x14211e796: shr r10, cl
    r10 = t308;

    // 0x14211e7a7: xor r10, r8
    r10 = t309;

    // 0x14211e7aa: imul r10, rdi
    r10 = t310;

    // 0x14211e7ae: xor r10, rsi
    r10 = t311;

    // 0x14211e7bd: xor rcx, r10
    rcx = t312;

    // 0x14211e7c7: sete al
    rax = t313;

    // 0x14211e7ca: mov r8, rax
    r8 = v7203;

    // 0x14211e7d7: mov rdi, r13
    rdi = v6244;

    // 0x14211e7da: xor rdi, rax
    rdi = t314;

    // 0x14211e7dd: imul rdi, rax
    rdi = t315;

    // 0x14211e7e1: mov rcx, rdi
    rcx = v7218;

    // 0x14211e7e4: shr rcx, 0x3c
    rcx = t316;

    // 0x14211e7e8: mov r10, rdi
    r10 = v7218;

    // 0x14211e7eb: shr r10, 0x20
    r10 = t317;

    // 0x14211e7ef: shr r10, cl
    r10 = t318;

    // 0x14211e7f2: and r8d, edx
    r8 = t319;

    // 0x14211e7f5: xor r10, rdi
    r10 = t320;

    // 0x14211e7f8: imul r10, rax
    r10 = t321;

    // 0x14211e7fc: xor r10, rsi
    r10 = t322;

    // 0x14211e806: mov rax, r10
    rax = v7266;

    // 0x14211e809: sub rax, r9
    rax = t323;

    // 0x14211e816: add rsi, rax
    rsi = t324;

    // 0x14211e823: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2991;

    // 0x14211e827: xor rdx, rax
    rdx = v7304;

    // 0x14211e82e: mov rcx, rdx
    rcx = v7315;

    // 0x14211e835: mov rdi, rdx
    rdi = v7315;

    // 0x14211e83f: imul rsi, r8
    rsi = t325;

    // 0x14211e843: mov r12, r8
    r12 = v7248;

    // 0x14211e84a: add rsi, r9
    rsi = t326;

    // 0x14211e86c: sub rax, rsi
    rax = t327;

    // 0x14211e86f: imul rax, qword ptr [rbp - 0xc0]
    rax = v7400;

    // 0x14211e877: mov rdx, rdi
    rdx = v7380;

    // 0x14211e87a: sub rdx, rsi
    rdx = t328;

    // 0x14211e87d: sub rdx, rax
    rdx = t329;

    // 0x14211e88a: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3057;

    // 0x14211e891: xor r8, rdi
    r8 = v7430;

    // 0x14211e898: mov rcx, r8
    rcx = v7441;

    // 0x14211e89f: mov rbx, r8
    rbx = v7441;

    // 0x14211e8b3: add r10, rdx
    r10 = t330;

    // 0x14211e8bb: lea rdx, [rax + r10]
    rdx = v7408;

    // 0x14211e8c9: sub r9, rdx
    r9 = t331;

    // 0x14211e8cc: sub r9, rsi
    r9 = t332;

    // 0x14211e8ec: mov rdi, rbx
    rdi = v7515;

    // 0x14211e8ef: sub rdi, rsi
    rdi = t333;

    // 0x14211e8f2: sub rdi, rax
    rdi = t334;

    // 0x14211e8f5: sub rdi, r10
    rdi = v7547;

    // 0x14211e8f8: sub rdi, r9
    rdi = v7555;

    // 0x14211e905: mov rbx, r13
    rbx = v6244;

    // 0x14211e908: xor rbx, r8
    rbx = t335;

    // 0x14211e90b: imul rbx, r8
    rbx = t336;

    // 0x14211e90f: mov rcx, rbx
    rcx = v7582;

    // 0x14211e912: shr rcx, 0x3c
    rcx = t337;

    // 0x14211e916: mov r14, rbx
    r14 = v7582;

    // 0x14211e919: shr r14, 0x20
    r14 = t338;

    // 0x14211e91d: shr r14, cl
    r14 = t339;

    // 0x14211e92a: add rcx, rdi
    rcx = t340;

    // 0x14211e92d: xor r14, rbx
    r14 = t341;

    // 0x14211e930: imul r14, r8
    r14 = t342;

    // 0x14211e934: xor r14, qword ptr [rbp - 0x98]
    r14 = t343;

    // 0x14211e93b: sub r14, rsi
    r14 = t344;

    // 0x14211e93e: sub r14, rax
    r14 = t345;

    // 0x14211e941: sub r14, r10
    r14 = v7647;

    // 0x14211e949: sub r14, r9
    r14 = v7655;

    // 0x14211e94c: sub r14, rcx
    r14 = v7667;

    // 0x14211e959: add rax, r14
    rax = t346;

    // 0x14211e95c: add rsi, qword ptr [rbp - 0x110]
    rsi = t347;

    // 0x14211e963: add rsi, rdx
    rsi = t348;

    // 0x14211e966: add rsi, r9
    rsi = v7701;

    // 0x14211e969: add rsi, rcx
    rsi = v7709;

    // 0x14211e976: add rcx, rsi
    rcx = t349;

    // 0x14211e97e: add rcx, rax
    rcx = v7727;

    // 0x14211e992: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4458;

    // 0x14211e999: imul rax, rcx
    rax = t350;

    // 0x14211e99d: mov r9, r15
    r9 = v7081;

    // 0x14211e9a0: or r9, r12
    r9 = t351;

    // 0x14211e9a7: imul r9, rcx
    r9 = t352;

    // 0x14211e9b5: mov r10, r9
    r10 = v7793;

    // 0x14211e9b8: imul r10, rdx
    r10 = t353;

    // 0x14211e9bc: add r10, rax
    r10 = t354;

    // 0x14211e9c3: imul r15, rcx
    r15 = t355;

    // 0x14211e9c7: mov r12, r13
    r12 = v6244;

    // 0x14211e9ca: mov eax, r12d
    rax = t356;

    // 0x14211e9cd: and eax, 0x378d5e4
    rax = t357;

    // 0x14211e9d2: add eax, eax
    rax = t358;

    // 0x14211e9d9: lea ebx, [rcx + r13]
    rbx = t359;

    // 0x14211e9e3: and ebx, r13d
    rbx = t360;

    // 0x14211e9e6: neg eax
    rax = t361;

    // 0x14211e9e8: lea r8d, [r12 + rax]
    r8 = t362;

    // 0x14211e9ec: add r8d, 0x778d5e4
    r8 = t363;

    // 0x14211e9f3: and r8d, r13d
    r8 = t364;

    // 0x14211e9f6: mov rdi, r12
    rdi = v7819;

    // 0x14211e9f9: shr rdi, 0x1b
    rdi = t365;

    // 0x14211e9fd: mov rdx, r12
    rdx = v7819;

    // 0x14211ea00: shr rdx, 0x1a
    rdx = t366;

    // 0x14211ea04: and edx, 0x5014a9b
    rdx = t367;

    // 0x14211ea0e: setb al
    rax = t368;

    // 0x14211ea1e: mov rsi, qword ptr [rbp - 0x130]
    rsi = v7052;

    // 0x14211ea25: mov esi, dword ptr [rsi + rcx]
    rsi = t369;

    // 0x14211ea2f: seta r14b
    r14 = t370;

    // 0x14211ea37: add edi, eax
    rdi = t371;

    // 0x14211ea3e: lea r11d, [rdi + rbx]
    r11 = t372;

    // 0x14211ea42: mov esi, r11d
    rsi = t372;

    // 0x14211ea45: and esi, r13d
    rsi = t373;

    // 0x14211ea48: sub r11d, edx
    r11 = t374;

    // 0x14211ea4b: sub r11d, r14d
    r11 = t375;

    // 0x14211ea4e: and r13d, r11d
    r13 = t376;

    // 0x14211ea51: shl r11, 0x1b
    r11 = t377;

    // 0x14211ea55: or r8, r11
    r8 = t378;

    // 0x14211ea58: mov r11, r12
    r11 = v7819;

    // 0x14211ea5b: shr r11, 0x36
    r11 = t379;

    // 0x14211ea5f: shr r12, 0x35
    r12 = t380;

    // 0x14211ea63: and r12d, 0x37a
    r12 = t381;

    // 0x14211ea72: sete cl
    rcx = t382;

    // 0x14211ea75: and ecx, eax
    rcx = t383;

    // 0x14211ea7b: setb al
    rax = t384;

    // 0x14211ea7e: or eax, ecx
    rax = t385;

    // 0x14211ea85: seta cl
    rcx = t386;

    // 0x14211ea88: add edx, r14d
    rdx = t387;

    // 0x14211ea8b: neg edx
    rdx = t388;

    // 0x14211ea95: sete sil
    rsi = t389;

    // 0x14211ea99: and esi, r14d
    rsi = t390;

    // 0x14211ea9c: or esi, ecx
    rsi = t391;

    // 0x14211ea9e: or esi, r12d
    rsi = t392;

    // 0x14211eaa1: add eax, r11d
    rax = t393;

    // 0x14211eaa4: sub eax, esi
    rax = t394;

    // 0x14211eab0: and rcx, r8
    rcx = t395;

    // 0x14211eab3: add rcx, r15
    rcx = t396;

    // 0x14211eab6: add eax, 0x1bd
    rax = t397;

    // 0x14211eabb: shl rax, 0x36
    rax = t398;

    // 0x14211eabf: add rcx, rax
    rcx = t399;

    // 0x14211eacc: imul r9, rax
    r9 = t400;

    // 0x14211ead0: mov rax, qword ptr [rbp - 0xf0]
    rax = v4458;

    // 0x14211eae1: imul rax, rdx
    rax = t401;

    // 0x14211eae5: add rcx, r9
    rcx = t402;

    // 0x14211eae8: add rax, r9
    rax = t403;

    // 0x14211eaeb: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3666;

    // 0x14211eaf2: imul rcx, r11
    rcx = v8255;

    // 0x14211eaf6: add r10, rcx
    r10 = t404;

    // 0x14211eaf9: sub rax, rcx
    rax = t405;

    // 0x14211eb04: add rax, r10
    rax = v8277;

    // 0x14211eb07: mov r10, rax
    r10 = v8297;

    // 0x14211eb14: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3057;

    // 0x14211eb1b: mov rsi, r8
    rsi = v8309;

    // 0x14211eb1e: xor rsi, rax
    rsi = v8307;

    // 0x14211eb25: mov rcx, rsi
    rcx = v8320;

    // 0x14211eb2c: mov rdx, rsi
    rdx = v8320;

    // 0x14211eb43: xor r8, rsi
    r8 = v8356;

    // 0x14211eb4a: mov rcx, r8
    rcx = v8365;

    // 0x14211eb51: mov rdi, r8
    rdi = v8365;

    // 0x14211eb80: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4601;

    // 0x14211eb8f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4471;

    // 0x14211eba4: sub rax, rdx
    rax = v8451;

    // 0x14211ebb9: add rcx, rdx
    rcx = v8447;

    // 0x14211ebbc: add rsi, rcx
    rsi = v8437;

    // 0x14211ebc2: mov r9, qword ptr [rbp - 0x68]
    r9 = v4129;

    // 0x14211ebca: add rcx, rsi
    rcx = v8489;

    // 0x14211ebd7: mov r12, qword ptr [rbp - 0x20]
    r12 = v2794;

    // 0x14211ebde: mov rax, qword ptr [rbp - 0x140]
    rax = v4484;

    // 0x14211ebe5: sub rax, rdx
    rax = t406;

    // 0x14211ebf2: add rsi, rax
    rsi = t407;

    // 0x14211ebf5: mov rdi, qword ptr [rbp - 0x138]
    rdi = v7185;

    // 0x14211ebfc: or rdi, qword ptr [rbp - 0x88]
    rdi = t408;

    // 0x14211ec05: or rdi, qword ptr [rbp - 0x90]
    rdi = t409;

    // 0x14211ec0c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2673;

    // 0x14211ec13: mov r8, qword ptr [rbp - 0x30]
    r8 = v7739;

    // 0x14211ec1e: mov r8, qword ptr [rbp - 0x160]
    r8 = v4300;

    // 0x14211ec2d: setne al
    rax = t410;

    // 0x14211ec30: mov r15, qword ptr [rbp - 0x38]
    r15 = v5049;

    // 0x14211ec34: mov ecx, r15d
    rcx = t108;

    // 0x14211ec37: and ecx, eax
    rcx = t411;

    // 0x14211ec39: or rcx, qword ptr [rbp - 0x118]
    rcx = t412;

    // 0x14211ec40: imul rcx, rsi
    rcx = t413;

    // 0x14211ec51: add r8, rcx
    r8 = t414;

    // 0x14211ec61: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4536;

    // 0x14211ec75: mov r10, qword ptr [rbp - 0x158]
    r10 = v4523;

    // 0x14211ec93: mov cl, byte ptr [rbp - 2]
    rcx = t415;

    // 0x14211ec96: and cl, byte ptr [rbp - 1]
    rcx = t416;

    // 0x14211ec99: and cl, byte ptr [rbp - 3]
    rcx = t417;

    // 0x14211ec9c: mov ebx, ecx
    rbx = t418;

    // 0x14211ec9e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2849;

    // 0x14211eca2: mov r8, qword ptr [rbp - 0x40]
    r8 = v2915;

    // 0x14211ecaf: movzx ebx, bl
    rbx = t419;

    // 0x14211ecc6: mov r8, qword ptr [rbp - 0x70]
    r8 = v3774;

    // 0x14211ecd1: and al, byte ptr [rbp - 0xdc]
    rax = t420;

    // 0x14211ecd7: movzx ecx, al
    rcx = t421;

    // 0x14211ecda: and ecx, dword ptr [rbp - 0xe0]
    rcx = t422;

    // 0x14211ece0: or ecx, ebx
    rcx = t423;

    // 0x14211ece2: mov rax, rcx
    rax = v8837;

    // 0x14211ece5: mul rdx
    rax = t424;
    rdx = t425;

    // 0x14211ecec: add rdx, r10
    rdx = v8847;

    // 0x14211ecef: add rax, rsi
    rax = t426;

    // 0x14211ecf2: adc rdx, rdi
    rdx = t427;

    // 0x14211ecff: add rdi, rax
    rdi = t428;

    // 0x14211ed0c: adc rax, rdx
    rax = t429;

    // 0x14211ed20: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2928;

    // 0x14211ed24: add rax, rcx
    rax = t430;

    // 0x14211ed27: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4575;

    // 0x14211ed2e: sub rdx, rcx
    rdx = t431;

    // 0x14211ed3e: add rax, rcx
    rax = t432;

    // 0x14211ed41: sub rdx, rcx
    rdx = t433;

    // 0x14211ed4e: add rcx, rdx
    rcx = t434;

    // 0x14211ed5c: or rsi, qword ptr [rbp - 0x198]
    rsi = v2813;

    // 0x14211ed63: or rsi, r8
    rsi = v8799;

    // 0x14211ed66: or rsi, r9
    rsi = v8505;

    // 0x14211ed69: or rsi, qword ptr [rbp - 0x128]
    rsi = v4162;

    // 0x14211ed7d: add rsi, rax
    rsi = v8941;

    // 0x14211ed80: shr eax, cl
    rax = t435;

    // 0x14211edc0: imul r12d, eax
    r12 = t436;

    // 0x14211edc4: and r12d, ecx
    r12 = t437;

    // 0x14211edc7: or r12, rdx
    r12 = t438;

    // 0x14211edd7: mov r8, qword ptr [rbp - 0x100]
    r8 = v4588;

    // 0x14211edde: imul rcx, r8
    rcx = t439;

    // 0x14211ede2: add r12, rcx
    r12 = t440;

    // 0x14211edf3: mov r14, qword ptr [rbp - 0x170]
    r14 = v4549;

    // 0x14211edfa: imul r9, r14
    r9 = t441;

    // 0x14211ee17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6567;

    // 0x14211ee1b: mov rdx, rdi
    rdx = v9168;

    // 0x14211ee1e: imul rdx, rcx
    rdx = t442;

    // 0x14211ee22: add rbx, rdx
    rbx = v9172;

    // 0x14211ee25: imul rbx, r15
    rbx = t443;

    // 0x14211ee2c: imul rcx, rdi
    rcx = t444;

    // 0x14211ee30: sub rcx, rbx
    rcx = t445;

    // 0x14211ee33: mov r13, qword ptr [rbp - 0x50]
    r13 = v7248;

    // 0x14211ee37: imul rcx, r13
    rcx = t446;

    // 0x14211ee3b: sub rdx, rbx
    rdx = t447;

    // 0x14211ee3e: lea rdi, [rdx + rax]
    rdi = t448;

    // 0x14211ee42: sub rdi, rcx
    rdi = t449;

    // 0x14211ee45: mov r10, r11
    r10 = v8271;

    // 0x14211ee48: imul rdi, r11
    rdi = v9223;

    // 0x14211ee4c: mov rax, qword ptr [rbp - 0x18]
    rax = v7775;

    // 0x14211ee50: imul rax, r8
    rax = t450;

    // 0x14211ee62: imul rax, r8
    rax = t451;

    // 0x14211ee6a: add r12, rax
    r12 = t452;

    // 0x14211ee6d: imul r12, r11
    r12 = v9271;

    // 0x14211ee7f: mov r8, r15
    r8 = v8625;

    // 0x14211ee82: imul r11, r15
    r11 = t453;

    // 0x14211ee90: add rax, r11
    rax = t454;

    // 0x14211ee93: imul rax, r13
    rax = t455;

    // 0x14211ee9b: sub r11, rax
    r11 = t456;

    // 0x14211eea8: add rax, r11
    rax = t457;

    // 0x14211eeab: imul rax, r10
    rax = v9337;

    // 0x14211eeb3: mov rax, r14
    rax = v9154;

    // 0x14211eeb6: imul r10, r14
    r10 = v9154;

    // 0x14211eec4: mov r14, r10
    r14 = v9362;

    // 0x14211eec7: imul r14, r13
    r14 = t458;

    // 0x14211eecb: add r14, r9
    r14 = t459;

    // 0x14211eed8: imul r10, r9
    r10 = t460;

    // 0x14211eee6: imul r9, rax
    r9 = t461;

    // 0x14211eeea: imul rax, r13
    rax = t462;

    // 0x14211eeee: add r9, r10
    r9 = t463;

    // 0x14211eef1: add rax, r10
    rax = t464;

    // 0x14211eef4: mov r12, qword ptr [rbp - 0x70]
    r12 = v3774;

    // 0x14211eefc: add r14, r9
    r14 = v9374;

    // 0x14211eeff: sub rax, r9
    rax = v9406;

    // 0x14211ef0a: add rax, r14
    rax = v9420;

    // 0x14211ef0d: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2673;

    // 0x14211ef25: imul r9, qword ptr [rbp - 0x28]
    r9 = t465;

    // 0x14211ef2a: add r9, rbx
    r9 = t466;

    // 0x14211ef37: mov rax, qword ptr [rbp - 0x98]
    rax = v7948;

    // 0x14211ef3e: imul rax, r14
    rax = t467;

    // 0x14211ef42: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2991;

    // 0x14211ef46: lea r10, [rdx + rbx]
    r10 = v9213;

    // 0x14211ef4e: add rax, rdx
    rax = t468;

    // 0x14211ef51: add rbx, rdx
    rbx = v9213;

    // 0x14211ef54: add r9, rcx
    r9 = t469;

    // 0x14211ef57: sub r10, rcx
    r10 = t470;

    // 0x14211ef5a: sub rax, rcx
    rax = t471;

    // 0x14211ef5d: sub rbx, rcx
    rbx = t472;

    // 0x14211ef60: add r9, rdi
    r9 = t473;

    // 0x14211ef63: sub r10, rdi
    r10 = t474;

    // 0x14211ef66: sub rax, rdi
    rax = t475;

    // 0x14211ef69: sub rbx, rdi
    rbx = t476;

    // 0x14211ef6c: mov rcx, r10
    rcx = v9547;

    // 0x14211ef73: sub rax, rcx
    rax = v9555;

    // 0x14211ef76: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4147;

    // 0x14211ef81: sub rbx, rcx
    rbx = v9563;

    // 0x14211ef84: add rcx, rax
    rcx = v9587;

    // 0x14211ef87: sub rbx, rax
    rbx = v9591;

    // 0x14211ef8a: add r9, rcx
    r9 = v9539;

    // 0x14211ef8d: sub r10, rcx
    r10 = v9547;

    // 0x14211ef95: add r9, rbx
    r9 = v9615;

    // 0x14211ef98: sub r10, rbx
    r10 = v9623;

    // 0x14211efa0: add r10, r9
    r10 = v9635;

    // 0x14211efaa: mov r12, r15
    r12 = v9448;

    // 0x14211efb7: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4396;

    // 0x14211efbe: imul r10, rcx
    r10 = t477;

    // 0x14211efcf: imul rax, rcx
    rax = t478;

    // 0x14211efd3: mov rcx, rax
    rcx = v9693;

    // 0x14211efe0: mov r14, qword ptr [rbp - 0x110]
    r14 = v4445;

    // 0x14211efea: add rdx, qword ptr [rbp - 0xb0]
    rdx = t479;

    // 0x14211effb: mov rbx, r8
    rbx = v9296;

    // 0x14211effe: imul r15, r8
    r15 = t480;

    // 0x14211f00c: imul r9, r8
    r9 = t481;

    // 0x14211f010: imul rdx, r8
    rdx = t482;

    // 0x14211f01e: imul r8, rbx
    r8 = t483;

    // 0x14211f022: mov rax, qword ptr [rbp - 0x188]
    rax = v4426;

    // 0x14211f029: imul rbx, rax
    rbx = t484;

    // 0x14211f02d: add r10, rbx
    r10 = t485;

    // 0x14211f030: sub rcx, rbx
    rcx = t486;

    // 0x14211f033: sub rax, rbx
    rax = t487;

    // 0x14211f036: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7248;

    // 0x14211f03a: imul rcx, rdi
    rcx = t488;

    // 0x14211f03e: add r10, rcx
    r10 = t489;

    // 0x14211f041: sub rax, rcx
    rax = t490;

    // 0x14211f044: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4220;

    // 0x14211f04b: imul rax, rbx
    rax = v9787;

    // 0x14211f04f: add rax, r10
    rax = t491;

    // 0x14211f05a: mov rax, qword ptr [rbp - 0x190]
    rax = v4562;

    // 0x14211f061: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4601;

    // 0x14211f068: sub rax, rcx
    rax = v9820;

    // 0x14211f06b: imul rax, rbx
    rax = v9824;

    // 0x14211f06f: add rax, rcx
    rax = v9832;

    // 0x14211f082: mov rcx, r12
    rcx = v9674;

    // 0x14211f093: mov r10, qword ptr [rbp - 0x100]
    r10 = v4588;

    // 0x14211f09a: imul rsi, r10
    rsi = t492;

    // 0x14211f0a8: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9239;

    // 0x14211f0ac: imul rbx, rax
    rbx = t493;

    // 0x14211f0b0: add rbx, rsi
    rbx = t494;

    // 0x14211f0b3: imul r10, rax
    r10 = t495;

    // 0x14211f0b7: add r10, qword ptr [rbp - 0x18]
    r10 = t496;

    // 0x14211f0bb: mov rax, qword ptr [rbp - 0x20]
    rax = v9279;

    // 0x14211f0bf: add rbx, rax
    rbx = t497;

    // 0x14211f0c2: sub r10, rax
    r10 = t498;

    // 0x14211f0cd: add r10, rbx
    r10 = v9908;

    // 0x14211f0e2: add rsi, qword ptr [rbp - 0xa0]
    rsi = t499;

    // 0x14211f0e9: lea r10, [r9 + r14]
    r10 = t500;

    // 0x14211f0ed: mov rax, r14
    rax = v9701;

    // 0x14211f0f0: add rsi, r10
    rsi = t501;

    // 0x14211f0f3: imul rsi, rdi
    rsi = t502;

    // 0x14211f0f7: sub r9, rsi
    r9 = t503;

    // 0x14211f104: add rbx, r9
    rbx = t504;

    // 0x14211f107: mov r12, qword ptr [rbp - 0x70]
    r12 = v3774;

    // 0x14211f10f: sub r10, rsi
    r10 = t505;

    // 0x14211f112: mov r9, r10
    r9 = v9997;

    // 0x14211f115: sub r9, rbx
    r9 = v10005;

    // 0x14211f122: add r14, r9
    r14 = t506;

    // 0x14211f129: add r10, qword ptr [rbp - 0xb8]
    r10 = t507;

    // 0x14211f130: sub r10, rbx
    r10 = v10029;

    // 0x14211f133: sub r10, r14
    r10 = v10037;

    // 0x14211f140: add r9, r10
    r9 = t508;

    // 0x14211f148: add rsi, r15
    rsi = t509;

    // 0x14211f14b: add rsi, rbx
    rsi = v10067;

    // 0x14211f14e: add rsi, r14
    rsi = v10075;

    // 0x14211f15b: add rdi, rsi
    rdi = t510;

    // 0x14211f15e: add rdi, r9
    rdi = v10093;

    // 0x14211f172: sub rsi, rdx
    rsi = t511;

    // 0x14211f17f: add rdi, rdx
    rdi = t512;

    // 0x14211f186: add rdi, rsi
    rdi = v10132;

    // 0x14211f1b2: add rsi, rdx
    rsi = v10185;

    // 0x14211f1d0: mov rax, qword ptr [rbp - 0x40]
    rax = v9345;

    // 0x14211f1d4: sub r11, rax
    r11 = t513;

    // 0x14211f1e1: add rdx, r11
    rdx = t514;

    // 0x14211f1e8: sub r11, rdx
    r11 = v10229;

    // 0x14211f1f5: add rsi, r11
    rsi = t515;

    // 0x14211f200: sub r11, rsi
    r11 = v10251;

    // 0x14211f20d: add rdi, r11
    rdi = t516;

    // 0x14211f215: add r8, qword ptr [rbp - 0x58]
    r8 = t517;

    // 0x14211f219: add r8, qword ptr [rbp - 0x48]
    r8 = t518;

    // 0x14211f21d: add r8, rax
    r8 = t519;

    // 0x14211f220: add r8, rdx
    r8 = v10311;

    // 0x14211f223: add r8, rsi
    r8 = v10319;

    // 0x14211f226: add r8, rdi
    r8 = v10327;

    // 0x14211f233: add rax, r8
    rax = t520;

    // 0x14211f236: add rax, qword ptr [rbp - 0x30]
    rax = t521;

    // 0x14211f23a: mov r12, rcx
    r12 = v9866;

    // 0x14211f244: pop rbp
    rbp = v2057;

    // 0x1403f2d34: mov rsp, r12
    rsp = v10361;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8305;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8599;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8511;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8658;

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
    zmm6 = t522;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9440;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9655;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9801;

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
    rbx = v9836;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9029;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9928;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10446;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10389;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10389;

    // 0x1401b0898: imul rdx, rax
    rdx = t523;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10520;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t524;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10520;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t525;

    // 0x1401b08aa: shr rbx, cl
    rbx = t526;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t527;

    // 0x1401b08b0: imul rbx, rax
    rbx = t528;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t529;

    // 0x1401b08c1: imul rax, rbx
    rax = t530;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t531;

    // 0x1401b08d2: xor rcx, rax
    rcx = t532;

    // 0x1401b08df: imul rax, rbx
    rax = t533;

    // 0x1401b08ed: xor r8, rax
    r8 = t534;

    // 0x1401b08fa: imul rax, rbx
    rax = t535;

    // 0x1401b0905: sub r9, rax
    r9 = t536;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t537;
    *(uint8_t*)0x7fff001fee4e = t538;
    *(uint8_t*)0x7fff001fee4d = t539;
    *(uint8_t*)0x7fff001fee4c = t540;
    *(uint8_t*)0x7fff001fee4b = t541;
    *(uint8_t*)0x7fff001fee4a = t542;
    *(uint8_t*)0x7fff001fee49 = t543;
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
    *(uint8_t*)0x7fff001fee77 = t544;
    *(uint8_t*)0x7fff001fee76 = t545;
    *(uint8_t*)0x7fff001fee75 = t546;
    *(uint8_t*)0x7fff001fee74 = t547;
    *(uint8_t*)0x7fff001fee73 = t548;
    *(uint8_t*)0x7fff001fee72 = t549;
    *(uint8_t*)0x7fff001fee71 = t550;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t551;
    *(uint8_t*)0x7fff001fee96 = t552;
    *(uint8_t*)0x7fff001fee95 = t553;
    *(uint8_t*)0x7fff001fee94 = t554;
    *(uint8_t*)0x7fff001fee93 = t555;
    *(uint8_t*)0x7fff001fee92 = t556;
    *(uint8_t*)0x7fff001fee91 = t557;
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
    *(uint8_t*)0x7fff001feecf = t558;
    *(uint8_t*)0x7fff001feece = t559;
    *(uint8_t*)0x7fff001feecd = t560;
    *(uint8_t*)0x7fff001feecc = t561;
    *(uint8_t*)0x7fff001feecb = t562;
    *(uint8_t*)0x7fff001feeca = t563;
    *(uint8_t*)0x7fff001feec9 = t564;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t565;
    *(uint8_t*)0x7fff001fee26 = t566;
    *(uint8_t*)0x7fff001fee25 = t567;
    *(uint8_t*)0x7fff001fee24 = t568;
    *(uint8_t*)0x7fff001fee23 = t569;
    *(uint8_t*)0x7fff001fee22 = t570;
    *(uint8_t*)0x7fff001fee21 = t571;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t572;
    *(uint8_t*)0x7fff001fef2e = t573;
    *(uint8_t*)0x7fff001fef2d = t574;
    *(uint8_t*)0x7fff001fef2c = t575;
    *(uint8_t*)0x7fff001fef2b = t576;
    *(uint8_t*)0x7fff001fef2a = t577;
    *(uint8_t*)0x7fff001fef29 = t578;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t579;
    *(uint8_t*)0x7fff001fef3e = t580;
    *(uint8_t*)0x7fff001fef3d = t581;
    *(uint8_t*)0x7fff001fef3c = t582;
    *(uint8_t*)0x7fff001fef3b = t583;
    *(uint8_t*)0x7fff001fef3a = t584;
    *(uint8_t*)0x7fff001fef39 = t585;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t586;
    *(uint8_t*)0x7fff001fef46 = t587;
    *(uint8_t*)0x7fff001fef45 = t588;
    *(uint8_t*)0x7fff001fef44 = t589;
    *(uint8_t*)0x7fff001fef43 = t590;
    *(uint8_t*)0x7fff001fef42 = t591;
    *(uint8_t*)0x7fff001fef41 = t592;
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
    *(uint8_t*)0x7fff001fef67 = t593;
    *(uint8_t*)0x7fff001fef66 = t594;
    *(uint8_t*)0x7fff001fef65 = t595;
    *(uint8_t*)0x7fff001fef64 = t596;
    *(uint8_t*)0x7fff001fef63 = t597;
    *(uint8_t*)0x7fff001fef62 = t598;
    *(uint8_t*)0x7fff001fef61 = t599;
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
    *(uint8_t*)0x7fff001fef97 = t600;
    *(uint8_t*)0x7fff001fef96 = t601;
    *(uint8_t*)0x7fff001fef95 = t602;
    *(uint8_t*)0x7fff001fef94 = t603;
    *(uint8_t*)0x7fff001fef93 = t604;
    *(uint8_t*)0x7fff001fef92 = t605;
    *(uint8_t*)0x7fff001fef91 = t606;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t607;
    *(uint8_t*)0x7fff001fef9e = t608;
    *(uint8_t*)0x7fff001fef9d = t609;
    *(uint8_t*)0x7fff001fef9c = t610;
    *(uint8_t*)0x7fff001fef9b = t611;
    *(uint8_t*)0x7fff001fef9a = t612;
    *(uint8_t*)0x7fff001fef99 = t613;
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
    *(uint8_t*)0x7fff001fefb7 = t614;
    *(uint8_t*)0x7fff001fefb6 = t615;
    *(uint8_t*)0x7fff001fefb5 = t616;
    *(uint8_t*)0x7fff001fefb4 = t617;
    *(uint8_t*)0x7fff001fefb3 = t618;
    *(uint8_t*)0x7fff001fefb2 = t619;
    *(uint8_t*)0x7fff001fefb1 = t620;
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

    // 0x1403f7032: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140226fe2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140226ff3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14211d992: push rbp
    *(uint8_t*)0x7fff001fee37 = t593;
    *(uint8_t*)0x7fff001fee36 = t594;
    *(uint8_t*)0x7fff001fee35 = t595;
    *(uint8_t*)0x7fff001fee34 = t596;
    *(uint8_t*)0x7fff001fee33 = t597;
    *(uint8_t*)0x7fff001fee32 = t598;
    *(uint8_t*)0x7fff001fee31 = t599;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14211d9b9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2828e7a19776e835;

    // 0x14211d9bf: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2813;

    // 0x14211d9d0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2828e7a19776e836;

    // 0x14211d9d3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14211d9df: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x14211d9ed: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t621;
    *(uint8_t*)0x7fff001fedfe = t622;
    *(uint8_t*)0x7fff001fedfd = t623;
    *(uint8_t*)0x7fff001fedfc = t624;
    *(uint8_t*)0x7fff001fedfb = t625;
    *(uint8_t*)0x7fff001fedfa = t626;
    *(uint8_t*)0x7fff001fedf9 = t627;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x14211d9f5: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t628;
    *(uint8_t*)0x7fff001fedde = t629;
    *(uint8_t*)0x7fff001feddd = t630;
    *(uint8_t*)0x7fff001feddc = t631;
    *(uint8_t*)0x7fff001feddb = t632;
    *(uint8_t*)0x7fff001fedda = t633;
    *(uint8_t*)0x7fff001fedd9 = t634;
    *(uint64_t*)0x7fff001fedd8 = v2883;

    // 0x14211da05: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd0dcce21463188d8;

    // 0x14211da0b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2915;

    // 0x14211da2e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t635;
    *(uint8_t*)0x7fff001fee1e = t636;
    *(uint8_t*)0x7fff001fee1d = t637;
    *(uint8_t*)0x7fff001fee1c = t638;
    *(uint8_t*)0x7fff001fee1b = t639;
    *(uint8_t*)0x7fff001fee1a = t640;
    *(uint8_t*)0x7fff001fee19 = t641;
    *(uint64_t*)0x7fff001fee18 = v2941;

    // 0x14211da32: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t642;
    *(uint8_t*)0x7fff001fedee = t643;
    *(uint8_t*)0x7fff001feded = t644;
    *(uint8_t*)0x7fff001fedec = t645;
    *(uint8_t*)0x7fff001fedeb = t646;
    *(uint8_t*)0x7fff001fedea = t647;
    *(uint8_t*)0x7fff001fede9 = t648;
    *(uint64_t*)0x7fff001fede8 = v2928;

    // 0x14211da51: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2991;

    // 0x14211dac2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211dad2: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3057;

    // 0x14211dafe: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v3095;

    // 0x14211db11: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211db3f: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x1;
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x14211db5b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211db62: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x14211dbb4: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3371;

    // 0x14211dc30: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3450;

    // 0x14211dc4c: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x14211dc62: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t649;
    *(uint8_t*)0x7fff001fee0e = t650;
    *(uint8_t*)0x7fff001fee0d = t651;
    *(uint8_t*)0x7fff001fee0c = t652;
    *(uint8_t*)0x7fff001fee0b = t653;
    *(uint8_t*)0x7fff001fee0a = t654;
    *(uint8_t*)0x7fff001fee09 = t655;
    *(uint64_t*)0x7fff001fee08 = v3622;

    // 0x14211dc6d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t656;
    *(uint8_t*)0x7fff001fee06 = t657;
    *(uint8_t*)0x7fff001fee05 = t658;
    *(uint8_t*)0x7fff001fee04 = t659;
    *(uint8_t*)0x7fff001fee03 = t660;
    *(uint8_t*)0x7fff001fee02 = t661;
    *(uint8_t*)0x7fff001fee01 = t662;
    *(uint64_t*)0x7fff001fee00 = v3642;

    // 0x14211dc7f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3666;

    // 0x14211dcc8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbb421fdc04b18eb1;

    // 0x14211dcdc: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3774;

    // 0x14211dd48: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3907;

    // 0x14211dd59: cmp rsi, rcx
    *(bytes<0>*)<sym> = t663;

    // 0x14211dd60: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t664;
    *(uint8_t*)0x7fff001fee2d = t664;

    // 0x14211dd93: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t665;
    *(uint8_t*)0x7fff001fed9e = t666;
    *(uint8_t*)0x7fff001fed9d = t667;
    *(uint8_t*)0x7fff001fed9c = t668;
    *(uint8_t*)0x7fff001fed9b = t669;
    *(uint8_t*)0x7fff001fed9a = t670;
    *(uint8_t*)0x7fff001fed99 = t671;
    *(uint64_t*)0x7fff001fed98 = v3892;

    // 0x14211dda4: cmp r8, rcx
    *(bytes<0>*)<sym> = t672;

    // 0x14211ddaa: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t673;
    *(uint8_t*)0x7fff001fee2e = t673;

    // 0x14211dde6: cmp r8, rcx
    *(bytes<0>*)<sym> = t674;

    // 0x14211dded: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t675;
    *(uint8_t*)0x7fff001fee2f = t675;

    // 0x14211ddf7: movzx eax, dl
    *(bytes<0>*)<sym> = t676;
    *(bytes<0>*)<sym> = t677;

    // 0x14211ddfd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4129;

    // 0x14211de04: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4147;

    // 0x14211de11: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4162;

    // 0x14211de1b: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4180;

    // 0x14211de28: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4200;

    // 0x14211de39: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4220;

    // 0x14211de5b: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t678;
    *(uint8_t*)0x7fff001fedd6 = t679;
    *(uint8_t*)0x7fff001fedd5 = t680;
    *(uint8_t*)0x7fff001fedd4 = t681;
    *(uint8_t*)0x7fff001fedd3 = t682;
    *(uint8_t*)0x7fff001fedd2 = t683;
    *(uint8_t*)0x7fff001fedd1 = t684;
    *(uint64_t*)0x7fff001fedd0 = v3618;

    // 0x14211de5f: mov ecx, r14d
    *(bytes<0>*)<sym> = t685;

    // 0x14211de62: and ecx, 0x23d6f9e5
    *(bytes<0>*)<sym> = t686;

    // 0x14211de8b: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t687;
    *(uint8_t*)0x7fff001fecd6 = t688;
    *(uint8_t*)0x7fff001fecd5 = t689;
    *(uint8_t*)0x7fff001fecd4 = t690;
    *(uint8_t*)0x7fff001fecd3 = t691;
    *(uint8_t*)0x7fff001fecd2 = t692;
    *(uint8_t*)0x7fff001fecd1 = t693;
    *(uint64_t*)0x7fff001fecd0 = v4300;

    // 0x14211dea3: mov ecx, eax
    *(bytes<0>*)<sym> = t694;

    // 0x14211dea5: and ecx, 0x2a856109
    *(bytes<0>*)<sym> = t695;

    // 0x14211deab: cmp r8, rsi
    *(bytes<0>*)<sym> = t696;

    // 0x14211deb2: adc edx, 0
    *(bytes<0>*)<sym> = t697;

    // 0x14211deb8: cmp r8, rdi
    *(bytes<0>*)<sym> = t698;

    // 0x14211debb: sbb edx, ecx
    *(bytes<0>*)<sym> = t699;

    // 0x14211debd: add edx, 0x1542b084
    *(bytes<0>*)<sym> = t700;

    // 0x14211deca: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t701;
    *(uint8_t*)0x7fff001fecbe = t702;
    *(uint8_t*)0x7fff001fecbd = t703;
    *(uint8_t*)0x7fff001fecbc = t704;
    *(uint8_t*)0x7fff001fecbb = t705;
    *(uint8_t*)0x7fff001fecba = t706;
    *(uint8_t*)0x7fff001fecb9 = t707;
    *(uint64_t*)0x7fff001fecb8 = v4396;

    // 0x14211def2: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t708;
    *(uint8_t*)0x7fff001fecae = t709;
    *(uint8_t*)0x7fff001fecad = t710;
    *(uint8_t*)0x7fff001fecac = t711;
    *(uint8_t*)0x7fff001fecab = t712;
    *(uint8_t*)0x7fff001fecaa = t713;
    *(uint8_t*)0x7fff001feca9 = t714;
    *(uint64_t*)0x7fff001feca8 = v4426;

    // 0x14211defc: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xef;
    *(uint8_t*)0x7fff001fed26 = 0xec;
    *(uint8_t*)0x7fff001fed25 = 0xa9;
    *(uint8_t*)0x7fff001fed24 = 0x1a;
    *(uint8_t*)0x7fff001fed23 = 0x9e;
    *(uint8_t*)0x7fff001fed22 = 0xab;
    *(uint8_t*)0x7fff001fed21 = 0x69;
    *(uint64_t*)0x7fff001fed20 = v4445;

    // 0x14211df07: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t715;
    *(uint8_t*)0x7fff001fed46 = t716;
    *(uint8_t*)0x7fff001fed45 = t717;
    *(uint8_t*)0x7fff001fed44 = t718;
    *(uint8_t*)0x7fff001fed43 = t719;
    *(uint8_t*)0x7fff001fed42 = t720;
    *(uint8_t*)0x7fff001fed41 = t721;
    *(uint64_t*)0x7fff001fed40 = v4458;

    // 0x14211df12: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v4471;

    // 0x14211df1d: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t722;
    *(uint8_t*)0x7fff001fecf6 = t723;
    *(uint8_t*)0x7fff001fecf5 = t724;
    *(uint8_t*)0x7fff001fecf4 = t725;
    *(uint8_t*)0x7fff001fecf3 = t726;
    *(uint8_t*)0x7fff001fecf2 = t727;
    *(uint8_t*)0x7fff001fecf1 = t728;
    *(uint64_t*)0x7fff001fecf0 = v4484;

    // 0x14211df2b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4497;

    // 0x14211df39: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v4510;

    // 0x14211df44: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4523;

    // 0x14211df52: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4536;

    // 0x14211df60: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t729;
    *(uint8_t*)0x7fff001fecc6 = t730;
    *(uint8_t*)0x7fff001fecc5 = t731;
    *(uint8_t*)0x7fff001fecc4 = t732;
    *(uint8_t*)0x7fff001fecc3 = t733;
    *(uint8_t*)0x7fff001fecc2 = t734;
    *(uint8_t*)0x7fff001fecc1 = t735;
    *(uint64_t*)0x7fff001fecc0 = v4549;

    // 0x14211df6e: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t736;
    *(uint8_t*)0x7fff001feca6 = t737;
    *(uint8_t*)0x7fff001feca5 = t738;
    *(uint8_t*)0x7fff001feca4 = t739;
    *(uint8_t*)0x7fff001feca3 = t740;
    *(uint8_t*)0x7fff001feca2 = t741;
    *(uint8_t*)0x7fff001feca1 = t742;
    *(uint64_t*)0x7fff001feca0 = v4562;

    // 0x14211df7c: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t743;
    *(uint8_t*)0x7fff001fecce = t744;
    *(uint8_t*)0x7fff001feccd = t745;
    *(uint8_t*)0x7fff001feccc = t746;
    *(uint8_t*)0x7fff001feccb = t747;
    *(uint8_t*)0x7fff001fecca = t748;
    *(uint8_t*)0x7fff001fecc9 = t749;
    *(uint64_t*)0x7fff001fecc8 = v4575;

    // 0x14211df8a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t750;
    *(uint8_t*)0x7fff001fed36 = t751;
    *(uint8_t*)0x7fff001fed35 = t752;
    *(uint8_t*)0x7fff001fed34 = t753;
    *(uint8_t*)0x7fff001fed33 = t754;
    *(uint8_t*)0x7fff001fed32 = t755;
    *(uint8_t*)0x7fff001fed31 = t756;
    *(uint64_t*)0x7fff001fed30 = v4588;

    // 0x14211dfd1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4601;

    // 0x14211dfed: cmp rcx, rax
    *(bytes<0>*)<sym> = v4669;

    // 0x14211dff0: adc edi, edx
    *(bytes<0>*)<sym> = t757;

    // 0x14211e061: cmp rax, rcx
    *(bytes<0>*)<sym> = t758;

    // 0x14211e071: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t759;
    *(uint8_t*)0x7fff001feda6 = t760;
    *(uint8_t*)0x7fff001feda5 = t761;
    *(uint8_t*)0x7fff001feda4 = t762;
    *(uint8_t*)0x7fff001feda3 = t763;
    *(uint8_t*)0x7fff001feda2 = t764;
    *(uint8_t*)0x7fff001feda1 = t765;
    *(uint64_t*)0x7fff001feda0 = v4725;

    // 0x14211e09d: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t766;
    *(uint8_t*)0x7fff001fed86 = t767;
    *(uint8_t*)0x7fff001fed85 = t768;
    *(uint8_t*)0x7fff001fed84 = t769;
    *(uint8_t*)0x7fff001fed83 = t770;
    *(uint8_t*)0x7fff001fed82 = t771;
    *(uint8_t*)0x7fff001fed81 = t772;
    *(uint64_t*)0x7fff001fed80 = v4821;

    // 0x14211e0ae: cmp rdi, rcx
    *(bytes<0>*)<sym> = t773;

    // 0x14211e0ef: cmp r8, rax
    *(bytes<0>*)<sym> = t774;

    // 0x14211e0fa: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t775;
    *(uint32_t*)0x7fff001fed50 = t776;

    // 0x14211e100: movzx ecx, dl
    *(bytes<0>*)<sym> = t777;
    *(bytes<0>*)<sym> = t778;

    // 0x14211e103: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = t779;
    *(uint8_t*)0x7fff001fed56 = t780;
    *(uint8_t*)0x7fff001fed55 = t781;
    *(uint8_t*)0x7fff001fed54 = v5022;
    *(uint32_t*)0x7fff001fed54 = v5023;

    // 0x14211e109: and ecx, eax
    *(bytes<0>*)<sym> = t782;

    // 0x14211e164: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t783;
    *(uint8_t*)0x7fff001fedfe = t784;
    *(uint8_t*)0x7fff001fedfd = t785;
    *(uint8_t*)0x7fff001fedfc = t786;
    *(uint8_t*)0x7fff001fedfb = t787;
    *(uint8_t*)0x7fff001fedfa = t788;
    *(uint8_t*)0x7fff001fedf9 = t789;
    *(uint64_t*)0x7fff001fedf8 = v5049;

    // 0x14211e17f: mov r15d, eax
    *(bytes<0>*)<sym> = t790;

    // 0x14211e182: and r15d, 0x4988206e
    *(bytes<0>*)<sym> = t791;

    // 0x14211e18c: mov eax, eax
    *(bytes<0>*)<sym> = t790;

    // 0x14211e1c9: cmp rdx, rax
    *(bytes<0>*)<sym> = t792;

    // 0x14211e1d2: cmp rax, rsi
    *(bytes<0>*)<sym> = t793;

    // 0x14211e1d5: sbb ecx, 0
    *(bytes<0>*)<sym> = t794;

    // 0x14211e1e2: mov qword ptr [rax + r11], r10
    *(uint8_t*)0x7fff001fed5f = t722;
    *(uint8_t*)0x7fff001fed5e = t723;
    *(uint8_t*)0x7fff001fed5d = t724;
    *(uint8_t*)0x7fff001fed5c = t725;
    *(uint8_t*)0x7fff001fed5b = t726;
    *(uint8_t*)0x7fff001fed5a = t727;
    *(uint8_t*)0x7fff001fed59 = t728;
    *(uint64_t*)0x7fff001fed58 = v4484;

    // 0x14211e254: mov edx, r14d
    *(bytes<0>*)<sym> = t795;

    // 0x14211e257: and edx, 0x69517b26
    *(bytes<0>*)<sym> = t796;

    // 0x14211e262: cmp rsi, rdi
    *(bytes<0>*)<sym> = t797;

    // 0x14211e272: mov qword ptr [r8 + r9], rcx
    *(uint8_t*)0x7fff001fed5f = t798;
    *(uint8_t*)0x7fff001fed5e = t799;
    *(uint8_t*)0x7fff001fed5d = t800;
    *(uint8_t*)0x7fff001fed5c = t801;
    *(uint8_t*)0x7fff001fed5b = t802;
    *(uint8_t*)0x7fff001fed5a = t803;
    *(uint8_t*)0x7fff001fed59 = t804;
    *(uint64_t*)0x7fff001fed58 = v5345;

    // 0x14211e276: or eax, edx
    *(bytes<0>*)<sym> = t805;

    // 0x14211e27d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t806;

    // 0x14211e284: adc r8d, 0
    *(bytes<0>*)<sym> = t807;

    // 0x14211e288: sub r8d, eax
    *(bytes<0>*)<sym> = t808;

    // 0x14211e28b: add r8d, 0x74a8bd93
    *(bytes<0>*)<sym> = t809;

    // 0x14211e2d5: mov ecx, esi
    *(bytes<0>*)<sym> = t810;

    // 0x14211e2d7: and ecx, 0x98503d3f
    *(bytes<0>*)<sym> = t811;

    // 0x14211e30e: mov ecx, r14d
    *(bytes<0>*)<sym> = t795;

    // 0x14211e314: and ecx, 0x6bfe873c
    *(bytes<0>*)<sym> = t812;

    // 0x14211e31f: cmp r9, rsi
    *(bytes<0>*)<sym> = t813;

    // 0x14211e330: mov qword ptr [r15 + r10], r8
    *(uint8_t*)0x7fff001fed5f = t814;
    *(uint8_t*)0x7fff001fed5e = t815;
    *(uint8_t*)0x7fff001fed5d = t816;
    *(uint8_t*)0x7fff001fed5c = t817;
    *(uint8_t*)0x7fff001fed5b = t818;
    *(uint8_t*)0x7fff001fed5a = t819;
    *(uint8_t*)0x7fff001fed59 = t820;
    *(uint64_t*)0x7fff001fed58 = v5707;

    // 0x14211e334: or edi, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x14211e336: cmp rsi, r12
    *(bytes<0>*)<sym> = t822;

    // 0x14211e33d: mov ecx, r11d
    *(bytes<0>*)<sym> = t823;

    // 0x14211e340: adc ecx, 0
    *(bytes<0>*)<sym> = t824;

    // 0x14211e343: sub ecx, edi
    *(bytes<0>*)<sym> = t825;

    // 0x14211e345: add ecx, 0x75ff439e
    *(bytes<0>*)<sym> = t826;

    // 0x14211e35c: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fed5f = t827;
    *(uint8_t*)0x7fff001fed5e = t828;
    *(uint8_t*)0x7fff001fed5d = t829;
    *(uint8_t*)0x7fff001fed5c = t830;
    *(uint8_t*)0x7fff001fed5b = t831;
    *(uint8_t*)0x7fff001fed5a = t832;
    *(uint8_t*)0x7fff001fed59 = t833;
    *(uint64_t*)0x7fff001fed58 = v5828;

    // 0x14211e38b: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t834;
    *(uint8_t*)0x7fff001fedae = t835;
    *(uint8_t*)0x7fff001fedad = t836;
    *(uint8_t*)0x7fff001fedac = t837;
    *(uint8_t*)0x7fff001fedab = t838;
    *(uint8_t*)0x7fff001fedaa = t839;
    *(uint8_t*)0x7fff001feda9 = t840;
    *(uint64_t*)0x7fff001feda8 = v5055;

    // 0x14211e3b1: mov ecx, r14d
    *(bytes<0>*)<sym> = t841;

    // 0x14211e3b4: and ecx, 0xe9cf2c64
    *(bytes<0>*)<sym> = t842;

    // 0x14211e3d0: mov ecx, r13d
    *(bytes<0>*)<sym> = t843;

    // 0x14211e3d3: and ecx, 0x2e0361ac
    *(bytes<0>*)<sym> = t844;

    // 0x14211e3e6: cmp rdx, rsi
    *(bytes<0>*)<sym> = t845;

    // 0x14211e3ed: or r8d, ecx
    *(bytes<0>*)<sym> = t846;

    // 0x14211e3f0: cmp edi, 0x3a73cb19
    *(bytes<0>*)<sym> = t847;

    // 0x14211e3f6: mov ecx, r11d
    *(bytes<0>*)<sym> = t823;

    // 0x14211e3f9: adc ecx, 0
    *(bytes<0>*)<sym> = t848;

    // 0x14211e3fc: sub ecx, r8d
    *(bytes<0>*)<sym> = t849;

    // 0x14211e3ff: add ecx, 0x1701b0d6
    *(bytes<0>*)<sym> = t850;

    // 0x14211e416: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fed5f = t851;
    *(uint8_t*)0x7fff001fed5e = t852;
    *(uint8_t*)0x7fff001fed5d = t853;
    *(uint8_t*)0x7fff001fed5c = t854;
    *(uint8_t*)0x7fff001fed5b = t855;
    *(uint8_t*)0x7fff001fed5a = t856;
    *(uint8_t*)0x7fff001fed59 = t857;
    *(uint64_t*)0x7fff001fed58 = v6073;

    // 0x14211e51d: mov edx, r13d
    *(bytes<0>*)<sym> = t858;

    // 0x14211e520: and edx, 0x4f2e9f57
    *(bytes<0>*)<sym> = t859;

    // 0x14211e55a: and r9d, 0x2afe494a
    *(bytes<0>*)<sym> = t860;

    // 0x14211e563: cmp rdx, rdi
    *(bytes<0>*)<sym> = t861;

    // 0x14211e569: or ebx, r9d
    *(bytes<0>*)<sym> = t862;

    // 0x14211e56c: cmp rdi, rsi
    *(bytes<0>*)<sym> = t863;

    // 0x14211e573: adc r15d, 0
    *(bytes<0>*)<sym> = t864;

    // 0x14211e581: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x1cf = t865;
    *(uint8_t*)0x1ce = t866;
    *(uint8_t*)0x1cd = t867;
    *(uint8_t*)0x1cc = t868;
    *(uint8_t*)0x1cb = t869;
    *(uint8_t*)0x1ca = t870;
    *(uint8_t*)0x1c9 = t871;
    *(uint64_t*)0x1c8 = v6467;

    // 0x14211e585: sub r15d, ebx
    *(bytes<0>*)<sym> = t872;

    // 0x14211e588: add r15d, 0x157f24a5
    *(bytes<0>*)<sym> = t873;

    // 0x14211e5aa: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t874;
    *(uint8_t*)0x7fff001fee0e = t875;
    *(uint8_t*)0x7fff001fee0d = t876;
    *(uint8_t*)0x7fff001fee0c = t877;
    *(uint8_t*)0x7fff001fee0b = t878;
    *(uint8_t*)0x7fff001fee0a = t879;
    *(uint8_t*)0x7fff001fee09 = t880;
    *(uint64_t*)0x7fff001fee08 = v6567;

    // 0x14211e67a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t881;
    *(uint8_t*)0x7fff001fed86 = t882;
    *(uint8_t*)0x7fff001fed85 = t883;
    *(uint8_t*)0x7fff001fed84 = t884;
    *(uint8_t*)0x7fff001fed83 = t885;
    *(uint8_t*)0x7fff001fed82 = t886;
    *(uint8_t*)0x7fff001fed81 = t887;
    *(uint64_t*)0x7fff001fed80 = v6807;

    // 0x14211e6ec: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t888;
    *(uint8_t*)0x7fff001fedae = t889;
    *(uint8_t*)0x7fff001fedad = t890;
    *(uint8_t*)0x7fff001fedac = t891;
    *(uint8_t*)0x7fff001fedab = t892;
    *(uint8_t*)0x7fff001fedaa = t893;
    *(uint8_t*)0x7fff001feda9 = t894;
    *(uint64_t*)0x7fff001feda8 = v6938;

    // 0x14211e732: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t895;
    *(uint8_t*)0x7fff001feda6 = t896;
    *(uint8_t*)0x7fff001feda5 = t897;
    *(uint8_t*)0x7fff001feda4 = t898;
    *(uint8_t*)0x7fff001feda3 = t899;
    *(uint8_t*)0x7fff001feda2 = t900;
    *(uint8_t*)0x7fff001feda1 = t901;
    *(uint64_t*)0x7fff001feda0 = v7018;

    // 0x14211e749: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7052;

    // 0x14211e7a3: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001ff00f = t902;
    *(uint8_t*)0x7fff001ff00e = t903;
    *(uint8_t*)0x7fff001ff00d = t904;
    *(uint8_t*)0x7fff001ff00c = t905;
    *(uint8_t*)0x7fff001ff00b = t906;
    *(uint8_t*)0x7fff001ff00a = t907;
    *(uint8_t*)0x7fff001ff009 = t908;
    *(uint64_t*)0x7fff001ff008 = v7042;

    // 0x14211e7c0: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t909;
    *(uint8_t*)0x7fff001fecfe = t910;
    *(uint8_t*)0x7fff001fecfd = t911;
    *(uint8_t*)0x7fff001fecfc = t912;
    *(uint8_t*)0x7fff001fecfb = t913;
    *(uint8_t*)0x7fff001fecfa = t914;
    *(uint8_t*)0x7fff001fecf9 = t915;
    *(uint64_t*)0x7fff001fecf8 = v7185;

    // 0x14211e7f2: and r8d, edx
    *(bytes<0>*)<sym> = t916;

    // 0x14211e7ff: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t917;
    *(uint8_t*)0x7fff001fed96 = t918;
    *(uint8_t*)0x7fff001fed95 = t919;
    *(uint8_t*)0x7fff001fed94 = t920;
    *(uint8_t*)0x7fff001fed93 = t921;
    *(uint8_t*)0x7fff001fed92 = t922;
    *(uint8_t*)0x7fff001fed91 = t923;
    *(uint64_t*)0x7fff001fed90 = v7266;

    // 0x14211e846: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t924;
    *(uint8_t*)0x7fff001fede6 = t925;
    *(uint8_t*)0x7fff001fede5 = t926;
    *(uint8_t*)0x7fff001fede4 = t927;
    *(uint8_t*)0x7fff001fede3 = t928;
    *(uint8_t*)0x7fff001fede2 = t929;
    *(uint8_t*)0x7fff001fede1 = t930;
    *(uint64_t*)0x7fff001fede0 = v7248;

    // 0x14211e85b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x91;
    *(uint8_t*)0x7fff001fed8e = 0xcc;
    *(uint8_t*)0x7fff001fed8d = 0xd;
    *(uint8_t*)0x7fff001fed8c = 0xe4;
    *(uint8_t*)0x7fff001fed8b = 0x3e;
    *(uint8_t*)0x7fff001fed8a = 0xae;
    *(uint8_t*)0x7fff001fed89 = 0xd1;
    *(uint64_t*)0x7fff001fed88 = v7380;

    // 0x14211e8dd: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x57;
    *(uint8_t*)0x7fff001fed7e = 0x1f;
    *(uint8_t*)0x7fff001fed7d = 0x68;
    *(uint8_t*)0x7fff001fed7c = 0x49;
    *(uint8_t*)0x7fff001fed7b = 0xba;
    *(uint8_t*)0x7fff001fed7a = 0x2a;
    *(uint8_t*)0x7fff001fed79 = 0x77;
    *(uint64_t*)0x7fff001fed78 = v7515;

    // 0x14211e981: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t931;
    *(uint8_t*)0x7fff001fee06 = t932;
    *(uint8_t*)0x7fff001fee05 = t933;
    *(uint8_t*)0x7fff001fee04 = t934;
    *(uint8_t*)0x7fff001fee03 = t935;
    *(uint8_t*)0x7fff001fee02 = t936;
    *(uint8_t*)0x7fff001fee01 = t937;
    *(uint64_t*)0x7fff001fee00 = v7739;

    // 0x14211e9a3: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t938;
    *(uint8_t*)0x7fff001fee1e = t939;
    *(uint8_t*)0x7fff001fee1d = t940;
    *(uint8_t*)0x7fff001fee1c = t941;
    *(uint8_t*)0x7fff001fee1b = t942;
    *(uint8_t*)0x7fff001fee1a = t943;
    *(uint8_t*)0x7fff001fee19 = t944;
    *(uint64_t*)0x7fff001fee18 = v7775;

    // 0x14211e9ca: mov eax, r12d
    *(bytes<0>*)<sym> = t945;

    // 0x14211e9cd: and eax, 0x378d5e4
    *(bytes<0>*)<sym> = t946;

    // 0x14211e9d2: add eax, eax
    *(bytes<0>*)<sym> = t947;

    // 0x14211e9d9: lea ebx, [rcx + r13]
    *(bytes<0>*)<sym> = t948;

    // 0x14211e9e3: and ebx, r13d
    *(bytes<0>*)<sym> = t949;

    // 0x14211e9e6: neg eax
    *(bytes<0>*)<sym> = t950;

    // 0x14211e9e8: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t951;

    // 0x14211e9ec: add r8d, 0x778d5e4
    *(bytes<0>*)<sym> = t952;

    // 0x14211e9f3: and r8d, r13d
    *(bytes<0>*)<sym> = t953;

    // 0x14211ea04: and edx, 0x5014a9b
    *(bytes<0>*)<sym> = t954;

    // 0x14211ea0c: cmp ebx, ecx
    *(bytes<0>*)<sym> = t955;

    // 0x14211ea14: cmp r8d, ebx
    *(bytes<0>*)<sym> = t956;

    // 0x14211ea25: mov esi, dword ptr [rsi + rcx]
    *(bytes<0>*)<sym> = t957;

    // 0x14211ea28: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t958;
    *(uint8_t*)0x7fff001fed9e = t959;
    *(uint8_t*)0x7fff001fed9d = t960;
    *(uint8_t*)0x7fff001fed9c = t961;
    *(uint8_t*)0x7fff001fed9b = t855;
    *(uint8_t*)0x7fff001fed9a = t856;
    *(uint8_t*)0x7fff001fed99 = t857;
    *(uint64_t*)0x7fff001fed98 = v7948;

    // 0x14211ea33: mov dword ptr [r11 + rcx], esi
    *(uint8_t*)0x7fff001fed5b = t855;
    *(uint8_t*)0x7fff001fed5a = t856;
    *(uint8_t*)0x7fff001fed59 = t857;
    *(uint32_t*)0x7fff001fed58 = v7947;

    // 0x14211ea37: add edi, eax
    *(bytes<0>*)<sym> = t962;

    // 0x14211ea3e: lea r11d, [rdi + rbx]
    *(bytes<0>*)<sym> = t963;

    // 0x14211ea45: and esi, r13d
    *(bytes<0>*)<sym> = t964;

    // 0x14211ea48: sub r11d, edx
    *(bytes<0>*)<sym> = t965;

    // 0x14211ea4b: sub r11d, r14d
    *(bytes<0>*)<sym> = t966;

    // 0x14211ea4e: and r13d, r11d
    *(bytes<0>*)<sym> = t967;

    // 0x14211ea63: and r12d, 0x37a
    *(bytes<0>*)<sym> = t968;

    // 0x14211ea6c: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t969;

    // 0x14211ea75: and ecx, eax
    *(bytes<0>*)<sym> = t970;

    // 0x14211ea79: cmp esi, ebx
    *(bytes<0>*)<sym> = t971;

    // 0x14211ea7e: or eax, ecx
    *(bytes<0>*)<sym> = t972;

    // 0x14211ea82: cmp r13d, esi
    *(bytes<0>*)<sym> = t973;

    // 0x14211ea88: add edx, r14d
    *(bytes<0>*)<sym> = t974;

    // 0x14211ea8b: neg edx
    *(bytes<0>*)<sym> = t975;

    // 0x14211ea8f: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t976;

    // 0x14211ea99: and esi, r14d
    *(bytes<0>*)<sym> = t977;

    // 0x14211ea9c: or esi, ecx
    *(bytes<0>*)<sym> = t978;

    // 0x14211ea9e: or esi, r12d
    *(bytes<0>*)<sym> = t979;

    // 0x14211eaa1: add eax, r11d
    *(bytes<0>*)<sym> = t980;

    // 0x14211eaa4: sub eax, esi
    *(bytes<0>*)<sym> = t981;

    // 0x14211eab6: add eax, 0x1bd
    *(bytes<0>*)<sym> = t982;

    // 0x14211ec17: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = t983;
    *(uint8_t*)0x7fff001fee46 = t984;
    *(uint8_t*)0x7fff001fee45 = t985;
    *(uint8_t*)0x7fff001fee44 = t986;
    *(uint8_t*)0x7fff001fee43 = t987;
    *(uint8_t*)0x7fff001fee42 = t988;
    *(uint8_t*)0x7fff001fee41 = t989;
    *(uint64_t*)0x7fff001fee40 = v8575;

    // 0x14211ec1a: mov qword ptr [r14 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t990;
    *(uint8_t*)0x7fff001fee4e = t991;
    *(uint8_t*)0x7fff001fee4d = t992;
    *(uint8_t*)0x7fff001fee4c = t993;
    *(uint8_t*)0x7fff001fee4b = t994;
    *(uint8_t*)0x7fff001fee4a = t995;
    *(uint8_t*)0x7fff001fee49 = t996;
    *(uint64_t*)0x7fff001fee48 = v8305;

    // 0x14211ec25: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t997;
    *(uint8_t*)0x7fff001fee76 = t998;
    *(uint8_t*)0x7fff001fee75 = t999;
    *(uint8_t*)0x7fff001fee74 = t1000;
    *(uint8_t*)0x7fff001fee73 = t1001;
    *(uint8_t*)0x7fff001fee72 = t1002;
    *(uint8_t*)0x7fff001fee71 = t1003;
    *(uint64_t*)0x7fff001fee70 = v8599;

    // 0x14211ec29: mov qword ptr [r14 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8511;

    // 0x14211ec37: and ecx, eax
    *(bytes<0>*)<sym> = t1004;

    // 0x14211ec8f: mov qword ptr [r14 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t1005;
    *(uint8_t*)0x7fff001fee96 = t1006;
    *(uint8_t*)0x7fff001fee95 = t1007;
    *(uint8_t*)0x7fff001fee94 = t1008;
    *(uint8_t*)0x7fff001fee93 = t1009;
    *(uint8_t*)0x7fff001fee92 = t1010;
    *(uint8_t*)0x7fff001fee91 = t1011;
    *(uint64_t*)0x7fff001fee90 = v8658;

    // 0x14211ec9c: mov ebx, ecx
    *(bytes<0>*)<sym> = t1012;

    // 0x14211ecaf: movzx ebx, bl
    *(bytes<0>*)<sym> = t1013;
    *(bytes<0>*)<sym> = t1014;

    // 0x14211ecd7: movzx ecx, al
    *(bytes<0>*)<sym> = t1015;
    *(bytes<0>*)<sym> = t1016;

    // 0x14211ecda: and ecx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t1017;

    // 0x14211ece0: or ecx, ebx
    *(bytes<0>*)<sym> = t1018;

    // 0x14211ed0f: mov qword ptr [r14 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = t1019;
    *(uint8_t*)0x7fff001fef26 = t1020;
    *(uint8_t*)0x7fff001fef25 = t1021;
    *(uint8_t*)0x7fff001fef24 = t1022;
    *(uint8_t*)0x7fff001fef23 = t1023;
    *(uint8_t*)0x7fff001fef22 = t1024;
    *(uint8_t*)0x7fff001fef21 = t1025;
    *(uint64_t*)0x7fff001fef20 = v8891;

    // 0x14211ed80: shr eax, cl
    *(bytes<0>*)<sym> = t1026;

    // 0x14211ed82: mov qword ptr [r14 + 0xd8], rdi
    *(uint8_t*)0x7fff001fef1f = t1027;
    *(uint8_t*)0x7fff001fef1e = t1028;
    *(uint8_t*)0x7fff001fef1d = t1029;
    *(uint8_t*)0x7fff001fef1c = t1030;
    *(uint8_t*)0x7fff001fef1b = t1031;
    *(uint8_t*)0x7fff001fef1a = t1032;
    *(uint8_t*)0x7fff001fef19 = t1033;
    *(uint64_t*)0x7fff001fef18 = v8881;

    // 0x14211edc0: imul r12d, eax
    *(bytes<0>*)<sym> = t1034;

    // 0x14211edc4: and r12d, ecx
    *(bytes<0>*)<sym> = t1035;

    // 0x14211ee5e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1036;
    *(uint8_t*)0x7fff001fee26 = t1037;
    *(uint8_t*)0x7fff001fee25 = t1038;
    *(uint8_t*)0x7fff001fee24 = t1039;
    *(uint8_t*)0x7fff001fee23 = t1040;
    *(uint8_t*)0x7fff001fee22 = t1041;
    *(uint8_t*)0x7fff001fee21 = t1042;
    *(uint64_t*)0x7fff001fee20 = v9239;

    // 0x14211ee66: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t1043;
    *(uint8_t*)0x7fff001fee1e = t1044;
    *(uint8_t*)0x7fff001fee1d = t1045;
    *(uint8_t*)0x7fff001fee1c = t1046;
    *(uint8_t*)0x7fff001fee1b = t1047;
    *(uint8_t*)0x7fff001fee1a = t1048;
    *(uint8_t*)0x7fff001fee19 = t1049;
    *(uint64_t*)0x7fff001fee18 = v9256;

    // 0x14211ee71: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t1050;
    *(uint8_t*)0x7fff001fee16 = t1051;
    *(uint8_t*)0x7fff001fee15 = t1052;
    *(uint8_t*)0x7fff001fee14 = t1053;
    *(uint8_t*)0x7fff001fee13 = t1054;
    *(uint8_t*)0x7fff001fee12 = t1055;
    *(uint8_t*)0x7fff001fee11 = t1056;
    *(uint64_t*)0x7fff001fee10 = v9279;

    // 0x14211ee97: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1057;
    *(uint8_t*)0x7fff001fedee = t1058;
    *(uint8_t*)0x7fff001feded = t1059;
    *(uint8_t*)0x7fff001fedec = t1060;
    *(uint8_t*)0x7fff001fedeb = t1061;
    *(uint8_t*)0x7fff001fedea = t1062;
    *(uint8_t*)0x7fff001fede9 = t1063;
    *(uint64_t*)0x7fff001fede8 = v9312;

    // 0x14211eeaf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1064;
    *(uint8_t*)0x7fff001fedf6 = t1065;
    *(uint8_t*)0x7fff001fedf5 = t1066;
    *(uint8_t*)0x7fff001fedf4 = t1067;
    *(uint8_t*)0x7fff001fedf3 = t1068;
    *(uint8_t*)0x7fff001fedf2 = t1069;
    *(uint8_t*)0x7fff001fedf1 = t1070;
    *(uint64_t*)0x7fff001fedf0 = v9345;

    // 0x14211ef14: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1071;
    *(uint8_t*)0x7fff001fef2e = t1072;
    *(uint8_t*)0x7fff001fef2d = t1073;
    *(uint8_t*)0x7fff001fef2c = t1074;
    *(uint8_t*)0x7fff001fef2b = t1075;
    *(uint8_t*)0x7fff001fef2a = t1076;
    *(uint8_t*)0x7fff001fef29 = t1077;
    *(uint64_t*)0x7fff001fef28 = v9440;

    // 0x14211efa3: mov qword ptr [r15 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t1078;
    *(uint8_t*)0x7fff001fef36 = t1079;
    *(uint8_t*)0x7fff001fef35 = t1080;
    *(uint8_t*)0x7fff001fef34 = t1081;
    *(uint8_t*)0x7fff001fef33 = t1082;
    *(uint8_t*)0x7fff001fef32 = t1083;
    *(uint8_t*)0x7fff001fef31 = t1084;
    *(uint64_t*)0x7fff001fef30 = v9655;

    // 0x14211f052: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t1085;
    *(uint8_t*)0x7fff001fef3e = t1086;
    *(uint8_t*)0x7fff001fef3d = t1087;
    *(uint8_t*)0x7fff001fef3c = t1088;
    *(uint8_t*)0x7fff001fef3b = t1089;
    *(uint8_t*)0x7fff001fef3a = t1090;
    *(uint8_t*)0x7fff001fef39 = t1091;
    *(uint64_t*)0x7fff001fef38 = v9801;

    // 0x14211f072: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1092;
    *(uint8_t*)0x7fff001fef96 = t1093;
    *(uint8_t*)0x7fff001fef95 = t1094;
    *(uint8_t*)0x7fff001fef94 = t1095;
    *(uint8_t*)0x7fff001fef93 = t1096;
    *(uint8_t*)0x7fff001fef92 = t1097;
    *(uint8_t*)0x7fff001fef91 = t1098;
    *(uint64_t*)0x7fff001fef90 = v9836;

    // 0x14211f07a: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t1099;
    *(uint8_t*)0x7fff001fef9e = t1100;
    *(uint8_t*)0x7fff001fef9d = t1101;
    *(uint8_t*)0x7fff001fef9c = t1102;
    *(uint8_t*)0x7fff001fef9b = t1103;
    *(uint8_t*)0x7fff001fef9a = t1104;
    *(uint8_t*)0x7fff001fef99 = t1105;
    *(uint64_t*)0x7fff001fef98 = v9029;

    // 0x14211f0d0: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t1106;
    *(uint8_t*)0x7fff001fefb6 = t1107;
    *(uint8_t*)0x7fff001fefb5 = t1108;
    *(uint8_t*)0x7fff001fefb4 = t1109;
    *(uint8_t*)0x7fff001fefb3 = t1110;
    *(uint8_t*)0x7fff001fefb2 = t1111;
    *(uint8_t*)0x7fff001fefb1 = t1112;
    *(uint64_t*)0x7fff001fefb0 = v9928;

    // 0x14211f161: mov qword ptr [rcx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t1113;
    *(uint8_t*)0x7fff001fefde = t1114;
    *(uint8_t*)0x7fff001fefdd = t1115;
    *(uint8_t*)0x7fff001fefdc = t1116;
    *(uint8_t*)0x7fff001fefdb = t1117;
    *(uint8_t*)0x7fff001fefda = t1118;
    *(uint8_t*)0x7fff001fefd9 = t1119;
    *(uint64_t*)0x7fff001fefd8 = v10101;

    // 0x14211f189: mov qword ptr [rcx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t1120;
    *(uint8_t*)0x7fff001fefe6 = t1121;
    *(uint8_t*)0x7fff001fefe5 = t1122;
    *(uint8_t*)0x7fff001fefe4 = t1123;
    *(uint8_t*)0x7fff001fefe3 = t1124;
    *(uint8_t*)0x7fff001fefe2 = t1125;
    *(uint8_t*)0x7fff001fefe1 = t1126;
    *(uint64_t*)0x7fff001fefe0 = v10144;

    // 0x14211f1b5: mov qword ptr [rcx + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v10187;

    // 0x14211f1c9: mov qword ptr [rcx + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v10208;

    // 0x1403f2d37: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x1403f2d3c;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t1127;

    // 0x1403f2d44: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x1403f2d48;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t1128;
    *(uint8_t*)0x7fff001feff6 = t1129;
    *(uint8_t*)0x7fff001feff5 = t1130;
    *(uint8_t*)0x7fff001feff4 = t1131;
    *(uint8_t*)0x7fff001feff3 = t1132;
    *(uint8_t*)0x7fff001feff2 = t1133;
    *(uint8_t*)0x7fff001feff1 = t1134;
    *(uint64_t*)0x7fff001feff0 = v10409;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t1135;
    *(uint8_t*)0x7fff001fefee = t1136;
    *(uint8_t*)0x7fff001fefed = t1137;
    *(uint8_t*)0x7fff001fefec = t1138;
    *(uint8_t*)0x7fff001fefeb = t1139;
    *(uint8_t*)0x7fff001fefea = t1140;
    *(uint8_t*)0x7fff001fefe9 = t1141;
    *(uint64_t*)0x7fff001fefe8 = v10442;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1142;
    *(uint8_t*)0x7fff001fefe6 = t1143;
    *(uint8_t*)0x7fff001fefe5 = t1144;
    *(uint8_t*)0x7fff001fefe4 = t1145;
    *(uint8_t*)0x7fff001fefe3 = t1146;
    *(uint8_t*)0x7fff001fefe2 = t1147;
    *(uint8_t*)0x7fff001fefe1 = t1148;
    *(uint64_t*)0x7fff001fefe0 = v10440;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x4342c1731929f262: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1149;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1149;

    // 0x4342c1731929f264: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1150;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1150;

    // 0x4342c1731929f266: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1151;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1151;

    // 0x4342c1731929f268: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1152;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1152;

    // 0x4342c1731929f26a: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1153;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1153;

    // 0x4342c1731929f26c: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1154;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1154;

    // 0x4342c1731929f26e: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1155;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1155;

    // 0x4342c1731929f270: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1156;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1156;

    // 0x4342c1731929f272: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1157;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1157;

    // 0x4342c1731929f274: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1158;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1158;

    // 0x4342c1731929f276: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1159;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1159;

    // 0x4342c1731929f278: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1160;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1160;

    // 0x4342c1731929f27a: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1161;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1161;

    // 0x4342c1731929f27c: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1162;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1162;

    // 0x4342c1731929f27e: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1163;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1163;

    // 0x4342c1731929f280: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1164;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1164;

    // 0x4342c1731929f282: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1165;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1165;

    // 0x4342c1731929f284: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1166;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1166;

    // 0x4342c1731929f286: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1167;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1167;

    // 0x4342c1731929f288: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1168;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1168;

    // 0x4342c1731929f28a: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1169;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1169;

    // 0x4342c1731929f28c: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1170;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1170;

    // 0x4342c1731929f28e: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1171;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1171;

    // 0x4342c1731929f290: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1172;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1172;

    // 0x4342c1731929f292: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1173;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1173;

    // 0x4342c1731929f294: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1174;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1174;

    // 0x4342c1731929f296: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1175;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1175;

    // 0x4342c1731929f298: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1176;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1176;

    // 0x4342c1731929f29a: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1177;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1177;

    // 0x4342c1731929f29c: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1178;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1178;

    // 0x4342c1731929f29e: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1179;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1179;

    // 0x4342c1731929f2a0: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1180;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1180;

    // 0x4342c1731929f2a2: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1181;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1181;

    // 0x4342c1731929f2a4: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1182;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1182;

    // 0x4342c1731929f2a6: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1183;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1183;

    // 0x4342c1731929f2a8: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1184;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1184;

    // 0x4342c1731929f2aa: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1185;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1185;

    // 0x4342c1731929f2ac: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1186;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1186;

    // 0x4342c1731929f2ae: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1187;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1187;

    // 0x4342c1731929f2b0: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1188;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1188;

    // 0x4342c1731929f2b2: add byte ptr [rax], al
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1189;
    *(uint8_t*)0x4c2d82e58ce2e8d0 = t1189;
```
