# Devirtualized pseudocode — chain driver_140409c67

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140409c67` |
| seed | `0x8f0cbc1cc824a98f` |
| insns_emulated | `3632` |
| expected_insns | `966` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x66aa9cf2e09342e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 950 |
| raw mem_writes | 6331 |
| stmts after lifting | 2219 |
| constant-only writes before fold | 1005 |
| constant-only writes after fold  | 1005 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 491 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x66aa9cf2e0932ec8
   rcx = 0x4e7532d95f9ac55b
   rdx = 0xaee284874521dac7
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x66aa9cf2e09342e4
```

## CSE common sub-expressions

```
    t1 = (v3553 ^ v3551)
    t2 = (v3557 * v3551)
    t3 = (v3568 >> 0x3c)
    t4 = (v3577 >> 0x20)
    t5 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
    t6 = (v3586 ^ v3564)
    t7 = (v3612 * v3551)
    t8 = (v3625 ^ v3623)
    t9 = (v3629 * v3623)
   t10 = (v3640 >> 0x3c)
   t11 = (v3649 >> 0x20)
   t12 = (v3651 >> (zext<64>(extract<7:0>(v3642)) & 0x3f))
   t13 = (v3658 ^ v3636)
   t14 = (v3665 * v3623)
   t15 = (v3619 ^ v3672)
   t16 = (v3683 + v3676)
   t17 = (v3555 ^ v3693)
   t18 = (v3695 * v3693)
   t19 = (v3706 >> 0x3c)
   t20 = (v3715 >> 0x20)
   t21 = (v3717 >> (zext<64>(extract<7:0>(v3708)) & 0x3f))
   t22 = (v3724 ^ v3702)
   t23 = (v3731 * v3693)
   t24 = (v3738 ^ v3672)
   t25 = (v3751 ^ v3749)
   t26 = (v3766 * v3749)
   t27 = (v3777 >> 0x3c)
   t28 = (v3786 >> 0x20)
   t29 = (v3788 >> (zext<64>(extract<7:0>(v3779)) & 0x3f))
   t30 = (v3802 ^ v3742)
   t31 = (v3795 ^ v3773)
   t32 = (v3811 * v3749)
   t33 = (v3818 ^ v3672)
   t34 = (v3829 ^ v3822)
   t35 = (v3831 | v3804)
   t36 = concat(0x0, ((v3894 == 1) ? 0x1 : 0x0))
   t37 = (v3900 ^ v3898)
   t38 = (v3902 * v3898)
   t39 = (v3913 >> 0x3c)
   t40 = (v3922 >> 0x20)
   t41 = (v3924 >> (zext<64>(extract<7:0>(v3915)) & 0x3f))
   t42 = (v3931 ^ v3909)
   t43 = (v3938 * v3898)
   t44 = (v3945 ^ v3672)
   t45 = concat(0x0, ((v3971 == 1) ? 0x1 : 0x0))
   t46 = (v3979 ^ v3977)
   t47 = (v3981 * v3977)
   t48 = (v3992 >> 0x3c)
   t49 = (v4001 >> 0x20)
   t50 = (v4003 >> (zext<64>(extract<7:0>(v3994)) & 0x3f))
   t51 = zext<?>(v4017)
   t52 = (v4018 * v3685)
   t53 = (v4010 ^ v3988)
   t54 = (v4029 * v3977)
   t55 = (v4042 ^ v4040)
   t56 = (v4044 * v4040)
   t57 = (v4055 >> 0x3c)
   t58 = (v4064 >> 0x20)
   t59 = (v4066 >> (zext<64>(extract<7:0>(v4057)) & 0x3f))
   t60 = (v4073 ^ v4051)
   t61 = (v4080 * v4040)
   t62 = (v4036 ^ v4087)
   t63 = (v4100 ^ v4098)
   t64 = (v4113 * v4098)
   t65 = (v4124 >> 0x3c)
   t66 = (v4133 >> 0x20)
   t67 = (v4135 >> (zext<64>(extract<7:0>(v4126)) & 0x3f))
   t68 = (v4149 ^ v4091)
   t69 = (v4142 ^ v4120)
   t70 = (v4169 * v4098)
   t71 = (v4176 ^ v4087)
   t72 = (v4187 ^ v4180)
   t73 = concat(0x0, ((v4201 == 1) ? 0x1 : 0x0))
   t74 = (v4218 ^ v4216)
   t75 = (v4220 * v4216)
   t76 = (v4231 >> 0x3c)
   t77 = (v4240 >> 0x20)
   t78 = (v4242 >> (zext<64>(extract<7:0>(v4233)) & 0x3f))
   t79 = (v4249 ^ v4227)
   t80 = (v4256 * v4216)
   t81 = (v4263 ^ v4087)
   t82 = (v4274 ^ v4267)
   t83 = (v4196 | v4151)
   t84 = (v4294 | v4276)
   t85 = concat(0x0, ((v4306 == 0) ? 0x1 : 0x0))
   t86 = zext<?>(v4314)
   t87 = (v4415 ^ v4413)
   t88 = (v4417 * v4413)
   t89 = (v4428 >> 0x3c)
   t90 = (v4437 >> 0x20)
   t91 = (v4439 >> (zext<64>(extract<7:0>(v4430)) & 0x3f))
   t92 = (v4446 ^ v4424)
   t93 = (v4462 ^ v4460)
   t94 = (v4464 * v4460)
   t95 = (v4475 >> 0x3c)
   t96 = (v4484 >> 0x20)
   t97 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t98 = (v4453 * v4413)
   t99 = (v4493 ^ v4471)
  t100 = (v4504 * v4460)
  t101 = (v4500 ^ v4511)
  t102 = (v4524 ^ v4522)
  t103 = (v4526 * v4522)
  t104 = (v4537 >> 0x3c)
  t105 = (v4546 >> 0x20)
  t106 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
  t107 = (v4562 ^ v4515)
  t108 = (v4555 ^ v4533)
  t109 = (v4571 * v4522)
  t110 = (v4578 ^ v4511)
  t111 = (v4589 ^ v4582)
  t112 = (v4591 | v4564)
  t113 = (v4607 ^ v4605)
  t114 = (v4620 * v4605)
  t115 = (v4631 >> 0x3c)
  t116 = (v4640 >> 0x20)
  t117 = (v4642 >> (zext<64>(extract<7:0>(v4633)) & 0x3f))
  t118 = (v4649 ^ v4627)
  t119 = (v4656 * v4605)
  t120 = (v4663 ^ v4511)
  t121 = (v4674 ^ v4667)
  t122 = (v4683 - v4025)
  t123 = (v4025 + v4706)
  t124 = -(v4025)
  t125 = (v4685 + 0x1e88b)
  t126 = (v4751 * v4315)
  t127 = (v4763 - v4759)
  t128 = (v4775 + v4765)
  t129 = (v4765 - v4802)
  t130 = (v4836 + v4828)
  t131 = (v4676 | v4598)
  t132 = concat(0x0, ((v4864 == 1) ? 0x1 : 0x0))
  t133 = (v4870 ^ v4868)
  t134 = (v4872 * v4868)
  t135 = (v4883 >> 0x3c)
  t136 = (v4892 >> 0x20)
  t137 = (v4894 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
  t138 = zext<?>(v4908)
  t139 = (v4901 ^ v4879)
  t140 = (v4927 * v4868)
  t141 = (v4934 ^ v4511)
  t142 = (v4828 + v4938)
  t143 = (v4956 - v4850)
  t144 = (v4977 + v4969)
  t145 = (v4979 * v4909)
  t146 = (v4850 + v4987)
  t147 = (v5004 - v4991)
  t148 = (v5014 + v5006)
  t149 = (v5028 ^ v5026)
  t150 = (v5030 * v5026)
  t151 = (v5041 >> 0x3c)
  t152 = (v5050 >> 0x20)
  t153 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
  t154 = (v5059 ^ v5037)
  t155 = (v5075 ^ v5073)
  t156 = (v5077 * v5073)
  t157 = (v5088 >> 0x3c)
  t158 = (v5097 >> 0x20)
  t159 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
  t160 = (v5066 * v5026)
  t161 = (v5106 ^ v5084)
  t162 = (v5117 * v5073)
  t163 = (v5113 ^ v5124)
  t164 = (v5137 ^ v5135)
  t165 = (v5139 * v5135)
  t166 = (v5150 >> 0x3c)
  t167 = (v5159 >> 0x20)
  t168 = (v5161 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
  t169 = (v5175 ^ v5128)
  t170 = (v5168 ^ v5146)
  t171 = (v5184 * v5135)
  t172 = (v5191 ^ v5124)
  t173 = (v5202 ^ v5195)
  t174 = (v5204 | v5177)
  t175 = (v5220 ^ v5218)
  t176 = (v5233 * v5218)
  t177 = (v5244 >> 0x3c)
  t178 = (v5253 >> 0x20)
  t179 = (v5255 >> (zext<64>(extract<7:0>(v5246)) & 0x3f))
  t180 = (v5262 ^ v5240)
  t181 = (v5269 * v5218)
  t182 = (v5276 ^ v5124)
  t183 = (v5287 ^ v5280)
  t184 = (v5289 | v5211)
  t185 = concat(0x0, ((v5336 == 1) ? 0x1 : 0x0))
  t186 = (v5024 ^ v5342)
  t187 = (v5344 * v5342)
  t188 = (v5355 >> 0x3c)
  t189 = (v5364 >> 0x20)
  t190 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
  t191 = (v5373 ^ v5351)
  t192 = (v5387 * v5342)
  t193 = (v5394 ^ v5124)
  t194 = (v4828 + v5398)
  t195 = (v5416 - v4850)
  t196 = (v5424 - v4987)
  t197 = (v5448 + v5440)
  t198 = (v4759 + v4719)
  t199 = (v5458 + v4802)
  t200 = (v5466 + v4991)
  t201 = (v5490 + v5482)
  t202 = (v5540 & v5536)
  t203 = zext<?>(v5549)
  t204 = zext<?>(v5552)
  t205 = (v5553 + v5553)
  t206 = (0x38e2f509 + v5538)
  t207 = (v5568 & v5536)
  t208 = -(v5560)
  t209 = (v5577 + v5538)
  t210 = (v5585 + 0x38e2f509)
  t211 = (v5593 & v5536)
  t212 = (v5608 >> 0x21)
  t213 = (v5617 >> 0x20)
  t214 = zext<?>(v5626)
  t215 = concat(0x0, (((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v5651)
  t217 = zext<?>(v5667)
  t218 = zext<?>(v5738)
  t219 = zext<?>(v5747)
  t220 = (v5748 << 0x21)
  t221 = (v5756 | v5601)
  t222 = (v5770 - v5772)
  t223 = (v5774 * v4315)
  t224 = (v5786 * v5772)
  t225 = (v5788 - v5782)
  t226 = (v5800 + v5782)
  t227 = (v5812 + v5772)
  t228 = -(v5812)
  t229 = (v6047 - v5772)
  t230 = (v6072 + v6049)
  t231 = (v6037 + v6090)
  t232 = (v6039 - v6090)
  t233 = (v6102 * v6125)
  t234 = (v6143 + v6094)
  t235 = (v5678 - v6177)
  t236 = (v6179 - v6170)
  t237 = (v6208 + v6200)
  t238 = (v6247 * v6210)
  t239 = (v6260 + v6254)
  t240 = (v5680 - v5763)
  t241 = (v6302 | v4151)
  t242 = concat(0x0, ((v6309 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v6315)
  t244 = (v6336 | v6245)
  t245 = (v6323 | v6368)
  t246 = (v6370 | v6361)
  t247 = (v6377 * v6287)
  t248 = (v6384 + v5763)
  t249 = (v6407 * v6409)
  t250 = (v6436 * v6438)
  t251 = (v6438 - v6429)
  t252 = (v6444 + v6452)
  t253 = (v6329 | v6368)
  t254 = (v6462 * v6454)
  t255 = (v6429 + v6480)
  t256 = (v6486 - v6484)
  t257 = (v6496 + v6488)
  t258 = (v6440 - v6506)
  t259 = (v6510 - v6429)
  t260 = (v6454 - v6506)
  t261 = (v6526 - v6480)
  t262 = (v6518 - v6480)
  t263 = (v6534 * v6245)
  t264 = (v6542 - v6552)
  t265 = (v6556 + v6452)
  t266 = (v6506 + v6484)
  t267 = (v6572 + v6552)
  t268 = (v6588 + v6580)
  t269 = (v6610 * v6612)
  t270 = (v6783 | v6550)
  t271 = (v6797 * v6806)
  t272 = (v6812 * v6804)
  t273 = (v6818 - v6808)
  t274 = (v6808 + v6763)
  t275 = (v6842 + v6834)
  t276 = (v6868 & v6864)
  t277 = (v6870 + v6870)
  t278 = (v6864 + v6866)
  t279 = (v6885 - v6877)
  t280 = (v6903 & v6907)
  t281 = (v6893 & v6907)
  t282 = (v6895 & v6907)
  t283 = (v6941 - v6934)
  t284 = (v6943 + v6951)
  t285 = (v6961 * v6953)
  t286 = (v6967 >> 0x27)
  t287 = (v6905 >> 0x26)
  t288 = zext<?>(v6983)
  t289 = concat(0x0, (((~(v7000) & ~(v7004)) == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v7008)
  t291 = zext<?>(v7124)
  t292 = zext<?>(v7133)
  t293 = zext<?>(v7142)
  t294 = (v7143 << 0x27)
  t295 = (v7151 + v7158)
  t296 = (v6923 - v6963)
  t297 = (v7168 - v6934)
  t298 = (v7160 + v7176)
  t299 = (v6953 - v7194)
  t300 = (v7198 - v6963)
  t301 = (v7206 * v6125)
  t302 = (v6963 + v6934)
  t303 = (v7218 + v7194)
  t304 = (v7234 + v7226)
  t305 = (v7236 + v7214)
  t306 = (v7274 + v4938)
  t307 = (v7300 - v7310)
  t308 = (v7324 + v7322)
  t309 = (v7326 * v7342)
  t310 = (v7334 + v7344)
  t311 = (v7356 - v7348)
  t312 = (v7366 + v7348)
  t313 = (v7403 - v7401)
  t314 = (v7413 + v7405)
  t315 = (v7405 + v5398)
  t316 = (v7445 + v7443)
  t317 = (v7459 + v7401)
  t318 = (v7477 + v7469)
  t319 = (v7506 * v7508)
  t320 = (v7508 * v7514)
  t321 = (v7520 + v7516)
  t322 = (v7516 - v7530)
  t323 = (v7542 + v7534)
  t324 = (v7534 - v7552)
  t325 = (v7564 + v7556)
  t326 = (v7566 * v7342)
  t327 = (v7556 - v7574)
  t328 = (v7588 + v7586)
  t329 = (v7510 + v7401)
  t330 = (v7602 + v7530)
  t331 = (v7610 + v7552)
  t332 = (v7618 + v7574)
  t333 = (v7642 + v7634)
  t334 = (v7644 + v7026)
  t335 = (v7828 * v7826)
  t336 = (v7834 >> 0x20)
  t337 = (v7843 >> 0x3c)
  t338 = (v7836 >> (zext<64>(extract<7:0>(v7845)) & 0x3f))
  t339 = (v7852 ^ v7830)
  t340 = (v7859 * v7826)
  t341 = (v7866 ^ v7742)
  t342 = (v7890 * v7870)
  t343 = (v7896 ^ v7742)
  t344 = (v7898 ^ v7892)
  t345 = (v7870 * v7824)
  t346 = (v7916 - v7912)
  t347 = extract<63:56>(v2048)
  t348 = extract<55:48>(v2048)
  t349 = extract<47:40>(v2048)
  t350 = extract<39:32>(v2048)
  t351 = extract<31:24>(v2048)
  t352 = extract<23:16>(v2048)
  t353 = extract<15:8>(v2048)
  t354 = extract<63:56>(v2050)
  t355 = extract<55:48>(v2050)
  t356 = extract<47:40>(v2050)
  t357 = extract<39:32>(v2050)
  t358 = extract<31:24>(v2050)
  t359 = extract<23:16>(v2050)
  t360 = extract<15:8>(v2050)
  t361 = extract<63:56>(v2054)
  t362 = extract<55:48>(v2054)
  t363 = extract<47:40>(v2054)
  t364 = extract<39:32>(v2054)
  t365 = extract<31:24>(v2054)
  t366 = extract<23:16>(v2054)
  t367 = extract<15:8>(v2054)
  t368 = extract<63:56>(v2058)
  t369 = extract<55:48>(v2058)
  t370 = extract<47:40>(v2058)
  t371 = extract<39:32>(v2058)
  t372 = extract<31:24>(v2058)
  t373 = extract<23:16>(v2058)
  t374 = extract<15:8>(v2058)
  t375 = extract<63:56>(v2056)
  t376 = extract<55:48>(v2056)
  t377 = extract<47:40>(v2056)
  t378 = extract<39:32>(v2056)
  t379 = extract<31:24>(v2056)
  t380 = extract<23:16>(v2056)
  t381 = extract<15:8>(v2056)
  t382 = extract<63:56>(v2051)
  t383 = extract<55:48>(v2051)
  t384 = extract<47:40>(v2051)
  t385 = extract<39:32>(v2051)
  t386 = extract<31:24>(v2051)
  t387 = extract<23:16>(v2051)
  t388 = extract<15:8>(v2051)
  t389 = extract<63:56>(v2053)
  t390 = extract<55:48>(v2053)
  t391 = extract<47:40>(v2053)
  t392 = extract<39:32>(v2053)
  t393 = extract<31:24>(v2053)
  t394 = extract<23:16>(v2053)
  t395 = extract<15:8>(v2053)
  t396 = extract<63:56>(v2055)
  t397 = extract<55:48>(v2055)
  t398 = extract<47:40>(v2055)
  t399 = extract<39:32>(v2055)
  t400 = extract<31:24>(v2055)
  t401 = extract<23:16>(v2055)
  t402 = extract<15:8>(v2055)
  t403 = extract<63:56>(v2057)
  t404 = extract<55:48>(v2057)
  t405 = extract<47:40>(v2057)
  t406 = extract<39:32>(v2057)
  t407 = extract<31:24>(v2057)
  t408 = extract<23:16>(v2057)
  t409 = extract<15:8>(v2057)
  t410 = extract<63:56>(v2403)
  t411 = extract<55:48>(v2403)
  t412 = extract<47:40>(v2403)
  t413 = extract<39:32>(v2403)
  t414 = extract<31:24>(v2403)
  t415 = extract<23:16>(v2403)
  t416 = extract<15:8>(v2403)
  t417 = extract<63:56>(v2059)
  t418 = extract<55:48>(v2059)
  t419 = extract<47:40>(v2059)
  t420 = extract<39:32>(v2059)
  t421 = extract<31:24>(v2059)
  t422 = extract<23:16>(v2059)
  t423 = extract<15:8>(v2059)
  t424 = extract<63:56>(v2049)
  t425 = extract<55:48>(v2049)
  t426 = extract<47:40>(v2049)
  t427 = extract<39:32>(v2049)
  t428 = extract<31:24>(v2049)
  t429 = extract<23:16>(v2049)
  t430 = extract<15:8>(v2049)
  t431 = extract<63:56>(v3627)
  t432 = extract<55:48>(v3627)
  t433 = extract<47:40>(v3627)
  t434 = extract<39:32>(v3627)
  t435 = extract<31:24>(v3627)
  t436 = extract<23:16>(v3627)
  t437 = extract<15:8>(v3627)
  t438 = (v3949 - v3956)
  t439 = (extract<31:0>(v3973) & extract<31:0>(v3896))
  t440 = extract<63:56>(v3975)
  t441 = extract<55:48>(v3975)
  t442 = extract<47:40>(v3975)
  t443 = extract<39:32>(v3975)
  t444 = extract<31:24>(v3975)
  t445 = extract<23:16>(v3975)
  t446 = extract<15:8>(v3975)
  t447 = extract<63:56>(v4151)
  t448 = extract<55:48>(v4151)
  t449 = extract<47:40>(v4151)
  t450 = extract<39:32>(v4151)
  t451 = extract<31:24>(v4151)
  t452 = extract<23:16>(v4151)
  t453 = extract<15:8>(v4151)
  t454 = extract<63:56>(v4276)
  t455 = extract<55:48>(v4276)
  t456 = extract<47:40>(v4276)
  t457 = extract<39:32>(v4276)
  t458 = extract<31:24>(v4276)
  t459 = extract<23:16>(v4276)
  t460 = extract<15:8>(v4276)
  t461 = (extract<31:0>(v4310) & 0x1)
  t462 = extract<63:56>(v4315)
  t463 = extract<55:48>(v4315)
  t464 = extract<47:40>(v4315)
  t465 = extract<39:32>(v4315)
  t466 = extract<31:24>(v4314)
  t467 = extract<23:16>(v4314)
  t468 = extract<15:8>(v4314)
  t469 = extract<63:56>(v4411)
  t470 = extract<55:48>(v4411)
  t471 = extract<47:40>(v4411)
  t472 = extract<39:32>(v4411)
  t473 = extract<31:24>(v4411)
  t474 = extract<23:16>(v4411)
  t475 = extract<15:8>(v4411)
  t476 = extract<63:56>(v4719)
  t477 = extract<55:48>(v4719)
  t478 = extract<47:40>(v4719)
  t479 = extract<39:32>(v4719)
  t480 = extract<31:24>(v4719)
  t481 = extract<23:16>(v4719)
  t482 = extract<15:8>(v4719)
  t483 = extract<63:56>(v4732)
  t484 = extract<55:48>(v4732)
  t485 = extract<47:40>(v4732)
  t486 = extract<39:32>(v4732)
  t487 = extract<31:24>(v4732)
  t488 = extract<23:16>(v4732)
  t489 = extract<15:8>(v4732)
  t490 = (extract<31:0>(v4866) & 0x1)
  t491 = extract<63:56>(v4909)
  t492 = extract<55:48>(v4909)
  t493 = extract<47:40>(v4909)
  t494 = extract<39:32>(v4909)
  t495 = extract<31:24>(v4908)
  t496 = extract<23:16>(v4908)
  t497 = extract<15:8>(v4908)
  t498 = extract<63:56>(v4938)
  t499 = extract<55:48>(v4938)
  t500 = extract<47:40>(v4938)
  t501 = extract<39:32>(v4938)
  t502 = extract<31:24>(v4938)
  t503 = extract<23:16>(v4938)
  t504 = extract<15:8>(v4938)
  t505 = extract<63:56>(v4850)
  t506 = extract<55:48>(v4850)
  t507 = extract<47:40>(v4850)
  t508 = extract<39:32>(v4850)
  t509 = extract<31:24>(v4850)
  t510 = extract<23:16>(v4850)
  t511 = extract<15:8>(v4850)
  t512 = extract<63:56>(v4991)
  t513 = extract<55:48>(v4991)
  t514 = extract<47:40>(v4991)
  t515 = extract<39:32>(v4991)
  t516 = extract<31:24>(v4991)
  t517 = extract<23:16>(v4991)
  t518 = extract<15:8>(v4991)
  t519 = extract<63:56>(v5024)
  t520 = extract<55:48>(v5024)
  t521 = extract<47:40>(v5024)
  t522 = extract<39:32>(v5024)
  t523 = extract<31:24>(v5024)
  t524 = extract<23:16>(v5024)
  t525 = extract<15:8>(v5024)
  t526 = extract<63:56>(v5398)
  t527 = extract<55:48>(v5398)
  t528 = extract<47:40>(v5398)
  t529 = extract<39:32>(v5398)
  t530 = extract<31:24>(v5398)
  t531 = extract<23:16>(v5398)
  t532 = extract<15:8>(v5398)
  t533 = extract<63:56>(v5517)
  t534 = extract<55:48>(v5517)
  t535 = extract<47:40>(v5517)
  t536 = extract<39:32>(v5517)
  t537 = extract<31:24>(v5517)
  t538 = extract<23:16>(v5517)
  t539 = extract<15:8>(v5517)
  t540 = extract<31:0>(v5538)
  t541 = (v5549 & 0x38e2f509)
  t542 = (extract<31:0>(v5619) & 0x7e1c5126)
  t543 = (v5601 - v5570)
  t544 = (extract<31:0>(v5649) | v5626)
  t545 = (v5570 - v5542)
  t546 = (extract<31:0>(v5610) + zext<?>(v5661))
  t547 = extract<63:56>(v5682)
  t548 = extract<55:48>(v5682)
  t549 = extract<47:40>(v5682)
  t550 = extract<39:32>(v5682)
  t551 = extract<31:24>(v5682)
  t552 = extract<23:16>(v5682)
  t553 = extract<15:8>(v5682)
  t554 = extract<63:56>(v5695)
  t555 = extract<55:48>(v5695)
  t556 = extract<47:40>(v5695)
  t557 = extract<39:32>(v5695)
  t558 = extract<31:24>(v5695)
  t559 = extract<23:16>(v5695)
  t560 = extract<15:8>(v5695)
  t561 = extract<63:56>(v5708)
  t562 = extract<55:48>(v5708)
  t563 = extract<47:40>(v5708)
  t564 = extract<39:32>(v5708)
  t565 = extract<31:24>(v5708)
  t566 = extract<23:16>(v5708)
  t567 = extract<15:8>(v5708)
  t568 = (v5667 - v5651)
  t569 = (v5738 + 0x3f0e2893)
  t570 = extract<63:56>(v6125)
  t571 = extract<55:48>(v6125)
  t572 = extract<47:40>(v6125)
  t573 = extract<39:32>(v6125)
  t574 = extract<63:56>(v6147)
  t575 = extract<55:48>(v6147)
  t576 = extract<47:40>(v6147)
  t577 = extract<39:32>(v6147)
  t578 = extract<31:24>(v6147)
  t579 = extract<23:16>(v6147)
  t580 = extract<15:8>(v6147)
  t581 = extract<63:56>(v6268)
  t582 = extract<55:48>(v6268)
  t583 = extract<47:40>(v6268)
  t584 = extract<39:32>(v6268)
  t585 = extract<31:24>(v6268)
  t586 = extract<23:16>(v6268)
  t587 = extract<15:8>(v6268)
  t588 = (extract<31:0>(v6313) & extract<31:0>(v6311))
  t589 = extract<63:56>(v6388)
  t590 = extract<55:48>(v6388)
  t591 = extract<47:40>(v6388)
  t592 = extract<39:32>(v6388)
  t593 = extract<31:24>(v6388)
  t594 = extract<23:16>(v6388)
  t595 = extract<15:8>(v6388)
  t596 = extract<63:56>(v6462)
  t597 = extract<55:48>(v6462)
  t598 = extract<47:40>(v6462)
  t599 = extract<39:32>(v6462)
  t600 = extract<31:24>(v6462)
  t601 = extract<23:16>(v6462)
  t602 = extract<15:8>(v6462)
  t603 = (extract<31:0>(v6976) & 0xbb8a12)
  t604 = (v6923 - v6916)
  t605 = (extract<31:0>(v7006) | v6983)
  t606 = (v6916 - v6909)
  t607 = extract<63:56>(v7026)
  t608 = extract<55:48>(v7026)
  t609 = extract<47:40>(v7026)
  t610 = extract<39:32>(v7026)
  t611 = extract<31:24>(v7026)
  t612 = extract<23:16>(v7026)
  t613 = extract<15:8>(v7026)
  t614 = extract<63:56>(v7039)
  t615 = extract<55:48>(v7039)
  t616 = extract<47:40>(v7039)
  t617 = extract<39:32>(v7039)
  t618 = extract<31:24>(v7039)
  t619 = extract<23:16>(v7039)
  t620 = extract<15:8>(v7039)
  t621 = extract<63:56>(v7052)
  t622 = extract<55:48>(v7052)
  t623 = extract<47:40>(v7052)
  t624 = extract<39:32>(v7052)
  t625 = extract<31:24>(v7052)
  t626 = extract<23:16>(v7052)
  t627 = extract<15:8>(v7052)
  t628 = extract<63:56>(v7065)
  t629 = extract<55:48>(v7065)
  t630 = extract<47:40>(v7065)
  t631 = extract<39:32>(v7065)
  t632 = extract<31:24>(v7065)
  t633 = extract<23:16>(v7065)
  t634 = extract<15:8>(v7065)
  t635 = extract<63:56>(v6419)
  t636 = extract<55:48>(v6419)
  t637 = extract<47:40>(v6419)
  t638 = extract<39:32>(v6419)
  t639 = extract<31:24>(v6419)
  t640 = extract<23:16>(v6419)
  t641 = extract<15:8>(v6419)
  t642 = extract<63:56>(v6602)
  t643 = extract<55:48>(v6602)
  t644 = extract<47:40>(v6602)
  t645 = extract<39:32>(v6602)
  t646 = extract<31:24>(v6602)
  t647 = extract<23:16>(v6602)
  t648 = extract<15:8>(v6602)
  t649 = extract<63:56>(v6677)
  t650 = extract<55:48>(v6677)
  t651 = extract<47:40>(v6677)
  t652 = extract<39:32>(v6677)
  t653 = extract<31:24>(v6677)
  t654 = extract<23:16>(v6677)
  t655 = extract<15:8>(v6677)
  t656 = extract<63:56>(v6856)
  t657 = extract<55:48>(v6856)
  t658 = extract<47:40>(v6856)
  t659 = extract<39:32>(v6856)
  t660 = extract<31:24>(v6856)
  t661 = extract<23:16>(v6856)
  t662 = extract<15:8>(v6856)
  t663 = (extract<31:0>(v6969) + zext<?>(v7018))
  t664 = (v7124 - v7008)
  t665 = (v7133 + 0x15dc509)
  t666 = extract<63:56>(v7244)
  t667 = extract<55:48>(v7244)
  t668 = extract<47:40>(v7244)
  t669 = extract<39:32>(v7244)
  t670 = extract<31:24>(v7244)
  t671 = extract<23:16>(v7244)
  t672 = extract<15:8>(v7244)
  t673 = extract<63:56>(v7382)
  t674 = extract<55:48>(v7382)
  t675 = extract<47:40>(v7382)
  t676 = extract<39:32>(v7382)
  t677 = extract<31:24>(v7382)
  t678 = extract<23:16>(v7382)
  t679 = extract<15:8>(v7382)
  t680 = extract<63:56>(v7487)
  t681 = extract<55:48>(v7487)
  t682 = extract<47:40>(v7487)
  t683 = extract<39:32>(v7487)
  t684 = extract<31:24>(v7487)
  t685 = extract<23:16>(v7487)
  t686 = extract<15:8>(v7487)
  t687 = extract<63:56>(v7698)
  t688 = extract<55:48>(v7698)
  t689 = extract<47:40>(v7698)
  t690 = extract<39:32>(v7698)
  t691 = extract<31:24>(v7698)
  t692 = extract<23:16>(v7698)
  t693 = extract<15:8>(v7698)
  t694 = extract<63:56>(v7706)
  t695 = extract<55:48>(v7706)
  t696 = extract<47:40>(v7706)
  t697 = extract<39:32>(v7706)
  t698 = extract<31:24>(v7706)
  t699 = extract<23:16>(v7706)
  t700 = extract<15:8>(v7706)
  t701 = extract<63:56>(v7738)
  t702 = extract<55:48>(v7738)
  t703 = extract<47:40>(v7738)
  t704 = extract<39:32>(v7738)
  t705 = extract<31:24>(v7738)
  t706 = extract<23:16>(v7738)
  t707 = extract<15:8>(v7738)
  t708 = extract<63:56>(v7736)
  t709 = extract<55:48>(v7736)
  t710 = extract<47:40>(v7736)
  t711 = extract<39:32>(v7736)
  t712 = extract<31:24>(v7736)
  t713 = extract<23:16>(v7736)
  t714 = extract<15:8>(v7736)
  t715 = extract<63:56>(v7822)
  t716 = extract<55:48>(v7822)
  t717 = extract<47:40>(v7822)
  t718 = extract<39:32>(v7822)
  t719 = extract<31:24>(v7822)
  t720 = extract<23:16>(v7822)
  t721 = extract<15:8>(v7822)
  t722 = extract<7:0>(v7918)
  t723 = (0x2 * extract<7:0>(v7918))
  t724 = (0x3 * extract<7:0>(v7918))
  t725 = (0x4 * extract<7:0>(v7918))
  t726 = (0x5 * extract<7:0>(v7918))
  t727 = (0x6 * extract<7:0>(v7918))
  t728 = (0x7 * extract<7:0>(v7918))
  t729 = (0x8 * extract<7:0>(v7918))
  t730 = (0x9 * extract<7:0>(v7918))
  t731 = (0xa * extract<7:0>(v7918))
  t732 = (0xb * extract<7:0>(v7918))
  t733 = (0xc * extract<7:0>(v7918))
  t734 = (0xd * extract<7:0>(v7918))
  t735 = (0xe * extract<7:0>(v7918))
  t736 = (0xf * extract<7:0>(v7918))
  t737 = (0x10 * extract<7:0>(v7918))
  t738 = (0x11 * extract<7:0>(v7918))
  t739 = (0x12 * extract<7:0>(v7918))
  t740 = (0x13 * extract<7:0>(v7918))
  t741 = (0x14 * extract<7:0>(v7918))
  t742 = (0x15 * extract<7:0>(v7918))
  t743 = (0x16 * extract<7:0>(v7918))
  t744 = (0x17 * extract<7:0>(v7918))
  t745 = (0x18 * extract<7:0>(v7918))
  t746 = (0x19 * extract<7:0>(v7918))
  t747 = (0x1a * extract<7:0>(v7918))
  t748 = (0x1b * extract<7:0>(v7918))
  t749 = (0x1c * extract<7:0>(v7918))
  t750 = (0x1d * extract<7:0>(v7918))
  t751 = (0x1e * extract<7:0>(v7918))
  t752 = (0x1f * extract<7:0>(v7918))
  t753 = (0x20 * extract<7:0>(v7918))
  t754 = (0x21 * extract<7:0>(v7918))
  t755 = (0x22 * extract<7:0>(v7918))
  t756 = (0x23 * extract<7:0>(v7918))
  t757 = (0x24 * extract<7:0>(v7918))
  t758 = (0x25 * extract<7:0>(v7918))
  t759 = (0x26 * extract<7:0>(v7918))
  t760 = (0x27 * extract<7:0>(v7918))
  t761 = (0x28 * extract<7:0>(v7918))
  t762 = (0x29 * extract<7:0>(v7918))
  t763 = (0x2a * extract<7:0>(v7918))
  t764 = (0x2b * extract<7:0>(v7918))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424a3571: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c612d8: mov rbp, rsp
    rbp = v2770;

    // 0x140c612e2: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x140c612ea: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140c612f6: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140c61329: mov r9, rcx
    r9 = v2856;

    // 0x140c61365: mov r8, rcx
    r8 = v2908;

    // 0x140c61368: mov r10, rcx
    r10 = v2908;

    // 0x140c6136b: xor r8, rdi
    r8 = v2910;

    // 0x140c61372: mov rcx, r8
    rcx = v2923;

    // 0x140c61379: mov rsi, r8
    rsi = v2923;

    // 0x140c61390: mov r11, r10
    r11 = v2914;

    // 0x140c61393: mov r14, r10
    r14 = v2914;

    // 0x140c61396: xor r11, r8
    r11 = v2959;

    // 0x140c6139d: mov rcx, r11
    rcx = v2972;

    // 0x140c613a4: mov r10, r11
    r10 = v2972;

    // 0x140c613df: mov r8, r14
    r8 = v2963;

    // 0x140c613e9: xor r8, rsi
    r8 = v3052;

    // 0x140c613f0: mov rcx, r8
    rcx = v3074;

    // 0x140c613f7: mov r11, r8
    r11 = v3074;

    // 0x140c61424: or rcx, rdi
    rcx = v3032;

    // 0x140c61435: mov r8, r14
    r8 = v2963;

    // 0x140c61438: xor r8, rdi
    r8 = v3166;

    // 0x140c6143f: mov rcx, r8
    rcx = v3177;

    // 0x140c61446: mov r11, r8
    r11 = v3177;

    // 0x140c6147e: mov rdi, rcx
    rdi = v3258;

    // 0x140c6148c: mov rsi, r15
    rsi = v2792;

    // 0x140c614a2: imul rdx, rdi
    rdx = v2900;

    // 0x140c614a9: imul rcx, r9
    rcx = v3312;

    // 0x140c614ad: mov r15, r9
    r15 = v2858;

    // 0x140c614f8: imul rsi, rdx
    rsi = v3402;

    // 0x140c614fc: mov rdi, rdx
    rdi = v3373;

    // 0x140c6154c: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140c6156b: mov rbx, rdx
    rbx = v3535;

    // 0x140c6156e: imul rax, rdi
    rax = v3504;

    // 0x140c61572: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140c61581: mov r8, rcx
    r8 = v3549;

    // 0x140c61584: mov r11, rcx
    r11 = v3549;

    // 0x140c61587: xor r8, rdx
    r8 = t1;

    // 0x140c6158a: imul r8, rdx
    r8 = t2;

    // 0x140c6158e: mov rcx, r8
    rcx = v3564;

    // 0x140c61591: shr rcx, 0x3c
    rcx = t3;

    // 0x140c61595: mov rdi, r8
    rdi = v3564;

    // 0x140c61598: shr rdi, 0x20
    rdi = t4;

    // 0x140c6159c: shr rdi, cl
    rdi = t5;

    // 0x140c615a6: xor rdi, r8
    rdi = t6;

    // 0x140c615a9: imul rdi, rdx
    rdi = t7;

    // 0x140c615b7: mov r8, r11
    r8 = v3555;

    // 0x140c615ba: mov rbx, r11
    rbx = v3555;

    // 0x140c615bd: xor r8, rax
    r8 = t8;

    // 0x140c615c0: imul r8, rax
    r8 = t9;

    // 0x140c615c4: mov rcx, r8
    rcx = v3636;

    // 0x140c615c7: shr rcx, 0x3c
    rcx = t10;

    // 0x140c615cb: mov rdx, r8
    rdx = v3636;

    // 0x140c615ce: shr rdx, 0x20
    rdx = t11;

    // 0x140c615d2: shr rdx, cl
    rdx = t12;

    // 0x140c615d5: xor rdx, r8
    rdx = t13;

    // 0x140c615d8: imul rdx, rax
    rdx = t14;

    // 0x140c615dc: xor rdi, rdx
    rdi = t15;

    // 0x140c615e9: add rax, rdi
    rax = t16;

    // 0x140c615f6: xor r11, r8
    r11 = t17;

    // 0x140c615f9: imul r11, r8
    r11 = t18;

    // 0x140c615fd: mov rcx, r11
    rcx = v3702;

    // 0x140c61600: shr rcx, 0x3c
    rcx = t19;

    // 0x140c61604: mov rdi, r11
    rdi = v3702;

    // 0x140c61607: shr rdi, 0x20
    rdi = t20;

    // 0x140c6160b: shr rdi, cl
    rdi = t21;

    // 0x140c6160e: xor rdi, r11
    rdi = t22;

    // 0x140c61611: imul rdi, r8
    rdi = t23;

    // 0x140c61615: xor rdi, rdx
    rdi = t24;

    // 0x140c61622: mov r11, rbx
    r11 = v3627;

    // 0x140c61625: mov r14, rbx
    r14 = v3627;

    // 0x140c6162c: xor r11, r8
    r11 = t25;

    // 0x140c6162f: imul r11, r8
    r11 = t26;

    // 0x140c61633: mov rcx, r11
    rcx = v3773;

    // 0x140c61636: shr rcx, 0x3c
    rcx = t27;

    // 0x140c6163a: mov rbx, r11
    rbx = v3773;

    // 0x140c6163d: shr rbx, 0x20
    rbx = t28;

    // 0x140c61641: shr rbx, cl
    rbx = t29;

    // 0x140c6164e: xor rcx, rdi
    rcx = t30;

    // 0x140c61651: xor rbx, r11
    rbx = t31;

    // 0x140c61654: imul rbx, r8
    rbx = t32;

    // 0x140c61658: xor rbx, rdx
    rbx = t33;

    // 0x140c61665: xor r8, rbx
    r8 = t34;

    // 0x140c6168a: or r8, rcx
    r8 = t35;

    // 0x140c6168d: sete dil
    rdi = t36;

    // 0x140c6169b: mov r11, r14
    r11 = v3753;

    // 0x140c6169e: xor r11, r8
    r11 = t37;

    // 0x140c616a1: imul r11, r8
    r11 = t38;

    // 0x140c616a5: mov rcx, r11
    rcx = v3909;

    // 0x140c616a8: shr rcx, 0x3c
    rcx = t39;

    // 0x140c616ac: mov rbx, r11
    rbx = v3909;

    // 0x140c616af: shr rbx, 0x20
    rbx = t40;

    // 0x140c616b3: shr rbx, cl
    rbx = t41;

    // 0x140c616b6: xor rbx, r11
    rbx = t42;

    // 0x140c616b9: imul rbx, r8
    rbx = t43;

    // 0x140c616bd: xor rbx, rdx
    rbx = t44;

    // 0x140c616d0: sete r14b
    r14 = t45;

    // 0x140c616d4: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x140c616e6: mov r11, rbx
    r11 = v3975;

    // 0x140c616e9: xor r11, r8
    r11 = t46;

    // 0x140c616ec: imul r11, r8
    r11 = t47;

    // 0x140c616f0: mov rcx, r11
    rcx = v3988;

    // 0x140c616f3: shr rcx, 0x3c
    rcx = t48;

    // 0x140c616f7: mov rdx, r11
    rdx = v3988;

    // 0x140c616fa: shr rdx, 0x20
    rdx = t49;

    // 0x140c616fe: shr rdx, cl
    rdx = t50;

    // 0x140c61701: and r14d, edi
    r14 = t51;

    // 0x140c61704: imul r14, rax
    r14 = t52;

    // 0x140c61708: xor rdx, r11
    rdx = t53;

    // 0x140c6170b: imul rdx, r8
    rdx = t54;

    // 0x140c61719: mov r8, rbx
    r8 = v3975;

    // 0x140c6171c: xor r8, rdi
    r8 = t55;

    // 0x140c6171f: imul r8, rdi
    r8 = t56;

    // 0x140c61723: mov rcx, r8
    rcx = v4051;

    // 0x140c61726: shr rcx, 0x3c
    rcx = t57;

    // 0x140c6172a: mov rax, r8
    rax = v4051;

    // 0x140c6172d: shr rax, 0x20
    rax = t58;

    // 0x140c61731: shr rax, cl
    rax = t59;

    // 0x140c61734: xor rax, r8
    rax = t60;

    // 0x140c61737: imul rax, rdi
    rax = t61;

    // 0x140c6173b: xor rdx, rax
    rdx = t62;

    // 0x140c61748: mov r8, rbx
    r8 = v3975;

    // 0x140c61752: xor r8, rdi
    r8 = t63;

    // 0x140c61755: imul r8, rdi
    r8 = t64;

    // 0x140c61759: mov rcx, r8
    rcx = v4120;

    // 0x140c6175c: shr rcx, 0x3c
    rcx = t65;

    // 0x140c61760: mov r11, r8
    r11 = v4120;

    // 0x140c61763: shr r11, 0x20
    r11 = t66;

    // 0x140c61767: shr r11, cl
    r11 = t67;

    // 0x140c61774: xor rsi, rdx
    rsi = t68;

    // 0x140c6177e: xor r11, r8
    r11 = t69;

    // 0x140c61781: imul r11, rdi
    r11 = t70;

    // 0x140c61785: xor r11, rax
    r11 = t71;

    // 0x140c61794: xor rdx, r11
    rdx = t72;

    // 0x140c61797: sete cl
    rcx = t73;

    // 0x140c617a8: mov r8, rbx
    r8 = v3975;

    // 0x140c617ab: xor r8, rdi
    r8 = t74;

    // 0x140c617ae: imul r8, rdi
    r8 = t75;

    // 0x140c617b2: mov rcx, r8
    rcx = v4227;

    // 0x140c617b5: shr rcx, 0x3c
    rcx = t76;

    // 0x140c617b9: mov r11, r8
    r11 = v4227;

    // 0x140c617bc: shr r11, 0x20
    r11 = t77;

    // 0x140c617c0: shr r11, cl
    r11 = t78;

    // 0x140c617c3: xor r11, r8
    r11 = t79;

    // 0x140c617c6: imul r11, rdi
    r11 = t80;

    // 0x140c617ca: xor r11, rax
    r11 = t81;

    // 0x140c617d7: xor rax, r11
    rax = t82;

    // 0x140c617e1: or rdx, rsi
    rdx = t83;

    // 0x140c617e4: or rdx, rax
    rdx = t84;

    // 0x140c617ed: setne r13b
    r13 = t85;

    // 0x140c617f1: mov rcx, r15
    rcx = v3324;

    // 0x140c617f4: and r13d, ecx
    r13 = t86;

    // 0x140c617fe: mov r11, qword ptr [rbp - 8]
    r11 = v3258;

    // 0x140c6180f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2963;

    // 0x140c61816: xor rdx, rax
    rdx = v4342;

    // 0x140c6181d: mov rcx, rdx
    rcx = v4353;

    // 0x140c61824: mov r15, rdx
    r15 = v4353;

    // 0x140c6183f: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140c61851: mov rax, r10
    rax = v4411;

    // 0x140c61854: xor rax, rdi
    rax = t87;

    // 0x140c61857: imul rax, rdi
    rax = t88;

    // 0x140c6185b: mov rcx, rax
    rcx = v4424;

    // 0x140c6185e: shr rcx, 0x3c
    rcx = t89;

    // 0x140c61862: mov rdx, rax
    rdx = v4424;

    // 0x140c61865: shr rdx, 0x20
    rdx = t90;

    // 0x140c61869: shr rdx, cl
    rdx = t91;

    // 0x140c6186c: xor rdx, rax
    rdx = t92;

    // 0x140c61879: mov r9, r10
    r9 = v4411;

    // 0x140c6187c: xor r9, r8
    r9 = t93;

    // 0x140c6187f: imul r9, r8
    r9 = t94;

    // 0x140c61883: mov rcx, r9
    rcx = v4471;

    // 0x140c61886: shr rcx, 0x3c
    rcx = t95;

    // 0x140c6188a: mov rax, r9
    rax = v4471;

    // 0x140c6188d: shr rax, 0x20
    rax = t96;

    // 0x140c61891: shr rax, cl
    rax = t97;

    // 0x140c61894: imul rdx, rdi
    rdx = t98;

    // 0x140c61898: xor rax, r9
    rax = t99;

    // 0x140c6189b: imul rax, r8
    rax = t100;

    // 0x140c6189f: xor rdx, rax
    rdx = t101;

    // 0x140c618ac: mov r8, r10
    r8 = v4411;

    // 0x140c618af: xor r8, rdi
    r8 = t102;

    // 0x140c618b2: imul r8, rdi
    r8 = t103;

    // 0x140c618b6: mov rcx, r8
    rcx = v4533;

    // 0x140c618b9: shr rcx, 0x3c
    rcx = t104;

    // 0x140c618bd: mov r9, r8
    r9 = v4533;

    // 0x140c618c0: shr r9, 0x20
    r9 = t105;

    // 0x140c618c4: shr r9, cl
    r9 = t106;

    // 0x140c618d1: xor rcx, rdx
    rcx = t107;

    // 0x140c618d4: xor r9, r8
    r9 = t108;

    // 0x140c618d7: imul r9, rdi
    r9 = t109;

    // 0x140c618db: xor r9, rax
    r9 = t110;

    // 0x140c618e8: xor rdx, r9
    rdx = t111;

    // 0x140c618eb: or rdx, rcx
    rdx = t112;

    // 0x140c618f8: mov r8, r10
    r8 = v4411;

    // 0x140c618ff: xor r8, rdi
    r8 = t113;

    // 0x140c61902: imul r8, rdi
    r8 = t114;

    // 0x140c61906: mov rcx, r8
    rcx = v4627;

    // 0x140c61909: shr rcx, 0x3c
    rcx = t115;

    // 0x140c6190d: mov r9, r8
    r9 = v4627;

    // 0x140c61910: shr r9, 0x20
    r9 = t116;

    // 0x140c61914: shr r9, cl
    r9 = t117;

    // 0x140c61917: xor r9, r8
    r9 = t118;

    // 0x140c6191a: imul r9, rdi
    r9 = t119;

    // 0x140c6191e: xor r9, rax
    r9 = t120;

    // 0x140c6192b: xor rcx, r9
    rcx = t121;

    // 0x140c61938: sub r9, r14
    r9 = t122;

    // 0x140c6193b: mov r8, r12
    r8 = v2673;

    // 0x140c61942: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x140c6194d: lea rdi, [r14 + rsi]
    rdi = t123;

    // 0x140c61958: neg r14
    r14 = t124;

    // 0x140c61962: add r9, 0x1e88b
    r9 = t125;

    // 0x140c61969: imul r9, r13
    r9 = t126;

    // 0x140c6196d: mov rbx, r14
    rbx = v4732;

    // 0x140c61970: sub rbx, r9
    rbx = t127;

    // 0x140c61980: add r12, rbx
    r12 = t128;

    // 0x140c61987: imul r12, r11
    r12 = v4783;

    // 0x140c6198b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2807;

    // 0x140c6198f: mov r11, qword ptr [rbp - 0x10]
    r11 = v3373;

    // 0x140c6199a: sub rbx, r12
    rbx = t129;

    // 0x140c619a7: add rdi, rbx
    rdi = t130;

    // 0x140c619aa: imul rdi, rsi
    rdi = v4838;

    // 0x140c619ae: mov r14, rdi
    r14 = v4846;

    // 0x140c619b3: or rcx, rdx
    rcx = t131;

    // 0x140c619b6: sete sil
    rsi = t132;

    // 0x140c619c4: mov rdi, r10
    rdi = v4411;

    // 0x140c619c7: xor rdi, rdx
    rdi = t133;

    // 0x140c619ca: imul rdi, rdx
    rdi = t134;

    // 0x140c619ce: mov rcx, rdi
    rcx = v4879;

    // 0x140c619d1: shr rcx, 0x3c
    rcx = t135;

    // 0x140c619d5: mov r10, rdi
    r10 = v4879;

    // 0x140c619d8: shr r10, 0x20
    r10 = t136;

    // 0x140c619dc: shr r10, cl
    r10 = t137;

    // 0x140c619df: and esi, r11d
    rsi = t138;

    // 0x140c619e6: xor r10, rdi
    r10 = t139;

    // 0x140c619e9: imul r10, rdx
    r10 = t140;

    // 0x140c619ed: xor r10, rax
    r10 = t141;

    // 0x140c619f7: lea rax, [rbx + r10]
    rax = t142;

    // 0x140c619ff: sub rax, r14
    rax = t143;

    // 0x140c61a0c: add r11, rax
    r11 = t144;

    // 0x140c61a0f: imul r11, rsi
    r11 = t145;

    // 0x140c61a13: lea rcx, [r14 + r11]
    rcx = t146;

    // 0x140c61a1b: mov rax, rbx
    rax = v4828;

    // 0x140c61a1e: sub rax, rcx
    rax = t147;

    // 0x140c61a2b: add r13, rax
    r13 = t148;

    // 0x140c61a2e: mov rdi, qword ptr [r8 + 0x50]
    rdi = v2054;

    // 0x140c61a3c: mov rax, rdi
    rax = v5024;

    // 0x140c61a3f: xor rax, r15
    rax = t149;

    // 0x140c61a42: imul rax, r15
    rax = t150;

    // 0x140c61a46: mov rcx, rax
    rcx = v5037;

    // 0x140c61a49: shr rcx, 0x3c
    rcx = t151;

    // 0x140c61a4d: mov r10, rax
    r10 = v5037;

    // 0x140c61a50: shr r10, 0x20
    r10 = t152;

    // 0x140c61a54: shr r10, cl
    r10 = t153;

    // 0x140c61a57: xor r10, rax
    r10 = t154;

    // 0x140c61a64: mov rax, rdi
    rax = v5024;

    // 0x140c61a67: xor rax, r14
    rax = t155;

    // 0x140c61a6a: imul rax, r14
    rax = t156;

    // 0x140c61a6e: mov rcx, rax
    rcx = v5084;

    // 0x140c61a71: shr rcx, 0x3c
    rcx = t157;

    // 0x140c61a75: mov rdx, rax
    rdx = v5084;

    // 0x140c61a78: shr rdx, 0x20
    rdx = t158;

    // 0x140c61a7c: shr rdx, cl
    rdx = t159;

    // 0x140c61a7f: imul r10, r15
    r10 = t160;

    // 0x140c61a83: xor rdx, rax
    rdx = t161;

    // 0x140c61a86: imul rdx, r14
    rdx = t162;

    // 0x140c61a8a: xor r10, rdx
    r10 = t163;

    // 0x140c61a97: mov r14, rdi
    r14 = v5024;

    // 0x140c61a9a: xor r14, rax
    r14 = t164;

    // 0x140c61a9d: imul r14, rax
    r14 = t165;

    // 0x140c61aa1: mov rcx, r14
    rcx = v5146;

    // 0x140c61aa4: shr rcx, 0x3c
    rcx = t166;

    // 0x140c61aa8: mov r15, r14
    r15 = v5146;

    // 0x140c61aab: shr r15, 0x20
    r15 = t167;

    // 0x140c61aaf: shr r15, cl
    r15 = t168;

    // 0x140c61abc: xor rcx, r10
    rcx = t169;

    // 0x140c61abf: xor r15, r14
    r15 = t170;

    // 0x140c61ac2: imul r15, rax
    r15 = t171;

    // 0x140c61ac6: xor r15, rdx
    r15 = t172;

    // 0x140c61ad3: xor r10, r15
    r10 = t173;

    // 0x140c61ad6: or r10, rcx
    r10 = t174;

    // 0x140c61ae3: mov r14, rdi
    r14 = v5024;

    // 0x140c61aed: xor r14, rax
    r14 = t175;

    // 0x140c61af0: imul r14, rax
    r14 = t176;

    // 0x140c61af4: mov rcx, r14
    rcx = v5240;

    // 0x140c61af7: shr rcx, 0x3c
    rcx = t177;

    // 0x140c61afb: mov r15, r14
    r15 = v5240;

    // 0x140c61afe: shr r15, 0x20
    r15 = t178;

    // 0x140c61b02: shr r15, cl
    r15 = t179;

    // 0x140c61b05: xor r15, r14
    r15 = t180;

    // 0x140c61b08: imul r15, rax
    r15 = t181;

    // 0x140c61b0c: xor r15, rdx
    r15 = t182;

    // 0x140c61b19: xor rax, r15
    rax = t183;

    // 0x140c61b1c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3463;

    // 0x140c61b36: or rax, r10
    rax = t184;

    // 0x140c61b39: sete cl
    rcx = t185;

    // 0x140c61b3c: mov r15, rcx
    r15 = v5338;

    // 0x140c61b49: xor rdi, r8
    rdi = t186;

    // 0x140c61b4c: imul rdi, r8
    rdi = t187;

    // 0x140c61b50: mov rcx, rdi
    rcx = v5351;

    // 0x140c61b53: shr rcx, 0x3c
    rcx = t188;

    // 0x140c61b57: mov r10, rdi
    r10 = v5351;

    // 0x140c61b5a: shr r10, 0x20
    r10 = t189;

    // 0x140c61b5e: shr r10, cl
    r10 = t190;

    // 0x140c61b64: xor r10, rdi
    r10 = t191;

    // 0x140c61b67: imul r10, r8
    r10 = t192;

    // 0x140c61b6b: xor r10, rdx
    r10 = t193;

    // 0x140c61b72: add rbx, r10
    rbx = t194;

    // 0x140c61b75: sub rbx, qword ptr [rbp - 0x20]
    rbx = t195;

    // 0x140c61b79: sub rbx, r11
    rbx = t196;

    // 0x140c61b7c: sub rbx, r13
    rbx = v5432;

    // 0x140c61b89: add rax, rbx
    rax = t197;

    // 0x140c61b8c: add r9, qword ptr [rbp - 0x90]
    r9 = t198;

    // 0x140c61b93: add r9, r12
    r9 = t199;

    // 0x140c61b96: add r9, qword ptr [rbp - 0x28]
    r9 = t200;

    // 0x140c61b9a: add r9, r13
    r9 = v5474;

    // 0x140c61ba7: add rcx, r9
    rcx = t201;

    // 0x140c61bae: mov rbx, r15
    rbx = v5380;

    // 0x140c61bb8: add rcx, rax
    rcx = v5492;

    // 0x140c61bc9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4411;

    // 0x140c61bcd: mov rcx, rdi
    rcx = v5538;

    // 0x140c61bd0: and rcx, rdx
    rcx = t202;

    // 0x140c61bd3: mov eax, edi
    rax = t203;

    // 0x140c61bd5: and eax, 0x38e2f509
    rax = t204;

    // 0x140c61bda: add rax, rax
    rax = t205;

    // 0x140c61bdd: lea rsi, [rdi + 0x38e2f509]
    rsi = t206;

    // 0x140c61be4: and rsi, rdx
    rsi = t207;

    // 0x140c61be7: neg rax
    rax = t208;

    // 0x140c61bea: add rax, rdi
    rax = t209;

    // 0x140c61bed: add rax, 0x38e2f509
    rax = t210;

    // 0x140c61bf3: and rax, rdx
    rax = t211;

    // 0x140c61bf6: mov r9, rdi
    r9 = v5538;

    // 0x140c61bf9: shr r9, 0x21
    r9 = t212;

    // 0x140c61bfd: mov rdx, rdi
    rdx = v5538;

    // 0x140c61c00: shr rdx, 0x20
    rdx = t213;

    // 0x140c61c04: and edx, 0x7e1c5126
    rdx = t214;

    // 0x140c61c0f: seta dil
    rdi = t215;

    // 0x140c61c13: or edi, edx
    rdi = t216;

    // 0x140c61c18: adc r9d, 0
    r9 = t217;

    // 0x140c61c1c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x140c61c20: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x140c61c28: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x140c61c36: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x140c61c44: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x140c61c4f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3593;

    // 0x140c61c53: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3840;

    // 0x140c61c5a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3867;

    // 0x140c61c65: sub r9d, edi
    r9 = t218;

    // 0x140c61c68: add r9d, 0x3f0e2893
    r9 = t219;

    // 0x140c61c6f: shl r9, 0x21
    r9 = t220;

    // 0x140c61c73: or r9, rax
    r9 = t221;

    // 0x140c61c76: mov rax, r9
    rax = v5763;

    // 0x140c61c79: mov r15, qword ptr [rbp - 0x30]
    r15 = v3627;

    // 0x140c61c7d: sub rax, r15
    rax = t222;

    // 0x140c61c80: imul rax, qword ptr [rbp - 0x98]
    rax = t223;

    // 0x140c61c92: imul rcx, r15
    rcx = t224;

    // 0x140c61c96: sub rcx, rax
    rcx = t225;

    // 0x140c61c99: imul rcx, qword ptr [rbp - 8]
    rcx = v5792;

    // 0x140c61c9e: add rcx, rax
    rcx = t226;

    // 0x140c61ca1: mov r12, rcx
    r12 = v5804;

    // 0x140c61cae: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x140c61ccd: mov rax, rsi
    rax = v5842;

    // 0x140c61cd3: mov rdi, rax
    rdi = v5853;

    // 0x140c61ce8: mov rax, rcx
    rax = v5818;

    // 0x140c61cf1: add rax, rdi
    rax = v5858;

    // 0x140c61d00: mov rcx, rax
    rcx = v5889;

    // 0x140c61d06: add rcx, rcx
    rcx = v5909;

    // 0x140c61d09: lea rsi, [rax + rdi]
    rsi = v5905;

    // 0x140c61d0d: mov r10, rsi
    r10 = v5924;

    // 0x140c61d10: sub rsi, rcx
    rsi = v5924;

    // 0x140c61d16: mov rcx, rax
    rcx = v5889;

    // 0x140c61d4a: lea rax, [r12 + r15]
    rax = t227;

    // 0x140c61d4e: neg r12
    r12 = t228;

    // 0x140c61d51: mov rdx, r12
    rdx = v6039;

    // 0x140c61d54: sub rdx, r15
    rdx = t229;

    // 0x140c61d64: add rcx, rdx
    rcx = t230;

    // 0x140c61d67: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4810;

    // 0x140c61d6b: imul rcx, rdi
    rcx = v6080;

    // 0x140c61d6f: add rax, rcx
    rax = t231;

    // 0x140c61d72: sub r12, rcx
    r12 = t232;

    // 0x140c61d75: mov rcx, rbx
    rcx = v5504;

    // 0x140c61d78: or rcx, r14
    rcx = v5307;

    // 0x140c61d7b: mov rdx, rcx
    rdx = v6112;

    // 0x140c61d7e: mov r14, rcx
    r14 = v6112;

    // 0x140c61d81: mov r10, qword ptr [rbp - 0x10]
    r10 = v4909;

    // 0x140c61d85: or rdx, r10
    rdx = v6123;

    // 0x140c61d8c: imul r12, rdx
    r12 = t233;

    // 0x140c61d90: add r12, rax
    r12 = t234;

    // 0x140c61da1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2807;

    // 0x140c61da8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x140c61dac: sub r8, rcx
    r8 = t235;

    // 0x140c61db7: sub r8, rax
    r8 = t236;

    // 0x140c61dc4: add rax, r8
    rax = t237;

    // 0x140c61dd1: or rdx, qword ptr [rbp - 0x58]
    rdx = v3343;

    // 0x140c61dd5: or rdx, r10
    rdx = v6123;

    // 0x140c61dd8: mov rcx, r10
    rcx = v6123;

    // 0x140c61ddb: or rdx, r14
    rdx = v6238;

    // 0x140c61dde: imul rdx, rax
    rdx = t238;

    // 0x140c61def: add rax, rdx
    rax = t239;

    // 0x140c61df6: sub r11, r9
    r11 = t240;

    // 0x140c61dfb: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4276;

    // 0x140c61e02: or rdx, qword ptr [rbp - 0xe0]
    rdx = t241;

    // 0x140c61e09: sete al
    rax = t242;

    // 0x140c61e0c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4203;

    // 0x140c61e10: and edx, eax
    rdx = t243;

    // 0x140c61e12: mov rbx, rdx
    rbx = v6316;

    // 0x140c61e15: mov r10, rdx
    r10 = v6316;

    // 0x140c61e18: mov rax, qword ptr [rbp - 0x110]
    rax = v2826;

    // 0x140c61e1f: or r10, rax
    r10 = v6325;

    // 0x140c61e22: or rax, rdi
    rax = v6088;

    // 0x140c61e25: mov r15, qword ptr [rbp - 0x60]
    r15 = v3137;

    // 0x140c61e29: or r15, rax
    r15 = v6336;

    // 0x140c61e2c: or rax, rcx
    rax = t244;

    // 0x140c61e2f: mov rdi, r14
    rdi = v6121;

    // 0x140c61e32: or rax, r14
    rax = v6352;

    // 0x140c61e35: mov r8, qword ptr [rbp - 8]
    r8 = v4335;

    // 0x140c61e39: or rbx, r8
    rbx = t245;

    // 0x140c61e3c: or rbx, rax
    rbx = t246;

    // 0x140c61e3f: imul rbx, r11
    rbx = t247;

    // 0x140c61e43: add rbx, r9
    rbx = t248;

    // 0x140c61e54: mov rax, qword ptr [rbp - 0xb0]
    rax = v5024;

    // 0x140c61e5b: imul r12, rax
    r12 = t249;

    // 0x140c61e63: add r12, rax
    r12 = v6409;

    // 0x140c61e7d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5682;

    // 0x140c61e84: imul rdx, rsi
    rdx = t250;

    // 0x140c61e88: sub rsi, rax
    rsi = t251;

    // 0x140c61e95: add rsi, r13
    rsi = t252;

    // 0x140c61e98: or r10, r8
    r10 = t253;

    // 0x140c61e9f: imul r10, rsi
    r10 = t254;

    // 0x140c61ea3: lea r11, [rax + r10]
    r11 = t255;

    // 0x140c61ea7: mov r8, qword ptr [rbp - 0x50]
    r8 = v6187;

    // 0x140c61eab: sub r8, r11
    r8 = t256;

    // 0x140c61eb8: add r14, r8
    r14 = t257;

    // 0x140c61ebb: imul r14, qword ptr [rbp - 0x68]
    r14 = v6498;

    // 0x140c61ec0: sub rdx, r14
    rdx = t258;

    // 0x140c61ec3: sub rdx, rax
    rdx = t259;

    // 0x140c61ec6: sub rsi, r14
    rsi = t260;

    // 0x140c61ec9: sub rsi, r10
    rsi = t261;

    // 0x140c61ecc: sub rdx, r10
    rdx = t262;

    // 0x140c61ecf: mov r8, rcx
    r8 = v6245;

    // 0x140c61ed2: imul rsi, rcx
    rsi = t263;

    // 0x140c61ed6: sub rdx, rsi
    rdx = t264;

    // 0x140c61ed9: add rdx, r13
    rdx = t265;

    // 0x140c61edc: add r14, r11
    r14 = t266;

    // 0x140c61edf: add r14, rsi
    r14 = t267;

    // 0x140c61eec: add r13, r14
    r13 = t268;

    // 0x140c61ef3: add r13, rdx
    r13 = v6590;

    // 0x140c61f00: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5695;

    // 0x140c61f07: imul rbx, r10
    rbx = t269;

    // 0x140c61f0f: mov r14, rdi
    r14 = v6359;

    // 0x140c61f20: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2963;

    // 0x140c61f27: mov rdx, rdi
    rdx = v6637;

    // 0x140c61f2a: xor rdx, rax
    rdx = v6635;

    // 0x140c61f31: mov rcx, rdx
    rcx = v6648;

    // 0x140c61f38: mov rsi, rdx
    rsi = v6648;

    // 0x140c61f42: add rbx, r10
    rbx = v6612;

    // 0x140c61f4f: xor rdi, r10
    rdi = v6685;

    // 0x140c61f56: mov rcx, rdi
    rcx = v6694;

    // 0x140c61f5d: mov r11, rdi
    r11 = v6694;

    // 0x140c61fae: or r15, qword ptr [rbp - 0x120]
    r15 = v6345;

    // 0x140c61fb5: or r15, r8
    r15 = t270;

    // 0x140c61fb8: or r15, qword ptr [rbp - 0x118]
    r15 = v6790;

    // 0x140c61fbf: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3975;

    // 0x140c61fc6: lea rdx, [rax + rdi]
    rdx = v6804;

    // 0x140c61fca: imul r15, rdx
    r15 = t271;

    // 0x140c61fd8: imul rdx, rdi
    rdx = t272;

    // 0x140c61fdc: add rdx, rax
    rdx = v6814;

    // 0x140c61fdf: sub rdx, r15
    rdx = t273;

    // 0x140c61fe2: add r15, rcx
    r15 = t274;

    // 0x140c61fef: add r9, r15
    r9 = t275;

    // 0x140c61ff6: add r9, rdx
    r9 = v6844;

    // 0x140c62003: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4411;

    // 0x140c62007: mov rdx, rcx
    rdx = v6866;

    // 0x140c6200a: and rdx, rax
    rdx = t276;

    // 0x140c6200d: add rdx, rdx
    rdx = t277;

    // 0x140c62010: add rax, rcx
    rax = t278;

    // 0x140c62013: mov rsi, rax
    rsi = v6885;

    // 0x140c62016: sub rax, rdx
    rax = t279;

    // 0x140c62019: mov r14, rcx
    r14 = v6866;

    // 0x140c6201c: mov rdx, rcx
    rdx = v6866;

    // 0x140c62029: and r14, rcx
    r14 = t280;

    // 0x140c6202c: and rsi, rcx
    rsi = t281;

    // 0x140c6202f: and rax, rcx
    rax = t282;

    // 0x140c6203c: mov r11, qword ptr [rbp - 0x18]
    r11 = v2807;

    // 0x140c62043: mov r15, qword ptr [rbp - 0x20]
    r15 = v5708;

    // 0x140c62047: sub r15, rdi
    r15 = t283;

    // 0x140c62054: add r15, rcx
    r15 = t284;

    // 0x140c62057: mov r8, qword ptr [rbp - 0x70]
    r8 = v6462;

    // 0x140c6205b: imul r8, r15
    r8 = t285;

    // 0x140c6205f: mov r10, rdx
    r10 = v6905;

    // 0x140c62062: shr r10, 0x27
    r10 = t286;

    // 0x140c62066: shr rdx, 0x26
    rdx = t287;

    // 0x140c6206a: and edx, 0xbb8a12
    rdx = t288;

    // 0x140c62075: seta cl
    rcx = t289;

    // 0x140c62078: or ecx, edx
    rcx = t290;

    // 0x140c6207d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x140c62081: mov r14, qword ptr [rbp - 0x28]
    r14 = v5517;

    // 0x140c62088: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6147;

    // 0x140c62090: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6268;

    // 0x140c62098: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6388;

    // 0x140c620b9: mov r12, rsi
    r12 = v7024;

    // 0x140c620bc: adc r10d, 0
    r10 = t291;

    // 0x140c620c0: sub r10d, ecx
    r10 = t292;

    // 0x140c620c3: add r10d, 0x15dc509
    r10 = t293;

    // 0x140c620ca: shl r10, 0x27
    r10 = t294;

    // 0x140c620d8: add r10, rcx
    r10 = t295;

    // 0x140c620db: sub rax, r8
    rax = t296;

    // 0x140c620de: sub rax, rdi
    rax = t297;

    // 0x140c620e1: add r10, rax
    r10 = t298;

    // 0x140c620e4: mov r9, qword ptr [rbp - 0x68]
    r9 = v4810;

    // 0x140c620e8: imul r10, r9
    r10 = v7184;

    // 0x140c620ec: sub r15, r10
    r15 = t299;

    // 0x140c620ef: sub r15, r8
    r15 = t300;

    // 0x140c620f2: imul r15, qword ptr [rbp - 0x48]
    r15 = t301;

    // 0x140c620f7: add r8, rdi
    r8 = t302;

    // 0x140c620fa: add r8, r10
    r8 = t303;

    // 0x140c62107: add rax, r8
    rax = t304;

    // 0x140c6210a: add rax, r15
    rax = t305;

    // 0x140c62121: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4706;

    // 0x140c6213f: add rdx, qword ptr [rbp - 0xe8]
    rdx = t306;

    // 0x140c62146: mov r10, qword ptr [rbp - 8]
    r10 = v4335;

    // 0x140c6214a: imul rax, r10
    rax = v7292;

    // 0x140c6214e: sub rdx, rax
    rdx = t307;

    // 0x140c62151: mov rsi, rdx
    rsi = v7314;

    // 0x140c6215e: add rdx, rsi
    rdx = t308;

    // 0x140c62164: mov r11, qword ptr [rbp - 0x10]
    r11 = v4909;

    // 0x140c62168: imul rdx, r11
    rdx = t309;

    // 0x140c6216c: add rax, rdx
    rax = t310;

    // 0x140c62179: sub rcx, rax
    rcx = t311;

    // 0x140c62186: add rdx, rax
    rdx = t312;

    // 0x140c62189: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6359;

    // 0x140c62191: add rdx, rcx
    rdx = v7368;

    // 0x140c6219c: mov r8, qword ptr [rbp - 0x128]
    r8 = v3512;

    // 0x140c621a3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4732;

    // 0x140c621aa: sub rcx, r8
    rcx = t313;

    // 0x140c621b7: add rax, rcx
    rax = t314;

    // 0x140c621c2: add rcx, qword ptr [rbp - 0x40]
    rcx = t315;

    // 0x140c621c6: sub rcx, rax
    rcx = v7427;

    // 0x140c621c9: mov rdx, rcx
    rdx = v7435;

    // 0x140c621d6: add rcx, rdx
    rcx = t316;

    // 0x140c621e1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4719;

    // 0x140c621e8: add rdx, r8
    rdx = t317;

    // 0x140c621eb: add rdx, rax
    rdx = v7461;

    // 0x140c621f8: add rax, rdx
    rax = t318;

    // 0x140c621fb: add rax, rcx
    rax = v7479;

    // 0x140c62210: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4315;

    // 0x140c62217: imul rax, rdi
    rax = t319;

    // 0x140c62225: imul rdi, rcx
    rdi = t320;

    // 0x140c62233: add rcx, rdi
    rcx = t321;

    // 0x140c62236: imul rcx, r10
    rcx = v7522;

    // 0x140c6223a: sub rdi, rcx
    rdi = t322;

    // 0x140c62247: add rdx, rdi
    rdx = t323;

    // 0x140c6224a: imul rdx, r9
    rdx = v7544;

    // 0x140c6224e: sub rdi, rdx
    rdi = t324;

    // 0x140c6225b: add rsi, rdi
    rsi = t325;

    // 0x140c6225e: imul rsi, r11
    rsi = t326;

    // 0x140c62262: sub rdi, rsi
    rdi = t327;

    // 0x140c62265: mov r9, rdi
    r9 = v7578;

    // 0x140c62272: add rdi, r9
    rdi = t328;

    // 0x140c62279: add rax, r8
    rax = t329;

    // 0x140c6227c: add rax, rcx
    rax = t330;

    // 0x140c6227f: add rax, rdx
    rax = t331;

    // 0x140c62282: add rax, rsi
    rax = t332;

    // 0x140c62285: add rax, rdi
    rax = v7626;

    // 0x140c62292: add rcx, rax
    rcx = t333;

    // 0x140c62295: add rcx, r14
    rcx = t334;

    // 0x140c6229f: pop rbp
    rbp = v2057;

    // 0x1403bc4c5: mov rsp, r12
    rsp = v7122;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7039;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7052;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7065;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6419;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6602;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6677;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6856;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7244;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fa95: mov rsi, r8
    rsi = v7692;

    // 0x14008fa98: mov rax, rcx
    rax = v7686;

    // 0x14008fa9b: movabs r8, 0x34bbb8017659093c
    r8 = 0x34bbb8017659093c;

    // 0x14008faa5: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008faaf: mov r10, rdx
    r10 = v7742;

    // 0x14008fab2: imul r10, r9
    r10 = t335;

    // 0x14008fab6: mov rbx, r10
    rbx = v7830;

    // 0x14008fab9: shr rbx, 0x20
    rbx = t336;

    // 0x14008fabd: mov rcx, r10
    rcx = v7830;

    // 0x14008fac0: shr rcx, 0x3c
    rcx = t337;

    // 0x14008fac4: shr rbx, cl
    rbx = t338;

    // 0x14008fac7: xor rbx, r10
    rbx = t339;

    // 0x14008faca: imul rbx, r9
    rbx = t340;

    // 0x14008face: xor rbx, rdx
    rbx = t341;

    // 0x14008fad4: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008fae7: imul rax, rbx
    rax = t342;

    // 0x14008faf5: xor rdi, rdx
    rdi = t343;

    // 0x14008faf8: xor rdi, rax
    rdi = t344;

    // 0x14008fafb: imul rbx, r8
    rbx = t345;

    // 0x14008fb06: sub rax, rbx
    rax = t346;

    // 0x14008fb09: mov rcx, rdi
    rcx = v7905;

    // 0x14008fb0c: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t347;
    *(uint8_t*)0x7fff001fee4e = t348;
    *(uint8_t*)0x7fff001fee4d = t349;
    *(uint8_t*)0x7fff001fee4c = t350;
    *(uint8_t*)0x7fff001fee4b = t351;
    *(uint8_t*)0x7fff001fee4a = t352;
    *(uint8_t*)0x7fff001fee49 = t353;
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
    *(uint8_t*)0x7fff001fee77 = t354;
    *(uint8_t*)0x7fff001fee76 = t355;
    *(uint8_t*)0x7fff001fee75 = t356;
    *(uint8_t*)0x7fff001fee74 = t357;
    *(uint8_t*)0x7fff001fee73 = t358;
    *(uint8_t*)0x7fff001fee72 = t359;
    *(uint8_t*)0x7fff001fee71 = t360;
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
    *(uint8_t*)0x7fff001fee97 = t361;
    *(uint8_t*)0x7fff001fee96 = t362;
    *(uint8_t*)0x7fff001fee95 = t363;
    *(uint8_t*)0x7fff001fee94 = t364;
    *(uint8_t*)0x7fff001fee93 = t365;
    *(uint8_t*)0x7fff001fee92 = t366;
    *(uint8_t*)0x7fff001fee91 = t367;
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
    *(uint8_t*)0x7fff001feecf = t368;
    *(uint8_t*)0x7fff001feece = t369;
    *(uint8_t*)0x7fff001feecd = t370;
    *(uint8_t*)0x7fff001feecc = t371;
    *(uint8_t*)0x7fff001feecb = t372;
    *(uint8_t*)0x7fff001feeca = t373;
    *(uint8_t*)0x7fff001feec9 = t374;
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
    *(uint8_t*)0x7fff001fee27 = t375;
    *(uint8_t*)0x7fff001fee26 = t376;
    *(uint8_t*)0x7fff001fee25 = t377;
    *(uint8_t*)0x7fff001fee24 = t378;
    *(uint8_t*)0x7fff001fee23 = t379;
    *(uint8_t*)0x7fff001fee22 = t380;
    *(uint8_t*)0x7fff001fee21 = t381;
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
    *(uint8_t*)0x7fff001fef2f = t382;
    *(uint8_t*)0x7fff001fef2e = t383;
    *(uint8_t*)0x7fff001fef2d = t384;
    *(uint8_t*)0x7fff001fef2c = t385;
    *(uint8_t*)0x7fff001fef2b = t386;
    *(uint8_t*)0x7fff001fef2a = t387;
    *(uint8_t*)0x7fff001fef29 = t388;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t389;
    *(uint8_t*)0x7fff001fef3e = t390;
    *(uint8_t*)0x7fff001fef3d = t391;
    *(uint8_t*)0x7fff001fef3c = t392;
    *(uint8_t*)0x7fff001fef3b = t393;
    *(uint8_t*)0x7fff001fef3a = t394;
    *(uint8_t*)0x7fff001fef39 = t395;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t396;
    *(uint8_t*)0x7fff001fef46 = t397;
    *(uint8_t*)0x7fff001fef45 = t398;
    *(uint8_t*)0x7fff001fef44 = t399;
    *(uint8_t*)0x7fff001fef43 = t400;
    *(uint8_t*)0x7fff001fef42 = t401;
    *(uint8_t*)0x7fff001fef41 = t402;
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
    *(uint8_t*)0x7fff001fef67 = t403;
    *(uint8_t*)0x7fff001fef66 = t404;
    *(uint8_t*)0x7fff001fef65 = t405;
    *(uint8_t*)0x7fff001fef64 = t406;
    *(uint8_t*)0x7fff001fef63 = t407;
    *(uint8_t*)0x7fff001fef62 = t408;
    *(uint8_t*)0x7fff001fef61 = t409;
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
    *(uint8_t*)0x7fff001fef97 = t410;
    *(uint8_t*)0x7fff001fef96 = t411;
    *(uint8_t*)0x7fff001fef95 = t412;
    *(uint8_t*)0x7fff001fef94 = t413;
    *(uint8_t*)0x7fff001fef93 = t414;
    *(uint8_t*)0x7fff001fef92 = t415;
    *(uint8_t*)0x7fff001fef91 = t416;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t417;
    *(uint8_t*)0x7fff001fef9e = t418;
    *(uint8_t*)0x7fff001fef9d = t419;
    *(uint8_t*)0x7fff001fef9c = t420;
    *(uint8_t*)0x7fff001fef9b = t421;
    *(uint8_t*)0x7fff001fef9a = t422;
    *(uint8_t*)0x7fff001fef99 = t423;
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
    *(uint8_t*)0x7fff001fefb7 = t424;
    *(uint8_t*)0x7fff001fefb6 = t425;
    *(uint8_t*)0x7fff001fefb5 = t426;
    *(uint8_t*)0x7fff001fefb4 = t427;
    *(uint8_t*)0x7fff001fefb3 = t428;
    *(uint8_t*)0x7fff001fefb2 = t429;
    *(uint8_t*)0x7fff001fefb1 = t430;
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

    // 0x140409c7e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424a3582: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424a3593: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c612d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t403;
    *(uint8_t*)0x7fff001fee36 = t404;
    *(uint8_t*)0x7fff001fee35 = t405;
    *(uint8_t*)0x7fff001fee34 = t406;
    *(uint8_t*)0x7fff001fee33 = t407;
    *(uint8_t*)0x7fff001fee32 = t408;
    *(uint8_t*)0x7fff001fee31 = t409;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c612f2: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x140c6130a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x62f35f623544bf3f;

    // 0x140c61310: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2826;

    // 0x140c61323: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x62f35f623544bf40;

    // 0x140c61343: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x140c613ce: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3039;

    // 0x140c613e2: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2963;

    // 0x140c6141e: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3137;

    // 0x140c61466: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6146d: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3241;

    // 0x140c61481: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3258;

    // 0x140c614bc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x84145c3930eb021;

    // 0x140c614c2: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3343;

    // 0x140c614d2: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x84145c3930eb022;

    // 0x140c614ff: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3373;

    // 0x140c61513: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x92;
    *(uint8_t*)0x7fff001fee1e = 0x3c;
    *(uint8_t*)0x7fff001fee1d = 0x5b;
    *(uint8_t*)0x7fff001fee1c = 0xa9;
    *(uint8_t*)0x7fff001fee1b = 0x1e;
    *(uint8_t*)0x7fff001fee1a = 0x78;
    *(uint8_t*)0x7fff001fee19 = 0x65;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x140c61517: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfce8301235ee0164;

    // 0x140c6151e: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3463;

    // 0x140c61554: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3512;

    // 0x140c615a2: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3593;

    // 0x140c61628: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t431;
    *(uint8_t*)0x7fff001fee06 = t432;
    *(uint8_t*)0x7fff001fee05 = t433;
    *(uint8_t*)0x7fff001fee04 = t434;
    *(uint8_t*)0x7fff001fee03 = t435;
    *(uint8_t*)0x7fff001fee02 = t436;
    *(uint8_t*)0x7fff001fee01 = t437;
    *(uint64_t*)0x7fff001fee00 = v3627;

    // 0x140c61673: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3840;

    // 0x140c61681: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3867;

    // 0x140c616cd: cmp rbx, rcx
    *(bytes<0>*)<sym> = t438;

    // 0x140c61701: and r14d, edi
    *(bytes<0>*)<sym> = t439;

    // 0x140c6174b: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t440;
    *(uint8_t*)0x7fff001fed2e = t441;
    *(uint8_t*)0x7fff001fed2d = t442;
    *(uint8_t*)0x7fff001fed2c = t443;
    *(uint8_t*)0x7fff001fed2b = t444;
    *(uint8_t*)0x7fff001fed2a = t445;
    *(uint8_t*)0x7fff001fed29 = t446;
    *(uint64_t*)0x7fff001fed28 = v3975;

    // 0x140c61777: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t447;
    *(uint8_t*)0x7fff001fed56 = t448;
    *(uint8_t*)0x7fff001fed55 = t449;
    *(uint8_t*)0x7fff001fed54 = t450;
    *(uint8_t*)0x7fff001fed53 = t451;
    *(uint8_t*)0x7fff001fed52 = t452;
    *(uint8_t*)0x7fff001fed51 = t453;
    *(uint64_t*)0x7fff001fed50 = v4151;

    // 0x140c6179a: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4203;

    // 0x140c617da: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t454;
    *(uint8_t*)0x7fff001fed5e = t455;
    *(uint8_t*)0x7fff001fed5d = t456;
    *(uint8_t*)0x7fff001fed5c = t457;
    *(uint8_t*)0x7fff001fed5b = t458;
    *(uint8_t*)0x7fff001fed5a = t459;
    *(uint8_t*)0x7fff001fed59 = t460;
    *(uint64_t*)0x7fff001fed58 = v4276;

    // 0x140c617f4: and r13d, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x140c617f7: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t462;
    *(uint8_t*)0x7fff001fed9e = t463;
    *(uint8_t*)0x7fff001fed9d = t464;
    *(uint8_t*)0x7fff001fed9c = t465;
    *(uint8_t*)0x7fff001fed9b = t466;
    *(uint8_t*)0x7fff001fed9a = t467;
    *(uint8_t*)0x7fff001fed99 = t468;
    *(uint64_t*)0x7fff001fed98 = v4315;

    // 0x140c61838: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x54;
    *(uint8_t*)0x7fff001fed46 = 0x5b;
    *(uint8_t*)0x7fff001fed45 = 0x83;
    *(uint8_t*)0x7fff001fed44 = 0xbc;
    *(uint8_t*)0x7fff001fed43 = 0x19;
    *(uint8_t*)0x7fff001fed42 = 0x26;
    *(uint8_t*)0x7fff001fed41 = 0xaa;
    *(uint64_t*)0x7fff001fed40 = v4393;

    // 0x140c618fb: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t469;
    *(uint8_t*)0x7fff001fedbe = t470;
    *(uint8_t*)0x7fff001fedbd = t471;
    *(uint8_t*)0x7fff001fedbc = t472;
    *(uint8_t*)0x7fff001fedbb = t473;
    *(uint8_t*)0x7fff001fedba = t474;
    *(uint8_t*)0x7fff001fedb9 = t475;
    *(uint64_t*)0x7fff001fedb8 = v4411;

    // 0x140c6193e: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140c61946: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x30;
    *(uint8_t*)0x7fff001fed3e = 0xf7;
    *(uint8_t*)0x7fff001fed3d = 0x2a;
    *(uint8_t*)0x7fff001fed3c = 0xbb;
    *(uint8_t*)0x7fff001fed3b = 0xf3;
    *(uint8_t*)0x7fff001fed3a = 0xf2;
    *(uint8_t*)0x7fff001fed39 = 0x6;
    *(uint64_t*)0x7fff001fed38 = v4706;

    // 0x140c61951: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t476;
    *(uint8_t*)0x7fff001feda6 = t477;
    *(uint8_t*)0x7fff001feda5 = t478;
    *(uint8_t*)0x7fff001feda4 = t479;
    *(uint8_t*)0x7fff001feda3 = t480;
    *(uint8_t*)0x7fff001feda2 = t481;
    *(uint8_t*)0x7fff001feda1 = t482;
    *(uint64_t*)0x7fff001feda0 = v4719;

    // 0x140c6195b: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t483;
    *(uint8_t*)0x7fff001fed36 = t484;
    *(uint8_t*)0x7fff001fed35 = t485;
    *(uint8_t*)0x7fff001fed34 = t486;
    *(uint8_t*)0x7fff001fed33 = t487;
    *(uint8_t*)0x7fff001fed32 = t488;
    *(uint8_t*)0x7fff001fed31 = t489;
    *(uint64_t*)0x7fff001fed30 = v4732;

    // 0x140c61983: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4335;

    // 0x140c61996: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4810;

    // 0x140c619df: and esi, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x140c619e2: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t491;
    *(uint8_t*)0x7fff001fee26 = t492;
    *(uint8_t*)0x7fff001fee25 = t493;
    *(uint8_t*)0x7fff001fee24 = t494;
    *(uint8_t*)0x7fff001fee23 = t495;
    *(uint8_t*)0x7fff001fee22 = t496;
    *(uint8_t*)0x7fff001fee21 = t497;
    *(uint64_t*)0x7fff001fee20 = v4909;

    // 0x140c619f0: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t498;
    *(uint8_t*)0x7fff001fed4e = t499;
    *(uint8_t*)0x7fff001fed4d = t500;
    *(uint8_t*)0x7fff001fed4c = t501;
    *(uint8_t*)0x7fff001fed4b = t502;
    *(uint8_t*)0x7fff001fed4a = t503;
    *(uint8_t*)0x7fff001fed49 = t504;
    *(uint64_t*)0x7fff001fed48 = v4938;

    // 0x140c619fb: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t505;
    *(uint8_t*)0x7fff001fee16 = t506;
    *(uint8_t*)0x7fff001fee15 = t507;
    *(uint8_t*)0x7fff001fee14 = t508;
    *(uint8_t*)0x7fff001fee13 = t509;
    *(uint8_t*)0x7fff001fee12 = t510;
    *(uint8_t*)0x7fff001fee11 = t511;
    *(uint64_t*)0x7fff001fee10 = v4850;

    // 0x140c61a17: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t512;
    *(uint8_t*)0x7fff001fee0e = t513;
    *(uint8_t*)0x7fff001fee0d = t514;
    *(uint8_t*)0x7fff001fee0c = t515;
    *(uint8_t*)0x7fff001fee0b = t516;
    *(uint8_t*)0x7fff001fee0a = t517;
    *(uint8_t*)0x7fff001fee09 = t518;
    *(uint64_t*)0x7fff001fee08 = v4991;

    // 0x140c61ae6: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t519;
    *(uint8_t*)0x7fff001fed86 = t520;
    *(uint8_t*)0x7fff001fed85 = t521;
    *(uint8_t*)0x7fff001fed84 = t522;
    *(uint8_t*)0x7fff001fed83 = t523;
    *(uint8_t*)0x7fff001fed82 = t524;
    *(uint8_t*)0x7fff001fed81 = t525;
    *(uint64_t*)0x7fff001fed80 = v5024;

    // 0x140c61b2d: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5307;

    // 0x140c61b6e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t526;
    *(uint8_t*)0x7fff001fedf6 = t527;
    *(uint8_t*)0x7fff001fedf5 = t528;
    *(uint8_t*)0x7fff001fedf4 = t529;
    *(uint8_t*)0x7fff001fedf3 = t530;
    *(uint8_t*)0x7fff001fedf2 = t531;
    *(uint8_t*)0x7fff001fedf1 = t532;
    *(uint64_t*)0x7fff001fedf0 = v5398;

    // 0x140c61bb1: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5380;

    // 0x140c61bbb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t533;
    *(uint8_t*)0x7fff001fee0e = t534;
    *(uint8_t*)0x7fff001fee0d = t535;
    *(uint8_t*)0x7fff001fee0c = t536;
    *(uint8_t*)0x7fff001fee0b = t537;
    *(uint8_t*)0x7fff001fee0a = t538;
    *(uint8_t*)0x7fff001fee09 = t539;
    *(uint64_t*)0x7fff001fee08 = v5517;

    // 0x140c61bd3: mov eax, edi
    *(bytes<0>*)<sym> = t540;

    // 0x140c61bd5: and eax, 0x38e2f509
    *(bytes<0>*)<sym> = t541;

    // 0x140c61c04: and edx, 0x7e1c5126
    *(bytes<0>*)<sym> = t542;

    // 0x140c61c0c: cmp rax, rsi
    *(bytes<0>*)<sym> = t543;

    // 0x140c61c13: or edi, edx
    *(bytes<0>*)<sym> = t544;

    // 0x140c61c15: cmp rsi, rcx
    *(bytes<0>*)<sym> = t545;

    // 0x140c61c18: adc r9d, 0
    *(bytes<0>*)<sym> = t546;

    // 0x140c61c2f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t547;
    *(uint8_t*)0x7fff001fed96 = t548;
    *(uint8_t*)0x7fff001fed95 = t549;
    *(uint8_t*)0x7fff001fed94 = t550;
    *(uint8_t*)0x7fff001fed93 = t551;
    *(uint8_t*)0x7fff001fed92 = t552;
    *(uint8_t*)0x7fff001fed91 = t553;
    *(uint64_t*)0x7fff001fed90 = v5682;

    // 0x140c61c3d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t554;
    *(uint8_t*)0x7fff001fed8e = t555;
    *(uint8_t*)0x7fff001fed8d = t556;
    *(uint8_t*)0x7fff001fed8c = t557;
    *(uint8_t*)0x7fff001fed8b = t558;
    *(uint8_t*)0x7fff001fed8a = t559;
    *(uint8_t*)0x7fff001fed89 = t560;
    *(uint64_t*)0x7fff001fed88 = v5695;

    // 0x140c61c4b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t561;
    *(uint8_t*)0x7fff001fee16 = t562;
    *(uint8_t*)0x7fff001fee15 = t563;
    *(uint8_t*)0x7fff001fee14 = t564;
    *(uint8_t*)0x7fff001fee13 = t565;
    *(uint8_t*)0x7fff001fee12 = t566;
    *(uint8_t*)0x7fff001fee11 = t567;
    *(uint64_t*)0x7fff001fee10 = v5708;

    // 0x140c61c61: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfa;
    *(uint64_t*)0x7fff001ff008 = v5721;

    // 0x140c61c65: sub r9d, edi
    *(bytes<0>*)<sym> = t568;

    // 0x140c61c68: add r9d, 0x3f0e2893
    *(bytes<0>*)<sym> = t569;

    // 0x140c61d3a: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c61d42: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c61d88: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t570;
    *(uint8_t*)0x7fff001fedee = t571;
    *(uint8_t*)0x7fff001feded = t572;
    *(uint8_t*)0x7fff001fedec = t573;
    *(uint8_t*)0x7fff001fedeb = t495;
    *(uint8_t*)0x7fff001fedea = t496;
    *(uint8_t*)0x7fff001fede9 = t497;
    *(uint64_t*)0x7fff001fede8 = v6125;

    // 0x140c61d93: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t574;
    *(uint8_t*)0x7fff001fedfe = t575;
    *(uint8_t*)0x7fff001fedfd = t576;
    *(uint8_t*)0x7fff001fedfc = t577;
    *(uint8_t*)0x7fff001fedfb = t578;
    *(uint8_t*)0x7fff001fedfa = t579;
    *(uint8_t*)0x7fff001fedf9 = t580;
    *(uint64_t*)0x7fff001fedf8 = v6147;

    // 0x140c61db3: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xa9;
    *(uint8_t*)0x7fff001fede6 = 0xf1;
    *(uint8_t*)0x7fff001fede5 = 0xc4;
    *(uint8_t*)0x7fff001fede4 = 0xa1;
    *(uint8_t*)0x7fff001fede3 = 0x68;
    *(uint8_t*)0x7fff001fede2 = 0x1a;
    *(uint8_t*)0x7fff001fede1 = 0x20;
    *(uint64_t*)0x7fff001fede0 = v6187;

    // 0x140c61df2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t581;
    *(uint8_t*)0x7fff001fedde = t582;
    *(uint8_t*)0x7fff001feddd = t583;
    *(uint8_t*)0x7fff001feddc = t584;
    *(uint8_t*)0x7fff001feddb = t585;
    *(uint8_t*)0x7fff001fedda = t586;
    *(uint8_t*)0x7fff001fedd9 = t587;
    *(uint64_t*)0x7fff001fedd8 = v6268;

    // 0x140c61e10: and edx, eax
    *(bytes<0>*)<sym> = t588;

    // 0x140c61e46: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t589;
    *(uint8_t*)0x7fff001fedd6 = t590;
    *(uint8_t*)0x7fff001fedd5 = t591;
    *(uint8_t*)0x7fff001fedd4 = t592;
    *(uint8_t*)0x7fff001fedd3 = t593;
    *(uint8_t*)0x7fff001fedd2 = t594;
    *(uint8_t*)0x7fff001fedd1 = t595;
    *(uint64_t*)0x7fff001fedd0 = v6388;

    // 0x140c61e9b: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t596;
    *(uint8_t*)0x7fff001fedc6 = t597;
    *(uint8_t*)0x7fff001fedc5 = t598;
    *(uint8_t*)0x7fff001fedc4 = t599;
    *(uint8_t*)0x7fff001fedc3 = t600;
    *(uint8_t*)0x7fff001fedc2 = t601;
    *(uint8_t*)0x7fff001fedc1 = t602;
    *(uint64_t*)0x7fff001fedc0 = v6462;

    // 0x140c61f12: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6359;

    // 0x140c6206a: and edx, 0xbb8a12
    *(bytes<0>*)<sym> = t603;

    // 0x140c62072: cmp rax, rsi
    *(bytes<0>*)<sym> = t604;

    // 0x140c62078: or ecx, edx
    *(bytes<0>*)<sym> = t605;

    // 0x140c6207a: cmp rsi, r14
    *(bytes<0>*)<sym> = t606;

    // 0x140c62085: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fee47 = t607;
    *(uint8_t*)0x7fff001fee46 = t608;
    *(uint8_t*)0x7fff001fee45 = t609;
    *(uint8_t*)0x7fff001fee44 = t610;
    *(uint8_t*)0x7fff001fee43 = t611;
    *(uint8_t*)0x7fff001fee42 = t612;
    *(uint8_t*)0x7fff001fee41 = t613;
    *(uint64_t*)0x7fff001fee40 = v7026;

    // 0x140c6208c: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t614;
    *(uint8_t*)0x7fff001fee4e = t615;
    *(uint8_t*)0x7fff001fee4d = t616;
    *(uint8_t*)0x7fff001fee4c = t617;
    *(uint8_t*)0x7fff001fee4b = t618;
    *(uint8_t*)0x7fff001fee4a = t619;
    *(uint8_t*)0x7fff001fee49 = t620;
    *(uint64_t*)0x7fff001fee48 = v7039;

    // 0x140c62094: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t621;
    *(uint8_t*)0x7fff001fee76 = t622;
    *(uint8_t*)0x7fff001fee75 = t623;
    *(uint8_t*)0x7fff001fee74 = t624;
    *(uint8_t*)0x7fff001fee73 = t625;
    *(uint8_t*)0x7fff001fee72 = t626;
    *(uint8_t*)0x7fff001fee71 = t627;
    *(uint64_t*)0x7fff001fee70 = v7052;

    // 0x140c6209c: mov qword ptr [rsi + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t628;
    *(uint8_t*)0x7fff001fee8e = t629;
    *(uint8_t*)0x7fff001fee8d = t630;
    *(uint8_t*)0x7fff001fee8c = t631;
    *(uint8_t*)0x7fff001fee8b = t632;
    *(uint8_t*)0x7fff001fee8a = t633;
    *(uint8_t*)0x7fff001fee89 = t634;
    *(uint64_t*)0x7fff001fee88 = v7065;

    // 0x140c620a0: mov qword ptr [rsi + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t635;
    *(uint8_t*)0x7fff001fee96 = t636;
    *(uint8_t*)0x7fff001fee95 = t637;
    *(uint8_t*)0x7fff001fee94 = t638;
    *(uint8_t*)0x7fff001fee93 = t639;
    *(uint8_t*)0x7fff001fee92 = t640;
    *(uint8_t*)0x7fff001fee91 = t641;
    *(uint64_t*)0x7fff001fee90 = v6419;

    // 0x140c620a4: mov qword ptr [rsi + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t642;
    *(uint8_t*)0x7fff001fef46 = t643;
    *(uint8_t*)0x7fff001fef45 = t644;
    *(uint8_t*)0x7fff001fef44 = t645;
    *(uint8_t*)0x7fff001fef43 = t646;
    *(uint8_t*)0x7fff001fef42 = t647;
    *(uint8_t*)0x7fff001fef41 = t648;
    *(uint64_t*)0x7fff001fef40 = v6602;

    // 0x140c620ab: mov qword ptr [rsi + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t649;
    *(uint8_t*)0x7fff001fef66 = t650;
    *(uint8_t*)0x7fff001fef65 = t651;
    *(uint8_t*)0x7fff001fef64 = t652;
    *(uint8_t*)0x7fff001fef63 = t653;
    *(uint8_t*)0x7fff001fef62 = t654;
    *(uint8_t*)0x7fff001fef61 = t655;
    *(uint64_t*)0x7fff001fef60 = v6677;

    // 0x140c620b2: mov qword ptr [rsi + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t656;
    *(uint8_t*)0x7fff001fef9e = t657;
    *(uint8_t*)0x7fff001fef9d = t658;
    *(uint8_t*)0x7fff001fef9c = t659;
    *(uint8_t*)0x7fff001fef9b = t660;
    *(uint8_t*)0x7fff001fef9a = t661;
    *(uint8_t*)0x7fff001fef99 = t662;
    *(uint64_t*)0x7fff001fef98 = v6856;

    // 0x140c620bc: adc r10d, 0
    *(bytes<0>*)<sym> = t663;

    // 0x140c620c0: sub r10d, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x140c620c3: add r10d, 0x15dc509
    *(bytes<0>*)<sym> = t665;

    // 0x140c6210d: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t666;
    *(uint8_t*)0x7fff001fefb6 = t667;
    *(uint8_t*)0x7fff001fefb5 = t668;
    *(uint8_t*)0x7fff001fefb4 = t669;
    *(uint8_t*)0x7fff001fefb3 = t670;
    *(uint8_t*)0x7fff001fefb2 = t671;
    *(uint8_t*)0x7fff001fefb1 = t672;
    *(uint64_t*)0x7fff001fefb0 = v7244;

    // 0x140c62194: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t673;
    *(uint8_t*)0x7fff001fefde = t674;
    *(uint8_t*)0x7fff001fefdd = t675;
    *(uint8_t*)0x7fff001fefdc = t676;
    *(uint8_t*)0x7fff001fefdb = t677;
    *(uint8_t*)0x7fff001fefda = t678;
    *(uint8_t*)0x7fff001fefd9 = t679;
    *(uint64_t*)0x7fff001fefd8 = v7382;

    // 0x140c621fe: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t680;
    *(uint8_t*)0x7fff001fefe6 = t681;
    *(uint8_t*)0x7fff001fefe5 = t682;
    *(uint8_t*)0x7fff001fefe4 = t683;
    *(uint8_t*)0x7fff001fefe3 = t684;
    *(uint8_t*)0x7fff001fefe2 = t685;
    *(uint8_t*)0x7fff001fefe1 = t686;
    *(uint64_t*)0x7fff001fefe0 = v7487;

    // 0x1403bc4c8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1403bc4cd;

    // 0x1403bc4d5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x1403bc4d9;

    // 0x14008fa8c: push r14
    *(uint8_t*)0x7fff001feff7 = t687;
    *(uint8_t*)0x7fff001feff6 = t688;
    *(uint8_t*)0x7fff001feff5 = t689;
    *(uint8_t*)0x7fff001feff4 = t690;
    *(uint8_t*)0x7fff001feff3 = t691;
    *(uint8_t*)0x7fff001feff2 = t692;
    *(uint8_t*)0x7fff001feff1 = t693;
    *(uint64_t*)0x7fff001feff0 = v7698;

    // 0x14008fa8e: push rsi
    *(uint8_t*)0x7fff001fefef = t694;
    *(uint8_t*)0x7fff001fefee = t695;
    *(uint8_t*)0x7fff001fefed = t696;
    *(uint8_t*)0x7fff001fefec = t697;
    *(uint8_t*)0x7fff001fefeb = t698;
    *(uint8_t*)0x7fff001fefea = t699;
    *(uint8_t*)0x7fff001fefe9 = t700;
    *(uint64_t*)0x7fff001fefe8 = v7706;

    // 0x14008fa8f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t701;
    *(uint8_t*)0x7fff001fefe6 = t702;
    *(uint8_t*)0x7fff001fefe5 = t703;
    *(uint8_t*)0x7fff001fefe4 = t704;
    *(uint8_t*)0x7fff001fefe3 = t705;
    *(uint8_t*)0x7fff001fefe2 = t706;
    *(uint8_t*)0x7fff001fefe1 = t707;
    *(uint64_t*)0x7fff001fefe0 = v7738;

    // 0x14008fa90: push rbx
    *(uint8_t*)0x7fff001fefdf = t708;
    *(uint8_t*)0x7fff001fefde = t709;
    *(uint8_t*)0x7fff001fefdd = t710;
    *(uint8_t*)0x7fff001fefdc = t711;
    *(uint8_t*)0x7fff001fefdb = t712;
    *(uint8_t*)0x7fff001fefda = t713;
    *(uint8_t*)0x7fff001fefd9 = t714;
    *(uint64_t*)0x7fff001fefd8 = v7736;

    // 0x14008fad1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff0b7 = t715;
    *(uint8_t*)0x7fff001ff0b6 = t716;
    *(uint8_t*)0x7fff001ff0b5 = t717;
    *(uint8_t*)0x7fff001ff0b4 = t718;
    *(uint8_t*)0x7fff001ff0b3 = t719;
    *(uint8_t*)0x7fff001ff0b2 = t720;
    *(uint8_t*)0x7fff001ff0b1 = t721;
    *(uint64_t*)0x7fff001ff0b0 = v7822;

    // 0x14008fb0c: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14008fb0e;

    // 0x66aa9cf2e0932ec8: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t722;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t722;

    // 0x66aa9cf2e0932eca: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t723;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t723;

    // 0x66aa9cf2e0932ecc: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t724;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t724;

    // 0x66aa9cf2e0932ece: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t725;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t725;

    // 0x66aa9cf2e0932ed0: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t726;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t726;

    // 0x66aa9cf2e0932ed2: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t727;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t727;

    // 0x66aa9cf2e0932ed4: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t728;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t728;

    // 0x66aa9cf2e0932ed6: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t729;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t729;

    // 0x66aa9cf2e0932ed8: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t730;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t730;

    // 0x66aa9cf2e0932eda: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t731;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t731;

    // 0x66aa9cf2e0932edc: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t732;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t732;

    // 0x66aa9cf2e0932ede: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t733;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t733;

    // 0x66aa9cf2e0932ee0: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t734;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t734;

    // 0x66aa9cf2e0932ee2: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t735;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t735;

    // 0x66aa9cf2e0932ee4: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t736;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t736;

    // 0x66aa9cf2e0932ee6: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t737;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t737;

    // 0x66aa9cf2e0932ee8: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t738;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t738;

    // 0x66aa9cf2e0932eea: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t739;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t739;

    // 0x66aa9cf2e0932eec: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t740;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t740;

    // 0x66aa9cf2e0932eee: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t741;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t741;

    // 0x66aa9cf2e0932ef0: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t742;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t742;

    // 0x66aa9cf2e0932ef2: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t743;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t743;

    // 0x66aa9cf2e0932ef4: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t744;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t744;

    // 0x66aa9cf2e0932ef6: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t745;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t745;

    // 0x66aa9cf2e0932ef8: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t746;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t746;

    // 0x66aa9cf2e0932efa: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t747;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t747;

    // 0x66aa9cf2e0932efc: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t748;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t748;

    // 0x66aa9cf2e0932efe: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t749;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t749;

    // 0x66aa9cf2e0932f00: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t750;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t750;

    // 0x66aa9cf2e0932f02: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t751;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t751;

    // 0x66aa9cf2e0932f04: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t752;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t752;

    // 0x66aa9cf2e0932f06: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t753;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t753;

    // 0x66aa9cf2e0932f08: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t754;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t754;

    // 0x66aa9cf2e0932f0a: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t755;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t755;

    // 0x66aa9cf2e0932f0c: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t756;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t756;

    // 0x66aa9cf2e0932f0e: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t757;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t757;

    // 0x66aa9cf2e0932f10: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t758;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t758;

    // 0x66aa9cf2e0932f12: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t759;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t759;

    // 0x66aa9cf2e0932f14: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t760;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t760;

    // 0x66aa9cf2e0932f16: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t761;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t761;

    // 0x66aa9cf2e0932f18: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t762;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t762;

    // 0x66aa9cf2e0932f1a: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t763;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t763;

    // 0x66aa9cf2e0932f1c: add byte ptr [rax], al
    *(uint8_t*)0x66aa9cf2e0932ec8 = t764;
    *(uint8_t*)0x66aa9cf2e0932ec8 = t764;
```
