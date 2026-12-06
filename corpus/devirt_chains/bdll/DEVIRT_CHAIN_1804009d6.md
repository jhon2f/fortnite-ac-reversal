# Devirtualized pseudocode — chain bdll_1804009d6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804009d6` |
| seed | `0x5404e57396bf8c6a` |
| insns_emulated | `3852` |
| expected_insns | `2047` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb8d1026bc98875fb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1116 |
| raw mem_writes | 6459 |
| stmts after lifting | 2426 |
| constant-only writes before fold | 1151 |
| constant-only writes after fold  | 1151 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 606 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x18
   rdx = 0x8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb8d1026bc98875fd
```

## CSE common sub-expressions

```
    t1 = (v2925 + v2906)
    t2 = (v2946 + v2906)
    t3 = (v3150 - v2850)
    t4 = (v3444 + v3148)
    t5 = -(v3473)
    t6 = (v3475 + v2782)
    t7 = (v3483 + 0xfffffffffffffea8)
    t8 = (v3506 + v3148)
    t9 = (v3520 ^ v3518)
   t10 = (v3524 * v3518)
   t11 = (v3535 >> 0x3c)
   t12 = (v3544 >> 0x20)
   t13 = (v3546 >> (zext<64>(extract<7:0>(v3537)) & 0x3f))
   t14 = (v3560 + v3485)
   t15 = (v3553 ^ v3531)
   t16 = (v3570 * v3518)
   t17 = (v3583 ^ v3581)
   t18 = (v3585 * v3581)
   t19 = (v3596 >> 0x3c)
   t20 = (v3605 >> 0x20)
   t21 = (v3607 >> (zext<64>(extract<7:0>(v3598)) & 0x3f))
   t22 = (v3614 ^ v3592)
   t23 = (v3621 * v3581)
   t24 = (v3577 ^ v3628)
   t25 = concat(0x0, ((v3676 == 1) ? 0x1 : 0x0))
   t26 = (v3689 ^ v3687)
   t27 = (v3702 * v3687)
   t28 = (v3713 >> 0x3c)
   t29 = (v3722 >> 0x20)
   t30 = (v3724 >> (zext<64>(extract<7:0>(v3715)) & 0x3f))
   t31 = (v3731 ^ v3709)
   t32 = (v3738 * v3687)
   t33 = (v3745 ^ v3628)
   t34 = concat(0x0, ((v3782 == 1) ? 0x1 : 0x0))
   t35 = (v3801 ^ v3799)
   t36 = (v3803 * v3799)
   t37 = (v3814 >> 0x3c)
   t38 = (v3823 >> 0x20)
   t39 = (v3825 >> (zext<64>(extract<7:0>(v3816)) & 0x3f))
   t40 = (v3832 ^ v3810)
   t41 = (v3839 * v3799)
   t42 = zext<?>(v3850)
   t43 = concat(extract<63:8>(v3851), (((v3782 == 1) ? 0x1 : 0x0) & ((v3676 == 1) ? 0x1 : 0x0)))
   t44 = (v3846 ^ v3628)
   t45 = concat(0x0, ((v3875 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3889)
   t47 = zext<?>(v3892)
   t48 = (v3893 * v3562)
   t49 = (v3906 + v3900)
   t50 = (v3922 + v3152)
   t51 = (v4391 ^ v4389)
   t52 = (v4393 * v4389)
   t53 = (v4404 >> 0x3c)
   t54 = (v4413 >> 0x20)
   t55 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t56 = (v4422 ^ v4400)
   t57 = (v4441 * v4389)
   t58 = (v4454 ^ v4452)
   t59 = (v4456 * v4452)
   t60 = (v4467 >> 0x3c)
   t61 = (v4476 >> 0x20)
   t62 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t63 = (v4494 ^ v4492)
   t64 = (v4496 * v4492)
   t65 = (v4507 >> 0x3c)
   t66 = (v4527 >> 0x20)
   t67 = (v4529 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
   t68 = (v4485 ^ v4463)
   t69 = (v4543 * v4452)
   t70 = (v4536 ^ v4503)
   t71 = (v4556 * v4492)
   t72 = (v4563 ^ v4448)
   t73 = (v4574 ^ v4567)
   t74 = (v4585 ^ v4583)
   t75 = (v4587 * v4583)
   t76 = (v4598 >> 0x3c)
   t77 = (v4607 >> 0x20)
   t78 = (v4609 >> (zext<64>(extract<7:0>(v4600)) & 0x3f))
   t79 = (v4616 ^ v4594)
   t80 = (v4623 * v4583)
   t81 = (v4630 ^ v4448)
   t82 = (v4641 ^ v4634)
   t83 = (v4433 - v4260)
   t84 = (v4662 ^ v4448)
   t85 = (v4682 + v4664)
   t86 = (v4643 | v4576)
   t87 = concat(0x0, ((v4704 == 1) ? 0x1 : 0x0))
   t88 = (v4041 ^ v4708)
   t89 = (v4710 * v4708)
   t90 = (v4721 >> 0x3c)
   t91 = (v4730 >> 0x20)
   t92 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t93 = (v4739 ^ v4717)
   t94 = (v4746 * v4708)
   t95 = (v4753 ^ v4448)
   t96 = concat(0x0, ((v4772 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4778)
   t98 = (v4684 * v4786)
   t99 = zext<?>(v4841)
  t100 = zext<?>(v4844)
  t101 = (v4852 >> 0x1c)
  t102 = concat(0x0, (((~(v4890) & ~(v4894)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v4898)
  t104 = zext<?>(v4907)
  t105 = (v4908 << 0x1c)
  t106 = (v4845 | v4918)
  t107 = (v4932 >> 0x38)
  t108 = concat(0x0, (0x4f + extract<7:0>(v4934)))
  t109 = zext<?>(v4956)
  t110 = concat(extract<63:8>(v4957), (((~(v4966) & ~(v4970)) == 1) ? 0x1 : 0x0))
  t111 = concat(extract<63:8>(v4899), ((v4979 == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, ((((~(v4890) & ~(v4894)) == 1) ? 0x1 : 0x0) & ((v4979 == 1) ? 0x1 : 0x0)))
  t113 = concat(0x0, (((((~(v4890) & ~(v4894)) == 1) ? 0x1 : 0x0) & ((v4979 == 1) ? 0x1 : 0x0)) | (((~(v4966) & ~(v4970)) == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, ((((((~(v4890) & ~(v4894)) == 1) ? 0x1 : 0x0) & ((v4979 == 1) ? 0x1 : 0x0)) | (((~(v4966) & ~(v4970)) == 1) ? 0x1 : 0x0)) + (0x4f + extract<7:0>(v4934))))
  t115 = zext<?>(v5006)
  t116 = (v5007 << 0x38)
  t117 = (v5018 & v5016)
  t118 = (v5020 | v5009)
  t119 = (v5036 ^ v5034)
  t120 = (v5040 * v5034)
  t121 = (v5051 >> 0x3c)
  t122 = (v5060 >> 0x20)
  t123 = (v5062 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
  t124 = (v5069 ^ v5047)
  t125 = (v5076 * v5034)
  t126 = (v5089 ^ v5087)
  t127 = (v5091 * v5087)
  t128 = (v5102 >> 0x3c)
  t129 = (v5111 >> 0x20)
  t130 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
  t131 = (v5120 ^ v5098)
  t132 = (v5127 * v5087)
  t133 = (v5138 ^ v5134)
  t134 = (v5140 - v4820)
  t135 = (v5166 + v5158)
  t136 = (v5178 ^ v5176)
  t137 = (v5180 * v5176)
  t138 = (v5191 >> 0x3c)
  t139 = (v5200 >> 0x20)
  t140 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
  t141 = (v5209 ^ v5187)
  t142 = (v5216 * v5176)
  t143 = (v5223 ^ v5134)
  t144 = (v5234 ^ v5227)
  t145 = (v5245 ^ v5243)
  t146 = (v5258 * v5243)
  t147 = (v5269 >> 0x3c)
  t148 = (v5278 >> 0x20)
  t149 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
  t150 = (v5287 ^ v5265)
  t151 = (v5294 * v5243)
  t152 = (v5301 ^ v5134)
  t153 = (v5312 ^ v5305)
  t154 = (v5314 | v5236)
  t155 = concat(0x0, ((v5333 == 1) ? 0x1 : 0x0))
  t156 = (v5339 ^ v5337)
  t157 = (v5341 * v5337)
  t158 = (v5352 >> 0x3c)
  t159 = (v5361 >> 0x20)
  t160 = (v5363 >> (zext<64>(extract<7:0>(v5354)) & 0x3f))
  t161 = (v5370 ^ v5348)
  t162 = (v5377 * v5337)
  t163 = (v5384 ^ v5134)
  t164 = concat(0x0, ((v5403 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v5409)
  t166 = (v5168 * v5410)
  t167 = (v5428 + v4820)
  t168 = (v5716 - v5432)
  t169 = (v5766 + v5764)
  t170 = (v5827 ^ v5825)
  t171 = (v5829 * v5825)
  t172 = (v5840 >> 0x3c)
  t173 = (v5849 >> 0x20)
  t174 = (v5851 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
  t175 = (v5858 ^ v5836)
  t176 = (v5879 * v5825)
  t177 = (v5886 ^ v3628)
  t178 = (v5914 + v5922)
  t179 = (v5922 - v5432)
  t180 = (v5948 - v5739)
  t181 = (v5964 + v5956)
  t182 = zext<?>(v5997)
  t183 = zext<?>(v6009)
  t184 = zext<?>(v6017)
  t185 = (v6042 - v5432)
  t186 = (v6044 - v5739)
  t187 = (v6052 - v6038)
  t188 = (v6068 + v6060)
  t189 = (v6070 * v6025)
  t190 = (v5739 + v6038)
  t191 = (v6082 + v5432)
  t192 = (v6084 + v6078)
  t193 = (v6094 - v6086)
  t194 = (v6471 - v5432)
  t195 = (v6478 - v5739)
  t196 = (v6486 - v6038)
  t197 = (v6494 - v6078)
  t198 = (v6518 + v6510)
  t199 = (v5432 + v3976)
  t200 = (v6528 + v6082)
  t201 = (v6536 + v6078)
  t202 = (v6560 + v6552)
  t203 = (v6604 - v6602)
  t204 = (v6688 * v6606)
  t205 = (v6695 + v6602)
  t206 = (v6731 | v5726)
  t207 = (v6740 * v6742)
  t208 = (v6788 - v6744)
  t209 = (v6841 - v6744)
  t210 = (v6744 + v6837)
  t211 = (v6843 - v6837)
  t212 = (v6861 - v6851)
  t213 = (v6871 * v6679)
  t214 = (v6853 - v6873)
  t215 = (v6863 - v6873)
  t216 = (v6851 + v6895)
  t217 = (v6903 + v6873)
  t218 = (v6975 * v6977)
  t219 = (v6778 + v6983)
  t220 = (v6985 - v6979)
  t221 = (v6977 - v6979)
  t222 = (v6999 - v6995)
  t223 = (v6979 + v6911)
  t224 = (v7015 + v6995)
  t225 = (v7007 * v7037)
  t226 = (v7023 + v7044)
  t227 = (v7058 - v6983)
  t228 = (v6733 * v7060)
  t229 = -(v6983)
  t230 = (v6983 + v7068)
  t231 = (v7076 - v7068)
  t232 = (v7060 - v7068)
  t233 = (v7084 + v7102)
  t234 = (v7094 - v7102)
  t235 = (v7116 * v7037)
  t236 = (v7124 + v7108)
  t237 = (v7159 - v7185)
  t238 = (v7191 * v7033)
  t239 = (v7189 + v7207)
  t240 = -(v7207)
  t241 = (v7235 ^ v7231)
  t242 = (v7237 * v7231)
  t243 = (v7248 >> 0x3c)
  t244 = (v7257 >> 0x20)
  t245 = (v7259 >> (zext<64>(extract<7:0>(v7250)) & 0x3f))
  t246 = (v7233 ^ v7281)
  t247 = (v7283 * v7281)
  t248 = (v7294 >> 0x3c)
  t249 = (v7303 >> 0x20)
  t250 = (v7305 >> (zext<64>(extract<7:0>(v7296)) & 0x3f))
  t251 = (v7266 ^ v7244)
  t252 = (v7319 * v7231)
  t253 = (v7312 ^ v7290)
  t254 = (v7330 * v7281)
  t255 = (v7337 ^ v7326)
  t256 = (v7348 ^ v7341)
  t257 = (v7357 + v7350)
  t258 = zext<?>(v7367)
  t259 = zext<?>(v7372)
  t260 = zext<?>(v7382)
  t261 = zext<?>(v7385)
  t262 = (v7402 >> 0x1c)
  t263 = zext<?>(v7411)
  t264 = zext<?>(v7414)
  t265 = concat(0x0, (((~(v7431) & ~(v7435)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v7439)
  t267 = zext<?>(v7448)
  t268 = zext<?>(v7457)
  t269 = (v7449 << 0x1c)
  t270 = (v7386 | v7465)
  t271 = (v7359 >> 0x38)
  t272 = concat(0x7fff001fee, (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0))
  t273 = concat(extract<63:8>(v7048), ((v7590 == 1) ? 0x1 : 0x0))
  t274 = concat(0x0, ((((~(v7431) & ~(v7435)) == 1) ? 0x1 : 0x0) & ((v7590 == 1) ? 0x1 : 0x0)))
  t275 = concat(0x0, (((((~(v7431) & ~(v7435)) == 1) ? 0x1 : 0x0) & ((v7590 == 1) ? 0x1 : 0x0)) | (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0)))
  t276 = concat(0x0, ((((((~(v7431) & ~(v7435)) == 1) ? 0x1 : 0x0) & ((v7590 == 1) ? 0x1 : 0x0)) | (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7493)))
  t277 = (v7472 & v7616)
  t278 = zext<?>(v7626)
  t279 = (v7627 << 0x38)
  t280 = (v7618 | v7629)
  t281 = (v7643 * v7636)
  t282 = (v7645 + v2906)
  t283 = (v7649 * v7657)
  t284 = (v7671 + v7659)
  t285 = -(v7673)
  t286 = (v7681 + v7697)
  t287 = (v7689 - v7711)
  t288 = (v7715 + v7697)
  t289 = (v7731 - v7711)
  t290 = (v7733 - v7659)
  t291 = (v7659 + v6895)
  t292 = (v7699 - v7711)
  t293 = (v7749 + v7711)
  t294 = (v7757 - v7777)
  t295 = (v7723 - v7777)
  t296 = (v7741 - v7777)
  t297 = (v7765 + v7777)
  t298 = (v7781 * v7813)
  t299 = (v7819 - v7815)
  t300 = (v7797 - v7815)
  t301 = (v7805 + v7815)
  t302 = (v7921 + v5140)
  t303 = (v7937 + v5929)
  t304 = (v7929 * v7657)
  t305 = (v7953 * v4779)
  t306 = (v7959 + v7955)
  t307 = (v7961 * v7947)
  t308 = (v7955 - v7969)
  t309 = (v7973 + v7981)
  t310 = (v7973 - v7987)
  t311 = (v8010 + v8002)
  t312 = (v7939 * v7813)
  t313 = (v8002 - v8020)
  t314 = (v7981 + v8030)
  t315 = (v8038 * v7813)
  t316 = (v8024 | v7985)
  t317 = (v8069 - v7949)
  t318 = (v8085 + v8077)
  t319 = (v8087 * v8050)
  t320 = (v7899 - v7949)
  t321 = (v8099 - v8095)
  t322 = (v8115 + v8107)
  t323 = (v8125 + v7949)
  t324 = (v8133 + v8095)
  t325 = (v8149 + v8141)
  t326 = (v8186 + v4664)
  t327 = (v8188 * v8196)
  t328 = (v8059 - v8198)
  t329 = (v8204 - v8202)
  t330 = (v8220 + v8212)
  t331 = (v8222 * v8050)
  t332 = (v8198 + v8202)
  t333 = (v8246 + v8244)
  t334 = (v8262 + v8254)
  t335 = (v8264 + v8230)
  t336 = (v8236 + v8026)
  t337 = (v8323 * v8196)
  t338 = (v8030 - v8046)
  t339 = (v8337 + v8329)
  t340 = (v8359 + v8351)
  t341 = (v8325 + v8244)
  t342 = (v8373 + v7969)
  t343 = (v8381 + v7987)
  t344 = (v8389 + v8020)
  t345 = (v8397 + v8046)
  t346 = (v8421 + v6574)
  t347 = (v8437 + v8429)
  t348 = (v8625 * v8623)
  t349 = (v8631 >> 0x20)
  t350 = (v8640 >> 0x3c)
  t351 = (v8633 >> (zext<64>(extract<7:0>(v8642)) & 0x3f))
  t352 = (v8627 ^ v8649)
  t353 = (v8669 * v8623)
  t354 = (v8676 ^ v8481)
  t355 = (0x8 + v8621)
  t356 = (0x8 + v8491)
  t357 = (v8693 * v8680)
  t358 = (v8699 ^ v8481)
  t359 = (v8701 ^ v8695)
  t360 = zext<?>(v8715)
  t361 = zext<?>(v8718)
  t362 = (v8691 >> 0x7)
  t363 = (v8687 * v8680)
  t364 = (v8737 - v8733)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2056)
  t380 = extract<55:48>(v2056)
  t381 = extract<47:40>(v2056)
  t382 = extract<39:32>(v2056)
  t383 = extract<31:24>(v2056)
  t384 = extract<23:16>(v2056)
  t385 = extract<15:8>(v2056)
  t386 = extract<63:56>(v2048)
  t387 = extract<55:48>(v2048)
  t388 = extract<47:40>(v2048)
  t389 = extract<39:32>(v2048)
  t390 = extract<31:24>(v2048)
  t391 = extract<23:16>(v2048)
  t392 = extract<15:8>(v2048)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = extract<63:56>(v2055)
  t401 = extract<55:48>(v2055)
  t402 = extract<47:40>(v2055)
  t403 = extract<39:32>(v2055)
  t404 = extract<31:24>(v2055)
  t405 = extract<23:16>(v2055)
  t406 = extract<15:8>(v2055)
  t407 = extract<63:56>(v2054)
  t408 = extract<55:48>(v2054)
  t409 = extract<47:40>(v2054)
  t410 = extract<39:32>(v2054)
  t411 = extract<31:24>(v2054)
  t412 = extract<23:16>(v2054)
  t413 = extract<15:8>(v2054)
  t414 = extract<63:56>(v2051)
  t415 = extract<55:48>(v2051)
  t416 = extract<47:40>(v2051)
  t417 = extract<39:32>(v2051)
  t418 = extract<31:24>(v2051)
  t419 = extract<23:16>(v2051)
  t420 = extract<15:8>(v2051)
  t421 = extract<63:56>(v2247)
  t422 = extract<55:48>(v2247)
  t423 = extract<47:40>(v2247)
  t424 = extract<39:32>(v2247)
  t425 = extract<31:24>(v2247)
  t426 = extract<23:16>(v2247)
  t427 = extract<15:8>(v2247)
  t428 = extract<63:56>(v2058)
  t429 = extract<55:48>(v2058)
  t430 = extract<47:40>(v2058)
  t431 = extract<39:32>(v2058)
  t432 = extract<31:24>(v2058)
  t433 = extract<23:16>(v2058)
  t434 = extract<15:8>(v2058)
  t435 = extract<63:56>(v2053)
  t436 = extract<55:48>(v2053)
  t437 = extract<47:40>(v2053)
  t438 = extract<39:32>(v2053)
  t439 = extract<31:24>(v2053)
  t440 = extract<23:16>(v2053)
  t441 = extract<15:8>(v2053)
  t442 = extract<63:56>(v2057)
  t443 = extract<55:48>(v2057)
  t444 = extract<47:40>(v2057)
  t445 = extract<39:32>(v2057)
  t446 = extract<31:24>(v2057)
  t447 = extract<23:16>(v2057)
  t448 = extract<15:8>(v2057)
  t449 = extract<63:56>(v2927)
  t450 = extract<55:48>(v2927)
  t451 = extract<47:40>(v2927)
  t452 = extract<39:32>(v2927)
  t453 = extract<31:24>(v2927)
  t454 = extract<23:16>(v2927)
  t455 = extract<15:8>(v2927)
  t456 = extract<63:56>(v2948)
  t457 = extract<55:48>(v2948)
  t458 = extract<47:40>(v2948)
  t459 = extract<39:32>(v2948)
  t460 = extract<31:24>(v2948)
  t461 = extract<23:16>(v2948)
  t462 = extract<15:8>(v2948)
  t463 = extract<63:56>(v3152)
  t464 = extract<55:48>(v3152)
  t465 = extract<47:40>(v3152)
  t466 = extract<39:32>(v3152)
  t467 = extract<31:24>(v3152)
  t468 = extract<23:16>(v3152)
  t469 = extract<15:8>(v3152)
  t470 = extract<63:56>(v3148)
  t471 = extract<55:48>(v3148)
  t472 = extract<47:40>(v3148)
  t473 = extract<39:32>(v3148)
  t474 = extract<31:24>(v3148)
  t475 = extract<23:16>(v3148)
  t476 = extract<15:8>(v3148)
  t477 = (v3654 - v3661)
  t478 = ((v3676 == 1) ? 0x1 : 0x0)
  t479 = extract<31:0>(v3678)
  t480 = extract<63:56>(v3522)
  t481 = extract<55:48>(v3522)
  t482 = extract<47:40>(v3522)
  t483 = extract<39:32>(v3522)
  t484 = extract<31:24>(v3522)
  t485 = extract<23:16>(v3522)
  t486 = extract<15:8>(v3522)
  t487 = extract<63:56>(v3628)
  t488 = extract<55:48>(v3628)
  t489 = extract<47:40>(v3628)
  t490 = extract<39:32>(v3628)
  t491 = extract<31:24>(v3628)
  t492 = extract<23:16>(v3628)
  t493 = extract<15:8>(v3628)
  t494 = (v3749 - v3767)
  t495 = extract<31:0>(v3786)
  t496 = (v3860 - v3867)
  t497 = ((v3875 == 1) ? 0x1 : 0x0)
  t498 = extract<31:0>(v3879)
  t499 = (((v3782 == 1) ? 0x1 : 0x0) & ((v3676 == 1) ? 0x1 : 0x0))
  t500 = zext<?>(v3888)
  t501 = (v3889 & extract<31:0>(v3879))
  t502 = extract<63:56>(v3989)
  t503 = extract<55:48>(v3989)
  t504 = extract<47:40>(v3989)
  t505 = extract<39:32>(v3989)
  t506 = extract<31:24>(v3989)
  t507 = extract<23:16>(v3989)
  t508 = extract<15:8>(v3989)
  t509 = extract<63:56>(v4002)
  t510 = extract<55:48>(v4002)
  t511 = extract<47:40>(v4002)
  t512 = extract<39:32>(v4002)
  t513 = extract<31:24>(v4002)
  t514 = extract<23:16>(v4002)
  t515 = extract<15:8>(v4002)
  t516 = extract<63:56>(v4028)
  t517 = extract<55:48>(v4028)
  t518 = extract<47:40>(v4028)
  t519 = extract<39:32>(v4028)
  t520 = extract<31:24>(v4028)
  t521 = extract<23:16>(v4028)
  t522 = extract<15:8>(v4028)
  t523 = extract<63:56>(v4260)
  t524 = extract<55:48>(v4260)
  t525 = extract<47:40>(v4260)
  t526 = extract<39:32>(v4260)
  t527 = extract<31:24>(v4260)
  t528 = extract<23:16>(v4260)
  t529 = extract<15:8>(v4260)
  t530 = extract<63:56>(v4664)
  t531 = extract<55:48>(v4664)
  t532 = extract<47:40>(v4664)
  t533 = extract<39:32>(v4664)
  t534 = extract<31:24>(v4664)
  t535 = extract<23:16>(v4664)
  t536 = extract<15:8>(v4664)
  t537 = (v4757 - v4764)
  t538 = (extract<31:0>(v4776) & extract<31:0>(v4706))
  t539 = extract<63:56>(v4779)
  t540 = extract<55:48>(v4779)
  t541 = extract<47:40>(v4779)
  t542 = extract<39:32>(v4779)
  t543 = extract<31:24>(v4778)
  t544 = extract<23:16>(v4778)
  t545 = extract<15:8>(v4778)
  t546 = extract<31:0>((v4839 + v4824))
  t547 = (v4841 & 0xfffffff)
  t548 = (0xfdd3000 - v4844)
  t549 = (extract<31:0>(v4856) + extract<31:0>(v4896))
  t550 = (0xf2bb1d00 + v4898)
  t551 = (v4907 & 0xfffffff)
  t552 = (0x2bb1d00 - v4956)
  t553 = (v4898 & 0xfffffff)
  t554 = ((((((~(v4890) & ~(v4894)) == 1) ? 0x1 : 0x0) & ((v4979 == 1) ? 0x1 : 0x0)) | (((~(v4966) & ~(v4970)) == 1) ? 0x1 : 0x0)) + (0x4f + extract<7:0>(v4934)))
  t555 = zext<?>(v5005)
  t556 = extract<63:56>(v5140)
  t557 = extract<55:48>(v5140)
  t558 = extract<47:40>(v5140)
  t559 = extract<39:32>(v5140)
  t560 = extract<31:24>(v5140)
  t561 = extract<23:16>(v5140)
  t562 = extract<15:8>(v5140)
  t563 = extract<63:56>(v5038)
  t564 = extract<55:48>(v5038)
  t565 = extract<47:40>(v5038)
  t566 = extract<39:32>(v5038)
  t567 = extract<31:24>(v5038)
  t568 = extract<23:16>(v5038)
  t569 = extract<15:8>(v5038)
  t570 = (v5388 - v5395)
  t571 = (extract<31:0>(v5407) & extract<31:0>(v5335))
  t572 = extract<63:56>(v5410)
  t573 = extract<55:48>(v5410)
  t574 = extract<47:40>(v5410)
  t575 = extract<39:32>(v5410)
  t576 = extract<31:24>(v5409)
  t577 = extract<23:16>(v5409)
  t578 = extract<15:8>(v5409)
  t579 = extract<63:56>(v5929)
  t580 = extract<55:48>(v5929)
  t581 = extract<47:40>(v5929)
  t582 = extract<39:32>(v5929)
  t583 = extract<31:24>(v5929)
  t584 = extract<23:16>(v5929)
  t585 = extract<15:8>(v5929)
  t586 = (0x1 & extract<31:0>(v3678))
  t587 = (extract<31:0>(v6007) & extract<31:0>(v3879))
  t588 = (v6009 & v5997)
  t589 = extract<63:56>(v6018)
  t590 = extract<55:48>(v6018)
  t591 = extract<47:40>(v6018)
  t592 = extract<39:32>(v6018)
  t593 = extract<31:24>(v6017)
  t594 = extract<23:16>(v6017)
  t595 = extract<15:8>(v6017)
  t596 = extract<63:56>(v6574)
  t597 = extract<55:48>(v6574)
  t598 = extract<47:40>(v6574)
  t599 = extract<39:32>(v6574)
  t600 = extract<31:24>(v6574)
  t601 = extract<23:16>(v6574)
  t602 = extract<15:8>(v6574)
  t603 = extract<63:56>(v6956)
  t604 = extract<55:48>(v6956)
  t605 = extract<47:40>(v6956)
  t606 = extract<39:32>(v6956)
  t607 = extract<31:24>(v6956)
  t608 = extract<23:16>(v6956)
  t609 = extract<15:8>(v6956)
  t610 = extract<31:0>(v7359)
  t611 = (v7367 & 0xfffffff)
  t612 = extract<31:0>((v7380 + v7359))
  t613 = (v7382 & 0xfffffff)
  t614 = extract<31:0>(v7404)
  t615 = (v7411 & 0xfffffff)
  t616 = (v7372 - v7385)
  t617 = (0x7fff0 + extract<31:0>(v7437))
  t618 = (extract<31:0>(v7404) + v7439)
  t619 = (0xfffffff & v7448)
  t620 = (v7414 - v7457)
  t621 = extract<63:56>(v7511)
  t622 = extract<55:48>(v7511)
  t623 = extract<47:40>(v7511)
  t624 = extract<39:32>(v7511)
  t625 = extract<31:24>(v7511)
  t626 = extract<23:16>(v7511)
  t627 = extract<15:8>(v7511)
  t628 = extract<63:56>(v6699)
  t629 = extract<55:48>(v6699)
  t630 = extract<47:40>(v6699)
  t631 = extract<39:32>(v6699)
  t632 = extract<31:24>(v6699)
  t633 = extract<23:16>(v6699)
  t634 = extract<15:8>(v6699)
  t635 = extract<63:56>(v7535)
  t636 = extract<55:48>(v7535)
  t637 = extract<47:40>(v7535)
  t638 = extract<39:32>(v7535)
  t639 = extract<31:24>(v7535)
  t640 = extract<23:16>(v7535)
  t641 = extract<15:8>(v7535)
  t642 = extract<63:56>(v7048)
  t643 = extract<55:48>(v7048)
  t644 = extract<47:40>(v7048)
  t645 = extract<39:32>(v7048)
  t646 = extract<31:24>(v7048)
  t647 = extract<23:16>(v7048)
  t648 = extract<15:8>(v7048)
  t649 = extract<63:56>(v7128)
  t650 = extract<55:48>(v7128)
  t651 = extract<47:40>(v7128)
  t652 = extract<39:32>(v7128)
  t653 = extract<31:24>(v7128)
  t654 = extract<23:16>(v7128)
  t655 = extract<15:8>(v7128)
  t656 = extract<63:56>(v7273)
  t657 = extract<55:48>(v7273)
  t658 = extract<47:40>(v7273)
  t659 = extract<39:32>(v7273)
  t660 = extract<31:24>(v7273)
  t661 = extract<23:16>(v7273)
  t662 = extract<15:8>(v7273)
  t663 = (v7439 & 0xfffffff)
  t664 = ((((((~(v7431) & ~(v7435)) == 1) ? 0x1 : 0x0) & ((v7590 == 1) ? 0x1 : 0x0)) | (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7493))
  t665 = zext<?>(v7625)
  t666 = extract<63:56>(v7869)
  t667 = extract<55:48>(v7869)
  t668 = extract<47:40>(v7869)
  t669 = extract<39:32>(v7869)
  t670 = extract<31:24>(v7869)
  t671 = extract<23:16>(v7869)
  t672 = extract<15:8>(v7869)
  t673 = extract<63:56>(v7987)
  t674 = extract<55:48>(v7987)
  t675 = extract<47:40>(v7987)
  t676 = extract<39:32>(v7987)
  t677 = extract<31:24>(v7987)
  t678 = extract<23:16>(v7987)
  t679 = extract<15:8>(v7987)
  t680 = extract<63:56>(v8165)
  t681 = extract<55:48>(v8165)
  t682 = extract<47:40>(v8165)
  t683 = extract<39:32>(v8165)
  t684 = extract<31:24>(v8165)
  t685 = extract<23:16>(v8165)
  t686 = extract<15:8>(v8165)
  t687 = extract<63:56>(v8272)
  t688 = extract<55:48>(v8272)
  t689 = extract<47:40>(v8272)
  t690 = extract<39:32>(v8272)
  t691 = extract<31:24>(v8272)
  t692 = extract<23:16>(v8272)
  t693 = extract<15:8>(v8272)
  t694 = extract<63:56>(v8304)
  t695 = extract<55:48>(v8304)
  t696 = extract<47:40>(v8304)
  t697 = extract<39:32>(v8304)
  t698 = extract<31:24>(v8304)
  t699 = extract<23:16>(v8304)
  t700 = extract<15:8>(v8304)
  t701 = extract<63:56>(v8497)
  t702 = extract<55:48>(v8497)
  t703 = extract<47:40>(v8497)
  t704 = extract<39:32>(v8497)
  t705 = extract<31:24>(v8497)
  t706 = extract<23:16>(v8497)
  t707 = extract<15:8>(v8497)
  t708 = extract<63:56>(v8501)
  t709 = extract<55:48>(v8501)
  t710 = extract<47:40>(v8501)
  t711 = extract<39:32>(v8501)
  t712 = extract<31:24>(v8501)
  t713 = extract<23:16>(v8501)
  t714 = extract<15:8>(v8501)
  t715 = extract<63:56>(v8517)
  t716 = extract<55:48>(v8517)
  t717 = extract<47:40>(v8517)
  t718 = extract<39:32>(v8517)
  t719 = extract<31:24>(v8517)
  t720 = extract<23:16>(v8517)
  t721 = extract<15:8>(v8517)
  t722 = extract<63:56>(v8475)
  t723 = extract<55:48>(v8475)
  t724 = extract<47:40>(v8475)
  t725 = extract<39:32>(v8475)
  t726 = extract<31:24>(v8475)
  t727 = extract<23:16>(v8475)
  t728 = extract<15:8>(v8475)
  t729 = extract<63:56>(v8509)
  t730 = extract<55:48>(v8509)
  t731 = extract<47:40>(v8509)
  t732 = extract<39:32>(v8509)
  t733 = extract<31:24>(v8509)
  t734 = extract<23:16>(v8509)
  t735 = extract<15:8>(v8509)
  t736 = extract<31:0>(v8691)
  t737 = (v8715 & 0x7f)
  t738 = extract<7:0>(v8726)
  t739 = (0x2 * extract<7:0>(v8726))
  t740 = (0x3 * extract<7:0>(v8726))
  t741 = (0x4 * extract<7:0>(v8726))
  t742 = (0x5 * extract<7:0>(v8726))
  t743 = (0x6 * extract<7:0>(v8726))
  t744 = (0x7 * extract<7:0>(v8726))
  t745 = (0x8 * extract<7:0>(v8726))
  t746 = (0x9 * extract<7:0>(v8726))
  t747 = (0xa * extract<7:0>(v8726))
  t748 = (0xb * extract<7:0>(v8726))
  t749 = (0xc * extract<7:0>(v8726))
  t750 = (0xd * extract<7:0>(v8726))
  t751 = (0xe * extract<7:0>(v8726))
  t752 = (0xf * extract<7:0>(v8726))
  t753 = (0x10 * extract<7:0>(v8726))
  t754 = (0x11 * extract<7:0>(v8726))
  t755 = (0x12 * extract<7:0>(v8726))
  t756 = (0x13 * extract<7:0>(v8726))
  t757 = (0x14 * extract<7:0>(v8726))
  t758 = (0x15 * extract<7:0>(v8726))
  t759 = (0x16 * extract<7:0>(v8726))
  t760 = (0x17 * extract<7:0>(v8726))
  t761 = (0x18 * extract<7:0>(v8726))
  t762 = (0x19 * extract<7:0>(v8726))
  t763 = (0x1a * extract<7:0>(v8726))
  t764 = (0x1b * extract<7:0>(v8726))
  t765 = (0x1c * extract<7:0>(v8726))
  t766 = (0x1d * extract<7:0>(v8726))
  t767 = (0x1e * extract<7:0>(v8726))
  t768 = (0x1f * extract<7:0>(v8726))
  t769 = (0x20 * extract<7:0>(v8726))
  t770 = (0x21 * extract<7:0>(v8726))
  t771 = (0x22 * extract<7:0>(v8726))
  t772 = (0x23 * extract<7:0>(v8726))
  t773 = (0x24 * extract<7:0>(v8726))
  t774 = (0x25 * extract<7:0>(v8726))
  t775 = (0x26 * extract<7:0>(v8726))
  t776 = (0x27 * extract<7:0>(v8726))
  t777 = (0x28 * extract<7:0>(v8726))
  t778 = (0x29 * extract<7:0>(v8726))
  t779 = (0x2a * extract<7:0>(v8726))
  t780 = (0x2b * extract<7:0>(v8726))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18161fd01: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ef87c5: mov rbp, rsp
    rbp = v2770;

    // 0x180ef87cf: mov r14, r12
    r14 = v2673;

    // 0x180ef87d2: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180ef87e1: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180ef87fb: mov rsi, rcx
    rsi = v2826;

    // 0x180ef8816: mov rcx, rdx
    rcx = v2794;

    // 0x180ef8858: mov rdx, qword ptr [r14 + 0x78]
    rdx = v2048;

    // 0x180ef885c: add rdx, rcx
    rdx = t1;

    // 0x180ef8863: mov rdx, qword ptr [r14 + 0x80]
    rdx = v2049;

    // 0x180ef886a: add rdx, rcx
    rdx = t2;

    // 0x180ef88a6: mov rax, qword ptr [r14 + 0x170]
    rax = v2411;

    // 0x180ef88c1: mov rdi, rcx
    rdi = v3040;

    // 0x180ef88c4: mov r11, rcx
    r11 = v3040;

    // 0x180ef88c7: xor rdi, rdx
    rdi = v3042;

    // 0x180ef88ce: mov rcx, rdi
    rcx = v3055;

    // 0x180ef88d5: mov rsi, rdi
    rsi = v3055;

    // 0x180ef88e9: mov r9, r11
    r9 = v3046;

    // 0x180ef88ec: mov rax, r11
    rax = v3046;

    // 0x180ef88ef: xor r9, r8
    r9 = v3084;

    // 0x180ef88f6: mov rcx, r9
    rcx = v3097;

    // 0x180ef88fd: mov r11, r9
    r11 = v3097;

    // 0x180ef8915: mov rbx, qword ptr [r14 + 0xf0]
    rbx = v2247;

    // 0x180ef891c: mov rcx, rbx
    rcx = v3148;

    // 0x180ef891f: sub rcx, r12
    rcx = t3;

    // 0x180ef894a: mov r8, rax
    r8 = v3088;

    // 0x180ef8951: xor r8, rsi
    r8 = v3207;

    // 0x180ef8958: mov rcx, r8
    rcx = v3229;

    // 0x180ef895f: mov r9, r8
    r9 = v3229;

    // 0x180ef89a2: mov rdi, rax
    rdi = v3088;

    // 0x180ef89a5: xor rdi, rsi
    rdi = v3327;

    // 0x180ef89ac: mov rcx, rdi
    rcx = v3338;

    // 0x180ef89b3: mov r8, rdi
    r8 = v3338;

    // 0x180ef89ea: mov rdx, r10
    rdx = v2807;

    // 0x180ef8a15: lea rcx, [rsi + rbx]
    rcx = t4;

    // 0x180ef8a19: neg rcx
    rcx = t5;

    // 0x180ef8a1c: lea r9, [rcx + rbp]
    r9 = t6;

    // 0x180ef8a20: add r9, -0x158
    r9 = t7;

    // 0x180ef8a39: add rdi, rbx
    rdi = t8;

    // 0x180ef8a46: mov rbx, rdi
    rbx = v3510;

    // 0x180ef8a49: mov r11, rdi
    r11 = v3510;

    // 0x180ef8a4c: xor rbx, r10
    rbx = t9;

    // 0x180ef8a4f: imul rbx, r10
    rbx = t10;

    // 0x180ef8a53: mov rcx, rbx
    rcx = v3531;

    // 0x180ef8a56: shr rcx, 0x3c
    rcx = t11;

    // 0x180ef8a5a: mov r8, rbx
    r8 = v3531;

    // 0x180ef8a5d: shr r8, 0x20
    r8 = t12;

    // 0x180ef8a61: shr r8, cl
    r8 = t13;

    // 0x180ef8a6e: add rdi, r9
    rdi = t14;

    // 0x180ef8a71: xor r8, rbx
    r8 = t15;

    // 0x180ef8a74: imul r8, r10
    r8 = t16;

    // 0x180ef8a82: mov r10, r11
    r10 = v3522;

    // 0x180ef8a85: xor r10, r9
    r10 = t17;

    // 0x180ef8a88: imul r10, r9
    r10 = t18;

    // 0x180ef8a8c: mov rcx, r10
    rcx = v3592;

    // 0x180ef8a8f: shr rcx, 0x3c
    rcx = t19;

    // 0x180ef8a93: mov r12, r10
    r12 = v3592;

    // 0x180ef8a96: shr r12, 0x20
    r12 = t20;

    // 0x180ef8a9a: shr r12, cl
    r12 = t21;

    // 0x180ef8a9d: xor r12, r10
    r12 = t22;

    // 0x180ef8aa0: imul r12, r9
    r12 = t23;

    // 0x180ef8aa9: mov r13, rcx
    r13 = v3634;

    // 0x180ef8ab3: xor r8, r12
    r8 = t24;

    // 0x180ef8ac5: sete al
    rax = t25;

    // 0x180ef8ad5: mov r9, r11
    r9 = v3522;

    // 0x180ef8adf: xor r9, r8
    r9 = t26;

    // 0x180ef8ae2: imul r9, r8
    r9 = t27;

    // 0x180ef8ae6: mov rcx, r9
    rcx = v3709;

    // 0x180ef8ae9: shr rcx, 0x3c
    rcx = t28;

    // 0x180ef8aed: mov r10, r9
    r10 = v3709;

    // 0x180ef8af0: shr r10, 0x20
    r10 = t29;

    // 0x180ef8af4: shr r10, cl
    r10 = t30;

    // 0x180ef8af7: xor r10, r9
    r10 = t31;

    // 0x180ef8afa: imul r10, r8
    r10 = t32;

    // 0x180ef8afe: xor r10, r12
    r10 = t33;

    // 0x180ef8b15: sete r8b
    r8 = t34;

    // 0x180ef8b19: mov rbx, r8
    rbx = v3784;

    // 0x180ef8b2a: mov r9, r11
    r9 = v3522;

    // 0x180ef8b2d: xor r9, r8
    r9 = t35;

    // 0x180ef8b30: imul r9, r8
    r9 = t36;

    // 0x180ef8b34: mov rcx, r9
    rcx = v3810;

    // 0x180ef8b37: shr rcx, 0x3c
    rcx = t37;

    // 0x180ef8b3b: mov r10, r9
    r10 = v3810;

    // 0x180ef8b3e: shr r10, 0x20
    r10 = t38;

    // 0x180ef8b42: shr r10, cl
    r10 = t39;

    // 0x180ef8b45: xor r10, r9
    r10 = t40;

    // 0x180ef8b48: imul r10, r8
    r10 = t41;

    // 0x180ef8b4c: mov ecx, ebx
    rcx = t42;

    // 0x180ef8b4e: and cl, al
    rcx = t43;

    // 0x180ef8b50: xor r10, r12
    r10 = t44;

    // 0x180ef8b65: sete al
    rax = t45;

    // 0x180ef8b6b: movzx ecx, cl
    rcx = t46;

    // 0x180ef8b6e: and ecx, eax
    rcx = t47;

    // 0x180ef8b70: imul rcx, rdi
    rcx = t48;

    // 0x180ef8b81: add r9, rcx
    r9 = t49;

    // 0x180ef8b84: imul r9, r13
    r9 = v3914;

    // 0x180ef8b88: add r9, qword ptr [rbp - 0x20]
    r9 = t50;

    // 0x180ef8bb7: mov r13, r14
    r13 = v2792;

    // 0x180ef8bba: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x180ef8bc1: mov rcx, qword ptr [r14 + 8]
    rcx = v2059;

    // 0x180ef8bcc: mov rcx, qword ptr [r14 + 0x38]
    rcx = v2050;

    // 0x180ef8bd7: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2234;

    // 0x180ef8be2: mov rax, qword ptr [r14 + 0xb8]
    rax = v2054;

    // 0x180ef8bed: mov rsi, qword ptr [r14 + 0x178]
    rsi = v2057;

    // 0x180ef8c09: mov r8, rdx
    r8 = v4045;

    // 0x180ef8c0c: xor r8, rdi
    r8 = v4047;

    // 0x180ef8c13: mov rcx, r8
    rcx = v4058;

    // 0x180ef8c1a: mov r10, r8
    r10 = v4058;

    // 0x180ef8c27: mov r14, r10
    r14 = v4087;

    // 0x180ef8c34: mov r15, rdx
    r15 = v4045;

    // 0x180ef8c37: xor r15, r10
    r15 = v4096;

    // 0x180ef8c3e: mov rcx, r15
    rcx = v4107;

    // 0x180ef8c45: mov r8, r15
    r8 = v4107;

    // 0x180ef8c6e: mov r10, rdx
    r10 = v4045;

    // 0x180ef8c71: xor r10, rax
    r10 = v4158;

    // 0x180ef8c78: mov rcx, r10
    rcx = v4180;

    // 0x180ef8c7f: mov r15, r10
    r15 = v4180;

    // 0x180ef8ca0: mov rdi, r14
    rdi = v4136;

    // 0x180ef8cb7: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3014;

    // 0x180ef8cbe: imul r9, r14
    r9 = v3926;

    // 0x180ef8ccb: or r8, rcx
    r8 = v4211;

    // 0x180ef8cdb: xor rdx, r8
    rdx = v4299;

    // 0x180ef8ce2: mov rcx, rdx
    rcx = v4308;

    // 0x180ef8ce9: mov r15, rdx
    r15 = v4308;

    // 0x180ef8d14: mov rax, rcx
    rax = v4369;

    // 0x180ef8d28: mov r10, rsi
    r10 = v4041;

    // 0x180ef8d2b: xor r10, r8
    r10 = t51;

    // 0x180ef8d2e: imul r10, r8
    r10 = t52;

    // 0x180ef8d32: mov rcx, r10
    rcx = v4400;

    // 0x180ef8d35: shr rcx, 0x3c
    rcx = t53;

    // 0x180ef8d39: mov rdx, r10
    rdx = v4400;

    // 0x180ef8d3c: shr rdx, 0x20
    rdx = t54;

    // 0x180ef8d40: shr rdx, cl
    rdx = t55;

    // 0x180ef8d43: imul rbx, rax
    rbx = v3966;

    // 0x180ef8d4a: xor rdx, r10
    rdx = t56;

    // 0x180ef8d4d: imul rdx, r8
    rdx = t57;

    // 0x180ef8d5b: mov r8, rsi
    r8 = v4041;

    // 0x180ef8d5e: xor r8, rdi
    r8 = t58;

    // 0x180ef8d61: imul r8, rdi
    r8 = t59;

    // 0x180ef8d65: mov rcx, r8
    rcx = v4463;

    // 0x180ef8d68: shr rcx, 0x3c
    rcx = t60;

    // 0x180ef8d6c: mov rax, r8
    rax = v4463;

    // 0x180ef8d6f: shr rax, 0x20
    rax = t61;

    // 0x180ef8d73: shr rax, cl
    rax = t62;

    // 0x180ef8d80: mov r15, rsi
    r15 = v4041;

    // 0x180ef8d83: xor r15, r10
    r15 = t63;

    // 0x180ef8d86: imul r15, r10
    r15 = t64;

    // 0x180ef8d8a: mov rcx, r15
    rcx = v4503;

    // 0x180ef8d8d: shr rcx, 0x3c
    rcx = t65;

    // 0x180ef8d98: mov r12, r15
    r12 = v4503;

    // 0x180ef8d9b: shr r12, 0x20
    r12 = t66;

    // 0x180ef8d9f: shr r12, cl
    r12 = t67;

    // 0x180ef8da2: xor rax, r8
    rax = t68;

    // 0x180ef8da5: imul rax, rdi
    rax = t69;

    // 0x180ef8da9: mov rdi, rax
    rdi = v4550;

    // 0x180ef8dac: xor r12, r15
    r12 = t70;

    // 0x180ef8daf: imul r12, r10
    r12 = t71;

    // 0x180ef8db3: xor r12, rdx
    r12 = t72;

    // 0x180ef8dc0: xor r8, r12
    r8 = t73;

    // 0x180ef8dcd: mov r10, rsi
    r10 = v4041;

    // 0x180ef8dd0: xor r10, rax
    r10 = t74;

    // 0x180ef8dd3: imul r10, rax
    r10 = t75;

    // 0x180ef8dd7: mov rcx, r10
    rcx = v4594;

    // 0x180ef8dda: shr rcx, 0x3c
    rcx = t76;

    // 0x180ef8dde: mov r15, r10
    r15 = v4594;

    // 0x180ef8de1: shr r15, 0x20
    r15 = t77;

    // 0x180ef8de5: shr r15, cl
    r15 = t78;

    // 0x180ef8de8: xor r15, r10
    r15 = t79;

    // 0x180ef8deb: imul r15, rax
    r15 = t80;

    // 0x180ef8def: xor r15, rdx
    r15 = t81;

    // 0x180ef8dfc: xor rcx, r15
    rcx = t82;

    // 0x180ef8dff: sub rbx, r9
    rbx = t83;

    // 0x180ef8e07: mov rax, rdi
    rax = v4554;

    // 0x180ef8e0a: xor rax, rdx
    rax = t84;

    // 0x180ef8e1e: add rdi, rax
    rdi = t85;

    // 0x180ef8e24: or rcx, r8
    rcx = t86;

    // 0x180ef8e27: sete r10b
    r10 = t87;

    // 0x180ef8e35: xor rsi, r8
    rsi = t88;

    // 0x180ef8e38: imul rsi, r8
    rsi = t89;

    // 0x180ef8e3c: mov rcx, rsi
    rcx = v4717;

    // 0x180ef8e3f: shr rcx, 0x3c
    rcx = t90;

    // 0x180ef8e43: mov r15, rsi
    r15 = v4717;

    // 0x180ef8e46: shr r15, 0x20
    r15 = t91;

    // 0x180ef8e4a: shr r15, cl
    r15 = t92;

    // 0x180ef8e4d: xor r15, rsi
    r15 = t93;

    // 0x180ef8e50: imul r15, r8
    r15 = t94;

    // 0x180ef8e54: xor r15, rdx
    r15 = t95;

    // 0x180ef8e69: sete al
    rax = t96;

    // 0x180ef8e6c: and eax, r10d
    rax = t97;

    // 0x180ef8e6f: mov rdx, rax
    rdx = v4779;

    // 0x180ef8e83: mov r11, qword ptr [rbp - 8]
    r11 = v2807;

    // 0x180ef8e97: imul rdi, rdx
    rdi = t98;

    // 0x180ef8eae: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4028;

    // 0x180ef8eb2: lea r15d, [rcx + rax]
    r15 = t99;

    // 0x180ef8eb6: and r15d, edx
    r15 = t100;

    // 0x180ef8eb9: mov rsi, rcx
    rsi = v4839;

    // 0x180ef8ebc: mov r9, rcx
    r9 = v4839;

    // 0x180ef8ebf: shr rsi, 0x1c
    rsi = t101;

    // 0x180ef8ec3: mov r10, rax
    r10 = v4824;

    // 0x180ef8ed5: seta cl
    rcx = t102;

    // 0x180ef8ed8: add esi, ecx
    rsi = t103;

    // 0x180ef8eda: add r10d, esi
    r10 = t104;

    // 0x180ef8edd: mov r8d, r10d
    r8 = t104;

    // 0x180ef8ee0: shl r10, 0x1c
    r10 = t105;

    // 0x180ef8ee4: or r15, r10
    r15 = t106;

    // 0x180ef8ee7: mov r10, r9
    r10 = v4854;

    // 0x180ef8eea: shr r10, 0x38
    r10 = t107;

    // 0x180ef8ef2: add al, r10b
    rax = t108;

    // 0x180ef8ef5: and r8d, edx
    r8 = t109;

    // 0x180ef8efb: seta r8b
    r8 = t110;

    // 0x180ef8f05: sete sil
    rsi = t111;

    // 0x180ef8f09: and cl, sil
    rcx = t112;

    // 0x180ef8f0c: or cl, r8b
    rcx = t113;

    // 0x180ef8f0f: add cl, al
    rcx = t114;

    // 0x180ef8f11: movzx eax, cl
    rax = t115;

    // 0x180ef8f14: shl rax, 0x38
    rax = t116;

    // 0x180ef8f22: mov rdx, r15
    rdx = v4925;

    // 0x180ef8f25: and rdx, rcx
    rdx = t117;

    // 0x180ef8f28: or rdx, rax
    rdx = t118;

    // 0x180ef8f35: mov rsi, rdx
    rsi = v5027;

    // 0x180ef8f38: mov r9, rdx
    r9 = v5027;

    // 0x180ef8f3b: xor rsi, rax
    rsi = t119;

    // 0x180ef8f3e: imul rsi, rax
    rsi = t120;

    // 0x180ef8f42: mov rcx, rsi
    rcx = v5047;

    // 0x180ef8f45: shr rcx, 0x3c
    rcx = t121;

    // 0x180ef8f49: mov rdx, rsi
    rdx = v5047;

    // 0x180ef8f4c: shr rdx, 0x20
    rdx = t122;

    // 0x180ef8f50: shr rdx, cl
    rdx = t123;

    // 0x180ef8f53: xor rdx, rsi
    rdx = t124;

    // 0x180ef8f56: imul rdx, rax
    rdx = t125;

    // 0x180ef8f64: mov r8, r9
    r8 = v5038;

    // 0x180ef8f67: xor r8, rax
    r8 = t126;

    // 0x180ef8f6a: imul r8, rax
    r8 = t127;

    // 0x180ef8f6e: mov rcx, r8
    rcx = v5098;

    // 0x180ef8f71: shr rcx, 0x3c
    rcx = t128;

    // 0x180ef8f75: mov rsi, r8
    rsi = v5098;

    // 0x180ef8f78: shr rsi, 0x20
    rsi = t129;

    // 0x180ef8f7c: shr rsi, cl
    rsi = t130;

    // 0x180ef8f7f: xor rsi, r8
    rsi = t131;

    // 0x180ef8f82: imul rsi, rax
    rsi = t132;

    // 0x180ef8f86: mov rcx, rdx
    rcx = v5083;

    // 0x180ef8f89: xor rcx, rsi
    rcx = t133;

    // 0x180ef8f93: sub rcx, rdi
    rcx = t134;

    // 0x180ef8fa0: add rax, rcx
    rax = t135;

    // 0x180ef8fad: mov r10, r9
    r10 = v5038;

    // 0x180ef8fb0: xor r10, r8
    r10 = t136;

    // 0x180ef8fb3: imul r10, r8
    r10 = t137;

    // 0x180ef8fb7: mov rcx, r10
    rcx = v5187;

    // 0x180ef8fba: shr rcx, 0x3c
    rcx = t138;

    // 0x180ef8fbe: mov r12, r10
    r12 = v5187;

    // 0x180ef8fc1: shr r12, 0x20
    r12 = t139;

    // 0x180ef8fc5: shr r12, cl
    r12 = t140;

    // 0x180ef8fc8: xor r12, r10
    r12 = t141;

    // 0x180ef8fcb: imul r12, r8
    r12 = t142;

    // 0x180ef8fcf: xor r12, rsi
    r12 = t143;

    // 0x180ef8fdc: xor r8, r12
    r8 = t144;

    // 0x180ef8fe9: mov r12, r9
    r12 = v5038;

    // 0x180ef8ff3: xor r12, r10
    r12 = t145;

    // 0x180ef8ff6: imul r12, r10
    r12 = t146;

    // 0x180ef8ffa: mov rcx, r12
    rcx = v5265;

    // 0x180ef8ffd: shr rcx, 0x3c
    rcx = t147;

    // 0x180ef9001: mov r13, r12
    r13 = v5265;

    // 0x180ef9004: shr r13, 0x20
    r13 = t148;

    // 0x180ef9008: shr r13, cl
    r13 = t149;

    // 0x180ef900b: xor r13, r12
    r13 = t150;

    // 0x180ef900e: imul r13, r10
    r13 = t151;

    // 0x180ef9012: xor r13, rsi
    r13 = t152;

    // 0x180ef901f: xor rcx, r13
    rcx = t153;

    // 0x180ef9025: or rcx, r8
    rcx = t154;

    // 0x180ef9028: sete r10b
    r10 = t155;

    // 0x180ef9036: mov r12, r9
    r12 = v5038;

    // 0x180ef9039: xor r12, r8
    r12 = t156;

    // 0x180ef903c: imul r12, r8
    r12 = t157;

    // 0x180ef9040: mov rcx, r12
    rcx = v5348;

    // 0x180ef9043: shr rcx, 0x3c
    rcx = t158;

    // 0x180ef9047: mov r13, r12
    r13 = v5348;

    // 0x180ef904a: shr r13, 0x20
    r13 = t159;

    // 0x180ef904e: shr r13, cl
    r13 = t160;

    // 0x180ef9051: xor r13, r12
    r13 = t161;

    // 0x180ef9054: imul r13, r8
    r13 = t162;

    // 0x180ef9058: xor r13, rsi
    r13 = t163;

    // 0x180ef906d: sete cl
    rcx = t164;

    // 0x180ef9070: and ecx, r10d
    rcx = t165;

    // 0x180ef907a: imul rax, rcx
    rax = t166;

    // 0x180ef907e: add rax, rdi
    rax = t167;

    // 0x180ef908b: mov r10, qword ptr [rbp - 0x88]
    r10 = v3027;

    // 0x180ef9092: mov r8, r10
    r8 = v5442;

    // 0x180ef9095: xor r8, rsi
    r8 = v5440;

    // 0x180ef909c: mov rcx, r8
    rcx = v5453;

    // 0x180ef90a3: mov rdx, r8
    rdx = v5453;

    // 0x180ef90ba: mov r12, r10
    r12 = v5442;

    // 0x180ef90bd: mov rdi, r10
    rdi = v5442;

    // 0x180ef90c0: xor r12, r8
    r12 = v5489;

    // 0x180ef90c7: mov rcx, r12
    rcx = v5502;

    // 0x180ef90ce: mov r10, r12
    r10 = v5502;

    // 0x180ef90f0: mov r8, rdi
    r8 = v5493;

    // 0x180ef90f3: xor r8, rsi
    r8 = v5553;

    // 0x180ef90fa: mov rcx, r8
    rcx = v5564;

    // 0x180ef9101: mov r12, r8
    r12 = v5564;

    // 0x180ef913c: mov r10, rdi
    r10 = v5493;

    // 0x180ef913f: xor r10, r8
    r10 = v5636;

    // 0x180ef9146: mov rcx, r10
    rcx = v5647;

    // 0x180ef914d: mov r12, r10
    r12 = v5647;

    // 0x180ef916e: mov r15, r14
    r15 = v4258;

    // 0x180ef9174: mov r10, r11
    r10 = v4801;

    // 0x180ef9184: sub rdx, rax
    rdx = t168;

    // 0x180ef918f: imul rdx, rdi
    rdx = v5718;

    // 0x180ef91a2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4260;

    // 0x180ef91a6: lea r8, [rsi + rcx]
    r8 = t169;

    // 0x180ef91ae: mov r12, rdi
    r12 = v5770;

    // 0x180ef91c3: mov r9, qword ptr [rbp - 0x28]
    r9 = v3088;

    // 0x180ef91c7: xor r9, rsi
    r9 = v5783;

    // 0x180ef91ce: mov rcx, r9
    rcx = v5794;

    // 0x180ef91d5: mov rdi, r9
    rdi = v5794;

    // 0x180ef91ed: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3522;

    // 0x180ef91f4: xor r11, r8
    r11 = t170;

    // 0x180ef91f7: imul r11, r8
    r11 = t171;

    // 0x180ef91fb: mov rcx, r11
    rcx = v5836;

    // 0x180ef91fe: shr rcx, 0x3c
    rcx = t172;

    // 0x180ef9202: mov rbx, r11
    rbx = v5836;

    // 0x180ef9205: shr rbx, 0x20
    rbx = t173;

    // 0x180ef9209: shr rbx, cl
    rbx = t174;

    // 0x180ef9216: xor rbx, r11
    rbx = t175;

    // 0x180ef9219: imul rbx, r8
    rbx = t176;

    // 0x180ef921d: xor rbx, qword ptr [rbp - 0x40]
    rbx = t177;

    // 0x180ef9238: add rbx, rdi
    rbx = t178;

    // 0x180ef923f: sub rdi, rax
    rdi = t179;

    // 0x180ef9242: sub rdi, rdx
    rdi = t180;

    // 0x180ef924f: add rsi, rdi
    rsi = t181;

    // 0x180ef9252: mov rcx, r15
    rcx = v5703;

    // 0x180ef925e: and ecx, dword ptr [rbp - 0x68]
    rcx = t182;

    // 0x180ef9261: mov rdi, rcx
    rdi = v5998;

    // 0x180ef9264: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3784;

    // 0x180ef9268: and ecx, dword ptr [rbp - 0x64]
    rcx = t183;

    // 0x180ef926b: and ecx, edi
    rcx = t184;

    // 0x180ef926d: mov rdi, rcx
    rdi = v6018;

    // 0x180ef9274: imul rsi, r12
    rsi = v5966;

    // 0x180ef9278: mov rcx, rbx
    rcx = v5929;

    // 0x180ef927b: sub rcx, rax
    rcx = t185;

    // 0x180ef927e: sub rcx, rdx
    rcx = t186;

    // 0x180ef9281: sub rcx, rsi
    rcx = t187;

    // 0x180ef928e: add r11, rcx
    r11 = t188;

    // 0x180ef9291: imul r11, rdi
    r11 = t189;

    // 0x180ef9295: lea r15, [rdx + rsi]
    r15 = t190;

    // 0x180ef9299: lea rcx, [r15 + rax]
    rcx = t191;

    // 0x180ef929d: add rcx, r11
    rcx = t192;

    // 0x180ef92aa: sub rbx, rcx
    rbx = t193;

    // 0x180ef92b7: mov rdi, r14
    rdi = v5823;

    // 0x180ef92ba: mov r8, r14
    r8 = v5823;

    // 0x180ef92bd: xor r8, r9
    r8 = v6104;

    // 0x180ef92c4: mov rcx, r8
    rcx = v6117;

    // 0x180ef92cb: mov r14, r8
    r14 = v6117;

    // 0x180ef92e2: mov r10, rdi
    r10 = v6106;

    // 0x180ef92e5: xor r10, r13
    r10 = v6153;

    // 0x180ef92ec: mov rcx, r10
    rcx = v6164;

    // 0x180ef92f3: mov r8, r10
    r8 = v6164;

    // 0x180ef9315: mov r13, rdi
    r13 = v6106;

    // 0x180ef9318: xor r13, r9
    r13 = v6215;

    // 0x180ef931f: mov rcx, r13
    rcx = v6226;

    // 0x180ef9326: mov r10, r13
    r10 = v6226;

    // 0x180ef9361: mov r9, rdi
    r9 = v6106;

    // 0x180ef9364: xor r9, r8
    r9 = v6298;

    // 0x180ef936b: mov rcx, r9
    rcx = v6309;

    // 0x180ef9372: mov r10, r9
    r10 = v6309;

    // 0x180ef9393: mov r10, qword ptr [rbp - 0x10]
    r10 = v2826;

    // 0x180ef93bb: mov r13, rcx
    r13 = v6404;

    // 0x180ef93c8: mov r14, qword ptr [rbp - 0x108]
    r14 = v4045;

    // 0x180ef93cf: xor r14, r8
    r14 = v6413;

    // 0x180ef93d6: mov rcx, r14
    rcx = v6424;

    // 0x180ef93dd: mov r9, r14
    r9 = v6424;

    // 0x180ef93f8: sub r9, rax
    r9 = t194;

    // 0x180ef93fb: sub r9, rdx
    r9 = t195;

    // 0x180ef93fe: sub r9, rsi
    r9 = t196;

    // 0x180ef9401: sub r9, r11
    r9 = t197;

    // 0x180ef9404: sub r9, rbx
    r9 = v6502;

    // 0x180ef9411: add rcx, r9
    rcx = t198;

    // 0x180ef9414: add rax, qword ptr [rbp - 0x20]
    rax = t199;

    // 0x180ef9418: add rax, r15
    rax = t200;

    // 0x180ef941b: add rax, r11
    rax = t201;

    // 0x180ef941e: add rax, rbx
    rax = v6544;

    // 0x180ef942b: add rdx, rax
    rdx = t202;

    // 0x180ef9432: add rdx, rcx
    rdx = v6562;

    // 0x180ef9439: mov rax, qword ptr [rbp - 0x48]
    rax = v3394;

    // 0x180ef943d: or rax, qword ptr [rbp - 0x58]
    rax = v3187;

    // 0x180ef9441: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3989;

    // 0x180ef9448: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4002;

    // 0x180ef944f: sub rsi, rdx
    rsi = t203;

    // 0x180ef9455: or rax, qword ptr [rbp - 0x50]
    rax = v3289;

    // 0x180ef9461: or r14, qword ptr [rbp - 0xb0]
    r14 = v2984;

    // 0x180ef9468: mov rax, r13
    rax = v6453;

    // 0x180ef946b: mov rbx, r13
    rbx = v6453;

    // 0x180ef9472: mov r11, qword ptr [rbp - 0x18]
    r11 = v6376;

    // 0x180ef9476: or rax, r11
    rax = v6659;

    // 0x180ef947d: mov r15, qword ptr [rbp - 0x30]
    r15 = v6018;

    // 0x180ef9481: or r14, r15
    r14 = v6679;

    // 0x180ef9484: or r14, rax
    r14 = v6681;

    // 0x180ef9487: imul r14, rsi
    r14 = t204;

    // 0x180ef948b: add r14, rdx
    r14 = t205;

    // 0x180ef948e: mov rsi, rdi
    rsi = v6106;

    // 0x180ef94a9: mov r13, qword ptr [rbp - 0x90]
    r13 = v5410;

    // 0x180ef94b0: or r13, qword ptr [rbp - 0x78]
    r13 = t206;

    // 0x180ef94b4: mov rdi, r13
    rdi = v6733;

    // 0x180ef94b7: mov r10, qword ptr [rbp - 0x60]
    r10 = v2927;

    // 0x180ef94bb: imul rdi, r10
    rdi = t207;

    // 0x180ef94ce: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2906;

    // 0x180ef94d8: add rax, rsi
    rax = v6780;

    // 0x180ef94db: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2886;

    // 0x180ef94e2: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3936;

    // 0x180ef94fd: sub rax, rdi
    rax = t208;

    // 0x180ef9500: imul rax, r12
    rax = v6829;

    // 0x180ef9504: mov rsi, rcx
    rsi = v6810;

    // 0x180ef9507: sub rsi, rdi
    rsi = t209;

    // 0x180ef950a: lea rdx, [rdi + rax]
    rdx = t210;

    // 0x180ef950e: sub rsi, rax
    rsi = t211;

    // 0x180ef9511: mov rdi, r10
    rdi = v6742;

    // 0x180ef9514: sub rdi, rdx
    rdi = t212;

    // 0x180ef9517: mov rcx, rdi
    rcx = v6863;

    // 0x180ef951a: imul rcx, r15
    rcx = t213;

    // 0x180ef951e: sub rsi, rcx
    rsi = t214;

    // 0x180ef9521: sub rdi, rcx
    rdi = t215;

    // 0x180ef9531: add rdx, rax
    rdx = t216;

    // 0x180ef9534: mov r8, rax
    r8 = v6895;

    // 0x180ef953b: add rdx, rcx
    rdx = t217;

    // 0x180ef9542: sub rdi, rsi
    rdi = v6885;

    // 0x180ef9545: add rdx, rsi
    rdx = v6924;

    // 0x180ef954c: add rdx, rdi
    rdx = v6944;

    // 0x180ef9553: mov rbx, r13
    rbx = v6733;

    // 0x180ef9556: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2948;

    // 0x180ef955d: imul rbx, rsi
    rbx = t218;

    // 0x180ef9561: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4028;

    // 0x180ef9565: lea rax, [r9 + rdi]
    rax = t219;

    // 0x180ef9569: sub rax, rbx
    rax = t220;

    // 0x180ef956c: imul rax, r12
    rax = v6987;

    // 0x180ef9570: sub rsi, rbx
    rsi = t221;

    // 0x180ef9573: sub rsi, rax
    rsi = t222;

    // 0x180ef9576: add rbx, r8
    rbx = t223;

    // 0x180ef9579: add rbx, rax
    rbx = t224;

    // 0x180ef957c: mov rax, r15
    rax = v6679;

    // 0x180ef957f: mov rcx, r15
    rcx = v6679;

    // 0x180ef9582: mov r9, qword ptr [rbp - 0x48]
    r9 = v6661;

    // 0x180ef9586: or rax, r9
    rax = v7031;

    // 0x180ef9589: imul rsi, rax
    rsi = t225;

    // 0x180ef958d: add rbx, rsi
    rbx = t226;

    // 0x180ef9590: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3148;

    // 0x180ef9597: mov r11, rsi
    r11 = v7056;

    // 0x180ef959a: sub r11, rdi
    r11 = t227;

    // 0x180ef959d: imul r13, r11
    r13 = t228;

    // 0x180ef95a1: mov r15, qword ptr [rbp - 0xd8]
    r15 = v6106;

    // 0x180ef95a8: mov r8, r15
    r8 = v7072;

    // 0x180ef95ab: sub r8, rdi
    r8 = t229;

    // 0x180ef95ae: lea r10, [rdi + r13]
    r10 = t230;

    // 0x180ef95b2: sub r8, r13
    r8 = t231;

    // 0x180ef95b5: sub r11, r13
    r11 = t232;

    // 0x180ef95b8: imul r8, r12
    r8 = v7086;

    // 0x180ef95bc: mov rdi, r12
    rdi = v5976;

    // 0x180ef95bf: add r10, r8
    r10 = t233;

    // 0x180ef95c2: sub r11, r8
    r11 = t234;

    // 0x180ef95c5: imul r11, rax
    r11 = t235;

    // 0x180ef95c9: add r11, r10
    r11 = t236;

    // 0x180ef95cc: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x180ef95d2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2984;

    // 0x180ef95db: mov r12, qword ptr [rbp - 0x140]
    r12 = v3493;

    // 0x180ef95e2: sub r12, r15
    r12 = v7149;

    // 0x180ef95e5: sub rsi, r15
    rsi = v7056;

    // 0x180ef95ee: or rax, rdi
    rax = v7106;

    // 0x180ef95f1: mov r13, rdi
    r13 = v7106;

    // 0x180ef95f4: imul rax, r12
    rax = v7151;

    // 0x180ef95f8: lea rdx, [rax + r15]
    rdx = v7185;

    // 0x180ef95fc: sub rsi, rax
    rsi = t237;

    // 0x180ef9602: imul rsi, rcx
    rsi = t238;

    // 0x180ef9606: add rdx, rsi
    rdx = t239;

    // 0x180ef9609: sub r12, rsi
    r12 = t240;

    // 0x180ef961a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5038;

    // 0x180ef9621: mov r8, rsi
    r8 = v7233;

    // 0x180ef9624: xor r8, r10
    r8 = t241;

    // 0x180ef9627: imul r8, r10
    r8 = t242;

    // 0x180ef962b: mov rcx, r8
    rcx = v7244;

    // 0x180ef962e: shr rcx, 0x3c
    rcx = t243;

    // 0x180ef9632: mov rax, r8
    rax = v7244;

    // 0x180ef9635: shr rax, 0x20
    rax = t244;

    // 0x180ef9639: shr rax, cl
    rax = t245;

    // 0x180ef963c: add r12, rdx
    r12 = v7211;

    // 0x180ef9649: xor rsi, rdx
    rsi = t246;

    // 0x180ef964c: imul rsi, rdx
    rsi = t247;

    // 0x180ef9650: mov rcx, rsi
    rcx = v7290;

    // 0x180ef9653: shr rcx, 0x3c
    rcx = t248;

    // 0x180ef9657: mov r15, rsi
    r15 = v7290;

    // 0x180ef965a: shr r15, 0x20
    r15 = t249;

    // 0x180ef965e: shr r15, cl
    r15 = t250;

    // 0x180ef9661: xor rax, r8
    rax = t251;

    // 0x180ef9664: imul rax, r10
    rax = t252;

    // 0x180ef9668: xor r15, rsi
    r15 = t253;

    // 0x180ef966b: imul r15, rdx
    r15 = t254;

    // 0x180ef966f: xor r15, rax
    r15 = t255;

    // 0x180ef967c: xor rax, r15
    rax = t256;

    // 0x180ef9689: add rdx, rax
    rdx = t257;

    // 0x180ef968c: mov eax, edx
    rax = t258;

    // 0x180ef9693: and eax, edi
    rax = t259;

    // 0x180ef9695: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2794;

    // 0x180ef969c: lea ecx, [r9 + rdx]
    rcx = t260;

    // 0x180ef96a0: and ecx, edi
    rcx = t261;

    // 0x180ef96a2: mov r10, r9
    r10 = v7380;

    // 0x180ef96a9: mov r15, rdx
    r15 = v7359;

    // 0x180ef96ac: shr r15, 0x1c
    r15 = t262;

    // 0x180ef96b0: mov esi, r15d
    rsi = t263;

    // 0x180ef96b3: and esi, edi
    rsi = t264;

    // 0x180ef96ba: seta r8b
    r8 = t265;

    // 0x180ef96be: add r10d, r8d
    r10 = t266;

    // 0x180ef96c1: add r15d, r10d
    r15 = t267;

    // 0x180ef96c4: and edi, r15d
    rdi = t268;

    // 0x180ef96c7: shl r15, 0x1c
    r15 = t269;

    // 0x180ef96cb: or rcx, r15
    rcx = t270;

    // 0x180ef96d2: shr rdx, 0x38
    rdx = t271;

    // 0x180ef96d6: add dl, r9b
    rdx = v7486;

    // 0x180ef96db: mov rax, qword ptr [rbp - 0x98]
    rax = v3974;

    // 0x180ef96e2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6574;

    // 0x180ef96ed: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6956;

    // 0x180ef970a: mov r14, rax
    r14 = v7509;

    // 0x180ef970d: seta al
    rax = t272;

    // 0x180ef9717: sete bl
    rbx = t273;

    // 0x180ef971a: and r8b, bl
    r8 = t274;

    // 0x180ef971d: or r8b, al
    r8 = t275;

    // 0x180ef9720: add r8b, dl
    r8 = t276;

    // 0x180ef972d: and rcx, rax
    rcx = t277;

    // 0x180ef9730: movzx eax, r8b
    rax = t278;

    // 0x180ef9734: shl rax, 0x38
    rax = t279;

    // 0x180ef9738: or rcx, rax
    rcx = t280;

    // 0x180ef9745: imul rax, rcx
    rax = t281;

    // 0x180ef9749: add rax, qword ptr [rbp - 0xb8]
    rax = t282;

    // 0x180ef9750: mov r9, qword ptr [rbp - 0x90]
    r9 = v5410;

    // 0x180ef9757: imul rax, r9
    rax = t283;

    // 0x180ef9765: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3027;

    // 0x180ef9770: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2886;

    // 0x180ef9777: add rdx, rax
    rdx = t284;

    // 0x180ef977a: sub rcx, rdx
    rcx = t285;

    // 0x180ef977d: sub rsi, rdx
    rsi = t285;

    // 0x180ef978a: add rcx, rdi
    rcx = t286;

    // 0x180ef978d: mov rdx, rcx
    rdx = v7699;

    // 0x180ef9790: mov r11, qword ptr [rbp - 0x78]
    r11 = v5726;

    // 0x180ef9794: imul rdx, r11
    rdx = v7707;

    // 0x180ef9798: sub rsi, rdx
    rsi = t287;

    // 0x180ef979b: add rsi, rdi
    rsi = t288;

    // 0x180ef979e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6810;

    // 0x180ef97a2: sub rdi, rdx
    rdi = t289;

    // 0x180ef97a5: sub rdi, rax
    rdi = t290;

    // 0x180ef97a8: add rax, qword ptr [rbp - 0x60]
    rax = t291;

    // 0x180ef97ac: sub rcx, rdx
    rcx = t292;

    // 0x180ef97af: add rax, rdx
    rax = t293;

    // 0x180ef97b2: mov rdx, rsi
    rdx = v7723;

    // 0x180ef97b5: mov rbx, r13
    rbx = v7183;

    // 0x180ef97b8: imul rdx, r13
    rdx = v7773;

    // 0x180ef97bc: sub rcx, rdx
    rcx = t294;

    // 0x180ef97bf: sub rsi, rdx
    rsi = t295;

    // 0x180ef97c2: sub rdi, rdx
    rdi = t296;

    // 0x180ef97c5: add rax, rdx
    rax = t297;

    // 0x180ef97c8: mov r15, qword ptr [rbp - 0x30]
    r15 = v6018;

    // 0x180ef97cc: imul rcx, r15
    rcx = t298;

    // 0x180ef97d0: mov rdx, rsi
    rdx = v7789;

    // 0x180ef97d3: sub rdx, rcx
    rdx = t299;

    // 0x180ef97d6: sub rdi, rcx
    rdi = t300;

    // 0x180ef97d9: add rax, rcx
    rax = t301;

    // 0x180ef97e1: sub rdi, rdx
    rdi = v7829;

    // 0x180ef97e4: add rax, rdx
    rax = v7837;

    // 0x180ef97ec: add rax, rdi
    rax = v7857;

    // 0x180ef9804: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3976;

    // 0x180ef980b: mov rsi, rcx
    rsi = v7899;

    // 0x180ef980e: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4015;

    // 0x180ef9825: add rdx, qword ptr [rbp - 0x128]
    rdx = t302;

    // 0x180ef9836: add r10, qword ptr [rbp - 0x40]
    r10 = t303;

    // 0x180ef983a: mov rdi, r9
    rdi = v7657;

    // 0x180ef983d: imul rdx, r9
    rdx = t304;

    // 0x180ef984b: imul r9, qword ptr [rbp - 0xa8]
    r9 = t305;

    // 0x180ef985d: add r8, r9
    r8 = t306;

    // 0x180ef9860: imul r8, rdi
    r8 = t307;

    // 0x180ef9864: sub r9, r8
    r9 = t308;

    // 0x180ef9871: lea rsi, [r9 + rdi]
    rsi = t309;

    // 0x180ef9875: mov r14, r11
    r14 = v7709;

    // 0x180ef9878: imul rsi, r11
    rsi = v7983;

    // 0x180ef9880: sub r9, rsi
    r9 = t310;

    // 0x180ef988d: add r11, r9
    r11 = t311;

    // 0x180ef9890: imul r11, rbx
    r11 = v8012;

    // 0x180ef9894: mov rbx, r15
    rbx = v7813;

    // 0x180ef9897: imul r10, r15
    r10 = t312;

    // 0x180ef989b: sub r9, r11
    r9 = t313;

    // 0x180ef989e: add rdi, r9
    rdi = t314;

    // 0x180ef98a1: imul rdi, r15
    rdi = t315;

    // 0x180ef98a5: or rbx, r14
    rbx = t316;

    // 0x180ef98a8: mov r14, r13
    r14 = v7909;

    // 0x180ef98ae: mov r15, r14
    r15 = v8059;

    // 0x180ef98b4: sub r15, rdx
    r15 = t317;

    // 0x180ef98c1: add r12, r15
    r12 = t318;

    // 0x180ef98c4: imul r12, rbx
    r12 = t319;

    // 0x180ef98c8: sub rcx, rdx
    rcx = t320;

    // 0x180ef98cb: sub rcx, r12
    rcx = t321;

    // 0x180ef98d8: add r15, rcx
    r15 = t322;

    // 0x180ef98de: add rax, rdx
    rax = t323;

    // 0x180ef98e1: add rax, r12
    rax = t324;

    // 0x180ef98ee: add rcx, rax
    rcx = t325;

    // 0x180ef98f1: mov r13, qword ptr [rbp - 0x18]
    r13 = v6376;

    // 0x180ef98f9: add rcx, r15
    rcx = v8151;

    // 0x180ef98fc: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3974;

    // 0x180ef9914: add rax, qword ptr [rbp - 0x148]
    rax = t326;

    // 0x180ef991b: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4779;

    // 0x180ef9922: imul rax, r12
    rax = t327;

    // 0x180ef9926: mov r15, qword ptr [rbp - 0x20]
    r15 = v3976;

    // 0x180ef992a: sub r14, rax
    r14 = t328;

    // 0x180ef992d: sub r14, r15
    r14 = t329;

    // 0x180ef993a: add rcx, r14
    rcx = t330;

    // 0x180ef993d: imul rcx, rbx
    rcx = t331;

    // 0x180ef994e: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4015;

    // 0x180ef9955: add rax, r15
    rax = t332;

    // 0x180ef9958: add rax, r14
    rax = t333;

    // 0x180ef9965: add rbx, rax
    rbx = t334;

    // 0x180ef9968: add rbx, rcx
    rbx = t335;

    // 0x180ef9983: add rdx, r10
    rdx = t336;

    // 0x180ef9997: imul rax, r12
    rax = t337;

    // 0x180ef999b: sub r9, rdi
    r9 = t338;

    // 0x180ef99a8: add rcx, r9
    rcx = t339;

    // 0x180ef99af: sub r9, rcx
    r9 = v8329;

    // 0x180ef99bc: add rdx, r9
    rdx = t340;

    // 0x180ef99c4: add rax, r14
    rax = t341;

    // 0x180ef99c7: add rax, r8
    rax = t342;

    // 0x180ef99ca: add rax, qword ptr [rbp - 8]
    rax = t343;

    // 0x180ef99ce: add rax, r11
    rax = t344;

    // 0x180ef99d1: add rax, rdi
    rax = t345;

    // 0x180ef99d4: add rax, rcx
    rax = v8405;

    // 0x180ef99d7: add rax, rdx
    rax = v8413;

    // 0x180ef99da: add rax, qword ptr [rbp - 0x10]
    rax = t346;

    // 0x180ef99e8: add rcx, rax
    rcx = t347;

    // 0x180ef99eb: mov r12, rsi
    r12 = v8173;

    // 0x180ef99f5: pop rbp
    rbp = v2057;

    // 0x1804009c1: mov rsp, r12
    rsp = v8447;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6699;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7535;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7048;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7128;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7273;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7869;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18006a4c3: mov rsi, rcx
    rsi = v8489;

    // 0x18006a4d0: mov r15, r8
    r15 = v8481;

    // 0x18006a4d3: imul r15, rax
    r15 = t348;

    // 0x18006a4d7: mov r9, r15
    r9 = v8627;

    // 0x18006a4da: shr r9, 0x20
    r9 = t349;

    // 0x18006a4de: mov rcx, r15
    rcx = v8627;

    // 0x18006a4e1: shr rcx, 0x3c
    rcx = t350;

    // 0x18006a4e5: shr r9, cl
    r9 = t351;

    // 0x18006a4f2: mov rdi, rdx
    rdi = v8491;

    // 0x18006a4f5: xor r15, r9
    r15 = t352;

    // 0x18006a4f8: imul r15, rax
    r15 = t353;

    // 0x18006a4fc: xor r15, r8
    r15 = t354;

    // 0x18006a509: lea rcx, [rsi + 8]
    rcx = t355;

    // 0x18006a50d: lea rax, [rdx + 8]
    rax = t356;

    // 0x18006a51b: imul rdx, r15
    rdx = t357;

    // 0x18006a529: xor rbx, r8
    rbx = t358;

    // 0x18006a52c: xor rbx, rdx
    rbx = t359;

    // 0x18006a52f: mov edx, eax
    rdx = t360;

    // 0x18006a531: and edx, 0x7f
    rdx = t361;

    // 0x18006a534: shr rax, 7
    rax = t362;

    // 0x18006a538: imul r14, r15
    r14 = t363;

    // 0x18006a543: sub r10, r14
    r10 = t364;

    // 0x18006a546: mov r8, rax
    r8 = v8726;

    // 0x18006a549: mov r9, rbx
    r9 = v8708;

    // 0x18006a54c: call r10
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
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
    *(uint8_t*)0x7fff001fee7f = t372;
    *(uint8_t*)0x7fff001fee7e = t373;
    *(uint8_t*)0x7fff001fee7d = t374;
    *(uint8_t*)0x7fff001fee7c = t375;
    *(uint8_t*)0x7fff001fee7b = t376;
    *(uint8_t*)0x7fff001fee7a = t377;
    *(uint8_t*)0x7fff001fee79 = t378;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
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
    *(uint8_t*)0x7fff001feebf = t386;
    *(uint8_t*)0x7fff001feebe = t387;
    *(uint8_t*)0x7fff001feebd = t388;
    *(uint8_t*)0x7fff001feebc = t389;
    *(uint8_t*)0x7fff001feebb = t390;
    *(uint8_t*)0x7fff001feeba = t391;
    *(uint8_t*)0x7fff001feeb9 = t392;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t393;
    *(uint8_t*)0x7fff001feec6 = t394;
    *(uint8_t*)0x7fff001feec5 = t395;
    *(uint8_t*)0x7fff001feec4 = t396;
    *(uint8_t*)0x7fff001feec3 = t397;
    *(uint8_t*)0x7fff001feec2 = t398;
    *(uint8_t*)0x7fff001feec1 = t399;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t400;
    *(uint8_t*)0x7fff001feee6 = t401;
    *(uint8_t*)0x7fff001feee5 = t402;
    *(uint8_t*)0x7fff001feee4 = t403;
    *(uint8_t*)0x7fff001feee3 = t404;
    *(uint8_t*)0x7fff001feee2 = t405;
    *(uint8_t*)0x7fff001feee1 = t406;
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
    *(uint8_t*)0x7fff001feeff = t407;
    *(uint8_t*)0x7fff001feefe = t408;
    *(uint8_t*)0x7fff001feefd = t409;
    *(uint8_t*)0x7fff001feefc = t410;
    *(uint8_t*)0x7fff001feefb = t411;
    *(uint8_t*)0x7fff001feefa = t412;
    *(uint8_t*)0x7fff001feef9 = t413;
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
    *(uint8_t*)0x7fff001fef0f = t414;
    *(uint8_t*)0x7fff001fef0e = t415;
    *(uint8_t*)0x7fff001fef0d = t416;
    *(uint8_t*)0x7fff001fef0c = t417;
    *(uint8_t*)0x7fff001fef0b = t418;
    *(uint8_t*)0x7fff001fef0a = t419;
    *(uint8_t*)0x7fff001fef09 = t420;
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
    *(uint8_t*)0x7fff001fef37 = t421;
    *(uint8_t*)0x7fff001fef36 = t422;
    *(uint8_t*)0x7fff001fef35 = t423;
    *(uint8_t*)0x7fff001fef34 = t424;
    *(uint8_t*)0x7fff001fef33 = t425;
    *(uint8_t*)0x7fff001fef32 = t426;
    *(uint8_t*)0x7fff001fef31 = t427;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t428;
    *(uint8_t*)0x7fff001fef66 = t429;
    *(uint8_t*)0x7fff001fef65 = t430;
    *(uint8_t*)0x7fff001fef64 = t431;
    *(uint8_t*)0x7fff001fef63 = t432;
    *(uint8_t*)0x7fff001fef62 = t433;
    *(uint8_t*)0x7fff001fef61 = t434;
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
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t435;
    *(uint8_t*)0x7fff001fef7e = t436;
    *(uint8_t*)0x7fff001fef7d = t437;
    *(uint8_t*)0x7fff001fef7c = t438;
    *(uint8_t*)0x7fff001fef7b = t439;
    *(uint8_t*)0x7fff001fef7a = t440;
    *(uint8_t*)0x7fff001fef79 = t441;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t442;
    *(uint8_t*)0x7fff001fefbe = t443;
    *(uint8_t*)0x7fff001fefbd = t444;
    *(uint8_t*)0x7fff001fefbc = t445;
    *(uint8_t*)0x7fff001fefbb = t446;
    *(uint8_t*)0x7fff001fefba = t447;
    *(uint8_t*)0x7fff001fefb9 = t448;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1804009ed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18161fd12: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18161fd23: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ef87c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t442;
    *(uint8_t*)0x7fff001fee36 = t443;
    *(uint8_t*)0x7fff001fee35 = t444;
    *(uint8_t*)0x7fff001fee34 = t445;
    *(uint8_t*)0x7fff001fee33 = t446;
    *(uint8_t*)0x7fff001fee32 = t447;
    *(uint8_t*)0x7fff001fee31 = t448;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ef87da: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x180ef87f5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xecd3dcb7f086df48;

    // 0x180ef87fe: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2826;

    // 0x180ef883d: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x3f;
    *(uint8_t*)0x7fff001fed76 = 0x78;
    *(uint8_t*)0x7fff001fed75 = 0x3c;
    *(uint8_t*)0x7fff001fed74 = 0xc6;
    *(uint8_t*)0x7fff001fed73 = 0xaa;
    *(uint8_t*)0x7fff001fed72 = 0x8a;
    *(uint8_t*)0x7fff001fed71 = 0x42;
    *(uint64_t*)0x7fff001fed70 = v2886;

    // 0x180ef8851: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x3a;
    *(uint8_t*)0x7fff001fed7e = 0xac;
    *(uint8_t*)0x7fff001fed7d = 0xd9;
    *(uint8_t*)0x7fff001fed7c = 0xec;
    *(uint8_t*)0x7fff001fed7b = 0xdb;
    *(uint8_t*)0x7fff001fed7a = 0x8;
    *(uint8_t*)0x7fff001fed79 = 0xa3;
    *(uint64_t*)0x7fff001fed78 = v2906;

    // 0x180ef885f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t449;
    *(uint8_t*)0x7fff001fedd6 = t450;
    *(uint8_t*)0x7fff001fedd5 = t451;
    *(uint8_t*)0x7fff001fedd4 = t452;
    *(uint8_t*)0x7fff001fedd3 = t453;
    *(uint8_t*)0x7fff001fedd2 = t454;
    *(uint8_t*)0x7fff001fedd1 = t455;
    *(uint64_t*)0x7fff001fedd0 = v2927;

    // 0x180ef886d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t456;
    *(uint8_t*)0x7fff001fece6 = t457;
    *(uint8_t*)0x7fff001fece5 = t458;
    *(uint8_t*)0x7fff001fece4 = t459;
    *(uint8_t*)0x7fff001fece3 = t460;
    *(uint8_t*)0x7fff001fece2 = t461;
    *(uint8_t*)0x7fff001fece1 = t462;
    *(uint64_t*)0x7fff001fece0 = v2948;

    // 0x180ef8880: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1a52758fcafd4b6b;

    // 0x180ef8886: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2984;

    // 0x180ef8899: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1a52758fcafd4b6c;

    // 0x180ef889f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3014;

    // 0x180ef88ad: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3027;

    // 0x180ef8922: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t463;
    *(uint8_t*)0x7fff001fee16 = t464;
    *(uint8_t*)0x7fff001fee15 = t465;
    *(uint8_t*)0x7fff001fee14 = t466;
    *(uint8_t*)0x7fff001fee13 = t467;
    *(uint8_t*)0x7fff001fee12 = t468;
    *(uint8_t*)0x7fff001fee11 = t469;
    *(uint64_t*)0x7fff001fee10 = v3152;

    // 0x180ef8938: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3187;

    // 0x180ef894d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3088;

    // 0x180ef8973: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3144;

    // 0x180ef8984: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3289;

    // 0x180ef8995: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x180ef89d6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3394;

    // 0x180ef89dd: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x180ef8a0a: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x180ef8a0e: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t470;
    *(uint8_t*)0x7fff001fecfe = t471;
    *(uint8_t*)0x7fff001fecfd = t472;
    *(uint8_t*)0x7fff001fecfc = t473;
    *(uint8_t*)0x7fff001fecfb = t474;
    *(uint8_t*)0x7fff001fecfa = t475;
    *(uint8_t*)0x7fff001fecf9 = t476;
    *(uint64_t*)0x7fff001fecf8 = v3148;

    // 0x180ef8a2e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3493;

    // 0x180ef8aac: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3634;

    // 0x180ef8ac2: cmp r8, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x180ef8ac8: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = t478;
    *(uint32_t*)0x7fff001fedc8 = t479;

    // 0x180ef8ad8: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t480;
    *(uint8_t*)0x7fff001fed4e = t481;
    *(uint8_t*)0x7fff001fed4d = t482;
    *(uint8_t*)0x7fff001fed4c = t483;
    *(uint8_t*)0x7fff001fed4b = t484;
    *(uint8_t*)0x7fff001fed4a = t485;
    *(uint8_t*)0x7fff001fed49 = t486;
    *(uint64_t*)0x7fff001fed48 = v3522;

    // 0x180ef8b01: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t487;
    *(uint8_t*)0x7fff001fedf6 = t488;
    *(uint8_t*)0x7fff001fedf5 = t489;
    *(uint8_t*)0x7fff001fedf4 = t490;
    *(uint8_t*)0x7fff001fedf3 = t491;
    *(uint8_t*)0x7fff001fedf2 = t492;
    *(uint8_t*)0x7fff001fedf1 = t493;
    *(uint64_t*)0x7fff001fedf0 = v3628;

    // 0x180ef8b12: cmp r10, rcx
    *(bytes<0>*)<sym> = t494;

    // 0x180ef8b1c: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3784;

    // 0x180ef8b4c: mov ecx, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x180ef8b5d: cmp r10, r8
    *(bytes<0>*)<sym> = t496;

    // 0x180ef8b68: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t497;
    *(uint32_t*)0x7fff001fedcc = t498;

    // 0x180ef8b6b: movzx ecx, cl
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x180ef8b6e: and ecx, eax
    *(bytes<0>*)<sym> = t501;

    // 0x180ef8b99: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xca;
    *(uint8_t*)0x7fff001fed06 = 0x85;
    *(uint8_t*)0x7fff001fed05 = 0x37;
    *(uint8_t*)0x7fff001fed04 = 0x7f;
    *(uint8_t*)0x7fff001fed03 = 0xef;
    *(uint8_t*)0x7fff001fed02 = 0x1d;
    *(uint8_t*)0x7fff001fed01 = 0xf1;
    *(uint64_t*)0x7fff001fed00 = v3936;

    // 0x180ef8bbd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x71;
    *(uint8_t*)0x7fff001fee16 = 0x83;
    *(uint8_t*)0x7fff001fee15 = 0xb8;
    *(uint8_t*)0x7fff001fee14 = 0x99;
    *(uint8_t*)0x7fff001fee13 = 0xa4;
    *(uint8_t*)0x7fff001fee12 = 0x9e;
    *(uint8_t*)0x7fff001fee11 = 0x97;
    *(uint64_t*)0x7fff001fee10 = v3976;

    // 0x180ef8bc5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t502;
    *(uint8_t*)0x7fff001fed16 = t503;
    *(uint8_t*)0x7fff001fed15 = t504;
    *(uint8_t*)0x7fff001fed14 = t505;
    *(uint8_t*)0x7fff001fed13 = t506;
    *(uint8_t*)0x7fff001fed12 = t507;
    *(uint8_t*)0x7fff001fed11 = t508;
    *(uint64_t*)0x7fff001fed10 = v3989;

    // 0x180ef8bd0: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t509;
    *(uint8_t*)0x7fff001fed1e = t510;
    *(uint8_t*)0x7fff001fed1d = t511;
    *(uint8_t*)0x7fff001fed1c = t512;
    *(uint8_t*)0x7fff001fed1b = t513;
    *(uint8_t*)0x7fff001fed1a = t514;
    *(uint8_t*)0x7fff001fed19 = t515;
    *(uint64_t*)0x7fff001fed18 = v4002;

    // 0x180ef8bdb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v4015;

    // 0x180ef8be9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t516;
    *(uint8_t*)0x7fff001fedb6 = t517;
    *(uint8_t*)0x7fff001fedb5 = t518;
    *(uint8_t*)0x7fff001fedb4 = t519;
    *(uint8_t*)0x7fff001fedb3 = t520;
    *(uint8_t*)0x7fff001fedb2 = t521;
    *(uint8_t*)0x7fff001fedb1 = t522;
    *(uint64_t*)0x7fff001fedb0 = v4028;

    // 0x180ef8c67: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4045;

    // 0x180ef8ca3: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x55;
    *(uint8_t*)0x7fff001fed25 = 0xc2;
    *(uint8_t*)0x7fff001fed24 = 0x35;
    *(uint8_t*)0x7fff001fed23 = 0x1e;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0x31;
    *(uint64_t*)0x7fff001fed20 = v4136;

    // 0x180ef8cc2: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t523;
    *(uint8_t*)0x7fff001fedfe = t524;
    *(uint8_t*)0x7fff001fedfd = t525;
    *(uint8_t*)0x7fff001fedfc = t526;
    *(uint8_t*)0x7fff001fedfb = t527;
    *(uint8_t*)0x7fff001fedfa = t528;
    *(uint8_t*)0x7fff001fedf9 = t529;
    *(uint64_t*)0x7fff001fedf8 = v4260;

    // 0x180ef8d07: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef8d17: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4369;

    // 0x180ef8d91: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v3974;

    // 0x180ef8e0d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t530;
    *(uint8_t*)0x7fff001fecee = t531;
    *(uint8_t*)0x7fff001feced = t532;
    *(uint8_t*)0x7fff001fecec = t533;
    *(uint8_t*)0x7fff001feceb = t534;
    *(uint8_t*)0x7fff001fecea = t535;
    *(uint8_t*)0x7fff001fece9 = t536;
    *(uint64_t*)0x7fff001fece8 = v4664;

    // 0x180ef8e61: cmp r15, rax
    *(bytes<0>*)<sym> = t537;

    // 0x180ef8e6c: and eax, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x180ef8e72: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t539;
    *(uint8_t*)0x7fff001fed8e = t540;
    *(uint8_t*)0x7fff001fed8d = t541;
    *(uint8_t*)0x7fff001fed8c = t542;
    *(uint8_t*)0x7fff001fed8b = t543;
    *(uint8_t*)0x7fff001fed8a = t544;
    *(uint8_t*)0x7fff001fed89 = t545;
    *(uint64_t*)0x7fff001fed88 = v4779;

    // 0x180ef8eb2: lea r15d, [rcx + rax]
    *(bytes<0>*)<sym> = t546;

    // 0x180ef8eb6: and r15d, edx
    *(bytes<0>*)<sym> = t547;

    // 0x180ef8ed2: cmp r8d, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x180ef8ed8: add esi, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x180ef8eda: add r10d, esi
    *(bytes<0>*)<sym> = t550;

    // 0x180ef8ef5: and r8d, edx
    *(bytes<0>*)<sym> = t551;

    // 0x180ef8ef8: cmp r12d, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x180ef8eff: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t553;

    // 0x180ef8f11: movzx eax, cl
    *(bytes<0>*)<sym> = t554;
    *(bytes<0>*)<sym> = t555;

    // 0x180ef8f8c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t556;
    *(uint8_t*)0x7fff001fed0e = t557;
    *(uint8_t*)0x7fff001fed0d = t558;
    *(uint8_t*)0x7fff001fed0c = t559;
    *(uint8_t*)0x7fff001fed0b = t560;
    *(uint8_t*)0x7fff001fed0a = t561;
    *(uint8_t*)0x7fff001fed09 = t562;
    *(uint64_t*)0x7fff001fed08 = v5140;

    // 0x180ef8fec: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t563;
    *(uint8_t*)0x7fff001fed46 = t564;
    *(uint8_t*)0x7fff001fed45 = t565;
    *(uint8_t*)0x7fff001fed44 = t566;
    *(uint8_t*)0x7fff001fed43 = t567;
    *(uint8_t*)0x7fff001fed42 = t568;
    *(uint8_t*)0x7fff001fed41 = t569;
    *(uint64_t*)0x7fff001fed40 = v5038;

    // 0x180ef9065: cmp r13, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x180ef9070: and ecx, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x180ef9073: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t572;
    *(uint8_t*)0x7fff001feda6 = t573;
    *(uint8_t*)0x7fff001feda5 = t574;
    *(uint8_t*)0x7fff001feda4 = t575;
    *(uint8_t*)0x7fff001feda3 = t576;
    *(uint8_t*)0x7fff001feda2 = t577;
    *(uint8_t*)0x7fff001feda1 = t578;
    *(uint64_t*)0x7fff001feda0 = v5410;

    // 0x180ef918b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5726;

    // 0x180ef91b5: mov dword ptr [rbp - 0x38], r9d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x180ef923b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t579;
    *(uint8_t*)0x7fff001fedf6 = t580;
    *(uint8_t*)0x7fff001fedf5 = t581;
    *(uint8_t*)0x7fff001fedf4 = t582;
    *(uint8_t*)0x7fff001fedf3 = t583;
    *(uint8_t*)0x7fff001fedf2 = t584;
    *(uint8_t*)0x7fff001fedf1 = t585;
    *(uint64_t*)0x7fff001fedf0 = v5929;

    // 0x180ef925e: and ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t586;

    // 0x180ef9268: and ecx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t587;

    // 0x180ef926b: and ecx, edi
    *(bytes<0>*)<sym> = t588;

    // 0x180ef9270: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t589;
    *(uint8_t*)0x7fff001fee06 = t590;
    *(uint8_t*)0x7fff001fee05 = t591;
    *(uint8_t*)0x7fff001fee04 = t592;
    *(uint8_t*)0x7fff001fee03 = t593;
    *(uint8_t*)0x7fff001fee02 = t594;
    *(uint8_t*)0x7fff001fee01 = t595;
    *(uint64_t*)0x7fff001fee00 = v6018;

    // 0x180ef93a2: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6376;

    // 0x180ef9435: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t596;
    *(uint8_t*)0x7fff001fee26 = t597;
    *(uint8_t*)0x7fff001fee25 = t598;
    *(uint8_t*)0x7fff001fee24 = t599;
    *(uint8_t*)0x7fff001fee23 = t600;
    *(uint8_t*)0x7fff001fee22 = t601;
    *(uint8_t*)0x7fff001fee21 = t602;
    *(uint64_t*)0x7fff001fee20 = v6574;

    // 0x180ef946e: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6453;

    // 0x180ef9479: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6661;

    // 0x180ef9491: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6106;

    // 0x180ef94c3: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef94f9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xc2;
    *(uint8_t*)0x7fff001fedde = 0xdd;
    *(uint8_t*)0x7fff001feddd = 0x6a;
    *(uint8_t*)0x7fff001feddc = 0x63;
    *(uint8_t*)0x7fff001feddb = 0x85;
    *(uint8_t*)0x7fff001fedda = 0x8d;
    *(uint8_t*)0x7fff001fedd9 = 0xf3;
    *(uint64_t*)0x7fff001fedd8 = v6810;

    // 0x180ef9537: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xc5;
    *(uint8_t*)0x7fff001fedd6 = 0x53;
    *(uint8_t*)0x7fff001fedd5 = 0x26;
    *(uint8_t*)0x7fff001fedd4 = 0x13;
    *(uint8_t*)0x7fff001fedd3 = 0x24;
    *(uint8_t*)0x7fff001fedd2 = 0xf7;
    *(uint8_t*)0x7fff001fedd1 = 0x5c;
    *(uint64_t*)0x7fff001fedd0 = v6895;

    // 0x180ef954f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t603;
    *(uint8_t*)0x7fff001fede6 = t604;
    *(uint8_t*)0x7fff001fede5 = t605;
    *(uint8_t*)0x7fff001fede4 = t606;
    *(uint8_t*)0x7fff001fede3 = t607;
    *(uint8_t*)0x7fff001fede2 = t608;
    *(uint8_t*)0x7fff001fede1 = t609;
    *(uint64_t*)0x7fff001fede0 = v6956;

    // 0x180ef968c: mov eax, edx
    *(bytes<0>*)<sym> = t610;

    // 0x180ef9693: and eax, edi
    *(bytes<0>*)<sym> = t611;

    // 0x180ef969c: lea ecx, [r9 + rdx]
    *(bytes<0>*)<sym> = t612;

    // 0x180ef96a0: and ecx, edi
    *(bytes<0>*)<sym> = t613;

    // 0x180ef96b0: mov esi, r15d
    *(bytes<0>*)<sym> = t614;

    // 0x180ef96b3: and esi, edi
    *(bytes<0>*)<sym> = t615;

    // 0x180ef96b8: cmp eax, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x180ef96be: add r10d, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x180ef96c1: add r15d, r10d
    *(bytes<0>*)<sym> = t618;

    // 0x180ef96c4: and edi, r15d
    *(bytes<0>*)<sym> = t619;

    // 0x180ef96d9: cmp esi, edi
    *(bytes<0>*)<sym> = t620;

    // 0x180ef96e6: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t621;
    *(uint8_t*)0x7fff001fee46 = t622;
    *(uint8_t*)0x7fff001fee45 = t623;
    *(uint8_t*)0x7fff001fee44 = t624;
    *(uint8_t*)0x7fff001fee43 = t625;
    *(uint8_t*)0x7fff001fee42 = t626;
    *(uint8_t*)0x7fff001fee41 = t627;
    *(uint64_t*)0x7fff001fee40 = v7511;

    // 0x180ef96e9: mov qword ptr [rax + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t628;
    *(uint8_t*)0x7fff001fee7e = t629;
    *(uint8_t*)0x7fff001fee7d = t630;
    *(uint8_t*)0x7fff001fee7c = t631;
    *(uint8_t*)0x7fff001fee7b = t632;
    *(uint8_t*)0x7fff001fee7a = t633;
    *(uint8_t*)0x7fff001fee79 = t634;
    *(uint64_t*)0x7fff001fee78 = v6699;

    // 0x180ef96f1: mov qword ptr [rax + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t635;
    *(uint8_t*)0x7fff001feebe = t636;
    *(uint8_t*)0x7fff001feebd = t637;
    *(uint8_t*)0x7fff001feebc = t638;
    *(uint8_t*)0x7fff001feebb = t639;
    *(uint8_t*)0x7fff001feeba = t640;
    *(uint8_t*)0x7fff001feeb9 = t641;
    *(uint64_t*)0x7fff001feeb8 = v7535;

    // 0x180ef96f5: mov qword ptr [rax + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t642;
    *(uint8_t*)0x7fff001feec6 = t643;
    *(uint8_t*)0x7fff001feec5 = t644;
    *(uint8_t*)0x7fff001feec4 = t645;
    *(uint8_t*)0x7fff001feec3 = t646;
    *(uint8_t*)0x7fff001feec2 = t647;
    *(uint8_t*)0x7fff001feec1 = t648;
    *(uint64_t*)0x7fff001feec0 = v7048;

    // 0x180ef96fc: mov qword ptr [rax + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t649;
    *(uint8_t*)0x7fff001fef36 = t650;
    *(uint8_t*)0x7fff001fef35 = t651;
    *(uint8_t*)0x7fff001fef34 = t652;
    *(uint8_t*)0x7fff001fef33 = t653;
    *(uint8_t*)0x7fff001fef32 = t654;
    *(uint8_t*)0x7fff001fef31 = t655;
    *(uint64_t*)0x7fff001fef30 = v7128;

    // 0x180ef9703: mov qword ptr [rax + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t656;
    *(uint8_t*)0x7fff001fef3e = t657;
    *(uint8_t*)0x7fff001fef3d = t658;
    *(uint8_t*)0x7fff001fef3c = t659;
    *(uint8_t*)0x7fff001fef3b = t660;
    *(uint8_t*)0x7fff001fef3a = t661;
    *(uint8_t*)0x7fff001fef39 = t662;
    *(uint64_t*)0x7fff001fef38 = v7273;

    // 0x180ef9710: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t663;

    // 0x180ef9730: movzx eax, r8b
    *(bytes<0>*)<sym> = t664;
    *(bytes<0>*)<sym> = t665;

    // 0x180ef97ef: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t666;
    *(uint8_t*)0x7fff001fefb6 = t667;
    *(uint8_t*)0x7fff001fefb5 = t668;
    *(uint8_t*)0x7fff001fefb4 = t669;
    *(uint8_t*)0x7fff001fefb3 = t670;
    *(uint8_t*)0x7fff001fefb2 = t671;
    *(uint8_t*)0x7fff001fefb1 = t672;
    *(uint64_t*)0x7fff001fefb0 = v7869;

    // 0x180ef987c: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t673;
    *(uint8_t*)0x7fff001fee2e = t674;
    *(uint8_t*)0x7fff001fee2d = t675;
    *(uint8_t*)0x7fff001fee2c = t676;
    *(uint8_t*)0x7fff001fee2b = t677;
    *(uint8_t*)0x7fff001fee2a = t678;
    *(uint8_t*)0x7fff001fee29 = t679;
    *(uint64_t*)0x7fff001fee28 = v7987;

    // 0x180ef9903: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t680;
    *(uint8_t*)0x7fff001fefde = t681;
    *(uint8_t*)0x7fff001fefdd = t682;
    *(uint8_t*)0x7fff001fefdc = t683;
    *(uint8_t*)0x7fff001fefdb = t684;
    *(uint8_t*)0x7fff001fefda = t685;
    *(uint8_t*)0x7fff001fefd9 = t686;
    *(uint64_t*)0x7fff001fefd8 = v8165;

    // 0x180ef996b: mov qword ptr [rsi + 0x1a0], rbx
    *(uint8_t*)0x7fff001fefe7 = t687;
    *(uint8_t*)0x7fff001fefe6 = t688;
    *(uint8_t*)0x7fff001fefe5 = t689;
    *(uint8_t*)0x7fff001fefe4 = t690;
    *(uint8_t*)0x7fff001fefe3 = t691;
    *(uint8_t*)0x7fff001fefe2 = t692;
    *(uint8_t*)0x7fff001fefe1 = t693;
    *(uint64_t*)0x7fff001fefe0 = v8272;

    // 0x180ef997c: mov qword ptr [rsi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8291;

    // 0x180ef9986: mov qword ptr [rsi + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = t694;
    *(uint8_t*)0x7fff001feff6 = t695;
    *(uint8_t*)0x7fff001feff5 = t696;
    *(uint8_t*)0x7fff001feff4 = t697;
    *(uint8_t*)0x7fff001feff3 = t698;
    *(uint8_t*)0x7fff001feff2 = t699;
    *(uint8_t*)0x7fff001feff1 = t700;
    *(uint64_t*)0x7fff001feff0 = v8304;

    // 0x1804009c4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x1804009c9;

    // 0x1804009d1: call 0x18006a4b8
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x1804009d6;

    // 0x18006a4b8: push r15
    *(uint8_t*)0x7fff001feff7 = t701;
    *(uint8_t*)0x7fff001feff6 = t702;
    *(uint8_t*)0x7fff001feff5 = t703;
    *(uint8_t*)0x7fff001feff4 = t704;
    *(uint8_t*)0x7fff001feff3 = t705;
    *(uint8_t*)0x7fff001feff2 = t706;
    *(uint8_t*)0x7fff001feff1 = t707;
    *(uint64_t*)0x7fff001feff0 = v8497;

    // 0x18006a4ba: push r14
    *(uint8_t*)0x7fff001fefef = t708;
    *(uint8_t*)0x7fff001fefee = t709;
    *(uint8_t*)0x7fff001fefed = t710;
    *(uint8_t*)0x7fff001fefec = t711;
    *(uint8_t*)0x7fff001fefeb = t712;
    *(uint8_t*)0x7fff001fefea = t713;
    *(uint8_t*)0x7fff001fefe9 = t714;
    *(uint64_t*)0x7fff001fefe8 = v8501;

    // 0x18006a4bc: push rsi
    *(uint8_t*)0x7fff001fefe7 = t715;
    *(uint8_t*)0x7fff001fefe6 = t716;
    *(uint8_t*)0x7fff001fefe5 = t717;
    *(uint8_t*)0x7fff001fefe4 = t718;
    *(uint8_t*)0x7fff001fefe3 = t719;
    *(uint8_t*)0x7fff001fefe2 = t720;
    *(uint8_t*)0x7fff001fefe1 = t721;
    *(uint64_t*)0x7fff001fefe0 = v8517;

    // 0x18006a4bd: push rdi
    *(uint8_t*)0x7fff001fefdf = t722;
    *(uint8_t*)0x7fff001fefde = t723;
    *(uint8_t*)0x7fff001fefdd = t724;
    *(uint8_t*)0x7fff001fefdc = t725;
    *(uint8_t*)0x7fff001fefdb = t726;
    *(uint8_t*)0x7fff001fefda = t727;
    *(uint8_t*)0x7fff001fefd9 = t728;
    *(uint64_t*)0x7fff001fefd8 = v8475;

    // 0x18006a4be: push rbx
    *(uint8_t*)0x7fff001fefd7 = t729;
    *(uint8_t*)0x7fff001fefd6 = t730;
    *(uint8_t*)0x7fff001fefd5 = t731;
    *(uint8_t*)0x7fff001fefd4 = t732;
    *(uint8_t*)0x7fff001fefd3 = t733;
    *(uint8_t*)0x7fff001fefd2 = t734;
    *(uint8_t*)0x7fff001fefd1 = t735;
    *(uint64_t*)0x7fff001fefd0 = v8509;

    // 0x18006a4ea: cmp ecx, dword ptr [rsi]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18006a52f: mov edx, eax
    *(bytes<0>*)<sym> = t736;

    // 0x18006a531: and edx, 0x7f
    *(bytes<0>*)<sym> = t737;

    // 0x18006a54c: call r10
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x6;
    *(uint8_t*)0x7fff001fefa9 = 0xa5;
    *(uint64_t*)0x7fff001fefa8 = 0x18006a54f;

    // 0xb8d1026bc988618b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xb8d1026bc988618d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xb8d1026bc988618f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xb8d1026bc9886191: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xb8d1026bc9886193: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xb8d1026bc9886195: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xb8d1026bc9886197: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xb8d1026bc9886199: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xb8d1026bc988619b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xb8d1026bc988619d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xb8d1026bc988619f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xb8d1026bc98861a1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xb8d1026bc98861a3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xb8d1026bc98861a5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xb8d1026bc98861a7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xb8d1026bc98861a9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xb8d1026bc98861ab: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xb8d1026bc98861ad: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xb8d1026bc98861af: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xb8d1026bc98861b1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xb8d1026bc98861b3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xb8d1026bc98861b5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0xb8d1026bc98861b7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0xb8d1026bc98861b9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xb8d1026bc98861bb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xb8d1026bc98861bd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xb8d1026bc98861bf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xb8d1026bc98861c1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xb8d1026bc98861c3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xb8d1026bc98861c5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xb8d1026bc98861c7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xb8d1026bc98861c9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xb8d1026bc98861cb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xb8d1026bc98861cd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xb8d1026bc98861cf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xb8d1026bc98861d1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xb8d1026bc98861d3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xb8d1026bc98861d5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xb8d1026bc98861d7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xb8d1026bc98861d9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xb8d1026bc98861db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xb8d1026bc98861dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xb8d1026bc98861df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;
```
