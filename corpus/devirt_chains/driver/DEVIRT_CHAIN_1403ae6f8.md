# Devirtualized pseudocode — chain driver_1403ae6f8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ae6f8` |
| seed | `0xf4cb1955903fa057` |
| insns_emulated | `4000` |
| expected_insns | `7051` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14255b645` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3631 |
| raw mem_writes | 2552 |
| stmts after lifting | 6183 |
| constant-only writes before fold | 3731 |
| constant-only writes after fold  | 3731 |
| byte-stores coalesced | 255 |
| stmts killed by DCE | 2849 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xfffffffffffffdc8
   rcx = 0x0
   rdx = 0xb1bf4b0571b7ce18
   r12 = 0x1
   r13 = 0x7fff001fed98
   rsp = 0x7fff001fed18
   rip = 0x14255b648
```

## CSE common sub-expressions

```
    t1 = (v2957 - v2819)
    t2 = (v2972 + v2950)
    t3 = (v2988 + v2980)
    t4 = zext<?>(v3540)
    t5 = (v3545 ^ v3543)
    t6 = (v3547 * v3543)
    t7 = (v3558 >> 0x3c)
    t8 = (v3567 >> 0x20)
    t9 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t10 = (v3585 ^ v3583)
   t11 = (v3587 * v3583)
   t12 = (v3598 >> 0x3c)
   t13 = (v3607 >> 0x20)
   t14 = (v3609 >> (zext<64>(extract<7:0>(v3600)) & 0x3f))
   t15 = (v3576 ^ v3554)
   t16 = (v3623 * v3543)
   t17 = (v3616 ^ v3594)
   t18 = (v3634 * v3583)
   t19 = (v3641 ^ v3630)
   t20 = (v3652 ^ v3645)
   t21 = (v3663 ^ v3661)
   t22 = (v3665 * v3661)
   t23 = (v3676 >> 0x3c)
   t24 = (v3685 >> 0x20)
   t25 = (v3687 >> (zext<64>(extract<7:0>(v3678)) & 0x3f))
   t26 = (v3694 ^ v3672)
   t27 = (v3701 * v3661)
   t28 = (v3708 ^ v3630)
   t29 = (v3719 ^ v3712)
   t30 = (v3721 | v3654)
   t31 = concat(0x0, ((v3744 == 1) ? 0x1 : 0x0))
   t32 = (v3750 ^ v3748)
   t33 = (v3752 * v3748)
   t34 = (v3763 >> 0x3c)
   t35 = (v3772 >> 0x20)
   t36 = (v3774 >> (zext<64>(extract<7:0>(v3765)) & 0x3f))
   t37 = (v3781 ^ v3759)
   t38 = (v3788 * v3748)
   t39 = (v3795 ^ v3630)
   t40 = concat(0x0, ((v3821 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3939)
   t42 = (v3541 ^ v3960)
   t43 = (v3962 * v3960)
   t44 = (v3973 >> 0x3c)
   t45 = (v3982 >> 0x20)
   t46 = (v3984 >> (zext<64>(extract<7:0>(v3975)) & 0x3f))
   t47 = (v3991 ^ v3969)
   t48 = (v3998 * v3960)
   t49 = (v4005 ^ v3630)
   t50 = (v4037 + v4029)
   t51 = (v4039 * v3947)
   t52 = (v4092 - v4051)
   t53 = zext<?>(v4108)
   t54 = zext<?>(v4111)
   t55 = zext<?>(v4119)
   t56 = zext<?>(v4122)
   t57 = (v4130 >> 0x19)
   t58 = zext<?>(v4139)
   t59 = zext<?>(v4142)
   t60 = zext<?>(v4195)
   t61 = zext<?>(v4204)
   t62 = (v4196 << 0x19)
   t63 = (v4123 | v4212)
   t64 = (v3901 >> 0x32)
   t65 = zext<?>(v4242)
   t66 = (v4306 & v4219)
   t67 = (v4298 << 0x32)
   t68 = (v4308 | v4315)
   t69 = (v4331 ^ v4329)
   t70 = (v4335 * v4329)
   t71 = (v4346 >> 0x3c)
   t72 = (v4355 >> 0x20)
   t73 = (v4357 >> (zext<64>(extract<7:0>(v4348)) & 0x3f))
   t74 = (v4364 ^ v4342)
   t75 = (v4371 * v4329)
   t76 = (v4384 ^ v4382)
   t77 = (v4386 * v4382)
   t78 = (v4397 >> 0x3c)
   t79 = (v4406 >> 0x20)
   t80 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t81 = (v4415 ^ v4393)
   t82 = (v4422 * v4382)
   t83 = (v4378 ^ v4429)
   t84 = (v4440 ^ v4433)
   t85 = concat(0x0, ((v4454 == 0) ? 0x1 : 0x0))
   t86 = (v4471 ^ v4469)
   t87 = (v4473 * v4469)
   t88 = (v4484 >> 0x3c)
   t89 = (v4493 >> 0x20)
   t90 = (v4495 >> (zext<64>(extract<7:0>(v4486)) & 0x3f))
   t91 = (v4502 ^ v4480)
   t92 = (v4509 * v4469)
   t93 = (v4516 ^ v4429)
   t94 = (v4527 ^ v4520)
   t95 = concat(0x0, ((v4541 == 0) ? 0x1 : 0x0))
   t96 = (v4536 | v4449)
   t97 = concat(extract<63:8>(v4243), ((v4561 == 1) ? 0x1 : 0x0))
   t98 = (v4578 ^ v4565)
   t99 = (v4580 * v4565)
  t100 = (v4591 >> 0x3c)
  t101 = (v4600 >> 0x20)
  t102 = (v4602 >> (zext<64>(extract<7:0>(v4593)) & 0x3f))
  t103 = (v4609 ^ v4587)
  t104 = (v4616 * v4565)
  t105 = (v4623 ^ v4429)
  t106 = concat(0x0, ((v4658 == 0) ? 0x1 : 0x0))
  t107 = concat(0x0, ((v4658 == 1) ? 0x1 : 0x0))
  t108 = (v4701 ^ v4699)
  t109 = (v4703 * v4699)
  t110 = (v4714 >> 0x3c)
  t111 = (v4723 >> 0x20)
  t112 = (v4725 >> (zext<64>(extract<7:0>(v4716)) & 0x3f))
  t113 = (v4732 ^ v4710)
  t114 = (v4739 * v4699)
  t115 = (v4746 ^ v4429)
  t116 = (v4783 - v4781)
  t117 = (v4793 + v4785)
  t118 = (v4805 ^ v4803)
  t119 = (v4807 * v4803)
  t120 = (v4818 >> 0x3c)
  t121 = (v4827 >> 0x20)
  t122 = (v4829 >> (zext<64>(extract<7:0>(v4820)) & 0x3f))
  t123 = (v4836 ^ v4814)
  t124 = (v4852 ^ v4850)
  t125 = (v4854 * v4850)
  t126 = (v4865 >> 0x3c)
  t127 = (v4874 >> 0x20)
  t128 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
  t129 = (v4843 * v4803)
  t130 = (v4883 ^ v4861)
  t131 = (v4894 * v4850)
  t132 = (v4890 ^ v4901)
  t133 = (v4914 ^ v4912)
  t134 = (v4916 * v4912)
  t135 = (v4927 >> 0x3c)
  t136 = (v4936 >> 0x20)
  t137 = (v4938 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
  t138 = (v4952 ^ v4905)
  t139 = (v4945 ^ v4923)
  t140 = (v4961 * v4912)
  t141 = (v4968 ^ v4901)
  t142 = (v4979 ^ v4972)
  t143 = (v4981 | v4954)
  t144 = (v4997 ^ v4995)
  t145 = (v4999 * v4995)
  t146 = (v5010 >> 0x3c)
  t147 = (v5019 >> 0x20)
  t148 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
  t149 = (v5028 ^ v5006)
  t150 = (v5035 * v4995)
  t151 = (v5042 ^ v4901)
  t152 = (v5053 ^ v5046)
  t153 = (v5055 | v4988)
  t154 = concat(0x0, ((v5078 == 1) ? 0x1 : 0x0))
  t155 = (v3886 ^ v5084)
  t156 = (v5086 * v5084)
  t157 = (v5097 >> 0x3c)
  t158 = (v5106 >> 0x20)
  t159 = (v5108 >> (zext<64>(extract<7:0>(v5099)) & 0x3f))
  t160 = (v5115 ^ v5093)
  t161 = (v5159 * v5084)
  t162 = (v5166 ^ v4901)
  t163 = (v5177 - v4779)
  t164 = (v5203 + v5195)
  t165 = (v5431 - v5423)
  t166 = (v5597 - v4051)
  t167 = (v5644 + v5636)
  t168 = (v5423 + v5654)
  t169 = (v5672 + v5664)
  t170 = -(v5731)
  t171 = (v5788 - v5790)
  t172 = -(v5933)
  t173 = (v5974 | v4660)
  t174 = (v5994 | v4543)
  t175 = (v6001 | v5976)
  t176 = (v6015 * v6008)
  t177 = (v6023 + v6017)
  t178 = (v6048 * v6021)
  t179 = (v6054 + v6050)
  t180 = (v6056 * v5786)
  t181 = (v6079 * v6081)
  t182 = (v6087 * v6081)
  t183 = (v6093 * v6081)
  t184 = (v6083 - v6099)
  t185 = (v6089 - v6115)
  t186 = (v6095 - v6115)
  t187 = -(v6220)
  t188 = (v6255 + v4009)
  t189 = (v6257 * v6265)
  t190 = (v6271 - v6267)
  t191 = (v6267 + v5654)
  t192 = (v6303 - v6295)
  t193 = (v6325 - v6317)
  t194 = (v6335 + v6317)
  t195 = (v6370 + v5170)
  t196 = (v6413 + v4750)
  t197 = (v6456 * v6265)
  t198 = -(v6464)
  t199 = (v6476 + v6468)
  t200 = (v6498 + v6490)
  t201 = (v6520 + v6512)
  t202 = (v6542 + v6534)
  t203 = (v6564 + v6556)
  t204 = (v6578 + v6464)
  t205 = (v6626 + v5697)
  t206 = (v6642 + v6634)
  t207 = concat(0x0, (((~(v6718) & ~(v6722)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v6728)
  t209 = zext<?>(v6731)
  t210 = zext<?>(v6739)
  t211 = zext<?>(v6742)
  t212 = (v6750 >> 0x1d)
  t213 = zext<?>(v6772)
  t214 = zext<?>(v6775)
  t215 = zext<?>(v6791)
  t216 = zext<?>(v6815)
  t217 = (v6792 << 0x1d)
  t218 = (v6743 | v6823)
  t219 = (v6837 >> 0x3a)
  t220 = concat(extract<63:8>(v6839), (extract<7:0>(v6839) + zext<?>(v6848)))
  t221 = zext<?>(v6863)
  t222 = (v6864 << 0x3a)
  t223 = (v6830 & v6873)
  t224 = (v6875 - v6882)
  t225 = (v6884 + v6866)
  t226 = (v6902 ^ v6691)
  t227 = (v6904 - v6900)
  t228 = (v6919 + v6911)
  t229 = (v6892 * v6724)
  t230 = (v7407 ^ v6691)
  t231 = (v7429 + v7420)
  t232 = (v7445 + v7437)
  t233 = (v7455 ^ v6691)
  t234 = (v7466 + v7457)
  t235 = (v7484 + v7476)
  t236 = (v7509 * v6724)
  t237 = (v7521 * v6724)
  t238 = (v7533 * v6724)
  t239 = (v8871 * v8879)
  t240 = (v9357 * v8879)
  t241 = (v9371 ^ v6691)
  t242 = (v9373 + v9391)
  t243 = -(v9393)
  t244 = (v9401 + v6679)
  t245 = (v9409 + 0xfffffffffffffef0)
  t246 = (v9459 + v9411)
  t247 = (v12200 + v9373)
  t248 = (v12218 + v12216)
  t249 = (v12220 + v12192)
  t250 = (v12240 ^ v12236)
  t251 = (v12242 * v12236)
  t252 = (v12253 >> 0x3c)
  t253 = (v12262 >> 0x20)
  t254 = (v12264 >> (zext<64>(extract<7:0>(v12255)) & 0x3f))
  t255 = (v12280 ^ v12278)
  t256 = (v12282 * v12278)
  t257 = (v12293 >> 0x3c)
  t258 = (v12302 >> 0x20)
  t259 = (v12304 >> (zext<64>(extract<7:0>(v12295)) & 0x3f))
  t260 = (v12271 ^ v12249)
  t261 = (v12318 * v12236)
  t262 = (v12311 ^ v12289)
  t263 = (v12329 * v12278)
  t264 = (v12336 ^ v12325)
  t265 = (v12347 + v12340)
  t266 = (v12359 ^ v12357)
  t267 = (v12361 * v12357)
  t268 = (v12372 >> 0x3c)
  t269 = (v12381 >> 0x20)
  t270 = (v12383 >> (zext<64>(extract<7:0>(v12374)) & 0x3f))
  t271 = (v12390 ^ v12368)
  t272 = (v12397 * v12357)
  t273 = (v12404 ^ v12325)
  t274 = (v12415 ^ v12408)
  t275 = (v12426 ^ v12424)
  t276 = (v12428 * v12424)
  t277 = (v12439 >> 0x3c)
  t278 = (v12448 >> 0x20)
  t279 = (v12450 >> (zext<64>(extract<7:0>(v12441)) & 0x3f))
  t280 = (v12457 ^ v12435)
  t281 = (v12464 * v12424)
  t282 = (v12471 ^ v12325)
  t283 = (v12482 ^ v12475)
  t284 = (v12228 * v12491)
  t285 = (v12484 | v12417)
  t286 = concat(0x0, ((v12509 == 1) ? 0x1 : 0x0))
  t287 = (v12238 ^ v12513)
  t288 = (v12515 * v12513)
  t289 = (v12526 >> 0x3c)
  t290 = (v12535 >> 0x20)
  t291 = (v12537 >> (zext<64>(extract<7:0>(v12528)) & 0x3f))
  t292 = (v12544 ^ v12522)
  t293 = (v12551 * v12513)
  t294 = (v12558 ^ v12325)
  t295 = concat(0x0, ((v12584 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v12630)
  t297 = (v12349 * v12631)
  t298 = zext<?>(v12684)
  t299 = zext<?>(v12689)
  t300 = (v12708 - v12678)
  t301 = (v12710 * v12690)
  t302 = (v12718 + v12678)
  t303 = (v12730 - v12722)
  t304 = (v12740 + v12732)
  t305 = -(v12882)
  t306 = (v12905 - v12784)
  t307 = (v12926 + v12907)
  t308 = (v14672 + v12985)
  t309 = (v14674 + v14729)
  t310 = zext<?>(v15349)
  t311 = zext<?>(v15357)
  t312 = (v15383 - v15385)
  t313 = (v15387 + v15368)
  t314 = (v15421 + v15413)
  t315 = (v15824 - v15385)
  t316 = (v15858 + v15850)
  t317 = (v16011 + v15969)
  t318 = (v16374 + v16354)
  t319 = (v16414 + v16406)
  t320 = (v16527 - v16529)
  t321 = (v16531 + v15368)
  t322 = (v16612 + v16604)
  t323 = (v16622 + v6800)
  t324 = (v16674 + v16672)
  t325 = -(v16763)
  t326 = (v17074 * v17070)
  t327 = concat(0xfecffcffffdf7d, (0x1 | ((v6697 == 1) ? 0x1 : 0x0)))
  t328 = zext<?>(v17099)
  t329 = (v17109 * v17072)
  t330 = (v17117 * v17111)
  t331 = (v17111 * v17123)
  t332 = (v17125 + v17076)
  t333 = (v17173 * v17115)
  t334 = (v17175 + v17119)
  t335 = (v17410 + v17179)
  t336 = (v17412 + v17406)
  t337 = (v17123 * v17115)
  t338 = (v17470 + v17474)
  t339 = (v17115 & v17541)
  t340 = (v17550 | v17543)
  t341 = (v17552 * v17559)
  t342 = (v17573 + v17561)
  t343 = (v17658 ^ v17660)
  t344 = (v17669 - v17662)
  t345 = (v17679 + v17671)
  t346 = (v17102 * v17681)
  t347 = (v17662 + v17698)
  t348 = (v17704 - v17708)
  t349 = (v17718 + v17710)
  t350 = (v17681 - v17732)
  t351 = -(v17732)
  t352 = (v17870 - v17662)
  t353 = (v17902 + v17880)
  t354 = (v17972 + v17922)
  t355 = (v18062 + v17880)
  t356 = (v18102 + v18094)
  t357 = (v18144 + v18136)
  t358 = concat(extract<63:8>(v18158), 0x1)
  t359 = zext<?>(v18193)
  t360 = (v18196 ^ v17660)
  t361 = (v18198 << 0x8)
  t362 = (v18212 | v18205)
  t363 = (v18214 * v18221)
  t364 = (v18229 + v18223)
  t365 = -(v18728)
  t366 = concat(extract<63:8>(v18750), (extract<7:0>(v18750) ^ 0xc1))
  t367 = concat(extract<63:8>(v18750), ((extract<7:0>(v18750) ^ 0xc1) + 0x43))
  t368 = -(v18742)
  t369 = -(v19168)
  t370 = (v19491 - v19501)
  t371 = (v19495 - v19517)
  t372 = (v19497 - v19517)
  t373 = (v19679 * v19681)
  t374 = (v19687 | v12690)
  t375 = (v19696 * v19681)
  t376 = (v19709 * v19707)
  t377 = (v19711 + v19683)
  t378 = (v19703 * v19677)
  t379 = (v19755 * v19681)
  t380 = (v19757 + v19723)
  t381 = (v19885 + v19761)
  t382 = (v19892 + v19876)
  t383 = (v19681 * v19707)
  t384 = (v19908 + v19723)
  t385 = concat(extract<63:8>(v20178), 0x0)
  t386 = (v20237 + v19761)
  t387 = (v20244 + v20254)
  t388 = concat(0x0, (0x1 | ((v6697 == 1) ? 0x1 : 0x0)))
  t389 = zext<?>(v20424)
  t390 = (v20416 | v20425)
  t391 = (v20434 - v20403)
  t392 = (v20474 * v20436)
  t393 = (v20481 + v20403)
  t394 = (v20504 + v20506)
  t395 = (v20508 * v12690)
  t396 = (v20520 + v20506)
  t397 = (v20506 - v20516)
  t398 = (v20538 + v20530)
  t399 = (v20540 + v12660)
  t400 = (v20530 + v20560)
  t401 = (v20574 + v20566)
  t402 = (v20576 + v20584)
  t403 = (v20618 + v20610)
  t404 = (v20620 + v14729)
  t405 = (v20642 + v15329)
  t406 = (v20670 + v20658)
  t407 = (v20692 + v20530)
  t408 = (v20724 + v20716)
  t409 = (v20748 + v20734)
  t410 = (v20776 + v20774)
  t411 = (v20734 + v16354)
  t412 = (v20822 + v20814)
  t413 = (v20530 + v16509)
  t414 = (v20844 + v20668)
  t415 = (v20908 + v20900)
  t416 = (v20978 + v20970)
  t417 = (v21020 * v21022)
  t418 = (v21028 * v21022)
  t419 = (v21034 + v21030)
  t420 = (v21036 * v12690)
  t421 = (v21030 - v21044)
  t422 = (v21048 + v21056)
  t423 = (v21064 + v21072)
  t424 = (v21080 + v21056)
  t425 = (v21072 + v21094)
  t426 = (v21122 + v21114)
  t427 = (v21136 + v21056)
  t428 = (v21024 + v6985)
  t429 = (v21156 + v21044)
  t430 = (v21220 + v21212)
  t431 = (v21222 + v16699)
  t432 = zext<?>(v21281)
  t433 = zext<?>(v21284)
  t434 = zext<?>(v21294)
  t435 = zext<?>(v21297)
  t436 = (v21305 >> 0x1e)
  t437 = zext<?>(v21316)
  t438 = zext<?>(v21319)
  t439 = concat(0x0, ((v21336 == 1) ? 0x1 : 0x0))
  t440 = zext<?>(v21344)
  t441 = (v21347 << 0x1e)
  t442 = (v21298 | v21349)
  t443 = (v21363 >> 0x3c)
  t444 = concat(extract<63:8>(v21345), ((v21377 == 1) ? 0x1 : 0x0))
  t445 = concat(0x0, (((v21336 == 1) ? 0x1 : 0x0) & ((v21377 == 1) ? 0x1 : 0x0)))
  t446 = concat(0x0, ((((v21336 == 1) ? 0x1 : 0x0) & ((v21377 == 1) ? 0x1 : 0x0)) + extract<7:0>(v21365)))
  t447 = zext<?>(v21397)
  t448 = (v21398 << 0x3c)
  t449 = (v21356 & v21407)
  t450 = (v21409 | v21400)
  t451 = concat(0x0, (((~(v21445) & ~(v21449)) == 1) ? 0x1 : 0x0))
  t452 = (v21470 & v21466)
  t453 = (v21307 + 0x101)
  t454 = (v21479 & v21466)
  t455 = (v21494 >> 0x25)
  t456 = zext<?>(v21522)
  t457 = (v21523 << 0x25)
  t458 = (v21531 | v21487)
  t459 = (v21538 - v21416)
  t460 = (v21558 * v21453)
  t461 = (v21663 ^ v21277)
  t462 = (v21665 - v21672)
  t463 = (v21682 + v21674)
  t464 = (v22085 * v22101)
  t465 = zext<?>(v22107)
  t466 = zext<?>(v22118)
  t467 = zext<?>(v22134)
  t468 = (v22135 << 0x1e)
  t469 = (v22119 | v22145)
  t470 = zext<?>(v22159)
  t471 = concat(extract<63:8>(v21365), (extract<7:0>(v21365) + zext<?>(v22169)))
  t472 = zext<?>(v22197)
  t473 = (v22198 << 0x3c)
  t474 = (v22152 & v22207)
  t475 = (v22209 | v22200)
  t476 = (v22234 - v22073)
  t477 = (v22250 * v22101)
  t478 = (v22901 * v22270)
  t479 = (v23371 * v23379)
  t480 = (v23387 ^ v23389)
  t481 = (v23412 - v23391)
  t482 = (v23414 + v23404)
  t483 = (v23414 + v23430)
  t484 = (v23449 - v23424)
  t485 = (v23391 + v23402)
  t486 = (v23465 + v23424)
  t487 = extract<63:56>(v2048)
  t488 = extract<55:48>(v2048)
  t489 = extract<47:40>(v2048)
  t490 = extract<39:32>(v2048)
  t491 = extract<31:24>(v2048)
  t492 = extract<23:16>(v2048)
  t493 = extract<15:8>(v2048)
  t494 = extract<63:56>(v2050)
  t495 = extract<55:48>(v2050)
  t496 = extract<47:40>(v2050)
  t497 = extract<39:32>(v2050)
  t498 = extract<31:24>(v2050)
  t499 = extract<23:16>(v2050)
  t500 = extract<15:8>(v2050)
  t501 = extract<63:56>(v2054)
  t502 = extract<55:48>(v2054)
  t503 = extract<47:40>(v2054)
  t504 = extract<39:32>(v2054)
  t505 = extract<31:24>(v2054)
  t506 = extract<23:16>(v2054)
  t507 = extract<15:8>(v2054)
  t508 = extract<63:56>(v2058)
  t509 = extract<55:48>(v2058)
  t510 = extract<47:40>(v2058)
  t511 = extract<39:32>(v2058)
  t512 = extract<31:24>(v2058)
  t513 = extract<23:16>(v2058)
  t514 = extract<15:8>(v2058)
  t515 = extract<63:56>(v2056)
  t516 = extract<55:48>(v2056)
  t517 = extract<47:40>(v2056)
  t518 = extract<39:32>(v2056)
  t519 = extract<31:24>(v2056)
  t520 = extract<23:16>(v2056)
  t521 = extract<15:8>(v2056)
  t522 = extract<63:56>(v2051)
  t523 = extract<55:48>(v2051)
  t524 = extract<47:40>(v2051)
  t525 = extract<39:32>(v2051)
  t526 = extract<31:24>(v2051)
  t527 = extract<23:16>(v2051)
  t528 = extract<15:8>(v2051)
  t529 = extract<63:56>(v2053)
  t530 = extract<55:48>(v2053)
  t531 = extract<47:40>(v2053)
  t532 = extract<39:32>(v2053)
  t533 = extract<31:24>(v2053)
  t534 = extract<23:16>(v2053)
  t535 = extract<15:8>(v2053)
  t536 = extract<63:56>(v2055)
  t537 = extract<55:48>(v2055)
  t538 = extract<47:40>(v2055)
  t539 = extract<39:32>(v2055)
  t540 = extract<31:24>(v2055)
  t541 = extract<23:16>(v2055)
  t542 = extract<15:8>(v2055)
  t543 = extract<63:56>(v2057)
  t544 = extract<55:48>(v2057)
  t545 = extract<47:40>(v2057)
  t546 = extract<39:32>(v2057)
  t547 = extract<31:24>(v2057)
  t548 = extract<23:16>(v2057)
  t549 = extract<15:8>(v2057)
  t550 = extract<63:56>(v2403)
  t551 = extract<55:48>(v2403)
  t552 = extract<47:40>(v2403)
  t553 = extract<39:32>(v2403)
  t554 = extract<31:24>(v2403)
  t555 = extract<23:16>(v2403)
  t556 = extract<15:8>(v2403)
  t557 = extract<63:56>(v2059)
  t558 = extract<55:48>(v2059)
  t559 = extract<47:40>(v2059)
  t560 = extract<39:32>(v2059)
  t561 = extract<31:24>(v2059)
  t562 = extract<23:16>(v2059)
  t563 = extract<15:8>(v2059)
  t564 = extract<63:56>(v2049)
  t565 = extract<55:48>(v2049)
  t566 = extract<47:40>(v2049)
  t567 = extract<39:32>(v2049)
  t568 = extract<31:24>(v2049)
  t569 = extract<23:16>(v2049)
  t570 = extract<15:8>(v2049)
  t571 = extract<63:56>(v2796)
  t572 = extract<55:48>(v2796)
  t573 = extract<47:40>(v2796)
  t574 = extract<39:32>(v2796)
  t575 = extract<31:24>(v2796)
  t576 = extract<23:16>(v2796)
  t577 = extract<15:8>(v2796)
  t578 = extract<7:0>(v2959)
  t579 = zext<?>(v3539)
  t580 = (v3799 - v3806)
  t581 = extract<63:56>(v3847)
  t582 = extract<55:48>(v3847)
  t583 = extract<47:40>(v3847)
  t584 = extract<39:32>(v3847)
  t585 = extract<31:24>(v3847)
  t586 = extract<23:16>(v3847)
  t587 = extract<15:8>(v3847)
  t588 = extract<63:56>(v3860)
  t589 = extract<55:48>(v3860)
  t590 = extract<47:40>(v3860)
  t591 = extract<39:32>(v3860)
  t592 = extract<31:24>(v3860)
  t593 = extract<23:16>(v3860)
  t594 = extract<15:8>(v3860)
  t595 = extract<63:56>(v3888)
  t596 = extract<55:48>(v3888)
  t597 = extract<47:40>(v3888)
  t598 = extract<39:32>(v3888)
  t599 = extract<31:24>(v3888)
  t600 = extract<23:16>(v3888)
  t601 = extract<15:8>(v3888)
  t602 = extract<63:56>(v3903)
  t603 = extract<55:48>(v3903)
  t604 = extract<47:40>(v3903)
  t605 = extract<39:32>(v3903)
  t606 = extract<31:24>(v3903)
  t607 = extract<23:16>(v3903)
  t608 = extract<15:8>(v3903)
  t609 = extract<63:56>(v3916)
  t610 = extract<55:48>(v3916)
  t611 = extract<47:40>(v3916)
  t612 = extract<39:32>(v3916)
  t613 = extract<31:24>(v3916)
  t614 = extract<23:16>(v3916)
  t615 = extract<15:8>(v3916)
  t616 = (extract<31:0>(v3937) & extract<31:0>(v3746))
  t617 = extract<63:56>(v3940)
  t618 = extract<55:48>(v3940)
  t619 = extract<47:40>(v3940)
  t620 = extract<39:32>(v3940)
  t621 = extract<31:24>(v3939)
  t622 = extract<23:16>(v3939)
  t623 = extract<15:8>(v3939)
  t624 = extract<63:56>(v4009)
  t625 = extract<55:48>(v4009)
  t626 = extract<47:40>(v4009)
  t627 = extract<39:32>(v4009)
  t628 = extract<31:24>(v4009)
  t629 = extract<23:16>(v4009)
  t630 = extract<15:8>(v4009)
  t631 = extract<63:56>(v4051)
  t632 = extract<55:48>(v4051)
  t633 = extract<47:40>(v4051)
  t634 = extract<39:32>(v4051)
  t635 = extract<31:24>(v4051)
  t636 = extract<23:16>(v4051)
  t637 = extract<15:8>(v4051)
  t638 = extract<31:0>(v3901)
  t639 = (v4108 & 0x1ffffff)
  t640 = (v4119 & 0x1ffffff)
  t641 = extract<31:0>(v4132)
  t642 = (v4139 & 0x1ffffff)
  t643 = (0x1ffffff & v4195)
  t644 = extract<31:0>(v4235)
  t645 = extract<63:56>(v4333)
  t646 = extract<55:48>(v4333)
  t647 = extract<47:40>(v4333)
  t648 = extract<39:32>(v4333)
  t649 = extract<31:24>(v4333)
  t650 = extract<23:16>(v4333)
  t651 = extract<15:8>(v4333)
  t652 = (v4636 - v4643)
  t653 = extract<63:56>(v4750)
  t654 = extract<55:48>(v4750)
  t655 = extract<47:40>(v4750)
  t656 = extract<39:32>(v4750)
  t657 = extract<31:24>(v4750)
  t658 = extract<23:16>(v4750)
  t659 = extract<15:8>(v4750)
  t660 = extract<63:56>(v5697)
  t661 = extract<55:48>(v5697)
  t662 = extract<47:40>(v5697)
  t663 = extract<39:32>(v5697)
  t664 = extract<31:24>(v5697)
  t665 = extract<23:16>(v5697)
  t666 = extract<15:8>(v5697)
  t667 = extract<63:56>(v5754)
  t668 = extract<55:48>(v5754)
  t669 = extract<47:40>(v5754)
  t670 = extract<39:32>(v5754)
  t671 = extract<31:24>(v5754)
  t672 = extract<23:16>(v5754)
  t673 = extract<15:8>(v5754)
  t674 = extract<63:56>(v5804)
  t675 = extract<55:48>(v5804)
  t676 = extract<47:40>(v5804)
  t677 = extract<39:32>(v5804)
  t678 = extract<31:24>(v5804)
  t679 = extract<23:16>(v5804)
  t680 = extract<15:8>(v5804)
  t681 = extract<63:56>(v5955)
  t682 = extract<55:48>(v5955)
  t683 = extract<47:40>(v5955)
  t684 = extract<39:32>(v5955)
  t685 = extract<31:24>(v5955)
  t686 = extract<23:16>(v5955)
  t687 = extract<15:8>(v5955)
  t688 = extract<63:56>(v6064)
  t689 = extract<55:48>(v6064)
  t690 = extract<47:40>(v6064)
  t691 = extract<39:32>(v6064)
  t692 = extract<31:24>(v6064)
  t693 = extract<23:16>(v6064)
  t694 = extract<15:8>(v6064)
  t695 = extract<63:56>(v6201)
  t696 = extract<55:48>(v6201)
  t697 = extract<47:40>(v6201)
  t698 = extract<39:32>(v6201)
  t699 = extract<31:24>(v6201)
  t700 = extract<23:16>(v6201)
  t701 = extract<15:8>(v6201)
  t702 = extract<63:56>(v6236)
  t703 = extract<55:48>(v6236)
  t704 = extract<47:40>(v6236)
  t705 = extract<39:32>(v6236)
  t706 = extract<31:24>(v6236)
  t707 = extract<23:16>(v6236)
  t708 = extract<15:8>(v6236)
  t709 = extract<63:56>(v6349)
  t710 = extract<55:48>(v6349)
  t711 = extract<47:40>(v6349)
  t712 = extract<39:32>(v6349)
  t713 = extract<31:24>(v6349)
  t714 = extract<23:16>(v6349)
  t715 = extract<15:8>(v6349)
  t716 = extract<63:56>(v6421)
  t717 = extract<55:48>(v6421)
  t718 = extract<47:40>(v6421)
  t719 = extract<39:32>(v6421)
  t720 = extract<31:24>(v6421)
  t721 = extract<23:16>(v6421)
  t722 = extract<15:8>(v6421)
  t723 = extract<63:56>(v6662)
  t724 = extract<55:48>(v6662)
  t725 = extract<47:40>(v6662)
  t726 = extract<39:32>(v6662)
  t727 = extract<31:24>(v6662)
  t728 = extract<23:16>(v6662)
  t729 = extract<15:8>(v6662)
  t730 = (v6691 - v6693)
  t731 = ((v6697 == 1) ? 0x1 : 0x0)
  t732 = (v6691 - v6707)
  t733 = extract<31:0>(v6689)
  t734 = (v6728 & 0x1fffffff)
  t735 = extract<31:0>((0x101 + v6689))
  t736 = (v6739 & 0x1fffffff)
  t737 = extract<63:56>(v6689)
  t738 = extract<55:48>(v6689)
  t739 = extract<47:40>(v6689)
  t740 = extract<39:32>(v6689)
  t741 = extract<31:24>(v6689)
  t742 = extract<23:16>(v6689)
  t743 = extract<15:8>(v6689)
  t744 = extract<31:0>(v6765)
  t745 = (v6772 & 0x1fffffff)
  t746 = (v6742 - v6731)
  t747 = (extract<31:0>(v6765) + zext<?>(v6785))
  t748 = extract<63:56>(v6800)
  t749 = extract<55:48>(v6800)
  t750 = extract<47:40>(v6800)
  t751 = extract<39:32>(v6800)
  t752 = extract<31:24>(v6800)
  t753 = extract<23:16>(v6800)
  t754 = extract<15:8>(v6800)
  t755 = (v6791 & 0x1fffffff)
  t756 = (v6815 - v6775)
  t757 = (extract<7:0>(v6839) + zext<?>(v6848))
  t758 = zext<?>(v6862)
  t759 = extract<63:56>(v6929)
  t760 = extract<55:48>(v6929)
  t761 = extract<47:40>(v6929)
  t762 = extract<39:32>(v6929)
  t763 = extract<31:24>(v6929)
  t764 = extract<23:16>(v6929)
  t765 = extract<15:8>(v6929)
  t766 = extract<63:56>(v6946)
  t767 = extract<55:48>(v6946)
  t768 = extract<47:40>(v6946)
  t769 = extract<39:32>(v6946)
  t770 = extract<31:24>(v6946)
  t771 = extract<23:16>(v6946)
  t772 = extract<15:8>(v6946)
  t773 = extract<63:56>(v7011)
  t774 = extract<55:48>(v7011)
  t775 = extract<47:40>(v7011)
  t776 = extract<39:32>(v7011)
  t777 = extract<31:24>(v7011)
  t778 = extract<23:16>(v7011)
  t779 = extract<15:8>(v7011)
  t780 = extract<63:56>(v7024)
  t781 = extract<55:48>(v7024)
  t782 = extract<47:40>(v7024)
  t783 = extract<39:32>(v7024)
  t784 = extract<31:24>(v7024)
  t785 = extract<23:16>(v7024)
  t786 = extract<15:8>(v7024)
  t787 = extract<63:56>(v7037)
  t788 = extract<55:48>(v7037)
  t789 = extract<47:40>(v7037)
  t790 = extract<39:32>(v7037)
  t791 = extract<31:24>(v7037)
  t792 = extract<23:16>(v7037)
  t793 = extract<15:8>(v7037)
  t794 = extract<63:56>(v7050)
  t795 = extract<55:48>(v7050)
  t796 = extract<47:40>(v7050)
  t797 = extract<39:32>(v7050)
  t798 = extract<31:24>(v7050)
  t799 = extract<23:16>(v7050)
  t800 = extract<15:8>(v7050)
  t801 = extract<63:56>(v6691)
  t802 = extract<55:48>(v6691)
  t803 = extract<47:40>(v6691)
  t804 = extract<39:32>(v6691)
  t805 = extract<31:24>(v6691)
  t806 = extract<23:16>(v6691)
  t807 = extract<15:8>(v6691)
  t808 = extract<63:56>(v9373)
  t809 = extract<55:48>(v9373)
  t810 = extract<47:40>(v9373)
  t811 = extract<39:32>(v9373)
  t812 = extract<31:24>(v9373)
  t813 = extract<23:16>(v9373)
  t814 = extract<15:8>(v9373)
  t815 = extract<63:56>(v9461)
  t816 = extract<55:48>(v9461)
  t817 = extract<47:40>(v9461)
  t818 = extract<39:32>(v9461)
  t819 = extract<31:24>(v9461)
  t820 = extract<23:16>(v9461)
  t821 = extract<15:8>(v9461)
  t822 = (v12562 - v12569)
  t823 = (extract<31:0>(v12586) & extract<31:0>(v12511))
  t824 = extract<63:56>(v12631)
  t825 = extract<55:48>(v12631)
  t826 = extract<47:40>(v12631)
  t827 = extract<39:32>(v12631)
  t828 = extract<31:24>(v12630)
  t829 = extract<23:16>(v12630)
  t830 = extract<15:8>(v12630)
  t831 = extract<31:0>(v12682)
  t832 = (v12684 & extract<31:0>(v12687))
  t833 = extract<63:56>(v12690)
  t834 = extract<55:48>(v12690)
  t835 = extract<47:40>(v12690)
  t836 = extract<39:32>(v12690)
  t837 = extract<31:24>(v12689)
  t838 = extract<23:16>(v12689)
  t839 = extract<15:8>(v12689)
  t840 = extract<63:56>(v12784)
  t841 = extract<55:48>(v12784)
  t842 = extract<47:40>(v12784)
  t843 = extract<39:32>(v12784)
  t844 = extract<31:24>(v12784)
  t845 = extract<23:16>(v12784)
  t846 = extract<15:8>(v12784)
  t847 = extract<63:56>(v12884)
  t848 = extract<55:48>(v12884)
  t849 = extract<47:40>(v12884)
  t850 = extract<39:32>(v12884)
  t851 = extract<31:24>(v12884)
  t852 = extract<23:16>(v12884)
  t853 = extract<15:8>(v12884)
  t854 = extract<63:56>(v12907)
  t855 = extract<55:48>(v12907)
  t856 = extract<47:40>(v12907)
  t857 = extract<39:32>(v12907)
  t858 = extract<31:24>(v12907)
  t859 = extract<23:16>(v12907)
  t860 = extract<15:8>(v12907)
  t861 = extract<63:56>(v12985)
  t862 = extract<55:48>(v12985)
  t863 = extract<47:40>(v12985)
  t864 = extract<39:32>(v12985)
  t865 = extract<31:24>(v12985)
  t866 = extract<23:16>(v12985)
  t867 = extract<15:8>(v12985)
  t868 = (extract<31:0>(v15347) ^ 0x28)
  t869 = (v15349 + 0x7115b5d8)
  t870 = extract<63:56>(v16699)
  t871 = extract<55:48>(v16699)
  t872 = extract<47:40>(v16699)
  t873 = extract<39:32>(v16699)
  t874 = extract<31:24>(v16699)
  t875 = extract<23:16>(v16699)
  t876 = extract<15:8>(v16699)
  t877 = extract<63:56>(v17051)
  t878 = extract<55:48>(v17051)
  t879 = extract<47:40>(v17051)
  t880 = extract<39:32>(v17051)
  t881 = extract<31:24>(v17051)
  t882 = extract<23:16>(v17051)
  t883 = extract<15:8>(v17051)
  t884 = (0x1 | ((v6697 == 1) ? 0x1 : 0x0))
  t885 = zext<?>(v17098)
  t886 = extract<63:56>(v17639)
  t887 = extract<55:48>(v17639)
  t888 = extract<47:40>(v17639)
  t889 = extract<39:32>(v17639)
  t890 = extract<31:24>(v17639)
  t891 = extract<23:16>(v17639)
  t892 = extract<15:8>(v17639)
  t893 = extract<63:56>(v18158)
  t894 = extract<55:48>(v18158)
  t895 = extract<47:40>(v18158)
  t896 = extract<39:32>(v18158)
  t897 = extract<31:24>(v18158)
  t898 = extract<23:16>(v18158)
  t899 = extract<15:8>(v18158)
  t900 = extract<31:0>(v18186)
  t901 = extract<63:56>(v18750)
  t902 = extract<55:48>(v18750)
  t903 = extract<47:40>(v18750)
  t904 = extract<39:32>(v18750)
  t905 = extract<31:24>(v18750)
  t906 = extract<23:16>(v18750)
  t907 = extract<15:8>(v18750)
  t908 = extract<63:56>(v19326)
  t909 = extract<55:48>(v19326)
  t910 = extract<47:40>(v19326)
  t911 = extract<39:32>(v19326)
  t912 = extract<31:24>(v19326)
  t913 = extract<23:16>(v19326)
  t914 = extract<15:8>(v19326)
  t915 = extract<63:56>(v19951)
  t916 = extract<55:48>(v19951)
  t917 = extract<47:40>(v19951)
  t918 = extract<39:32>(v19951)
  t919 = extract<31:24>(v19951)
  t920 = extract<23:16>(v19951)
  t921 = extract<15:8>(v19951)
  t922 = extract<63:56>(v20113)
  t923 = extract<55:48>(v20113)
  t924 = extract<47:40>(v20113)
  t925 = extract<39:32>(v20113)
  t926 = extract<31:24>(v20113)
  t927 = extract<23:16>(v20113)
  t928 = extract<15:8>(v20113)
  t929 = extract<63:56>(v20126)
  t930 = extract<55:48>(v20126)
  t931 = extract<47:40>(v20126)
  t932 = extract<39:32>(v20126)
  t933 = extract<31:24>(v20126)
  t934 = extract<23:16>(v20126)
  t935 = extract<15:8>(v20126)
  t936 = extract<63:56>(v20139)
  t937 = extract<55:48>(v20139)
  t938 = extract<47:40>(v20139)
  t939 = extract<39:32>(v20139)
  t940 = extract<31:24>(v20139)
  t941 = extract<23:16>(v20139)
  t942 = extract<15:8>(v20139)
  t943 = extract<63:56>(v20152)
  t944 = extract<55:48>(v20152)
  t945 = extract<47:40>(v20152)
  t946 = extract<39:32>(v20152)
  t947 = extract<31:24>(v20152)
  t948 = extract<23:16>(v20152)
  t949 = extract<15:8>(v20152)
  t950 = extract<63:56>(v20178)
  t951 = extract<55:48>(v20178)
  t952 = extract<47:40>(v20178)
  t953 = extract<39:32>(v20178)
  t954 = extract<31:24>(v20178)
  t955 = extract<23:16>(v20178)
  t956 = extract<15:8>(v20178)
  t957 = extract<63:56>(v19669)
  t958 = extract<55:48>(v19669)
  t959 = extract<47:40>(v19669)
  t960 = extract<39:32>(v19669)
  t961 = extract<31:24>(v19669)
  t962 = extract<23:16>(v19669)
  t963 = extract<15:8>(v19669)
  t964 = extract<63:56>(v20341)
  t965 = extract<55:48>(v20341)
  t966 = extract<47:40>(v20341)
  t967 = extract<39:32>(v20341)
  t968 = extract<31:24>(v20341)
  t969 = extract<23:16>(v20341)
  t970 = extract<15:8>(v20341)
  t971 = zext<?>(v20423)
  t972 = extract<63:56>(v20485)
  t973 = extract<55:48>(v20485)
  t974 = extract<47:40>(v20485)
  t975 = extract<39:32>(v20485)
  t976 = extract<31:24>(v20485)
  t977 = extract<23:16>(v20485)
  t978 = extract<15:8>(v20485)
  t979 = extract<63:56>(v20988)
  t980 = extract<55:48>(v20988)
  t981 = extract<47:40>(v20988)
  t982 = extract<39:32>(v20988)
  t983 = extract<31:24>(v20988)
  t984 = extract<23:16>(v20988)
  t985 = extract<15:8>(v20988)
  t986 = extract<63:56>(v20522)
  t987 = extract<55:48>(v20522)
  t988 = extract<47:40>(v20522)
  t989 = extract<39:32>(v20522)
  t990 = extract<31:24>(v20522)
  t991 = extract<23:16>(v20522)
  t992 = extract<15:8>(v20522)
  t993 = extract<63:56>(v21248)
  t994 = extract<55:48>(v21248)
  t995 = extract<47:40>(v21248)
  t996 = extract<39:32>(v21248)
  t997 = extract<31:24>(v21248)
  t998 = extract<23:16>(v21248)
  t999 = extract<15:8>(v21248)
  t1000 = extract<31:0>(v21275)
  t1001 = (v21281 & 0x3fffffff)
  t1002 = extract<31:0>((v21275 + v21292))
  t1003 = (v21294 & 0x3fffffff)
  t1004 = extract<31:0>(v21309)
  t1005 = (v21316 & 0x3fffffff)
  t1006 = (v21297 - 0x101)
  t1007 = extract<31:0>((v21342 + v21309))
  t1008 = (v21344 & 0x3fffffff)
  t1009 = ((((v21336 == 1) ? 0x1 : 0x0) & ((v21377 == 1) ? 0x1 : 0x0)) + extract<7:0>(v21365))
  t1010 = zext<?>(v21396)
  t1011 = extract<63:56>(v21277)
  t1012 = extract<55:48>(v21277)
  t1013 = extract<47:40>(v21277)
  t1014 = extract<39:32>(v21277)
  t1015 = extract<31:24>(v21277)
  t1016 = extract<23:16>(v21277)
  t1017 = extract<15:8>(v21277)
  t1018 = (v21277 - v21423)
  t1019 = extract<63:56>(v21468)
  t1020 = extract<55:48>(v21468)
  t1021 = extract<47:40>(v21468)
  t1022 = extract<39:32>(v21468)
  t1023 = extract<31:24>(v21468)
  t1024 = extract<23:16>(v21468)
  t1025 = extract<15:8>(v21468)
  t1026 = (v21487 - v21472)
  t1027 = (extract<31:0>(v21507) + zext<?>(v21516))
  t1028 = extract<63:56>(v21545)
  t1029 = extract<55:48>(v21545)
  t1030 = extract<47:40>(v21545)
  t1031 = extract<39:32>(v21545)
  t1032 = extract<31:24>(v21545)
  t1033 = extract<23:16>(v21545)
  t1034 = extract<15:8>(v21545)
  t1035 = extract<63:56>(v21570)
  t1036 = extract<55:48>(v21570)
  t1037 = extract<47:40>(v21570)
  t1038 = extract<39:32>(v21570)
  t1039 = extract<31:24>(v21570)
  t1040 = extract<23:16>(v21570)
  t1041 = extract<15:8>(v21570)
  t1042 = extract<63:56>(v21622)
  t1043 = extract<55:48>(v21622)
  t1044 = extract<47:40>(v21622)
  t1045 = extract<39:32>(v21622)
  t1046 = extract<31:24>(v21622)
  t1047 = extract<23:16>(v21622)
  t1048 = extract<15:8>(v21622)
  t1049 = extract<63:56>(v21635)
  t1050 = extract<55:48>(v21635)
  t1051 = extract<47:40>(v21635)
  t1052 = extract<39:32>(v21635)
  t1053 = extract<31:24>(v21635)
  t1054 = extract<23:16>(v21635)
  t1055 = extract<15:8>(v21635)
  t1056 = extract<63:56>(v21648)
  t1057 = extract<55:48>(v21648)
  t1058 = extract<47:40>(v21648)
  t1059 = extract<39:32>(v21648)
  t1060 = extract<31:24>(v21648)
  t1061 = extract<23:16>(v21648)
  t1062 = extract<15:8>(v21648)
  t1063 = (extract<31:0>(v21468) + 0xf0)
  t1064 = (v22107 & 0x3fffffff)
  t1065 = (v22118 - v21284)
  t1066 = (extract<31:0>(v21309) + zext<?>(v22128))
  t1067 = (v22134 & 0x3fffffff)
  t1068 = (v22159 - v21319)
  t1069 = (extract<7:0>(v21365) + zext<?>(v22169))
  t1070 = zext<?>(v22196)
  t1071 = extract<63:56>(v22216)
  t1072 = extract<55:48>(v22216)
  t1073 = extract<47:40>(v22216)
  t1074 = extract<39:32>(v22216)
  t1075 = extract<31:24>(v22216)
  t1076 = extract<23:16>(v22216)
  t1077 = extract<15:8>(v22216)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14110f6ac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14113e909: mov rbp, rsp
    rbp = v2770;

    // 0x14113e913: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14113e91b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14113e923: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14113e92b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14113e94b: mov rcx, rdx
    rcx = v2794;

    // 0x14113e94e: mov r9, rdx
    r9 = v2794;

    // 0x14113e9ad: mov rbx, rdi
    rbx = v2933;

    // 0x14113e9c1: mov rdi, r8
    rdi = v2796;

    // 0x14113e9c4: mov r14, r8
    r14 = v2796;

    // 0x14113e9ce: sub rdi, r11
    rdi = t1;

    // 0x14113e9d1: add rdi, rdx
    rdi = t2;

    // 0x14113e9de: add rsi, rdi
    rsi = t3;

    // 0x14113e9f5: sub r8, rsi
    r8 = v3011;

    // 0x14113ea4a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14113ea5c: mov r10, rax
    r10 = v3121;

    // 0x14113ea5f: mov r15, rax
    r15 = v3121;

    // 0x14113ea62: xor r10, r8
    r10 = v3123;

    // 0x14113ea69: mov rcx, r10
    rcx = v3136;

    // 0x14113ea70: mov r9, r10
    r9 = v3136;

    // 0x14113ea84: mov rbx, rax
    rbx = v3121;

    // 0x14113ea87: xor rbx, r11
    rbx = v3165;

    // 0x14113ea8e: mov rcx, rbx
    rcx = v3176;

    // 0x14113ea95: mov rax, rbx
    rax = v3176;

    // 0x14113eac7: mov r10, r15
    r10 = v3127;

    // 0x14113eaca: xor r10, r9
    r10 = v3244;

    // 0x14113ead1: mov rcx, r10
    rcx = v3255;

    // 0x14113ead8: mov r11, r10
    r11 = v3255;

    // 0x14113eb03: mov r11, r15
    r11 = v3127;

    // 0x14113eb0d: xor r11, r10
    r11 = v3311;

    // 0x14113eb14: mov rcx, r11
    rcx = v3333;

    // 0x14113eb1b: mov rbx, r11
    rbx = v3333;

    // 0x14113eb40: add rsi, r10
    rsi = v3389;

    // 0x14113eb68: mov r10, r15
    r10 = v3127;

    // 0x14113eb6b: xor r10, r9
    r10 = v3445;

    // 0x14113eb72: mov rcx, r10
    rcx = v3456;

    // 0x14113eb79: mov r11, r10
    r11 = v3456;

    // 0x14113eba4: mov r13, r12
    r13 = v2673;

    // 0x14113eba7: mov r12, rax
    r12 = v3517;

    // 0x14113ebb1: movzx r10d, r14b
    r10 = t4;

    // 0x14113ebbf: mov r9, r10
    r9 = v3541;

    // 0x14113ebc2: xor r9, rax
    r9 = t5;

    // 0x14113ebc5: imul r9, rax
    r9 = t6;

    // 0x14113ebc9: mov rcx, r9
    rcx = v3554;

    // 0x14113ebcc: shr rcx, 0x3c
    rcx = t7;

    // 0x14113ebd0: mov r11, r9
    r11 = v3554;

    // 0x14113ebd3: shr r11, 0x20
    r11 = t8;

    // 0x14113ebd7: shr r11, cl
    r11 = t9;

    // 0x14113ebe4: mov r14, r10
    r14 = v3541;

    // 0x14113ebe7: xor r14, rbx
    r14 = t10;

    // 0x14113ebea: imul r14, rbx
    r14 = t11;

    // 0x14113ebee: mov rcx, r14
    rcx = v3594;

    // 0x14113ebf1: shr rcx, 0x3c
    rcx = t12;

    // 0x14113ebf5: mov r15, r14
    r15 = v3594;

    // 0x14113ebf8: shr r15, 0x20
    r15 = t13;

    // 0x14113ebfc: shr r15, cl
    r15 = t14;

    // 0x14113ebff: xor r11, r9
    r11 = t15;

    // 0x14113ec02: imul r11, rax
    r11 = t16;

    // 0x14113ec06: xor r15, r14
    r15 = t17;

    // 0x14113ec09: imul r15, rbx
    r15 = t18;

    // 0x14113ec0d: xor r15, r11
    r15 = t19;

    // 0x14113ec1a: xor rax, r15
    rax = t20;

    // 0x14113ec27: mov rbx, r10
    rbx = v3541;

    // 0x14113ec2a: xor rbx, r9
    rbx = t21;

    // 0x14113ec2d: imul rbx, r9
    rbx = t22;

    // 0x14113ec31: mov rcx, rbx
    rcx = v3672;

    // 0x14113ec34: shr rcx, 0x3c
    rcx = t23;

    // 0x14113ec38: mov r14, rbx
    r14 = v3672;

    // 0x14113ec3b: shr r14, 0x20
    r14 = t24;

    // 0x14113ec3f: shr r14, cl
    r14 = t25;

    // 0x14113ec42: xor r14, rbx
    r14 = t26;

    // 0x14113ec45: imul r14, r9
    r14 = t27;

    // 0x14113ec49: xor r14, r11
    r14 = t28;

    // 0x14113ec56: xor rcx, r14
    rcx = t29;

    // 0x14113ec60: or rcx, rax
    rcx = t30;

    // 0x14113ec63: sete r14b
    r14 = t31;

    // 0x14113ec71: mov r9, r10
    r9 = v3541;

    // 0x14113ec74: xor r9, rax
    r9 = t32;

    // 0x14113ec77: imul r9, rax
    r9 = t33;

    // 0x14113ec7b: mov rcx, r9
    rcx = v3759;

    // 0x14113ec7e: shr rcx, 0x3c
    rcx = t34;

    // 0x14113ec82: mov rbx, r9
    rbx = v3759;

    // 0x14113ec85: shr rbx, 0x20
    rbx = t35;

    // 0x14113ec89: shr rbx, cl
    rbx = t36;

    // 0x14113ec8c: xor rbx, r9
    rbx = t37;

    // 0x14113ec8f: imul rbx, rax
    rbx = t38;

    // 0x14113ec93: xor rbx, r11
    rbx = t39;

    // 0x14113eca9: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x14113ecb1: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x14113ecb9: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x14113eccf: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x14113ecd6: mov r9, qword ptr [r13 + 0xe8]
    r9 = v2051;

    // 0x14113ece4: mov rbx, qword ptr [r13 + 0x120]
    rbx = v2057;

    // 0x14113eceb: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x14113ecf9: mov r9, qword ptr [r13 + 0x170]
    r9 = v2049;

    // 0x14113ed0b: mov r9, qword ptr [rbp - 8]
    r9 = v2871;

    // 0x14113ed17: sete cl
    rcx = t40;

    // 0x14113ed1a: and ecx, r14d
    rcx = t41;

    // 0x14113ed1d: mov rsi, rcx
    rsi = v3940;

    // 0x14113ed31: xor r10, rdx
    r10 = t42;

    // 0x14113ed34: imul r10, rdx
    r10 = t43;

    // 0x14113ed38: mov rcx, r10
    rcx = v3969;

    // 0x14113ed3b: shr rcx, 0x3c
    rcx = t44;

    // 0x14113ed3f: mov r9, r10
    r9 = v3969;

    // 0x14113ed42: shr r9, 0x20
    r9 = t45;

    // 0x14113ed46: shr r9, cl
    r9 = t46;

    // 0x14113ed49: xor r9, r10
    r9 = t47;

    // 0x14113ed4c: imul r9, rdx
    r9 = t48;

    // 0x14113ed50: xor r9, r11
    r9 = t49;

    // 0x14113ed5a: mov rcx, r9
    rcx = v4009;

    // 0x14113ed5d: sub rcx, r8
    rcx = v4027;

    // 0x14113ed6a: add rdx, rcx
    rdx = t50;

    // 0x14113ed6d: imul rdx, rsi
    rdx = t51;

    // 0x14113ed71: add rdx, r8
    rdx = v4047;

    // 0x14113ed78: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2798;

    // 0x14113ed7c: mov r14, qword ptr [rbp - 0x10]
    r14 = v2933;

    // 0x14113ed94: sub r13, rdx
    r13 = t52;

    // 0x14113eda0: mov r10d, ebx
    r10 = t53;

    // 0x14113eda3: and r10d, edx
    r10 = t54;

    // 0x14113eda6: lea ecx, [rdi + rbx]
    rcx = t55;

    // 0x14113eda9: and ecx, edx
    rcx = t56;

    // 0x14113edab: mov r11, rbx
    r11 = v3901;

    // 0x14113edae: shr r11, 0x19
    r11 = t57;

    // 0x14113edb2: mov r8d, r11d
    r8 = t58;

    // 0x14113edb5: and r8d, edx
    r8 = t59;

    // 0x14113edb8: mov r9, rdi
    r9 = v3935;

    // 0x14113edd1: add r11d, edi
    r11 = t60;

    // 0x14113edd4: and edx, r11d
    rdx = t61;

    // 0x14113edd7: shl r11, 0x19
    r11 = t62;

    // 0x14113eddb: or rcx, r11
    rcx = t63;

    // 0x14113edde: mov r10, r9
    r10 = v4150;

    // 0x14113ede5: shr rbx, 0x32
    rbx = t64;

    // 0x14113ede9: add ebx, r10d
    rbx = t65;

    // 0x14113ee06: add edx, ebx
    rdx = t65;

    // 0x14113ee12: and rsi, rcx
    rsi = t66;

    // 0x14113ee15: shl rdx, 0x32
    rdx = t67;

    // 0x14113ee19: or rsi, rdx
    rsi = t68;

    // 0x14113ee26: mov rdi, rsi
    rdi = v4322;

    // 0x14113ee29: mov r9, rsi
    r9 = v4322;

    // 0x14113ee2c: xor rdi, rdx
    rdi = t69;

    // 0x14113ee2f: imul rdi, rdx
    rdi = t70;

    // 0x14113ee33: mov rcx, rdi
    rcx = v4342;

    // 0x14113ee36: shr rcx, 0x3c
    rcx = t71;

    // 0x14113ee3a: mov rsi, rdi
    rsi = v4342;

    // 0x14113ee3d: shr rsi, 0x20
    rsi = t72;

    // 0x14113ee41: shr rsi, cl
    rsi = t73;

    // 0x14113ee44: xor rsi, rdi
    rsi = t74;

    // 0x14113ee47: imul rsi, rdx
    rsi = t75;

    // 0x14113ee55: mov r8, r9
    r8 = v4333;

    // 0x14113ee58: xor r8, rdi
    r8 = t76;

    // 0x14113ee5b: imul r8, rdi
    r8 = t77;

    // 0x14113ee5f: mov rcx, r8
    rcx = v4393;

    // 0x14113ee62: shr rcx, 0x3c
    rcx = t78;

    // 0x14113ee66: mov rdx, r8
    rdx = v4393;

    // 0x14113ee69: shr rdx, 0x20
    rdx = t79;

    // 0x14113ee6d: shr rdx, cl
    rdx = t80;

    // 0x14113ee70: xor rdx, r8
    rdx = t81;

    // 0x14113ee73: imul rdx, rdi
    rdx = t82;

    // 0x14113ee77: xor rsi, rdx
    rsi = t83;

    // 0x14113ee86: xor rdi, rsi
    rdi = t84;

    // 0x14113ee89: setne cl
    rcx = t85;

    // 0x14113ee9a: mov r8, r9
    r8 = v4333;

    // 0x14113ee9d: xor r8, rsi
    r8 = t86;

    // 0x14113eea0: imul r8, rsi
    r8 = t87;

    // 0x14113eea4: mov rcx, r8
    rcx = v4480;

    // 0x14113eea7: shr rcx, 0x3c
    rcx = t88;

    // 0x14113eeab: mov r10, r8
    r10 = v4480;

    // 0x14113eeae: shr r10, 0x20
    r10 = t89;

    // 0x14113eeb2: shr r10, cl
    r10 = t90;

    // 0x14113eeb5: xor r10, r8
    r10 = t91;

    // 0x14113eeb8: imul r10, rsi
    r10 = t92;

    // 0x14113eebc: xor r10, rdx
    r10 = t93;

    // 0x14113eecb: xor rcx, r10
    rcx = t94;

    // 0x14113eece: setne sil
    rsi = t95;

    // 0x14113eed6: or rcx, rdi
    rcx = t96;

    // 0x14113eed9: sete bl
    rbx = t97;

    // 0x14113eeea: mov rdi, r9
    rdi = v4333;

    // 0x14113eeed: xor rdi, rsi
    rdi = t98;

    // 0x14113eef0: imul rdi, rsi
    rdi = t99;

    // 0x14113eef4: mov rcx, rdi
    rcx = v4587;

    // 0x14113eef7: shr rcx, 0x3c
    rcx = t100;

    // 0x14113eefb: mov r8, rdi
    r8 = v4587;

    // 0x14113eefe: shr r8, 0x20
    r8 = t101;

    // 0x14113ef02: shr r8, cl
    r8 = t102;

    // 0x14113ef05: xor r8, rdi
    r8 = t103;

    // 0x14113ef08: imul r8, rsi
    r8 = t104;

    // 0x14113ef11: xor r8, rdx
    r8 = t105;

    // 0x14113ef23: setne dil
    rdi = t106;

    // 0x14113ef30: sete sil
    rsi = t107;

    // 0x14113ef39: mov r10, rsi
    r10 = v4679;

    // 0x14113ef4a: mov rdi, r9
    rdi = v4333;

    // 0x14113ef4d: xor rdi, rsi
    rdi = t108;

    // 0x14113ef50: imul rdi, rsi
    rdi = t109;

    // 0x14113ef54: mov rcx, rdi
    rcx = v4710;

    // 0x14113ef57: shr rcx, 0x3c
    rcx = t110;

    // 0x14113ef5b: mov r8, rdi
    r8 = v4710;

    // 0x14113ef5e: shr r8, 0x20
    r8 = t111;

    // 0x14113ef62: shr r8, cl
    r8 = t112;

    // 0x14113ef65: xor r8, rdi
    r8 = t113;

    // 0x14113ef68: imul r8, rsi
    r8 = t114;

    // 0x14113ef6c: xor r8, rdx
    r8 = t115;

    // 0x14113ef77: mov rbx, qword ptr [rbp - 8]
    rbx = v4051;

    // 0x14113ef7b: lea r9, [rbx + r13]
    r9 = v4779;

    // 0x14113ef7f: mov rcx, r8
    rcx = v4750;

    // 0x14113ef82: sub rcx, r9
    rcx = t116;

    // 0x14113ef8f: add r12, rcx
    r12 = t117;

    // 0x14113ef9c: mov rdx, rax
    rdx = v3886;

    // 0x14113ef9f: xor rdx, r8
    rdx = t118;

    // 0x14113efa2: imul rdx, r8
    rdx = t119;

    // 0x14113efa6: mov rcx, rdx
    rcx = v4814;

    // 0x14113efa9: shr rcx, 0x3c
    rcx = t120;

    // 0x14113efad: mov rsi, rdx
    rsi = v4814;

    // 0x14113efb0: shr rsi, 0x20
    rsi = t121;

    // 0x14113efb4: shr rsi, cl
    rsi = t122;

    // 0x14113efb7: xor rsi, rdx
    rsi = t123;

    // 0x14113efc4: mov r14, rax
    r14 = v3886;

    // 0x14113efc7: xor r14, r11
    r14 = t124;

    // 0x14113efca: imul r14, r11
    r14 = t125;

    // 0x14113efce: mov rcx, r14
    rcx = v4861;

    // 0x14113efd1: shr rcx, 0x3c
    rcx = t126;

    // 0x14113efd5: mov rdx, r14
    rdx = v4861;

    // 0x14113efd8: shr rdx, 0x20
    rdx = t127;

    // 0x14113efdc: shr rdx, cl
    rdx = t128;

    // 0x14113efdf: imul rsi, r8
    rsi = t129;

    // 0x14113efe3: xor rdx, r14
    rdx = t130;

    // 0x14113efe6: imul rdx, r11
    rdx = t131;

    // 0x14113efea: xor rsi, rdx
    rsi = t132;

    // 0x14113eff7: mov r11, rax
    r11 = v3886;

    // 0x14113effa: xor r11, r8
    r11 = t133;

    // 0x14113effd: imul r11, r8
    r11 = t134;

    // 0x14113f001: mov rcx, r11
    rcx = v4923;

    // 0x14113f004: shr rcx, 0x3c
    rcx = t135;

    // 0x14113f008: mov r14, r11
    r14 = v4923;

    // 0x14113f00b: shr r14, 0x20
    r14 = t136;

    // 0x14113f00f: shr r14, cl
    r14 = t137;

    // 0x14113f01c: xor rcx, rsi
    rcx = t138;

    // 0x14113f01f: xor r14, r11
    r14 = t139;

    // 0x14113f022: imul r14, r8
    r14 = t140;

    // 0x14113f026: xor r14, rdx
    r14 = t141;

    // 0x14113f033: xor rsi, r14
    rsi = t142;

    // 0x14113f036: or rsi, rcx
    rsi = t143;

    // 0x14113f043: mov r11, rax
    r11 = v3886;

    // 0x14113f046: xor r11, r8
    r11 = t144;

    // 0x14113f049: imul r11, r8
    r11 = t145;

    // 0x14113f04d: mov rcx, r11
    rcx = v5006;

    // 0x14113f050: shr rcx, 0x3c
    rcx = t146;

    // 0x14113f054: mov r14, r11
    r14 = v5006;

    // 0x14113f057: shr r14, 0x20
    r14 = t147;

    // 0x14113f05b: shr r14, cl
    r14 = t148;

    // 0x14113f05e: xor r14, r11
    r14 = t149;

    // 0x14113f061: imul r14, r8
    r14 = t150;

    // 0x14113f065: xor r14, rdx
    r14 = t151;

    // 0x14113f072: xor rcx, r14
    rcx = t152;

    // 0x14113f07b: or rcx, rsi
    rcx = t153;

    // 0x14113f07e: sete dil
    rdi = t154;

    // 0x14113f082: mov r11, rdi
    r11 = v5080;

    // 0x14113f08f: xor rax, rsi
    rax = t155;

    // 0x14113f092: imul rax, rsi
    rax = t156;

    // 0x14113f096: mov rcx, rax
    rcx = v5093;

    // 0x14113f099: shr rcx, 0x3c
    rcx = t157;

    // 0x14113f09d: mov r10, rax
    r10 = v5093;

    // 0x14113f0a0: shr r10, 0x20
    r10 = t158;

    // 0x14113f0a4: shr r10, cl
    r10 = t159;

    // 0x14113f0a7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3102;

    // 0x14113f0ab: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3414;

    // 0x14113f0bb: mov r14, r11
    r14 = v5139;

    // 0x14113f0c2: xor r10, rax
    r10 = t160;

    // 0x14113f0c5: imul r10, rsi
    r10 = t161;

    // 0x14113f0c9: xor r10, rdx
    r10 = t162;

    // 0x14113f0cc: mov rax, r10
    rax = v5170;

    // 0x14113f0cf: sub rax, rbx
    rax = t163;

    // 0x14113f0d2: sub rax, r13
    rax = v5179;

    // 0x14113f0d5: sub rax, r12
    rax = v5187;

    // 0x14113f0e2: add r8, rax
    r8 = t164;

    // 0x14113f0ef: mov rax, r15
    rax = v3933;

    // 0x14113f0f2: xor rax, r11
    rax = v5213;

    // 0x14113f0f9: mov rcx, rax
    rcx = v5224;

    // 0x14113f100: mov rdx, rax
    rdx = v5224;

    // 0x14113f117: mov rax, r15
    rax = v3933;

    // 0x14113f11a: xor rax, rdi
    rax = v5260;

    // 0x14113f121: mov rcx, rax
    rcx = v5271;

    // 0x14113f128: mov rsi, rax
    rsi = v5271;

    // 0x14113f14a: mov rdi, r15
    rdi = v3933;

    // 0x14113f14d: xor rdi, rax
    rdi = v5322;

    // 0x14113f154: mov rcx, rdi
    rcx = v5333;

    // 0x14113f15b: mov r11, rdi
    r11 = v5333;

    // 0x14113f18d: mov r13, qword ptr [rbp - 0x28]
    r13 = v2798;

    // 0x14113f194: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2817;

    // 0x14113f19e: add r9, r12
    r9 = v4781;

    // 0x14113f1a1: add r9, r8
    r9 = v5415;

    // 0x14113f1ae: sub rdx, r9
    rdx = t165;

    // 0x14113f1b9: mov rbx, rdi
    rbx = v5441;

    // 0x14113f1cf: mov r14, r15
    r14 = v3933;

    // 0x14113f1d2: xor r14, rdi
    r14 = v5465;

    // 0x14113f1d9: mov rcx, r14
    rcx = v5476;

    // 0x14113f1e0: mov r11, r14
    r11 = v5476;

    // 0x14113f21b: mov rdi, r15
    rdi = v3933;

    // 0x14113f21e: xor rdi, rax
    rdi = v5546;

    // 0x14113f225: mov rcx, rdi
    rcx = v5557;

    // 0x14113f22c: mov r11, rdi
    r11 = v5557;

    // 0x14113f240: sub r11, qword ptr [rbp - 8]
    r11 = t166;

    // 0x14113f244: sub r11, qword ptr [rbp - 0x30]
    r11 = v5604;

    // 0x14113f248: sub r11, r12
    r11 = v5612;

    // 0x14113f24b: sub r11, r8
    r11 = v5620;

    // 0x14113f24e: sub r11, rdx
    r11 = v5628;

    // 0x14113f25b: add rax, r11
    rax = t167;

    // 0x14113f25e: mov r11, qword ptr [rbp - 0x70]
    r11 = v3834;

    // 0x14113f262: add r9, r11
    r9 = t168;

    // 0x14113f265: add r9, rdx
    r9 = v5656;

    // 0x14113f272: add rdx, r9
    rdx = t169;

    // 0x14113f27d: add rdx, rax
    rdx = v5674;

    // 0x14113f288: mov rsi, r15
    rsi = v3933;

    // 0x14113f291: mov rax, qword ptr [rbp - 0x80]
    rax = v3847;

    // 0x14113f295: sub rsi, rax
    rsi = t170;

    // 0x14113f298: or r14, rbx
    r14 = v5447;

    // 0x14113f29b: mov r12, rbx
    r12 = v5447;

    // 0x14113f2a2: add rsi, rax
    rsi = v5731;

    // 0x14113f2a5: mov r13, qword ptr [rbp - 0x78]
    r13 = v3524;

    // 0x14113f2b1: mov r9, qword ptr [rbp - 0x88]
    r9 = v3903;

    // 0x14113f2b8: mov rcx, r9
    rcx = v5786;

    // 0x14113f2bb: mov rax, qword ptr [rbp - 0x90]
    rax = v3860;

    // 0x14113f2c2: sub rcx, rax
    rcx = t171;

    // 0x14113f2c9: add rcx, rax
    rcx = v5790;

    // 0x14113f2d0: mov rsi, r15
    rsi = v3933;

    // 0x14113f2d3: mov rax, qword ptr [rbp - 0x98]
    rax = v3873;

    // 0x14113f2da: or rsi, rax
    rsi = v5825;

    // 0x14113f2dd: lea rcx, [r15 + rax]
    rcx = v5825;

    // 0x14113f2e1: mov rdi, rcx
    rdi = v5834;

    // 0x14113f2f1: mov r8, rax
    r8 = v5825;

    // 0x14113f31a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3888;

    // 0x14113f321: sub rcx, rsi
    rcx = t172;

    // 0x14113f324: add rcx, r15
    rcx = v5935;

    // 0x14113f32b: add rcx, rsi
    rcx = v5933;

    // 0x14113f335: mov rax, qword ptr [rbp - 0x58]
    rax = v4456;

    // 0x14113f339: or rax, qword ptr [rbp - 0x40]
    rax = t173;

    // 0x14113f33d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2903;

    // 0x14113f344: mov r15, qword ptr [rbp - 0x18]
    r15 = v5139;

    // 0x14113f348: or rsi, r15
    rsi = v5983;

    // 0x14113f34b: or rsi, r14
    rsi = v5987;

    // 0x14113f34e: or rsi, qword ptr [rbp - 0x50]
    rsi = t174;

    // 0x14113f352: or rsi, rax
    rsi = t175;

    // 0x14113f35f: imul rcx, rsi
    rcx = t176;

    // 0x14113f363: mov rdi, rsi
    rdi = v6008;

    // 0x14113f370: add rsi, rcx
    rsi = t177;

    // 0x14113f38c: imul rcx, rdi
    rcx = t178;

    // 0x14113f39a: add rsi, rcx
    rsi = t179;

    // 0x14113f39d: imul rsi, r9
    rsi = t180;

    // 0x14113f3b2: mov rax, qword ptr [rbp - 0x48]
    rax = v4333;

    // 0x14113f3b6: imul rsi, rax
    rsi = t181;

    // 0x14113f3c4: imul rcx, rax
    rcx = t182;

    // 0x14113f3d2: imul rdi, rax
    rdi = t183;

    // 0x14113f3d6: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2796;

    // 0x14113f3dd: sub rsi, r8
    rsi = t184;

    // 0x14113f3e0: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4074;

    // 0x14113f3eb: add r8, rsi
    r8 = v6099;

    // 0x14113f3ee: sub rcx, r8
    rcx = t185;

    // 0x14113f3f1: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4679;

    // 0x14113f3f9: sub rdi, r8
    rdi = t186;

    // 0x14113f3fc: add r8, rcx
    r8 = v6115;

    // 0x14113f3ff: sub rdi, rcx
    rdi = v6137;

    // 0x14113f402: add rcx, rsi
    rcx = v6111;

    // 0x14113f409: add r8, rdi
    r8 = v6145;

    // 0x14113f40c: add rcx, rdi
    rcx = v6169;

    // 0x14113f416: add rcx, r8
    rcx = v6173;

    // 0x14113f420: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3916;

    // 0x14113f427: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3935;

    // 0x14113f42e: sub rsi, rcx
    rsi = t187;

    // 0x14113f435: add rsi, rcx
    rsi = v6220;

    // 0x14113f449: add rax, qword ptr [rbp - 0xc8]
    rax = t188;

    // 0x14113f450: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3940;

    // 0x14113f457: imul rax, r8
    rax = t189;

    // 0x14113f465: sub rcx, rax
    rcx = t190;

    // 0x14113f46c: mov rdi, r11
    rdi = v5654;

    // 0x14113f46f: add rax, r11
    rax = t191;

    // 0x14113f472: add rax, rcx
    rax = v6287;

    // 0x14113f47f: sub rcx, rax
    rcx = t192;

    // 0x14113f486: add rcx, rax
    rcx = v6295;

    // 0x14113f493: sub rax, rcx
    rax = t193;

    // 0x14113f4a0: add rsi, rcx
    rsi = t194;

    // 0x14113f4a7: add rsi, rax
    rsi = v6337;

    // 0x14113f4be: add rax, r10
    rax = t195;

    // 0x14113f4cf: add rcx, rax
    rcx = v6390;

    // 0x14113f4e6: add rax, qword ptr [rbp - 0x68]
    rax = t196;

    // 0x14113f4fb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3517;

    // 0x14113f51e: add rcx, rsi
    rcx = v6454;

    // 0x14113f521: imul rcx, r8
    rcx = t197;

    // 0x14113f525: sub rsi, rcx
    rsi = t198;

    // 0x14113f532: add rdi, rsi
    rdi = t199;

    // 0x14113f539: sub rsi, rdi
    rsi = v6468;

    // 0x14113f546: add r8, rsi
    r8 = t200;

    // 0x14113f54d: sub rsi, r8
    rsi = v6490;

    // 0x14113f55a: add r9, rsi
    r9 = t201;

    // 0x14113f561: sub rsi, r9
    rsi = v6512;

    // 0x14113f56e: add r10, rsi
    r10 = t202;

    // 0x14113f575: sub rsi, r10
    rsi = v6534;

    // 0x14113f582: add r11, rsi
    r11 = t203;

    // 0x14113f58a: add rax, qword ptr [rbp - 0xf8]
    rax = v2794;

    // 0x14113f591: add rax, rcx
    rax = t204;

    // 0x14113f594: add rax, rdi
    rax = v6586;

    // 0x14113f597: add rax, r8
    rax = v6594;

    // 0x14113f59a: add rax, r9
    rax = v6602;

    // 0x14113f59d: add rax, r10
    rax = v6610;

    // 0x14113f5a0: add rax, r11
    rax = v6618;

    // 0x14113f5a3: add rax, rdx
    rax = t205;

    // 0x14113f5b0: add rcx, rax
    rcx = t206;

    // 0x14113f5b3: mov r12, r13
    r12 = v5762;

    // 0x14113f5bd: pop rbp
    rbp = v2057;

    // 0x141481d4b: mov rbp, rsp
    rbp = v6667;

    // 0x141481d55: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141481d5d: mov r13, qword ptr [r12 + 0x198]
    r13 = v6349;

    // 0x141481d86: seta r14b
    r14 = t207;

    // 0x141481d90: mov eax, esi
    rax = t208;

    // 0x141481d92: and eax, r8d
    rax = t209;

    // 0x141481d95: lea ecx, [rsi + 0x101]
    rcx = t210;

    // 0x141481d9b: and ecx, r8d
    rcx = t211;

    // 0x141481d9e: mov rdx, rsi
    rdx = v6689;

    // 0x141481da1: mov rdi, rsi
    rdi = v6689;

    // 0x141481dab: shr rdx, 0x1d
    rdx = t212;

    // 0x141481daf: mov esi, edx
    rsi = t213;

    // 0x141481db1: and esi, r8d
    rsi = t214;

    // 0x141481db6: adc edx, 0
    rdx = t215;

    // 0x141481db9: mov rax, qword ptr [r12]
    rax = v5697;

    // 0x141481dc4: mov eax, edx
    rax = t215;

    // 0x141481dc6: and eax, r8d
    rax = t216;

    // 0x141481dc9: shl rdx, 0x1d
    rdx = t217;

    // 0x141481dcd: or rcx, rdx
    rcx = t218;

    // 0x141481dd0: mov rdx, rdi
    rdx = v6752;

    // 0x141481dd3: shr rdx, 0x3a
    rdx = t219;

    // 0x141481dd9: adc dl, 0
    rdx = t220;

    // 0x141481ddc: movzx eax, dl
    rax = t221;

    // 0x141481ddf: shl rax, 0x3a
    rax = t222;

    // 0x141481ded: and rcx, rdx
    rcx = t223;

    // 0x141481df7: sub rcx, rbx
    rcx = t224;

    // 0x141481dfa: add rcx, rax
    rcx = t225;

    // 0x141481e0e: xor rsi, r13
    rsi = t226;

    // 0x141481e11: sub rsi, rax
    rsi = t227;

    // 0x141481e1e: add rax, rsi
    rax = t228;

    // 0x141481e21: mov rsi, qword ptr [r12 + 8]
    rsi = v5754;

    // 0x141481e2d: imul rcx, r14
    rcx = t229;

    // 0x141481e31: mov rsi, qword ptr [r12 + 0x30]
    rsi = v5804;

    // 0x141481e49: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141481e55: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x141481e64: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6033;

    // 0x141481e73: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141481e82: mov rsi, qword ptr [r12 + 0x150]
    rsi = v6064;

    // 0x141481e91: mov rsi, qword ptr [r12 + 0x158]
    rsi = v6201;

    // 0x141481ea0: mov rsi, qword ptr [r12 + 0x170]
    rsi = v6236;

    // 0x141481ebd: mov rdi, rcx
    rdi = v7063;

    // 0x141481ec0: mov r10, rcx
    r10 = v7063;

    // 0x141481ec3: xor rdi, rsi
    rdi = v7065;

    // 0x141481eca: mov rcx, rdi
    rcx = v7078;

    // 0x141481ed1: mov r8, rdi
    r8 = v7078;

    // 0x141481ee8: mov r9, r10
    r9 = v7069;

    // 0x141481eeb: xor r9, rdx
    r9 = v7114;

    // 0x141481ef2: mov rcx, r9
    rcx = v7125;

    // 0x141481ef9: mov rdi, r9
    rdi = v7125;

    // 0x141481f11: mov rdx, r8
    rdx = v7154;

    // 0x141481f1e: mov r8, r10
    r8 = v7069;

    // 0x141481f25: xor r8, rsi
    r8 = v7178;

    // 0x141481f2c: mov rcx, r8
    rcx = v7200;

    // 0x141481f33: mov r9, r8
    r9 = v7200;

    // 0x141481f8c: mov r9, r10
    r9 = v7069;

    // 0x141481f8f: xor r9, r8
    r9 = v7313;

    // 0x141481f96: mov rcx, r9
    rcx = v7324;

    // 0x141481f9d: mov r10, r9
    r10 = v7324;

    // 0x141481fdd: xor rcx, r13
    rcx = t230;

    // 0x141481fea: add r11, rcx
    r11 = t231;

    // 0x141481ff7: add rcx, r11
    rcx = t232;

    // 0x141482004: xor rdi, r13
    rdi = t233;

    // 0x141482007: mov r8, r15
    r8 = v6985;

    // 0x14148200d: mov r15, rdx
    r15 = v7427;

    // 0x141482010: add r8, rdi
    r8 = t234;

    // 0x14148201d: add rdi, r8
    rdi = t235;

    // 0x141482028: add rax, rsi
    rax = v7278;

    // 0x14148202f: add rcx, rsi
    rcx = v7278;

    // 0x141482036: add rdi, rsi
    rdi = v7278;

    // 0x14148203d: imul rax, r14
    rax = t236;

    // 0x141482053: imul rcx, r14
    rcx = t237;

    // 0x14148205b: imul rdi, r14
    rdi = t238;

    // 0x141482074: mov rsi, r10
    rsi = v7581;

    // 0x14148208e: mov rdi, rcx
    rdi = v7645;

    // 0x141482095: or r14, rdi
    r14 = v7596;

    // 0x141482098: mov rdi, r10
    rdi = v7581;

    // 0x1414820cf: mov r11, rdx
    r11 = v7575;

    // 0x1414820d2: xor r11, r8
    r11 = v7725;

    // 0x1414820d9: mov rcx, r11
    rcx = v7736;

    // 0x1414820e0: mov rax, r11
    rax = v7736;

    // 0x1414820e7: shr rax, cl
    rax = v7751;

    // 0x1414820ea: or r14, rdi
    r14 = v7718;

    // 0x1414820fe: mov r8, rdx
    r8 = v7575;

    // 0x141482101: xor r8, rdi
    r8 = v7783;

    // 0x141482108: mov rcx, r8
    rcx = v7794;

    // 0x14148210f: mov r11, r8
    r11 = v7794;

    // 0x141482120: mov r8, r15
    r8 = v7474;

    // 0x14148214b: mov r11, rdx
    r11 = v7575;

    // 0x141482155: xor r11, rdi
    r11 = v7875;

    // 0x14148215c: mov rcx, r11
    rcx = v7897;

    // 0x141482163: mov r15, r11
    r15 = v7897;

    // 0x141482196: mov r11, rdx
    r11 = v7575;

    // 0x141482199: xor r11, rdi
    r11 = v7960;

    // 0x1414821a0: mov rcx, r11
    rcx = v7971;

    // 0x1414821a7: mov r15, r11
    r15 = v7971;

    // 0x1414821e0: mov r15, r10
    r15 = v7581;

    // 0x1414821e3: xor r15, rax
    r15 = v8043;

    // 0x1414821ea: mov rcx, r15
    rcx = v8054;

    // 0x1414821f1: mov r11, r15
    r11 = v8054;

    // 0x141482213: mov r12, r10
    r12 = v7581;

    // 0x141482216: xor r12, rax
    r12 = v8094;

    // 0x14148221d: mov rcx, r12
    rcx = v8116;

    // 0x141482224: mov r15, r12
    r15 = v8116;

    // 0x14148224d: mov rdx, rax
    rdx = v8187;

    // 0x14148225e: mov r13, r10
    r13 = v7581;

    // 0x141482261: xor r13, r11
    r13 = v8202;

    // 0x141482268: mov rcx, r13
    rcx = v8213;

    // 0x14148226f: mov r12, r13
    r12 = v8213;

    // 0x1414822a5: mov rax, r10
    rax = v7581;

    // 0x1414822af: xor rax, r11
    rax = v8288;

    // 0x1414822b6: mov rcx, rax
    rcx = v8310;

    // 0x1414822bd: mov r12, rax
    r12 = v8310;

    // 0x141482317: mov r11, qword ptr [rbp - 0x30]
    r11 = v7069;

    // 0x141482344: mov r11, rcx
    r11 = v8499;

    // 0x141482347: mov r15, rcx
    r15 = v8499;

    // 0x14148234a: xor r11, rdi
    r11 = v8501;

    // 0x141482351: mov rcx, r11
    rcx = v8514;

    // 0x141482358: mov rdx, r11
    rdx = v8514;

    // 0x141482373: mov r11, r15
    r11 = v8505;

    // 0x141482376: mov r12, r15
    r12 = v8505;

    // 0x141482379: xor r11, rdi
    r11 = v8554;

    // 0x141482380: mov rcx, r11
    rcx = v8567;

    // 0x141482387: mov r15, r11
    r15 = v8567;

    // 0x1414823ba: mov r15, r12
    r15 = v8558;

    // 0x1414823bd: mov r13, r12
    r13 = v8558;

    // 0x1414823c4: xor r15, r11
    r15 = v8639;

    // 0x1414823cb: mov rcx, r15
    rcx = v8663;

    // 0x1414823d2: mov r12, r15
    r12 = v8663;

    // 0x141482417: mov r11, r13
    r11 = v8643;

    // 0x14148241a: xor r11, rdi
    r11 = v8759;

    // 0x141482421: mov rcx, r11
    rcx = v8770;

    // 0x141482428: mov r15, r11
    r15 = v8770;

    // 0x14148246a: imul r8, r9
    r8 = v7836;

    // 0x141482471: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6724;

    // 0x141482475: imul r8, rdi
    r8 = t239;

    // 0x141482491: or r14, rsi
    r14 = v8889;

    // 0x141482499: mov rax, qword ptr [rbp - 0x28]
    rax = v7665;

    // 0x1414824c9: mov r11, rbx
    r11 = v8955;

    // 0x1414824cc: xor r11, r10
    r11 = v8975;

    // 0x1414824d3: mov rcx, r11
    rcx = v8986;

    // 0x1414824da: mov rsi, r11
    rsi = v8986;

    // 0x1414824e4: or r14, r8
    r14 = v8968;

    // 0x1414824f8: mov r10, rbx
    r10 = v8955;

    // 0x1414824fb: xor r10, r8
    r10 = v9033;

    // 0x141482502: mov rcx, r10
    rcx = v9044;

    // 0x141482509: mov r11, r10
    r11 = v9044;

    // 0x141482552: mov r8, rbx
    r8 = v8955;

    // 0x141482555: xor r8, rsi
    r8 = v9137;

    // 0x14148255c: mov rcx, r8
    rcx = v9148;

    // 0x141482563: mov r10, r8
    r10 = v9148;

    // 0x14148256a: shr r10, cl
    r10 = v9163;

    // 0x141482591: mov r13, rsi
    r13 = v9223;

    // 0x1414825a5: mov r8, rbx
    r8 = v8955;

    // 0x1414825a8: xor r8, rsi
    r8 = v9238;

    // 0x1414825af: mov rcx, r8
    rcx = v9249;

    // 0x1414825b6: mov r10, r8
    r10 = v9249;

    // 0x1414825f1: or rcx, r9
    rcx = v9328;

    // 0x1414825fb: imul rax, rcx
    rax = v9086;

    // 0x141482602: imul rax, rdi
    rax = t240;

    // 0x141482614: xor rcx, qword ptr [rbp - 0x40]
    rcx = t241;

    // 0x14148261f: mov rax, qword ptr [rbp - 0x38]
    rax = v6972;

    // 0x141482623: add rcx, rax
    rcx = t242;

    // 0x141482626: neg rcx
    rcx = t243;

    // 0x141482629: lea rdx, [rcx + rbp]
    rdx = t244;

    // 0x14148262d: add rdx, -0x110
    rdx = t245;

    // 0x14148263e: mov r8, r10
    r8 = v9369;

    // 0x141482641: xor r8, rdi
    r8 = v9419;

    // 0x141482648: mov rcx, r8
    rcx = v9430;

    // 0x14148264f: mov rsi, r8
    rsi = v9430;

    // 0x141482663: add rax, rdx
    rax = t246;

    // 0x14148267e: mov r8, r10
    r8 = v9369;

    // 0x141482681: xor r8, rdi
    r8 = v9491;

    // 0x141482688: mov rcx, r8
    rcx = v9502;

    // 0x14148268f: mov rdx, r8
    rdx = v9502;

    // 0x1414826ba: mov r8, r10
    r8 = v9369;

    // 0x1414826bd: mov rax, r10
    rax = v9369;

    // 0x1414826c7: xor r8, rsi
    r8 = v9558;

    // 0x1414826ce: mov rcx, r8
    rcx = v9582;

    // 0x1414826d5: mov r10, r8
    r10 = v9582;

    // 0x1414826f8: or rcx, rdi
    rcx = v9551;

    // 0x141482709: mov r8, rax
    r8 = v9562;

    // 0x14148270c: xor r8, rdi
    r8 = v9654;

    // 0x141482713: mov rcx, r8
    rcx = v9665;

    // 0x14148271a: mov r10, r8
    r10 = v9665;

    // 0x14148274c: mov rax, rbx
    rax = v8955;

    // 0x141482757: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7575;

    // 0x14148275e: mov rdx, rcx
    rdx = v9764;

    // 0x141482771: mov r8, rbx
    r8 = v8955;

    // 0x14148278f: mov rdx, rcx
    rdx = v9764;

    // 0x1414827a3: mov rdi, rdx
    rdi = v9836;

    // 0x1414827cd: mov r9, r8
    r9 = v9929;

    // 0x1414827d7: mov rdx, rbx
    rdx = v8955;

    // 0x14148283d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8187;

    // 0x141482854: mov r9, rsi
    r9 = v10115;

    // 0x141482870: mov rdi, rcx
    rdi = v10202;

    // 0x141482879: or rsi, rdi
    rsi = v10212;

    // 0x141482883: sbb rax, rax
    rax = v10241;

    // 0x14148288d: or rsi, rax
    rsi = v10251;

    // 0x14148289a: mov rdi, rsi
    rdi = v10265;

    // 0x14148289d: xor rdi, rax
    rdi = v10272;

    // 0x1414828a4: mov rcx, rdi
    rcx = v10283;

    // 0x1414828ab: mov r9, rdi
    r9 = v10283;

    // 0x1414828c6: xor rsi, rax
    rsi = v10323;

    // 0x1414828cd: mov rcx, rsi
    rcx = v10332;

    // 0x1414828d4: mov rdi, rsi
    rdi = v10332;

    // 0x141482909: mov rax, r12
    rax = v10401;

    // 0x14148294b: mov rsi, r12
    rsi = v10401;

    // 0x141482967: mov r9, rax
    r9 = v10557;

    // 0x1414829a8: mov rcx, r9
    rcx = v10666;

    // 0x1414829b5: mov r9, qword ptr [rbp - 0x48]
    r9 = v10411;

    // 0x1414829ca: mov r13, qword ptr [rbp - 0x28]
    r13 = v8955;

    // 0x1414829d2: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7575;

    // 0x1414829ef: mov rcx, qword ptr [rbp - 0x180]
    rcx = v9836;

    // 0x141482a1b: mov rcx, qword ptr [rbp - 0x188]
    rcx = v9768;

    // 0x141482a28: mov rsi, r10
    rsi = v10871;

    // 0x141482a5b: mov r10, r11
    r10 = v10924;

    // 0x141482a65: mov rcx, r10
    rcx = v10942;

    // 0x141482a6c: mov r8, r10
    r8 = v10942;

    // 0x141482a80: mov rbx, r11
    rbx = v10924;

    // 0x141482a8a: mov rcx, rbx
    rcx = v10982;

    // 0x141482a91: mov r15, rbx
    r15 = v10982;

    // 0x141482ac3: mov r10, r11
    r10 = v10924;

    // 0x141482acd: mov rcx, r10
    rcx = v11060;

    // 0x141482ad4: mov rbx, r10
    rbx = v11060;

    // 0x141482b09: mov rcx, r11
    rcx = v11132;

    // 0x141482b10: mov r10, r11
    r10 = v11132;

    // 0x141482b69: mov rax, qword ptr [rbp - 0xb8]
    rax = v9369;

    // 0x141482b75: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8955;

    // 0x141482ba0: mov rax, qword ptr [rbp - 0xa0]
    rax = v9798;

    // 0x141482bb2: mov rsi, rax
    rsi = v11378;

    // 0x141482bdf: mov r15, r9
    r15 = v11355;

    // 0x141482cc5: mov r9, rdx
    r9 = v11751;

    // 0x141482ccf: mov rcx, r9
    rcx = v11769;

    // 0x141482cd6: mov rax, r9
    rax = v11769;

    // 0x141482cf1: mov r10, rdx
    r10 = v11751;

    // 0x141482cfb: mov rcx, r10
    rcx = v11820;

    // 0x141482d02: mov rsi, r10
    rsi = v11820;

    // 0x141482d20: mov r11, rdx
    r11 = v11751;

    // 0x141482d2a: mov rcx, r11
    rcx = v11878;

    // 0x141482d31: mov r9, r11
    r9 = v11878;

    // 0x141482d63: mov rcx, rdx
    rcx = v11943;

    // 0x141482d6a: mov r10, rdx
    r10 = v11943;

    // 0x141482da3: mov r12, qword ptr [rbp - 0x10]
    r12 = v9746;

    // 0x141482ddd: or rcx, qword ptr [rbp - 0xe8]
    rcx = v9335;

    // 0x141482e04: or rcx, rax
    rcx = v12126;

    // 0x141482e07: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v9461;

    // 0x141482e0f: mov rax, qword ptr [rbp - 0x38]
    rax = v6972;

    // 0x141482e1d: add rax, qword ptr [rbp - 0xe0]
    rax = t247;

    // 0x141482e24: mov rdx, rax
    rdx = v12208;

    // 0x141482e31: add rax, rdx
    rax = t248;

    // 0x141482e34: add rax, rcx
    rax = t249;

    // 0x141482e41: mov r8, qword ptr [rbp - 0x100]
    r8 = v6689;

    // 0x141482e48: mov rdi, r8
    rdi = v12238;

    // 0x141482e4b: xor rdi, rdx
    rdi = t250;

    // 0x141482e4e: imul rdi, rdx
    rdi = t251;

    // 0x141482e52: mov rcx, rdi
    rcx = v12249;

    // 0x141482e55: shr rcx, 0x3c
    rcx = t252;

    // 0x141482e59: mov rsi, rdi
    rsi = v12249;

    // 0x141482e5c: shr rsi, 0x20
    rsi = t253;

    // 0x141482e60: shr rsi, cl
    rsi = t254;

    // 0x141482e6d: mov r10, r8
    r10 = v12238;

    // 0x141482e70: xor r10, r9
    r10 = t255;

    // 0x141482e73: imul r10, r9
    r10 = t256;

    // 0x141482e77: mov rcx, r10
    rcx = v12289;

    // 0x141482e7a: shr rcx, 0x3c
    rcx = t257;

    // 0x141482e7e: mov r11, r10
    r11 = v12289;

    // 0x141482e81: shr r11, 0x20
    r11 = t258;

    // 0x141482e85: shr r11, cl
    r11 = t259;

    // 0x141482e88: xor rsi, rdi
    rsi = t260;

    // 0x141482e8b: imul rsi, rdx
    rsi = t261;

    // 0x141482e8f: xor r11, r10
    r11 = t262;

    // 0x141482e92: imul r11, r9
    r11 = t263;

    // 0x141482e96: xor r11, rsi
    r11 = t264;

    // 0x141482ea3: add rdx, r11
    rdx = t265;

    // 0x141482eb0: mov r9, r8
    r9 = v12238;

    // 0x141482eb3: xor r9, rdi
    r9 = t266;

    // 0x141482eb6: imul r9, rdi
    r9 = t267;

    // 0x141482eba: mov rcx, r9
    rcx = v12368;

    // 0x141482ebd: shr rcx, 0x3c
    rcx = t268;

    // 0x141482ec1: mov r10, r9
    r10 = v12368;

    // 0x141482ec4: shr r10, 0x20
    r10 = t269;

    // 0x141482ec8: shr r10, cl
    r10 = t270;

    // 0x141482ecb: xor r10, r9
    r10 = t271;

    // 0x141482ece: imul r10, rdi
    r10 = t272;

    // 0x141482ed2: xor r10, rsi
    r10 = t273;

    // 0x141482edf: xor r9, r10
    r9 = t274;

    // 0x141482eec: mov r10, r8
    r10 = v12238;

    // 0x141482eef: xor r10, rdi
    r10 = t275;

    // 0x141482ef2: imul r10, rdi
    r10 = t276;

    // 0x141482ef6: mov rcx, r10
    rcx = v12435;

    // 0x141482ef9: shr rcx, 0x3c
    rcx = t277;

    // 0x141482efd: mov r11, r10
    r11 = v12435;

    // 0x141482f00: shr r11, 0x20
    r11 = t278;

    // 0x141482f04: shr r11, cl
    r11 = t279;

    // 0x141482f07: xor r11, r10
    r11 = t280;

    // 0x141482f0a: imul r11, rdi
    r11 = t281;

    // 0x141482f0e: xor r11, rsi
    r11 = t282;

    // 0x141482f1b: xor rcx, r11
    rcx = t283;

    // 0x141482f1e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6724;

    // 0x141482f22: imul rax, rbx
    rax = t284;

    // 0x141482f28: or rcx, r9
    rcx = t285;

    // 0x141482f2b: sete dil
    rdi = t286;

    // 0x141482f39: xor r8, r9
    r8 = t287;

    // 0x141482f3c: imul r8, r9
    r8 = t288;

    // 0x141482f40: mov rcx, r8
    rcx = v12522;

    // 0x141482f43: shr rcx, 0x3c
    rcx = t289;

    // 0x141482f47: mov r10, r8
    r10 = v12522;

    // 0x141482f4a: shr r10, 0x20
    r10 = t290;

    // 0x141482f4e: shr r10, cl
    r10 = t291;

    // 0x141482f51: xor r10, r8
    r10 = t292;

    // 0x141482f54: imul r10, r9
    r10 = t293;

    // 0x141482f58: xor r10, rsi
    r10 = t294;

    // 0x141482f6b: sete r8b
    r8 = t295;

    // 0x141482f79: mov r9, qword ptr [rbp - 0x30]
    r9 = v7069;

    // 0x141482f7d: xor r9, rsi
    r9 = v12588;

    // 0x141482f84: mov rcx, r9
    rcx = v12599;

    // 0x141482f8b: mov r10, r9
    r10 = v12599;

    // 0x141482f99: and r8d, edi
    r8 = t296;

    // 0x141482fb8: imul rdx, r8
    rdx = t297;

    // 0x141482fbc: mov rax, qword ptr [rbp - 0x40]
    rax = v6691;

    // 0x141482fc0: mov ecx, eax
    rcx = t298;

    // 0x141482fc2: mov rsi, rbx
    rsi = v12491;

    // 0x141482fc5: and ecx, esi
    rcx = t299;

    // 0x141482fd5: sub rax, rdx
    rax = t300;

    // 0x141482fd8: imul rax, rcx
    rax = t301;

    // 0x141482fdc: add rax, rdx
    rax = t302;

    // 0x141482fdf: mov rcx, r10
    rcx = v12660;

    // 0x141482fe2: sub rcx, rax
    rcx = t303;

    // 0x141482fef: add rdx, rcx
    rdx = t304;

    // 0x141482ff2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7400;

    // 0x141482ffc: mov r8, rbx
    r8 = v12491;

    // 0x141483003: add rdx, rax
    rdx = v12722;

    // 0x141483006: mov rdi, rdx
    rdi = v12776;

    // 0x141483013: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8558;

    // 0x141483017: xor rdx, rax
    rdx = v12786;

    // 0x14148301e: mov rcx, rdx
    rcx = v12797;

    // 0x141483025: mov rsi, rdx
    rsi = v12797;

    // 0x141483057: mov rax, rdi
    rax = v12784;

    // 0x14148305a: neg rax
    rax = t305;

    // 0x14148305d: mov rcx, rax
    rcx = v12884;

    // 0x141483067: mov rax, rsi
    rax = v12837;

    // 0x14148306a: sub rax, rdi
    rax = t306;

    // 0x14148307e: add rsi, rax
    rsi = t307;

    // 0x14148309b: sub rcx, rsi
    rcx = v12892;

    // 0x1414830a5: mov rcx, r11
    rcx = v12628;

    // 0x1414830a8: mov r15, r11
    r15 = v12628;

    // 0x1414830b6: mov r9, r11
    r9 = v12628;

    // 0x141483103: mov rax, qword ptr [rbp - 0x20]
    rax = v11359;

    // 0x14148315e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13015;

    // 0x141483169: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v11461;

    // 0x141483184: mov rsi, qword ptr [rbp - 0x20]
    rsi = v13150;

    // 0x14148319c: mov rdx, rdi
    rdx = v13290;

    // 0x1414831ac: mov rsi, rdx
    rsi = v13388;

    // 0x1414831af: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v12628;

    // 0x1414831f7: mov r13, qword ptr [rbp - 0xa8]
    r13 = v12049;

    // 0x141483211: or r11, r14
    r11 = v13532;

    // 0x141483228: or r11, rax
    r11 = v13548;

    // 0x141483235: mov rsi, r11
    rsi = v13564;

    // 0x141483238: xor rsi, rax
    rsi = v13571;

    // 0x14148323f: mov rcx, rsi
    rcx = v13582;

    // 0x141483246: mov r14, rsi
    r14 = v13582;

    // 0x14148325a: mov r9, r11
    r9 = v13564;

    // 0x14148325d: xor r9, rdi
    r9 = v13611;

    // 0x141483264: mov rcx, r9
    rcx = v13622;

    // 0x14148326b: mov r15, r9
    r15 = v13622;

    // 0x14148329d: mov rdi, r11
    rdi = v13564;

    // 0x1414832a0: xor rdi, rsi
    rdi = v13689;

    // 0x1414832a7: mov rcx, rdi
    rcx = v13700;

    // 0x1414832ae: mov r9, rdi
    r9 = v13700;

    // 0x1414832dc: xor r11, rax
    r11 = v13763;

    // 0x1414832e3: mov rcx, r11
    rcx = v13772;

    // 0x1414832ea: mov rdi, r11
    rdi = v13772;

    // 0x141483317: mov rcx, r13
    rcx = v13500;

    // 0x141483321: mov r14, rcx
    r14 = v13862;

    // 0x141483324: mov rax, qword ptr [rbp - 0x28]
    rax = v8955;

    // 0x14148332a: mov r13, rbx
    r13 = v13397;

    // 0x141483354: mov r10, qword ptr [rbp - 0xa0]
    r10 = v9798;

    // 0x14148336a: mov rax, r10
    rax = v13931;

    // 0x14148337b: mov r9, rax
    r9 = v13979;

    // 0x141483399: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13269;

    // 0x1414833a5: or r8, rdi
    r8 = v14041;

    // 0x1414833b5: or r8, rcx
    r8 = v14065;

    // 0x1414833c2: mov rdi, r8
    rdi = v14079;

    // 0x1414833c5: xor rdi, rsi
    rdi = v14086;

    // 0x1414833cc: mov rcx, rdi
    rcx = v14097;

    // 0x1414833d3: mov r10, rdi
    r10 = v14097;

    // 0x1414833ea: mov r11, r8
    r11 = v14079;

    // 0x1414833ed: xor r11, r9
    r11 = v14133;

    // 0x1414833f4: mov rcx, r11
    rcx = v14144;

    // 0x1414833fb: mov rdi, r11
    rdi = v14144;

    // 0x14148341d: mov r9, r8
    r9 = v14079;

    // 0x141483420: xor r9, rsi
    r9 = v14195;

    // 0x141483427: mov rcx, r9
    rcx = v14206;

    // 0x14148342e: mov r11, r9
    r11 = v14206;

    // 0x141483469: xor r8, r9
    r8 = v14278;

    // 0x141483470: mov rcx, r8
    rcx = v14287;

    // 0x141483477: mov r10, r8
    r10 = v14287;

    // 0x14148349f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v10738;

    // 0x1414834bb: mov rcx, rdi
    rcx = v14364;

    // 0x141483515: mov rsi, rdx
    rsi = v14561;

    // 0x141483518: xor rsi, rax
    rsi = v14568;

    // 0x14148351f: mov rcx, rsi
    rcx = v14579;

    // 0x141483526: mov rdi, rsi
    rdi = v14579;

    // 0x141483541: mov rsi, rdx
    rsi = v14561;

    // 0x141483544: xor rsi, rax
    rsi = v14619;

    // 0x14148354b: mov rcx, rsi
    rcx = v14630;

    // 0x141483552: mov r8, rsi
    r8 = v14630;

    // 0x141483563: mov r9, r8
    r9 = v14666;

    // 0x141483570: add rax, qword ptr [rbp - 0x88]
    rax = t308;

    // 0x141483581: mov rsi, rdx
    rsi = v14561;

    // 0x141483584: xor rsi, r10
    rsi = v14682;

    // 0x14148358b: mov rcx, rsi
    rcx = v14693;

    // 0x141483592: mov r8, rsi
    r8 = v14693;

    // 0x1414835a9: add rax, r9
    rax = t309;

    // 0x1414835cf: mov r8, rdx
    r8 = v14561;

    // 0x1414835d2: xor r8, rsi
    r8 = v14785;

    // 0x1414835d9: mov rcx, r8
    rcx = v14796;

    // 0x1414835e0: mov r9, r8
    r9 = v14796;

    // 0x1414835f1: mov r15, qword ptr [rbp - 0x50]
    r15 = v6724;

    // 0x141483619: xor rdx, rsi
    rdx = v14871;

    // 0x141483620: mov rcx, rdx
    rcx = v14880;

    // 0x141483627: mov r9, rdx
    r9 = v14880;

    // 0x141483659: mov rdi, r13
    rdi = v13881;

    // 0x14148365c: xor rdi, rsi
    rdi = v14946;

    // 0x141483663: mov rcx, rdi
    rcx = v14957;

    // 0x14148366a: mov rdx, rdi
    rdx = v14957;

    // 0x14148368f: mov rdi, r13
    rdi = v13881;

    // 0x141483692: xor rdi, rsi
    rdi = v15022;

    // 0x141483699: mov rcx, rdi
    rcx = v15033;

    // 0x1414836a0: mov r8, rdi
    r8 = v15033;

    // 0x1414836d5: mov r8, r13
    r8 = v13881;

    // 0x1414836d8: xor r8, rsi
    r8 = v15103;

    // 0x1414836df: mov rcx, r8
    rcx = v15114;

    // 0x1414836e6: mov r9, r8
    r9 = v15114;

    // 0x141483717: mov r9, r13
    r9 = v13881;

    // 0x14148371a: xor r9, r8
    r9 = v15180;

    // 0x141483721: mov rcx, r9
    rcx = v15191;

    // 0x141483728: mov r10, r9
    r10 = v15191;

    // 0x141483760: mov r8, r13
    r8 = v13881;

    // 0x141483763: xor r8, rsi
    r8 = v15271;

    // 0x14148376a: mov rcx, r8
    rcx = v15282;

    // 0x141483771: mov r9, r8
    r9 = v15282;

    // 0x14148378f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6691;

    // 0x141483793: xor ecx, 0x28
    rcx = t310;

    // 0x141483796: add ecx, 0x7115b5d8
    rcx = t311;

    // 0x14148379c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v12837;

    // 0x1414837ad: mov rcx, r9
    rcx = v15329;

    // 0x1414837b0: mov r14, qword ptr [rbp - 0xd0]
    r14 = v12784;

    // 0x1414837b7: sub rcx, r14
    rcx = t312;

    // 0x1414837ba: add rcx, rdx
    rcx = t313;

    // 0x1414837bd: mov r12, qword ptr [rbp - 0xc8]
    r12 = v12970;

    // 0x1414837c4: sub rcx, r12
    rcx = v15395;

    // 0x1414837c7: sub rcx, rax
    rcx = v15405;

    // 0x1414837d4: add rdx, rcx
    rdx = t314;

    // 0x1414837e1: mov r13, qword ptr [rbp - 0x178]
    r13 = v6998;

    // 0x1414837e8: mov rdi, r13
    rdi = v15433;

    // 0x1414837eb: xor rdi, rsi
    rdi = v15431;

    // 0x1414837f2: mov rcx, rdi
    rcx = v15444;

    // 0x1414837f9: mov r8, rdi
    r8 = v15444;

    // 0x141483810: mov r10, r13
    r10 = v15433;

    // 0x141483813: xor r10, r9
    r10 = v15480;

    // 0x14148381a: mov rcx, r10
    rcx = v15491;

    // 0x141483821: mov rdi, r10
    rdi = v15491;

    // 0x141483843: mov r9, r13
    r9 = v15433;

    // 0x141483846: xor r9, rsi
    r9 = v15542;

    // 0x14148384d: mov rcx, r9
    rcx = v15553;

    // 0x141483854: mov r10, r9
    r10 = v15553;

    // 0x14148389e: mov rdi, r13
    rdi = v15433;

    // 0x1414838a1: xor rdi, rsi
    rdi = v15649;

    // 0x1414838a8: mov rcx, rdi
    rcx = v15660;

    // 0x1414838af: mov r9, rdi
    r9 = v15660;

    // 0x1414838d9: mov r10, rsi
    r10 = v15731;

    // 0x1414838e6: mov rdi, r13
    rdi = v15433;

    // 0x1414838e9: xor rdi, rsi
    rdi = v15735;

    // 0x1414838f0: mov rcx, rdi
    rcx = v15746;

    // 0x1414838f7: mov r9, rdi
    r9 = v15746;

    // 0x14148391c: mov rcx, r9
    rcx = v15806;

    // 0x14148391f: sub rcx, r14
    rcx = t315;

    // 0x141483922: sub rcx, r12
    rcx = v15826;

    // 0x141483925: sub rcx, rax
    rcx = v15834;

    // 0x141483928: sub rcx, rdx
    rcx = v15842;

    // 0x141483935: add r8, rcx
    r8 = t316;

    // 0x141483938: mov r13, qword ptr [rbp - 0xb8]
    r13 = v9369;

    // 0x14148393f: mov rcx, r13
    rcx = v15868;

    // 0x141483946: add rcx, qword ptr [rbp - 0x30]
    rcx = v7069;

    // 0x14148394a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v8413;

    // 0x141483955: or rsi, rcx
    rsi = v15879;

    // 0x141483965: mov rsi, qword ptr [rbp - 0x148]
    rsi = v8465;

    // 0x141483970: or rcx, rsi
    rcx = v15914;

    // 0x141483988: mov rcx, qword ptr [rbp - 0x118]
    rcx = v12907;

    // 0x14148398f: sub rcx, r10
    rcx = v15943;

    // 0x141483992: sub rcx, rdx
    rcx = v15945;

    // 0x141483995: sub rcx, r8
    rcx = v15953;

    // 0x141483998: mov r9, rcx
    r9 = v15961;

    // 0x1414839a5: mov rdi, rbx
    rdi = v15930;

    // 0x1414839a8: xor rdi, rsi
    rdi = v15971;

    // 0x1414839af: mov rcx, rdi
    rcx = v15982;

    // 0x1414839b6: mov r14, rdi
    r14 = v15982;

    // 0x1414839ca: add r11, r9
    r11 = t317;

    // 0x1414839de: mov rdi, rbx
    rdi = v15930;

    // 0x1414839e1: xor rdi, rsi
    rdi = v16032;

    // 0x1414839e8: mov rcx, rdi
    rcx = v16043;

    // 0x1414839ef: mov r9, rdi
    r9 = v16043;

    // 0x141483a1a: mov r9, rbx
    r9 = v15930;

    // 0x141483a1d: xor r9, rdi
    r9 = v16099;

    // 0x141483a24: mov rcx, r9
    rcx = v16110;

    // 0x141483a2b: mov r15, r9
    r15 = v16110;

    // 0x141483a4c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v12172;

    // 0x141483a5e: mov r12, qword ptr [rbp - 0x38]
    r12 = v12952;

    // 0x141483a7e: mov r9, rbx
    r9 = v15930;

    // 0x141483a81: xor r9, rsi
    r9 = v16210;

    // 0x141483a88: mov rcx, r9
    rcx = v16221;

    // 0x141483a8f: mov r15, r9
    r15 = v16221;

    // 0x141483aba: mov r9, rsi
    r9 = v16292;

    // 0x141483ac7: xor rbx, rsi
    rbx = v16296;

    // 0x141483ace: mov rcx, rbx
    rcx = v16305;

    // 0x141483ad5: mov r15, rbx
    r15 = v16305;

    // 0x141483af7: mov rcx, qword ptr [rbp - 0x120]
    rcx = v12884;

    // 0x141483afe: sub rcx, r10
    rcx = v16372;

    // 0x141483b01: add rcx, r15
    rcx = t318;

    // 0x141483b04: sub rcx, rdx
    rcx = v16382;

    // 0x141483b07: sub rcx, r8
    rcx = v16390;

    // 0x141483b0a: sub rcx, r11
    rcx = v16398;

    // 0x141483b17: add rbx, rcx
    rbx = t319;

    // 0x141483b23: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9223;

    // 0x141483b35: mov r14, rcx
    r14 = v16449;

    // 0x141483b42: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8955;

    // 0x141483b46: xor rdi, rsi
    rdi = v16458;

    // 0x141483b4d: mov rcx, rdi
    rcx = v16469;

    // 0x141483b54: mov r15, rdi
    r15 = v16469;

    // 0x141483b73: mov rcx, r15
    rcx = v16509;

    // 0x141483b76: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v12784;

    // 0x141483b7d: sub rcx, rsi
    rcx = t320;

    // 0x141483b80: add rcx, qword ptr [rbp - 0x98]
    rcx = t321;

    // 0x141483b87: sub rcx, qword ptr [rbp - 0xc8]
    rcx = v16539;

    // 0x141483b8e: sub rcx, rax
    rcx = v16547;

    // 0x141483b95: mov r15, r9
    r15 = v16336;

    // 0x141483b9c: sub rcx, rdx
    rcx = v16555;

    // 0x141483b9f: sub rcx, r8
    rcx = v16580;

    // 0x141483ba2: sub rcx, r11
    rcx = v16588;

    // 0x141483ba5: sub rcx, rbx
    rcx = v16596;

    // 0x141483bb2: add rax, rcx
    rax = t322;

    // 0x141483bb5: mov rcx, rsi
    rcx = v16529;

    // 0x141483bb8: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t323;

    // 0x141483bbf: add rcx, r10
    rcx = v16624;

    // 0x141483bc2: add rcx, rdx
    rcx = v16632;

    // 0x141483bc5: add rcx, r8
    rcx = v16640;

    // 0x141483bc8: add rcx, r11
    rcx = v16648;

    // 0x141483bcb: add rcx, rbx
    rcx = v16656;

    // 0x141483bce: mov rdx, rcx
    rdx = v16664;

    // 0x141483bdb: add rcx, rdx
    rcx = t324;

    // 0x141483be9: add rcx, rax
    rcx = v16676;

    // 0x141483bf3: mov rax, qword ptr [rbp - 0x1b8]
    rax = v11378;

    // 0x141483bfe: mov r9, qword ptr [rbp - 0x80]
    r9 = v11322;

    // 0x141483c02: or r9, rax
    r9 = v16720;

    // 0x141483c1a: or r9, rax
    r9 = v16738;

    // 0x141483c1d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12752;

    // 0x141483c21: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v6929;

    // 0x141483c4c: add rcx, rsi
    rcx = v16763;

    // 0x141483c4f: mov r10, rax
    r10 = v16779;

    // 0x141483c52: sub r10, rsi
    r10 = t325;

    // 0x141483c55: lea rdx, [r10 + r9]
    rdx = v16793;

    // 0x141483c59: mov rdi, r12
    rdi = v16177;

    // 0x141483c64: add r9, r10
    r9 = v16793;

    // 0x141483c67: sub r9, rdi
    r9 = v16813;

    // 0x141483c6f: mov rbx, r9
    rbx = v16829;

    // 0x141483c72: sub rdx, rdi
    rdx = v16801;

    // 0x141483c75: sub rdx, r9
    rdx = v16835;

    // 0x141483c78: mov rsi, r13
    rsi = v15868;

    // 0x141483c7f: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v7581;

    // 0x141483c8a: add rsi, r10
    rsi = v16793;

    // 0x141483c8d: add r9, r10
    r9 = v16793;

    // 0x141483c90: add rcx, rdi
    rcx = v16783;

    // 0x141483c93: sub rax, rdi
    rax = v16779;

    // 0x141483c96: sub rsi, rdi
    rsi = v16863;

    // 0x141483c99: sub r9, rdi
    r9 = v16871;

    // 0x141483ca1: sub rax, rdx
    rax = v16887;

    // 0x141483ca4: sub rax, rbx
    rax = v16915;

    // 0x141483ca7: sub rsi, rdx
    rsi = v16895;

    // 0x141483caa: sub rsi, rbx
    rsi = v16931;

    // 0x141483cad: sub r9, rdx
    r9 = v16903;

    // 0x141483cb0: sub r9, rbx
    r9 = v16947;

    // 0x141483cb3: add rbx, rcx
    rbx = v16879;

    // 0x141483cb6: add rbx, rdx
    rbx = v16963;

    // 0x141483cb9: mov r13, qword ptr [rbp - 0x68]
    r13 = v15777;

    // 0x141483cc1: sub rsi, rax
    rsi = v16939;

    // 0x141483cc4: sub r9, rax
    r9 = v16955;

    // 0x141483cc7: add rbx, rax
    rbx = v16971;

    // 0x141483ccf: sub r9, rsi
    r9 = v16993;

    // 0x141483cd2: add rbx, rsi
    rbx = v17001;

    // 0x141483cd5: or r14, r15
    r14 = v16567;

    // 0x141483ce0: add rbx, r9
    rbx = v17021;

    // 0x141483cf1: mov rdx, qword ptr [rbp - 0x208]
    rdx = v6946;

    // 0x141483cf8: mov rcx, rdx
    rcx = v17072;

    // 0x141483cfb: imul rcx, rsi
    rcx = t326;

    // 0x141483cff: mov rax, qword ptr [rbp - 0x1f0]
    rax = v7380;

    // 0x141483d10: or al, byte ptr [rbp - 4]
    rax = t327;

    // 0x141483d13: movzx r10d, al
    r10 = t328;

    // 0x141483d17: or r10, r12
    r10 = v17100;

    // 0x141483d1a: mov rbx, r10
    rbx = v17102;

    // 0x141483d1d: imul rbx, rdx
    rbx = t329;

    // 0x141483d21: mov r12, rdx
    r12 = v17072;

    // 0x141483d28: imul r8, rbx
    r8 = t330;

    // 0x141483d36: imul rbx, r11
    rbx = t331;

    // 0x141483d3a: add rbx, rcx
    rbx = t332;

    // 0x141483d5e: imul r9, r12
    r9 = t333;

    // 0x141483d62: add r9, r8
    r9 = t334;

    // 0x141483d74: mov rdi, rcx
    rdi = v17214;

    // 0x141483d84: or rdx, rdi
    rdx = v17224;

    // 0x141483d8e: sbb rcx, rcx
    rcx = v17255;

    // 0x141483da2: or rdx, rcx
    rdx = v17265;

    // 0x141483daf: mov r14, rdx
    r14 = v17281;

    // 0x141483db2: xor r14, rsi
    r14 = v17288;

    // 0x141483db9: mov rcx, r14
    rcx = v17299;

    // 0x141483dc0: mov rdi, r14
    rdi = v17299;

    // 0x141483dd7: xor rdx, r15
    rdx = v17335;

    // 0x141483dde: mov rcx, rdx
    rcx = v17344;

    // 0x141483de5: mov r14, rdx
    r14 = v17344;

    // 0x141483e22: add rax, r9
    rax = t335;

    // 0x141483e25: add rax, rcx
    rax = t336;

    // 0x141483e28: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12104;

    // 0x141483e2f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v12172;

    // 0x141483e3c: mov r15, rsi
    r15 = v17434;

    // 0x141483e3f: mov rdi, rcx
    rdi = v17428;

    // 0x141483e47: mov r15, qword ptr [rbp - 0x10]
    r15 = v14993;

    // 0x141483e4f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15618;

    // 0x141483e53: or rcx, r13
    rcx = v16979;

    // 0x141483e56: imul r11, r12
    r11 = t337;

    // 0x141483e5a: sub r8, rax
    r8 = v17119;

    // 0x141483e5d: add r11, r8
    r11 = t338;

    // 0x141483e84: and r12, rdx
    r12 = t339;

    // 0x141483e8b: or rsi, r12
    rsi = t340;

    // 0x141483e98: imul rsi, rdi
    rsi = t341;

    // 0x141483e9c: sub r9, rax
    r9 = v17179;

    // 0x141483e9f: sub r9, r11
    r9 = v17565;

    // 0x141483ea2: add r9, rsi
    r9 = t342;

    // 0x141483ea5: add rax, rbx
    rax = v17129;

    // 0x141483ea8: sub r8, r11
    r8 = v17474;

    // 0x141483eab: add rax, r11
    rax = v17589;

    // 0x141483eae: mov r11, qword ptr [rbp - 0x30]
    r11 = v16179;

    // 0x141483eb6: sub r8, r9
    r8 = v17597;

    // 0x141483eb9: add rax, r9
    rax = v17605;

    // 0x141483ec1: add rax, r8
    rax = v17627;

    // 0x141483ed5: mov r12, qword ptr [rbp - 0x40]
    r12 = v6691;

    // 0x141483ed9: xor rbx, r12
    rbx = t343;

    // 0x141483edc: mov rax, qword ptr [rbp - 0x210]
    rax = v6959;

    // 0x141483ee3: sub rax, rbx
    rax = t344;

    // 0x141483ef0: add r8, rax
    r8 = t345;

    // 0x141483f00: imul r10, r8
    r10 = t346;

    // 0x141483f12: lea r13, [rbx + r10]
    r13 = t347;

    // 0x141483f16: sub rsi, r13
    rsi = t348;

    // 0x141483f23: add r9, rsi
    r9 = t349;

    // 0x141483f2a: add r10, r9
    r10 = v17698;

    // 0x141483f2d: sub r8, r10
    r8 = t350;

    // 0x141483f3e: mov rax, qword ptr [rbp - 0xb8]
    rax = v9369;

    // 0x141483f45: mov r14, rax
    r14 = v17754;

    // 0x141483f48: xor r14, r15
    r14 = v17752;

    // 0x141483f4f: mov rcx, r14
    rcx = v17765;

    // 0x141483f56: mov rdi, r14
    rdi = v17765;

    // 0x141483f6d: xor rax, r14
    rax = v17801;

    // 0x141483f74: mov rcx, rax
    rcx = v17810;

    // 0x141483f7b: mov rsi, rax
    rsi = v17810;

    // 0x141483f82: shr rsi, cl
    rsi = v17825;

    // 0x141483fa0: neg r10
    r10 = t351;

    // 0x141483fa3: mov r14, r10
    r14 = v17870;

    // 0x141483fa6: sub r10, rbx
    r10 = t352;

    // 0x141483fa9: sub r14, r8
    r14 = v17878;

    // 0x141483fbe: add r15, r10
    r15 = t353;

    // 0x141483fc1: sub r15, r8
    r15 = v17906;

    // 0x141483fc4: sub r15, r14
    r15 = v17914;

    // 0x141483fd1: mov r11, qword ptr [rbp - 0x28]
    r11 = v8955;

    // 0x141483fd5: mov rdi, r11
    rdi = v17932;

    // 0x141483fd8: xor rdi, rbx
    rdi = v17930;

    // 0x141483fdf: mov rcx, rdi
    rcx = v17943;

    // 0x141483fe6: mov rax, rdi
    rax = v17943;

    // 0x141483ffa: add rsi, r15
    rsi = t354;

    // 0x14148400e: mov rbx, r11
    rbx = v17932;

    // 0x141484011: xor rbx, rdi
    rbx = v17993;

    // 0x141484018: mov rcx, rbx
    rcx = v18004;

    // 0x14148401f: mov r15, rbx
    r15 = v18004;

    // 0x14148404e: add rax, r10
    rax = t355;

    // 0x141484056: sub rax, r8
    rax = v18066;

    // 0x141484059: sub rax, r14
    rax = v18078;

    // 0x14148405c: sub rax, rsi
    rax = v18086;

    // 0x141484069: add rcx, rax
    rcx = t356;

    // 0x14148406c: add r9, r13
    r9 = v17708;

    // 0x14148406f: add r9, r8
    r9 = v18112;

    // 0x141484072: add r9, r14
    r9 = v18120;

    // 0x141484075: add r9, rsi
    r9 = v18128;

    // 0x141484082: add rax, r9
    rax = t357;

    // 0x14148408d: add rax, rcx
    rax = v18146;

    // 0x141484097: mov al, byte ptr [rbp - 2]
    rax = t358;

    // 0x14148409a: or al, byte ptr [rbp - 1]
    rax = t358;

    // 0x14148409d: or al, byte ptr [rbp - 3]
    rax = t358;

    // 0x1414840a0: mov ecx, eax
    rcx = t359;

    // 0x1414840ac: xor rax, r12
    rax = t360;

    // 0x1414840af: shl rax, 8
    rax = t361;

    // 0x1414840b6: or rsi, rax
    rsi = t362;

    // 0x1414840c3: imul rsi, rcx
    rsi = t363;

    // 0x1414840d5: add rax, rsi
    rax = t364;

    // 0x1414840db: mov r10, qword ptr [rbp - 0x58]
    r10 = v17137;

    // 0x1414840df: or r10, rdx
    r10 = v18248;

    // 0x1414840e2: mov rdi, qword ptr [rbp - 0x178]
    rdi = v6998;

    // 0x1414840e9: sub rax, rdi
    rax = v18233;

    // 0x1414840ec: mov r12, qword ptr [rbp - 0x70]
    r12 = v12752;

    // 0x1414840f4: add rdi, rax
    rdi = v18269;

    // 0x1414840f7: mov rdx, r11
    rdx = v17932;

    // 0x1414840fa: sub rdx, rdi
    rdx = v18281;

    // 0x1414840fd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12952;

    // 0x141484105: imul r10, rcx
    r10 = v18221;

    // 0x141484109: sub r10, rdi
    r10 = v18297;

    // 0x14148410c: mov r8, rdi
    r8 = v18273;

    // 0x14148410f: sub r10, rsi
    r10 = v18301;

    // 0x141484117: sub rdx, rsi
    rdx = v18283;

    // 0x14148411a: sub rdx, r10
    rdx = v18323;

    // 0x141484121: sub r11, r8
    r11 = v18339;

    // 0x141484128: add rax, rsi
    rax = v18293;

    // 0x14148412b: sub r11, rsi
    r11 = v18343;

    // 0x141484133: add rax, r10
    rax = v18319;

    // 0x141484136: sub r11, rdx
    r11 = v18361;

    // 0x141484139: sub r11, r10
    r11 = v18381;

    // 0x14148413c: add r10, rcx
    r10 = v18351;

    // 0x14148413f: add rax, rdx
    rax = v18369;

    // 0x141484142: add r10, rdx
    r10 = v18369;

    // 0x14148414d: sub r11, rax
    r11 = v18389;

    // 0x141484150: add r10, rax
    r10 = v18429;

    // 0x141484153: mov rax, qword ptr [rbp - 0x30]
    rax = v16179;

    // 0x141484157: or rax, qword ptr [rbp - 0x60]
    rax = v17029;

    // 0x141484163: add r10, r11
    r10 = v18469;

    // 0x141484174: mov rsi, qword ptr [rbp - 0x218]
    rsi = v7558;

    // 0x14148417b: mov rcx, rsi
    rcx = v18494;

    // 0x14148418b: mov rax, rcx
    rax = v18498;

    // 0x141484198: mov rbx, r8
    rbx = v18514;

    // 0x14148419f: mov r11, r8
    r11 = v18514;

    // 0x1414841ae: mov r13, rsi
    r13 = v18536;

    // 0x1414841b1: mov r9, r10
    r9 = v18543;

    // 0x1414841b8: mov rsi, r10
    rsi = v18543;

    // 0x1414841bf: add rsi, rax
    rsi = v18509;

    // 0x1414841cb: mov r14, r9
    r14 = v18575;

    // 0x1414841d1: add r11, rsi
    r11 = v18567;

    // 0x1414841e2: add r10, rbx
    r10 = v18617;

    // 0x1414841e9: add r8, r10
    r8 = v18621;

    // 0x1414841f2: mov rax, r14
    rax = v18587;

    // 0x1414841f5: sbb rax, rdx
    rax = v18659;

    // 0x1414841fe: mov rdx, r9
    rdx = v18644;

    // 0x141484201: sbb rdx, r14
    rdx = v18679;

    // 0x14148420e: or rbx, r9
    rbx = v18644;

    // 0x141484230: mov r10, qword ptr [rbp - 0x220]
    r10 = v7011;

    // 0x141484237: sub rbx, r10
    rbx = t365;

    // 0x14148423e: add r10, rbx
    r10 = v18728;

    // 0x141484241: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6691;

    // 0x141484245: xor dl, 0xc1
    rdx = t366;

    // 0x141484248: add dl, 0x43
    rdx = t367;

    // 0x14148426c: mov rax, rdi
    rax = v18798;

    // 0x141484272: mov r9, rax
    r9 = v18807;

    // 0x141484275: mov r14, rdx
    r14 = v18808;

    // 0x14148427c: mov r15, r13
    r15 = v18547;

    // 0x14148427f: mov rsi, rdi
    rsi = v18816;

    // 0x141484286: mov r8, rdi
    r8 = v18816;

    // 0x14148428d: add r8, rax
    r8 = v18807;

    // 0x141484297: mov rax, r12
    rax = v18790;

    // 0x1414842a0: mov r11, rax
    r11 = v18872;

    // 0x1414842a6: mov rcx, rsi
    rcx = v18848;

    // 0x1414842b2: mov r13, rdx
    r13 = v18882;

    // 0x1414842c3: add rax, r8
    rax = v18840;

    // 0x1414842d7: mov rsi, rcx
    rsi = v18890;

    // 0x1414842da: sbb rsi, r14
    rsi = v18962;

    // 0x1414842e1: add rdi, r11
    rdi = v18943;

    // 0x1414842e4: add rdi, rdx
    rdi = v18906;

    // 0x1414842ea: mov rax, r13
    rax = v18936;

    // 0x1414842ed: sbb rax, rcx
    rax = v18998;

    // 0x1414842f7: mov r12, rdi
    r12 = v19010;

    // 0x1414842fe: or r12, r13
    r12 = v18936;

    // 0x141484301: mov r9, r12
    r9 = v19027;

    // 0x141484304: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18759;

    // 0x141484315: mov rax, qword ptr [rbp - 0xe0]
    rax = v12628;

    // 0x14148431c: mov rdx, rax
    rdx = v19047;

    // 0x14148431f: xor rdx, rsi
    rdx = v19045;

    // 0x141484326: mov rcx, rdx
    rcx = v19058;

    // 0x14148432d: mov r8, rdx
    r8 = v19058;

    // 0x141484344: xor rax, rdx
    rax = v19094;

    // 0x14148434b: mov rcx, rax
    rcx = v19103;

    // 0x141484352: mov r15, rax
    r15 = v19103;

    // 0x14148436a: sub r9, r10
    r9 = t368;

    // 0x14148436d: mov r14, qword ptr [rbp - 0x38]
    r14 = v12952;

    // 0x141484375: add r10, r9
    r10 = v18742;

    // 0x141484378: add r9, rbx
    r9 = v18738;

    // 0x141484389: sub rax, r10
    rax = t369;

    // 0x14148438c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14993;

    // 0x1414843a0: mov rcx, r12
    rcx = v19221;

    // 0x1414843a3: sub rcx, r10
    rcx = t369;

    // 0x1414843a6: sub rcx, rsi
    rcx = v19230;

    // 0x1414843a9: mov r11, qword ptr [rbp - 0x20]
    r11 = v15618;

    // 0x1414843b1: add r9, rsi
    r9 = v19200;

    // 0x1414843b4: add rsi, rcx
    rsi = v19248;

    // 0x1414843b7: add r9, rcx
    r9 = v19248;

    // 0x1414843ba: add r10, rsi
    r10 = v19168;

    // 0x1414843bd: sub rax, rsi
    rax = v19190;

    // 0x1414843c3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v15777;

    // 0x1414843cb: add r10, r9
    r10 = v19276;

    // 0x1414843ce: sub rax, r9
    rax = v19284;

    // 0x1414843d6: add rax, r10
    rax = v19306;

    // 0x1414843dd: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7575;

    // 0x1414843f7: mov rax, qword ptr [rbp - 0x180]
    rax = v9836;

    // 0x141484414: mov rax, qword ptr [rbp - 0x188]
    rax = v9768;

    // 0x141484434: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v10800;

    // 0x14148443f: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v10755;

    // 0x141484468: mov r8, rdx
    r8 = v19482;

    // 0x14148446f: mov rax, qword ptr [rbp - 0x230]
    rax = v7024;

    // 0x141484476: sub rsi, rax
    rsi = t370;

    // 0x141484479: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12752;

    // 0x141484481: add rax, rsi
    rax = v19501;

    // 0x141484484: sub r8, rax
    r8 = t371;

    // 0x141484487: mov r9, r8
    r9 = v19525;

    // 0x14148448e: sub rdx, rax
    rdx = t372;

    // 0x141484491: add rax, r9
    rax = v19517;

    // 0x141484494: sub rdx, r9
    rdx = v19539;

    // 0x141484497: mov r14, qword ptr [rbp - 0x10]
    r14 = v14993;

    // 0x14148449f: add r9, r14
    r9 = v19565;

    // 0x1414844a2: sub r8, r9
    r8 = v19525;

    // 0x1414844a5: add r9, rsi
    r9 = v19513;

    // 0x1414844ac: sub rdx, r14
    rdx = v19555;

    // 0x1414844af: sub rdx, r8
    rdx = v19597;

    // 0x1414844b2: add r14, rax
    r14 = v19547;

    // 0x1414844b5: add r9, r8
    r9 = v19593;

    // 0x1414844b8: add r14, r8
    r14 = v19613;

    // 0x1414844c2: sub rdx, r9
    rdx = v19605;

    // 0x1414844c5: add r14, r9
    r14 = v19629;

    // 0x1414844cd: add r14, rdx
    r14 = v19657;

    // 0x1414844de: mov r11, qword ptr [rbp - 0x158]
    r11 = v7037;

    // 0x1414844e5: imul r8, r11
    r8 = t373;

    // 0x1414844e9: mov rbx, qword ptr [rbp - 0x100]
    rbx = v12631;

    // 0x1414844f0: or rbx, qword ptr [rbp - 0x48]
    rbx = t374;

    // 0x1414844f4: or rbx, rcx
    rbx = v19689;

    // 0x1414844f7: imul rbx, r11
    rbx = t375;

    // 0x141484505: mov r9, rbx
    r9 = v19703;

    // 0x141484508: imul r9, rcx
    r9 = t376;

    // 0x14148450c: add r9, r8
    r9 = t377;

    // 0x14148450f: imul rbx, rsi
    rbx = t378;

    // 0x14148452f: imul r13, r11
    r13 = t379;

    // 0x141484533: add r13, rbx
    r13 = t380;

    // 0x141484546: mov rsi, rdi
    rsi = v19010;

    // 0x14148458b: add r10, r13
    r10 = t381;

    // 0x14148458e: add r10, rax
    r10 = t382;

    // 0x141484591: imul r11, rcx
    r11 = t383;

    // 0x141484595: add r11, rbx
    r11 = t384;

    // 0x1414845b7: add r9, r10
    r9 = v19715;

    // 0x1414845ba: sub r11, r10
    r11 = v19912;

    // 0x1414845c9: add r9, r11
    r9 = v19943;

    // 0x1414845d8: mov r15, rbx
    r15 = v19931;

    // 0x1414845df: mov rdi, r12
    rdi = v19221;

    // 0x14148460f: mov rdx, qword ptr [rbp - 0x190]
    rdx = v6652;

    // 0x141484616: mov rax, qword ptr [rbp - 0xa0]
    rax = v16699;

    // 0x141484620: mov rax, qword ptr [rbp - 0x80]
    rax = v17051;

    // 0x141484628: mov rax, qword ptr [rbp - 0xb0]
    rax = v17639;

    // 0x141484633: mov rax, qword ptr [rbp - 0xb8]
    rax = v18158;

    // 0x14148463e: mov rax, qword ptr [rbp - 0x58]
    rax = v18473;

    // 0x141484649: mov rax, qword ptr [rbp - 0x40]
    rax = v19326;

    // 0x141484654: seta al
    rax = t385;

    // 0x14148467e: add r8, r13
    r8 = t386;

    // 0x141484689: add r8, rax
    r8 = t387;

    // 0x14148468c: sub r8, r10
    r8 = v20261;

    // 0x14148468f: sub r8, r11
    r8 = v20269;

    // 0x141484692: mov rax, qword ptr [rbp - 0x158]
    rax = v19951;

    // 0x141484699: sub rax, r11
    rax = v20285;

    // 0x14148469c: mov r12, qword ptr [rbp - 0x20]
    r12 = v15618;

    // 0x1414846a4: add r9, r8
    r9 = v19974;

    // 0x1414846a7: sub rax, r8
    rax = v20287;

    // 0x1414846aa: mov rdi, qword ptr [rbp - 0x68]
    rdi = v15777;

    // 0x1414846ae: mov rcx, qword ptr [rbp - 0x60]
    rcx = v17029;

    // 0x1414846b2: or rcx, rdi
    rcx = v20317;

    // 0x1414846b5: mov r8, qword ptr [rbp - 0x30]
    r8 = v16179;

    // 0x1414846b9: or rcx, r8
    rcx = v20328;

    // 0x1414846c0: add rax, r9
    rax = v20301;

    // 0x1414846c3: mov r9, rdx
    r9 = v20111;

    // 0x1414846cd: mov rax, qword ptr [rbp - 0x128]
    rax = v13427;

    // 0x1414846d8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v13401;

    // 0x1414846f0: or rcx, rax
    rcx = v20380;

    // 0x1414846f3: mov rdx, rcx
    rdx = v20396;

    // 0x1414846f9: or al, byte ptr [rbp - 4]
    rax = t388;

    // 0x1414846fc: mov rcx, qword ptr [rbp - 0x228]
    rcx = v8845;

    // 0x141484703: or rcx, rdi
    rcx = v20414;

    // 0x141484706: movzx eax, al
    rax = t389;

    // 0x141484709: or rcx, rax
    rcx = t390;

    // 0x14148470c: mov rax, qword ptr [rbp - 0x238]
    rax = v7050;

    // 0x141484713: sub rax, rdx
    rax = t391;

    // 0x141484716: or rcx, qword ptr [rbp - 0xc0]
    rcx = v20427;

    // 0x14148471d: or rcx, qword ptr [rbp - 0x50]
    rcx = v20444;

    // 0x141484721: or rcx, r12
    rcx = v20451;

    // 0x141484724: or rcx, r8
    rcx = v20458;

    // 0x141484727: mov rbx, qword ptr [rbp - 0x10]
    rbx = v14993;

    // 0x14148472b: or rcx, rbx
    rcx = v20465;

    // 0x14148472e: imul rcx, rax
    rcx = t392;

    // 0x141484732: add rcx, rdx
    rcx = t393;

    // 0x141484746: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v6800;

    // 0x14148474d: add r15, rsi
    r15 = t394;

    // 0x141484750: imul r15, qword ptr [rbp - 0x48]
    r15 = t395;

    // 0x14148475f: add rcx, rsi
    rcx = t396;

    // 0x141484762: sub rsi, r15
    rsi = t397;

    // 0x14148476f: add rdx, rsi
    rdx = t398;

    // 0x141484772: add rdx, qword ptr [rbp - 0x150]
    rdx = t399;

    // 0x14148477e: mov rax, qword ptr [rbp - 0x198]
    rax = v6985;

    // 0x141484785: lea r11, [rsi + rax]
    r11 = t400;

    // 0x141484789: mov rdi, r11
    rdi = v20562;

    // 0x14148478c: sub rdi, rdx
    rdi = v20564;

    // 0x141484799: add r8, rdi
    r8 = t401;

    // 0x14148479c: mov r14, qword ptr [rbp - 0xf8]
    r14 = v12837;

    // 0x1414847a3: add r8, r14
    r8 = t402;

    // 0x1414847ab: mov r10, rsi
    r10 = v20530;

    // 0x1414847ae: sub r10, rdx
    r10 = v20598;

    // 0x1414847b1: mov r9, r10
    r9 = v20600;

    // 0x1414847b4: sub r9, r8
    r9 = v20608;

    // 0x1414847c1: add rdi, r9
    rdi = t403;

    // 0x1414847c4: add rdi, qword ptr [rbp - 0xd8]
    rdi = t404;

    // 0x1414847d3: sub r11, rbx
    r11 = v20562;

    // 0x1414847d6: add r11, qword ptr [rbp - 0x90]
    r11 = t405;

    // 0x1414847dd: sub r11, rdx
    r11 = v20650;

    // 0x1414847ea: mov r13, qword ptr [rbp - 0x98]
    r13 = v15368;

    // 0x1414847f4: add r9, r11
    r9 = t406;

    // 0x1414847fb: mov rax, qword ptr [rbp - 0x88]
    rax = v15806;

    // 0x141484802: sub rax, rbx
    rax = v20690;

    // 0x141484805: add rax, rsi
    rax = t407;

    // 0x141484808: sub rax, rdx
    rax = v20700;

    // 0x14148480b: sub rax, r9
    rax = v20708;

    // 0x141484818: add r11, rax
    r11 = t408;

    // 0x14148481b: sub r10, rbx
    r10 = v20600;

    // 0x14148481e: mov r12, qword ptr [rbp - 0x68]
    r12 = v15777;

    // 0x141484826: mov rbx, r14
    rbx = v20584;

    // 0x141484829: add rbx, r10
    rbx = t409;

    // 0x14148482c: sub rbx, r9
    rbx = v20750;

    // 0x14148482f: sub rbx, r11
    rbx = v20758;

    // 0x141484832: mov r14, rbx
    r14 = v20766;

    // 0x14148483f: add rbx, r14
    rbx = t410;

    // 0x141484847: add r10, qword ptr [rbp - 0x148]
    r10 = t411;

    // 0x14148484e: sub r10, r9
    r10 = v20790;

    // 0x141484851: sub r10, r11
    r10 = v20798;

    // 0x141484854: sub r10, rbx
    r10 = v20806;

    // 0x141484861: add r14, r10
    r14 = t412;

    // 0x141484869: add rsi, qword ptr [rbp - 0x140]
    rsi = t413;

    // 0x141484870: sub rsi, rdx
    rsi = v20836;

    // 0x141484873: add rsi, r13
    rsi = t414;

    // 0x141484876: sub rsi, r8
    rsi = v20852;

    // 0x141484879: sub rsi, r9
    rsi = v20860;

    // 0x14148487c: sub rsi, rdi
    rsi = v20868;

    // 0x14148487f: sub rsi, r11
    rsi = v20876;

    // 0x141484882: sub rsi, rbx
    rsi = v20884;

    // 0x141484885: sub rsi, r14
    rsi = v20892;

    // 0x141484892: add r10, rsi
    r10 = t415;

    // 0x14148489d: add rdx, r15
    rdx = v20516;

    // 0x1414848a0: add rdx, r8
    rdx = v20922;

    // 0x1414848a3: add rdx, rdi
    rdx = v20930;

    // 0x1414848a6: add rdx, r9
    rdx = v20938;

    // 0x1414848a9: add rdx, r11
    rdx = v20946;

    // 0x1414848ac: add rdx, rbx
    rdx = v20954;

    // 0x1414848af: add rdx, r14
    rdx = v20962;

    // 0x1414848bc: add rax, rdx
    rax = t416;

    // 0x1414848bf: add rax, r10
    rax = v20980;

    // 0x1414848c2: mov rbx, qword ptr [rbp - 0x190]
    rbx = v6652;

    // 0x1414848e1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v12631;

    // 0x1414848e8: imul rax, rdx
    rax = t417;

    // 0x1414848f6: imul rcx, rdx
    rcx = t418;

    // 0x141484904: add rdx, rcx
    rdx = t419;

    // 0x141484907: imul rdx, qword ptr [rbp - 0x48]
    rdx = t420;

    // 0x14148490c: sub rcx, rdx
    rcx = t421;

    // 0x141484919: lea rdi, [rcx + r9]
    rdi = t422;

    // 0x141484922: sub rcx, rdi
    rcx = v21048;

    // 0x14148492f: lea r8, [rcx + rsi]
    r8 = t423;

    // 0x141484938: sub rcx, r8
    rcx = v21064;

    // 0x14148493b: lea r10, [rcx + r9]
    r10 = t424;

    // 0x141484944: sub rcx, r10
    rcx = v21080;

    // 0x141484947: add rsi, rcx
    rsi = t425;

    // 0x14148494f: sub rcx, rsi
    rcx = v21094;

    // 0x14148495c: add r11, rcx
    r11 = t426;

    // 0x141484963: sub rcx, r11
    rcx = v21114;

    // 0x141484966: add rcx, r9
    rcx = t427;

    // 0x14148496e: add rax, qword ptr [rbp - 0x198]
    rax = t428;

    // 0x141484975: add rax, rdx
    rax = t429;

    // 0x141484978: add rax, rdi
    rax = v21164;

    // 0x14148497b: add rax, r8
    rax = v21172;

    // 0x14148497e: add rax, r10
    rax = v21180;

    // 0x141484981: add rax, rsi
    rax = v21188;

    // 0x141484984: add rax, r11
    rax = v21196;

    // 0x141484987: add rax, rcx
    rax = v21204;

    // 0x141484994: add rcx, rax
    rcx = t430;

    // 0x141484997: add rcx, qword ptr [rbp - 0xa0]
    rcx = t431;

    // 0x14148499e: mov r12, rbx
    r12 = v20996;

    // 0x1414849a8: pop rbp
    rbp = v6662;

    // 0x14255afcb: mov rbp, rsp
    rbp = v21253;

    // 0x14255afce: sub rsp, 0x118
    rsp = 0x7fff001fed18;

    // 0x14255afd5: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14255afdd: mov r11, qword ptr [r12 + 0x198]
    r11 = v20988;

    // 0x14255afea: mov edi, esi
    rdi = t432;

    // 0x14255afec: and edi, ebx
    rdi = t433;

    // 0x14255aff3: lea ecx, [rsi + rdx]
    rcx = t434;

    // 0x14255aff6: and ecx, ebx
    rcx = t435;

    // 0x14255aff8: mov rax, rsi
    rax = v21275;

    // 0x14255affb: mov r10, rsi
    r10 = v21275;

    // 0x14255affe: shr rax, 0x1e
    rax = t436;

    // 0x14255b002: mov r15d, eax
    r15 = t437;

    // 0x14255b005: and r15d, ebx
    r15 = t438;

    // 0x14255b00d: setb r9b
    r9 = t439;

    // 0x14255b011: lea edx, [r9 + rax]
    rdx = t440;

    // 0x14255b015: mov r8, rdx
    r8 = v21345;

    // 0x14255b018: shl r8, 0x1e
    r8 = t441;

    // 0x14255b01c: or rcx, r8
    rcx = t442;

    // 0x14255b01f: mov r8, rsi
    r8 = v21275;

    // 0x14255b022: shr r8, 0x3c
    r8 = t443;

    // 0x14255b02c: sete dl
    rdx = t444;

    // 0x14255b02f: and r9b, dl
    r9 = t445;

    // 0x14255b032: add r9b, r8b
    r9 = t446;

    // 0x14255b035: movzx edx, r9b
    rdx = t447;

    // 0x14255b039: shl rdx, 0x3c
    rdx = t448;

    // 0x14255b047: and rcx, rsi
    rcx = t449;

    // 0x14255b04a: or rcx, rdx
    rcx = t450;

    // 0x14255b061: seta r9b
    r9 = t451;

    // 0x14255b065: mov r14, r9
    r14 = v21451;

    // 0x14255b076: mov rsi, r10
    rsi = v21307;

    // 0x14255b079: mov r9, r10
    r9 = v21307;

    // 0x14255b07c: and r9, rdx
    r9 = t452;

    // 0x14255b07f: add r10, 0x101
    r10 = t453;

    // 0x14255b086: and r10, rdx
    r10 = t454;

    // 0x14255b089: mov rdx, rsi
    rdx = v21468;

    // 0x14255b093: shr rdx, 0x25
    rdx = t455;

    // 0x14255b09a: adc edx, 0
    rdx = t456;

    // 0x14255b09d: shl rdx, 0x25
    rdx = t457;

    // 0x14255b0a1: or rdx, r10
    rdx = t458;

    // 0x14255b0a4: mov r9, qword ptr [r12]
    r9 = v20113;

    // 0x14255b0af: sub rdx, rcx
    rdx = t459;

    // 0x14255b0b2: imul rdx, r14
    rdx = t460;

    // 0x14255b0b6: mov r9, qword ptr [r12 + 8]
    r9 = v20126;

    // 0x14255b0c2: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14255b0ce: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14255b0dd: mov r9, qword ptr [r12 + 0xf0]
    r9 = v20165;

    // 0x14255b0ec: mov r9, qword ptr [r12 + 0x100]
    r9 = v20178;

    // 0x14255b0fb: mov r9, qword ptr [r12 + 0x158]
    r9 = v20341;

    // 0x14255b10a: mov r9, qword ptr [r12 + 0x170]
    r9 = v20485;

    // 0x14255b128: xor rcx, r11
    rcx = t461;

    // 0x14255b132: sub rcx, r9
    rcx = t462;

    // 0x14255b13f: add r10, rcx
    r10 = t463;

    // 0x14255b14c: mov r11, r14
    r11 = v21661;

    // 0x14255b14f: xor r11, r9
    r11 = v21692;

    // 0x14255b156: mov rcx, r11
    rcx = v21703;

    // 0x14255b15d: mov rdx, r11
    rdx = v21703;

    // 0x14255b174: mov rbx, r14
    rbx = v21661;

    // 0x14255b177: xor rbx, r11
    rbx = v21739;

    // 0x14255b17e: mov rcx, rbx
    rcx = v21750;

    // 0x14255b185: mov r13, rbx
    r13 = v21750;

    // 0x14255b1c0: mov r11, r14
    r11 = v21661;

    // 0x14255b1c7: xor r11, rdx
    r11 = v21830;

    // 0x14255b1ce: mov rcx, r11
    rcx = v21852;

    // 0x14255b1d5: mov rbx, r11
    rbx = v21852;

    // 0x14255b215: xor r14, r9
    r14 = v21955;

    // 0x14255b21c: mov rcx, r14
    rcx = v21964;

    // 0x14255b223: mov rbx, r14
    rbx = v21964;

    // 0x14255b24b: mov rbx, r9
    rbx = v22028;

    // 0x14255b263: mov r9, rcx
    r9 = v22047;

    // 0x14255b278: mov rdx, rcx
    rdx = v22075;

    // 0x14255b27b: sub rdx, r10
    rdx = v22083;

    // 0x14255b27e: add r10, r11
    r10 = v22073;

    // 0x14255b281: mov r14, qword ptr [rbp - 0x18]
    r14 = v21451;

    // 0x14255b285: imul rdx, r14
    rdx = t464;

    // 0x14255b289: add esi, 0xf0
    rsi = t465;

    // 0x14255b295: and esi, r13d
    rsi = t466;

    // 0x14255b29a: adc eax, 0
    rax = t467;

    // 0x14255b29d: mov edi, eax
    rdi = t467;

    // 0x14255b29f: shl rax, 0x1e
    rax = t468;

    // 0x14255b2a3: or rsi, rax
    rsi = t469;

    // 0x14255b2a6: and edi, r13d
    rdi = t470;

    // 0x14255b2ac: mov rax, qword ptr [rdx + r10]
    rax = v15777;

    // 0x14255b2b4: adc r8b, 0
    r8 = t471;

    // 0x14255b2b8: movzx eax, r8b
    rax = t472;

    // 0x14255b2bc: shl rax, 0x3c
    rax = t473;

    // 0x14255b2ca: and rsi, r10
    rsi = t474;

    // 0x14255b2cd: or rsi, rax
    rsi = t475;

    // 0x14255b2d7: mov rax, rsi
    rax = v22216;

    // 0x14255b2da: mov r15, r11
    r15 = v22073;

    // 0x14255b2dd: sub rax, r11
    rax = t476;

    // 0x14255b2e4: sub rcx, rax
    rcx = v22075;

    // 0x14255b2e7: add rax, r11
    rax = v22073;

    // 0x14255b2ea: imul rcx, r14
    rcx = t477;

    // 0x14255b2ee: mov r13, r14
    r13 = v22101;

    // 0x14255b2f1: mov rdx, qword ptr [rcx + rax]
    rdx = v15777;

    // 0x14255b30d: mov r9, rdx
    r9 = v22272;

    // 0x14255b329: mov r11, rdx
    r11 = v22272;

    // 0x14255b32c: mov rdx, rdi
    rdx = v22343;

    // 0x14255b35f: mov rcx, r11
    rcx = v22345;

    // 0x14255b37d: mov r10, rsi
    r10 = v22493;

    // 0x14255b38a: mov rsi, r11
    rsi = v22345;

    // 0x14255b38d: xor rsi, rdx
    rsi = v22502;

    // 0x14255b394: mov rcx, rsi
    rcx = v22513;

    // 0x14255b39b: mov r14, rsi
    r14 = v22513;

    // 0x14255b3af: mov r8, r11
    r8 = v22345;

    // 0x14255b3b2: xor r8, rdi
    r8 = v22542;

    // 0x14255b3b9: mov rcx, r8
    rcx = v22553;

    // 0x14255b3c0: mov r9, r8
    r9 = v22553;

    // 0x14255b3f2: mov r9, r11
    r9 = v22345;

    // 0x14255b3f5: mov rdi, r11
    rdi = v22345;

    // 0x14255b3f8: xor rdi, rdx
    rdi = v22620;

    // 0x14255b3ff: mov rcx, rdi
    rcx = v22633;

    // 0x14255b406: mov r8, rdi
    r8 = v22633;

    // 0x14255b42e: mov rdx, r15
    rdx = v22236;

    // 0x14255b434: mov rdi, qword ptr [rbp - 0x88]
    rdi = v21817;

    // 0x14255b43b: or rdi, rbx
    rdi = v22710;

    // 0x14255b442: mov r11, rdi
    r11 = v22719;

    // 0x14255b45f: mov r8, r9
    r8 = v22622;

    // 0x14255b462: mov rbx, r9
    rbx = v22622;

    // 0x14255b469: xor r8, rsi
    r8 = v22755;

    // 0x14255b470: mov rcx, r8
    rcx = v22779;

    // 0x14255b477: mov r9, r8
    r9 = v22779;

    // 0x14255b4a9: or r12, r11
    r12 = v22726;

    // 0x14255b4b0: imul rdx, r12
    rdx = v22702;

    // 0x14255b4c8: imul rcx, r13
    rcx = t478;

    // 0x14255b4cc: mov r13, qword ptr [rcx + rdx]
    r13 = v15777;

    // 0x14255b4e2: mov rax, qword ptr [rbp - 0x10]
    rax = v22307;

    // 0x14255b4fb: mov rax, qword ptr [rbp - 0x28]
    rax = v22443;

    // 0x14255b518: mov r11, r15
    r11 = v22236;

    // 0x14255b51e: mov r15, qword ptr [rbp - 0x78]
    r15 = v22175;

    // 0x14255b522: mov r14, r15
    r14 = v23030;

    // 0x14255b529: mov r9, r13
    r9 = v22921;

    // 0x14255b530: mov rsi, r15
    rsi = v23030;

    // 0x14255b540: mov r10, r13
    r10 = v22921;

    // 0x14255b59d: sete bl
    rbx = 0x1;

    // 0x14255b5d3: mov r12, qword ptr [rbp - 0x20]
    r12 = v22858;

    // 0x14255b5d7: or r12, rax
    r12 = v23344;

    // 0x14255b5da: imul r11, r12
    r11 = v23022;

    // 0x14255b5de: lea r10, [rbp - 0x68]
    r10 = 0x7fff001fedc8;

    // 0x14255b5e2: mov rax, r10
    rax = v23357;

    // 0x14255b5ef: mov r15, qword ptr [rbp - 0x18]
    r15 = v21451;

    // 0x14255b5f3: imul rax, r15
    rax = t479;

    // 0x14255b5f7: mov rcx, qword ptr [rax + rcx]
    rcx = v15777;

    // 0x14255b605: mov rdi, qword ptr [rbp - 8]
    rdi = v21277;

    // 0x14255b609: xor rdx, rdi
    rdx = t480;

    // 0x14255b60c: lea r13, [rbp - 0x98]
    r13 = 0x7fff001fed98;

    // 0x14255b613: mov r14, r13
    r14 = v23398;

    // 0x14255b616: mov r9, qword ptr [rbp - 0x60]
    r9 = v21583;

    // 0x14255b61a: sub r14, r9
    r14 = 0xfffffffffffffd98;

    // 0x14255b627: sub rsi, rdx
    rsi = t481;

    // 0x14255b62a: lea r8, [rsi + r14]
    r8 = t482;

    // 0x14255b62e: imul r8, r12
    r8 = v23422;

    // 0x14255b632: mov rax, r10
    rax = v23357;

    // 0x14255b635: sub rax, r9
    rax = 0xfffffffffffffdc8;

    // 0x14255b63c: add rsi, rax
    rsi = t483;

    // 0x14255b63f: sub rsi, r8
    rsi = t484;

    // 0x14255b642: add rdx, r9
    rdx = t485;

    // 0x14255b645: add rdx, r8
    rdx = t486;

    // 0x1403ae700: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ae705;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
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
    *(uint8_t*)0x7fff001fee77 = t494;
    *(uint8_t*)0x7fff001fee76 = t495;
    *(uint8_t*)0x7fff001fee75 = t496;
    *(uint8_t*)0x7fff001fee74 = t497;
    *(uint8_t*)0x7fff001fee73 = t498;
    *(uint8_t*)0x7fff001fee72 = t499;
    *(uint8_t*)0x7fff001fee71 = t500;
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
    *(uint8_t*)0x7fff001fee97 = t501;
    *(uint8_t*)0x7fff001fee96 = t502;
    *(uint8_t*)0x7fff001fee95 = t503;
    *(uint8_t*)0x7fff001fee94 = t504;
    *(uint8_t*)0x7fff001fee93 = t505;
    *(uint8_t*)0x7fff001fee92 = t506;
    *(uint8_t*)0x7fff001fee91 = t507;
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
    *(uint8_t*)0x7fff001feecf = t508;
    *(uint8_t*)0x7fff001feece = t509;
    *(uint8_t*)0x7fff001feecd = t510;
    *(uint8_t*)0x7fff001feecc = t511;
    *(uint8_t*)0x7fff001feecb = t512;
    *(uint8_t*)0x7fff001feeca = t513;
    *(uint8_t*)0x7fff001feec9 = t514;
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
    *(uint8_t*)0x7fff001fee27 = t515;
    *(uint8_t*)0x7fff001fee26 = t516;
    *(uint8_t*)0x7fff001fee25 = t517;
    *(uint8_t*)0x7fff001fee24 = t518;
    *(uint8_t*)0x7fff001fee23 = t519;
    *(uint8_t*)0x7fff001fee22 = t520;
    *(uint8_t*)0x7fff001fee21 = t521;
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
    *(uint8_t*)0x7fff001fef2f = t522;
    *(uint8_t*)0x7fff001fef2e = t523;
    *(uint8_t*)0x7fff001fef2d = t524;
    *(uint8_t*)0x7fff001fef2c = t525;
    *(uint8_t*)0x7fff001fef2b = t526;
    *(uint8_t*)0x7fff001fef2a = t527;
    *(uint8_t*)0x7fff001fef29 = t528;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t529;
    *(uint8_t*)0x7fff001fef3e = t530;
    *(uint8_t*)0x7fff001fef3d = t531;
    *(uint8_t*)0x7fff001fef3c = t532;
    *(uint8_t*)0x7fff001fef3b = t533;
    *(uint8_t*)0x7fff001fef3a = t534;
    *(uint8_t*)0x7fff001fef39 = t535;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t536;
    *(uint8_t*)0x7fff001fef46 = t537;
    *(uint8_t*)0x7fff001fef45 = t538;
    *(uint8_t*)0x7fff001fef44 = t539;
    *(uint8_t*)0x7fff001fef43 = t540;
    *(uint8_t*)0x7fff001fef42 = t541;
    *(uint8_t*)0x7fff001fef41 = t542;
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
    *(uint8_t*)0x7fff001fef67 = t543;
    *(uint8_t*)0x7fff001fef66 = t544;
    *(uint8_t*)0x7fff001fef65 = t545;
    *(uint8_t*)0x7fff001fef64 = t546;
    *(uint8_t*)0x7fff001fef63 = t547;
    *(uint8_t*)0x7fff001fef62 = t548;
    *(uint8_t*)0x7fff001fef61 = t549;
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
    *(uint8_t*)0x7fff001fef97 = t550;
    *(uint8_t*)0x7fff001fef96 = t551;
    *(uint8_t*)0x7fff001fef95 = t552;
    *(uint8_t*)0x7fff001fef94 = t553;
    *(uint8_t*)0x7fff001fef93 = t554;
    *(uint8_t*)0x7fff001fef92 = t555;
    *(uint8_t*)0x7fff001fef91 = t556;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t557;
    *(uint8_t*)0x7fff001fef9e = t558;
    *(uint8_t*)0x7fff001fef9d = t559;
    *(uint8_t*)0x7fff001fef9c = t560;
    *(uint8_t*)0x7fff001fef9b = t561;
    *(uint8_t*)0x7fff001fef9a = t562;
    *(uint8_t*)0x7fff001fef99 = t563;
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
    *(uint8_t*)0x7fff001fefb7 = t564;
    *(uint8_t*)0x7fff001fefb6 = t565;
    *(uint8_t*)0x7fff001fefb5 = t566;
    *(uint8_t*)0x7fff001fefb4 = t567;
    *(uint8_t*)0x7fff001fefb3 = t568;
    *(uint8_t*)0x7fff001fefb2 = t569;
    *(uint8_t*)0x7fff001fefb1 = t570;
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

    // 0x1403ae70f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14110f6bd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14110f6ce: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14113e908: push rbp
    *(uint8_t*)0x7fff001fee37 = t543;
    *(uint8_t*)0x7fff001fee36 = t544;
    *(uint8_t*)0x7fff001fee35 = t545;
    *(uint8_t*)0x7fff001fee34 = t546;
    *(uint8_t*)0x7fff001fee33 = t547;
    *(uint8_t*)0x7fff001fee32 = t548;
    *(uint8_t*)0x7fff001fee31 = t549;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14113e940: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcd4b20906149ed8a;

    // 0x14113e951: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v2794;

    // 0x14113e97c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2871;

    // 0x14113e98c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf577093eb9145213;

    // 0x14113e993: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v2903;

    // 0x14113e9a6: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf577093eb9145214;

    // 0x14113e9b0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2933;

    // 0x14113e9c7: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t571;
    *(uint8_t*)0x7fff001fed5e = t572;
    *(uint8_t*)0x7fff001fed5d = t573;
    *(uint8_t*)0x7fff001fed5c = t574;
    *(uint8_t*)0x7fff001fed5b = t575;
    *(uint8_t*)0x7fff001fed5a = t576;
    *(uint8_t*)0x7fff001fed59 = t577;
    *(uint64_t*)0x7fff001fed58 = v2796;

    // 0x14113ea0f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2798;

    // 0x14113ea46: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3102;

    // 0x14113eb06: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v3127;

    // 0x14113eb43: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v2817;

    // 0x14113eb52: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3414;

    // 0x14113eb97: cmp r11, rax
    *(bytes<0>*)<sym> = 0xff2b640eeede6be0;

    // 0x14113ebaa: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3517;

    // 0x14113ebb1: movzx r10d, r14b
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x14113eca2: cmp rbx, rax
    *(bytes<0>*)<sym> = t580;

    // 0x14113eca5: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v3524;

    // 0x14113ecad: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3834;

    // 0x14113ecb5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t581;
    *(uint8_t*)0x7fff001fedb6 = t582;
    *(uint8_t*)0x7fff001fedb5 = t583;
    *(uint8_t*)0x7fff001fedb4 = t584;
    *(uint8_t*)0x7fff001fedb3 = t585;
    *(uint8_t*)0x7fff001fedb2 = t586;
    *(uint8_t*)0x7fff001fedb1 = t587;
    *(uint64_t*)0x7fff001fedb0 = v3847;

    // 0x14113ecbd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t588;
    *(uint8_t*)0x7fff001feda6 = t589;
    *(uint8_t*)0x7fff001feda5 = t590;
    *(uint8_t*)0x7fff001feda4 = t591;
    *(uint8_t*)0x7fff001feda3 = t592;
    *(uint8_t*)0x7fff001feda2 = t593;
    *(uint8_t*)0x7fff001feda1 = t594;
    *(uint64_t*)0x7fff001feda0 = v3860;

    // 0x14113ecc8: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3873;

    // 0x14113ecdd: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t595;
    *(uint8_t*)0x7fff001fed8e = t596;
    *(uint8_t*)0x7fff001fed8d = t597;
    *(uint8_t*)0x7fff001fed8c = t598;
    *(uint8_t*)0x7fff001fed8b = t599;
    *(uint8_t*)0x7fff001fed8a = t600;
    *(uint8_t*)0x7fff001fed89 = t601;
    *(uint64_t*)0x7fff001fed88 = v3888;

    // 0x14113ecf2: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t602;
    *(uint8_t*)0x7fff001fedae = t603;
    *(uint8_t*)0x7fff001fedad = t604;
    *(uint8_t*)0x7fff001fedac = t605;
    *(uint8_t*)0x7fff001fedab = t606;
    *(uint8_t*)0x7fff001fedaa = t607;
    *(uint8_t*)0x7fff001feda9 = t608;
    *(uint64_t*)0x7fff001feda8 = v3903;

    // 0x14113ed00: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t609;
    *(uint8_t*)0x7fff001fed66 = t610;
    *(uint8_t*)0x7fff001fed65 = t611;
    *(uint8_t*)0x7fff001fed64 = t612;
    *(uint8_t*)0x7fff001fed63 = t613;
    *(uint8_t*)0x7fff001fed62 = t614;
    *(uint8_t*)0x7fff001fed61 = t615;
    *(uint64_t*)0x7fff001fed60 = v3916;

    // 0x14113ed1a: and ecx, r14d
    *(bytes<0>*)<sym> = t616;

    // 0x14113ed20: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t617;
    *(uint8_t*)0x7fff001fed76 = t618;
    *(uint8_t*)0x7fff001fed75 = t619;
    *(uint8_t*)0x7fff001fed74 = t620;
    *(uint8_t*)0x7fff001fed73 = t621;
    *(uint8_t*)0x7fff001fed72 = t622;
    *(uint8_t*)0x7fff001fed71 = t623;
    *(uint64_t*)0x7fff001fed70 = v3940;

    // 0x14113ed53: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t624;
    *(uint8_t*)0x7fff001fed6e = t625;
    *(uint8_t*)0x7fff001fed6d = t626;
    *(uint8_t*)0x7fff001fed6c = t627;
    *(uint8_t*)0x7fff001fed6b = t628;
    *(uint8_t*)0x7fff001fed6a = t629;
    *(uint8_t*)0x7fff001fed69 = t630;
    *(uint64_t*)0x7fff001fed68 = v4009;

    // 0x14113ed74: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t631;
    *(uint8_t*)0x7fff001fee2e = t632;
    *(uint8_t*)0x7fff001fee2d = t633;
    *(uint8_t*)0x7fff001fee2c = t634;
    *(uint8_t*)0x7fff001fee2b = t635;
    *(uint8_t*)0x7fff001fee2a = t636;
    *(uint8_t*)0x7fff001fee29 = t637;
    *(uint64_t*)0x7fff001fee28 = v4051;

    // 0x14113ed83: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4074;

    // 0x14113eda0: mov r10d, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x14113eda3: and r10d, edx
    *(bytes<0>*)<sym> = t639;

    // 0x14113eda6: lea ecx, [rdi + rbx]
    *(bytes<0>*)<sym> = t638;

    // 0x14113eda9: and ecx, edx
    *(bytes<0>*)<sym> = t640;

    // 0x14113edb2: mov r8d, r11d
    *(bytes<0>*)<sym> = t641;

    // 0x14113edb5: and r8d, edx
    *(bytes<0>*)<sym> = t642;

    // 0x14113edbb: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3935;

    // 0x14113edc8: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113edd1: add r11d, edi
    *(bytes<0>*)<sym> = t641;

    // 0x14113edd4: and edx, r11d
    *(bytes<0>*)<sym> = t643;

    // 0x14113ede9: add ebx, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x14113edef: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113edf8: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113ee8c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4456;

    // 0x14113eed2: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4543;

    // 0x14113eee6: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t645;
    *(uint8_t*)0x7fff001fedee = t646;
    *(uint8_t*)0x7fff001feded = t647;
    *(uint8_t*)0x7fff001fedec = t648;
    *(uint8_t*)0x7fff001fedeb = t649;
    *(uint8_t*)0x7fff001fedea = t650;
    *(uint8_t*)0x7fff001fede9 = t651;
    *(uint64_t*)0x7fff001fede8 = v4333;

    // 0x14113ef20: cmp r8, rsi
    *(bytes<0>*)<sym> = t652;

    // 0x14113ef27: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4660;

    // 0x14113ef3c: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4679;

    // 0x14113ef6f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t653;
    *(uint8_t*)0x7fff001fedce = t654;
    *(uint8_t*)0x7fff001fedcd = t655;
    *(uint8_t*)0x7fff001fedcc = t656;
    *(uint8_t*)0x7fff001fedcb = t657;
    *(uint8_t*)0x7fff001fedca = t658;
    *(uint8_t*)0x7fff001fedc9 = t659;
    *(uint64_t*)0x7fff001fedc8 = v4750;

    // 0x14113ef73: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4102;

    // 0x14113f0b3: mov qword ptr [rdi + r8], rcx
    *(uint64_t*)0x7fff001fee10 = v5122;

    // 0x14113f0be: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5139;

    // 0x14113f1fe: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3a2064f91d49bb87;

    // 0x14113f275: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5539;

    // 0x14113f2a9: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t660;
    *(uint8_t*)0x7fff001fee46 = t661;
    *(uint8_t*)0x7fff001fee45 = t662;
    *(uint8_t*)0x7fff001fee44 = t663;
    *(uint8_t*)0x7fff001fee43 = t664;
    *(uint8_t*)0x7fff001fee42 = t665;
    *(uint8_t*)0x7fff001fee41 = t666;
    *(uint64_t*)0x7fff001fee40 = v5697;

    // 0x14113f2ad: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t667;
    *(uint8_t*)0x7fff001fee4e = t668;
    *(uint8_t*)0x7fff001fee4d = t669;
    *(uint8_t*)0x7fff001fee4c = t670;
    *(uint8_t*)0x7fff001fee4b = t671;
    *(uint8_t*)0x7fff001fee4a = t672;
    *(uint8_t*)0x7fff001fee49 = t673;
    *(uint64_t*)0x7fff001fee48 = v5754;

    // 0x14113f2cc: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t674;
    *(uint8_t*)0x7fff001fee76 = t675;
    *(uint8_t*)0x7fff001fee75 = t676;
    *(uint8_t*)0x7fff001fee74 = t677;
    *(uint8_t*)0x7fff001fee73 = t678;
    *(uint8_t*)0x7fff001fee72 = t679;
    *(uint8_t*)0x7fff001fee71 = t680;
    *(uint64_t*)0x7fff001fee70 = v5804;

    // 0x14113f307: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113f310: cmp rdi, rcx
    *(bytes<0>*)<sym> = v5857;

    // 0x14113f32e: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t681;
    *(uint8_t*)0x7fff001fef2e = t682;
    *(uint8_t*)0x7fff001fef2d = t683;
    *(uint8_t*)0x7fff001fef2c = t684;
    *(uint8_t*)0x7fff001fef2b = t685;
    *(uint8_t*)0x7fff001fef2a = t686;
    *(uint8_t*)0x7fff001fef29 = t687;
    *(uint64_t*)0x7fff001fef28 = v5955;

    // 0x14113f37b: mov qword ptr [r13 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v6033;

    // 0x14113f3a1: mov qword ptr [r13 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t688;
    *(uint8_t*)0x7fff001fef96 = t689;
    *(uint8_t*)0x7fff001fef95 = t690;
    *(uint8_t*)0x7fff001fef94 = t691;
    *(uint8_t*)0x7fff001fef93 = t692;
    *(uint8_t*)0x7fff001fef92 = t693;
    *(uint8_t*)0x7fff001fef91 = t694;
    *(uint64_t*)0x7fff001fef90 = v6064;

    // 0x14113f419: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t695;
    *(uint8_t*)0x7fff001fef9e = t696;
    *(uint8_t*)0x7fff001fef9d = t697;
    *(uint8_t*)0x7fff001fef9c = t698;
    *(uint8_t*)0x7fff001fef9b = t699;
    *(uint8_t*)0x7fff001fef9a = t700;
    *(uint8_t*)0x7fff001fef99 = t701;
    *(uint64_t*)0x7fff001fef98 = v6201;

    // 0x14113f438: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t702;
    *(uint8_t*)0x7fff001fefb6 = t703;
    *(uint8_t*)0x7fff001fefb5 = t704;
    *(uint8_t*)0x7fff001fefb4 = t705;
    *(uint8_t*)0x7fff001fefb3 = t706;
    *(uint8_t*)0x7fff001fefb2 = t707;
    *(uint8_t*)0x7fff001fefb1 = t708;
    *(uint64_t*)0x7fff001fefb0 = v6236;

    // 0x14113f4aa: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t709;
    *(uint8_t*)0x7fff001fefde = t710;
    *(uint8_t*)0x7fff001fefdd = t711;
    *(uint8_t*)0x7fff001fefdc = t712;
    *(uint8_t*)0x7fff001fefdb = t713;
    *(uint8_t*)0x7fff001fefda = t714;
    *(uint8_t*)0x7fff001fefd9 = t715;
    *(uint64_t*)0x7fff001fefd8 = v6349;

    // 0x14113f4d2: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6392;

    // 0x14113f4ea: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t716;
    *(uint8_t*)0x7fff001fefee = t717;
    *(uint8_t*)0x7fff001fefed = t718;
    *(uint8_t*)0x7fff001fefec = t719;
    *(uint8_t*)0x7fff001fefeb = t720;
    *(uint8_t*)0x7fff001fefea = t721;
    *(uint8_t*)0x7fff001fefe9 = t722;
    *(uint64_t*)0x7fff001fefe8 = v6421;

    // 0x141481d4a: push rbp
    *(uint8_t*)0x7fff001fee37 = t723;
    *(uint8_t*)0x7fff001fee36 = t724;
    *(uint8_t*)0x7fff001fee35 = t725;
    *(uint8_t*)0x7fff001fee34 = t726;
    *(uint8_t*)0x7fff001fee33 = t727;
    *(uint8_t*)0x7fff001fee32 = t728;
    *(uint8_t*)0x7fff001fee31 = t729;
    *(uint64_t*)0x7fff001fee30 = v6662;

    // 0x141481d6f: cmp r13, rax
    *(bytes<0>*)<sym> = t730;

    // 0x141481d72: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t731;
    *(uint8_t*)0x7fff001fee2c = t731;

    // 0x141481d83: cmp r13, rax
    *(bytes<0>*)<sym> = t732;

    // 0x141481d90: mov eax, esi
    *(bytes<0>*)<sym> = t733;

    // 0x141481d92: and eax, r8d
    *(bytes<0>*)<sym> = t734;

    // 0x141481d95: lea ecx, [rsi + 0x101]
    *(bytes<0>*)<sym> = t735;

    // 0x141481d9b: and ecx, r8d
    *(bytes<0>*)<sym> = t736;

    // 0x141481da4: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t737;
    *(uint8_t*)0x7fff001fed36 = t738;
    *(uint8_t*)0x7fff001fed35 = t739;
    *(uint8_t*)0x7fff001fed34 = t740;
    *(uint8_t*)0x7fff001fed33 = t741;
    *(uint8_t*)0x7fff001fed32 = t742;
    *(uint8_t*)0x7fff001fed31 = t743;
    *(uint64_t*)0x7fff001fed30 = v6689;

    // 0x141481daf: mov esi, edx
    *(bytes<0>*)<sym> = t744;

    // 0x141481db1: and esi, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x141481db4: cmp ecx, eax
    *(bytes<0>*)<sym> = t746;

    // 0x141481db6: adc edx, 0
    *(bytes<0>*)<sym> = t747;

    // 0x141481dbd: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t748;
    *(uint8_t*)0x7fff001fec96 = t749;
    *(uint8_t*)0x7fff001fec95 = t750;
    *(uint8_t*)0x7fff001fec94 = t751;
    *(uint8_t*)0x7fff001fec93 = t752;
    *(uint8_t*)0x7fff001fec92 = t753;
    *(uint8_t*)0x7fff001fec91 = t754;
    *(uint64_t*)0x7fff001fec90 = v6800;

    // 0x141481dc6: and eax, r8d
    *(bytes<0>*)<sym> = t755;

    // 0x141481dd7: cmp eax, esi
    *(bytes<0>*)<sym> = t756;

    // 0x141481ddc: movzx eax, dl
    *(bytes<0>*)<sym> = t757;
    *(bytes<0>*)<sym> = t758;

    // 0x141481e26: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = t759;
    *(uint8_t*)0x7fff001fec3e = t760;
    *(uint8_t*)0x7fff001fec3d = t761;
    *(uint8_t*)0x7fff001fec3c = t762;
    *(uint8_t*)0x7fff001fec3b = t763;
    *(uint8_t*)0x7fff001fec3a = t764;
    *(uint8_t*)0x7fff001fec39 = t765;
    *(uint64_t*)0x7fff001fec38 = v6929;

    // 0x141481e36: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = t766;
    *(uint8_t*)0x7fff001fec2e = t767;
    *(uint8_t*)0x7fff001fec2d = t768;
    *(uint8_t*)0x7fff001fec2c = t769;
    *(uint8_t*)0x7fff001fec2b = t770;
    *(uint8_t*)0x7fff001fec2a = t771;
    *(uint8_t*)0x7fff001fec29 = t772;
    *(uint64_t*)0x7fff001fec28 = v6946;

    // 0x141481e42: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x60;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x4;
    *(uint64_t*)0x7fff001fec20 = v6959;

    // 0x141481e51: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6972;

    // 0x141481e5d: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v6985;

    // 0x141481e6c: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6998;

    // 0x141481e7b: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = t773;
    *(uint8_t*)0x7fff001fec16 = t774;
    *(uint8_t*)0x7fff001fec15 = t775;
    *(uint8_t*)0x7fff001fec14 = t776;
    *(uint8_t*)0x7fff001fec13 = t777;
    *(uint8_t*)0x7fff001fec12 = t778;
    *(uint8_t*)0x7fff001fec11 = t779;
    *(uint64_t*)0x7fff001fec10 = v7011;

    // 0x141481e8a: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = t780;
    *(uint8_t*)0x7fff001fec06 = t781;
    *(uint8_t*)0x7fff001fec05 = t782;
    *(uint8_t*)0x7fff001fec04 = t783;
    *(uint8_t*)0x7fff001fec03 = t784;
    *(uint8_t*)0x7fff001fec02 = t785;
    *(uint8_t*)0x7fff001fec01 = t786;
    *(uint64_t*)0x7fff001fec00 = v7024;

    // 0x141481e99: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t787;
    *(uint8_t*)0x7fff001fecde = t788;
    *(uint8_t*)0x7fff001fecdd = t789;
    *(uint8_t*)0x7fff001fecdc = t790;
    *(uint8_t*)0x7fff001fecdb = t791;
    *(uint8_t*)0x7fff001fecda = t792;
    *(uint8_t*)0x7fff001fecd9 = t793;
    *(uint64_t*)0x7fff001fecd8 = v7037;

    // 0x141481ea8: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = t794;
    *(uint8_t*)0x7fff001febfe = t795;
    *(uint8_t*)0x7fff001febfd = t796;
    *(uint8_t*)0x7fff001febfc = t797;
    *(uint8_t*)0x7fff001febfb = t798;
    *(uint8_t*)0x7fff001febfa = t799;
    *(uint8_t*)0x7fff001febf9 = t800;
    *(uint64_t*)0x7fff001febf8 = v7050;

    // 0x141481f21: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v7069;

    // 0x141481f54: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v7176;

    // 0x141481f77: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0xde;
    *(uint8_t*)0x7fff001fec36 = 0x4f;
    *(uint8_t*)0x7fff001fec35 = 0xf8;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xde;
    *(uint8_t*)0x7fff001fec31 = 0xc;
    *(uint64_t*)0x7fff001fec30 = v7293;

    // 0x141481fc1: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0xf0;
    *(uint8_t*)0x7fff001fec46 = 0x83;
    *(uint8_t*)0x7fff001fec45 = 0xcc;
    *(uint8_t*)0x7fff001fec44 = 0x4;
    *(uint8_t*)0x7fff001fec43 = 0x7d;
    *(uint8_t*)0x7fff001fec42 = 0x9b;
    *(uint8_t*)0x7fff001fec41 = 0x79;
    *(uint64_t*)0x7fff001fec40 = v7380;

    // 0x141481fd9: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t801;
    *(uint8_t*)0x7fff001fedf6 = t802;
    *(uint8_t*)0x7fff001fedf5 = t803;
    *(uint8_t*)0x7fff001fedf4 = t804;
    *(uint8_t*)0x7fff001fedf3 = t805;
    *(uint8_t*)0x7fff001fedf2 = t806;
    *(uint8_t*)0x7fff001fedf1 = t807;
    *(uint64_t*)0x7fff001fedf0 = v6691;

    // 0x141482020: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v7400;

    // 0x141482039: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v6724;

    // 0x14148204c: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v7558;

    // 0x14148207f: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141482084: cmp r14d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148209f: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7665;

    // 0x1414820a3: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482136: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xee77a8b44c952e97;

    // 0x14148214e: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v7575;

    // 0x141482181: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6b94b7ffd54888b7;

    // 0x1414821cb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x621da815517c05e3;

    // 0x14148220c: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v6652;

    // 0x141482247: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482250: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8187;

    // 0x14148228f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482298: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1414822a8: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7581;

    // 0x1414822e0: cmp r12, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414822eb: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141482301: mov qword ptr [rbp - 0x140], r15
    *(uint64_t*)0x7fff001fecf0 = v8413;

    // 0x14148230e: cmp cl, r11b
    *(bytes<0>*)<sym> = 0xff;

    // 0x141482314: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141482325: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v8465;

    // 0x1414823c0: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v8558;

    // 0x1414823e3: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v8550;

    // 0x141482448: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc95e34c7e42b78fb;

    // 0x14148244e: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x14148245c: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8845;

    // 0x141482485: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x20;

    // 0x141482496: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482537: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482541: mov dword ptr [rbp - 0x168], r8d
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x1;
    *(uint32_t*)0x7fff001fecc8 = 0x1;

    // 0x141482577: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x6a;
    *(uint8_t*)0x7fff001fec76 = 0xd2;
    *(uint8_t*)0x7fff001fec75 = 0xf8;
    *(uint8_t*)0x7fff001fec74 = 0xfd;
    *(uint8_t*)0x7fff001fec73 = 0xa2;
    *(uint8_t*)0x7fff001fec72 = 0x94;
    *(uint8_t*)0x7fff001fec71 = 0x8f;
    *(uint64_t*)0x7fff001fec70 = v9080;

    // 0x14148258a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482594: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v9223;

    // 0x1414825da: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414825e6: mov dword ptr [rbp - 0x164], esi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint32_t*)0x7fff001feccc = 0x1;

    // 0x1414825f4: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v9335;

    // 0x141482618: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t808;
    *(uint8_t*)0x7fff001fed56 = t809;
    *(uint8_t*)0x7fff001fed55 = t810;
    *(uint8_t*)0x7fff001fed54 = t811;
    *(uint8_t*)0x7fff001fed53 = t812;
    *(uint8_t*)0x7fff001fed52 = t813;
    *(uint8_t*)0x7fff001fed51 = t814;
    *(uint64_t*)0x7fff001fed50 = v9373;

    // 0x141482666: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t815;
    *(uint8_t*)0x7fff001fed66 = t816;
    *(uint8_t*)0x7fff001fed65 = t817;
    *(uint8_t*)0x7fff001fed64 = t818;
    *(uint8_t*)0x7fff001fed63 = t819;
    *(uint8_t*)0x7fff001fed62 = t820;
    *(uint8_t*)0x7fff001fed61 = t821;
    *(uint64_t*)0x7fff001fed60 = v9461;

    // 0x1414826c0: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v9369;

    // 0x141482738: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482745: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v9726;

    // 0x141482753: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9746;

    // 0x141482765: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v9768;

    // 0x141482778: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v9798;

    // 0x141482789: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14148279a: mov dword ptr [rbp - 0x170], edi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1414827a6: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9836;

    // 0x1414827b1: mov dword ptr [rbp - 0x16c], edx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1414827c0: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1414827d0: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v9929;

    // 0x1414827da: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v8955;

    // 0x1414827e0: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1414827f9: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482808: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148281a: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141482820: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148282f: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482863: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141482869: cmp edi, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x14148287c: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414828e8: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x2e;
    *(uint8_t*)0x7fff001fec66 = 0x14;
    *(uint8_t*)0x7fff001fec65 = 0xe8;
    *(uint8_t*)0x7fff001fec64 = 0xb9;
    *(uint8_t*)0x7fff001fec63 = 0x21;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0x29;
    *(uint64_t*)0x7fff001fec60 = v10372;

    // 0x141482910: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10411;

    // 0x14148291e: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x17783f9b;

    // 0x141482930: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148293d: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148295f: test ecx, ecx
    *(bytes<0>*)<sym> = 0x887c065;

    // 0x14148296a: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x3440dd69;

    // 0x14148297a: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0xbbf2297;

    // 0x14148298a: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482992: test ecx, ecx
    *(bytes<0>*)<sym> = 0xbbf2297;

    // 0x1414829ab: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10666;

    // 0x1414829de: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x17;
    *(uint8_t*)0x7fff001fec4a = 0x78;
    *(uint8_t*)0x7fff001fec49 = 0x3f;
    *(uint64_t*)0x7fff001fec48 = v10755;

    // 0x1414829e8: cmp dword ptr [rbp - 0x20], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414829fb: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x34;
    *(uint8_t*)0x7fff001fec52 = 0x40;
    *(uint8_t*)0x7fff001fec51 = 0xdd;
    *(uint64_t*)0x7fff001fec50 = v10800;

    // 0x141482a06: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482a0c: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482a2b: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v10871;

    // 0x141482b41: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v10738;

    // 0x141482b8f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v11322;

    // 0x141482b96: cmp dword ptr [rbp - 0x98], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482ba9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11359;

    // 0x141482bb5: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v11378;

    // 0x141482bc5: mov dword ptr [rbp - 0x130], edx
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x141482bcb: cmp dword ptr [rbp - 0xd8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482be2: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v11355;

    // 0x141482c00: cmp dword ptr [rbp - 0xa8], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c1b: cmp dword ptr [rbp - 0x88], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c2a: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c44: cmp dword ptr [rbp - 0x74], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c5e: cmp dword ptr [rbp - 0x118], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c69: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c7b: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v11461;

    // 0x141482dab: mov dword ptr [rbp - 0x74], edx
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x141482dbd: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v12049;

    // 0x141482dd3: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v12104;

    // 0x141482dfd: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v12172;

    // 0x141482f68: cmp r10, rcx
    *(bytes<0>*)<sym> = t822;

    // 0x141482f99: and r8d, edi
    *(bytes<0>*)<sym> = t823;

    // 0x141482f9c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t824;
    *(uint8_t*)0x7fff001fed36 = t825;
    *(uint8_t*)0x7fff001fed35 = t826;
    *(uint8_t*)0x7fff001fed34 = t827;
    *(uint8_t*)0x7fff001fed33 = t828;
    *(uint8_t*)0x7fff001fed32 = t829;
    *(uint8_t*)0x7fff001fed31 = t830;
    *(uint64_t*)0x7fff001fed30 = v12631;

    // 0x141482fb1: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x63;
    *(uint8_t*)0x7fff001fece6 = 0x8b;
    *(uint8_t*)0x7fff001fece5 = 0x82;
    *(uint8_t*)0x7fff001fece4 = 0xd;
    *(uint8_t*)0x7fff001fece3 = 0x2;
    *(uint8_t*)0x7fff001fece2 = 0xd7;
    *(uint8_t*)0x7fff001fece1 = 0x39;
    *(uint64_t*)0x7fff001fece0 = v12660;

    // 0x141482fc0: mov ecx, eax
    *(bytes<0>*)<sym> = t831;

    // 0x141482fc5: and ecx, esi
    *(bytes<0>*)<sym> = t832;

    // 0x141482fc7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t833;
    *(uint8_t*)0x7fff001fedee = t834;
    *(uint8_t*)0x7fff001feded = t835;
    *(uint8_t*)0x7fff001fedec = t836;
    *(uint8_t*)0x7fff001fedeb = t837;
    *(uint8_t*)0x7fff001fedea = t838;
    *(uint8_t*)0x7fff001fede9 = t839;
    *(uint64_t*)0x7fff001fede8 = v12690;

    // 0x141482ff8: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v12752;

    // 0x14148303d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xc9;
    *(uint8_t*)0x7fff001fed3e = 0xd1;
    *(uint8_t*)0x7fff001fed3d = 0xc3;
    *(uint8_t*)0x7fff001fed3c = 0x4d;
    *(uint8_t*)0x7fff001fed3b = 0xb1;
    *(uint8_t*)0x7fff001fed3a = 0x3;
    *(uint8_t*)0x7fff001fed39 = 0x48;
    *(uint64_t*)0x7fff001fed38 = v12837;

    // 0x14148304d: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141483050: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t840;
    *(uint8_t*)0x7fff001fed66 = t841;
    *(uint8_t*)0x7fff001fed65 = t842;
    *(uint8_t*)0x7fff001fed64 = t843;
    *(uint8_t*)0x7fff001fed63 = t844;
    *(uint8_t*)0x7fff001fed62 = t845;
    *(uint8_t*)0x7fff001fed61 = t846;
    *(uint64_t*)0x7fff001fed60 = v12784;

    // 0x141483060: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t847;
    *(uint8_t*)0x7fff001fed16 = t848;
    *(uint8_t*)0x7fff001fed15 = t849;
    *(uint8_t*)0x7fff001fed14 = t850;
    *(uint8_t*)0x7fff001fed13 = t851;
    *(uint8_t*)0x7fff001fed12 = t852;
    *(uint8_t*)0x7fff001fed11 = t853;
    *(uint64_t*)0x7fff001fed10 = v12884;

    // 0x14148306d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t854;
    *(uint8_t*)0x7fff001fed1e = t855;
    *(uint8_t*)0x7fff001fed1d = t856;
    *(uint8_t*)0x7fff001fed1c = t857;
    *(uint8_t*)0x7fff001fed1b = t858;
    *(uint8_t*)0x7fff001fed1a = t859;
    *(uint8_t*)0x7fff001fed19 = t860;
    *(uint64_t*)0x7fff001fed18 = v12907;

    // 0x141483087: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14148308c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12952;

    // 0x141483094: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v12970;

    // 0x14148309e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t861;
    *(uint8_t*)0x7fff001fedae = t862;
    *(uint8_t*)0x7fff001fedad = t863;
    *(uint8_t*)0x7fff001fedac = t864;
    *(uint8_t*)0x7fff001fedab = t865;
    *(uint8_t*)0x7fff001fedaa = t866;
    *(uint8_t*)0x7fff001feda9 = t867;
    *(uint64_t*)0x7fff001feda8 = v12985;

    // 0x1414830b2: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v13015;

    // 0x1414830d5: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v12628;

    // 0x1414830e0: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414830f8: cmp dword ptr [rbp - 0x80], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148310f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13150;

    // 0x141483116: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141483129: cmp dword ptr [rbp - 0x130], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483138: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483149: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483165: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13269;

    // 0x141483181: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x1ef6b57c;

    // 0x141483199: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x1ee0d038;

    // 0x1414831bf: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x1;
    *(uint8_t*)0x7fff001fecfa = 0x9;
    *(uint8_t*)0x7fff001fecf9 = 0x4a;
    *(uint64_t*)0x7fff001fecf8 = v13401;

    // 0x1414831c6: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x1094a84;

    // 0x1414831d0: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x1;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0x2f;
    *(uint64_t*)0x7fff001fed08 = v13427;

    // 0x1414831dd: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x11f2fc7;

    // 0x1414831e4: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13463;

    // 0x14148333b: cmp dword ptr [rbp - 0x98], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483367: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x1ef6b57c;

    // 0x14148337e: cmp dword ptr [rbp - 0xd8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483387: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483396: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x1ee0d038;

    // 0x1414834c7: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v14437;

    // 0x1414834d6: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v13869;

    // 0x1414834ec: cmp r14b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414834f2: cmp cl, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414835a2: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v14729;

    // 0x1414835bf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbfcb7ec183f21982;

    // 0x141483608: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe093f7552286ecca;

    // 0x141483648: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x27ceca8dfa9a70ba;

    // 0x14148367a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v14993;

    // 0x1414836c4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9f6c0ee3f4704a7d;

    // 0x141483706: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x301a582ba6893f29;

    // 0x141483749: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc8710f5b0e521acd;

    // 0x141483788: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v15329;

    // 0x141483793: xor ecx, 0x28
    *(bytes<0>*)<sym> = t868;

    // 0x141483796: add ecx, 0x7115b5d8
    *(bytes<0>*)<sym> = t869;

    // 0x1414837a6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x93;
    *(uint8_t*)0x7fff001fed9e = 0xa3;
    *(uint8_t*)0x7fff001fed9d = 0x86;
    *(uint8_t*)0x7fff001fed9c = 0x9b;
    *(uint8_t*)0x7fff001fed9b = 0x62;
    *(uint8_t*)0x7fff001fed9a = 0x6;
    *(uint8_t*)0x7fff001fed99 = 0x91;
    *(uint64_t*)0x7fff001fed98 = v15368;

    // 0x141483886: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v15618;

    // 0x1414838d2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x622f680cdd41f185;

    // 0x141483907: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v15777;

    // 0x141483915: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v15806;

    // 0x141483a65: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v16179;

    // 0x141483ab3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x66b8a478e647c3fc;

    // 0x141483af0: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0xb8;
    *(uint8_t*)0x7fff001fecee = 0x10;
    *(uint8_t*)0x7fff001feced = 0x33;
    *(uint8_t*)0x7fff001fecec = 0x72;
    *(uint8_t*)0x7fff001feceb = 0x3d;
    *(uint8_t*)0x7fff001fecea = 0x4e;
    *(uint8_t*)0x7fff001fece9 = 0xde;
    *(uint64_t*)0x7fff001fece8 = v16354;

    // 0x141483b6c: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x1f;
    *(uint8_t*)0x7fff001fecf6 = 0x3e;
    *(uint8_t*)0x7fff001fecf5 = 0xc2;
    *(uint8_t*)0x7fff001fecf4 = 0x82;
    *(uint8_t*)0x7fff001fecf3 = 0x56;
    *(uint8_t*)0x7fff001fecf2 = 0xe2;
    *(uint8_t*)0x7fff001fecf1 = 0x79;
    *(uint64_t*)0x7fff001fecf0 = v16509;

    // 0x141483b98: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v16336;

    // 0x141483be2: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v16456;

    // 0x141483bec: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t870;
    *(uint8_t*)0x7fff001fed96 = t871;
    *(uint8_t*)0x7fff001fed95 = t872;
    *(uint8_t*)0x7fff001fed94 = t873;
    *(uint8_t*)0x7fff001fed93 = t874;
    *(uint8_t*)0x7fff001fed92 = t875;
    *(uint8_t*)0x7fff001fed91 = t876;
    *(uint64_t*)0x7fff001fed90 = v16699;

    // 0x141483cd8: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v17029;

    // 0x141483ce3: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t877;
    *(uint8_t*)0x7fff001fedb6 = t878;
    *(uint8_t*)0x7fff001fedb5 = t879;
    *(uint8_t*)0x7fff001fedb4 = t880;
    *(uint8_t*)0x7fff001fedb3 = t881;
    *(uint8_t*)0x7fff001fedb2 = t882;
    *(uint8_t*)0x7fff001fedb1 = t883;
    *(uint64_t*)0x7fff001fedb0 = v17051;

    // 0x141483d13: movzx r10d, al
    *(bytes<0>*)<sym> = t884;
    *(bytes<0>*)<sym> = t885;

    // 0x141483d44: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v17137;

    // 0x141483d67: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141483d6d: cmp edi, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141483d87: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483e64: cmp dil, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141483e6b: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483ec4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t886;
    *(uint8_t*)0x7fff001fed86 = t887;
    *(uint8_t*)0x7fff001fed85 = t888;
    *(uint8_t*)0x7fff001fed84 = t889;
    *(uint8_t*)0x7fff001fed83 = t890;
    *(uint8_t*)0x7fff001fed82 = t891;
    *(uint8_t*)0x7fff001fed81 = t892;
    *(uint64_t*)0x7fff001fed80 = v17639;

    // 0x141484090: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t893;
    *(uint8_t*)0x7fff001fed7e = t894;
    *(uint8_t*)0x7fff001fed7d = t895;
    *(uint8_t*)0x7fff001fed7c = t896;
    *(uint8_t*)0x7fff001fed7b = t897;
    *(uint8_t*)0x7fff001fed7a = t898;
    *(uint8_t*)0x7fff001fed79 = t899;
    *(uint64_t*)0x7fff001fed78 = v18158;

    // 0x1414840a0: mov ecx, eax
    *(bytes<0>*)<sym> = t900;

    // 0x14148415b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v18451;

    // 0x141484166: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v18473;

    // 0x1414841ef: cmp rsi, rax
    *(bytes<0>*)<sym> = v18567;

    // 0x1414841fb: cmp r11, rsi
    *(bytes<0>*)<sym> = v18594;

    // 0x14148424b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t901;
    *(uint8_t*)0x7fff001fedf6 = t902;
    *(uint8_t*)0x7fff001fedf5 = t903;
    *(uint8_t*)0x7fff001fedf4 = t904;
    *(uint8_t*)0x7fff001fedf3 = t905;
    *(uint8_t*)0x7fff001fedf2 = t906;
    *(uint8_t*)0x7fff001fedf1 = t907;
    *(uint64_t*)0x7fff001fedf0 = v18759;

    // 0x1414842d4: cmp r8, r9
    *(bytes<0>*)<sym> = v18840;

    // 0x1414842e7: cmp rax, r8
    *(bytes<0>*)<sym> = v18920;

    // 0x1414843d9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t908;
    *(uint8_t*)0x7fff001fedf6 = t909;
    *(uint8_t*)0x7fff001fedf5 = t910;
    *(uint8_t*)0x7fff001fedf4 = t911;
    *(uint8_t*)0x7fff001fedf3 = t912;
    *(uint8_t*)0x7fff001fedf2 = t913;
    *(uint8_t*)0x7fff001fedf1 = t914;
    *(uint64_t*)0x7fff001fedf0 = v19326;

    // 0x1414843f1: cmp esi, dword ptr [rbp - 0x16c]
    *(bytes<0>*)<sym> = 0x1fa50ea3;

    // 0x14148440e: cmp ecx, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = 0x1118606c;

    // 0x141484551: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x1779c000;

    // 0x14148456f: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1eb50b4d;

    // 0x1414845bd: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t915;
    *(uint8_t*)0x7fff001fecde = t916;
    *(uint8_t*)0x7fff001fecdd = t917;
    *(uint8_t*)0x7fff001fecdc = t918;
    *(uint8_t*)0x7fff001fecdb = t919;
    *(uint8_t*)0x7fff001fecda = t920;
    *(uint8_t*)0x7fff001fecd9 = t921;
    *(uint64_t*)0x7fff001fecd8 = v19951;

    // 0x1414845ec: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xf0a304ce;

    // 0x14148460d: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xe8188a29;

    // 0x14148461d: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t922;
    *(uint8_t*)0x7fff001fee46 = t923;
    *(uint8_t*)0x7fff001fee45 = t924;
    *(uint8_t*)0x7fff001fee44 = t925;
    *(uint8_t*)0x7fff001fee43 = t926;
    *(uint8_t*)0x7fff001fee42 = t927;
    *(uint8_t*)0x7fff001fee41 = t928;
    *(uint64_t*)0x7fff001fee40 = v20113;

    // 0x141484624: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t929;
    *(uint8_t*)0x7fff001fee4e = t930;
    *(uint8_t*)0x7fff001fee4d = t931;
    *(uint8_t*)0x7fff001fee4c = t932;
    *(uint8_t*)0x7fff001fee4b = t933;
    *(uint8_t*)0x7fff001fee4a = t934;
    *(uint8_t*)0x7fff001fee49 = t935;
    *(uint64_t*)0x7fff001fee48 = v20126;

    // 0x14148462f: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t936;
    *(uint8_t*)0x7fff001fee76 = t937;
    *(uint8_t*)0x7fff001fee75 = t938;
    *(uint8_t*)0x7fff001fee74 = t939;
    *(uint8_t*)0x7fff001fee73 = t940;
    *(uint8_t*)0x7fff001fee72 = t941;
    *(uint8_t*)0x7fff001fee71 = t942;
    *(uint64_t*)0x7fff001fee70 = v20139;

    // 0x14148463a: mov qword ptr [rdx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t943;
    *(uint8_t*)0x7fff001fee8e = t944;
    *(uint8_t*)0x7fff001fee8d = t945;
    *(uint8_t*)0x7fff001fee8c = t946;
    *(uint8_t*)0x7fff001fee8b = t947;
    *(uint8_t*)0x7fff001fee8a = t948;
    *(uint8_t*)0x7fff001fee89 = t949;
    *(uint64_t*)0x7fff001fee88 = v20152;

    // 0x141484642: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v20165;

    // 0x14148464d: mov qword ptr [rdx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t950;
    *(uint8_t*)0x7fff001fef46 = t951;
    *(uint8_t*)0x7fff001fef45 = t952;
    *(uint8_t*)0x7fff001fef44 = t953;
    *(uint8_t*)0x7fff001fef43 = t954;
    *(uint8_t*)0x7fff001fef42 = t955;
    *(uint8_t*)0x7fff001fef41 = t956;
    *(uint64_t*)0x7fff001fef40 = v20178;

    // 0x141484657: mov qword ptr [rdx + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t957;
    *(uint8_t*)0x7fff001fef96 = t958;
    *(uint8_t*)0x7fff001fef95 = t959;
    *(uint8_t*)0x7fff001fef94 = t960;
    *(uint8_t*)0x7fff001fef93 = t961;
    *(uint8_t*)0x7fff001fef92 = t962;
    *(uint8_t*)0x7fff001fef91 = t963;
    *(uint64_t*)0x7fff001fef90 = v19669;

    // 0x14148465e: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x17e775d7;

    // 0x1414846c6: mov qword ptr [rdx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t964;
    *(uint8_t*)0x7fff001fef9e = t965;
    *(uint8_t*)0x7fff001fef9d = t966;
    *(uint8_t*)0x7fff001fef9c = t967;
    *(uint8_t*)0x7fff001fef9b = t968;
    *(uint8_t*)0x7fff001fef9a = t969;
    *(uint8_t*)0x7fff001fef99 = t970;
    *(uint64_t*)0x7fff001fef98 = v20341;

    // 0x141484706: movzx eax, al
    *(bytes<0>*)<sym> = t884;
    *(bytes<0>*)<sym> = t971;

    // 0x141484735: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t972;
    *(uint8_t*)0x7fff001fefb6 = t973;
    *(uint8_t*)0x7fff001fefb5 = t974;
    *(uint8_t*)0x7fff001fefb4 = t975;
    *(uint8_t*)0x7fff001fefb3 = t976;
    *(uint8_t*)0x7fff001fefb2 = t977;
    *(uint8_t*)0x7fff001fefb1 = t978;
    *(uint64_t*)0x7fff001fefb0 = v20485;

    // 0x1414848c9: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t979;
    *(uint8_t*)0x7fff001fefde = t980;
    *(uint8_t*)0x7fff001fefdd = t981;
    *(uint8_t*)0x7fff001fefdc = t982;
    *(uint8_t*)0x7fff001fefdb = t983;
    *(uint8_t*)0x7fff001fefda = t984;
    *(uint8_t*)0x7fff001fefd9 = t985;
    *(uint64_t*)0x7fff001fefd8 = v20988;

    // 0x1414848d0: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t986;
    *(uint8_t*)0x7fff001fefe6 = t987;
    *(uint8_t*)0x7fff001fefe5 = t988;
    *(uint8_t*)0x7fff001fefe4 = t989;
    *(uint8_t*)0x7fff001fefe3 = t990;
    *(uint8_t*)0x7fff001fefe2 = t991;
    *(uint8_t*)0x7fff001fefe1 = t992;
    *(uint64_t*)0x7fff001fefe0 = v20522;

    // 0x14255afca: push rbp
    *(uint8_t*)0x7fff001fee37 = t993;
    *(uint8_t*)0x7fff001fee36 = t994;
    *(uint8_t*)0x7fff001fee35 = t995;
    *(uint8_t*)0x7fff001fee34 = t996;
    *(uint8_t*)0x7fff001fee33 = t997;
    *(uint8_t*)0x7fff001fee32 = t998;
    *(uint8_t*)0x7fff001fee31 = t999;
    *(uint64_t*)0x7fff001fee30 = v21248;

    // 0x14255afea: mov edi, esi
    *(bytes<0>*)<sym> = t1000;

    // 0x14255afec: and edi, ebx
    *(bytes<0>*)<sym> = t1001;

    // 0x14255aff3: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t1002;

    // 0x14255aff6: and ecx, ebx
    *(bytes<0>*)<sym> = t1003;

    // 0x14255b002: mov r15d, eax
    *(bytes<0>*)<sym> = t1004;

    // 0x14255b005: and r15d, ebx
    *(bytes<0>*)<sym> = t1005;

    // 0x14255b00b: cmp ecx, edx
    *(bytes<0>*)<sym> = t1006;

    // 0x14255b011: lea edx, [r9 + rax]
    *(bytes<0>*)<sym> = t1007;

    // 0x14255b026: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t1008;

    // 0x14255b035: movzx edx, r9b
    *(bytes<0>*)<sym> = t1009;
    *(bytes<0>*)<sym> = t1010;

    // 0x14255b05a: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t1011;
    *(uint8_t*)0x7fff001fee2e = t1012;
    *(uint8_t*)0x7fff001fee2d = t1013;
    *(uint8_t*)0x7fff001fee2c = t1014;
    *(uint8_t*)0x7fff001fee2b = t1015;
    *(uint8_t*)0x7fff001fee2a = t1016;
    *(uint8_t*)0x7fff001fee29 = t1017;
    *(uint64_t*)0x7fff001fee28 = v21277;

    // 0x14255b05e: cmp r11, rdx
    *(bytes<0>*)<sym> = t1018;

    // 0x14255b068: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21451;

    // 0x14255b08c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t1019;
    *(uint8_t*)0x7fff001fed7e = t1020;
    *(uint8_t*)0x7fff001fed7d = t1021;
    *(uint8_t*)0x7fff001fed7c = t1022;
    *(uint8_t*)0x7fff001fed7b = t1023;
    *(uint8_t*)0x7fff001fed7a = t1024;
    *(uint8_t*)0x7fff001fed79 = t1025;
    *(uint64_t*)0x7fff001fed78 = v21468;

    // 0x14255b097: cmp r10, r9
    *(bytes<0>*)<sym> = t1026;

    // 0x14255b09a: adc edx, 0
    *(bytes<0>*)<sym> = t1027;

    // 0x14255b0a8: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t1028;
    *(uint8_t*)0x7fff001fed4e = t1029;
    *(uint8_t*)0x7fff001fed4d = t1030;
    *(uint8_t*)0x7fff001fed4c = t1031;
    *(uint8_t*)0x7fff001fed4b = t1032;
    *(uint8_t*)0x7fff001fed4a = t1033;
    *(uint8_t*)0x7fff001fed49 = t1034;
    *(uint64_t*)0x7fff001fed48 = v21545;

    // 0x14255b0bb: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t1035;
    *(uint8_t*)0x7fff001fed76 = t1036;
    *(uint8_t*)0x7fff001fed75 = t1037;
    *(uint8_t*)0x7fff001fed74 = t1038;
    *(uint8_t*)0x7fff001fed73 = t1039;
    *(uint8_t*)0x7fff001fed72 = t1040;
    *(uint8_t*)0x7fff001fed71 = t1041;
    *(uint64_t*)0x7fff001fed70 = v21570;

    // 0x14255b0ca: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v21583;

    // 0x14255b0d6: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v21596;

    // 0x14255b0e5: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v21609;

    // 0x14255b0f4: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t1042;
    *(uint8_t*)0x7fff001fed26 = t1043;
    *(uint8_t*)0x7fff001fed25 = t1044;
    *(uint8_t*)0x7fff001fed24 = t1045;
    *(uint8_t*)0x7fff001fed23 = t1046;
    *(uint8_t*)0x7fff001fed22 = t1047;
    *(uint8_t*)0x7fff001fed21 = t1048;
    *(uint64_t*)0x7fff001fed20 = v21622;

    // 0x14255b103: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t1049;
    *(uint8_t*)0x7fff001fed56 = t1050;
    *(uint8_t*)0x7fff001fed55 = t1051;
    *(uint8_t*)0x7fff001fed54 = t1052;
    *(uint8_t*)0x7fff001fed53 = t1053;
    *(uint8_t*)0x7fff001fed52 = t1054;
    *(uint8_t*)0x7fff001fed51 = t1055;
    *(uint64_t*)0x7fff001fed50 = v21635;

    // 0x14255b112: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t1056;
    *(uint8_t*)0x7fff001fed1e = t1057;
    *(uint8_t*)0x7fff001fed1d = t1058;
    *(uint8_t*)0x7fff001fed1c = t1059;
    *(uint8_t*)0x7fff001fed1b = t1060;
    *(uint8_t*)0x7fff001fed1a = t1061;
    *(uint8_t*)0x7fff001fed19 = t1062;
    *(uint64_t*)0x7fff001fed18 = v21648;

    // 0x14255b1af: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21817;

    // 0x14255b1c3: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21661;

    // 0x14255b1e9: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x31;
    *(uint8_t*)0x7fff001fedc6 = 0x9a;
    *(uint8_t*)0x7fff001fedc5 = 0xbd;
    *(uint8_t*)0x7fff001fedc4 = 0xc7;
    *(uint8_t*)0x7fff001fedc3 = 0x3f;
    *(uint8_t*)0x7fff001fedc2 = 0x18;
    *(uint8_t*)0x7fff001fedc1 = 0x6c;
    *(uint64_t*)0x7fff001fedc0 = v21790;

    // 0x14255b1ff: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21926;

    // 0x14255b244: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x86c9764b84f3e938;

    // 0x14255b24e: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v22028;

    // 0x14255b266: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22047;

    // 0x14255b289: add esi, 0xf0
    *(bytes<0>*)<sym> = t1063;

    // 0x14255b295: and esi, r13d
    *(bytes<0>*)<sym> = t1064;

    // 0x14255b298: cmp esi, edi
    *(bytes<0>*)<sym> = t1065;

    // 0x14255b29a: adc eax, 0
    *(bytes<0>*)<sym> = t1066;

    // 0x14255b2a6: and edi, r13d
    *(bytes<0>*)<sym> = t1067;

    // 0x14255b2a9: cmp edi, r15d
    *(bytes<0>*)<sym> = t1068;

    // 0x14255b2b0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22175;

    // 0x14255b2b8: movzx eax, r8b
    *(bytes<0>*)<sym> = t1069;
    *(bytes<0>*)<sym> = t1070;

    // 0x14255b2d0: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t1071;
    *(uint8_t*)0x7fff001fed86 = t1072;
    *(uint8_t*)0x7fff001fed85 = t1073;
    *(uint8_t*)0x7fff001fed84 = t1074;
    *(uint8_t*)0x7fff001fed83 = t1075;
    *(uint8_t*)0x7fff001fed82 = t1076;
    *(uint8_t*)0x7fff001fed81 = t1077;
    *(uint64_t*)0x7fff001fed80 = v22216;

    // 0x14255b306: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v21238;

    // 0x14255b314: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22307;

    // 0x14255b320: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14255b331: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x3a;
    *(uint8_t*)0x7fff001fed92 = 0xb7;
    *(uint8_t*)0x7fff001fed91 = 0xb8;
    *(uint64_t*)0x7fff001fed90 = v22349;

    // 0x14255b33d: cmp edx, eax
    *(bytes<0>*)<sym> = 0x3ab7b869;

    // 0x14255b349: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x2b;
    *(uint8_t*)0x7fff001fedfa = 0xdb;
    *(uint8_t*)0x7fff001fedf9 = 0x70;
    *(uint64_t*)0x7fff001fedf8 = v22381;

    // 0x14255b34d: cmp esi, eax
    *(bytes<0>*)<sym> = 0x3ab7b851;

    // 0x14255b366: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22443;

    // 0x14255b36a: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x2bdb704d;

    // 0x14255b41a: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x1d;
    *(uint8_t*)0x7fff001fed8e = 0xd1;
    *(uint8_t*)0x7fff001fed8d = 0x93;
    *(uint8_t*)0x7fff001fed8c = 0x8c;
    *(uint8_t*)0x7fff001fed8b = 0x6d;
    *(uint8_t*)0x7fff001fed8a = 0x47;
    *(uint8_t*)0x7fff001fed89 = 0xc8;
    *(uint64_t*)0x7fff001fed88 = v22589;

    // 0x14255b445: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22719;

    // 0x14255b465: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22622;

    // 0x14255b495: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7cd435e6a7101e81;

    // 0x14255b4a5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22840;

    // 0x14255b4ac: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v22858;

    // 0x14255b4b8: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x8a;
    *(uint8_t*)0x7fff001fed2e = 0xf6;
    *(uint8_t*)0x7fff001fed2d = 0xdc;
    *(uint8_t*)0x7fff001fed2c = 0x13;
    *(uint8_t*)0x7fff001fed2b = 0x7a;
    *(uint8_t*)0x7fff001fed2a = 0xb7;
    *(uint8_t*)0x7fff001fed29 = 0xb8;
    *(uint64_t*)0x7fff001fed28 = v22500;

    // 0x14255b4df: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x3ab7b881;

    // 0x14255b4f8: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x2bdb704d;

    // 0x14255b54e: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255b56c: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255b581: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255b586: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255b593: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255b5cc: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v23331;

    // 0x14255b638: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xfd;
    *(uint64_t*)0x7fff001fee10 = v23430;
```
