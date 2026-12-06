# Devirtualized pseudocode — chain bdll_1803a68d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a68d4` |
| seed | `0xf894bd1d3ef8c5ed` |
| insns_emulated | `3854` |
| expected_insns | `1290` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xabb49d912e645d28` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1270 |
| raw mem_writes | 6288 |
| stmts after lifting | 2759 |
| constant-only writes before fold | 1142 |
| constant-only writes after fold  | 1142 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 592 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x4d253580771c2cb0
   rcx = 0x0
   rdx = 0x0
   r12 = 0xb1e588912cee6264
   r13 = 0x16a0c4
   rsp = 0x7fff001fef98
   rip = 0xabb49d912e645d2a
```

## CSE common sub-expressions

```
    t1 = (v3057 * v2792)
    t2 = (v3107 * v3059)
    t3 = (v3208 + v3109)
    t4 = (v3218 + v3072)
    t5 = (v3233 - v3246)
    t6 = (v3109 + v3246)
    t7 = (v3337 - v3218)
    t8 = (v3072 + v3604)
    t9 = (v3630 & v3608)
   t10 = (v3072 >> 0x28)
   t11 = zext<?>(v3672)
   t12 = (v3673 << 0x28)
   t13 = (v3681 | v3632)
   t14 = (v3697 ^ v3695)
   t15 = (v3699 * v3695)
   t16 = (v3710 >> 0x3c)
   t17 = (v3719 >> 0x20)
   t18 = (v3721 >> (zext<64>(extract<7:0>(v3712)) & 0x3f))
   t19 = (v3728 ^ v3706)
   t20 = (v3735 * v3695)
   t21 = (v3748 ^ v3746)
   t22 = (v3750 * v3746)
   t23 = (v3761 >> 0x3c)
   t24 = (v3770 >> 0x20)
   t25 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t26 = (v3779 ^ v3757)
   t27 = (v3786 * v3746)
   t28 = (v3793 ^ v3742)
   t29 = (v3804 ^ v3797)
   t30 = (v3815 ^ v3813)
   t31 = (v3817 * v3813)
   t32 = (v3828 >> 0x3c)
   t33 = (v3837 >> 0x20)
   t34 = (v3839 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
   t35 = (v3846 ^ v3824)
   t36 = (v3853 * v3813)
   t37 = (v3860 ^ v3742)
   t38 = (v3882 ^ v3864)
   t39 = (v3884 | v3806)
   t40 = concat(0x0, ((v3903 == 1) ? 0x1 : 0x0))
   t41 = (v3909 ^ v3907)
   t42 = (v3911 * v3907)
   t43 = (v3922 >> 0x3c)
   t44 = (v3931 >> 0x20)
   t45 = (v3933 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
   t46 = (v3940 ^ v3918)
   t47 = (v3947 * v3907)
   t48 = (v3954 ^ v3742)
   t49 = concat(0x0, ((v3973 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4078)
   t51 = (v4097 * v4079)
   t52 = (v4099 + v3581)
   t53 = (v4130 & v4126)
   t54 = (v4139 + v4128)
   t55 = (v4149 >> 0x22)
   t56 = (v4141 & v4126)
   t57 = (v4167 >> 0x3)
   t58 = zext<?>(v4184)
   t59 = zext<?>(v4187)
   t60 = (v4188 << 0x22)
   t61 = (v4196 | v4160)
   t62 = (v4203 - v3975)
   t63 = (v4282 & v4126)
   t64 = zext<?>(v4299)
   t65 = zext<?>(v4302)
   t66 = zext<?>(v4319)
   t67 = (v4263 + 0x1000)
   t68 = (v4336 & v4126)
   t69 = zext<?>(v4363)
   t70 = zext<?>(v4372)
   t71 = zext<?>(v4380)
   t72 = -(v4388)
   t73 = (v4390 & v4344)
   t74 = -(v4151)
   t75 = (v4416 & v4344)
   t76 = concat(0x0, (((~(v4462) & ~(v4466)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4489)
   t78 = zext<?>(v4498)
   t79 = zext<?>(v4518)
   t80 = zext<?>(v4534)
   t81 = zext<?>(v4542)
   t82 = concat(extract<63:8>(v4550), (extract<7:0>(v4542) & extract<7:0>(v4380)))
   t83 = concat(extract<63:8>(v4550), ((extract<7:0>(v4542) & extract<7:0>(v4380)) ^ extract<7:0>(v4380)))
   t84 = (v4328 << 0x22)
   t85 = (v4566 | v4284)
   t86 = (v4582 ^ v4580)
   t87 = (v4584 * v4580)
   t88 = (v4595 >> 0x3c)
   t89 = (v4604 >> 0x20)
   t90 = (v4606 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
   t91 = (v4613 ^ v4591)
   t92 = (v4640 ^ v4638)
   t93 = (v4642 * v4638)
   t94 = (v4653 >> 0x3c)
   t95 = (v4662 >> 0x20)
   t96 = (v4664 >> (zext<64>(extract<7:0>(v4655)) & 0x3f))
   t97 = (v4620 * v4580)
   t98 = (v4671 ^ v4649)
   t99 = (v4682 * v4638)
  t100 = (v4689 ^ v4678)
  t101 = (v4702 ^ v4700)
  t102 = (v4704 * v4700)
  t103 = (v4715 >> 0x3c)
  t104 = (v4724 >> 0x20)
  t105 = (v4726 >> (zext<64>(extract<7:0>(v4717)) & 0x3f))
  t106 = (v4740 ^ v4693)
  t107 = (v4733 ^ v4711)
  t108 = (v4749 * v4700)
  t109 = (v4756 ^ v4678)
  t110 = (v4767 ^ v4760)
  t111 = (v4769 | v4742)
  t112 = (v4573 ^ v4783)
  t113 = (v4785 * v4783)
  t114 = (v4796 >> 0x3c)
  t115 = (v4805 >> 0x20)
  t116 = (v4807 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
  t117 = (v4814 ^ v4792)
  t118 = (v4821 * v4783)
  t119 = (v4828 ^ v4678)
  t120 = (v4839 ^ v4832)
  t121 = (v4841 | v4776)
  t122 = concat(extract<63:8>(v4550), ~(((extract<7:0>(v4542) & extract<7:0>(v4380)) ^ extract<7:0>(v4380))))
  t123 = concat(extract<63:8>(v4848), ((v4853 == 0) ? 0x1 : 0x0))
  t124 = concat(extract<63:8>(v4848), (((v4853 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4542) & extract<7:0>(v4380)) ^ extract<7:0>(v4380)))))
  t125 = concat(extract<63:8>(v4543), (extract<7:0>(v4542) & (((v4853 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4542) & extract<7:0>(v4380)) ^ extract<7:0>(v4380))))))
  t126 = concat(extract<63:8>(v4543), ((extract<7:0>(v4542) & (((v4853 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4542) & extract<7:0>(v4380)) ^ extract<7:0>(v4380))))) ^ (((v4853 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4542) & extract<7:0>(v4380)) ^ extract<7:0>(v4380))))))
  t127 = zext<?>(v4881)
  t128 = (v3435 - v4203)
  t129 = (v4895 * v4882)
  t130 = (v4905 ^ v4901)
  t131 = (v4907 * v4901)
  t132 = (v4918 >> 0x3c)
  t133 = (v4927 >> 0x20)
  t134 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
  t135 = (v4897 + v4227)
  t136 = (v4936 ^ v4914)
  t137 = (v4951 * v4901)
  t138 = (v4964 ^ v4962)
  t139 = (v4966 * v4962)
  t140 = (v4977 >> 0x3c)
  t141 = (v4986 >> 0x20)
  t142 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
  t143 = (v4995 ^ v4973)
  t144 = (v5002 * v4962)
  t145 = (v4958 ^ v5009)
  t146 = (v5020 + v5013)
  t147 = (v5032 ^ v5030)
  t148 = (v5034 * v5030)
  t149 = (v5045 >> 0x3c)
  t150 = (v5054 >> 0x20)
  t151 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
  t152 = (v5063 ^ v5041)
  t153 = (v5070 * v5030)
  t154 = (v5077 ^ v5009)
  t155 = (v5090 ^ v5088)
  t156 = (v5094 * v5088)
  t157 = (v5105 >> 0x3c)
  t158 = (v5114 >> 0x20)
  t159 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
  t160 = (v5130 ^ v5081)
  t161 = (v5123 ^ v5101)
  t162 = (v5139 * v5088)
  t163 = (v5146 ^ v5009)
  t164 = (v5157 ^ v5150)
  t165 = (v5159 | v5132)
  t166 = concat(0x0, ((v5203 == 1) ? 0x1 : 0x0))
  t167 = (v5209 ^ v5207)
  t168 = (v5211 * v5207)
  t169 = (v5222 >> 0x3c)
  t170 = (v5231 >> 0x20)
  t171 = (v5233 >> (zext<64>(extract<7:0>(v5224)) & 0x3f))
  t172 = (v5240 ^ v5218)
  t173 = (v5247 * v5207)
  t174 = (v5254 ^ v5009)
  t175 = concat(0x0, ((v5273 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v5279)
  t177 = (v5302 ^ v5300)
  t178 = (v5304 * v5300)
  t179 = (v5315 >> 0x3c)
  t180 = (v5324 >> 0x20)
  t181 = (v5326 >> (zext<64>(extract<7:0>(v5317)) & 0x3f))
  t182 = (v5333 ^ v5311)
  t183 = (v5349 ^ v5347)
  t184 = (v5351 * v5347)
  t185 = (v5362 >> 0x3c)
  t186 = (v5371 >> 0x20)
  t187 = (v5373 >> (zext<64>(extract<7:0>(v5364)) & 0x3f))
  t188 = (v5340 * v5300)
  t189 = (v5380 ^ v5358)
  t190 = (v5391 * v5347)
  t191 = (v5022 * v5287)
  t192 = (v5430 - v5402)
  t193 = (v5387 ^ v5398)
  t194 = (v5451 ^ v5444)
  t195 = concat(0x0, ((v5465 == 0) ? 0x1 : 0x0))
  t196 = (v5482 ^ v5480)
  t197 = (v5484 * v5480)
  t198 = (v5495 >> 0x3c)
  t199 = (v5504 >> 0x20)
  t200 = (v5506 >> (zext<64>(extract<7:0>(v5497)) & 0x3f))
  t201 = (v5513 ^ v5491)
  t202 = (v5520 * v5480)
  t203 = (v5527 ^ v5398)
  t204 = (v5538 ^ v5531)
  t205 = concat(0x0, ((v5552 == 0) ? 0x1 : 0x0))
  t206 = (v5547 | v5460)
  t207 = concat(0x0, ((v5572 == 1) ? 0x1 : 0x0))
  t208 = (v5578 ^ v5576)
  t209 = (v5580 * v5576)
  t210 = (v5591 >> 0x3c)
  t211 = (v5600 >> 0x20)
  t212 = (v5602 >> (zext<64>(extract<7:0>(v5593)) & 0x3f))
  t213 = (v5609 ^ v5587)
  t214 = (v5633 * v5576)
  t215 = (v5640 ^ v5398)
  t216 = concat(0x0, ((v5684 == 0) ? 0x1 : 0x0))
  t217 = concat(0x0, ((v5684 == 1) ? 0x1 : 0x0))
  t218 = (v4044 ^ v5703)
  t219 = (v5705 * v5703)
  t220 = (v5716 >> 0x3c)
  t221 = (v5725 >> 0x20)
  t222 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
  t223 = (v5734 ^ v5712)
  t224 = (v5763 * v5703)
  t225 = (v5770 ^ v5398)
  t226 = (v5800 - v5792)
  t227 = (v3688 ^ v5810)
  t228 = (v5812 * v5810)
  t229 = (v5823 >> 0x3c)
  t230 = (v5832 >> 0x20)
  t231 = (v5834 >> (zext<64>(extract<7:0>(v5825)) & 0x3f))
  t232 = (v5848 + v5802)
  t233 = (v5841 ^ v5819)
  t234 = (v5926 * v5810)
  t235 = (v5933 ^ v3742)
  t236 = (v5972 - v5959)
  t237 = (v6004 + v5985)
  t238 = (v6087 - v5792)
  t239 = (v6149 + v6105)
  t240 = (v6171 + v6134)
  t241 = (v6173 + v6163)
  t242 = -(v6193)
  t243 = (v6231 ^ v6227)
  t244 = (v6233 * v6227)
  t245 = (v6244 >> 0x3c)
  t246 = (v6253 >> 0x20)
  t247 = (v6255 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
  t248 = (v6269 + v6219)
  t249 = (v6262 ^ v6240)
  t250 = (v6279 * v6227)
  t251 = (v6292 ^ v6290)
  t252 = (v6294 * v6290)
  t253 = (v6305 >> 0x3c)
  t254 = (v6314 >> 0x20)
  t255 = (v6316 >> (zext<64>(extract<7:0>(v6307)) & 0x3f))
  t256 = (v6323 ^ v6301)
  t257 = (v6330 * v6290)
  t258 = (v6286 ^ v6337)
  t259 = (v6350 ^ v6348)
  t260 = (v6352 * v6348)
  t261 = (v6363 >> 0x3c)
  t262 = (v6372 >> 0x20)
  t263 = (v6374 >> (zext<64>(extract<7:0>(v6365)) & 0x3f))
  t264 = (v6388 ^ v6341)
  t265 = (v6381 ^ v6359)
  t266 = (v6397 * v6348)
  t267 = (v6404 ^ v6337)
  t268 = (v6415 ^ v6408)
  t269 = concat(extract<63:8>(v6435), 0x0)
  t270 = (v6417 | v6390)
  t271 = concat(extract<63:8>(v6492), ((v6497 == 1) ? 0x1 : 0x0))
  t272 = (v6503 ^ v6501)
  t273 = (v6505 * v6501)
  t274 = (v6516 >> 0x3c)
  t275 = (v6525 >> 0x20)
  t276 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
  t277 = concat(extract<63:8>(v6492), 0x0)
  t278 = (v6534 ^ v6512)
  t279 = (v6565 * v6501)
  t280 = (v6572 ^ v6337)
  t281 = concat(0x0, ((v6598 == 1) ? 0x1 : 0x0))
  t282 = (v6229 ^ v6625)
  t283 = (v6627 * v6625)
  t284 = (v6638 >> 0x3c)
  t285 = (v6647 >> 0x20)
  t286 = (v6649 >> (zext<64>(extract<7:0>(v6640)) & 0x3f))
  t287 = (v6656 ^ v6634)
  t288 = (v6672 * v6625)
  t289 = (v6679 ^ v6337)
  t290 = (v6701 - v5959)
  t291 = (v6743 + v6735)
  t292 = (v6753 + v3979)
  t293 = (v6795 + v6818)
  t294 = (v6820 + v6828)
  t295 = zext<?>(v6874)
  t296 = (v6882 - v6875)
  t297 = (v6932 * v6884)
  t298 = (v6875 + v6950)
  t299 = -(v7048)
  t300 = zext<?>(v7076)
  t301 = (v7079 | v6956)
  t302 = (v6956 + v7077)
  t303 = -(v7081)
  t304 = (v7096 + v7077)
  t305 = (v7104 + 0x1ff)
  t306 = concat(0x0, (((~(v7129) & ~(v7133)) == 1) ? 0x1 : 0x0))
  t307 = (v7112 & v7016)
  t308 = zext<?>(v7152)
  t309 = (v7153 << 0x22)
  t310 = (v7137 - v7048)
  t311 = (v7168 + v7161)
  t312 = (v6884 - v7184)
  t313 = zext<?>(v7254)
  t314 = zext<?>(v7257)
  t315 = zext<?>(v7265)
  t316 = zext<?>(v7268)
  t317 = zext<?>(v7276)
  t318 = zext<?>(v7285)
  t319 = zext<?>(v7288)
  t320 = zext<?>(v7296)
  t321 = zext<?>(v7305)
  t322 = zext<?>(v7308)
  t323 = zext<?>(v7317)
  t324 = (v7325 >> 0x1c)
  t325 = zext<?>(v7334)
  t326 = zext<?>(v7337)
  t327 = (v7345 >> 0x1b)
  t328 = zext<?>(v7354)
  t329 = concat(0x0, (((~(v7371) & ~(v7375)) == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v7387)
  t331 = zext<?>(v7398)
  t332 = zext<?>(v7407)
  t333 = (v7408 << 0x1c)
  t334 = (v7318 | v7418)
  t335 = zext<?>(v7432)
  t336 = zext<?>(v7440)
  t337 = (v7448 >> 0x38)
  t338 = (v7457 >> 0x37)
  t339 = concat(extract<63:8>(v7459), (extract<7:0>(v7459) & 0x94))
  t340 = zext<?>(v7473)
  t341 = concat(extract<63:8>(v7418), ((v7480 == 1) ? 0x1 : 0x0))
  t342 = concat(0x0, ((((~(v7371) & ~(v7375)) == 1) ? 0x1 : 0x0) & ((v7480 == 1) ? 0x1 : 0x0)))
  t343 = concat(extract<63:8>(v7418), (((~(v7493) & ~(v7497)) == 1) ? 0x1 : 0x0))
  t344 = concat(extract<63:8>(v7418), ((((~(v7493) & ~(v7497)) == 1) ? 0x1 : 0x0) | ((((~(v7371) & ~(v7375)) == 1) ? 0x1 : 0x0) & ((v7480 == 1) ? 0x1 : 0x0))))
  t345 = concat(extract<63:8>(v7418), (((((~(v7493) & ~(v7497)) == 1) ? 0x1 : 0x0) | ((((~(v7371) & ~(v7375)) == 1) ? 0x1 : 0x0) & ((v7480 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7459) & 0x94)))
  t346 = concat(extract<63:8>(v7450), (extract<7:0>(v7450) + zext<?>(v7517)))
  t347 = (v7555 & v7425)
  t348 = concat(extract<63:8>(v7450), ((extract<7:0>(v7450) + zext<?>(v7517)) - (((((~(v7493) & ~(v7497)) == 1) ? 0x1 : 0x0) | ((((~(v7371) & ~(v7375)) == 1) ? 0x1 : 0x0) & ((v7480 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7459) & 0x94))))
  t349 = concat(extract<63:8>(v7450), (((extract<7:0>(v7450) + zext<?>(v7517)) - (((((~(v7493) & ~(v7497)) == 1) ? 0x1 : 0x0) | ((((~(v7371) & ~(v7375)) == 1) ? 0x1 : 0x0) & ((v7480 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7459) & 0x94))) + 0x4a))
  t350 = zext<?>(v7581)
  t351 = (v7582 << 0x38)
  t352 = (v7557 | v7584)
  t353 = (v7598 * v7600)
  t354 = (v7600 - v7591)
  t355 = (v7614 * v7606)
  t356 = (v7591 + v7616)
  t357 = -(v7620)
  t358 = (v7606 - v7644)
  t359 = (v7660 & v7252)
  t360 = (v7662 + v7662)
  t361 = (v7677 + v7252)
  t362 = (v7679 - v7669)
  t363 = (v7602 - v7620)
  t364 = (v7777 & v7779)
  t365 = (v7687 & v7779)
  t366 = (v7795 >> 0x22)
  t367 = (v7252 >> 0x21)
  t368 = zext<?>(v7811)
  t369 = zext<?>(v7827)
  t370 = (v7689 & v7779)
  t371 = zext<?>(v7851)
  t372 = (v7836 - v7620)
  t373 = zext<?>(v7868)
  t374 = (v7869 << 0x22)
  t375 = (v7860 + v7877)
  t376 = (v7979 + 0x27)
  t377 = (v7981 & v7779)
  t378 = (v8007 - v8000)
  t379 = (v8009 + v8017)
  t380 = (v8019 * v6932)
  t381 = zext<?>(v8037)
  t382 = (v8038 << 0x22)
  t383 = (v8017 - v8021)
  t384 = (v8063 - v8000)
  t385 = (v7989 + v8065)
  t386 = (v8073 + v8053)
  t387 = (v8065 + v8025)
  t388 = (v8097 << 0x22)
  t389 = (v8089 + v8099)
  t390 = (v8055 + v8009)
  t391 = (v8021 + v8000)
  t392 = (v8182 + v8174)
  t393 = (v8215 + 0x8)
  t394 = (v8217 & v8225)
  t395 = zext<?>(v8244)
  t396 = (v8245 << 0x28)
  t397 = (v8253 | v8227)
  t398 = (v8267 * v8260)
  t399 = (v8273 * v8260)
  t400 = (v8269 - v8279)
  t401 = (v8297 + v8275)
  t402 = (v8325 * v8279)
  t403 = -(v8279)
  t404 = (v8279 >> 0x13)
  t405 = (v8423 + v8441)
  t406 = (v8601 >> 0x9)
  t407 = (v8631 - v8603)
  t408 = (v8641 * v8633)
  t409 = (v8603 + v8643)
  t410 = -(v8647)
  t411 = (v8633 - v8663)
  t412 = (v8441 - v8647)
  t413 = (v8750 | v5554)
  t414 = (v8757 | v5686)
  t415 = (v8764 | v5467)
  t416 = (v8812 * v8810)
  t417 = (v8818 + v8814)
  t418 = (v8820 * v3591)
  t419 = (v8882 - v8603)
  t420 = (v8875 * v8884)
  t421 = (v8892 + v8603)
  t422 = (v9051 + v5774)
  t423 = (v9075 + v9067)
  t424 = (v9321 + v6134)
  t425 = (v9361 + v9359)
  t426 = (v9411 + v9409)
  t427 = (v9554 + v6838)
  t428 = (v9570 + v9562)
  t429 = (v9784 * v9782)
  t430 = (v9790 >> 0x20)
  t431 = (v9799 >> 0x3c)
  t432 = zext<?>(v9810)
  t433 = (v9808 >> (zext<64>(extract<7:0>(v9801)) & 0x3f))
  t434 = (v9813 ^ v9786)
  t435 = (v9820 * v9782)
  t436 = (v9827 ^ v9780)
  t437 = (v9778 << 0x9)
  t438 = (v9838 | v9614)
  t439 = zext<?>(v9853)
  t440 = (v9792 >> (zext<64>(extract<7:0>(v9801)) & 0x3f))
  t441 = (v9786 ^ v9856)
  t442 = (v9863 * v9782)
  t443 = (v9870 ^ v9780)
  t444 = (v9881 * v9831)
  t445 = -(v9883)
  t446 = (v9899 * v9831)
  t447 = -(v9901)
  t448 = (v9917 * v9831)
  t449 = -(v9919)
  t450 = (v9935 * v9831)
  t451 = -(v9937)
  t452 = (v9953 * v9874)
  t453 = (v9959 ^ v9780)
  t454 = (v9961 ^ v9955)
  t455 = (v9975 * v9831)
  t456 = (v9981 - v9977)
  t457 = extract<63:56>(v2059)
  t458 = extract<55:48>(v2059)
  t459 = extract<47:40>(v2059)
  t460 = extract<39:32>(v2059)
  t461 = extract<31:24>(v2059)
  t462 = extract<23:16>(v2059)
  t463 = extract<15:8>(v2059)
  t464 = extract<63:56>(v2050)
  t465 = extract<55:48>(v2050)
  t466 = extract<47:40>(v2050)
  t467 = extract<39:32>(v2050)
  t468 = extract<31:24>(v2050)
  t469 = extract<23:16>(v2050)
  t470 = extract<15:8>(v2050)
  t471 = extract<63:56>(v2056)
  t472 = extract<55:48>(v2056)
  t473 = extract<47:40>(v2056)
  t474 = extract<39:32>(v2056)
  t475 = extract<31:24>(v2056)
  t476 = extract<23:16>(v2056)
  t477 = extract<15:8>(v2056)
  t478 = extract<63:56>(v2048)
  t479 = extract<55:48>(v2048)
  t480 = extract<47:40>(v2048)
  t481 = extract<39:32>(v2048)
  t482 = extract<31:24>(v2048)
  t483 = extract<23:16>(v2048)
  t484 = extract<15:8>(v2048)
  t485 = extract<63:56>(v2049)
  t486 = extract<55:48>(v2049)
  t487 = extract<47:40>(v2049)
  t488 = extract<39:32>(v2049)
  t489 = extract<31:24>(v2049)
  t490 = extract<23:16>(v2049)
  t491 = extract<15:8>(v2049)
  t492 = extract<63:56>(v2055)
  t493 = extract<55:48>(v2055)
  t494 = extract<47:40>(v2055)
  t495 = extract<39:32>(v2055)
  t496 = extract<31:24>(v2055)
  t497 = extract<23:16>(v2055)
  t498 = extract<15:8>(v2055)
  t499 = extract<63:56>(v2054)
  t500 = extract<55:48>(v2054)
  t501 = extract<47:40>(v2054)
  t502 = extract<39:32>(v2054)
  t503 = extract<31:24>(v2054)
  t504 = extract<23:16>(v2054)
  t505 = extract<15:8>(v2054)
  t506 = extract<63:56>(v2051)
  t507 = extract<55:48>(v2051)
  t508 = extract<47:40>(v2051)
  t509 = extract<39:32>(v2051)
  t510 = extract<31:24>(v2051)
  t511 = extract<23:16>(v2051)
  t512 = extract<15:8>(v2051)
  t513 = extract<63:56>(v2247)
  t514 = extract<55:48>(v2247)
  t515 = extract<47:40>(v2247)
  t516 = extract<39:32>(v2247)
  t517 = extract<31:24>(v2247)
  t518 = extract<23:16>(v2247)
  t519 = extract<15:8>(v2247)
  t520 = extract<63:56>(v2058)
  t521 = extract<55:48>(v2058)
  t522 = extract<47:40>(v2058)
  t523 = extract<39:32>(v2058)
  t524 = extract<31:24>(v2058)
  t525 = extract<23:16>(v2058)
  t526 = extract<15:8>(v2058)
  t527 = extract<63:56>(v2053)
  t528 = extract<55:48>(v2053)
  t529 = extract<47:40>(v2053)
  t530 = extract<39:32>(v2053)
  t531 = extract<31:24>(v2053)
  t532 = extract<23:16>(v2053)
  t533 = extract<15:8>(v2053)
  t534 = extract<63:56>(v2057)
  t535 = extract<55:48>(v2057)
  t536 = extract<47:40>(v2057)
  t537 = extract<39:32>(v2057)
  t538 = extract<31:24>(v2057)
  t539 = extract<23:16>(v2057)
  t540 = extract<15:8>(v2057)
  t541 = extract<63:56>(v2792)
  t542 = extract<55:48>(v2792)
  t543 = extract<47:40>(v2792)
  t544 = extract<39:32>(v2792)
  t545 = extract<31:24>(v2792)
  t546 = extract<23:16>(v2792)
  t547 = extract<15:8>(v2792)
  t548 = extract<63:56>(v3233)
  t549 = extract<55:48>(v3233)
  t550 = extract<47:40>(v3233)
  t551 = extract<39:32>(v3233)
  t552 = extract<31:24>(v3233)
  t553 = extract<23:16>(v3233)
  t554 = extract<15:8>(v3233)
  t555 = extract<63:56>(v3414)
  t556 = extract<55:48>(v3414)
  t557 = extract<47:40>(v3414)
  t558 = extract<39:32>(v3414)
  t559 = extract<31:24>(v3414)
  t560 = extract<23:16>(v3414)
  t561 = extract<15:8>(v3414)
  t562 = extract<63:56>(v3072)
  t563 = extract<55:48>(v3072)
  t564 = extract<47:40>(v3072)
  t565 = extract<39:32>(v3072)
  t566 = extract<31:24>(v3072)
  t567 = extract<23:16>(v3072)
  t568 = extract<15:8>(v3072)
  t569 = extract<63:56>(v3639)
  t570 = extract<55:48>(v3639)
  t571 = extract<47:40>(v3639)
  t572 = extract<39:32>(v3639)
  t573 = extract<31:24>(v3639)
  t574 = extract<23:16>(v3639)
  t575 = extract<15:8>(v3639)
  t576 = (v3632 - v3612)
  t577 = ((0x45224 + extract<31:0>(v3639)) + zext<?>(v3666))
  t578 = extract<63:56>(v3742)
  t579 = extract<55:48>(v3742)
  t580 = extract<47:40>(v3742)
  t581 = extract<39:32>(v3742)
  t582 = extract<31:24>(v3742)
  t583 = extract<23:16>(v3742)
  t584 = extract<15:8>(v3742)
  t585 = (v3958 - v3965)
  t586 = extract<63:56>(v3992)
  t587 = extract<55:48>(v3992)
  t588 = extract<47:40>(v3992)
  t589 = extract<39:32>(v3992)
  t590 = extract<31:24>(v3992)
  t591 = extract<23:16>(v3992)
  t592 = extract<15:8>(v3992)
  t593 = extract<63:56>(v4005)
  t594 = extract<55:48>(v4005)
  t595 = extract<47:40>(v4005)
  t596 = extract<39:32>(v4005)
  t597 = extract<31:24>(v4005)
  t598 = extract<23:16>(v4005)
  t599 = extract<15:8>(v4005)
  t600 = extract<63:56>(v4018)
  t601 = extract<55:48>(v4018)
  t602 = extract<47:40>(v4018)
  t603 = extract<39:32>(v4018)
  t604 = extract<31:24>(v4018)
  t605 = extract<23:16>(v4018)
  t606 = extract<15:8>(v4018)
  t607 = extract<63:56>(v4031)
  t608 = extract<55:48>(v4031)
  t609 = extract<47:40>(v4031)
  t610 = extract<39:32>(v4031)
  t611 = extract<31:24>(v4031)
  t612 = extract<23:16>(v4031)
  t613 = extract<15:8>(v4031)
  t614 = extract<63:56>(v4046)
  t615 = extract<55:48>(v4046)
  t616 = extract<47:40>(v4046)
  t617 = extract<39:32>(v4046)
  t618 = extract<31:24>(v4046)
  t619 = extract<23:16>(v4046)
  t620 = extract<15:8>(v4046)
  t621 = extract<63:56>(v4059)
  t622 = extract<55:48>(v4059)
  t623 = extract<47:40>(v4059)
  t624 = extract<39:32>(v4059)
  t625 = extract<31:24>(v4059)
  t626 = extract<23:16>(v4059)
  t627 = extract<15:8>(v4059)
  t628 = (extract<31:0>(v4076) & extract<31:0>(v3905))
  t629 = extract<63:56>(v4079)
  t630 = extract<55:48>(v4079)
  t631 = extract<47:40>(v4079)
  t632 = extract<39:32>(v4079)
  t633 = extract<31:24>(v4078)
  t634 = extract<23:16>(v4078)
  t635 = extract<15:8>(v4078)
  t636 = (extract<31:0>(v4169) - 0x7fffffff)
  t637 = extract<31:0>(v4153)
  t638 = ((v4184 + 0xffffffff) + zext<?>(v4178))
  t639 = extract<63:56>((v3435 - v4203))
  t640 = extract<55:48>((v3435 - v4203))
  t641 = extract<47:40>((v3435 - v4203))
  t642 = extract<39:32>((v3435 - v4203))
  t643 = extract<31:24>((v3435 - v4203))
  t644 = extract<23:16>((v3435 - v4203))
  t645 = extract<15:8>((v3435 - v4203))
  t646 = (v4284 - v4132)
  t647 = (v4299 + zext<?>(v4293))
  t648 = ((v4302 + 0xffffffff) + 0x1)
  t649 = (v4346 - v4284)
  t650 = (v4319 + zext<?>(v4355))
  t651 = (v4363 >> 0x1d)
  t652 = (v4372 & 0x1)
  t653 = extract<63:56>(v4390)
  t654 = extract<55:48>(v4390)
  t655 = extract<47:40>(v4390)
  t656 = extract<39:32>(v4390)
  t657 = extract<31:24>(v4390)
  t658 = extract<23:16>(v4390)
  t659 = extract<15:8>(v4390)
  t660 = extract<63:56>(v4416)
  t661 = extract<55:48>(v4416)
  t662 = extract<47:40>(v4416)
  t663 = extract<39:32>(v4416)
  t664 = extract<31:24>(v4416)
  t665 = extract<23:16>(v4416)
  t666 = extract<15:8>(v4416)
  t667 = extract<63:56>(v4435)
  t668 = extract<55:48>(v4435)
  t669 = extract<47:40>(v4435)
  t670 = extract<39:32>(v4435)
  t671 = extract<31:24>(v4435)
  t672 = extract<23:16>(v4435)
  t673 = extract<15:8>(v4435)
  t674 = (v4409 - v4435)
  t675 = (v4409 - 0x1)
  t676 = (0xffffffff + zext<?>(v4483))
  t677 = (v4489 - extract<31:0>(v4153))
  t678 = extract<63:56>(v4499)
  t679 = extract<55:48>(v4499)
  t680 = extract<47:40>(v4499)
  t681 = extract<39:32>(v4499)
  t682 = extract<31:24>(v4498)
  t683 = extract<23:16>(v4498)
  t684 = extract<15:8>(v4498)
  t685 = extract<31:0>((v4499 + v4468))
  t686 = extract<63:56>(v4519)
  t687 = extract<55:48>(v4519)
  t688 = extract<47:40>(v4519)
  t689 = extract<39:32>(v4519)
  t690 = extract<31:24>((v4499 + v4468))
  t691 = extract<23:16>((v4499 + v4468))
  t692 = extract<15:8>((v4499 + v4468))
  t693 = (v4518 >> 0x1d)
  t694 = (v4534 & 0x1)
  t695 = ((extract<7:0>(v4542) & (((v4853 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4542) & extract<7:0>(v4380)) ^ extract<7:0>(v4380))))) ^ (((v4853 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4542) & extract<7:0>(v4380)) ^ extract<7:0>(v4380)))))
  t696 = zext<?>(v4880)
  t697 = extract<63:56>(v4882)
  t698 = extract<55:48>(v4882)
  t699 = extract<47:40>(v4882)
  t700 = extract<39:32>(v4882)
  t701 = extract<31:24>(v4881)
  t702 = extract<23:16>(v4881)
  t703 = extract<15:8>(v4881)
  t704 = (v5258 - v5265)
  t705 = (extract<31:0>(v5277) & extract<31:0>(v5205))
  t706 = extract<63:56>(v5280)
  t707 = extract<55:48>(v5280)
  t708 = extract<47:40>(v5280)
  t709 = extract<39:32>(v5280)
  t710 = extract<31:24>(v5279)
  t711 = extract<23:16>(v5279)
  t712 = extract<15:8>(v5279)
  t713 = (v5655 - v5662)
  t714 = extract<63:56>(v5774)
  t715 = extract<55:48>(v5774)
  t716 = extract<47:40>(v5774)
  t717 = extract<39:32>(v5774)
  t718 = extract<31:24>(v5774)
  t719 = extract<23:16>(v5774)
  t720 = extract<15:8>(v5774)
  t721 = extract<63:56>(v5792)
  t722 = extract<55:48>(v5792)
  t723 = extract<47:40>(v5792)
  t724 = extract<39:32>(v5792)
  t725 = extract<31:24>(v5792)
  t726 = extract<23:16>(v5792)
  t727 = extract<15:8>(v5792)
  t728 = extract<63:56>(v5937)
  t729 = extract<55:48>(v5937)
  t730 = extract<47:40>(v5937)
  t731 = extract<39:32>(v5937)
  t732 = extract<31:24>(v5937)
  t733 = extract<23:16>(v5937)
  t734 = extract<15:8>(v5937)
  t735 = extract<63:56>(v5959)
  t736 = extract<55:48>(v5959)
  t737 = extract<47:40>(v5959)
  t738 = extract<39:32>(v5959)
  t739 = extract<31:24>(v5959)
  t740 = extract<23:16>(v5959)
  t741 = extract<15:8>(v5959)
  t742 = extract<63:56>(v6134)
  t743 = extract<55:48>(v6134)
  t744 = extract<47:40>(v6134)
  t745 = extract<39:32>(v6134)
  t746 = extract<31:24>(v6134)
  t747 = extract<23:16>(v6134)
  t748 = extract<15:8>(v6134)
  t749 = (v6576 - v6583)
  t750 = extract<63:56>(v6683)
  t751 = extract<55:48>(v6683)
  t752 = extract<47:40>(v6683)
  t753 = extract<39:32>(v6683)
  t754 = extract<31:24>(v6683)
  t755 = extract<23:16>(v6683)
  t756 = extract<15:8>(v6683)
  t757 = extract<63:56>(v6838)
  t758 = extract<55:48>(v6838)
  t759 = extract<47:40>(v6838)
  t760 = extract<39:32>(v6838)
  t761 = extract<31:24>(v6838)
  t762 = extract<23:16>(v6838)
  t763 = extract<15:8>(v6838)
  t764 = (0x1ff & extract<31:0>(v4059))
  t765 = extract<63:56>(v6905)
  t766 = extract<55:48>(v6905)
  t767 = extract<47:40>(v6905)
  t768 = extract<39:32>(v6905)
  t769 = extract<63:56>(v6932)
  t770 = extract<55:48>(v6932)
  t771 = extract<47:40>(v6932)
  t772 = extract<39:32>(v6932)
  t773 = extract<31:0>(v2792)
  t774 = (v7077 - v7088)
  t775 = (v7088 - v7137)
  t776 = (extract<31:0>(v7135) - zext<?>(v7146))
  t777 = extract<31:0>(v7252)
  t778 = (v7254 & 0xfffffff)
  t779 = (v7265 & 0x79de619)
  t780 = (v7268 + v7268)
  t781 = extract<31:0>((0xf9de619 + v7252))
  t782 = (v7285 & 0xfffffff)
  t783 = -(v7276)
  t784 = extract<31:0>((v7252 + v7297))
  t785 = (v7305 + 0xf9de619)
  t786 = (v7308 & 0xfffffff)
  t787 = extract<31:0>(v7327)
  t788 = (v7334 & 0xfffffff)
  t789 = (extract<31:0>(v7347) & 0x2c85575)
  t790 = (v7317 - v7288)
  t791 = (v7288 - v7257)
  t792 = ((extract<31:0>(v7327) + 0x1642aba) + zext<?>(v7381))
  t793 = (v7387 - v7354)
  t794 = (v7398 - extract<31:0>(v7377))
  t795 = (v7407 & 0xfffffff)
  t796 = (v7387 & 0xfffffff)
  t797 = (v7354 + extract<31:0>(v7377))
  t798 = (v7432 - v7440)
  t799 = (v7440 - v7337)
  t800 = extract<63:56>(v7242)
  t801 = extract<55:48>(v7242)
  t802 = extract<47:40>(v7242)
  t803 = extract<39:32>(v7242)
  t804 = extract<31:24>(v7242)
  t805 = extract<23:16>(v7242)
  t806 = extract<15:8>(v7242)
  t807 = (((extract<7:0>(v7450) + zext<?>(v7517)) - (((((~(v7493) & ~(v7497)) == 1) ? 0x1 : 0x0) | ((((~(v7371) & ~(v7375)) == 1) ? 0x1 : 0x0) & ((v7480 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7459) & 0x94))) + 0x4a)
  t808 = zext<?>(v7580)
  t809 = (extract<31:0>(v7804) & 0x250b2155)
  t810 = (v7788 - v7781)
  t811 = (extract<31:0>(v7797) + zext<?>(v7821))
  t812 = (v7788 - v7836)
  t813 = (v7827 - (v7811 + zext<?>(v7845)))
  t814 = (v7851 + 0x128590aa)
  t815 = extract<63:56>(v7958)
  t816 = extract<55:48>(v7958)
  t817 = extract<47:40>(v7958)
  t818 = extract<39:32>(v7958)
  t819 = extract<31:24>(v7958)
  t820 = extract<23:16>(v7958)
  t821 = extract<15:8>(v7958)
  t822 = (v7989 - v8025)
  t823 = ((v4498 + concat(v4475, v4476, v4477, v4478)) + zext<?>(v8029))
  t824 = extract<63:56>(v8196)
  t825 = extract<55:48>(v8196)
  t826 = extract<47:40>(v8196)
  t827 = extract<39:32>(v8196)
  t828 = extract<31:24>(v8196)
  t829 = extract<23:16>(v8196)
  t830 = extract<15:8>(v8196)
  t831 = (v8227 - 0x8)
  t832 = (extract<31:0>(v8242) + zext<?>(v8236))
  t833 = extract<63:56>(v8610)
  t834 = extract<55:48>(v8610)
  t835 = extract<47:40>(v8610)
  t836 = extract<39:32>(v8610)
  t837 = extract<31:24>(v8610)
  t838 = extract<23:16>(v8610)
  t839 = extract<15:8>(v8610)
  t840 = extract<63:56>(v8727)
  t841 = extract<55:48>(v8727)
  t842 = extract<47:40>(v8727)
  t843 = extract<39:32>(v8727)
  t844 = extract<31:24>(v8727)
  t845 = extract<23:16>(v8727)
  t846 = extract<15:8>(v8727)
  t847 = extract<63:56>(v8828)
  t848 = extract<55:48>(v8828)
  t849 = extract<47:40>(v8828)
  t850 = extract<39:32>(v8828)
  t851 = extract<31:24>(v8828)
  t852 = extract<23:16>(v8828)
  t853 = extract<15:8>(v8828)
  t854 = extract<63:56>(v8896)
  t855 = extract<55:48>(v8896)
  t856 = extract<47:40>(v8896)
  t857 = extract<39:32>(v8896)
  t858 = extract<31:24>(v8896)
  t859 = extract<23:16>(v8896)
  t860 = extract<15:8>(v8896)
  t861 = extract<63:56>(v9630)
  t862 = extract<55:48>(v9630)
  t863 = extract<47:40>(v9630)
  t864 = extract<39:32>(v9630)
  t865 = extract<31:24>(v9630)
  t866 = extract<23:16>(v9630)
  t867 = extract<15:8>(v9630)
  t868 = extract<63:56>(v9634)
  t869 = extract<55:48>(v9634)
  t870 = extract<47:40>(v9634)
  t871 = extract<39:32>(v9634)
  t872 = extract<31:24>(v9634)
  t873 = extract<23:16>(v9634)
  t874 = extract<15:8>(v9634)
  t875 = extract<63:56>(v9654)
  t876 = extract<55:48>(v9654)
  t877 = extract<47:40>(v9654)
  t878 = extract<39:32>(v9654)
  t879 = extract<31:24>(v9654)
  t880 = extract<23:16>(v9654)
  t881 = extract<15:8>(v9654)
  t882 = extract<63:56>(v9644)
  t883 = extract<55:48>(v9644)
  t884 = extract<47:40>(v9644)
  t885 = extract<39:32>(v9644)
  t886 = extract<31:24>(v9644)
  t887 = extract<23:16>(v9644)
  t888 = extract<15:8>(v9644)
  t889 = extract<63:56>(v9650)
  t890 = extract<55:48>(v9650)
  t891 = extract<47:40>(v9650)
  t892 = extract<39:32>(v9650)
  t893 = extract<31:24>(v9650)
  t894 = extract<23:16>(v9650)
  t895 = extract<15:8>(v9650)
  t896 = extract<63:56>(v9608)
  t897 = extract<55:48>(v9608)
  t898 = extract<47:40>(v9608)
  t899 = extract<39:32>(v9608)
  t900 = extract<31:24>(v9608)
  t901 = extract<23:16>(v9608)
  t902 = extract<15:8>(v9608)
  t903 = extract<63:56>(v9642)
  t904 = extract<55:48>(v9642)
  t905 = extract<47:40>(v9642)
  t906 = extract<39:32>(v9642)
  t907 = extract<31:24>(v9642)
  t908 = extract<23:16>(v9642)
  t909 = extract<15:8>(v9642)
  t910 = extract<31:0>(v9801)
  t911 = extract<7:0>(v9977)
  t912 = (0x2 * extract<7:0>(v9977))
  t913 = (0x3 * extract<7:0>(v9977))
  t914 = (0x4 * extract<7:0>(v9977))
  t915 = (0x5 * extract<7:0>(v9977))
  t916 = (0x6 * extract<7:0>(v9977))
  t917 = (0x7 * extract<7:0>(v9977))
  t918 = (0x8 * extract<7:0>(v9977))
  t919 = (0x9 * extract<7:0>(v9977))
  t920 = (0xa * extract<7:0>(v9977))
  t921 = (0xb * extract<7:0>(v9977))
  t922 = (0xc * extract<7:0>(v9977))
  t923 = (0xd * extract<7:0>(v9977))
  t924 = (0xe * extract<7:0>(v9977))
  t925 = (0xf * extract<7:0>(v9977))
  t926 = (0x10 * extract<7:0>(v9977))
  t927 = (0x11 * extract<7:0>(v9977))
  t928 = (0x12 * extract<7:0>(v9977))
  t929 = (0x13 * extract<7:0>(v9977))
  t930 = (0x14 * extract<7:0>(v9977))
  t931 = (0x15 * extract<7:0>(v9977))
  t932 = (0x16 * extract<7:0>(v9977))
  t933 = (0x17 * extract<7:0>(v9977))
  t934 = (0x18 * extract<7:0>(v9977))
  t935 = (0x19 * extract<7:0>(v9977))
  t936 = (0x1a * extract<7:0>(v9977))
  t937 = (0x1b * extract<7:0>(v9977))
  t938 = (0x1c * extract<7:0>(v9977))
  t939 = (0x1d * extract<7:0>(v9977))
  t940 = (0x1e * extract<7:0>(v9977))
  t941 = (0x1f * extract<7:0>(v9977))
  t942 = (0x20 * extract<7:0>(v9977))
  t943 = (0x21 * extract<7:0>(v9977))
  t944 = (0x22 * extract<7:0>(v9977))
  t945 = (0x23 * extract<7:0>(v9977))
  t946 = (0x24 * extract<7:0>(v9977))
  t947 = (0x25 * extract<7:0>(v9977))
  t948 = (0x26 * extract<7:0>(v9977))
  t949 = (0x27 * extract<7:0>(v9977))
  t950 = (0x28 * extract<7:0>(v9977))
  t951 = (0x29 * extract<7:0>(v9977))
  t952 = (0x2a * extract<7:0>(v9977))
  t953 = (0x2b * extract<7:0>(v9977))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814e76e3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810be0f6: mov rbp, rsp
    rbp = v2770;

    // 0x1810be100: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x1810be108: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1810be141: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1810be168: mov rsi, rcx
    rsi = v2871;

    // 0x1810be16b: mov r8, rcx
    r8 = v2871;

    // 0x1810be16e: xor rsi, rdx
    rsi = v2875;

    // 0x1810be175: mov rcx, rsi
    rcx = v2888;

    // 0x1810be17c: mov rax, rsi
    rax = v2888;

    // 0x1810be193: mov rdi, r8
    rdi = v2879;

    // 0x1810be196: xor rdi, rsi
    rdi = v2924;

    // 0x1810be19d: mov rcx, rdi
    rcx = v2935;

    // 0x1810be1a4: mov r11, rdi
    r11 = v2935;

    // 0x1810be1bc: mov r14, r11
    r14 = v2975;

    // 0x1810be1d6: mov rsi, r8
    rsi = v2879;

    // 0x1810be1e0: xor rsi, rax
    rsi = v2997;

    // 0x1810be1e7: mov rcx, rsi
    rcx = v3019;

    // 0x1810be1ee: mov rdi, rsi
    rdi = v3019;

    // 0x1810be209: mov rsi, r9
    rsi = v2792;

    // 0x1810be213: imul r15, r9
    r15 = t1;

    // 0x1810be239: imul r9, rsi
    r9 = t2;

    // 0x1810be23f: or rcx, rdx
    rcx = v2990;

    // 0x1810be250: mov rdi, r8
    rdi = v2879;

    // 0x1810be253: xor rdi, rdx
    rdi = v3129;

    // 0x1810be25a: mov rcx, rdi
    rcx = v3140;

    // 0x1810be261: mov r8, rdi
    r8 = v3140;

    // 0x1810be294: add rcx, r9
    rcx = t3;

    // 0x1810be297: imul rcx, rdi
    rcx = v3210;

    // 0x1810be29f: lea r14, [rcx + r15]
    r14 = t4;

    // 0x1810be2ae: sub r14, r13
    r14 = t5;

    // 0x1810be2d5: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1810be2da: mov r8, rax
    r8 = v3288;

    // 0x1810be2ea: sub r8, r14
    r8 = v3311;

    // 0x1810be2fa: add r9, r13
    r9 = t6;

    // 0x1810be2fd: sub r9, rcx
    r9 = t7;

    // 0x1810be322: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2813;

    // 0x1810be32d: or rcx, rsi
    rcx = v3394;

    // 0x1810be330: imul r9, rcx
    r9 = v3345;

    // 0x1810be351: lea r8, [rdx + r10]
    r8 = v3435;

    // 0x1810be355: imul r8, rdi
    r8 = v3437;

    // 0x1810be359: add rdx, r13
    rdx = v3246;

    // 0x1810be35c: mov r9, r13
    r9 = v3246;

    // 0x1810be362: imul rdx, rcx
    rdx = v3453;

    // 0x1810be377: mov rdx, rax
    rdx = v3288;

    // 0x1810be3af: mov rdi, r11
    rdi = v3329;

    // 0x1810be3b6: add r8, qword ptr [rbp - 0x90]
    r8 = v3439;

    // 0x1810be3c1: mov r8, r10
    r8 = v3435;

    // 0x1810be3c7: mov rsi, r9
    rsi = v3451;

    // 0x1810be3e7: mov rcx, r13
    rcx = v3604;

    // 0x1810be3f4: lea rdx, [r15 + r13]
    rdx = t8;

    // 0x1810be3f8: and rdx, rax
    rdx = t9;

    // 0x1810be3fb: shr r15, 0x28
    r15 = t10;

    // 0x1810be40d: adc r13d, r15d
    r13 = t11;

    // 0x1810be410: shl r13, 0x28
    r13 = t12;

    // 0x1810be414: or r13, rdx
    r13 = t13;

    // 0x1810be421: mov r10, r13
    r10 = v3688;

    // 0x1810be424: xor r10, r9
    r10 = t14;

    // 0x1810be427: imul r10, r9
    r10 = t15;

    // 0x1810be42b: mov rcx, r10
    rcx = v3706;

    // 0x1810be42e: shr rcx, 0x3c
    rcx = t16;

    // 0x1810be432: mov rax, r10
    rax = v3706;

    // 0x1810be435: shr rax, 0x20
    rax = t17;

    // 0x1810be439: shr rax, cl
    rax = t18;

    // 0x1810be43c: xor rax, r10
    rax = t19;

    // 0x1810be43f: imul rax, r9
    rax = t20;

    // 0x1810be44d: mov r10, r13
    r10 = v3688;

    // 0x1810be450: xor r10, r9
    r10 = t21;

    // 0x1810be453: imul r10, r9
    r10 = t22;

    // 0x1810be457: mov rcx, r10
    rcx = v3757;

    // 0x1810be45a: shr rcx, 0x3c
    rcx = t23;

    // 0x1810be45e: mov r11, r10
    r11 = v3757;

    // 0x1810be461: shr r11, 0x20
    r11 = t24;

    // 0x1810be465: shr r11, cl
    r11 = t25;

    // 0x1810be468: xor r11, r10
    r11 = t26;

    // 0x1810be46b: imul r11, r9
    r11 = t27;

    // 0x1810be46f: xor r11, rax
    r11 = t28;

    // 0x1810be47c: xor r9, r11
    r9 = t29;

    // 0x1810be489: mov r11, r13
    r11 = v3688;

    // 0x1810be48c: xor r11, r10
    r11 = t30;

    // 0x1810be48f: imul r11, r10
    r11 = t31;

    // 0x1810be493: mov rcx, r11
    rcx = v3824;

    // 0x1810be496: shr rcx, 0x3c
    rcx = t32;

    // 0x1810be49a: mov rbx, r11
    rbx = v3824;

    // 0x1810be49d: shr rbx, 0x20
    rbx = t33;

    // 0x1810be4a1: shr rbx, cl
    rbx = t34;

    // 0x1810be4a4: xor rbx, r11
    rbx = t35;

    // 0x1810be4a7: imul rbx, r10
    rbx = t36;

    // 0x1810be4ab: xor rbx, rax
    rbx = t37;

    // 0x1810be4bc: xor rcx, rbx
    rcx = t38;

    // 0x1810be4c1: or rcx, r9
    rcx = t39;

    // 0x1810be4c4: sete bl
    rbx = t40;

    // 0x1810be4d1: mov r10, r13
    r10 = v3688;

    // 0x1810be4d4: xor r10, r9
    r10 = t41;

    // 0x1810be4d7: imul r10, r9
    r10 = t42;

    // 0x1810be4db: mov rcx, r10
    rcx = v3918;

    // 0x1810be4de: shr rcx, 0x3c
    rcx = t43;

    // 0x1810be4e2: mov r11, r10
    r11 = v3918;

    // 0x1810be4e5: shr r11, 0x20
    r11 = t44;

    // 0x1810be4e9: shr r11, cl
    r11 = t45;

    // 0x1810be4ec: xor r11, r10
    r11 = t46;

    // 0x1810be4ef: imul r11, r9
    r11 = t47;

    // 0x1810be4f3: xor r11, rax
    r11 = t48;

    // 0x1810be503: mov rdx, rsi
    rdx = v3589;

    // 0x1810be506: lea rcx, [r14 + rsi]
    rcx = v3589;

    // 0x1810be50a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810be515: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1810be521: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1810be52d: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1810be539: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1810be548: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1810be550: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1810be55f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1810be577: sete cl
    rcx = t49;

    // 0x1810be57a: and ecx, ebx
    rcx = t50;

    // 0x1810be580: mov rax, qword ptr [rbp - 8]
    rax = v3516;

    // 0x1810be584: imul rax, rcx
    rax = t51;

    // 0x1810be588: add rax, r8
    rax = t52;

    // 0x1810be59e: mov rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x1810be5a5: mov rdi, rax
    rdi = v4128;

    // 0x1810be5a8: and rdi, r14
    rdi = t53;

    // 0x1810be5b5: add r9, rax
    r9 = t54;

    // 0x1810be5b8: mov rcx, rax
    rcx = v4128;

    // 0x1810be5bb: mov rbx, rax
    rbx = v4128;

    // 0x1810be5be: shr rcx, 0x22
    rcx = t55;

    // 0x1810be5c2: and r9, r14
    r9 = t56;

    // 0x1810be5c5: mov r8, r9
    r8 = v4160;

    // 0x1810be5c8: shr r8, 3
    r8 = t57;

    // 0x1810be5d3: mov r8d, ecx
    r8 = t58;

    // 0x1810be5d6: adc r8d, -1
    r8 = t59;

    // 0x1810be5da: shl r8, 0x22
    r8 = t60;

    // 0x1810be5de: or r8, r9
    r8 = t61;

    // 0x1810be5e5: sub r8, rdx
    r8 = t62;

    // 0x1810be5e8: mov rdx, r10
    rdx = v4072;

    // 0x1810be5eb: mov r15, r10
    r15 = v4072;

    // 0x1810be5f8: mov r11, rax
    r11 = v4128;

    // 0x1810be5fb: sub r11, rdx
    r11 = v4261;

    // 0x1810be605: mov r9, r11
    r9 = v4263;

    // 0x1810be608: and r9, r14
    r9 = t63;

    // 0x1810be60e: mov eax, ecx
    rax = t64;

    // 0x1810be610: adc eax, 0
    rax = t65;

    // 0x1810be617: adc eax, -1
    rax = t66;

    // 0x1810be61a: sub eax, r15d
    rax = t66;

    // 0x1810be61d: add r11, 0x1000
    r11 = t67;

    // 0x1810be624: mov r10, r14
    r10 = v4126;

    // 0x1810be627: and r11, r14
    r11 = t68;

    // 0x1810be62d: mov r14d, eax
    r14 = t66;

    // 0x1810be630: adc r14d, 0
    r14 = t69;

    // 0x1810be634: shr r14d, 0x1d
    r14 = t70;

    // 0x1810be638: and r14d, 1
    r14 = t71;

    // 0x1810be63c: mov r11, rbx
    r11 = v4151;

    // 0x1810be63f: neg r11
    r11 = t72;

    // 0x1810be649: and r11, r10
    r11 = t73;

    // 0x1810be64c: sub rdx, rbx
    rdx = t74;

    // 0x1810be656: and rdx, r10
    rdx = t75;

    // 0x1810be666: seta r10b
    r10 = t76;

    // 0x1810be675: adc r15d, -1
    r15 = t77;

    // 0x1810be679: sub r15d, ecx
    r15 = t78;

    // 0x1810be683: lea ecx, [r15 + r10]
    rcx = t79;

    // 0x1810be68e: mov r11d, ecx
    r11 = t79;

    // 0x1810be691: shr r11d, 0x1d
    r11 = t80;

    // 0x1810be695: and r11d, 1
    r11 = t81;

    // 0x1810be699: mov ebx, r11d
    rbx = t81;

    // 0x1810be69c: and bl, r14b
    rbx = t82;

    // 0x1810be69f: xor bl, r14b
    rbx = t83;

    // 0x1810be6a2: shl rax, 0x22
    rax = t84;

    // 0x1810be6a6: or rax, r9
    rax = t85;

    // 0x1810be6b3: mov r15, rax
    r15 = v4573;

    // 0x1810be6b6: xor r15, r14
    r15 = t86;

    // 0x1810be6b9: imul r15, r14
    r15 = t87;

    // 0x1810be6bd: mov rcx, r15
    rcx = v4591;

    // 0x1810be6c0: shr rcx, 0x3c
    rcx = t88;

    // 0x1810be6c4: mov r9, r15
    r9 = v4591;

    // 0x1810be6c7: shr r9, 0x20
    r9 = t89;

    // 0x1810be6cb: shr r9, cl
    r9 = t90;

    // 0x1810be6ce: xor r9, r15
    r9 = t91;

    // 0x1810be6df: mov rdi, rax
    rdi = v4573;

    // 0x1810be6e2: xor rdi, r12
    rdi = t92;

    // 0x1810be6e5: imul rdi, r12
    rdi = t93;

    // 0x1810be6e9: mov rcx, rdi
    rcx = v4649;

    // 0x1810be6ec: shr rcx, 0x3c
    rcx = t94;

    // 0x1810be6f0: mov r15, rdi
    r15 = v4649;

    // 0x1810be6f3: shr r15, 0x20
    r15 = t95;

    // 0x1810be6f7: shr r15, cl
    r15 = t96;

    // 0x1810be6fa: imul r9, r14
    r9 = t97;

    // 0x1810be6fe: xor r15, rdi
    r15 = t98;

    // 0x1810be701: imul r15, r12
    r15 = t99;

    // 0x1810be705: xor r15, r9
    r15 = t100;

    // 0x1810be712: mov r14, rax
    r14 = v4573;

    // 0x1810be715: xor r14, rdi
    r14 = t101;

    // 0x1810be718: imul r14, rdi
    r14 = t102;

    // 0x1810be71c: mov rcx, r14
    rcx = v4711;

    // 0x1810be71f: shr rcx, 0x3c
    rcx = t103;

    // 0x1810be723: mov r12, r14
    r12 = v4711;

    // 0x1810be726: shr r12, 0x20
    r12 = t104;

    // 0x1810be72a: shr r12, cl
    r12 = t105;

    // 0x1810be737: xor rcx, r15
    rcx = t106;

    // 0x1810be73a: xor r12, r14
    r12 = t107;

    // 0x1810be73d: imul r12, rdi
    r12 = t108;

    // 0x1810be741: xor r12, r9
    r12 = t109;

    // 0x1810be74e: xor rdi, r12
    rdi = t110;

    // 0x1810be751: or rdi, rcx
    rdi = t111;

    // 0x1810be75e: xor rax, r14
    rax = t112;

    // 0x1810be761: imul rax, r14
    rax = t113;

    // 0x1810be765: mov rcx, rax
    rcx = v4792;

    // 0x1810be768: shr rcx, 0x3c
    rcx = t114;

    // 0x1810be76c: mov r15, rax
    r15 = v4792;

    // 0x1810be76f: shr r15, 0x20
    r15 = t115;

    // 0x1810be773: shr r15, cl
    r15 = t116;

    // 0x1810be776: xor r15, rax
    r15 = t117;

    // 0x1810be779: imul r15, r14
    r15 = t118;

    // 0x1810be77d: xor r15, r9
    r15 = t119;

    // 0x1810be78a: xor rax, r15
    rax = t120;

    // 0x1810be78d: or rax, rdi
    rax = t121;

    // 0x1810be790: not bl
    rbx = t122;

    // 0x1810be792: setne al
    rax = t123;

    // 0x1810be795: and al, bl
    rax = t124;

    // 0x1810be797: and r11b, al
    r11 = t125;

    // 0x1810be79a: xor r11b, al
    r11 = t126;

    // 0x1810be79d: movzx eax, r11b
    rax = t127;

    // 0x1810be7a8: mov rbx, qword ptr [rbp - 0x18]
    rbx = t128;

    // 0x1810be7ac: imul rbx, rax
    rbx = t129;

    // 0x1810be7ba: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3992;

    // 0x1810be7c1: mov rdi, rdx
    rdi = v4903;

    // 0x1810be7c4: xor rdi, rax
    rdi = t130;

    // 0x1810be7c7: imul rdi, rax
    rdi = t131;

    // 0x1810be7cb: mov rcx, rdi
    rcx = v4914;

    // 0x1810be7ce: shr rcx, 0x3c
    rcx = t132;

    // 0x1810be7d2: mov r9, rdi
    r9 = v4914;

    // 0x1810be7d5: shr r9, 0x20
    r9 = t133;

    // 0x1810be7d9: shr r9, cl
    r9 = t134;

    // 0x1810be7dc: add rbx, r8
    rbx = t135;

    // 0x1810be7df: xor r9, rdi
    r9 = t136;

    // 0x1810be7e2: imul r9, rax
    r9 = t137;

    // 0x1810be7f0: mov r8, rdx
    r8 = v4903;

    // 0x1810be7f3: xor r8, rax
    r8 = t138;

    // 0x1810be7f6: imul r8, rax
    r8 = t139;

    // 0x1810be7fa: mov rcx, r8
    rcx = v4973;

    // 0x1810be7fd: shr rcx, 0x3c
    rcx = t140;

    // 0x1810be801: mov rdi, r8
    rdi = v4973;

    // 0x1810be804: shr rdi, 0x20
    rdi = t141;

    // 0x1810be808: shr rdi, cl
    rdi = t142;

    // 0x1810be80b: xor rdi, r8
    rdi = t143;

    // 0x1810be80e: imul rdi, rax
    rdi = t144;

    // 0x1810be812: xor r9, rdi
    r9 = t145;

    // 0x1810be81f: add r14, r9
    r14 = t146;

    // 0x1810be82c: mov r9, rdx
    r9 = v4903;

    // 0x1810be82f: xor r9, rax
    r9 = t147;

    // 0x1810be832: imul r9, rax
    r9 = t148;

    // 0x1810be836: mov rcx, r9
    rcx = v5041;

    // 0x1810be839: shr rcx, 0x3c
    rcx = t149;

    // 0x1810be83d: mov r8, r9
    r8 = v5041;

    // 0x1810be840: shr r8, 0x20
    r8 = t150;

    // 0x1810be844: shr r8, cl
    r8 = t151;

    // 0x1810be847: xor r8, r9
    r8 = t152;

    // 0x1810be84a: imul r8, rax
    r8 = t153;

    // 0x1810be84e: xor r8, rdi
    r8 = t154;

    // 0x1810be85b: mov r9, rdx
    r9 = v4903;

    // 0x1810be85e: mov r10, rdx
    r10 = v4903;

    // 0x1810be861: xor r9, rax
    r9 = t155;

    // 0x1810be864: imul r9, rax
    r9 = t156;

    // 0x1810be868: mov rcx, r9
    rcx = v5101;

    // 0x1810be86b: shr rcx, 0x3c
    rcx = t157;

    // 0x1810be86f: mov r11, r9
    r11 = v5101;

    // 0x1810be872: shr r11, 0x20
    r11 = t158;

    // 0x1810be876: shr r11, cl
    r11 = t159;

    // 0x1810be883: xor rcx, r8
    rcx = t160;

    // 0x1810be886: xor r11, r9
    r11 = t161;

    // 0x1810be889: imul r11, rax
    r11 = t162;

    // 0x1810be88d: xor r11, rdi
    r11 = t163;

    // 0x1810be89a: xor rax, r11
    rax = t164;

    // 0x1810be89d: mov rdx, rbx
    rdx = v4943;

    // 0x1810be8a0: sub rdx, qword ptr [rbp - 8]
    rdx = v5166;

    // 0x1810be8af: or rax, rcx
    rax = t165;

    // 0x1810be8b2: sete bl
    rbx = t166;

    // 0x1810be8bf: mov r8, r10
    r8 = v5092;

    // 0x1810be8c2: xor r8, rax
    r8 = t167;

    // 0x1810be8c5: imul r8, rax
    r8 = t168;

    // 0x1810be8c9: mov rcx, r8
    rcx = v5218;

    // 0x1810be8cc: shr rcx, 0x3c
    rcx = t169;

    // 0x1810be8d0: mov r9, r8
    r9 = v5218;

    // 0x1810be8d3: shr r9, 0x20
    r9 = t170;

    // 0x1810be8d7: shr r9, cl
    r9 = t171;

    // 0x1810be8da: xor r9, r8
    r9 = t172;

    // 0x1810be8dd: imul r9, rax
    r9 = t173;

    // 0x1810be8e1: xor r9, rdi
    r9 = t174;

    // 0x1810be8f6: sete al
    rax = t175;

    // 0x1810be8f9: and eax, ebx
    rax = t176;

    // 0x1810be8fb: mov rdx, rax
    rdx = v5280;

    // 0x1810be90f: mov rax, rsi
    rax = v4044;

    // 0x1810be912: xor rax, r9
    rax = t177;

    // 0x1810be915: imul rax, r9
    rax = t178;

    // 0x1810be919: mov rcx, rax
    rcx = v5311;

    // 0x1810be91c: shr rcx, 0x3c
    rcx = t179;

    // 0x1810be920: mov r8, rax
    r8 = v5311;

    // 0x1810be923: shr r8, 0x20
    r8 = t180;

    // 0x1810be927: shr r8, cl
    r8 = t181;

    // 0x1810be92a: xor r8, rax
    r8 = t182;

    // 0x1810be937: mov r11, rsi
    r11 = v4044;

    // 0x1810be93a: xor r11, rax
    r11 = t183;

    // 0x1810be93d: imul r11, rax
    r11 = t184;

    // 0x1810be941: mov rcx, r11
    rcx = v5358;

    // 0x1810be944: shr rcx, 0x3c
    rcx = t185;

    // 0x1810be948: mov rdi, r11
    rdi = v5358;

    // 0x1810be94b: shr rdi, 0x20
    rdi = t186;

    // 0x1810be94f: shr rdi, cl
    rdi = t187;

    // 0x1810be952: imul r8, r9
    r8 = t188;

    // 0x1810be956: xor rdi, r11
    rdi = t189;

    // 0x1810be959: imul rdi, rax
    rdi = t190;

    // 0x1810be95d: imul r14, rdx
    r14 = t191;

    // 0x1810be961: mov r12, qword ptr [rbp - 0x80]
    r12 = v2794;

    // 0x1810be968: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2843;

    // 0x1810be97c: sub r15, r14
    r15 = t192;

    // 0x1810be983: xor r8, rdi
    r8 = t193;

    // 0x1810be992: xor r9, r8
    r9 = t194;

    // 0x1810be995: setne al
    rax = t195;

    // 0x1810be9a9: mov r8, rsi
    r8 = v4044;

    // 0x1810be9ac: xor r8, rax
    r8 = t196;

    // 0x1810be9af: imul r8, rax
    r8 = t197;

    // 0x1810be9b3: mov rcx, r8
    rcx = v5491;

    // 0x1810be9b6: shr rcx, 0x3c
    rcx = t198;

    // 0x1810be9ba: mov r11, r8
    r11 = v5491;

    // 0x1810be9bd: shr r11, 0x20
    r11 = t199;

    // 0x1810be9c1: shr r11, cl
    r11 = t200;

    // 0x1810be9c4: xor r11, r8
    r11 = t201;

    // 0x1810be9c7: imul r11, rax
    r11 = t202;

    // 0x1810be9cb: xor r11, rdi
    r11 = t203;

    // 0x1810be9da: xor rax, r11
    rax = t204;

    // 0x1810be9dd: setne cl
    rcx = t205;

    // 0x1810be9e7: or rax, r9
    rax = t206;

    // 0x1810be9ea: sete bl
    rbx = t207;

    // 0x1810be9f7: mov r8, rsi
    r8 = v4044;

    // 0x1810be9fa: xor r8, rax
    r8 = t208;

    // 0x1810be9fd: imul r8, rax
    r8 = t209;

    // 0x1810bea01: mov rcx, r8
    rcx = v5587;

    // 0x1810bea04: shr rcx, 0x3c
    rcx = t210;

    // 0x1810bea08: mov r9, r8
    r9 = v5587;

    // 0x1810bea0b: shr r9, 0x20
    r9 = t211;

    // 0x1810bea0f: shr r9, cl
    r9 = t212;

    // 0x1810bea12: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3233;

    // 0x1810bea16: mov r10, qword ptr [rbp - 0x38]
    r10 = v3375;

    // 0x1810bea1a: mov r11, qword ptr [rbp - 0x58]
    r11 = v3414;

    // 0x1810bea22: xor r9, r8
    r9 = t213;

    // 0x1810bea25: imul r9, rax
    r9 = t214;

    // 0x1810bea2b: mov r11, rdx
    r11 = v5410;

    // 0x1810bea30: xor r9, rdi
    r9 = t215;

    // 0x1810bea45: setne dl
    rdx = t216;

    // 0x1810bea4f: sete r8b
    r8 = t217;

    // 0x1810bea53: mov r9, r8
    r9 = v5699;

    // 0x1810bea60: xor rsi, r8
    rsi = t218;

    // 0x1810bea63: imul rsi, r8
    rsi = t219;

    // 0x1810bea67: mov rcx, rsi
    rcx = v5712;

    // 0x1810bea6a: shr rcx, 0x3c
    rcx = t220;

    // 0x1810bea6e: mov r10, rsi
    r10 = v5712;

    // 0x1810bea71: shr r10, 0x20
    r10 = t221;

    // 0x1810bea75: shr r10, cl
    r10 = t222;

    // 0x1810bea7e: mov rdx, r9
    rdx = v5743;

    // 0x1810bea85: xor r10, rsi
    r10 = t223;

    // 0x1810bea88: imul r10, r8
    r10 = t224;

    // 0x1810bea8c: xor r10, rdi
    r10 = t225;

    // 0x1810bea96: add r15, r14
    r15 = v5402;

    // 0x1810bea99: mov rsi, r10
    rsi = v5774;

    // 0x1810bea9c: sub rsi, r15
    rsi = t226;

    // 0x1810beaa9: xor r13, rax
    r13 = t227;

    // 0x1810beaac: imul r13, rax
    r13 = t228;

    // 0x1810beab0: mov rcx, r13
    rcx = v5819;

    // 0x1810beab3: shr rcx, 0x3c
    rcx = t229;

    // 0x1810beab7: mov r8, r13
    r8 = v5819;

    // 0x1810beaba: shr r8, 0x20
    r8 = t230;

    // 0x1810beabe: shr r8, cl
    r8 = t231;

    // 0x1810beacb: add rbx, rsi
    rbx = t232;

    // 0x1810beace: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3201;

    // 0x1810bead2: mov r10, r11
    r10 = v5646;

    // 0x1810beada: mov rdi, rcx
    rdi = v5862;

    // 0x1810beae1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4079;

    // 0x1810beae7: mov r9, rsi
    r9 = v5886;

    // 0x1810beaf1: mov r10, rcx
    r10 = v5906;

    // 0x1810beaf8: xor r8, r13
    r8 = t233;

    // 0x1810beafb: imul r8, rax
    r8 = t234;

    // 0x1810beaff: xor r8, qword ptr [rbp - 0x48]
    r8 = t235;

    // 0x1810beb0b: lea r14, [r15 + rbx]
    r14 = v5792;

    // 0x1810beb16: mov rax, r8
    rax = v5937;

    // 0x1810beb20: sub rax, r14
    rax = t236;

    // 0x1810beb34: add r11, rax
    r11 = t237;

    // 0x1810beb41: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2879;

    // 0x1810beb48: xor rdx, rax
    rdx = v6014;

    // 0x1810beb4f: mov rcx, rdx
    rcx = v6025;

    // 0x1810beb56: mov rsi, rdx
    rsi = v6025;

    // 0x1810beb76: mov rax, rsi
    rax = v6065;

    // 0x1810beb79: sub rax, r15
    rax = t238;

    // 0x1810beb7c: sub rax, rbx
    rax = v6089;

    // 0x1810beb7f: sub rax, r11
    rax = v6097;

    // 0x1810beb85: mov r10, r12
    r10 = v5406;

    // 0x1810beb91: mov rdx, r8
    rdx = v5937;

    // 0x1810beba8: add r8, rax
    r8 = t239;

    // 0x1810bebaf: sub rax, r8
    rax = v6105;

    // 0x1810bebbc: add rdi, rdx
    rdi = t240;

    // 0x1810bebbf: add rdi, rax
    rdi = t241;

    // 0x1810bebc6: mov rax, r14
    rax = v5959;

    // 0x1810bebc9: neg rax
    rax = t242;

    // 0x1810bebcc: sub rax, r8
    rax = v6195;

    // 0x1810bebcf: sub rax, r11
    rax = v6203;

    // 0x1810bebd2: sub rax, rdi
    rax = v6211;

    // 0x1810bebdf: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4031;

    // 0x1810bebe6: mov r12, r15
    r12 = v6229;

    // 0x1810bebe9: xor r12, rbx
    r12 = t243;

    // 0x1810bebec: imul r12, rbx
    r12 = t244;

    // 0x1810bebf0: mov rcx, r12
    rcx = v6240;

    // 0x1810bebf3: shr rcx, 0x3c
    rcx = t245;

    // 0x1810bebf7: mov rdx, r12
    rdx = v6240;

    // 0x1810bebfa: shr rdx, 0x20
    rdx = t246;

    // 0x1810bebfe: shr rdx, cl
    rdx = t247;

    // 0x1810bec0b: add r9, rax
    r9 = t248;

    // 0x1810bec0e: xor rdx, r12
    rdx = t249;

    // 0x1810bec11: imul rdx, rbx
    rdx = t250;

    // 0x1810bec1f: mov r12, r15
    r12 = v6229;

    // 0x1810bec22: xor r12, rbx
    r12 = t251;

    // 0x1810bec25: imul r12, rbx
    r12 = t252;

    // 0x1810bec29: mov rcx, r12
    rcx = v6301;

    // 0x1810bec2c: shr rcx, 0x3c
    rcx = t253;

    // 0x1810bec30: mov rsi, r12
    rsi = v6301;

    // 0x1810bec33: shr rsi, 0x20
    rsi = t254;

    // 0x1810bec37: shr rsi, cl
    rsi = t255;

    // 0x1810bec3a: xor rsi, r12
    rsi = t256;

    // 0x1810bec3d: imul rsi, rbx
    rsi = t257;

    // 0x1810bec41: xor rdx, rsi
    rdx = t258;

    // 0x1810bec4e: mov r12, r15
    r12 = v6229;

    // 0x1810bec51: xor r12, rbx
    r12 = t259;

    // 0x1810bec54: imul r12, rbx
    r12 = t260;

    // 0x1810bec58: mov rcx, r12
    rcx = v6359;

    // 0x1810bec5b: shr rcx, 0x3c
    rcx = t261;

    // 0x1810bec5f: mov r13, r12
    r13 = v6359;

    // 0x1810bec62: shr r13, 0x20
    r13 = t262;

    // 0x1810bec66: shr r13, cl
    r13 = t263;

    // 0x1810bec73: xor rcx, rdx
    rcx = t264;

    // 0x1810bec76: xor r13, r12
    r13 = t265;

    // 0x1810bec79: imul r13, rbx
    r13 = t266;

    // 0x1810bec7d: xor r13, rsi
    r13 = t267;

    // 0x1810bec8a: xor rdx, r13
    rdx = t268;

    // 0x1810bec90: mov r10, qword ptr [rbp - 0x30]
    r10 = v3277;

    // 0x1810bec97: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4882;

    // 0x1810bec9e: and r14b, r10b
    r14 = t269;

    // 0x1810becb0: or rax, rbx
    rax = v6457;

    // 0x1810becbb: or rdx, rcx
    rdx = t270;

    // 0x1810becbe: sete dl
    rdx = t271;

    // 0x1810beccb: mov rax, r15
    rax = v6229;

    // 0x1810becce: xor rax, rbx
    rax = t272;

    // 0x1810becd1: imul rax, rbx
    rax = t273;

    // 0x1810becd5: mov rcx, rax
    rcx = v6512;

    // 0x1810becd8: shr rcx, 0x3c
    rcx = t274;

    // 0x1810becdc: mov r12, rax
    r12 = v6512;

    // 0x1810becdf: shr r12, 0x20
    r12 = t275;

    // 0x1810bece3: shr r12, cl
    r12 = t276;

    // 0x1810bece6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4235;

    // 0x1810beced: mov r14, qword ptr [rbp - 0x78]
    r14 = v3461;

    // 0x1810becf1: mov r13, qword ptr [rbp - 0x70]
    r13 = v3560;

    // 0x1810becf9: and dl, r10b
    rdx = t277;

    // 0x1810becfc: xor r12, rax
    r12 = t278;

    // 0x1810becff: imul r12, rbx
    r12 = t279;

    // 0x1810bed03: xor r12, rsi
    r12 = t280;

    // 0x1810bed15: mov rax, qword ptr [rbp - 8]
    rax = v4111;

    // 0x1810bed20: lea rax, [rax + r10]
    rax = v6602;

    // 0x1810bed24: mov r10, qword ptr [rbp - 0x18]
    r10 = v5176;

    // 0x1810bed28: mov r14, qword ptr [r10 + rax]
    r14 = v6541;

    // 0x1810bed30: sete cl
    rcx = t281;

    // 0x1810bed33: mov r12, rcx
    r12 = v6621;

    // 0x1810bed40: xor r15, rax
    r15 = t282;

    // 0x1810bed43: imul r15, rax
    r15 = t283;

    // 0x1810bed47: mov rcx, r15
    rcx = v6634;

    // 0x1810bed4a: shr rcx, 0x3c
    rcx = t284;

    // 0x1810bed4e: mov r10, r15
    r10 = v6634;

    // 0x1810bed51: shr r10, 0x20
    r10 = t285;

    // 0x1810bed55: shr r10, cl
    r10 = t286;

    // 0x1810bed5e: xor r10, r15
    r10 = t287;

    // 0x1810bed61: imul r10, rax
    r10 = t288;

    // 0x1810bed65: xor r10, rsi
    r10 = t289;

    // 0x1810bed6c: mov rax, r10
    rax = v6683;

    // 0x1810bed6f: sub rax, qword ptr [rbp - 0xd0]
    rax = t290;

    // 0x1810bed76: sub rax, r8
    rax = v6703;

    // 0x1810bed79: sub rax, r11
    rax = v6711;

    // 0x1810bed7c: sub rax, rdi
    rax = v6719;

    // 0x1810bed7f: sub rax, r9
    rax = v6727;

    // 0x1810bed8c: add rcx, rax
    rcx = t291;

    // 0x1810bed8f: mov r15, qword ptr [rbp - 0x38]
    r15 = v5792;

    // 0x1810bed93: add r15, qword ptr [rbp - 0xc8]
    r15 = t292;

    // 0x1810bed9a: add r15, qword ptr [rbp - 0xd8]
    r15 = v6755;

    // 0x1810beda1: add r15, r11
    r15 = v6763;

    // 0x1810beda4: add r15, r8
    r15 = v6771;

    // 0x1810beda7: add r15, rdi
    r15 = v6779;

    // 0x1810bedaa: add r15, r9
    r15 = v6787;

    // 0x1810bedbf: add r15, rax
    r15 = t293;

    // 0x1810bedc7: add r15, rax
    r15 = t294;

    // 0x1810bedca: add r15, rcx
    r15 = v6830;

    // 0x1810bedd1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2794;

    // 0x1810bede1: and ecx, dword ptr [rbp - 0xb0]
    rcx = t295;

    // 0x1810bede7: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4005;

    // 0x1810bedee: sub r11, rcx
    r11 = t296;

    // 0x1810bedf1: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5280;

    // 0x1810bedf8: mov rax, r13
    rax = v6892;

    // 0x1810bedfb: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5412;

    // 0x1810bedff: or rax, rbx
    rax = v6894;

    // 0x1810bee02: or rax, qword ptr [rbp - 0x28]
    rax = v6898;

    // 0x1810bee0a: mov rsi, rax
    rsi = v6905;

    // 0x1810bee0d: or rsi, qword ptr [rbp - 0x20]
    rsi = v6923;

    // 0x1810bee11: or rsi, qword ptr [rbp - 0x10]
    rsi = v6925;

    // 0x1810bee19: imul rsi, r11
    rsi = t297;

    // 0x1810bee25: mov rax, rdx
    rax = v6954;

    // 0x1810bee28: or rax, rdi
    rax = v6956;

    // 0x1810bee2e: add rax, rdx
    rax = v6967;

    // 0x1810bee37: add rdx, rdi
    rdx = v6956;

    // 0x1810bee5c: add rcx, rsi
    rcx = t298;

    // 0x1810bee5f: sub rax, rcx
    rax = t299;

    // 0x1810bee62: add rax, r8
    rax = v7056;

    // 0x1810bee6a: mov edx, dword ptr [rbp - 0x88]
    rdx = t300;

    // 0x1810bee70: mov r8, rdx
    r8 = v7077;

    // 0x1810bee73: or r8, rdi
    r8 = t301;

    // 0x1810bee76: add rdi, rdx
    rdi = t302;

    // 0x1810bee79: neg r8
    r8 = t303;

    // 0x1810bee7c: add r8, rdx
    r8 = t304;

    // 0x1810bee7f: add r8, 0x1ff
    r8 = t305;

    // 0x1810bee8c: seta r9b
    r9 = t306;

    // 0x1810bee90: and r8, r10
    r8 = t307;

    // 0x1810bee96: sbb r9d, 0
    r9 = t308;

    // 0x1810bee9a: shl r9, 0x22
    r9 = t309;

    // 0x1810bee9e: sub r8, rcx
    r8 = t310;

    // 0x1810beea1: add r8, r9
    r8 = t311;

    // 0x1810beea4: add rsi, rax
    rsi = v6950;

    // 0x1810beea7: sub r11, rsi
    r11 = t312;

    // 0x1810beeaa: sub r8, rax
    r8 = v7176;

    // 0x1810beead: add rax, rcx
    rax = v7048;

    // 0x1810beeb5: mov rcx, r11
    rcx = v7192;

    // 0x1810beeb8: sub rcx, r8
    rcx = v7220;

    // 0x1810beebb: add rax, r8
    rax = v7208;

    // 0x1810beec2: add rax, rcx
    rax = v7230;

    // 0x1810beeca: mov r12, qword ptr [rbp - 0x98]
    r12 = v3992;

    // 0x1810beed1: mov r14d, r12d
    r14 = t313;

    // 0x1810beed4: and r14d, edx
    r14 = t314;

    // 0x1810beed7: mov ecx, r12d
    rcx = t315;

    // 0x1810beeda: and ecx, 0x79de619
    rcx = t316;

    // 0x1810beee0: add ecx, ecx
    rcx = t317;

    // 0x1810beee2: lea r10d, [r12 + 0xf9de619]
    r10 = t318;

    // 0x1810beeea: and r10d, edx
    r10 = t319;

    // 0x1810beeed: neg ecx
    rcx = t320;

    // 0x1810beeef: lea esi, [r12 + rcx]
    rsi = t321;

    // 0x1810beef3: add esi, 0xf9de619
    rsi = t322;

    // 0x1810beef9: and esi, edx
    rsi = t323;

    // 0x1810beefb: mov rdi, r12
    rdi = v7252;

    // 0x1810beefe: shr rdi, 0x1c
    rdi = t324;

    // 0x1810bef02: mov r8d, edi
    r8 = t325;

    // 0x1810bef05: and r8d, edx
    r8 = t326;

    // 0x1810bef08: mov r11, r12
    r11 = v7252;

    // 0x1810bef0b: shr r11, 0x1b
    r11 = t327;

    // 0x1810bef0f: and r11d, 0x2c85575
    r11 = t328;

    // 0x1810bef1c: seta r9b
    r9 = t329;

    // 0x1810bef23: adc edi, 0x1642aba
    rdi = t330;

    // 0x1810bef29: mov r10d, edi
    r10 = t330;

    // 0x1810bef2c: sub r10d, r11d
    r10 = t331;

    // 0x1810bef2f: sub r10d, r9d
    r10 = t332;

    // 0x1810bef32: mov ecx, r10d
    rcx = t332;

    // 0x1810bef35: shl r10, 0x1c
    r10 = t333;

    // 0x1810bef39: or rsi, r10
    rsi = t334;

    // 0x1810bef3c: and ecx, edx
    rcx = t335;

    // 0x1810bef3e: and edi, edx
    rdi = t336;

    // 0x1810bef40: mov r14, r12
    r14 = v7252;

    // 0x1810bef43: shr r14, 0x38
    r14 = t337;

    // 0x1810bef47: mov rdx, r12
    rdx = v7252;

    // 0x1810bef4a: shr rdx, 0x37
    rdx = t338;

    // 0x1810bef4e: and dl, 0x94
    rdx = t339;

    // 0x1810bef51: add r11d, r9d
    r11 = t340;

    // 0x1810bef54: sete r10b
    r10 = t341;

    // 0x1810bef58: and r9b, r10b
    r9 = t342;

    // 0x1810bef5d: seta r10b
    r10 = t343;

    // 0x1810bef61: or r10b, r9b
    r10 = t344;

    // 0x1810bef64: or r10b, dl
    r10 = t345;

    // 0x1810bef6a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x1810bef75: adc r14b, 0
    r14 = t346;

    // 0x1810bef83: and rcx, rsi
    rcx = t347;

    // 0x1810bef86: sub r14b, r10b
    r14 = t348;

    // 0x1810bef89: add r14b, 0x4a
    r14 = t349;

    // 0x1810bef8d: movzx eax, r14b
    rax = t350;

    // 0x1810bef91: shl rax, 0x38
    rax = t351;

    // 0x1810bef95: or rcx, rax
    rcx = t352;

    // 0x1810befa2: mov rax, qword ptr [rbp - 0x130]
    rax = v4018;

    // 0x1810befa9: imul rsi, rax
    rsi = t353;

    // 0x1810befad: sub rax, rcx
    rax = t354;

    // 0x1810befb0: mov rdx, r13
    rdx = v6892;

    // 0x1810befb3: imul rdx, rax
    rdx = t355;

    // 0x1810befb7: add rcx, rdx
    rcx = t356;

    // 0x1810befba: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4235;

    // 0x1810befc1: sub r15, rcx
    r15 = t357;

    // 0x1810befc4: mov rdi, r15
    rdi = v7630;

    // 0x1810befcb: add rdx, rdi
    rdx = v7616;

    // 0x1810befce: sub rax, rdx
    rax = t358;

    // 0x1810befdb: and rdx, r12
    rdx = t359;

    // 0x1810befde: add rdx, rdx
    rdx = t360;

    // 0x1810befeb: add r8, r12
    r8 = t361;

    // 0x1810befee: mov r14, r8
    r14 = v7679;

    // 0x1810beff1: sub r8, rdx
    r8 = t362;

    // 0x1810beff4: sub rsi, rcx
    rsi = t363;

    // 0x1810beff7: sub rsi, rdi
    rsi = v7697;

    // 0x1810bf003: sub r15, r9
    r15 = v7630;

    // 0x1810bf006: add r9, rcx
    r9 = v7620;

    // 0x1810bf00e: add r9, r15
    r9 = v7727;

    // 0x1810bf011: sub rax, rsi
    rax = v7652;

    // 0x1810bf014: sub rax, r15
    rax = v7747;

    // 0x1810bf017: mov r11, rax
    r11 = v7755;

    // 0x1810bf01f: add r9, r11
    r9 = v7739;

    // 0x1810bf022: mov rdx, r12
    rdx = v7252;

    // 0x1810bf02f: and rdx, rbx
    rdx = t364;

    // 0x1810bf032: and r14, rbx
    r14 = t365;

    // 0x1810bf035: mov r10, r12
    r10 = v7252;

    // 0x1810bf038: shr r10, 0x22
    r10 = t366;

    // 0x1810bf03c: shr r12, 0x21
    r12 = t367;

    // 0x1810bf040: and r12d, 0x250b2155
    r12 = t368;

    // 0x1810bf04a: adc r10d, 0
    r10 = t369;

    // 0x1810bf04e: and r8, rbx
    r8 = t370;

    // 0x1810bf054: sbb r10d, r12d
    r10 = t371;

    // 0x1810bf057: sub r8, rcx
    r8 = t372;

    // 0x1810bf05a: add r10d, 0x128590aa
    r10 = t373;

    // 0x1810bf061: shl r10, 0x22
    r10 = t374;

    // 0x1810bf065: add r8, r10
    r8 = t375;

    // 0x1810bf068: sub r8, rdi
    r8 = v7884;

    // 0x1810bf06b: sub r8, rsi
    r8 = v7892;

    // 0x1810bf06e: sub r8, r15
    r8 = v7900;

    // 0x1810bf071: sub r8, r11
    r8 = v7908;

    // 0x1810bf074: sub rax, r11
    rax = v7755;

    // 0x1810bf07c: add r9, r8
    r9 = v7769;

    // 0x1810bf07f: sub rax, r8
    rax = v7924;

    // 0x1810bf082: mov r11, qword ptr [rbp - 8]
    r11 = v6665;

    // 0x1810bf08a: add rax, r9
    rax = v7936;

    // 0x1810bf08d: mov r15, qword ptr [rbp - 0x68]
    r15 = v2673;

    // 0x1810bf095: mov r8, qword ptr [rbp - 0x148]
    r8 = v4416;

    // 0x1810bf09c: add r8, 0x27
    r8 = t376;

    // 0x1810bf0a0: and r8, rbx
    r8 = t377;

    // 0x1810bf0ad: mov r14, qword ptr [rbp - 0x80]
    r14 = v2794;

    // 0x1810bf0b4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4031;

    // 0x1810bf0bb: sub rdx, rsi
    rdx = t378;

    // 0x1810bf0c8: lea rcx, [rdx + rax]
    rcx = t379;

    // 0x1810bf0cc: imul rcx, qword ptr [rbp - 0x30]
    rcx = t380;

    // 0x1810bf0d1: mov r9, qword ptr [rbp - 0x150]
    r9 = v4435;

    // 0x1810bf0db: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4499;

    // 0x1810bf0e2: adc edi, dword ptr [rbp - 0x140]
    rdi = t381;

    // 0x1810bf0e8: shl rdi, 0x22
    rdi = t382;

    // 0x1810bf0ec: mov r10, rdi
    r10 = v8046;

    // 0x1810bf0ef: sub rax, rcx
    rax = t383;

    // 0x1810bf0f2: mov rdi, rax
    rdi = v8055;

    // 0x1810bf0f5: sub rdi, rsi
    rdi = t384;

    // 0x1810bf0f8: add r8, rdi
    r8 = t385;

    // 0x1810bf0fb: add r8, r10
    r8 = t386;

    // 0x1810bf0fe: add rdi, r9
    rdi = t387;

    // 0x1810bf101: mov r9, qword ptr [rbp - 0x158]
    r9 = v4519;

    // 0x1810bf108: shl r9, 0x22
    r9 = t388;

    // 0x1810bf10c: add rdi, r9
    rdi = t389;

    // 0x1810bf10f: add rax, rdx
    rax = t390;

    // 0x1810bf112: add rcx, rsi
    rcx = t391;

    // 0x1810bf115: mov r12, qword ptr [rbp - 0x40]
    r12 = v6457;

    // 0x1810bf11d: sub rdi, r8
    rdi = v8106;

    // 0x1810bf120: sub rax, r8
    rax = v8114;

    // 0x1810bf123: add rcx, r8
    rcx = v8122;

    // 0x1810bf126: mov r13, qword ptr [rbp - 0x48]
    r13 = v6444;

    // 0x1810bf12e: sub rax, rdi
    rax = v8144;

    // 0x1810bf131: add rcx, rdi
    rcx = v8152;

    // 0x1810bf13e: add rdx, rcx
    rdx = t392;

    // 0x1810bf145: add rdx, rax
    rdx = v8184;

    // 0x1810bf14f: mov rax, qword ptr [rbp - 0x170]
    rax = v3072;

    // 0x1810bf156: add rax, 8
    rax = t393;

    // 0x1810bf164: and rax, rcx
    rax = t394;

    // 0x1810bf16b: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3639;

    // 0x1810bf172: adc ecx, 0
    rcx = t395;

    // 0x1810bf175: shl rcx, 0x28
    rcx = t396;

    // 0x1810bf179: or rcx, rax
    rcx = t397;

    // 0x1810bf186: imul rdi, rcx
    rdi = t398;

    // 0x1810bf194: imul rax, rcx
    rax = t399;

    // 0x1810bf198: mov r10, qword ptr [rbp - 0x88]
    r10 = v2792;

    // 0x1810bf19f: sub rdi, r10
    rdi = t400;

    // 0x1810bf1a2: mov rcx, rdi
    rcx = v8281;

    // 0x1810bf1aa: mov r11, qword ptr [rbp - 0x160]
    r11 = v4390;

    // 0x1810bf1b1: sub r11, rcx
    r11 = v8295;

    // 0x1810bf1b4: add r11, rax
    r11 = t401;

    // 0x1810bf1bc: add r11, rcx
    r11 = v8291;

    // 0x1810bf1c9: imul rdx, r10
    rdx = t402;

    // 0x1810bf1cd: sub rdx, r11
    rdx = v8327;

    // 0x1810bf1d0: lea rbx, [r11 + r10]
    rbx = v8279;

    // 0x1810bf1d7: mov r9, qword ptr [rbp - 0x10]
    r9 = v5906;

    // 0x1810bf1df: mov r8, r11
    r8 = v8341;

    // 0x1810bf1e2: sub r8, r9
    r8 = v8355;

    // 0x1810bf1e5: add rdi, r8
    rdi = v8281;

    // 0x1810bf1e8: mov r15, qword ptr [rbp - 0x28]
    r15 = v5862;

    // 0x1810bf1f4: add rbx, rax
    rbx = v8339;

    // 0x1810bf1f7: sub rdx, rax
    rdx = v8331;

    // 0x1810bf203: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6608;

    // 0x1810bf20a: sub r11, r10
    r11 = t403;

    // 0x1810bf20d: lea rax, [r11 + rsi]
    rax = v8423;

    // 0x1810bf211: sub rax, r9
    rax = v8431;

    // 0x1810bf214: shr r10, cl
    r10 = t404;

    // 0x1810bf217: add r11, r10
    r11 = t405;

    // 0x1810bf21a: sub r11, r9
    r11 = v8448;

    // 0x1810bf21d: sub rax, rdi
    rax = v8433;

    // 0x1810bf220: sub r11, rdi
    r11 = v8456;

    // 0x1810bf223: sub r8, rdi
    r8 = v8357;

    // 0x1810bf226: mov rcx, rdx
    rcx = v8389;

    // 0x1810bf22e: add rbx, rcx
    rbx = v8381;

    // 0x1810bf231: sub rax, rcx
    rax = v8464;

    // 0x1810bf234: sub r11, rcx
    r11 = v8472;

    // 0x1810bf237: sub r8, rcx
    r8 = v8480;

    // 0x1810bf23a: mov rdx, r12
    rdx = v8130;

    // 0x1810bf241: add rbx, rax
    rbx = v8494;

    // 0x1810bf244: sub r11, rax
    r11 = v8510;

    // 0x1810bf247: sub r8, rax
    r8 = v8518;

    // 0x1810bf24e: add rbx, r11
    rbx = v8532;

    // 0x1810bf251: sub r8, r11
    r8 = v8548;

    // 0x1810bf254: mov r12, qword ptr [rbp - 8]
    r12 = v6665;

    // 0x1810bf25c: mov rcx, r14
    rcx = v7998;

    // 0x1810bf265: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4059;

    // 0x1810bf26c: mov r11, r9
    r11 = v8599;

    // 0x1810bf26f: shr r11, cl
    r11 = t406;

    // 0x1810bf272: add r8, rbx
    r8 = v8560;

    // 0x1810bf275: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x1810bf280: mov rdi, qword ptr [rbp - 0x178]
    rdi = v4046;

    // 0x1810bf287: sub rdi, r11
    rdi = t407;

    // 0x1810bf28a: mov r8, qword ptr [rbp - 0x30]
    r8 = v6932;

    // 0x1810bf28e: imul r8, rdi
    r8 = t408;

    // 0x1810bf292: lea rcx, [r11 + r8]
    rcx = t409;

    // 0x1810bf296: mov rbx, r8
    rbx = v8643;

    // 0x1810bf299: sub rsi, rcx
    rsi = t410;

    // 0x1810bf2a0: add rbx, rsi
    rbx = v8649;

    // 0x1810bf2a3: sub rdi, rbx
    rdi = t411;

    // 0x1810bf2a6: sub r10, rcx
    r10 = t412;

    // 0x1810bf2a9: sub r10, rsi
    r10 = v8679;

    // 0x1810bf2ac: add rsi, rcx
    rsi = v8647;

    // 0x1810bf2b3: sub rdi, r10
    rdi = v8671;

    // 0x1810bf2b6: add rsi, r10
    rsi = v8695;

    // 0x1810bf2bd: add rsi, rdi
    rsi = v8715;

    // 0x1810bf2c7: mov rdi, rax
    rdi = v8618;

    // 0x1810bf2ca: mov rax, qword ptr [rbp - 0xb8]
    rax = v2813;

    // 0x1810bf2d1: or rax, rdx
    rax = v8748;

    // 0x1810bf2d4: or rax, qword ptr [rbp - 0x108]
    rax = t413;

    // 0x1810bf2db: or rax, qword ptr [rbp - 0x100]
    rax = t414;

    // 0x1810bf2e2: or rax, qword ptr [rbp - 0x110]
    rax = t415;

    // 0x1810bf2e9: or rax, r12
    rax = v8771;

    // 0x1810bf2ec: or rax, r15
    rax = v8778;

    // 0x1810bf2ef: mov r14, r15
    r14 = v8373;

    // 0x1810bf2f2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5906;

    // 0x1810bf2f6: or rax, rbx
    rax = v8785;

    // 0x1810bf2f9: or rax, r13
    rax = v8796;

    // 0x1810bf2fc: mov rcx, rax
    rcx = v8803;

    // 0x1810bf309: imul rax, rcx
    rax = t416;

    // 0x1810bf317: add rcx, rax
    rcx = t417;

    // 0x1810bf31a: imul rcx, qword ptr [rbp - 0x180]
    rcx = t418;

    // 0x1810bf329: mov rcx, rdx
    rcx = v8526;

    // 0x1810bf32c: or rcx, r12
    rcx = v8576;

    // 0x1810bf32f: mov r10, qword ptr [rbp - 0x20]
    r10 = v5743;

    // 0x1810bf333: or rcx, r10
    rcx = v8852;

    // 0x1810bf336: or rcx, qword ptr [rbp - 0x70]
    rcx = v6905;

    // 0x1810bf33a: or rcx, rbx
    rcx = v8861;

    // 0x1810bf33d: or rcx, r13
    rcx = v8868;

    // 0x1810bf340: mov rax, r9
    rax = v8599;

    // 0x1810bf343: sub rax, r11
    rax = t419;

    // 0x1810bf346: imul rcx, rax
    rcx = t420;

    // 0x1810bf34a: add rcx, r11
    rcx = t421;

    // 0x1810bf354: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2879;

    // 0x1810bf37b: or rcx, rax
    rcx = v8921;

    // 0x1810bf39a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2856;

    // 0x1810bf3a1: sub rdx, r8
    rdx = v8967;

    // 0x1810bf3a4: mov rsi, rdx
    rsi = v8979;

    // 0x1810bf3a7: mov r11, qword ptr [rbp - 0x60]
    r11 = v5412;

    // 0x1810bf3b3: sub rax, rcx
    rax = v8973;

    // 0x1810bf3ba: add rcx, rax
    rcx = v9005;

    // 0x1810bf3bd: add rax, rsi
    rax = v8991;

    // 0x1810bf3c3: mov rdi, rax
    rdi = v9025;

    // 0x1810bf3c6: sub rdi, r8
    rdi = v9033;

    // 0x1810bf3c9: add rdi, qword ptr [rbp - 0x18]
    rdi = v6608;

    // 0x1810bf3d7: add rsi, qword ptr [rbp - 0x120]
    rsi = t422;

    // 0x1810bf3e2: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5937;

    // 0x1810bf3e9: sub r9, rsi
    r9 = v9065;

    // 0x1810bf3f6: add r8, r9
    r8 = t423;

    // 0x1810bf41a: add r9, r13
    r9 = v9101;

    // 0x1810bf421: mov r11, rbx
    r11 = v8794;

    // 0x1810bf428: sub r13, r9
    r13 = v9097;

    // 0x1810bf435: lea r15, [r10 + r13]
    r15 = v9129;

    // 0x1810bf441: sub rax, r11
    rax = v9025;

    // 0x1810bf444: add rdx, rax
    rdx = v8979;

    // 0x1810bf447: mov rbx, r14
    rbx = v8792;

    // 0x1810bf44e: add r11, rdx
    r11 = v9159;

    // 0x1810bf451: add rcx, r11
    rcx = v9163;

    // 0x1810bf454: sub rdi, r11
    rdi = v9043;

    // 0x1810bf457: sub rax, rdx
    rax = v9141;

    // 0x1810bf45a: mov r12, qword ptr [rbp - 0x58]
    r12 = v5886;

    // 0x1810bf462: add rcx, rdi
    rcx = v9197;

    // 0x1810bf465: sub rax, rdi
    rax = v9187;

    // 0x1810bf468: sub r13, r15
    r13 = v9121;

    // 0x1810bf475: lea r14, [rdx + r13]
    r14 = v9225;

    // 0x1810bf47d: sub r13, r14
    r13 = v9217;

    // 0x1810bf480: add r10, r13
    r10 = v9129;

    // 0x1810bf487: sub r13, r10
    r13 = v9233;

    // 0x1810bf494: add rdi, r13
    rdi = v9261;

    // 0x1810bf497: mov r11, qword ptr [rbp - 0x50]
    r11 = v6470;

    // 0x1810bf49f: mov rbx, qword ptr [rbp - 8]
    rbx = v6665;

    // 0x1810bf4a3: or r11, rbx
    r11 = v9277;

    // 0x1810bf4aa: add rax, rcx
    rax = v9201;

    // 0x1810bf4ad: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2673;

    // 0x1810bf4b8: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6065;

    // 0x1810bf4bf: sub rcx, rsi
    rcx = v9311;

    // 0x1810bf4c2: sub rcx, r8
    rcx = v9313;

    // 0x1810bf4d7: add rcx, qword ptr [rbp - 0x118]
    rcx = t424;

    // 0x1810bf4de: sub rcx, rax
    rcx = v9343;

    // 0x1810bf4e1: mov r11, rcx
    r11 = v9351;

    // 0x1810bf4ee: add rcx, r11
    rcx = t425;

    // 0x1810bf4f5: add rax, r8
    rax = v9117;

    // 0x1810bf4f8: mov r8, qword ptr [rbp - 0x78]
    r8 = v6683;

    // 0x1810bf4fc: sub r8, rax
    r8 = v9383;

    // 0x1810bf4ff: sub r8, rsi
    r8 = v9385;

    // 0x1810bf502: sub r8, rcx
    r8 = v9393;

    // 0x1810bf505: mov r11, r8
    r11 = v9401;

    // 0x1810bf512: add r8, r11
    r8 = t426;

    // 0x1810bf515: add rsi, qword ptr [rbp - 0xc8]
    rsi = v3979;

    // 0x1810bf51c: add rsi, rax
    rsi = v9421;

    // 0x1810bf51f: add rsi, rcx
    rsi = v9429;

    // 0x1810bf533: add rax, r8
    rax = v9447;

    // 0x1810bf53d: mov rax, qword ptr [rbp - 0x60]
    rax = v5412;

    // 0x1810bf54f: sub r13, rdi
    r13 = v9253;

    // 0x1810bf552: add r13, rcx
    r13 = v9480;

    // 0x1810bf559: add rax, qword ptr [rbp - 0x188]
    rax = v3288;

    // 0x1810bf560: add rax, r9
    rax = v9506;

    // 0x1810bf563: add rax, r15
    rax = v9514;

    // 0x1810bf566: add rax, r14
    rax = v9522;

    // 0x1810bf569: add rax, r10
    rax = v9530;

    // 0x1810bf56c: add rax, rdi
    rax = v9538;

    // 0x1810bf56f: add rax, r13
    rax = v9546;

    // 0x1810bf572: add rax, qword ptr [rbp - 0x38]
    rax = t427;

    // 0x1810bf580: add rcx, rax
    rcx = t428;

    // 0x1810bf583: mov r12, rdx
    r12 = v9298;

    // 0x1810bf58d: pop rbp
    rbp = v2057;

    // 0x1803f0da0: mov rsp, r12
    rsp = v9580;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7242;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7958;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8196;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8610;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8727;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8828;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8896;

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
    rax = v9290;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v9636;

    // 0x180185f4a: mov rdi, rcx
    rdi = v9622;

    // 0x180185f57: mov r15, rcx
    r15 = v9622;

    // 0x180185f5a: imul r15, r14
    r15 = t429;

    // 0x180185f5e: mov r13, r15
    r13 = v9786;

    // 0x180185f61: shr r13, 0x20
    r13 = t430;

    // 0x180185f65: mov rbx, r15
    rbx = v9786;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t431;

    // 0x180185f6c: mov r12, r13
    r12 = v9792;

    // 0x180185f6f: mov ecx, ebx
    rcx = t432;

    // 0x180185f71: shr r12, cl
    r12 = t433;

    // 0x180185f74: xor r12, r15
    r12 = t434;

    // 0x180185f77: imul r12, r14
    r12 = t435;

    // 0x180185f7b: xor r12, rdi
    r12 = t436;

    // 0x180185f7e: shl rsi, 9
    rsi = t437;

    // 0x180185f82: or rsi, r8
    rsi = t438;

    // 0x180185f97: mov ecx, ebx
    rcx = t439;

    // 0x180185f99: shr r13, cl
    r13 = t440;

    // 0x180185f9c: xor r15, r13
    r15 = t441;

    // 0x180185f9f: imul r15, r14
    r15 = t442;

    // 0x180185fa3: xor r15, rdi
    r15 = t443;

    // 0x180185fb0: imul rax, r12
    rax = t444;

    // 0x180185fbb: neg rax
    rax = t445;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t446;

    // 0x180185fd7: neg rax
    rax = t447;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t448;

    // 0x180185ff3: neg rax
    rax = t449;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t450;

    // 0x18018600f: neg rax
    rax = t451;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t452;

    // 0x18018602e: xor r8, rdi
    r8 = t453;

    // 0x180186031: xor r8, rax
    r8 = t454;

    // 0x18018603e: imul rax, r12
    rax = t455;

    // 0x180186049: sub r9, rax
    r9 = t456;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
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
    *(uint8_t*)0x7fff001fee7f = t464;
    *(uint8_t*)0x7fff001fee7e = t465;
    *(uint8_t*)0x7fff001fee7d = t466;
    *(uint8_t*)0x7fff001fee7c = t467;
    *(uint8_t*)0x7fff001fee7b = t468;
    *(uint8_t*)0x7fff001fee7a = t469;
    *(uint8_t*)0x7fff001fee79 = t470;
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
    *(uint8_t*)0x7fff001fee27 = t471;
    *(uint8_t*)0x7fff001fee26 = t472;
    *(uint8_t*)0x7fff001fee25 = t473;
    *(uint8_t*)0x7fff001fee24 = t474;
    *(uint8_t*)0x7fff001fee23 = t475;
    *(uint8_t*)0x7fff001fee22 = t476;
    *(uint8_t*)0x7fff001fee21 = t477;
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
    *(uint8_t*)0x7fff001feebf = t478;
    *(uint8_t*)0x7fff001feebe = t479;
    *(uint8_t*)0x7fff001feebd = t480;
    *(uint8_t*)0x7fff001feebc = t481;
    *(uint8_t*)0x7fff001feebb = t482;
    *(uint8_t*)0x7fff001feeba = t483;
    *(uint8_t*)0x7fff001feeb9 = t484;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t485;
    *(uint8_t*)0x7fff001feec6 = t486;
    *(uint8_t*)0x7fff001feec5 = t487;
    *(uint8_t*)0x7fff001feec4 = t488;
    *(uint8_t*)0x7fff001feec3 = t489;
    *(uint8_t*)0x7fff001feec2 = t490;
    *(uint8_t*)0x7fff001feec1 = t491;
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
    *(uint8_t*)0x7fff001feee7 = t492;
    *(uint8_t*)0x7fff001feee6 = t493;
    *(uint8_t*)0x7fff001feee5 = t494;
    *(uint8_t*)0x7fff001feee4 = t495;
    *(uint8_t*)0x7fff001feee3 = t496;
    *(uint8_t*)0x7fff001feee2 = t497;
    *(uint8_t*)0x7fff001feee1 = t498;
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
    *(uint8_t*)0x7fff001feeff = t499;
    *(uint8_t*)0x7fff001feefe = t500;
    *(uint8_t*)0x7fff001feefd = t501;
    *(uint8_t*)0x7fff001feefc = t502;
    *(uint8_t*)0x7fff001feefb = t503;
    *(uint8_t*)0x7fff001feefa = t504;
    *(uint8_t*)0x7fff001feef9 = t505;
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
    *(uint8_t*)0x7fff001fef0f = t506;
    *(uint8_t*)0x7fff001fef0e = t507;
    *(uint8_t*)0x7fff001fef0d = t508;
    *(uint8_t*)0x7fff001fef0c = t509;
    *(uint8_t*)0x7fff001fef0b = t510;
    *(uint8_t*)0x7fff001fef0a = t511;
    *(uint8_t*)0x7fff001fef09 = t512;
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
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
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
    *(uint8_t*)0x7fff001fef67 = t520;
    *(uint8_t*)0x7fff001fef66 = t521;
    *(uint8_t*)0x7fff001fef65 = t522;
    *(uint8_t*)0x7fff001fef64 = t523;
    *(uint8_t*)0x7fff001fef63 = t524;
    *(uint8_t*)0x7fff001fef62 = t525;
    *(uint8_t*)0x7fff001fef61 = t526;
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
    *(uint8_t*)0x7fff001fef7f = t527;
    *(uint8_t*)0x7fff001fef7e = t528;
    *(uint8_t*)0x7fff001fef7d = t529;
    *(uint8_t*)0x7fff001fef7c = t530;
    *(uint8_t*)0x7fff001fef7b = t531;
    *(uint8_t*)0x7fff001fef7a = t532;
    *(uint8_t*)0x7fff001fef79 = t533;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t534;
    *(uint8_t*)0x7fff001fefbe = t535;
    *(uint8_t*)0x7fff001fefbd = t536;
    *(uint8_t*)0x7fff001fefbc = t537;
    *(uint8_t*)0x7fff001fefbb = t538;
    *(uint8_t*)0x7fff001fefba = t539;
    *(uint8_t*)0x7fff001fefb9 = t540;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a68eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814e76f4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814e7705: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810be0f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t534;
    *(uint8_t*)0x7fff001fee36 = t535;
    *(uint8_t*)0x7fff001fee35 = t536;
    *(uint8_t*)0x7fff001fee34 = t537;
    *(uint8_t*)0x7fff001fee33 = t538;
    *(uint8_t*)0x7fff001fee32 = t539;
    *(uint8_t*)0x7fff001fee31 = t540;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810be11c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf1f6c52b4ba88abb;

    // 0x1810be122: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2813;

    // 0x1810be136: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf1f6c52b4ba88abc;

    // 0x1810be13d: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2843;

    // 0x1810be149: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2856;

    // 0x1810be1d9: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2879;

    // 0x1810be20c: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t541;
    *(uint8_t*)0x7fff001fedae = t542;
    *(uint8_t*)0x7fff001fedad = t543;
    *(uint8_t*)0x7fff001fedac = t544;
    *(uint8_t*)0x7fff001fedab = t545;
    *(uint8_t*)0x7fff001fedaa = t546;
    *(uint8_t*)0x7fff001feda9 = t547;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1810be21b: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2986;

    // 0x1810be27f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810be29b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3201;

    // 0x1810be2a3: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t548;
    *(uint8_t*)0x7fff001fee16 = t549;
    *(uint8_t*)0x7fff001fee15 = t550;
    *(uint8_t*)0x7fff001fee14 = t551;
    *(uint8_t*)0x7fff001fee13 = t552;
    *(uint8_t*)0x7fff001fee12 = t553;
    *(uint8_t*)0x7fff001fee11 = t554;
    *(uint64_t*)0x7fff001fee10 = v3233;

    // 0x1810be2c1: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x8dd8711a0d90e084;

    // 0x1810be2dd: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v3288;

    // 0x1810be30a: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x76;
    *(uint8_t*)0x7fff001fedb6 = 0xae;
    *(uint8_t*)0x7fff001fedb5 = 0x7;
    *(uint8_t*)0x7fff001fedb4 = 0xd9;
    *(uint8_t*)0x7fff001fedb3 = 0x29;
    *(uint8_t*)0x7fff001fedb2 = 0x59;
    *(uint8_t*)0x7fff001fedb1 = 0x5b;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x1810be31e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3375;

    // 0x1810be329: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3277;

    // 0x1810be334: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t555;
    *(uint8_t*)0x7fff001fedde = t556;
    *(uint8_t*)0x7fff001feddd = t557;
    *(uint8_t*)0x7fff001feddc = t558;
    *(uint8_t*)0x7fff001feddb = t559;
    *(uint8_t*)0x7fff001fedda = t560;
    *(uint8_t*)0x7fff001fedd9 = t561;
    *(uint64_t*)0x7fff001fedd8 = v3414;

    // 0x1810be366: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3461;

    // 0x1810be37d: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3435;

    // 0x1810be391: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3516;

    // 0x1810be3bd: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3560;

    // 0x1810be3d2: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v3591;

    // 0x1810be3ed: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = t562;
    *(uint8_t*)0x7fff001fecc6 = t563;
    *(uint8_t*)0x7fff001fecc5 = t564;
    *(uint8_t*)0x7fff001fecc4 = t565;
    *(uint8_t*)0x7fff001fecc3 = t566;
    *(uint8_t*)0x7fff001fecc2 = t567;
    *(uint8_t*)0x7fff001fecc1 = t568;
    *(uint64_t*)0x7fff001fecc0 = v3072;

    // 0x1810be3ff: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t569;
    *(uint8_t*)0x7fff001fecce = t570;
    *(uint8_t*)0x7fff001feccd = t571;
    *(uint8_t*)0x7fff001feccc = t572;
    *(uint8_t*)0x7fff001feccb = t573;
    *(uint8_t*)0x7fff001fecca = t574;
    *(uint8_t*)0x7fff001fecc9 = t575;
    *(uint64_t*)0x7fff001fecc8 = v3639;

    // 0x1810be40a: cmp rdx, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x1810be40d: adc r13d, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x1810be4ae: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t578;
    *(uint8_t*)0x7fff001fedee = t579;
    *(uint8_t*)0x7fff001feded = t580;
    *(uint8_t*)0x7fff001fedec = t581;
    *(uint8_t*)0x7fff001fedeb = t582;
    *(uint8_t*)0x7fff001fedea = t583;
    *(uint8_t*)0x7fff001fede9 = t584;
    *(uint64_t*)0x7fff001fede8 = v3742;

    // 0x1810be500: cmp r11, rcx
    *(bytes<0>*)<sym> = t585;

    // 0x1810be50e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x28;
    *(uint8_t*)0x7fff001fed6e = 0x68;
    *(uint8_t*)0x7fff001fed6d = 0x37;
    *(uint8_t*)0x7fff001fed6c = 0x91;
    *(uint8_t*)0x7fff001fed6b = 0x3d;
    *(uint8_t*)0x7fff001fed6a = 0x81;
    *(uint8_t*)0x7fff001fed69 = 0x7a;
    *(uint64_t*)0x7fff001fed68 = v3979;

    // 0x1810be51a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t586;
    *(uint8_t*)0x7fff001fed9e = t587;
    *(uint8_t*)0x7fff001fed9d = t588;
    *(uint8_t*)0x7fff001fed9c = t589;
    *(uint8_t*)0x7fff001fed9b = t590;
    *(uint8_t*)0x7fff001fed9a = t591;
    *(uint8_t*)0x7fff001fed99 = t592;
    *(uint64_t*)0x7fff001fed98 = v3992;

    // 0x1810be526: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t593;
    *(uint8_t*)0x7fff001fed46 = t594;
    *(uint8_t*)0x7fff001fed45 = t595;
    *(uint8_t*)0x7fff001fed44 = t596;
    *(uint8_t*)0x7fff001fed43 = t597;
    *(uint8_t*)0x7fff001fed42 = t598;
    *(uint8_t*)0x7fff001fed41 = t599;
    *(uint64_t*)0x7fff001fed40 = v4005;

    // 0x1810be532: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t600;
    *(uint8_t*)0x7fff001fed06 = t601;
    *(uint8_t*)0x7fff001fed05 = t602;
    *(uint8_t*)0x7fff001fed04 = t603;
    *(uint8_t*)0x7fff001fed03 = t604;
    *(uint8_t*)0x7fff001fed02 = t605;
    *(uint8_t*)0x7fff001fed01 = t606;
    *(uint64_t*)0x7fff001fed00 = v4018;

    // 0x1810be541: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t607;
    *(uint8_t*)0x7fff001fed96 = t608;
    *(uint8_t*)0x7fff001fed95 = t609;
    *(uint8_t*)0x7fff001fed94 = t610;
    *(uint8_t*)0x7fff001fed93 = t611;
    *(uint8_t*)0x7fff001fed92 = t612;
    *(uint8_t*)0x7fff001fed91 = t613;
    *(uint64_t*)0x7fff001fed90 = v4031;

    // 0x1810be558: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t614;
    *(uint8_t*)0x7fff001fecbe = t615;
    *(uint8_t*)0x7fff001fecbd = t616;
    *(uint8_t*)0x7fff001fecbc = t617;
    *(uint8_t*)0x7fff001fecbb = t618;
    *(uint8_t*)0x7fff001fecba = t619;
    *(uint8_t*)0x7fff001fecb9 = t620;
    *(uint64_t*)0x7fff001fecb8 = v4046;

    // 0x1810be567: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t621;
    *(uint8_t*)0x7fff001fed86 = t622;
    *(uint8_t*)0x7fff001fed85 = t623;
    *(uint8_t*)0x7fff001fed84 = t624;
    *(uint8_t*)0x7fff001fed83 = t625;
    *(uint8_t*)0x7fff001fed82 = t626;
    *(uint8_t*)0x7fff001fed81 = t627;
    *(uint64_t*)0x7fff001fed80 = v4059;

    // 0x1810be57a: and ecx, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x1810be57c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t629;
    *(uint8_t*)0x7fff001fedf6 = t630;
    *(uint8_t*)0x7fff001fedf5 = t631;
    *(uint8_t*)0x7fff001fedf4 = t632;
    *(uint8_t*)0x7fff001fedf3 = t633;
    *(uint8_t*)0x7fff001fedf2 = t634;
    *(uint8_t*)0x7fff001fedf1 = t635;
    *(uint64_t*)0x7fff001fedf0 = v4079;

    // 0x1810be590: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4111;

    // 0x1810be5cc: cmp r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t636;

    // 0x1810be5d3: mov r8d, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x1810be5d6: adc r8d, -1
    *(bytes<0>*)<sym> = t638;

    // 0x1810be5e1: sub qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t639;
    *(uint8_t*)0x7fff001fee1e = t640;
    *(uint8_t*)0x7fff001fee1d = t641;
    *(uint8_t*)0x7fff001fee1c = t642;
    *(uint8_t*)0x7fff001fee1b = t643;
    *(uint8_t*)0x7fff001fee1a = t644;
    *(uint8_t*)0x7fff001fee19 = t645;
    *(uint64_t*)0x7fff001fee18 = t128;

    // 0x1810be5fe: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4235;

    // 0x1810be60b: cmp r9, rdi
    *(bytes<0>*)<sym> = t646;

    // 0x1810be60e: mov eax, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x1810be610: adc eax, 0
    *(bytes<0>*)<sym> = t647;

    // 0x1810be613: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810be617: adc eax, -1
    *(bytes<0>*)<sym> = t648;

    // 0x1810be62a: cmp r11, r9
    *(bytes<0>*)<sym> = t649;

    // 0x1810be630: adc r14d, 0
    *(bytes<0>*)<sym> = t650;

    // 0x1810be634: shr r14d, 0x1d
    *(bytes<0>*)<sym> = t651;

    // 0x1810be638: and r14d, 1
    *(bytes<0>*)<sym> = t652;

    // 0x1810be642: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t653;
    *(uint8_t*)0x7fff001fecd6 = t654;
    *(uint8_t*)0x7fff001fecd5 = t655;
    *(uint8_t*)0x7fff001fecd4 = t656;
    *(uint8_t*)0x7fff001fecd3 = t657;
    *(uint8_t*)0x7fff001fecd2 = t658;
    *(uint8_t*)0x7fff001fecd1 = t659;
    *(uint64_t*)0x7fff001fecd0 = v4390;

    // 0x1810be64f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t660;
    *(uint8_t*)0x7fff001fecee = t661;
    *(uint8_t*)0x7fff001feced = t662;
    *(uint8_t*)0x7fff001fecec = t663;
    *(uint8_t*)0x7fff001feceb = t664;
    *(uint8_t*)0x7fff001fecea = t665;
    *(uint8_t*)0x7fff001fece9 = t666;
    *(uint64_t*)0x7fff001fece8 = v4416;

    // 0x1810be659: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t667;
    *(uint8_t*)0x7fff001fece6 = t668;
    *(uint8_t*)0x7fff001fece5 = t669;
    *(uint8_t*)0x7fff001fece4 = t670;
    *(uint8_t*)0x7fff001fece3 = t671;
    *(uint8_t*)0x7fff001fece2 = t672;
    *(uint8_t*)0x7fff001fece1 = t673;
    *(uint64_t*)0x7fff001fece0 = v4435;

    // 0x1810be663: cmp r11, rdx
    *(bytes<0>*)<sym> = t674;

    // 0x1810be66a: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4468;

    // 0x1810be671: cmp r11, 1
    *(bytes<0>*)<sym> = t675;

    // 0x1810be675: adc r15d, -1
    *(bytes<0>*)<sym> = t676;

    // 0x1810be679: sub r15d, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x1810be67c: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = t678;
    *(uint8_t*)0x7fff001fecfe = t679;
    *(uint8_t*)0x7fff001fecfd = t680;
    *(uint8_t*)0x7fff001fecfc = t681;
    *(uint8_t*)0x7fff001fecfb = t682;
    *(uint8_t*)0x7fff001fecfa = t683;
    *(uint8_t*)0x7fff001fecf9 = t684;
    *(uint64_t*)0x7fff001fecf8 = v4499;

    // 0x1810be683: lea ecx, [r15 + r10]
    *(bytes<0>*)<sym> = t685;

    // 0x1810be687: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t686;
    *(uint8_t*)0x7fff001fecde = t687;
    *(uint8_t*)0x7fff001fecdd = t688;
    *(uint8_t*)0x7fff001fecdc = t689;
    *(uint8_t*)0x7fff001fecdb = t690;
    *(uint8_t*)0x7fff001fecda = t691;
    *(uint8_t*)0x7fff001fecd9 = t692;
    *(uint64_t*)0x7fff001fecd8 = v4519;

    // 0x1810be691: shr r11d, 0x1d
    *(bytes<0>*)<sym> = t693;

    // 0x1810be695: and r11d, 1
    *(bytes<0>*)<sym> = t694;

    // 0x1810be6d1: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1810be79d: movzx eax, r11b
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x1810be7a1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t697;
    *(uint8_t*)0x7fff001fed4e = t698;
    *(uint8_t*)0x7fff001fed4d = t699;
    *(uint8_t*)0x7fff001fed4c = t700;
    *(uint8_t*)0x7fff001fed4b = t701;
    *(uint8_t*)0x7fff001fed4a = t702;
    *(uint8_t*)0x7fff001fed49 = t703;
    *(uint64_t*)0x7fff001fed48 = v4882;

    // 0x1810be8a9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5176;

    // 0x1810be8ee: cmp r9, rax
    *(bytes<0>*)<sym> = t704;

    // 0x1810be8f9: and eax, ebx
    *(bytes<0>*)<sym> = t705;

    // 0x1810be8fe: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t706;
    *(uint8_t*)0x7fff001fed56 = t707;
    *(uint8_t*)0x7fff001fed55 = t708;
    *(uint8_t*)0x7fff001fed54 = t709;
    *(uint8_t*)0x7fff001fed53 = t710;
    *(uint8_t*)0x7fff001fed52 = t711;
    *(uint8_t*)0x7fff001fed51 = t712;
    *(uint64_t*)0x7fff001fed50 = v5280;

    // 0x1810be96e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5412;

    // 0x1810be998: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5467;

    // 0x1810be9e0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5554;

    // 0x1810bea1e: mov qword ptr [r11 + rcx], r10
    *(uint64_t*)0x7fff001fec98 = v5618;

    // 0x1810bea42: cmp r9, rcx
    *(bytes<0>*)<sym> = t713;

    // 0x1810bea48: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5686;

    // 0x1810bea81: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5743;

    // 0x1810bea8f: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t714;
    *(uint8_t*)0x7fff001fed16 = t715;
    *(uint8_t*)0x7fff001fed15 = t716;
    *(uint8_t*)0x7fff001fed14 = t717;
    *(uint8_t*)0x7fff001fed13 = t718;
    *(uint8_t*)0x7fff001fed12 = t719;
    *(uint8_t*)0x7fff001fed11 = t720;
    *(uint64_t*)0x7fff001fed10 = v5774;

    // 0x1810beadd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5862;

    // 0x1810beaea: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5886;

    // 0x1810beaf4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5906;

    // 0x1810beb07: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t721;
    *(uint8_t*)0x7fff001fedfe = t722;
    *(uint8_t*)0x7fff001fedfd = t723;
    *(uint8_t*)0x7fff001fedfc = t724;
    *(uint8_t*)0x7fff001fedfb = t725;
    *(uint8_t*)0x7fff001fedfa = t726;
    *(uint8_t*)0x7fff001fedf9 = t727;
    *(uint64_t*)0x7fff001fedf8 = v5792;

    // 0x1810beb0f: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5944;

    // 0x1810beb19: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t728;
    *(uint8_t*)0x7fff001fed3e = t729;
    *(uint8_t*)0x7fff001fed3d = t730;
    *(uint8_t*)0x7fff001fed3c = t731;
    *(uint8_t*)0x7fff001fed3b = t732;
    *(uint8_t*)0x7fff001fed3a = t733;
    *(uint8_t*)0x7fff001fed39 = t734;
    *(uint64_t*)0x7fff001fed38 = v5937;

    // 0x1810beb23: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t735;
    *(uint8_t*)0x7fff001fed66 = t736;
    *(uint8_t*)0x7fff001fed65 = t737;
    *(uint8_t*)0x7fff001fed64 = t738;
    *(uint8_t*)0x7fff001fed63 = t739;
    *(uint8_t*)0x7fff001fed62 = t740;
    *(uint8_t*)0x7fff001fed61 = t741;
    *(uint64_t*)0x7fff001fed60 = v5959;

    // 0x1810beb6b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xf1;
    *(uint8_t*)0x7fff001fed0e = 0xf;
    *(uint8_t*)0x7fff001fed0d = 0xb9;
    *(uint8_t*)0x7fff001fed0c = 0x2a;
    *(uint8_t*)0x7fff001fed0b = 0xde;
    *(uint8_t*)0x7fff001fed0a = 0x8c;
    *(uint8_t*)0x7fff001fed09 = 0xad;
    *(uint64_t*)0x7fff001fed08 = v6065;

    // 0x1810beb97: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t742;
    *(uint8_t*)0x7fff001fed1e = t743;
    *(uint8_t*)0x7fff001fed1d = t744;
    *(uint8_t*)0x7fff001fed1c = t745;
    *(uint8_t*)0x7fff001fed1b = t746;
    *(uint8_t*)0x7fff001fed1a = t747;
    *(uint8_t*)0x7fff001fed19 = t748;
    *(uint64_t*)0x7fff001fed18 = v6134;

    // 0x1810beca5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6444;

    // 0x1810becac: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6457;

    // 0x1810becb3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6470;

    // 0x1810becf5: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6541;

    // 0x1810bed12: cmp r12, rax
    *(bytes<0>*)<sym> = t749;

    // 0x1810bed2c: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6608;

    // 0x1810bed68: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t750;
    *(uint8_t*)0x7fff001fedbe = t751;
    *(uint8_t*)0x7fff001fedbd = t752;
    *(uint8_t*)0x7fff001fedbc = t753;
    *(uint8_t*)0x7fff001fedbb = t754;
    *(uint8_t*)0x7fff001fedba = t755;
    *(uint8_t*)0x7fff001fedb9 = t756;
    *(uint64_t*)0x7fff001fedb8 = v6683;

    // 0x1810bedb1: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6665;

    // 0x1810bedcd: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t757;
    *(uint8_t*)0x7fff001fedfe = t758;
    *(uint8_t*)0x7fff001fedfd = t759;
    *(uint8_t*)0x7fff001fedfc = t760;
    *(uint8_t*)0x7fff001fedfb = t761;
    *(uint8_t*)0x7fff001fedfa = t762;
    *(uint8_t*)0x7fff001fedf9 = t763;
    *(uint64_t*)0x7fff001fedf8 = v6838;

    // 0x1810bede1: and ecx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t764;

    // 0x1810bee06: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t765;
    *(uint8_t*)0x7fff001fedc6 = t766;
    *(uint8_t*)0x7fff001fedc5 = t767;
    *(uint8_t*)0x7fff001fedc4 = t768;
    *(uint8_t*)0x7fff001fedc3 = t710;
    *(uint8_t*)0x7fff001fedc2 = t711;
    *(uint8_t*)0x7fff001fedc1 = t712;
    *(uint64_t*)0x7fff001fedc0 = v6905;

    // 0x1810bee15: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t769;
    *(uint8_t*)0x7fff001fee06 = t770;
    *(uint8_t*)0x7fff001fee05 = t771;
    *(uint8_t*)0x7fff001fee04 = t772;
    *(uint8_t*)0x7fff001fee03 = t710;
    *(uint8_t*)0x7fff001fee02 = t711;
    *(uint8_t*)0x7fff001fee01 = t712;
    *(uint64_t*)0x7fff001fee00 = v6932;

    // 0x1810bee3d: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bee51: cmp rdx, rax
    *(bytes<0>*)<sym> = v6991;

    // 0x1810bee6a: mov edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t773;

    // 0x1810bee89: cmp rdx, rdi
    *(bytes<0>*)<sym> = t774;

    // 0x1810bee93: cmp rdi, r8
    *(bytes<0>*)<sym> = t775;

    // 0x1810bee96: sbb r9d, 0
    *(bytes<0>*)<sym> = t776;

    // 0x1810beed1: mov r14d, r12d
    *(bytes<0>*)<sym> = t777;

    // 0x1810beed4: and r14d, edx
    *(bytes<0>*)<sym> = t778;

    // 0x1810beed7: mov ecx, r12d
    *(bytes<0>*)<sym> = t777;

    // 0x1810beeda: and ecx, 0x79de619
    *(bytes<0>*)<sym> = t779;

    // 0x1810beee0: add ecx, ecx
    *(bytes<0>*)<sym> = t780;

    // 0x1810beee2: lea r10d, [r12 + 0xf9de619]
    *(bytes<0>*)<sym> = t781;

    // 0x1810beeea: and r10d, edx
    *(bytes<0>*)<sym> = t782;

    // 0x1810beeed: neg ecx
    *(bytes<0>*)<sym> = t783;

    // 0x1810beeef: lea esi, [r12 + rcx]
    *(bytes<0>*)<sym> = t784;

    // 0x1810beef3: add esi, 0xf9de619
    *(bytes<0>*)<sym> = t785;

    // 0x1810beef9: and esi, edx
    *(bytes<0>*)<sym> = t786;

    // 0x1810bef02: mov r8d, edi
    *(bytes<0>*)<sym> = t787;

    // 0x1810bef05: and r8d, edx
    *(bytes<0>*)<sym> = t788;

    // 0x1810bef0f: and r11d, 0x2c85575
    *(bytes<0>*)<sym> = t789;

    // 0x1810bef19: cmp esi, r10d
    *(bytes<0>*)<sym> = t790;

    // 0x1810bef20: cmp r10d, r14d
    *(bytes<0>*)<sym> = t791;

    // 0x1810bef23: adc edi, 0x1642aba
    *(bytes<0>*)<sym> = t792;

    // 0x1810bef2c: sub r10d, r11d
    *(bytes<0>*)<sym> = t793;

    // 0x1810bef2f: sub r10d, r9d
    *(bytes<0>*)<sym> = t794;

    // 0x1810bef3c: and ecx, edx
    *(bytes<0>*)<sym> = t795;

    // 0x1810bef3e: and edi, edx
    *(bytes<0>*)<sym> = t796;

    // 0x1810bef51: add r11d, r9d
    *(bytes<0>*)<sym> = t797;

    // 0x1810bef5b: cmp ecx, edi
    *(bytes<0>*)<sym> = t798;

    // 0x1810bef67: cmp edi, r8d
    *(bytes<0>*)<sym> = t799;

    // 0x1810bef6e: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = t757;
    *(uint8_t*)0x7fff001fee46 = t758;
    *(uint8_t*)0x7fff001fee45 = t759;
    *(uint8_t*)0x7fff001fee44 = t760;
    *(uint8_t*)0x7fff001fee43 = t761;
    *(uint8_t*)0x7fff001fee42 = t762;
    *(uint8_t*)0x7fff001fee41 = t763;
    *(uint64_t*)0x7fff001fee40 = v6838;

    // 0x1810bef71: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t800;
    *(uint8_t*)0x7fff001fee7e = t801;
    *(uint8_t*)0x7fff001fee7d = t802;
    *(uint8_t*)0x7fff001fee7c = t803;
    *(uint8_t*)0x7fff001fee7b = t804;
    *(uint8_t*)0x7fff001fee7a = t805;
    *(uint8_t*)0x7fff001fee79 = t806;
    *(uint64_t*)0x7fff001fee78 = v7242;

    // 0x1810bef8d: movzx eax, r14b
    *(bytes<0>*)<sym> = t807;
    *(bytes<0>*)<sym> = t808;

    // 0x1810bf040: and r12d, 0x250b2155
    *(bytes<0>*)<sym> = t809;

    // 0x1810bf047: cmp r14, rdx
    *(bytes<0>*)<sym> = t810;

    // 0x1810bf04a: adc r10d, 0
    *(bytes<0>*)<sym> = t811;

    // 0x1810bf051: cmp r14, r8
    *(bytes<0>*)<sym> = t812;

    // 0x1810bf054: sbb r10d, r12d
    *(bytes<0>*)<sym> = t813;

    // 0x1810bf05a: add r10d, 0x128590aa
    *(bytes<0>*)<sym> = t814;

    // 0x1810bf091: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t815;
    *(uint8_t*)0x7fff001feebe = t816;
    *(uint8_t*)0x7fff001feebd = t817;
    *(uint8_t*)0x7fff001feebc = t818;
    *(uint8_t*)0x7fff001feebb = t819;
    *(uint8_t*)0x7fff001feeba = t820;
    *(uint8_t*)0x7fff001feeb9 = t821;
    *(uint64_t*)0x7fff001feeb8 = v7958;

    // 0x1810bf0d8: cmp r8, r9
    *(bytes<0>*)<sym> = t822;

    // 0x1810bf0e2: adc edi, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t823;

    // 0x1810bf148: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t824;
    *(uint8_t*)0x7fff001feec6 = t825;
    *(uint8_t*)0x7fff001feec5 = t826;
    *(uint8_t*)0x7fff001feec4 = t827;
    *(uint8_t*)0x7fff001feec3 = t828;
    *(uint8_t*)0x7fff001feec2 = t829;
    *(uint8_t*)0x7fff001feec1 = t830;
    *(uint64_t*)0x7fff001feec0 = v8196;

    // 0x1810bf167: cmp rax, 8
    *(bytes<0>*)<sym> = t831;

    // 0x1810bf172: adc ecx, 0
    *(bytes<0>*)<sym> = t832;

    // 0x1810bf279: mov qword ptr [rax + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t833;
    *(uint8_t*)0x7fff001feee6 = t834;
    *(uint8_t*)0x7fff001feee5 = t835;
    *(uint8_t*)0x7fff001feee4 = t836;
    *(uint8_t*)0x7fff001feee3 = t837;
    *(uint8_t*)0x7fff001feee2 = t838;
    *(uint8_t*)0x7fff001feee1 = t839;
    *(uint64_t*)0x7fff001feee0 = v8610;

    // 0x1810bf2c0: mov qword ptr [rax + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t840;
    *(uint8_t*)0x7fff001fef0e = t841;
    *(uint8_t*)0x7fff001fef0d = t842;
    *(uint8_t*)0x7fff001fef0c = t843;
    *(uint8_t*)0x7fff001fef0b = t844;
    *(uint8_t*)0x7fff001fef0a = t845;
    *(uint8_t*)0x7fff001fef09 = t846;
    *(uint64_t*)0x7fff001fef08 = v8727;

    // 0x1810bf322: mov qword ptr [rdi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t847;
    *(uint8_t*)0x7fff001fef3e = t848;
    *(uint8_t*)0x7fff001fef3d = t849;
    *(uint8_t*)0x7fff001fef3c = t850;
    *(uint8_t*)0x7fff001fef3b = t851;
    *(uint8_t*)0x7fff001fef3a = t852;
    *(uint8_t*)0x7fff001fef39 = t853;
    *(uint64_t*)0x7fff001fef38 = v8828;

    // 0x1810bf34d: mov qword ptr [rdi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t854;
    *(uint8_t*)0x7fff001fef66 = t855;
    *(uint8_t*)0x7fff001fef65 = t856;
    *(uint8_t*)0x7fff001fef64 = t857;
    *(uint8_t*)0x7fff001fef63 = t858;
    *(uint8_t*)0x7fff001fef62 = t859;
    *(uint8_t*)0x7fff001fef61 = t860;
    *(uint64_t*)0x7fff001fef60 = v8896;

    // 0x1810bf370: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bf4b1: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9290;

    // 0x1810bf536: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9459;

    // 0x1803f0da3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x1803f0da8;

    // 0x1803f0db0: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x1803f0db5;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t861;
    *(uint8_t*)0x7fff001feff6 = t862;
    *(uint8_t*)0x7fff001feff5 = t863;
    *(uint8_t*)0x7fff001feff4 = t864;
    *(uint8_t*)0x7fff001feff3 = t865;
    *(uint8_t*)0x7fff001feff2 = t866;
    *(uint8_t*)0x7fff001feff1 = t867;
    *(uint64_t*)0x7fff001feff0 = v9630;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t868;
    *(uint8_t*)0x7fff001fefee = t869;
    *(uint8_t*)0x7fff001fefed = t870;
    *(uint8_t*)0x7fff001fefec = t871;
    *(uint8_t*)0x7fff001fefeb = t872;
    *(uint8_t*)0x7fff001fefea = t873;
    *(uint8_t*)0x7fff001fefe9 = t874;
    *(uint64_t*)0x7fff001fefe8 = v9634;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t875;
    *(uint8_t*)0x7fff001fefe6 = t876;
    *(uint8_t*)0x7fff001fefe5 = t877;
    *(uint8_t*)0x7fff001fefe4 = t878;
    *(uint8_t*)0x7fff001fefe3 = t879;
    *(uint8_t*)0x7fff001fefe2 = t880;
    *(uint8_t*)0x7fff001fefe1 = t881;
    *(uint64_t*)0x7fff001fefe0 = v9654;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = t882;
    *(uint8_t*)0x7fff001fefde = t883;
    *(uint8_t*)0x7fff001fefdd = t884;
    *(uint8_t*)0x7fff001fefdc = t885;
    *(uint8_t*)0x7fff001fefdb = t886;
    *(uint8_t*)0x7fff001fefda = t887;
    *(uint8_t*)0x7fff001fefd9 = t888;
    *(uint64_t*)0x7fff001fefd8 = v9644;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t889;
    *(uint8_t*)0x7fff001fefd6 = t890;
    *(uint8_t*)0x7fff001fefd5 = t891;
    *(uint8_t*)0x7fff001fefd4 = t892;
    *(uint8_t*)0x7fff001fefd3 = t893;
    *(uint8_t*)0x7fff001fefd2 = t894;
    *(uint8_t*)0x7fff001fefd1 = t895;
    *(uint64_t*)0x7fff001fefd0 = v9650;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t896;
    *(uint8_t*)0x7fff001fefce = t897;
    *(uint8_t*)0x7fff001fefcd = t898;
    *(uint8_t*)0x7fff001fefcc = t899;
    *(uint8_t*)0x7fff001fefcb = t900;
    *(uint8_t*)0x7fff001fefca = t901;
    *(uint8_t*)0x7fff001fefc9 = t902;
    *(uint64_t*)0x7fff001fefc8 = v9608;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t903;
    *(uint8_t*)0x7fff001fefc6 = t904;
    *(uint8_t*)0x7fff001fefc5 = t905;
    *(uint8_t*)0x7fff001fefc4 = t906;
    *(uint8_t*)0x7fff001fefc3 = t907;
    *(uint8_t*)0x7fff001fefc2 = t908;
    *(uint8_t*)0x7fff001fefc1 = t909;
    *(uint64_t*)0x7fff001fefc0 = v9642;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t910;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t910;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xabb49d912e644a16: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t911;
    *(uint8_t*)0x4d253580771c2cb0 = t911;

    // 0xabb49d912e644a18: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t912;
    *(uint8_t*)0x4d253580771c2cb0 = t912;

    // 0xabb49d912e644a1a: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t913;
    *(uint8_t*)0x4d253580771c2cb0 = t913;

    // 0xabb49d912e644a1c: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t914;
    *(uint8_t*)0x4d253580771c2cb0 = t914;

    // 0xabb49d912e644a1e: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t915;
    *(uint8_t*)0x4d253580771c2cb0 = t915;

    // 0xabb49d912e644a20: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t916;
    *(uint8_t*)0x4d253580771c2cb0 = t916;

    // 0xabb49d912e644a22: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t917;
    *(uint8_t*)0x4d253580771c2cb0 = t917;

    // 0xabb49d912e644a24: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t918;
    *(uint8_t*)0x4d253580771c2cb0 = t918;

    // 0xabb49d912e644a26: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t919;
    *(uint8_t*)0x4d253580771c2cb0 = t919;

    // 0xabb49d912e644a28: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t920;
    *(uint8_t*)0x4d253580771c2cb0 = t920;

    // 0xabb49d912e644a2a: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t921;
    *(uint8_t*)0x4d253580771c2cb0 = t921;

    // 0xabb49d912e644a2c: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t922;
    *(uint8_t*)0x4d253580771c2cb0 = t922;

    // 0xabb49d912e644a2e: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t923;
    *(uint8_t*)0x4d253580771c2cb0 = t923;

    // 0xabb49d912e644a30: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t924;
    *(uint8_t*)0x4d253580771c2cb0 = t924;

    // 0xabb49d912e644a32: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t925;
    *(uint8_t*)0x4d253580771c2cb0 = t925;

    // 0xabb49d912e644a34: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t926;
    *(uint8_t*)0x4d253580771c2cb0 = t926;

    // 0xabb49d912e644a36: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t927;
    *(uint8_t*)0x4d253580771c2cb0 = t927;

    // 0xabb49d912e644a38: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t928;
    *(uint8_t*)0x4d253580771c2cb0 = t928;

    // 0xabb49d912e644a3a: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t929;
    *(uint8_t*)0x4d253580771c2cb0 = t929;

    // 0xabb49d912e644a3c: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t930;
    *(uint8_t*)0x4d253580771c2cb0 = t930;

    // 0xabb49d912e644a3e: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t931;
    *(uint8_t*)0x4d253580771c2cb0 = t931;

    // 0xabb49d912e644a40: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t932;
    *(uint8_t*)0x4d253580771c2cb0 = t932;

    // 0xabb49d912e644a42: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t933;
    *(uint8_t*)0x4d253580771c2cb0 = t933;

    // 0xabb49d912e644a44: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t934;
    *(uint8_t*)0x4d253580771c2cb0 = t934;

    // 0xabb49d912e644a46: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t935;
    *(uint8_t*)0x4d253580771c2cb0 = t935;

    // 0xabb49d912e644a48: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t936;
    *(uint8_t*)0x4d253580771c2cb0 = t936;

    // 0xabb49d912e644a4a: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t937;
    *(uint8_t*)0x4d253580771c2cb0 = t937;

    // 0xabb49d912e644a4c: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t938;
    *(uint8_t*)0x4d253580771c2cb0 = t938;

    // 0xabb49d912e644a4e: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t939;
    *(uint8_t*)0x4d253580771c2cb0 = t939;

    // 0xabb49d912e644a50: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t940;
    *(uint8_t*)0x4d253580771c2cb0 = t940;

    // 0xabb49d912e644a52: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t941;
    *(uint8_t*)0x4d253580771c2cb0 = t941;

    // 0xabb49d912e644a54: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t942;
    *(uint8_t*)0x4d253580771c2cb0 = t942;

    // 0xabb49d912e644a56: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t943;
    *(uint8_t*)0x4d253580771c2cb0 = t943;

    // 0xabb49d912e644a58: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t944;
    *(uint8_t*)0x4d253580771c2cb0 = t944;

    // 0xabb49d912e644a5a: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t945;
    *(uint8_t*)0x4d253580771c2cb0 = t945;

    // 0xabb49d912e644a5c: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t946;
    *(uint8_t*)0x4d253580771c2cb0 = t946;

    // 0xabb49d912e644a5e: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t947;
    *(uint8_t*)0x4d253580771c2cb0 = t947;

    // 0xabb49d912e644a60: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t948;
    *(uint8_t*)0x4d253580771c2cb0 = t948;

    // 0xabb49d912e644a62: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t949;
    *(uint8_t*)0x4d253580771c2cb0 = t949;

    // 0xabb49d912e644a64: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t950;
    *(uint8_t*)0x4d253580771c2cb0 = t950;

    // 0xabb49d912e644a66: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t951;
    *(uint8_t*)0x4d253580771c2cb0 = t951;

    // 0xabb49d912e644a68: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t952;
    *(uint8_t*)0x4d253580771c2cb0 = t952;

    // 0xabb49d912e644a6a: add byte ptr [rax], al
    *(uint8_t*)0x4d253580771c2cb0 = t953;
    *(uint8_t*)0x4d253580771c2cb0 = t953;
```
