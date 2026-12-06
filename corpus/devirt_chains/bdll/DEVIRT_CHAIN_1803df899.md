# Devirtualized pseudocode — chain bdll_1803df899

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803df899` |
| seed | `0x7faa9a5774580aec` |
| insns_emulated | `4000` |
| expected_insns | `587` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x49928cb77b979488` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2989 |
| raw mem_writes | 4386 |
| stmts after lifting | 6147 |
| constant-only writes before fold | 3734 |
| constant-only writes after fold  | 3734 |
| byte-stores coalesced | 295 |
| stmts killed by DCE | 2889 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.07 |

## Final register state (meta.final_regs)

```
   rax = 0x49928cb77b978f6c
   rcx = 0xa5bfa7c889b14869
   rdx = 0x22fc0d41b74b3aa0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x49928cb77b97948a
```

## CSE common sub-expressions

```
    t1 = (v2857 ^ v2058)
    t2 = zext<?>(v3117)
    t3 = zext<?>(v3122)
    t4 = zext<?>(v3130)
    t5 = zext<?>(v3133)
    t6 = (v3143 >> 0x1b)
    t7 = zext<?>(v3152)
    t8 = zext<?>(v3155)
    t9 = zext<?>(v3171)
   t10 = zext<?>(v3174)
   t11 = (v3175 << 0x1b)
   t12 = (v3134 | v3185)
   t13 = zext<?>(v3199)
   t14 = (v3218 >> 0x36)
   t15 = zext<?>(v3235)
   t16 = concat(extract<63:16>(v3236), (extract<15:0>(v3220) + zext<?>(v3229)))
   t17 = zext<?>(v3269)
   t18 = (v3270 << 0x36)
   t19 = (v3192 & v3279)
   t20 = (v3281 | v3272)
   t21 = (v3297 - v3288)
   t22 = zext<?>(v3322)
   t23 = zext<?>(v3325)
   t24 = zext<?>(v3341)
   t25 = zext<?>(v3344)
   t26 = (v3345 << 0x1b)
   t27 = (v3326 | v3355)
   t28 = zext<?>(v3369)
   t29 = zext<?>(v3387)
   t30 = concat(extract<63:16>(v3388), (extract<15:0>(v3220) + zext<?>(v3381)))
   t31 = zext<?>(v3399)
   t32 = (v3400 << 0x36)
   t33 = (v3362 & v3279)
   t34 = (v3409 | v3402)
   t35 = (v3436 - v3418)
   t36 = zext<?>(v3471)
   t37 = zext<?>(v3474)
   t38 = concat(0x0, ((v3493 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3501)
   t40 = (v3504 << 0x1b)
   t41 = (v3475 | v3506)
   t42 = concat(0x0, ((v3532 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3536)
   t44 = zext<?>(v3544)
   t45 = (v3545 << 0x36)
   t46 = (v3513 & v3279)
   t47 = (v3560 | v3553)
   t48 = (v3593 - v3567)
   t49 = (v3627 - v3629)
   t50 = (v3639 - v3620)
   t51 = (v3649 + v3641)
   t52 = (v3620 + v3629)
   t53 = zext<?>(v3679)
   t54 = zext<?>(v3682)
   t55 = concat(0x0, ((v3699 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v3707)
   t57 = (v3710 << 0x1b)
   t58 = (v3683 | v3712)
   t59 = concat(0x0, ((v3738 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v3742)
   t61 = zext<?>(v3750)
   t62 = (v3751 << 0x36)
   t63 = (v3719 & v3416)
   t64 = (v3766 | v3759)
   t65 = (v3789 - v3782)
   t66 = (v3799 + v3791)
   t67 = (v3782 + v3629)
   t68 = (v3840 - v3773)
   t69 = zext<?>(v3865)
   t70 = zext<?>(v3870)
   t71 = concat(0x0, ((v3887 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v3895)
   t73 = (v3904 << 0x1b)
   t74 = (v3871 | v3906)
   t75 = concat(0x0, ((v3932 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3936)
   t77 = zext<?>(v3944)
   t78 = (v3945 << 0x36)
   t79 = (v3913 & v3416)
   t80 = (v3960 | v3953)
   t81 = (v3994 - v3987)
   t82 = (v4004 + v3996)
   t83 = (v3987 + v3629)
   t84 = (v3631 - v4049)
   t85 = (v4064 + v4056)
   t86 = (v4049 + v3629)
   t87 = (v4084 ^ v4082)
   t88 = (v4086 * v4082)
   t89 = (v4097 >> 0x3c)
   t90 = (v4106 >> 0x20)
   t91 = (v4108 >> (zext<64>(extract<7:0>(v4099)) & 0x3f))
   t92 = (v4115 ^ v4093)
   t93 = (v4136 * v4082)
   t94 = (v4149 ^ v4147)
   t95 = (v4151 * v4147)
   t96 = (v4162 >> 0x3c)
   t97 = (v4171 >> 0x20)
   t98 = (v4173 >> (zext<64>(extract<7:0>(v4164)) & 0x3f))
   t99 = (v4180 ^ v4158)
  t100 = (v4187 * v4147)
  t101 = (v4194 ^ v4143)
  t102 = (v4207 ^ v4205)
  t103 = (v4209 * v4205)
  t104 = (v4220 >> 0x3c)
  t105 = (v4229 >> 0x20)
  t106 = (v4231 >> (zext<64>(extract<7:0>(v4222)) & 0x3f))
  t107 = (v4245 + v4198)
  t108 = (v4238 ^ v4216)
  t109 = (v4255 * v4205)
  t110 = (v4262 ^ v4143)
  t111 = (v4275 ^ v4273)
  t112 = (v4277 * v4273)
  t113 = (v4288 >> 0x3c)
  t114 = (v4297 >> 0x20)
  t115 = (v4299 >> (zext<64>(extract<7:0>(v4290)) & 0x3f))
  t116 = (v4313 ^ v4266)
  t117 = (v4306 ^ v4284)
  t118 = (v4322 * v4273)
  t119 = (v4329 ^ v4143)
  t120 = (v4340 ^ v4333)
  t121 = (v4349 - v3967)
  t122 = (v4342 | v4315)
  t123 = concat(0x0, ((v4388 == 1) ? 0x1 : 0x0))
  t124 = (v2979 ^ v4392)
  t125 = (v4394 * v4392)
  t126 = (v4405 >> 0x3c)
  t127 = (v4414 >> 0x20)
  t128 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
  t129 = (v4423 ^ v4401)
  t130 = (v4430 * v4392)
  t131 = (v4437 ^ v4143)
  t132 = concat(0x0, ((v4463 == 1) ? 0x1 : 0x0))
  t133 = (v4477 ^ v4473)
  t134 = (v4479 * v4473)
  t135 = (v4490 >> 0x3c)
  t136 = (v4499 >> 0x20)
  t137 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
  t138 = zext<?>(v4528)
  t139 = (v4508 ^ v4486)
  t140 = (v4547 * v4473)
  t141 = (v4560 ^ v4558)
  t142 = (v4562 * v4558)
  t143 = (v4573 >> 0x3c)
  t144 = (v4582 >> 0x20)
  t145 = (v4584 >> (zext<64>(extract<7:0>(v4575)) & 0x3f))
  t146 = (v4591 ^ v4569)
  t147 = (v4598 * v4558)
  t148 = (v4554 ^ v4605)
  t149 = (v4618 ^ v4616)
  t150 = (v4620 * v4616)
  t151 = (v4631 >> 0x3c)
  t152 = (v4640 >> 0x20)
  t153 = (v4642 >> (zext<64>(extract<7:0>(v4633)) & 0x3f))
  t154 = (v4656 ^ v4609)
  t155 = (v4649 ^ v4627)
  t156 = (v4665 * v4616)
  t157 = (v4672 ^ v4605)
  t158 = (v4683 ^ v4676)
  t159 = (v4247 * v4529)
  t160 = (v4707 - v4692)
  t161 = (v4685 | v4658)
  t162 = concat(extract<63:8>(v4486), ((v4726 == 1) ? 0x1 : 0x0))
  t163 = (v4738 ^ v4736)
  t164 = (v4740 * v4736)
  t165 = (v4751 >> 0x3c)
  t166 = (v4760 >> 0x20)
  t167 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
  t168 = (v4769 ^ v4747)
  t169 = (v4789 * v4736)
  t170 = (v4796 ^ v4605)
  t171 = concat(0x0, ((v4831 == 1) ? 0x1 : 0x0))
  t172 = (v4856 ^ v4854)
  t173 = (v4858 * v4854)
  t174 = (v4869 >> 0x3c)
  t175 = (v4878 >> 0x20)
  t176 = (v4880 >> (zext<64>(extract<7:0>(v4871)) & 0x3f))
  t177 = (v4887 ^ v4865)
  t178 = (v4894 * v4854)
  t179 = (v4901 ^ v4605)
  t180 = (v4912 - v4692)
  t181 = (v4930 + v4922)
  t182 = (v4692 + v2792)
  t183 = (v4956 + v4948)
  t184 = (v5000 - v5002)
  t185 = (v4475 - v5077)
  t186 = (v5557 + v4905)
  t187 = (v5612 * v5614)
  t188 = (v5620 * v5614)
  t189 = (v5626 + v5622)
  t190 = (v5616 + v5573)
  t191 = (v5656 + v5648)
  t192 = (v5658 + v4981)
  t193 = (v5870 * v5868)
  t194 = (v5876 >> 0x20)
  t195 = (v5885 >> 0x3c)
  t196 = (v5878 >> (zext<64>(extract<7:0>(v5887)) & 0x3f))
  t197 = (v5894 ^ v5872)
  t198 = (v5901 * v5868)
  t199 = (v5908 ^ v5708)
  t200 = (v5933 * v5912)
  t201 = (v5939 ^ v5935)
  t202 = (v7495 - v6746)
  t203 = (v7529 + v7508)
  t204 = (v7536 - v6885)
  t205 = (v7544 - v7491)
  t206 = (v7560 + v7552)
  t207 = (v7578 + v7586)
  t208 = (v10622 + v10638)
  t209 = (v10640 - v10634)
  t210 = (v10666 + v10732)
  t211 = -(v11290)
  t212 = (v11302 + v11312)
  t213 = (v11373 ^ v11381)
  t214 = (v11383 - v10605)
  t215 = (v11466 - v11402)
  t216 = (v11468 - v11462)
  t217 = (v11492 + v11476)
  t218 = zext<?>(v11708)
  t219 = zext<?>(v11716)
  t220 = zext<?>(v11725)
  t221 = zext<?>(v11732)
  t222 = (v11741 >> 0x1b)
  t223 = zext<?>(v11761)
  t224 = zext<?>(v11814)
  t225 = zext<?>(v11822)
  t226 = (v11830 >> 0x1c)
  t227 = zext<?>(v11861)
  t228 = concat(0x0, (((~(v11879) & ~(v11883)) == 1) ? 0x1 : 0x0))
  t229 = concat(0x0, (((~(v11896) & ~(v11900)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v11904)
  t231 = zext<?>(v11915)
  t232 = zext<?>(v11923)
  t233 = zext<?>(v11932)
  t234 = zext<?>(v11941)
  t235 = (v11933 << 0x1c)
  t236 = (v11823 | v11949)
  t237 = (v11963 >> 0x37)
  t238 = zext<?>(v11992)
  t239 = (v12000 >> 0x38)
  t240 = concat(extract<63:8>(v11815), (((~(v12018) & ~(v12022)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v12026)
  t242 = concat(extract<63:8>(v12027), ((v12040 == 1) ? 0x1 : 0x0))
  t243 = concat(0x0, ((((~(v11879) & ~(v11883)) == 1) ? 0x1 : 0x0) & ((v12040 == 1) ? 0x1 : 0x0)))
  t244 = concat(0x0, (((((~(v11879) & ~(v11883)) == 1) ? 0x1 : 0x0) & ((v12040 == 1) ? 0x1 : 0x0)) | (((~(v12018) & ~(v12022)) == 1) ? 0x1 : 0x0)))
  t245 = concat(extract<63:8>(v11316), (((~(v12060) & ~(v12064)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v12120)
  t247 = zext<?>(v12129)
  t248 = concat(extract<63:8>(v12105), ((v12143 == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, ((((~(v11896) & ~(v11900)) == 1) ? 0x1 : 0x0) & ((v12143 == 1) ? 0x1 : 0x0)))
  t250 = concat(0x0, (((((~(v11896) & ~(v11900)) == 1) ? 0x1 : 0x0) & ((v12143 == 1) ? 0x1 : 0x0)) | (((~(v12060) & ~(v12064)) == 1) ? 0x1 : 0x0)))
  t251 = concat(0x0, ((((((~(v11896) & ~(v11900)) == 1) ? 0x1 : 0x0) & ((v12143 == 1) ? 0x1 : 0x0)) | (((~(v12060) & ~(v12064)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11992)))
  t252 = concat(0x0, (0x1d + extract<7:0>(v12002)))
  t253 = concat(0x0, ((0x1d + extract<7:0>(v12002)) + (((((~(v11879) & ~(v11883)) == 1) ? 0x1 : 0x0) & ((v12040 == 1) ? 0x1 : 0x0)) | (((~(v12018) & ~(v12022)) == 1) ? 0x1 : 0x0))))
  t254 = concat(0x0, (((0x1d + extract<7:0>(v12002)) + (((((~(v11879) & ~(v11883)) == 1) ? 0x1 : 0x0) & ((v12040 == 1) ? 0x1 : 0x0)) | (((~(v12018) & ~(v12022)) == 1) ? 0x1 : 0x0))) - ((((((~(v11896) & ~(v11900)) == 1) ? 0x1 : 0x0) & ((v12143 == 1) ? 0x1 : 0x0)) | (((~(v12060) & ~(v12064)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11992))))
  t255 = (v11956 & v12193)
  t256 = zext<?>(v12203)
  t257 = (v12204 << 0x38)
  t258 = (v12195 | v12206)
  t259 = (v12233 ^ v11381)
  t260 = (v11381 - v12213)
  t261 = (v12279 + v12213)
  t262 = (v12285 + v12326)
  t263 = (v12338 - v12330)
  t264 = (v12363 - v12326)
  t265 = -(v12326)
  t266 = (v12411 + v12435)
  t267 = (v12419 - v12447)
  t268 = (v12427 + v12447)
  t269 = (v12459 + v12469)
  t270 = -(v12492)
  t271 = (v12506 + v12492)
  t272 = (v12529 - v12357)
  t273 = (v12531 - v12350)
  t274 = (v12547 + v12539)
  t275 = (v12590 + v12586)
  t276 = (v12760 - v12736)
  t277 = (v12796 + v12776)
  t278 = (v12823 * v12825)
  t279 = (v12827 + v12831)
  t280 = (v12866 * v12825)
  t281 = (v12264 + v12831)
  t282 = (v12868 + v12831)
  t283 = (v12888 + v6814)
  t284 = (v12872 - v12862)
  t285 = (v12880 - v12862)
  t286 = (v12890 - v12862)
  t287 = (v12862 + v6862)
  t288 = (v12906 - v12930)
  t289 = (v12914 - v12930)
  t290 = (v12922 + v12930)
  t291 = (v12942 - v12960)
  t292 = (v12950 + v12960)
  t293 = (v14216 - v13467)
  t294 = (v14250 + v14229)
  t295 = (v14257 - v13606)
  t296 = (v14265 - v14212)
  t297 = (v14281 + v14273)
  t298 = (v17343 + v17359)
  t299 = -(v17939)
  t300 = (v17961 - v17935)
  t301 = (v17925 - v17985)
  t302 = (v18094 ^ v18102)
  t303 = (v18104 - v17326)
  t304 = (v18187 - v18123)
  t305 = zext<?>(v18429)
  t306 = zext<?>(v18437)
  t307 = zext<?>(v18446)
  t308 = zext<?>(v18453)
  t309 = (v18462 >> 0x1b)
  t310 = zext<?>(v18482)
  t311 = zext<?>(v18535)
  t312 = zext<?>(v18543)
  t313 = (v18551 >> 0x1c)
  t314 = zext<?>(v18582)
  t315 = concat(0x0, (((~(v18600) & ~(v18604)) == 1) ? 0x1 : 0x0))
  t316 = concat(0x0, (((~(v18617) & ~(v18621)) == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v18625)
  t318 = zext<?>(v18636)
  t319 = zext<?>(v18644)
  t320 = zext<?>(v18653)
  t321 = zext<?>(v18662)
  t322 = (v18654 << 0x1c)
  t323 = (v18544 | v18670)
  t324 = (v18684 >> 0x37)
  t325 = zext<?>(v18713)
  t326 = (v18721 >> 0x38)
  t327 = concat(extract<63:8>(v18536), (((~(v18739) & ~(v18743)) == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v18747)
  t329 = concat(extract<63:8>(v18748), ((v18761 == 1) ? 0x1 : 0x0))
  t330 = concat(0x0, ((((~(v18600) & ~(v18604)) == 1) ? 0x1 : 0x0) & ((v18761 == 1) ? 0x1 : 0x0)))
  t331 = concat(0x0, (((((~(v18600) & ~(v18604)) == 1) ? 0x1 : 0x0) & ((v18761 == 1) ? 0x1 : 0x0)) | (((~(v18739) & ~(v18743)) == 1) ? 0x1 : 0x0)))
  t332 = concat(extract<63:8>(v18037), (((~(v18781) & ~(v18785)) == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v18841)
  t334 = zext<?>(v18850)
  t335 = concat(0x7fff001ff0, ((v18864 == 1) ? 0x1 : 0x0))
  t336 = concat(0x0, ((((~(v18617) & ~(v18621)) == 1) ? 0x1 : 0x0) & ((v18864 == 1) ? 0x1 : 0x0)))
  t337 = concat(0x0, (((((~(v18617) & ~(v18621)) == 1) ? 0x1 : 0x0) & ((v18864 == 1) ? 0x1 : 0x0)) | (((~(v18781) & ~(v18785)) == 1) ? 0x1 : 0x0)))
  t338 = concat(0x0, ((((((~(v18617) & ~(v18621)) == 1) ? 0x1 : 0x0) & ((v18864 == 1) ? 0x1 : 0x0)) | (((~(v18781) & ~(v18785)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v18713)))
  t339 = concat(0x0, (0x1d + extract<7:0>(v18723)))
  t340 = concat(0x0, ((0x1d + extract<7:0>(v18723)) + (((((~(v18600) & ~(v18604)) == 1) ? 0x1 : 0x0) & ((v18761 == 1) ? 0x1 : 0x0)) | (((~(v18739) & ~(v18743)) == 1) ? 0x1 : 0x0))))
  t341 = concat(0x0, (((0x1d + extract<7:0>(v18723)) + (((((~(v18600) & ~(v18604)) == 1) ? 0x1 : 0x0) & ((v18761 == 1) ? 0x1 : 0x0)) | (((~(v18739) & ~(v18743)) == 1) ? 0x1 : 0x0))) - ((((((~(v18617) & ~(v18621)) == 1) ? 0x1 : 0x0) & ((v18864 == 1) ? 0x1 : 0x0)) | (((~(v18781) & ~(v18785)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v18713))))
  t342 = (v18677 & v18914)
  t343 = zext<?>(v18924)
  t344 = (v18925 << 0x38)
  t345 = (v18916 | v18927)
  t346 = (v18954 ^ v18102)
  t347 = (v18102 - v18934)
  t348 = (v19006 + v19047)
  t349 = (v19059 - v19051)
  t350 = (v19084 - v19047)
  t351 = (v19102 - v19047)
  t352 = (v19132 + v19156)
  t353 = -(v19213)
  t354 = (v19250 - v19078)
  t355 = (v19252 - v19071)
  t356 = (v19268 + v19260)
  t357 = (v19311 + v19307)
  t358 = (v19544 * v19546)
  t359 = (v19548 + v19552)
  t360 = (v19587 * v19546)
  t361 = (v18985 + v19552)
  t362 = (v19589 + v19552)
  t363 = (v19609 + v13535)
  t364 = (v19593 - v19583)
  t365 = (v19601 - v19583)
  t366 = (v19611 - v19583)
  t367 = (v19583 + v13583)
  t368 = (v20342 * v20340)
  t369 = (v20348 >> 0x20)
  t370 = (v20357 >> 0x3c)
  t371 = (v20350 >> (zext<64>(extract<7:0>(v20359)) & 0x3f))
  t372 = (v20366 ^ v20344)
  t373 = (v20373 * v20340)
  t374 = (v20380 ^ v20182)
  t375 = (v20408 * v20384)
  t376 = (v20414 ^ v20182)
  t377 = (v20416 ^ v20410)
  t378 = (v20430 * v20384)
  t379 = (v20436 ^ v20432)
  t380 = (v20384 * v20338)
  t381 = (v20475 - v20471)
  t382 = extract<63:56>(v2059)
  t383 = extract<55:48>(v2059)
  t384 = extract<47:40>(v2059)
  t385 = extract<39:32>(v2059)
  t386 = extract<31:24>(v2059)
  t387 = extract<23:16>(v2059)
  t388 = extract<15:8>(v2059)
  t389 = extract<63:56>(v2050)
  t390 = extract<55:48>(v2050)
  t391 = extract<47:40>(v2050)
  t392 = extract<39:32>(v2050)
  t393 = extract<31:24>(v2050)
  t394 = extract<23:16>(v2050)
  t395 = extract<15:8>(v2050)
  t396 = extract<63:56>(v2056)
  t397 = extract<55:48>(v2056)
  t398 = extract<47:40>(v2056)
  t399 = extract<39:32>(v2056)
  t400 = extract<31:24>(v2056)
  t401 = extract<23:16>(v2056)
  t402 = extract<15:8>(v2056)
  t403 = extract<63:56>(v2048)
  t404 = extract<55:48>(v2048)
  t405 = extract<47:40>(v2048)
  t406 = extract<39:32>(v2048)
  t407 = extract<31:24>(v2048)
  t408 = extract<23:16>(v2048)
  t409 = extract<15:8>(v2048)
  t410 = extract<63:56>(v2049)
  t411 = extract<55:48>(v2049)
  t412 = extract<47:40>(v2049)
  t413 = extract<39:32>(v2049)
  t414 = extract<31:24>(v2049)
  t415 = extract<23:16>(v2049)
  t416 = extract<15:8>(v2049)
  t417 = extract<63:56>(v2055)
  t418 = extract<55:48>(v2055)
  t419 = extract<47:40>(v2055)
  t420 = extract<39:32>(v2055)
  t421 = extract<31:24>(v2055)
  t422 = extract<23:16>(v2055)
  t423 = extract<15:8>(v2055)
  t424 = extract<63:56>(v2054)
  t425 = extract<55:48>(v2054)
  t426 = extract<47:40>(v2054)
  t427 = extract<39:32>(v2054)
  t428 = extract<31:24>(v2054)
  t429 = extract<23:16>(v2054)
  t430 = extract<15:8>(v2054)
  t431 = extract<63:56>(v2051)
  t432 = extract<55:48>(v2051)
  t433 = extract<47:40>(v2051)
  t434 = extract<39:32>(v2051)
  t435 = extract<31:24>(v2051)
  t436 = extract<23:16>(v2051)
  t437 = extract<15:8>(v2051)
  t438 = extract<63:56>(v2247)
  t439 = extract<55:48>(v2247)
  t440 = extract<47:40>(v2247)
  t441 = extract<39:32>(v2247)
  t442 = extract<31:24>(v2247)
  t443 = extract<23:16>(v2247)
  t444 = extract<15:8>(v2247)
  t445 = extract<63:56>(v2058)
  t446 = extract<55:48>(v2058)
  t447 = extract<47:40>(v2058)
  t448 = extract<39:32>(v2058)
  t449 = extract<31:24>(v2058)
  t450 = extract<23:16>(v2058)
  t451 = extract<15:8>(v2058)
  t452 = extract<63:56>(v2053)
  t453 = extract<55:48>(v2053)
  t454 = extract<47:40>(v2053)
  t455 = extract<39:32>(v2053)
  t456 = extract<31:24>(v2053)
  t457 = extract<23:16>(v2053)
  t458 = extract<15:8>(v2053)
  t459 = extract<63:56>(v2057)
  t460 = extract<55:48>(v2057)
  t461 = extract<47:40>(v2057)
  t462 = extract<39:32>(v2057)
  t463 = extract<31:24>(v2057)
  t464 = extract<23:16>(v2057)
  t465 = extract<15:8>(v2057)
  t466 = extract<63:56>(v2865)
  t467 = extract<55:48>(v2865)
  t468 = extract<47:40>(v2865)
  t469 = extract<39:32>(v2865)
  t470 = extract<31:24>(v2865)
  t471 = extract<23:16>(v2865)
  t472 = extract<15:8>(v2865)
  t473 = extract<63:56>(v2981)
  t474 = extract<55:48>(v2981)
  t475 = extract<47:40>(v2981)
  t476 = extract<39:32>(v2981)
  t477 = extract<31:24>(v2981)
  t478 = extract<23:16>(v2981)
  t479 = extract<15:8>(v2981)
  t480 = extract<63:56>(v3009)
  t481 = extract<55:48>(v3009)
  t482 = extract<47:40>(v3009)
  t483 = extract<39:32>(v3009)
  t484 = extract<31:24>(v3009)
  t485 = extract<23:16>(v3009)
  t486 = extract<15:8>(v3009)
  t487 = extract<63:56>(v3022)
  t488 = extract<55:48>(v3022)
  t489 = extract<47:40>(v3022)
  t490 = extract<39:32>(v3022)
  t491 = extract<31:24>(v3022)
  t492 = extract<23:16>(v3022)
  t493 = extract<15:8>(v3022)
  t494 = extract<63:56>(v3035)
  t495 = extract<55:48>(v3035)
  t496 = extract<47:40>(v3035)
  t497 = extract<39:32>(v3035)
  t498 = extract<31:24>(v3035)
  t499 = extract<23:16>(v3035)
  t500 = extract<15:8>(v3035)
  t501 = extract<63:56>(v3048)
  t502 = extract<55:48>(v3048)
  t503 = extract<47:40>(v3048)
  t504 = extract<39:32>(v3048)
  t505 = extract<31:24>(v3048)
  t506 = extract<23:16>(v3048)
  t507 = extract<15:8>(v3048)
  t508 = extract<31:0>(v2979)
  t509 = (v3117 & 0x7ffffff)
  t510 = extract<31:0>((0x8 + v2979))
  t511 = (v3130 & 0x7ffffff)
  t512 = extract<31:0>(v3145)
  t513 = (v3152 & 0x7ffffff)
  t514 = (v3133 - v3122)
  t515 = (v3171 + zext<?>(v3165))
  t516 = (v3174 & 0x7ffffff)
  t517 = (v3199 - v3155)
  t518 = extract<31:0>(v3220)
  t519 = (extract<15:0>(v3220) + zext<?>(v3229))
  t520 = zext<?>(v3268)
  t521 = extract<31:0>((0x18 + v2979))
  t522 = (v3322 & 0x7ffffff)
  t523 = (v3325 - v3122)
  t524 = (v3341 + zext<?>(v3335))
  t525 = (v3344 & 0x7ffffff)
  t526 = (v3369 - v3155)
  t527 = (extract<15:0>(v3220) + zext<?>(v3381))
  t528 = zext<?>(v3398)
  t529 = extract<63:56>(v3418)
  t530 = extract<55:48>(v3418)
  t531 = extract<47:40>(v3418)
  t532 = extract<39:32>(v3418)
  t533 = extract<31:24>(v3418)
  t534 = extract<23:16>(v3418)
  t535 = extract<15:8>(v3418)
  t536 = extract<31:0>((0x28 + v2979))
  t537 = (v3471 & 0x7ffffff)
  t538 = (v3474 - 0x28)
  t539 = extract<31:0>((v3499 + v3145))
  t540 = (v3501 & 0x7ffffff)
  t541 = (extract<31:0>(v3534) & extract<31:0>(v3499))
  t542 = (v3536 + extract<31:0>(v3220))
  t543 = extract<31:0>((0x30 + v2979))
  t544 = (v3679 & 0x7ffffff)
  t545 = (v3682 - 0x30)
  t546 = extract<31:0>((v3705 + v3145))
  t547 = (v3707 & 0x7ffffff)
  t548 = (extract<31:0>(v3740) & extract<31:0>(v3705))
  t549 = (v3742 + extract<31:0>(v3220))
  t550 = extract<63:56>(v3821)
  t551 = extract<55:48>(v3821)
  t552 = extract<47:40>(v3821)
  t553 = extract<39:32>(v3821)
  t554 = extract<31:24>(v3821)
  t555 = extract<23:16>(v3821)
  t556 = extract<15:8>(v3821)
  t557 = extract<31:0>((0x38 + v2979))
  t558 = (v3865 & 0x7ffffff)
  t559 = (v3870 - 0x38)
  t560 = (extract<31:0>(v3145) + extract<31:0>(v3893))
  t561 = (v3895 & 0x7ffffff)
  t562 = (extract<31:0>(v3934) & extract<31:0>(v3893))
  t563 = (v3936 + extract<31:0>(v3220))
  t564 = extract<63:56>(v4028)
  t565 = extract<55:48>(v4028)
  t566 = extract<47:40>(v4028)
  t567 = extract<39:32>(v4028)
  t568 = extract<31:24>(v4028)
  t569 = extract<23:16>(v4028)
  t570 = extract<15:8>(v4028)
  t571 = (v4441 - v4448)
  t572 = (extract<31:0>(v4471) & extract<31:0>(v4390))
  t573 = extract<63:56>(v4529)
  t574 = extract<55:48>(v4529)
  t575 = extract<47:40>(v4529)
  t576 = extract<39:32>(v4529)
  t577 = extract<31:24>(v4528)
  t578 = extract<23:16>(v4528)
  t579 = extract<15:8>(v4528)
  t580 = (v4809 - v4816)
  t581 = extract<63:56>(v4981)
  t582 = extract<55:48>(v4981)
  t583 = extract<47:40>(v4981)
  t584 = extract<39:32>(v4981)
  t585 = extract<31:24>(v4981)
  t586 = extract<23:16>(v4981)
  t587 = extract<15:8>(v4981)
  t588 = extract<63:56>(v5023)
  t589 = extract<55:48>(v5023)
  t590 = extract<47:40>(v5023)
  t591 = extract<39:32>(v5023)
  t592 = extract<31:24>(v5023)
  t593 = extract<23:16>(v5023)
  t594 = extract<15:8>(v5023)
  t595 = extract<63:56>(v5091)
  t596 = extract<55:48>(v5091)
  t597 = extract<47:40>(v5091)
  t598 = extract<39:32>(v5091)
  t599 = extract<31:24>(v5091)
  t600 = extract<23:16>(v5091)
  t601 = extract<15:8>(v5091)
  t602 = extract<63:56>(v5315)
  t603 = extract<55:48>(v5315)
  t604 = extract<47:40>(v5315)
  t605 = extract<39:32>(v5315)
  t606 = extract<31:24>(v5315)
  t607 = extract<23:16>(v5315)
  t608 = extract<15:8>(v5315)
  t609 = extract<63:56>(v5328)
  t610 = extract<55:48>(v5328)
  t611 = extract<47:40>(v5328)
  t612 = extract<39:32>(v5328)
  t613 = extract<31:24>(v5328)
  t614 = extract<23:16>(v5328)
  t615 = extract<15:8>(v5328)
  t616 = extract<63:56>(v5481)
  t617 = extract<55:48>(v5481)
  t618 = extract<47:40>(v5481)
  t619 = extract<39:32>(v5481)
  t620 = extract<31:24>(v5481)
  t621 = extract<23:16>(v5481)
  t622 = extract<15:8>(v5481)
  t623 = extract<63:56>(v5724)
  t624 = extract<55:48>(v5724)
  t625 = extract<47:40>(v5724)
  t626 = extract<39:32>(v5724)
  t627 = extract<31:24>(v5724)
  t628 = extract<23:16>(v5724)
  t629 = extract<15:8>(v5724)
  t630 = extract<63:56>(v5728)
  t631 = extract<55:48>(v5728)
  t632 = extract<47:40>(v5728)
  t633 = extract<39:32>(v5728)
  t634 = extract<31:24>(v5728)
  t635 = extract<23:16>(v5728)
  t636 = extract<15:8>(v5728)
  t637 = extract<63:56>(v5744)
  t638 = extract<55:48>(v5744)
  t639 = extract<47:40>(v5744)
  t640 = extract<39:32>(v5744)
  t641 = extract<31:24>(v5744)
  t642 = extract<23:16>(v5744)
  t643 = extract<15:8>(v5744)
  t644 = extract<63:56>(v5702)
  t645 = extract<55:48>(v5702)
  t646 = extract<47:40>(v5702)
  t647 = extract<39:32>(v5702)
  t648 = extract<31:24>(v5702)
  t649 = extract<23:16>(v5702)
  t650 = extract<15:8>(v5702)
  t651 = extract<63:56>(v5736)
  t652 = extract<55:48>(v5736)
  t653 = extract<47:40>(v5736)
  t654 = extract<39:32>(v5736)
  t655 = extract<31:24>(v5736)
  t656 = extract<23:16>(v5736)
  t657 = extract<15:8>(v5736)
  t658 = extract<63:56>(v5984)
  t659 = extract<55:48>(v5984)
  t660 = extract<47:40>(v5984)
  t661 = extract<39:32>(v5984)
  t662 = extract<31:24>(v5984)
  t663 = extract<23:16>(v5984)
  t664 = extract<15:8>(v5984)
  t665 = extract<63:56>(v5981)
  t666 = extract<55:48>(v5981)
  t667 = extract<47:40>(v5981)
  t668 = extract<39:32>(v5981)
  t669 = extract<31:24>(v5981)
  t670 = extract<23:16>(v5981)
  t671 = extract<15:8>(v5981)
  t672 = extract<63:56>(v5941)
  t673 = extract<55:48>(v5941)
  t674 = extract<47:40>(v5941)
  t675 = extract<39:32>(v5941)
  t676 = extract<31:24>(v5941)
  t677 = extract<23:16>(v5941)
  t678 = extract<15:8>(v5941)
  t679 = extract<63:56>(v5996)
  t680 = extract<55:48>(v5996)
  t681 = extract<47:40>(v5996)
  t682 = extract<39:32>(v5996)
  t683 = extract<31:24>(v5996)
  t684 = extract<23:16>(v5996)
  t685 = extract<15:8>(v5996)
  t686 = extract<63:56>(v5993)
  t687 = extract<55:48>(v5993)
  t688 = extract<47:40>(v5993)
  t689 = extract<39:32>(v5993)
  t690 = extract<31:24>(v5993)
  t691 = extract<23:16>(v5993)
  t692 = extract<15:8>(v5993)
  t693 = extract<63:56>(v5935)
  t694 = extract<55:48>(v5935)
  t695 = extract<47:40>(v5935)
  t696 = extract<39:32>(v5935)
  t697 = extract<31:24>(v5935)
  t698 = extract<23:16>(v5935)
  t699 = extract<15:8>(v5935)
  t700 = extract<63:56>(v6188)
  t701 = extract<55:48>(v6188)
  t702 = extract<47:40>(v6188)
  t703 = extract<39:32>(v6188)
  t704 = extract<31:24>(v6188)
  t705 = extract<23:16>(v6188)
  t706 = extract<15:8>(v6188)
  t707 = extract<63:56>(v5987)
  t708 = extract<55:48>(v5987)
  t709 = extract<47:40>(v5987)
  t710 = extract<39:32>(v5987)
  t711 = extract<31:24>(v5987)
  t712 = extract<23:16>(v5987)
  t713 = extract<15:8>(v5987)
  t714 = extract<63:56>(v5748)
  t715 = extract<55:48>(v5748)
  t716 = extract<47:40>(v5748)
  t717 = extract<39:32>(v5748)
  t718 = extract<31:24>(v5748)
  t719 = extract<23:16>(v5748)
  t720 = extract<15:8>(v5748)
  t721 = extract<63:56>(v5758)
  t722 = extract<55:48>(v5758)
  t723 = extract<47:40>(v5758)
  t724 = extract<39:32>(v5758)
  t725 = extract<31:24>(v5758)
  t726 = extract<23:16>(v5758)
  t727 = extract<15:8>(v5758)
  t728 = extract<63:56>(v6971)
  t729 = extract<55:48>(v6971)
  t730 = extract<47:40>(v6971)
  t731 = extract<39:32>(v6971)
  t732 = extract<31:24>(v6971)
  t733 = extract<23:16>(v6971)
  t734 = extract<15:8>(v6971)
  t735 = extract<63:56>(v7010)
  t736 = extract<55:48>(v7010)
  t737 = extract<47:40>(v7010)
  t738 = extract<39:32>(v7010)
  t739 = extract<31:24>(v7010)
  t740 = extract<23:16>(v7010)
  t741 = extract<15:8>(v7010)
  t742 = extract<63:56>(v7036)
  t743 = extract<55:48>(v7036)
  t744 = extract<47:40>(v7036)
  t745 = extract<39:32>(v7036)
  t746 = extract<31:24>(v7036)
  t747 = extract<23:16>(v7036)
  t748 = extract<15:8>(v7036)
  t749 = extract<63:56>(v7049)
  t750 = extract<55:48>(v7049)
  t751 = extract<47:40>(v7049)
  t752 = extract<39:32>(v7049)
  t753 = extract<31:24>(v7049)
  t754 = extract<23:16>(v7049)
  t755 = extract<15:8>(v7049)
  t756 = extract<63:56>(v7062)
  t757 = extract<55:48>(v7062)
  t758 = extract<47:40>(v7062)
  t759 = extract<39:32>(v7062)
  t760 = extract<31:24>(v7062)
  t761 = extract<23:16>(v7062)
  t762 = extract<15:8>(v7062)
  t763 = extract<63:56>(v7075)
  t764 = extract<55:48>(v7075)
  t765 = extract<47:40>(v7075)
  t766 = extract<39:32>(v7075)
  t767 = extract<31:24>(v7075)
  t768 = extract<23:16>(v7075)
  t769 = extract<15:8>(v7075)
  t770 = extract<63:56>(v7101)
  t771 = extract<55:48>(v7101)
  t772 = extract<47:40>(v7101)
  t773 = extract<39:32>(v7101)
  t774 = extract<31:24>(v7101)
  t775 = extract<23:16>(v7101)
  t776 = extract<15:8>(v7101)
  t777 = extract<63:56>(v7508)
  t778 = extract<55:48>(v7508)
  t779 = extract<47:40>(v7508)
  t780 = extract<39:32>(v7508)
  t781 = extract<31:24>(v7508)
  t782 = extract<23:16>(v7508)
  t783 = extract<15:8>(v7508)
  t784 = extract<63:56>(v10736)
  t785 = extract<55:48>(v10736)
  t786 = extract<47:40>(v10736)
  t787 = extract<39:32>(v10736)
  t788 = extract<31:24>(v10736)
  t789 = extract<23:16>(v10736)
  t790 = extract<15:8>(v10736)
  t791 = extract<63:56>(v11496)
  t792 = extract<55:48>(v11496)
  t793 = extract<47:40>(v11496)
  t794 = extract<39:32>(v11496)
  t795 = extract<31:24>(v11496)
  t796 = extract<23:16>(v11496)
  t797 = extract<15:8>(v11496)
  t798 = (0xce194fb & extract<31:0>(v11381))
  t799 = (v11708 + v11708)
  t800 = extract<31:0>((v11698 + v11381))
  t801 = (v11725 - v11716)
  t802 = (extract<31:0>(v11743) & 0xaee8b6e1)
  t803 = (v11725 & 0xfffffff)
  t804 = (v11732 & 0xfffffff)
  t805 = (0xd7745b70 + extract<31:0>(v11832))
  t806 = (0xce194fb - v11814)
  t807 = (v11822 - v11814)
  t808 = (v11861 + extract<31:0>(v11885))
  t809 = (v11904 & 0xfffffff)
  t810 = (v11904 - v11761)
  t811 = (v11923 - extract<31:0>(v11902))
  t812 = (0xfffffff & v11932)
  t813 = (extract<31:0>(v11965) & 0x3a)
  t814 = (0x7745b70 - v11915)
  t815 = (extract<31:0>(v11832) + extract<31:0>(v11885))
  t816 = (v12026 & 0xfffffff)
  t817 = (v11941 - v11915)
  t818 = extract<63:56>(v12081)
  t819 = extract<55:48>(v12081)
  t820 = extract<47:40>(v12081)
  t821 = extract<39:32>(v12081)
  t822 = extract<31:24>(v12081)
  t823 = extract<23:16>(v12081)
  t824 = extract<15:8>(v12081)
  t825 = extract<63:56>(v11316)
  t826 = extract<55:48>(v11316)
  t827 = extract<47:40>(v11316)
  t828 = extract<39:32>(v11316)
  t829 = extract<31:24>(v11316)
  t830 = extract<23:16>(v11316)
  t831 = extract<15:8>(v11316)
  t832 = extract<63:56>(v12105)
  t833 = extract<55:48>(v12105)
  t834 = extract<47:40>(v12105)
  t835 = extract<39:32>(v12105)
  t836 = extract<31:24>(v12105)
  t837 = extract<23:16>(v12105)
  t838 = extract<15:8>(v12105)
  t839 = (v11761 + extract<31:0>(v11902))
  t840 = -(v12120)
  t841 = (v12129 & 0xfffffff)
  t842 = (((0x1d + extract<7:0>(v12002)) + (((((~(v11879) & ~(v11883)) == 1) ? 0x1 : 0x0) & ((v12040 == 1) ? 0x1 : 0x0)) | (((~(v12018) & ~(v12022)) == 1) ? 0x1 : 0x0))) - ((((((~(v11896) & ~(v11900)) == 1) ? 0x1 : 0x0) & ((v12143 == 1) ? 0x1 : 0x0)) | (((~(v12060) & ~(v12064)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11992)))
  t843 = zext<?>(v12202)
  t844 = extract<63:56>(v12295)
  t845 = extract<55:48>(v12295)
  t846 = extract<47:40>(v12295)
  t847 = extract<39:32>(v12295)
  t848 = extract<31:24>(v12295)
  t849 = extract<23:16>(v12295)
  t850 = extract<15:8>(v12295)
  t851 = extract<63:56>(v12473)
  t852 = extract<55:48>(v12473)
  t853 = extract<47:40>(v12473)
  t854 = extract<39:32>(v12473)
  t855 = extract<31:24>(v12473)
  t856 = extract<23:16>(v12473)
  t857 = extract<15:8>(v12473)
  t858 = extract<63:56>(v12510)
  t859 = extract<55:48>(v12510)
  t860 = extract<47:40>(v12510)
  t861 = extract<39:32>(v12510)
  t862 = extract<31:24>(v12510)
  t863 = extract<23:16>(v12510)
  t864 = extract<15:8>(v12510)
  t865 = extract<63:56>(v12598)
  t866 = extract<55:48>(v12598)
  t867 = extract<47:40>(v12598)
  t868 = extract<39:32>(v12598)
  t869 = extract<31:24>(v12598)
  t870 = extract<23:16>(v12598)
  t871 = extract<15:8>(v12598)
  t872 = extract<63:56>(v12804)
  t873 = extract<55:48>(v12804)
  t874 = extract<47:40>(v12804)
  t875 = extract<39:32>(v12804)
  t876 = extract<31:24>(v12804)
  t877 = extract<23:16>(v12804)
  t878 = extract<15:8>(v12804)
  t879 = extract<63:56>(v12986)
  t880 = extract<55:48>(v12986)
  t881 = extract<47:40>(v12986)
  t882 = extract<39:32>(v12986)
  t883 = extract<31:24>(v12986)
  t884 = extract<23:16>(v12986)
  t885 = extract<15:8>(v12986)
  t886 = extract<63:56>(v13040)
  t887 = extract<55:48>(v13040)
  t888 = extract<47:40>(v13040)
  t889 = extract<39:32>(v13040)
  t890 = extract<31:24>(v13040)
  t891 = extract<23:16>(v13040)
  t892 = extract<15:8>(v13040)
  t893 = extract<63:56>(v13427)
  t894 = extract<55:48>(v13427)
  t895 = extract<47:40>(v13427)
  t896 = extract<39:32>(v13427)
  t897 = extract<31:24>(v13427)
  t898 = extract<23:16>(v13427)
  t899 = extract<15:8>(v13427)
  t900 = extract<63:56>(v13692)
  t901 = extract<55:48>(v13692)
  t902 = extract<47:40>(v13692)
  t903 = extract<39:32>(v13692)
  t904 = extract<31:24>(v13692)
  t905 = extract<23:16>(v13692)
  t906 = extract<15:8>(v13692)
  t907 = extract<63:56>(v13705)
  t908 = extract<55:48>(v13705)
  t909 = extract<47:40>(v13705)
  t910 = extract<39:32>(v13705)
  t911 = extract<31:24>(v13705)
  t912 = extract<23:16>(v13705)
  t913 = extract<15:8>(v13705)
  t914 = extract<63:56>(v13731)
  t915 = extract<55:48>(v13731)
  t916 = extract<47:40>(v13731)
  t917 = extract<39:32>(v13731)
  t918 = extract<31:24>(v13731)
  t919 = extract<23:16>(v13731)
  t920 = extract<15:8>(v13731)
  t921 = extract<63:56>(v13744)
  t922 = extract<55:48>(v13744)
  t923 = extract<47:40>(v13744)
  t924 = extract<39:32>(v13744)
  t925 = extract<31:24>(v13744)
  t926 = extract<23:16>(v13744)
  t927 = extract<15:8>(v13744)
  t928 = extract<63:56>(v13757)
  t929 = extract<55:48>(v13757)
  t930 = extract<47:40>(v13757)
  t931 = extract<39:32>(v13757)
  t932 = extract<31:24>(v13757)
  t933 = extract<23:16>(v13757)
  t934 = extract<15:8>(v13757)
  t935 = extract<63:56>(v13770)
  t936 = extract<55:48>(v13770)
  t937 = extract<47:40>(v13770)
  t938 = extract<39:32>(v13770)
  t939 = extract<31:24>(v13770)
  t940 = extract<23:16>(v13770)
  t941 = extract<15:8>(v13770)
  t942 = extract<63:56>(v13783)
  t943 = extract<55:48>(v13783)
  t944 = extract<47:40>(v13783)
  t945 = extract<39:32>(v13783)
  t946 = extract<31:24>(v13783)
  t947 = extract<23:16>(v13783)
  t948 = extract<15:8>(v13783)
  t949 = extract<63:56>(v13796)
  t950 = extract<55:48>(v13796)
  t951 = extract<47:40>(v13796)
  t952 = extract<39:32>(v13796)
  t953 = extract<31:24>(v13796)
  t954 = extract<23:16>(v13796)
  t955 = extract<15:8>(v13796)
  t956 = extract<63:56>(v13822)
  t957 = extract<55:48>(v13822)
  t958 = extract<47:40>(v13822)
  t959 = extract<39:32>(v13822)
  t960 = extract<31:24>(v13822)
  t961 = extract<23:16>(v13822)
  t962 = extract<15:8>(v13822)
  t963 = extract<63:56>(v14229)
  t964 = extract<55:48>(v14229)
  t965 = extract<47:40>(v14229)
  t966 = extract<39:32>(v14229)
  t967 = extract<31:24>(v14229)
  t968 = extract<23:16>(v14229)
  t969 = extract<15:8>(v14229)
  t970 = (0xce194fb & extract<31:0>(v18102))
  t971 = (v18429 + v18429)
  t972 = extract<31:0>((v18419 + v18102))
  t973 = (v18446 - v18437)
  t974 = (extract<31:0>(v18464) & 0xaee8b6e1)
  t975 = (v18446 & 0xfffffff)
  t976 = (v18453 & 0xfffffff)
  t977 = (0xd7745b70 + extract<31:0>(v18553))
  t978 = (0xce194fb - v18535)
  t979 = (v18543 - v18535)
  t980 = (v18582 + extract<31:0>(v18606))
  t981 = (v18625 & 0xfffffff)
  t982 = (v18625 - v18482)
  t983 = (v18644 - extract<31:0>(v18623))
  t984 = (0xfffffff & v18653)
  t985 = (extract<31:0>(v18686) & 0x3a)
  t986 = (0x7745b70 - v18636)
  t987 = (extract<31:0>(v18553) + extract<31:0>(v18606))
  t988 = (v18747 & 0xfffffff)
  t989 = (v18662 - v18636)
  t990 = extract<63:56>(v18037)
  t991 = extract<55:48>(v18037)
  t992 = extract<47:40>(v18037)
  t993 = extract<39:32>(v18037)
  t994 = extract<31:24>(v18037)
  t995 = extract<23:16>(v18037)
  t996 = extract<15:8>(v18037)
  t997 = (v18482 + extract<31:0>(v18623))
  t998 = -(v18841)
  t999 = (v18850 & 0xfffffff)
  t1000 = (((0x1d + extract<7:0>(v18723)) + (((((~(v18600) & ~(v18604)) == 1) ? 0x1 : 0x0) & ((v18761 == 1) ? 0x1 : 0x0)) | (((~(v18739) & ~(v18743)) == 1) ? 0x1 : 0x0))) - ((((((~(v18617) & ~(v18621)) == 1) ? 0x1 : 0x0) & ((v18864 == 1) ? 0x1 : 0x0)) | (((~(v18781) & ~(v18785)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v18713)))
  t1001 = zext<?>(v18923)
  t1002 = extract<63:56>(v19016)
  t1003 = extract<55:48>(v19016)
  t1004 = extract<47:40>(v19016)
  t1005 = extract<39:32>(v19016)
  t1006 = extract<31:24>(v19016)
  t1007 = extract<23:16>(v19016)
  t1008 = extract<15:8>(v19016)
  t1009 = extract<63:56>(v19194)
  t1010 = extract<55:48>(v19194)
  t1011 = extract<47:40>(v19194)
  t1012 = extract<39:32>(v19194)
  t1013 = extract<31:24>(v19194)
  t1014 = extract<23:16>(v19194)
  t1015 = extract<15:8>(v19194)
  t1016 = extract<63:56>(v19231)
  t1017 = extract<55:48>(v19231)
  t1018 = extract<47:40>(v19231)
  t1019 = extract<39:32>(v19231)
  t1020 = extract<31:24>(v19231)
  t1021 = extract<23:16>(v19231)
  t1022 = extract<15:8>(v19231)
  t1023 = extract<63:56>(v19319)
  t1024 = extract<55:48>(v19319)
  t1025 = extract<47:40>(v19319)
  t1026 = extract<39:32>(v19319)
  t1027 = extract<31:24>(v19319)
  t1028 = extract<23:16>(v19319)
  t1029 = extract<15:8>(v19319)
  t1030 = extract<63:56>(v19707)
  t1031 = extract<55:48>(v19707)
  t1032 = extract<47:40>(v19707)
  t1033 = extract<39:32>(v19707)
  t1034 = extract<31:24>(v19707)
  t1035 = extract<23:16>(v19707)
  t1036 = extract<15:8>(v19707)
  t1037 = extract<63:56>(v19761)
  t1038 = extract<55:48>(v19761)
  t1039 = extract<47:40>(v19761)
  t1040 = extract<39:32>(v19761)
  t1041 = extract<31:24>(v19761)
  t1042 = extract<23:16>(v19761)
  t1043 = extract<15:8>(v19761)
  t1044 = extract<63:56>(v20188)
  t1045 = extract<55:48>(v20188)
  t1046 = extract<47:40>(v20188)
  t1047 = extract<39:32>(v20188)
  t1048 = extract<31:24>(v20188)
  t1049 = extract<23:16>(v20188)
  t1050 = extract<15:8>(v20188)
  t1051 = extract<63:56>(v20192)
  t1052 = extract<55:48>(v20192)
  t1053 = extract<47:40>(v20192)
  t1054 = extract<39:32>(v20192)
  t1055 = extract<31:24>(v20192)
  t1056 = extract<23:16>(v20192)
  t1057 = extract<15:8>(v20192)
  t1058 = extract<63:56>(v20212)
  t1059 = extract<55:48>(v20212)
  t1060 = extract<47:40>(v20212)
  t1061 = extract<39:32>(v20212)
  t1062 = extract<31:24>(v20212)
  t1063 = extract<23:16>(v20212)
  t1064 = extract<15:8>(v20212)
  t1065 = extract<63:56>(v20208)
  t1066 = extract<55:48>(v20208)
  t1067 = extract<47:40>(v20208)
  t1068 = extract<39:32>(v20208)
  t1069 = extract<31:24>(v20208)
  t1070 = extract<23:16>(v20208)
  t1071 = extract<15:8>(v20208)
  t1072 = extract<63:56>(v20200)
  t1073 = extract<55:48>(v20200)
  t1074 = extract<47:40>(v20200)
  t1075 = extract<39:32>(v20200)
  t1076 = extract<31:24>(v20200)
  t1077 = extract<23:16>(v20200)
  t1078 = extract<15:8>(v20200)
  t1079 = extract<7:0>(v20477)
  t1080 = (0x2 * extract<7:0>(v20477))
  t1081 = (0x3 * extract<7:0>(v20477))
  t1082 = (0x4 * extract<7:0>(v20477))
  t1083 = (0x5 * extract<7:0>(v20477))
  t1084 = (0x6 * extract<7:0>(v20477))
  t1085 = (0x7 * extract<7:0>(v20477))
  t1086 = (0x8 * extract<7:0>(v20477))
  t1087 = (0x9 * extract<7:0>(v20477))
  t1088 = (0xa * extract<7:0>(v20477))
  t1089 = (0xb * extract<7:0>(v20477))
  t1090 = (0xc * extract<7:0>(v20477))
  t1091 = (0xd * extract<7:0>(v20477))
  t1092 = (0xe * extract<7:0>(v20477))
  t1093 = (0xf * extract<7:0>(v20477))
  t1094 = (0x10 * extract<7:0>(v20477))
  t1095 = (0x11 * extract<7:0>(v20477))
  t1096 = (0x12 * extract<7:0>(v20477))
  t1097 = (0x13 * extract<7:0>(v20477))
  t1098 = (0x14 * extract<7:0>(v20477))
  t1099 = (0x15 * extract<7:0>(v20477))
  t1100 = (0x16 * extract<7:0>(v20477))
  t1101 = (0x17 * extract<7:0>(v20477))
  t1102 = (0x18 * extract<7:0>(v20477))
  t1103 = (0x19 * extract<7:0>(v20477))
  t1104 = (0x1a * extract<7:0>(v20477))
  t1105 = (0x1b * extract<7:0>(v20477))
  t1106 = (0x1c * extract<7:0>(v20477))
  t1107 = (0x1d * extract<7:0>(v20477))
  t1108 = (0x1e * extract<7:0>(v20477))
  t1109 = (0x1f * extract<7:0>(v20477))
  t1110 = (0x20 * extract<7:0>(v20477))
  t1111 = (0x21 * extract<7:0>(v20477))
  t1112 = (0x22 * extract<7:0>(v20477))
  t1113 = (0x23 * extract<7:0>(v20477))
  t1114 = (0x24 * extract<7:0>(v20477))
  t1115 = (0x25 * extract<7:0>(v20477))
  t1116 = (0x26 * extract<7:0>(v20477))
  t1117 = (0x27 * extract<7:0>(v20477))
  t1118 = (0x28 * extract<7:0>(v20477))
  t1119 = (0x29 * extract<7:0>(v20477))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f2985f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e2621c: mov rbp, rsp
    rbp = v2770;

    // 0x180e26226: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180e2622e: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180e26236: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180e26256: mov rdx, rax
    rdx = v2828;

    // 0x180e26259: mov r11, rax
    r11 = v2828;

    // 0x180e2625c: sub rdx, rdi
    rdx = v2830;

    // 0x180e2627d: xor rcx, qword ptr [r12 + 0x120]
    rcx = t1;

    // 0x180e26297: mov rsi, rdi
    rsi = v2805;

    // 0x180e2629a: mov r13, rdi
    r13 = v2805;

    // 0x180e262b2: or rax, rsi
    rax = v2896;

    // 0x180e262b5: mov rsi, r13
    rsi = v2905;

    // 0x180e262be: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180e262c3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180e262d5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180e262e1: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180e262ea: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180e262f6: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180e26302: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180e2632a: or rax, rdx
    rax = v3091;

    // 0x180e26334: mov edi, r14d
    rdi = t2;

    // 0x180e2633c: and edi, edx
    rdi = t3;

    // 0x180e2633e: lea r9d, [r14 + 8]
    r9 = t4;

    // 0x180e26342: and r9d, edx
    r9 = t5;

    // 0x180e2634a: mov rdx, r14
    rdx = v2979;

    // 0x180e2634d: shr rdx, 0x1b
    rdx = t6;

    // 0x180e26351: mov esi, edx
    rsi = t7;

    // 0x180e26353: and esi, ecx
    rsi = t8;

    // 0x180e26358: mov r10d, edx
    r10 = t9;

    // 0x180e2635b: adc r10d, 0
    r10 = t10;

    // 0x180e2635f: mov ebx, r10d
    rbx = t10;

    // 0x180e26362: shl r10, 0x1b
    r10 = t11;

    // 0x180e26366: or r9, r10
    r9 = t12;

    // 0x180e26369: and ebx, ecx
    rbx = t13;

    // 0x180e2636f: mov r12, r14
    r12 = v2979;

    // 0x180e26372: shr r12, 0x36
    r12 = t14;

    // 0x180e26378: mov ebx, r12d
    rbx = t15;

    // 0x180e2637b: adc bx, 0
    rbx = t16;

    // 0x180e26387: movzx eax, bx
    rax = t17;

    // 0x180e2638a: shl rax, 0x36
    rax = t18;

    // 0x180e26398: and r9, r10
    r9 = t19;

    // 0x180e2639b: or r9, rax
    r9 = t20;

    // 0x180e263a2: mov rax, r11
    rax = v3295;

    // 0x180e263a5: sub rax, r9
    rax = t21;

    // 0x180e263b0: lea r9d, [r14 + 0x18]
    r9 = t22;

    // 0x180e263b4: and r9d, ecx
    r9 = t23;

    // 0x180e263ba: mov eax, edx
    rax = t24;

    // 0x180e263bc: adc eax, 0
    rax = t25;

    // 0x180e263bf: mov edi, eax
    rdi = t25;

    // 0x180e263c1: shl rax, 0x1b
    rax = t26;

    // 0x180e263c5: or r9, rax
    r9 = t27;

    // 0x180e263c8: and edi, ecx
    rdi = t28;

    // 0x180e263d1: mov eax, r12d
    rax = t29;

    // 0x180e263d4: adc ax, 0
    rax = t30;

    // 0x180e263d8: movzx eax, ax
    rax = t31;

    // 0x180e263db: shl rax, 0x36
    rax = t32;

    // 0x180e263df: and r9, r10
    r9 = t33;

    // 0x180e263e2: mov r13, r10
    r13 = v3279;

    // 0x180e263e5: or r9, rax
    r9 = t34;

    // 0x180e263ec: mov rax, r11
    rax = v3295;

    // 0x180e263ef: mov rcx, r11
    rcx = v3295;

    // 0x180e263f2: sub rax, r9
    rax = t35;

    // 0x180e263fe: lea eax, [r14 + 0x28]
    rax = t36;

    // 0x180e26402: and eax, ebx
    rax = t37;

    // 0x180e2640f: setb sil
    rsi = t38;

    // 0x180e26413: lea edi, [rsi + rdx]
    rdi = t39;

    // 0x180e26416: mov r9, rdi
    r9 = v3502;

    // 0x180e26419: shl r9, 0x1b
    r9 = t40;

    // 0x180e2641d: or rax, r9
    rax = t41;

    // 0x180e26429: sete r9b
    r9 = t42;

    // 0x180e2642d: and r9d, esi
    r9 = t43;

    // 0x180e26430: add r9d, r12d
    r9 = t44;

    // 0x180e26433: shl r9, 0x36
    r9 = t45;

    // 0x180e26437: and rax, r10
    rax = t46;

    // 0x180e2643a: or rax, r9
    rax = t47;

    // 0x180e26457: mov rsi, rcx
    rsi = v3438;

    // 0x180e2645a: sub rsi, rax
    rsi = t48;

    // 0x180e26472: mov rax, rcx
    rax = v3438;

    // 0x180e26475: mov rcx, qword ptr [rbp - 8]
    rcx = v3048;

    // 0x180e26479: sub rax, rcx
    rax = t49;

    // 0x180e2647c: mov rsi, rax
    rsi = v3631;

    // 0x180e2647f: sub rsi, rbx
    rsi = t50;

    // 0x180e2648c: add rdi, rsi
    rdi = t51;

    // 0x180e26493: add rbx, rcx
    rbx = t52;

    // 0x180e26496: add rbx, rdi
    rbx = v3663;

    // 0x180e26499: lea r10d, [r14 + 0x30]
    r10 = t53;

    // 0x180e2649d: and r10d, r11d
    r10 = t54;

    // 0x180e264a6: setb sil
    rsi = t55;

    // 0x180e264aa: lea r9d, [rsi + rdx]
    r9 = t56;

    // 0x180e264ae: mov r11, r9
    r11 = v3708;

    // 0x180e264b1: shl r11, 0x1b
    r11 = t57;

    // 0x180e264b5: or r10, r11
    r10 = t58;

    // 0x180e264c2: sete r11b
    r11 = t59;

    // 0x180e264c6: and r11d, esi
    r11 = t60;

    // 0x180e264c9: add r11d, r12d
    r11 = t61;

    // 0x180e264cc: shl r11, 0x36
    r11 = t62;

    // 0x180e264d0: and r10, r13
    r10 = t63;

    // 0x180e264d3: or r10, r11
    r10 = t64;

    // 0x180e264e3: mov rsi, rax
    rsi = v3631;

    // 0x180e264e6: sub rsi, rdi
    rsi = t65;

    // 0x180e264f3: add r9, rsi
    r9 = t66;

    // 0x180e264fa: add rdi, rcx
    rdi = t67;

    // 0x180e264fd: add rdi, r9
    rdi = v3813;

    // 0x180e26508: sub rsi, r10
    rsi = t68;

    // 0x180e26513: lea r9d, [r14 + 0x38]
    r9 = t69;

    // 0x180e2651c: and r9d, esi
    r9 = t70;

    // 0x180e26525: setb sil
    rsi = t71;

    // 0x180e26529: add edx, esi
    rdx = t72;

    // 0x180e2652b: mov r11, rdx
    r11 = v3896;

    // 0x180e2652e: shl r11, 0x1b
    r11 = t73;

    // 0x180e26532: or r9, r11
    r9 = t74;

    // 0x180e2653e: sete r11b
    r11 = t75;

    // 0x180e26542: and r11d, esi
    r11 = t76;

    // 0x180e26545: add r11d, r12d
    r11 = t77;

    // 0x180e26548: shl r11, 0x36
    r11 = t78;

    // 0x180e2654c: and r9, r13
    r9 = t79;

    // 0x180e2654f: or r9, r11
    r9 = t80;

    // 0x180e26563: mov rdx, rax
    rdx = v3631;

    // 0x180e26566: sub rdx, r11
    rdx = t81;

    // 0x180e26573: add rsi, rdx
    rsi = t82;

    // 0x180e26576: mov rdi, r15
    rdi = v2826;

    // 0x180e2657d: add r11, rcx
    r11 = t83;

    // 0x180e26580: add r11, rsi
    r11 = v4020;

    // 0x180e26594: sub rax, r15
    rax = t84;

    // 0x180e265a1: add rdx, rax
    rdx = t85;

    // 0x180e265a4: add r15, rcx
    r15 = t86;

    // 0x180e265b1: mov r12, r14
    r12 = v2979;

    // 0x180e265b4: xor r12, rsi
    r12 = t87;

    // 0x180e265b7: imul r12, rsi
    r12 = t88;

    // 0x180e265bb: mov rcx, r12
    rcx = v4093;

    // 0x180e265be: shr rcx, 0x3c
    rcx = t89;

    // 0x180e265c2: mov rax, r12
    rax = v4093;

    // 0x180e265c5: shr rax, 0x20
    rax = t90;

    // 0x180e265c9: shr rax, cl
    rax = t91;

    // 0x180e265d0: mov r11, rdi
    r11 = v4014;

    // 0x180e265d3: add r15, rdx
    r15 = v4074;

    // 0x180e265d6: xor rax, r12
    rax = t92;

    // 0x180e265d9: imul rax, rsi
    rax = t93;

    // 0x180e265e7: mov rsi, r14
    rsi = v2979;

    // 0x180e265ea: xor rsi, rdx
    rsi = t94;

    // 0x180e265ed: imul rsi, rdx
    rsi = t95;

    // 0x180e265f1: mov rcx, rsi
    rcx = v4158;

    // 0x180e265f4: shr rcx, 0x3c
    rcx = t96;

    // 0x180e265f8: mov r12, rsi
    r12 = v4158;

    // 0x180e265fb: shr r12, 0x20
    r12 = t97;

    // 0x180e265ff: shr r12, cl
    r12 = t98;

    // 0x180e26602: xor r12, rsi
    r12 = t99;

    // 0x180e26605: imul r12, rdx
    r12 = t100;

    // 0x180e26609: xor r12, rax
    r12 = t101;

    // 0x180e26616: mov r8, r14
    r8 = v2979;

    // 0x180e26619: xor r8, rdi
    r8 = t102;

    // 0x180e2661c: imul r8, rdi
    r8 = t103;

    // 0x180e26620: mov rcx, r8
    rcx = v4216;

    // 0x180e26623: shr rcx, 0x3c
    rcx = t104;

    // 0x180e26627: mov rsi, r8
    rsi = v4216;

    // 0x180e2662a: shr rsi, 0x20
    rsi = t105;

    // 0x180e2662e: shr rsi, cl
    rsi = t106;

    // 0x180e2663b: add rdx, r12
    rdx = t107;

    // 0x180e2663e: xor rsi, r8
    rsi = t108;

    // 0x180e26641: imul rsi, rdi
    rsi = t109;

    // 0x180e26645: xor rsi, rax
    rsi = t110;

    // 0x180e26652: mov r8, r14
    r8 = v2979;

    // 0x180e26655: xor r8, rdi
    r8 = t111;

    // 0x180e26658: imul r8, rdi
    r8 = t112;

    // 0x180e2665c: mov rcx, r8
    rcx = v4284;

    // 0x180e2665f: shr rcx, 0x3c
    rcx = t113;

    // 0x180e26663: mov r12, r8
    r12 = v4284;

    // 0x180e26666: shr r12, 0x20
    r12 = t114;

    // 0x180e2666a: shr r12, cl
    r12 = t115;

    // 0x180e26677: xor rcx, rsi
    rcx = t116;

    // 0x180e2667a: xor r12, r8
    r12 = t117;

    // 0x180e2667d: imul r12, rdi
    r12 = t118;

    // 0x180e26681: xor r12, rax
    r12 = t119;

    // 0x180e2668e: xor rdi, r12
    rdi = t120;

    // 0x180e26695: sub rsi, r9
    rsi = t121;

    // 0x180e266a0: mov r12, r11
    r12 = v4126;

    // 0x180e266a5: or rdi, rcx
    rdi = t122;

    // 0x180e266a8: sete sil
    rsi = t123;

    // 0x180e266b6: xor r14, rdi
    r14 = t124;

    // 0x180e266b9: imul r14, rdi
    r14 = t125;

    // 0x180e266bd: mov rcx, r14
    rcx = v4401;

    // 0x180e266c0: shr rcx, 0x3c
    rcx = t126;

    // 0x180e266c4: mov r8, r14
    r8 = v4401;

    // 0x180e266c7: shr r8, 0x20
    r8 = t127;

    // 0x180e266cb: shr r8, cl
    r8 = t128;

    // 0x180e266ce: xor r8, r14
    r8 = t129;

    // 0x180e266d1: imul r8, rdi
    r8 = t130;

    // 0x180e266d5: xor r8, rax
    r8 = t131;

    // 0x180e266f5: sete cl
    rcx = t132;

    // 0x180e266f8: mov r14, rcx
    r14 = v4469;

    // 0x180e26705: mov r13, qword ptr [rbp - 0x20]
    r13 = v3022;

    // 0x180e26709: mov rbx, r13
    rbx = v4475;

    // 0x180e2670c: xor rbx, rdi
    rbx = t133;

    // 0x180e2670f: imul rbx, rdi
    rbx = t134;

    // 0x180e26713: mov rcx, rbx
    rcx = v4486;

    // 0x180e26716: shr rcx, 0x3c
    rcx = t135;

    // 0x180e2671a: mov rax, rbx
    rax = v4486;

    // 0x180e2671d: shr rax, 0x20
    rax = t136;

    // 0x180e26721: shr rax, cl
    rax = t137;

    // 0x180e26724: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3850;

    // 0x180e2672c: and r14d, esi
    r14 = t138;

    // 0x180e26733: xor rax, rbx
    rax = t139;

    // 0x180e26736: imul rax, rdi
    rax = t140;

    // 0x180e26744: mov rdi, r13
    rdi = v4475;

    // 0x180e26747: xor rdi, rsi
    rdi = t141;

    // 0x180e2674a: imul rdi, rsi
    rdi = t142;

    // 0x180e2674e: mov rcx, rdi
    rcx = v4569;

    // 0x180e26751: shr rcx, 0x3c
    rcx = t143;

    // 0x180e26755: mov r8, rdi
    r8 = v4569;

    // 0x180e26758: shr r8, 0x20
    r8 = t144;

    // 0x180e2675c: shr r8, cl
    r8 = t145;

    // 0x180e2675f: xor r8, rdi
    r8 = t146;

    // 0x180e26762: imul r8, rsi
    r8 = t147;

    // 0x180e26766: xor rax, r8
    rax = t148;

    // 0x180e26773: mov rdi, r13
    rdi = v4475;

    // 0x180e26776: xor rdi, rsi
    rdi = t149;

    // 0x180e26779: imul rdi, rsi
    rdi = t150;

    // 0x180e2677d: mov rcx, rdi
    rcx = v4627;

    // 0x180e26780: shr rcx, 0x3c
    rcx = t151;

    // 0x180e26784: mov r10, rdi
    r10 = v4627;

    // 0x180e26787: shr r10, 0x20
    r10 = t152;

    // 0x180e2678b: shr r10, cl
    r10 = t153;

    // 0x180e26798: xor rcx, rax
    rcx = t154;

    // 0x180e2679b: xor r10, rdi
    r10 = t155;

    // 0x180e2679e: imul r10, rsi
    r10 = t156;

    // 0x180e267a2: xor r10, r8
    r10 = t157;

    // 0x180e267af: xor rsi, r10
    rsi = t158;

    // 0x180e267b2: imul rdx, r14
    rdx = t159;

    // 0x180e267b6: mov r11, qword ptr [rbp - 0x28]
    r11 = v2807;

    // 0x180e267ba: mov rdi, r12
    rdi = v4374;

    // 0x180e267ca: sub rax, rdx
    rax = t160;

    // 0x180e267d1: or rsi, rcx
    rsi = t161;

    // 0x180e267de: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3821;

    // 0x180e267e6: sete bl
    rbx = t162;

    // 0x180e267f3: mov r14, r13
    r14 = v4475;

    // 0x180e267f6: xor r14, r10
    r14 = t163;

    // 0x180e267f9: imul r14, r10
    r14 = t164;

    // 0x180e267fd: mov rcx, r14
    rcx = v4747;

    // 0x180e26800: shr rcx, 0x3c
    rcx = t165;

    // 0x180e26804: mov r12, r14
    r12 = v4747;

    // 0x180e26807: shr r12, 0x20
    r12 = t166;

    // 0x180e2680b: shr r12, cl
    r12 = t167;

    // 0x180e2680e: mov rcx, qword ptr [rbp - 8]
    rcx = v4359;

    // 0x180e26816: xor r12, r14
    r12 = t168;

    // 0x180e26819: imul r12, r10
    r12 = t169;

    // 0x180e2681d: mov rsi, rdi
    rsi = v4698;

    // 0x180e26823: xor r12, r8
    r12 = t170;

    // 0x180e2683f: mov r9, qword ptr [rbp - 0x58]
    r9 = v4028;

    // 0x180e26855: sete dil
    rdi = t171;

    // 0x180e26869: mov r10, r13
    r10 = v4475;

    // 0x180e2686c: xor r10, rsi
    r10 = t172;

    // 0x180e2686f: imul r10, rsi
    r10 = t173;

    // 0x180e26873: mov rcx, r10
    rcx = v4865;

    // 0x180e26876: shr rcx, 0x3c
    rcx = t174;

    // 0x180e2687a: mov r9, r10
    r9 = v4865;

    // 0x180e2687d: shr r9, 0x20
    r9 = t175;

    // 0x180e26881: shr r9, cl
    r9 = t176;

    // 0x180e26884: xor r9, r10
    r9 = t177;

    // 0x180e26887: imul r9, rsi
    r9 = t178;

    // 0x180e2688b: xor r9, r8
    r9 = t179;

    // 0x180e2688e: mov rcx, r9
    rcx = v4905;

    // 0x180e26891: sub rcx, rdx
    rcx = t180;

    // 0x180e26894: sub rcx, rax
    rcx = v4914;

    // 0x180e268a1: add rsi, rcx
    rsi = t181;

    // 0x180e268a4: add rdx, qword ptr [rbp - 0x40]
    rdx = t182;

    // 0x180e268a8: add rdx, rax
    rdx = v4940;

    // 0x180e268b5: add rax, rdx
    rax = t183;

    // 0x180e268c0: add rax, rsi
    rax = v4958;

    // 0x180e268c7: mov rax, qword ptr [rbp - 0x30]
    rax = v2981;

    // 0x180e268cb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2865;

    // 0x180e268cf: sub rax, rcx
    rax = t184;

    // 0x180e268d2: or r11, rdi
    r11 = v4847;

    // 0x180e268d9: add rax, rcx
    rax = v5002;

    // 0x180e268e0: mov rax, qword ptr [rbp - 0x38]
    rax = v3009;

    // 0x180e268e4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2905;

    // 0x180e268e8: sub rax, rcx
    rax = v5042;

    // 0x180e268ef: add rax, rcx
    rax = v5044;

    // 0x180e268f6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3418;

    // 0x180e268fa: sub r13, rcx
    r13 = t185;

    // 0x180e26901: add r13, rcx
    r13 = v5077;

    // 0x180e26908: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x180e26916: mov r8, rbx
    r8 = v4837;

    // 0x180e2692e: mov r10, r8
    r10 = v5129;

    // 0x180e26940: mov rax, r12
    rax = v4841;

    // 0x180e2696c: or rdx, r10
    rdx = v5262;

    // 0x180e2697f: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x180e26983: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4981;

    // 0x180e2698b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5023;

    // 0x180e269dc: or rdx, r14
    rdx = v5445;

    // 0x180e269e4: mov rax, qword ptr [rbp - 0x38]
    rax = v5058;

    // 0x180e269ec: mov rax, qword ptr [rbp - 0x20]
    rax = v5091;

    // 0x180e269f7: mov rax, qword ptr [rbp - 0x80]
    rax = v3035;

    // 0x180e269fb: sub rax, rdx
    rax = v5494;

    // 0x180e26a02: add rax, rdx
    rax = v5461;

    // 0x180e26a38: add rax, r9
    rax = t186;

    // 0x180e26a40: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2792;

    // 0x180e26a44: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2996;

    // 0x180e26a5b: add rcx, rax
    rcx = v5585;

    // 0x180e26a6f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4529;

    // 0x180e26a73: imul rax, rdx
    rax = t187;

    // 0x180e26a81: imul rcx, rdx
    rcx = t188;

    // 0x180e26a8f: add rdx, rcx
    rdx = t189;

    // 0x180e26a96: add rax, rsi
    rax = t190;

    // 0x180e26a99: add rax, rdx
    rax = v5640;

    // 0x180e26aa6: add rcx, rax
    rcx = t191;

    // 0x180e26aa9: add rcx, qword ptr [rbp - 0x10]
    rcx = t192;

    // 0x180e26aad: mov r12, r13
    r12 = v5313;

    // 0x180e26ab7: pop rbp
    rbp = v2057;

    // 0x1803b8d28: mov rsp, r12
    rsp = v5674;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5328;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5468;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5481;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5508;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1800f0431: mov rdi, r9
    rdi = v5730;

    // 0x1800f0434: mov r14, r8
    r14 = v5708;

    // 0x1800f0437: mov rbx, rdx
    rbx = v5718;

    // 0x1800f043a: mov rsi, rcx
    rsi = v5716;

    // 0x1800f0447: mov rdx, r8
    rdx = v5708;

    // 0x1800f044a: imul rdx, rax
    rdx = t193;

    // 0x1800f044e: mov r12, rdx
    r12 = v5872;

    // 0x1800f0451: shr r12, 0x20
    r12 = t194;

    // 0x1800f0455: mov rcx, rdx
    rcx = v5872;

    // 0x1800f0458: shr rcx, 0x3c
    rcx = t195;

    // 0x1800f045c: shr r12, cl
    r12 = t196;

    // 0x1800f045f: xor r12, rdx
    r12 = t197;

    // 0x1800f0462: imul r12, rax
    r12 = t198;

    // 0x1800f0466: xor r12, r8
    r12 = t199;

    // 0x1800f0470: mov r8, rdx
    r8 = v5921;

    // 0x1800f0473: sub r8, rax
    r8 = v5923;

    // 0x1800f0480: imul r9, r12
    r9 = t200;

    // 0x1800f048e: xor rcx, r9
    rcx = t201;

    // 0x1800f059f: pop rbx
    rbx = v5736;

    // 0x1800f05a0: pop rdi
    rdi = v5702;

    // 0x1800f05a1: pop rsi
    rsi = v5744;

    // 0x1800f05a2: pop r12
    r12 = v5738;

    // 0x1800f05a4: pop r14
    r14 = v5728;

    // 0x1800f05a6: pop r15
    r15 = v5724;

    // 0x180390143: pop rax
    rax = v5919;

    // 0x18039025e: pop rbx
    rbx = v5981;

    // 0x18039025f: pop rax
    rax = v6064;

    // 0x1803901b4: pop rax
    rax = v6191;

    // 0x181006eea: mov rax, qword ptr [r12]
    rax = v6618;

    // 0x1811899f6: mov rbp, rsp
    rbp = v6711;

    // 0x181189a00: mov rax, qword ptr [r12]
    rax = v6651;

    // 0x181189a0b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v6339;

    // 0x181189a13: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6672;

    // 0x181189a51: mov rsi, rdx
    rsi = v6748;

    // 0x181189a58: mov r8, rdi
    r8 = v6808;

    // 0x181189a89: mov rdi, rdx
    rdi = v6862;

    // 0x181189aa0: mov rbx, rsi
    rbx = v6806;

    // 0x181189acf: imul rax, r8
    rax = v6946;

    // 0x181189ad3: mov r15, r8
    r15 = v6810;

    // 0x181189ada: mov rcx, qword ptr [r12 + 8]
    rcx = v5984;

    // 0x181189ae3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v5948;

    // 0x181189aec: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6175;

    // 0x181189af8: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5941;

    // 0x181189b04: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5921;

    // 0x181189b13: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v5996;

    // 0x181189b22: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v5993;

    // 0x181189b31: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v5935;

    // 0x181189b40: mov r10, qword ptr [r12 + 0xf0]
    r10 = v6188;

    // 0x181189b4f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v5990;

    // 0x181189b5e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v5987;

    // 0x181189b6d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6352;

    // 0x181189b8a: mov r8, r11
    r8 = v7127;

    // 0x181189b8d: xor r8, rdi
    r8 = v7129;

    // 0x181189b94: mov rcx, r8
    rcx = v7140;

    // 0x181189b9b: mov rax, r8
    rax = v7140;

    // 0x181189bb2: mov r9, r11
    r9 = v7127;

    // 0x181189bb5: xor r9, r8
    r9 = v7176;

    // 0x181189bbc: mov rcx, r9
    rcx = v7187;

    // 0x181189bc3: mov r13, r9
    r13 = v7187;

    // 0x181189bfe: mov r8, r11
    r8 = v7127;

    // 0x181189c01: xor r8, rax
    r8 = v7267;

    // 0x181189c08: mov rcx, r8
    rcx = v7278;

    // 0x181189c0f: mov r9, r8
    r9 = v7278;

    // 0x181189c16: shr r9, cl
    r9 = v7293;

    // 0x181189c42: or rcx, rdi
    rcx = v7247;

    // 0x181189c52: mov r8, r11
    r8 = v7127;

    // 0x181189c55: xor r8, rdi
    r8 = v7381;

    // 0x181189c5c: mov rcx, r8
    rcx = v7392;

    // 0x181189c63: mov r9, r8
    r9 = v7392;

    // 0x181189c9f: imul rsi, rcx
    rsi = v6936;

    // 0x181189ca3: mov rcx, r10
    rcx = v7075;

    // 0x181189cad: sub rcx, r14
    rcx = t202;

    // 0x181189cc4: add rax, rcx
    rax = t203;

    // 0x181189cc7: sub rax, rdx
    rax = t204;

    // 0x181189cca: sub rax, rsi
    rax = t205;

    // 0x181189cd7: add rcx, rax
    rcx = t206;

    // 0x181189ce0: imul rcx, r15
    rcx = v7562;

    // 0x181189ce4: add rdx, rcx
    rdx = t207;

    // 0x181189cf1: mov rdi, qword ptr [rax + rdx]
    rdi = v2905;

    // 0x181189d1a: mov rax, r11
    rax = v7127;

    // 0x181189d24: mov rsi, rax
    rsi = v7646;

    // 0x181189d35: mov r13, rsi
    r13 = v7655;

    // 0x181189d3a: mov rsi, rdx
    rsi = v7685;

    // 0x181189d44: mov r10, r11
    r10 = v7127;

    // 0x181189d8b: mov rax, rdi
    rax = v7600;

    // 0x181189d92: mov rcx, rdi
    rcx = v7600;

    // 0x181189d9d: mov r8, rdi
    r8 = v7600;

    // 0x181189de7: mov r10, r13
    r10 = v7683;

    // 0x181189e22: mov r12, qword ptr [rbp - 0x20]
    r12 = v7846;

    // 0x181189e5c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7127;

    // 0x181189e6f: mov rax, qword ptr [rbp - 0x70]
    rax = v7600;

    // 0x181189eee: or rdx, rsi
    rdx = v8409;

    // 0x181189f06: or rdx, rcx
    rdx = v8425;

    // 0x181189f13: mov r8, rdx
    r8 = v8441;

    // 0x181189f16: xor r8, rdi
    r8 = v8448;

    // 0x181189f1d: mov rcx, r8
    rcx = v8459;

    // 0x181189f24: mov rsi, r8
    rsi = v8459;

    // 0x181189f38: mov r11, rdx
    r11 = v8441;

    // 0x181189f3b: xor r11, r10
    r11 = v8488;

    // 0x181189f42: mov rcx, r11
    rcx = v8499;

    // 0x181189f49: mov rbx, r11
    rbx = v8499;

    // 0x181189f7b: mov r10, rdx
    r10 = v8441;

    // 0x181189f7e: xor r10, r8
    r10 = v8566;

    // 0x181189f85: mov rcx, r10
    rcx = v8577;

    // 0x181189f8c: mov r11, r10
    r11 = v8577;

    // 0x181189fba: xor rdx, rdi
    rdx = v8640;

    // 0x181189fc1: mov rcx, rdx
    rcx = v8649;

    // 0x181189fc8: mov r10, rdx
    r10 = v8649;

    // 0x18118a001: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7473;

    // 0x18118a017: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7127;

    // 0x18118a01b: xor rsi, rax
    rsi = v8763;

    // 0x18118a022: mov rcx, rsi
    rcx = v8774;

    // 0x18118a029: mov rdi, rsi
    rdi = v8774;

    // 0x18118a055: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7088;

    // 0x18118a05c: mov rdi, r13
    rdi = v8833;

    // 0x18118a066: mov rcx, rdi
    rcx = v8844;

    // 0x18118a06d: mov r9, rdi
    r9 = v8844;

    // 0x18118a081: mov r10, r13
    r10 = v8833;

    // 0x18118a08b: mov rcx, r10
    rcx = v8884;

    // 0x18118a092: mov r11, r10
    r11 = v8884;

    // 0x18118a0c4: mov rdi, r13
    rdi = v8833;

    // 0x18118a0ce: mov rcx, rdi
    rcx = v8962;

    // 0x18118a0d5: mov r10, rdi
    r10 = v8962;

    // 0x18118a0f6: mov r12, qword ptr [rbp - 0x70]
    r12 = v7600;

    // 0x18118a0fa: mov rsi, r12
    rsi = v9018;

    // 0x18118a0fd: mov r15, qword ptr [rbp - 0x28]
    r15 = v7796;

    // 0x18118a107: mov r14, qword ptr [rbp - 0x18]
    r14 = v6810;

    // 0x18118a10b: imul rsi, r14
    rsi = v9032;

    // 0x18118a10f: imul rax, rbx
    rax = v8823;

    // 0x18118a126: mov r10, r13
    r10 = v8833;

    // 0x18118a130: mov rcx, r10
    rcx = v9077;

    // 0x18118a137: mov r11, r10
    r11 = v9077;

    // 0x18118a163: mov r11, r8
    r11 = v9143;

    // 0x18118a170: mov r10, r13
    r10 = v8833;

    // 0x18118a17a: mov rcx, r10
    rcx = v9158;

    // 0x18118a181: mov rbx, r10
    rbx = v9158;

    // 0x18118a188: shr rbx, cl
    rbx = v9173;

    // 0x18118a18b: mov rsi, qword ptr [rsi + rdx]
    rsi = v2905;

    // 0x18118a1a7: mov rcx, rbx
    rcx = v9218;

    // 0x18118a1be: add r15, rax
    r15 = v9046;

    // 0x18118a1d7: imul rax, rcx
    rax = v9279;

    // 0x18118a1db: mov r11, rcx
    r11 = v9287;

    // 0x18118a1e2: mov rcx, r12
    rcx = v9018;

    // 0x18118a1f5: mov rdi, rsi
    rdi = v9187;

    // 0x18118a1fc: sub rsi, r12
    rsi = v9187;

    // 0x18118a1ff: mov r9, rdi
    r9 = v9325;

    // 0x18118a20d: mov rdi, r12
    rdi = v9018;

    // 0x18118a210: mov r13, r12
    r13 = v9018;

    // 0x18118a230: or rdx, rsi
    rdx = v9377;

    // 0x18118a23d: mov r8, rdx
    r8 = v9433;

    // 0x18118a240: xor r8, rsi
    r8 = v9440;

    // 0x18118a247: mov rcx, r8
    rcx = v9451;

    // 0x18118a24e: mov rdi, r8
    rdi = v9451;

    // 0x18118a255: shr rdi, cl
    rdi = v9466;

    // 0x18118a269: mov r9, rdx
    r9 = v9433;

    // 0x18118a26c: xor r9, r8
    r9 = v9491;

    // 0x18118a273: mov rcx, r9
    rcx = v9502;

    // 0x18118a27a: mov rsi, r9
    rsi = v9502;

    // 0x18118a298: mov r9, rdx
    r9 = v9433;

    // 0x18118a29b: xor r9, r8
    r9 = v9549;

    // 0x18118a2a2: mov rcx, r9
    rcx = v9560;

    // 0x18118a2a9: mov r10, r9
    r10 = v9560;

    // 0x18118a2d7: or rdi, rcx
    rdi = v9591;

    // 0x18118a2e7: mov r8, rdx
    r8 = v9433;

    // 0x18118a2ea: xor r8, rdi
    r8 = v9634;

    // 0x18118a2f1: mov rcx, r8
    rcx = v9645;

    // 0x18118a2f8: mov r9, r8
    r9 = v9645;

    // 0x18118a336: xor rdx, rdi
    rdx = v9722;

    // 0x18118a33d: mov rcx, rdx
    rcx = v9731;

    // 0x18118a344: mov r8, rdx
    r8 = v9731;

    // 0x18118a35f: mov rcx, r8
    rcx = v9771;

    // 0x18118a37f: mov rdi, r13
    rdi = v9368;

    // 0x18118a382: xor rdi, rsi
    rdi = v9817;

    // 0x18118a389: mov rcx, rdi
    rcx = v9828;

    // 0x18118a390: mov r10, rdi
    r10 = v9828;

    // 0x18118a3a7: mov r9, r13
    r9 = v9368;

    // 0x18118a3aa: xor r9, r8
    r9 = v9864;

    // 0x18118a3b1: mov rcx, r9
    rcx = v9875;

    // 0x18118a3b8: mov rdi, r9
    rdi = v9875;

    // 0x18118a3da: mov r8, r13
    r8 = v9368;

    // 0x18118a3dd: xor r8, rsi
    r8 = v9926;

    // 0x18118a3e4: mov rcx, r8
    rcx = v9937;

    // 0x18118a3eb: mov r9, r8
    r9 = v9937;

    // 0x18118a3f2: shr r9, cl
    r9 = v9952;

    // 0x18118a419: imul rdx, r12
    rdx = v9809;

    // 0x18118a437: mov rdi, r13
    rdi = v9368;

    // 0x18118a43a: xor rdi, rsi
    rdi = v10033;

    // 0x18118a441: mov rcx, rdi
    rcx = v10044;

    // 0x18118a448: mov r8, rdi
    r8 = v10044;

    // 0x18118a477: mov r9, rsi
    r9 = v10107;

    // 0x18118a484: mov rdi, r13
    rdi = v9368;

    // 0x18118a487: xor rdi, rsi
    rdi = v10116;

    // 0x18118a48e: mov rcx, rdi
    rcx = v10127;

    // 0x18118a495: mov r8, rdi
    r8 = v10127;

    // 0x18118a4d0: mov r10, r9
    r10 = v10114;

    // 0x18118a4e7: add r15, rcx
    r15 = v10251;

    // 0x18118a4f8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7127;

    // 0x18118a4fc: mov rsi, rdi
    rsi = v10280;

    // 0x18118a4ff: xor rsi, rax
    rsi = v10278;

    // 0x18118a506: mov rcx, rsi
    rcx = v10291;

    // 0x18118a50d: mov rdx, rsi
    rdx = v10291;

    // 0x18118a524: xor rdi, rsi
    rdi = v10327;

    // 0x18118a52b: mov rcx, rdi
    rcx = v10336;

    // 0x18118a532: mov r8, rdi
    r8 = v10336;

    // 0x18118a57b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6746;

    // 0x18118a589: mov rsi, r13
    rsi = v10426;

    // 0x18118a590: mov r9, rcx
    r9 = v10398;

    // 0x18118a5b9: mov r9, r13
    r9 = v10426;

    // 0x18118a5f4: or r15, rcx
    r15 = v10598;

    // 0x18118a60b: mov r13, qword ptr [rbp - 0x68]
    r13 = v7473;

    // 0x18118a60f: imul rdx, r13
    rdx = v10630;

    // 0x18118a613: mov r14, qword ptr [rbp - 0x58]
    r14 = v6971;

    // 0x18118a617: add rcx, r14
    rcx = t208;

    // 0x18118a61a: sub rcx, rdx
    rcx = t209;

    // 0x18118a62d: or r12, r10
    r12 = v9715;

    // 0x18118a634: or r12, r11
    r12 = v10674;

    // 0x18118a63e: mov rax, r12
    rax = v10692;

    // 0x18118a641: mov r12, qword ptr [rbp - 0x28]
    r12 = v9189;

    // 0x18118a645: or rax, r12
    rax = v10710;

    // 0x18118a64f: imul rcx, rax
    rcx = v10648;

    // 0x18118a653: add rsi, rcx
    rsi = t210;

    // 0x18118a662: mov r11, qword ptr [rbp - 0x30]
    r11 = v9187;

    // 0x18118a694: mov r9, rdi
    r9 = v10846;

    // 0x18118a69b: or rax, r9
    rax = v10856;

    // 0x18118a6d8: or rax, rcx
    rax = v10942;

    // 0x18118a6db: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7127;

    // 0x18118a70f: mov r9, rsi
    r9 = v11054;

    // 0x18118a716: or rbx, r9
    rbx = v11064;

    // 0x18118a719: mov r9, qword ptr [rbp - 0x100]
    r9 = v7683;

    // 0x18118a74e: or rbx, rcx
    rbx = v11157;

    // 0x18118a751: sub rbx, rax
    rbx = v11171;

    // 0x18118a754: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8737;

    // 0x18118a758: mov rcx, rsi
    rcx = v11186;

    // 0x18118a75f: add rax, rcx
    rax = v11190;

    // 0x18118a762: mov r9, qword ptr [rbp - 0x60]
    r9 = v6984;

    // 0x18118a766: sub r9, rax
    r9 = v11202;

    // 0x18118a769: mov rdx, r9
    rdx = v11204;

    // 0x18118a770: add rcx, rdx
    rcx = v11214;

    // 0x18118a773: sub rbx, rcx
    rbx = v11178;

    // 0x18118a77a: mov rcx, r14
    rcx = v10638;

    // 0x18118a77d: sub rcx, rax
    rcx = v11238;

    // 0x18118a780: sub rcx, rdx
    rcx = v11240;

    // 0x18118a783: sub rcx, rbx
    rcx = v11248;

    // 0x18118a786: add rbx, rdx
    rbx = v11214;

    // 0x18118a789: sub r9, rbx
    r9 = v11204;

    // 0x18118a78c: add rbx, rax
    rbx = v11194;

    // 0x18118a78f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9287;

    // 0x18118a793: imul rcx, rdx
    rcx = v11256;

    // 0x18118a797: sub r9, rcx
    r9 = t211;

    // 0x18118a79a: add rbx, rcx
    rbx = v11290;

    // 0x18118a79d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10674;

    // 0x18118a7a1: imul r9, rdi
    r9 = v11294;

    // 0x18118a7a5: add rbx, r9
    rbx = t212;

    // 0x18118a7a8: mov rax, qword ptr [rbp - 0xb8]
    rax = v7352;

    // 0x18118a7af: or rax, r12
    rax = v10712;

    // 0x18118a7b2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7254;

    // 0x18118a7b9: or rcx, qword ptr [rbp - 0xb0]
    rcx = v7456;

    // 0x18118a7c0: or rcx, rax
    rcx = v11326;

    // 0x18118a7c3: mov r9, rcx
    r9 = v11342;

    // 0x18118a7e5: mov r13, qword ptr [rbp - 0x88]
    r13 = v7101;

    // 0x18118a7ec: xor rax, r13
    rax = t213;

    // 0x18118a7ef: sub rax, r15
    rax = t214;

    // 0x18118a7f6: add rax, r15
    rax = v10605;

    // 0x18118a80e: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9348;

    // 0x18118a820: add rcx, r9
    rcx = v11446;

    // 0x18118a823: imul rcx, rdx
    rcx = v11454;

    // 0x18118a827: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7010;

    // 0x18118a82e: sub rdx, rax
    rdx = t215;

    // 0x18118a834: sub rdx, rcx
    rdx = t216;

    // 0x18118a837: imul rdx, rdi
    rdx = v11484;

    // 0x18118a83b: add rdx, rax
    rdx = t217;

    // 0x18118a845: mov r15, qword ptr [rbp - 0x78]
    r15 = v8191;

    // 0x18118a85e: mov r9, qword ptr [rbp - 0x50]
    r9 = v8265;

    // 0x18118a866: mov rdx, rcx
    rdx = v11553;

    // 0x18118a86d: or r15, rdx
    r15 = v11527;

    // 0x18118a88b: or r15, rax
    r15 = v11606;

    // 0x18118a88e: mov r11, r15
    r11 = v11613;

    // 0x18118a895: mov rax, r9
    rax = v11551;

    // 0x18118a89c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8210;

    // 0x18118a8a0: or rcx, rax
    rcx = v11635;

    // 0x18118a8ae: or rcx, rax
    rcx = v11653;

    // 0x18118a8b1: mov rdi, rcx
    rdi = v11667;

    // 0x18118a8d4: and eax, r13d
    rax = t218;

    // 0x18118a8d7: add eax, eax
    rax = t219;

    // 0x18118a8d9: lea r15d, [rcx + r13]
    r15 = t220;

    // 0x18118a8dd: mov r8, rcx
    r8 = v11698;

    // 0x18118a8e0: mov ecx, r15d
    rcx = t220;

    // 0x18118a8e3: sub r15d, eax
    r15 = t221;

    // 0x18118a8e6: mov rdx, r13
    rdx = v11381;

    // 0x18118a8e9: shr rdx, 0x1b
    rdx = t222;

    // 0x18118a8ed: mov r10, r8
    r10 = v11728;

    // 0x18118a8f0: mov rax, r8
    rax = v11728;

    // 0x18118a8f7: and edx, eax
    rdx = t223;

    // 0x18118a900: imul rsi, rdi
    rsi = v11769;

    // 0x18118a914: and ecx, r8d
    rcx = t224;

    // 0x18118a917: and r15d, r8d
    r15 = t225;

    // 0x18118a91a: mov rsi, r13
    rsi = v11381;

    // 0x18118a91d: shr rsi, 0x1c
    rsi = t226;

    // 0x18118a921: mov r9, r10
    r9 = v11750;

    // 0x18118a924: mov r11, r10
    r11 = v11750;

    // 0x18118a937: add r9d, esi
    r9 = t227;

    // 0x18118a93f: seta r8b
    r8 = t228;

    // 0x18118a948: seta al
    rax = t229;

    // 0x18118a94b: add r9d, r8d
    r9 = t230;

    // 0x18118a94e: mov r10d, r9d
    r10 = t230;

    // 0x18118a951: and r10d, r12d
    r10 = t231;

    // 0x18118a954: sub r9d, edx
    r9 = t232;

    // 0x18118a957: sub r9d, eax
    r9 = t233;

    // 0x18118a95a: and r12d, r9d
    r12 = t234;

    // 0x18118a95d: shl r9, 0x1c
    r9 = t235;

    // 0x18118a961: or r15, r9
    r15 = t236;

    // 0x18118a964: mov rdi, r13
    rdi = v11381;

    // 0x18118a967: shr rdi, 0x37
    rdi = t237;

    // 0x18118a96f: mov r9, r11
    r9 = v11841;

    // 0x18118a976: and edi, r9d
    rdi = t238;

    // 0x18118a979: mov r9, r13
    r9 = v11381;

    // 0x18118a97c: shr r9, 0x38
    r9 = t239;

    // 0x18118a987: seta cl
    rcx = t240;

    // 0x18118a98a: add esi, r8d
    rsi = t241;

    // 0x18118a993: sete sil
    rsi = t242;

    // 0x18118a997: and r8b, sil
    r8 = t243;

    // 0x18118a99a: or r8b, cl
    r8 = t244;

    // 0x18118a9a0: mov r12, qword ptr [rbp - 0x118]
    r12 = v6614;

    // 0x18118a9a7: mov rsi, qword ptr [rbp - 8]
    rsi = v10259;

    // 0x18118a9af: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10736;

    // 0x18118a9c0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11496;

    // 0x18118a9cc: seta bl
    rbx = t245;

    // 0x18118a9cf: add edx, eax
    rdx = t246;

    // 0x18118a9d1: neg edx
    rdx = t247;

    // 0x18118a9d9: sete cl
    rcx = t248;

    // 0x18118a9dc: and al, cl
    rax = t249;

    // 0x18118a9de: or al, bl
    rax = t250;

    // 0x18118a9e0: add al, dil
    rax = t251;

    // 0x18118a9e3: add r11b, r9b
    r11 = t252;

    // 0x18118a9e6: add r11b, r8b
    r11 = t253;

    // 0x18118a9e9: sub r11b, al
    r11 = t254;

    // 0x18118a9f6: and r15, rax
    r15 = t255;

    // 0x18118a9f9: movzx eax, r11b
    rax = t256;

    // 0x18118a9fd: shl rax, 0x38
    rax = t257;

    // 0x18118aa01: or r15, rax
    r15 = t258;

    // 0x18118aa0e: mov r9, qword ptr [rbp - 0x40]
    r9 = v6806;

    // 0x18118aa22: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7352;

    // 0x18118aa29: or rcx, qword ptr [rbp - 0xc0]
    rcx = v7254;

    // 0x18118aa30: or rcx, qword ptr [rbp - 0xb0]
    rcx = v7456;

    // 0x18118aa37: or rcx, qword ptr [rbp - 0xd8]
    rcx = v10714;

    // 0x18118aa3e: xor r11, r13
    r11 = t259;

    // 0x18118aa41: sub r13, r15
    r13 = t260;

    // 0x18118aa44: imul r13, rcx
    r13 = v12271;

    // 0x18118aa48: mov rax, qword ptr [rbp - 0x78]
    rax = v11613;

    // 0x18118aa4c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11788;

    // 0x18118aa53: add r13, r15
    r13 = t261;

    // 0x18118aa5d: mov r14, r15
    r14 = v12213;

    // 0x18118aa60: sub r14, rax
    r14 = v12314;

    // 0x18118aa63: mov r8, qword ptr [rbp - 0x68]
    r8 = v7473;

    // 0x18118aa67: imul r14, r8
    r14 = v12316;

    // 0x18118aa6b: add rcx, r14
    rcx = t262;

    // 0x18118aa6e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11769;

    // 0x18118aa72: sub rdi, rcx
    rdi = t263;

    // 0x18118aa82: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6746;

    // 0x18118aa8d: mov rsi, rdx
    rsi = v12359;

    // 0x18118aa90: sub rsi, rax
    rsi = v12361;

    // 0x18118aa93: sub rsi, r14
    rsi = t264;

    // 0x18118aa96: mov r10, qword ptr [rbp - 0x128]
    r10 = v7023;

    // 0x18118aa9d: sub r10, rax
    r10 = v12379;

    // 0x18118aaa0: sub r10, r14
    r10 = t265;

    // 0x18118aaa3: add r14, rax
    r14 = v12326;

    // 0x18118aaa6: mov rax, qword ptr [rbp - 0x28]
    rax = v9189;

    // 0x18118aaae: sub rsi, rdi
    rsi = v12371;

    // 0x18118aab1: sub r10, rdi
    r10 = v12389;

    // 0x18118aab4: add r14, rdi
    r14 = v12397;

    // 0x18118aac1: add rsi, rdi
    rsi = t266;

    // 0x18118aac4: mov r15, qword ptr [rbp - 0x20]
    r15 = v9287;

    // 0x18118aac8: imul rsi, r15
    rsi = v12437;

    // 0x18118aacc: sub r10, rsi
    r10 = t267;

    // 0x18118aacf: add r14, rsi
    r14 = t268;

    // 0x18118aad2: mov r13, qword ptr [rbp - 0x18]
    r13 = v10674;

    // 0x18118aad6: imul r10, r13
    r10 = v12451;

    // 0x18118aada: add r14, r10
    r14 = t269;

    // 0x18118aae5: mov rsi, qword ptr [rbp - 0x130]
    rsi = v7036;

    // 0x18118aaec: mov r10, qword ptr [rbp - 0x70]
    r10 = v7600;

    // 0x18118aaf0: sub r10, rsi
    r10 = t270;

    // 0x18118aaf3: mov r14, qword ptr [rbp - 0xe8]
    r14 = v10692;

    // 0x18118aafa: imul r10, r14
    r10 = v12496;

    // 0x18118aafe: add r10, rsi
    r10 = t271;

    // 0x18118ab09: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7049;

    // 0x18118ab10: sub rsi, rbx
    rsi = t272;

    // 0x18118ab13: sub rsi, rcx
    rsi = t273;

    // 0x18118ab20: add rcx, rsi
    rcx = t274;

    // 0x18118ab2e: or rsi, qword ptr [rbp - 0x150]
    rsi = v6776;

    // 0x18118ab35: or rsi, r13
    rsi = v12467;

    // 0x18118ab38: mov r10, r13
    r10 = v12467;

    // 0x18118ab3b: imul rsi, rcx
    rsi = v12549;

    // 0x18118ab42: add rdx, rsi
    rdx = t275;

    // 0x18118ab4e: mov r13, qword ptr [rbp - 0x30]
    r13 = v9187;

    // 0x18118ab52: mov rsi, r13
    rsi = v12623;

    // 0x18118ab58: mov r9, qword ptr [rbp - 0x10]
    r9 = v7127;

    // 0x18118ab5c: mov rdi, r9
    rdi = v12634;

    // 0x18118ab6a: sub rdi, rsi
    rdi = v12638;

    // 0x18118ab6d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8737;

    // 0x18118ab75: add rsi, rcx
    rsi = v12666;

    // 0x18118ab78: sub r9, rsi
    r9 = v12634;

    // 0x18118ab7f: add rcx, r9
    rcx = v12686;

    // 0x18118ab82: sub rdi, rcx
    rdi = v12656;

    // 0x18118ab89: mov rcx, r11
    rcx = v12264;

    // 0x18118ab8c: sub rcx, rsi
    rcx = v12710;

    // 0x18118ab8f: sub rcx, r9
    rcx = v12712;

    // 0x18118ab92: sub rcx, rdi
    rcx = v12720;

    // 0x18118ab95: imul rcx, r15
    rcx = v12728;

    // 0x18118ab99: mov rbx, r15
    rbx = v12445;

    // 0x18118ab9c: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7062;

    // 0x18118aba3: sub rdx, rsi
    rdx = v12742;

    // 0x18118aba6: sub rdx, r9
    rdx = v12744;

    // 0x18118aba9: sub rdx, rdi
    rdx = v12752;

    // 0x18118abac: sub rdx, rcx
    rdx = t276;

    // 0x18118abaf: imul rdx, r10
    rdx = v12768;

    // 0x18118abb3: add r9, rsi
    r9 = v12670;

    // 0x18118abb6: add r9, rdi
    r9 = v12706;

    // 0x18118abb9: add r9, rcx
    r9 = v12736;

    // 0x18118abbc: add r9, rdx
    r9 = t277;

    // 0x18118abd1: mov r10, qword ptr [rbp - 0x120]
    r10 = v7075;

    // 0x18118abd8: imul rsi, r10
    rsi = t278;

    // 0x18118abdc: mov r9, qword ptr [rbp - 0x158]
    r9 = v6833;

    // 0x18118abe3: add rsi, r9
    rsi = t279;

    // 0x18118abf0: imul rdx, r8
    rdx = v12841;

    // 0x18118abfe: imul rcx, r8
    rcx = v12847;

    // 0x18118ac02: mov r15, rax
    r15 = v12405;

    // 0x18118ac05: or r8, rax
    r8 = v12324;

    // 0x18118ac08: imul r8, rsi
    r8 = v12833;

    // 0x18118ac16: imul rsi, r10
    rsi = t280;

    // 0x18118ac1a: add r11, r9
    r11 = t281;

    // 0x18118ac1d: add rsi, r9
    rsi = t282;

    // 0x18118ac20: mov r9, qword ptr [rbp - 0x140]
    r9 = v7508;

    // 0x18118ac27: add r9, qword ptr [rbp - 0x170]
    r9 = t283;

    // 0x18118ac2e: sub r11, r8
    r11 = t284;

    // 0x18118ac31: sub rsi, r8
    rsi = t285;

    // 0x18118ac34: sub r9, r8
    r9 = t286;

    // 0x18118ac37: add r8, qword ptr [rbp - 0x160]
    r8 = t287;

    // 0x18118ac3e: imul r11, rbx
    r11 = v12898;

    // 0x18118ac42: sub rsi, r11
    rsi = t288;

    // 0x18118ac45: sub r9, r11
    r9 = t289;

    // 0x18118ac48: add r8, r11
    r8 = t290;

    // 0x18118ac4b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v9715;

    // 0x18118ac52: imul rsi, r10
    rsi = v12934;

    // 0x18118ac56: sub r9, rsi
    r9 = t291;

    // 0x18118ac59: add r8, rsi
    r8 = t292;

    // 0x18118ac5c: mov r11, qword ptr [rbp - 0xf8]
    r11 = v10114;

    // 0x18118ac67: add r8, r9
    r8 = v12972;

    // 0x18118ac72: mov rax, qword ptr [rbp - 0xa8]
    rax = v7088;

    // 0x18118ac79: mov rsi, r13
    rsi = v12623;

    // 0x18118ac7f: imul rsi, r14
    rsi = v13009;

    // 0x18118ac8e: mov rax, qword ptr [rbp - 0x88]
    rax = v12295;

    // 0x18118aca7: mov r9, qword ptr [rbp - 0x168]
    r9 = v7114;

    // 0x18118acbc: mov rdi, rsi
    rdi = v13061;

    // 0x18118acbf: mov r8, qword ptr [rbp - 0x58]
    r8 = v11678;

    // 0x18118acc6: add rax, rdi
    rax = v13067;

    // 0x18118acce: add r8, rax
    r8 = v13065;

    // 0x18118acd1: mov r14, r8
    r14 = v13087;

    // 0x18118ace8: add r8, rdi
    r8 = v13067;

    // 0x18118aceb: sub r8, rax
    r8 = v13119;

    // 0x18118acee: add rax, qword ptr [rbp - 0x50]
    rax = v11841;

    // 0x18118acf2: mov rsi, r9
    rsi = v13111;

    // 0x18118acf5: imul rsi, rbx
    rsi = v13143;

    // 0x18118ad06: sub r9, r8
    r9 = v13157;

    // 0x18118ad09: add rax, r8
    rax = v13173;

    // 0x18118ad10: add rax, r9
    rax = v13193;

    // 0x18118ad1b: mov rsi, qword ptr [rbp - 0x110]
    rsi = v9218;

    // 0x18118ad22: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9771;

    // 0x18118ad40: mov rdi, rsi
    rdi = v13238;

    // 0x18118ad50: imul rax, r10
    rax = v13230;

    // 0x18118ad77: sub rcx, rax
    rcx = v12849;

    // 0x18118ad88: imul rdi, rbx
    rdi = v13313;

    // 0x18118ada3: imul r8, r10
    r8 = v13337;

    // 0x18118adb1: add rax, rdx
    rax = v13281;

    // 0x18118adba: add rax, rcx
    rax = v13385;

    // 0x18118add5: pop rbp
    rbp = v5758;

    // 0x1811899f6: mov rbp, rsp
    rbp = v13432;

    // 0x181189a00: mov rax, qword ptr [r12]
    rax = v12068;

    // 0x181189a0b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v6339;

    // 0x181189a13: mov rdx, qword ptr [r12 + 0x198]
    rdx = v13262;

    // 0x181189a51: mov rsi, rdx
    rsi = v13469;

    // 0x181189a58: mov r8, rdi
    r8 = v13529;

    // 0x181189a89: mov rdi, rdx
    rdi = v13583;

    // 0x181189aa0: mov rbx, rsi
    rbx = v13527;

    // 0x181189ad3: mov r15, r8
    r15 = v13531;

    // 0x181189ada: mov rcx, qword ptr [r12 + 8]
    rcx = v12081;

    // 0x181189ae3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v11316;

    // 0x181189aec: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6175;

    // 0x181189af8: mov rcx, qword ptr [r12 + 0x78]
    rcx = v12105;

    // 0x181189b04: mov rcx, qword ptr [r12 + 0x80]
    rcx = v12473;

    // 0x181189b13: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v12510;

    // 0x181189b22: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v12598;

    // 0x181189b31: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v12804;

    // 0x181189b40: mov r10, qword ptr [r12 + 0xf0]
    r10 = v12986;

    // 0x181189b4f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v13021;

    // 0x181189b5e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v13040;

    // 0x181189b6d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v13197;

    // 0x181189b8a: mov r8, r11
    r8 = v13848;

    // 0x181189b8d: xor r8, rdi
    r8 = v13850;

    // 0x181189b94: mov rcx, r8
    rcx = v13861;

    // 0x181189b9b: mov rax, r8
    rax = v13861;

    // 0x181189bb2: mov r9, r11
    r9 = v13848;

    // 0x181189bb5: xor r9, r8
    r9 = v13897;

    // 0x181189bbc: mov rcx, r9
    rcx = v13908;

    // 0x181189bc3: mov r13, r9
    r13 = v13908;

    // 0x181189bfe: mov r8, r11
    r8 = v13848;

    // 0x181189c01: xor r8, rax
    r8 = v13988;

    // 0x181189c08: mov rcx, r8
    rcx = v13999;

    // 0x181189c0f: mov r9, r8
    r9 = v13999;

    // 0x181189c16: shr r9, cl
    r9 = v14014;

    // 0x181189c42: or rcx, rdi
    rcx = v13968;

    // 0x181189c52: mov r8, r11
    r8 = v13848;

    // 0x181189c55: xor r8, rdi
    r8 = v14102;

    // 0x181189c5c: mov rcx, r8
    rcx = v14113;

    // 0x181189c63: mov r9, r8
    r9 = v14113;

    // 0x181189c9f: imul rsi, rcx
    rsi = v13657;

    // 0x181189ca3: mov rcx, r10
    rcx = v13796;

    // 0x181189cad: sub rcx, r14
    rcx = t293;

    // 0x181189cc4: add rax, rcx
    rax = t294;

    // 0x181189cc7: sub rax, rdx
    rax = t295;

    // 0x181189cca: sub rax, rsi
    rax = t296;

    // 0x181189cd7: add rcx, rax
    rcx = t297;

    // 0x181189ce4: add rdx, rcx
    rdx = v14299;

    // 0x181189d1a: mov rax, r11
    rax = v13848;

    // 0x181189d24: mov rsi, rax
    rsi = v14367;

    // 0x181189d35: mov r13, rsi
    r13 = v14376;

    // 0x181189d3a: mov rsi, rdx
    rsi = v14406;

    // 0x181189d44: mov r10, r11
    r10 = v13848;

    // 0x181189d8b: mov rax, rdi
    rax = v14321;

    // 0x181189d92: mov rcx, rdi
    rcx = v14321;

    // 0x181189d9d: mov r8, rdi
    r8 = v14321;

    // 0x181189de7: mov r10, r13
    r10 = v14404;

    // 0x181189e22: mov r12, qword ptr [rbp - 0x20]
    r12 = v14567;

    // 0x181189e5c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13848;

    // 0x181189e6f: mov rax, qword ptr [rbp - 0x70]
    rax = v14321;

    // 0x181189eee: or rdx, rsi
    rdx = v15130;

    // 0x181189f06: or rdx, rcx
    rdx = v15146;

    // 0x181189f13: mov r8, rdx
    r8 = v15162;

    // 0x181189f16: xor r8, rdi
    r8 = v15169;

    // 0x181189f1d: mov rcx, r8
    rcx = v15180;

    // 0x181189f24: mov rsi, r8
    rsi = v15180;

    // 0x181189f38: mov r11, rdx
    r11 = v15162;

    // 0x181189f3b: xor r11, r10
    r11 = v15209;

    // 0x181189f42: mov rcx, r11
    rcx = v15220;

    // 0x181189f49: mov rbx, r11
    rbx = v15220;

    // 0x181189f7b: mov r10, rdx
    r10 = v15162;

    // 0x181189f7e: xor r10, r8
    r10 = v15287;

    // 0x181189f85: mov rcx, r10
    rcx = v15298;

    // 0x181189f8c: mov r11, r10
    r11 = v15298;

    // 0x181189fba: xor rdx, rdi
    rdx = v15361;

    // 0x181189fc1: mov rcx, rdx
    rcx = v15370;

    // 0x181189fc8: mov r10, rdx
    r10 = v15370;

    // 0x18118a001: mov rbx, qword ptr [rbp - 0x68]
    rbx = v14194;

    // 0x18118a017: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13848;

    // 0x18118a01b: xor rsi, rax
    rsi = v15484;

    // 0x18118a022: mov rcx, rsi
    rcx = v15495;

    // 0x18118a029: mov rdi, rsi
    rdi = v15495;

    // 0x18118a055: mov r13, qword ptr [rbp - 0xa8]
    r13 = v13809;

    // 0x18118a05c: mov rdi, r13
    rdi = v15554;

    // 0x18118a05f: xor rdi, rsi
    rdi = v15552;

    // 0x18118a066: mov rcx, rdi
    rcx = v15565;

    // 0x18118a06d: mov r9, rdi
    r9 = v15565;

    // 0x18118a081: mov r10, r13
    r10 = v15554;

    // 0x18118a084: xor r10, r8
    r10 = v15594;

    // 0x18118a08b: mov rcx, r10
    rcx = v15605;

    // 0x18118a092: mov r11, r10
    r11 = v15605;

    // 0x18118a0c4: mov rdi, r13
    rdi = v15554;

    // 0x18118a0c7: xor rdi, rsi
    rdi = v15672;

    // 0x18118a0ce: mov rcx, rdi
    rcx = v15683;

    // 0x18118a0d5: mov r10, rdi
    r10 = v15683;

    // 0x18118a0f6: mov r12, qword ptr [rbp - 0x70]
    r12 = v14321;

    // 0x18118a0fa: mov rsi, r12
    rsi = v15739;

    // 0x18118a0fd: mov r15, qword ptr [rbp - 0x28]
    r15 = v14517;

    // 0x18118a107: mov r14, qword ptr [rbp - 0x18]
    r14 = v13531;

    // 0x18118a10f: imul rax, rbx
    rax = v15544;

    // 0x18118a126: mov r10, r13
    r10 = v15554;

    // 0x18118a129: xor r10, r8
    r10 = v15787;

    // 0x18118a130: mov rcx, r10
    rcx = v15798;

    // 0x18118a137: mov r11, r10
    r11 = v15798;

    // 0x18118a163: mov r11, r8
    r11 = v15864;

    // 0x18118a170: mov r10, r13
    r10 = v15554;

    // 0x18118a173: xor r10, r8
    r10 = v15868;

    // 0x18118a17a: mov rcx, r10
    rcx = v15879;

    // 0x18118a181: mov rbx, r10
    rbx = v15879;

    // 0x18118a1a7: mov rcx, rbx
    rcx = v15939;

    // 0x18118a1be: add r15, rax
    r15 = v15767;

    // 0x18118a1db: mov r11, rcx
    r11 = v16008;

    // 0x18118a1e2: mov rcx, r12
    rcx = v15739;

    // 0x18118a1f5: mov rdi, rsi
    rdi = v15908;

    // 0x18118a1fc: sub rsi, r12
    rsi = v15908;

    // 0x18118a1ff: mov r9, rdi
    r9 = v16046;

    // 0x18118a20d: mov rdi, r12
    rdi = v15739;

    // 0x18118a210: mov r13, r12
    r13 = v15739;

    // 0x18118a230: or rdx, rsi
    rdx = v16098;

    // 0x18118a23d: mov r8, rdx
    r8 = v16154;

    // 0x18118a240: xor r8, rsi
    r8 = v16161;

    // 0x18118a247: mov rcx, r8
    rcx = v16172;

    // 0x18118a24e: mov rdi, r8
    rdi = v16172;

    // 0x18118a255: shr rdi, cl
    rdi = v16187;

    // 0x18118a269: mov r9, rdx
    r9 = v16154;

    // 0x18118a26c: xor r9, r8
    r9 = v16212;

    // 0x18118a273: mov rcx, r9
    rcx = v16223;

    // 0x18118a27a: mov rsi, r9
    rsi = v16223;

    // 0x18118a298: mov r9, rdx
    r9 = v16154;

    // 0x18118a29b: xor r9, r8
    r9 = v16270;

    // 0x18118a2a2: mov rcx, r9
    rcx = v16281;

    // 0x18118a2a9: mov r10, r9
    r10 = v16281;

    // 0x18118a2d7: or rdi, rcx
    rdi = v16312;

    // 0x18118a2e7: mov r8, rdx
    r8 = v16154;

    // 0x18118a2ea: xor r8, rdi
    r8 = v16355;

    // 0x18118a2f1: mov rcx, r8
    rcx = v16366;

    // 0x18118a2f8: mov r9, r8
    r9 = v16366;

    // 0x18118a336: xor rdx, rdi
    rdx = v16443;

    // 0x18118a33d: mov rcx, rdx
    rcx = v16452;

    // 0x18118a344: mov r8, rdx
    r8 = v16452;

    // 0x18118a35f: mov rcx, r8
    rcx = v16492;

    // 0x18118a365: sub rcx, rax
    rcx = v16512;

    // 0x18118a37f: mov rdi, r13
    rdi = v16089;

    // 0x18118a382: xor rdi, rsi
    rdi = v16538;

    // 0x18118a389: mov rcx, rdi
    rcx = v16549;

    // 0x18118a390: mov r10, rdi
    r10 = v16549;

    // 0x18118a3a7: mov r9, r13
    r9 = v16089;

    // 0x18118a3aa: xor r9, r8
    r9 = v16585;

    // 0x18118a3b1: mov rcx, r9
    rcx = v16596;

    // 0x18118a3b8: mov rdi, r9
    rdi = v16596;

    // 0x18118a3da: mov r8, r13
    r8 = v16089;

    // 0x18118a3dd: xor r8, rsi
    r8 = v16647;

    // 0x18118a3e4: mov rcx, r8
    rcx = v16658;

    // 0x18118a3eb: mov r9, r8
    r9 = v16658;

    // 0x18118a3f2: shr r9, cl
    r9 = v16673;

    // 0x18118a437: mov rdi, r13
    rdi = v16089;

    // 0x18118a43a: xor rdi, rsi
    rdi = v16754;

    // 0x18118a441: mov rcx, rdi
    rcx = v16765;

    // 0x18118a448: mov r8, rdi
    r8 = v16765;

    // 0x18118a477: mov r9, rsi
    r9 = v16828;

    // 0x18118a484: mov rdi, r13
    rdi = v16089;

    // 0x18118a487: xor rdi, rsi
    rdi = v16837;

    // 0x18118a48e: mov rcx, rdi
    rcx = v16848;

    // 0x18118a495: mov r8, rdi
    r8 = v16848;

    // 0x18118a4ac: sub r8, rax
    r8 = v16895;

    // 0x18118a4af: sub r8, rdx
    r8 = v16903;

    // 0x18118a4c6: add r15, rax
    r15 = v16929;

    // 0x18118a4c9: add r15, rdx
    r15 = v16937;

    // 0x18118a4d0: mov r10, r9
    r10 = v16835;

    // 0x18118a4e7: add r15, rcx
    r15 = v16972;

    // 0x18118a4f8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13848;

    // 0x18118a4fc: mov rsi, rdi
    rsi = v17001;

    // 0x18118a4ff: xor rsi, rax
    rsi = v16999;

    // 0x18118a506: mov rcx, rsi
    rcx = v17012;

    // 0x18118a50d: mov rdx, rsi
    rdx = v17012;

    // 0x18118a524: xor rdi, rsi
    rdi = v17048;

    // 0x18118a52b: mov rcx, rdi
    rcx = v17057;

    // 0x18118a532: mov r8, rdi
    r8 = v17057;

    // 0x18118a57b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v13467;

    // 0x18118a589: mov rsi, r13
    rsi = v17147;

    // 0x18118a590: mov r9, rcx
    r9 = v17119;

    // 0x18118a5b9: mov r9, r13
    r9 = v17147;

    // 0x18118a5f4: or r15, rcx
    r15 = v17319;

    // 0x18118a60b: mov r13, qword ptr [rbp - 0x68]
    r13 = v14194;

    // 0x18118a613: mov r14, qword ptr [rbp - 0x58]
    r14 = v13692;

    // 0x18118a617: add rcx, r14
    rcx = t298;

    // 0x18118a61a: sub rcx, rdx
    rcx = v17361;

    // 0x18118a61d: add rdx, rax
    rdx = v17333;

    // 0x18118a62d: or r12, r10
    r12 = v16957;

    // 0x18118a634: or r12, r11
    r12 = v16014;

    // 0x18118a63e: mov rax, r12
    rax = v17413;

    // 0x18118a641: mov r12, qword ptr [rbp - 0x28]
    r12 = v15910;

    // 0x18118a645: or rax, r12
    rax = v17433;

    // 0x18118a653: add rsi, rcx
    rsi = v17387;

    // 0x18118a662: mov r11, qword ptr [rbp - 0x30]
    r11 = v15908;

    // 0x18118a694: mov r9, rdi
    r9 = v17567;

    // 0x18118a69b: or rax, r9
    rax = v17577;

    // 0x18118a6d8: or rax, rcx
    rax = v17663;

    // 0x18118a6db: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13848;

    // 0x18118a70f: mov r9, rsi
    r9 = v17775;

    // 0x18118a716: or rbx, r9
    rbx = v17785;

    // 0x18118a719: mov r9, qword ptr [rbp - 0x100]
    r9 = v14404;

    // 0x18118a74e: or rbx, rcx
    rbx = v17878;

    // 0x18118a751: sub rbx, rax
    rbx = v17892;

    // 0x18118a754: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15458;

    // 0x18118a758: mov rcx, rsi
    rcx = v17907;

    // 0x18118a75f: add rax, rcx
    rax = v17911;

    // 0x18118a762: mov r9, qword ptr [rbp - 0x60]
    r9 = v13705;

    // 0x18118a766: sub r9, rax
    r9 = v17923;

    // 0x18118a769: mov rdx, r9
    rdx = v17925;

    // 0x18118a76c: imul rdx, r13
    rdx = v17933;

    // 0x18118a770: add rcx, rdx
    rcx = v17935;

    // 0x18118a773: sub rbx, rcx
    rbx = t299;

    // 0x18118a77a: mov rcx, r14
    rcx = v17359;

    // 0x18118a77d: sub rcx, rax
    rcx = v17959;

    // 0x18118a780: sub rcx, rdx
    rcx = t300;

    // 0x18118a783: sub rcx, rbx
    rcx = v17969;

    // 0x18118a786: add rbx, rdx
    rbx = v17935;

    // 0x18118a789: sub r9, rbx
    r9 = t301;

    // 0x18118a78c: add rbx, rax
    rbx = v17985;

    // 0x18118a78f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v16008;

    // 0x18118a797: sub r9, rcx
    r9 = v17993;

    // 0x18118a79a: add rbx, rcx
    rbx = v18001;

    // 0x18118a79d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v17395;

    // 0x18118a7a5: add rbx, r9
    rbx = v18023;

    // 0x18118a7a8: mov rax, qword ptr [rbp - 0xb8]
    rax = v14073;

    // 0x18118a7af: or rax, r12
    rax = v17433;

    // 0x18118a7b2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v13975;

    // 0x18118a7b9: or rcx, qword ptr [rbp - 0xb0]
    rcx = v14177;

    // 0x18118a7c0: or rcx, rax
    rcx = v18047;

    // 0x18118a7c3: mov r9, rcx
    r9 = v18063;

    // 0x18118a7e5: mov r13, qword ptr [rbp - 0x88]
    r13 = v13822;

    // 0x18118a7ec: xor rax, r13
    rax = t302;

    // 0x18118a7ef: sub rax, r15
    rax = t303;

    // 0x18118a7f6: add rax, r15
    rax = v17326;

    // 0x18118a80e: mov r9, qword ptr [rbp - 0xe0]
    r9 = v16069;

    // 0x18118a820: add rcx, r9
    rcx = v18167;

    // 0x18118a827: mov rdx, qword ptr [rbp - 0x90]
    rdx = v13731;

    // 0x18118a82e: sub rdx, rax
    rdx = t304;

    // 0x18118a831: add rax, rcx
    rax = v18123;

    // 0x18118a834: sub rdx, rcx
    rdx = v18189;

    // 0x18118a83b: add rdx, rax
    rdx = v18197;

    // 0x18118a845: mov r15, qword ptr [rbp - 0x78]
    r15 = v14912;

    // 0x18118a85e: mov r9, qword ptr [rbp - 0x50]
    r9 = v14986;

    // 0x18118a866: mov rdx, rcx
    rdx = v18274;

    // 0x18118a86d: or r15, rdx
    r15 = v18248;

    // 0x18118a88b: or r15, rax
    r15 = v18327;

    // 0x18118a88e: mov r11, r15
    r11 = v18334;

    // 0x18118a895: mov rax, r9
    rax = v18272;

    // 0x18118a89c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14931;

    // 0x18118a8a0: or rcx, rax
    rcx = v18356;

    // 0x18118a8ae: or rcx, rax
    rcx = v18374;

    // 0x18118a8b1: mov rdi, rcx
    rdi = v18388;

    // 0x18118a8d4: and eax, r13d
    rax = t305;

    // 0x18118a8d7: add eax, eax
    rax = t306;

    // 0x18118a8d9: lea r15d, [rcx + r13]
    r15 = t307;

    // 0x18118a8dd: mov r8, rcx
    r8 = v18419;

    // 0x18118a8e0: mov ecx, r15d
    rcx = t307;

    // 0x18118a8e3: sub r15d, eax
    r15 = t308;

    // 0x18118a8e6: mov rdx, r13
    rdx = v18102;

    // 0x18118a8e9: shr rdx, 0x1b
    rdx = t309;

    // 0x18118a8ed: mov r10, r8
    r10 = v18449;

    // 0x18118a8f0: mov rax, r8
    rax = v18449;

    // 0x18118a8f7: and edx, eax
    rdx = t310;

    // 0x18118a900: imul rsi, rdi
    rsi = v18490;

    // 0x18118a914: and ecx, r8d
    rcx = t311;

    // 0x18118a917: and r15d, r8d
    r15 = t312;

    // 0x18118a91a: mov rsi, r13
    rsi = v18102;

    // 0x18118a91d: shr rsi, 0x1c
    rsi = t313;

    // 0x18118a921: mov r9, r10
    r9 = v18471;

    // 0x18118a924: mov r11, r10
    r11 = v18471;

    // 0x18118a937: add r9d, esi
    r9 = t314;

    // 0x18118a93f: seta r8b
    r8 = t315;

    // 0x18118a948: seta al
    rax = t316;

    // 0x18118a94b: add r9d, r8d
    r9 = t317;

    // 0x18118a94e: mov r10d, r9d
    r10 = t317;

    // 0x18118a951: and r10d, r12d
    r10 = t318;

    // 0x18118a954: sub r9d, edx
    r9 = t319;

    // 0x18118a957: sub r9d, eax
    r9 = t320;

    // 0x18118a95a: and r12d, r9d
    r12 = t321;

    // 0x18118a95d: shl r9, 0x1c
    r9 = t322;

    // 0x18118a961: or r15, r9
    r15 = t323;

    // 0x18118a964: mov rdi, r13
    rdi = v18102;

    // 0x18118a967: shr rdi, 0x37
    rdi = t324;

    // 0x18118a96f: mov r9, r11
    r9 = v18562;

    // 0x18118a976: and edi, r9d
    rdi = t325;

    // 0x18118a979: mov r9, r13
    r9 = v18102;

    // 0x18118a97c: shr r9, 0x38
    r9 = t326;

    // 0x18118a987: seta cl
    rcx = t327;

    // 0x18118a98a: add esi, r8d
    rsi = t328;

    // 0x18118a993: sete sil
    rsi = t329;

    // 0x18118a997: and r8b, sil
    r8 = t330;

    // 0x18118a99a: or r8b, cl
    r8 = t331;

    // 0x18118a9a0: mov r12, qword ptr [rbp - 0x118]
    r12 = v12066;

    // 0x18118a9a7: mov rsi, qword ptr [rbp - 8]
    rsi = v16980;

    // 0x18118a9af: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v17457;

    // 0x18118a9c0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v18217;

    // 0x18118a9cc: seta bl
    rbx = t332;

    // 0x18118a9cf: add edx, eax
    rdx = t333;

    // 0x18118a9d1: neg edx
    rdx = t334;

    // 0x18118a9d9: sete cl
    rcx = t335;

    // 0x18118a9dc: and al, cl
    rax = t336;

    // 0x18118a9de: or al, bl
    rax = t337;

    // 0x18118a9e0: add al, dil
    rax = t338;

    // 0x18118a9e3: add r11b, r9b
    r11 = t339;

    // 0x18118a9e6: add r11b, r8b
    r11 = t340;

    // 0x18118a9e9: sub r11b, al
    r11 = t341;

    // 0x18118a9f6: and r15, rax
    r15 = t342;

    // 0x18118a9f9: movzx eax, r11b
    rax = t343;

    // 0x18118a9fd: shl rax, 0x38
    rax = t344;

    // 0x18118aa01: or r15, rax
    r15 = t345;

    // 0x18118aa0e: mov r9, qword ptr [rbp - 0x40]
    r9 = v13527;

    // 0x18118aa22: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v14073;

    // 0x18118aa29: or rcx, qword ptr [rbp - 0xc0]
    rcx = v13975;

    // 0x18118aa30: or rcx, qword ptr [rbp - 0xb0]
    rcx = v14177;

    // 0x18118aa37: or rcx, qword ptr [rbp - 0xd8]
    rcx = v17435;

    // 0x18118aa3e: xor r11, r13
    r11 = t346;

    // 0x18118aa41: sub r13, r15
    r13 = t347;

    // 0x18118aa48: mov rax, qword ptr [rbp - 0x78]
    rax = v18334;

    // 0x18118aa4c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v18509;

    // 0x18118aa53: add r13, r15
    r13 = v18934;

    // 0x18118aa5d: mov r14, r15
    r14 = v18934;

    // 0x18118aa60: sub r14, rax
    r14 = v19035;

    // 0x18118aa63: mov r8, qword ptr [rbp - 0x68]
    r8 = v14194;

    // 0x18118aa67: imul r14, r8
    r14 = v19037;

    // 0x18118aa6b: add rcx, r14
    rcx = t348;

    // 0x18118aa6e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v18490;

    // 0x18118aa72: sub rdi, rcx
    rdi = t349;

    // 0x18118aa82: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v13467;

    // 0x18118aa8d: mov rsi, rdx
    rsi = v19080;

    // 0x18118aa90: sub rsi, rax
    rsi = v19082;

    // 0x18118aa93: sub rsi, r14
    rsi = t350;

    // 0x18118aa96: mov r10, qword ptr [rbp - 0x128]
    r10 = v13744;

    // 0x18118aa9d: sub r10, rax
    r10 = v19100;

    // 0x18118aaa0: sub r10, r14
    r10 = t351;

    // 0x18118aaa3: add r14, rax
    r14 = v19047;

    // 0x18118aaa6: mov rax, qword ptr [rbp - 0x28]
    rax = v15910;

    // 0x18118aaae: sub rsi, rdi
    rsi = v19092;

    // 0x18118aab1: sub r10, rdi
    r10 = v19110;

    // 0x18118aab4: add r14, rdi
    r14 = v19118;

    // 0x18118aac1: add rsi, rdi
    rsi = t352;

    // 0x18118aac4: mov r15, qword ptr [rbp - 0x20]
    r15 = v16008;

    // 0x18118aacc: sub r10, rsi
    r10 = v19140;

    // 0x18118aacf: add r14, rsi
    r14 = v19148;

    // 0x18118aad2: mov r13, qword ptr [rbp - 0x18]
    r13 = v17395;

    // 0x18118aada: add r14, r10
    r14 = v19180;

    // 0x18118aae5: mov rsi, qword ptr [rbp - 0x130]
    rsi = v13757;

    // 0x18118aaec: mov r10, qword ptr [rbp - 0x70]
    r10 = v14321;

    // 0x18118aaf0: sub r10, rsi
    r10 = t353;

    // 0x18118aaf3: mov r14, qword ptr [rbp - 0xe8]
    r14 = v17413;

    // 0x18118aafe: add r10, rsi
    r10 = v19213;

    // 0x18118ab09: mov rsi, qword ptr [rbp - 0x138]
    rsi = v13770;

    // 0x18118ab10: sub rsi, rbx
    rsi = t354;

    // 0x18118ab13: sub rsi, rcx
    rsi = t355;

    // 0x18118ab20: add rcx, rsi
    rcx = t356;

    // 0x18118ab2e: or rsi, qword ptr [rbp - 0x150]
    rsi = v13497;

    // 0x18118ab35: or rsi, r13
    rsi = v19291;

    // 0x18118ab38: mov r10, r13
    r10 = v19188;

    // 0x18118ab3b: imul rsi, rcx
    rsi = v19270;

    // 0x18118ab42: add rdx, rsi
    rdx = t357;

    // 0x18118ab4e: mov r13, qword ptr [rbp - 0x30]
    r13 = v15908;

    // 0x18118ab52: mov rsi, r13
    rsi = v19344;

    // 0x18118ab58: mov r9, qword ptr [rbp - 0x10]
    r9 = v13848;

    // 0x18118ab5c: mov rdi, r9
    rdi = v19355;

    // 0x18118ab6a: sub rdi, rsi
    rdi = v19359;

    // 0x18118ab6d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15458;

    // 0x18118ab75: add rsi, rcx
    rsi = v19387;

    // 0x18118ab78: sub r9, rsi
    r9 = v19355;

    // 0x18118ab7f: add rcx, r9
    rcx = v19407;

    // 0x18118ab82: sub rdi, rcx
    rdi = v19377;

    // 0x18118ab89: mov rcx, r11
    rcx = v18985;

    // 0x18118ab8c: sub rcx, rsi
    rcx = v19431;

    // 0x18118ab8f: sub rcx, r9
    rcx = v19433;

    // 0x18118ab92: sub rcx, rdi
    rcx = v19441;

    // 0x18118ab99: mov rbx, r15
    rbx = v19166;

    // 0x18118ab9c: mov rdx, qword ptr [rbp - 0x148]
    rdx = v13783;

    // 0x18118aba3: sub rdx, rsi
    rdx = v19463;

    // 0x18118aba6: sub rdx, r9
    rdx = v19465;

    // 0x18118aba9: sub rdx, rdi
    rdx = v19473;

    // 0x18118abac: sub rdx, rcx
    rdx = v19481;

    // 0x18118abb3: add r9, rsi
    r9 = v19391;

    // 0x18118abb6: add r9, rdi
    r9 = v19427;

    // 0x18118abb9: add r9, rcx
    r9 = v19457;

    // 0x18118abbc: add r9, rdx
    r9 = v19497;

    // 0x18118abd1: mov r10, qword ptr [rbp - 0x120]
    r10 = v13796;

    // 0x18118abd8: imul rsi, r10
    rsi = t358;

    // 0x18118abdc: mov r9, qword ptr [rbp - 0x158]
    r9 = v13554;

    // 0x18118abe3: add rsi, r9
    rsi = t359;

    // 0x18118abf0: imul rdx, r8
    rdx = v19562;

    // 0x18118abfe: imul rcx, r8
    rcx = v19568;

    // 0x18118ac02: mov r15, rax
    r15 = v19126;

    // 0x18118ac05: or r8, rax
    r8 = v19045;

    // 0x18118ac08: imul r8, rsi
    r8 = v19554;

    // 0x18118ac16: imul rsi, r10
    rsi = t360;

    // 0x18118ac1a: add r11, r9
    r11 = t361;

    // 0x18118ac1d: add rsi, r9
    rsi = t362;

    // 0x18118ac20: mov r9, qword ptr [rbp - 0x140]
    r9 = v14229;

    // 0x18118ac27: add r9, qword ptr [rbp - 0x170]
    r9 = t363;

    // 0x18118ac2e: sub r11, r8
    r11 = t364;

    // 0x18118ac31: sub rsi, r8
    rsi = t365;

    // 0x18118ac34: sub r9, r8
    r9 = t366;

    // 0x18118ac37: add r8, qword ptr [rbp - 0x160]
    r8 = t367;

    // 0x18118ac42: sub rsi, r11
    rsi = v19627;

    // 0x18118ac45: sub r9, r11
    r9 = v19635;

    // 0x18118ac48: add r8, r11
    r8 = v19643;

    // 0x18118ac4b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v16436;

    // 0x18118ac56: sub r9, rsi
    r9 = v19663;

    // 0x18118ac59: add r8, rsi
    r8 = v19671;

    // 0x18118ac5c: mov r11, qword ptr [rbp - 0xf8]
    r11 = v16835;

    // 0x18118ac67: add r8, r9
    r8 = v19693;

    // 0x18118ac72: mov rax, qword ptr [rbp - 0xa8]
    rax = v13809;

    // 0x18118ac79: mov rsi, r13
    rsi = v19344;

    // 0x18118ac7c: sub rsi, rax
    rsi = v19728;

    // 0x18118ac83: add rsi, rax
    rsi = v19726;

    // 0x18118ac8e: mov rax, qword ptr [rbp - 0x88]
    rax = v19016;

    // 0x18118aca7: mov r9, qword ptr [rbp - 0x168]
    r9 = v13835;

    // 0x18118acbc: mov rdi, rsi
    rdi = v19782;

    // 0x18118acbf: mov r8, qword ptr [rbp - 0x58]
    r8 = v18399;

    // 0x18118acc6: add rax, rdi
    rax = v19788;

    // 0x18118acce: add r8, rax
    r8 = v19786;

    // 0x18118acd1: mov r14, r8
    r14 = v19808;

    // 0x18118ace8: add r8, rdi
    r8 = v19788;

    // 0x18118aceb: sub r8, rax
    r8 = v19840;

    // 0x18118acee: add rax, qword ptr [rbp - 0x50]
    rax = v18562;

    // 0x18118acf2: mov rsi, r9
    rsi = v19832;

    // 0x18118acf9: sub r8, rsi
    r8 = v19848;

    // 0x18118acfc: sub r9, rsi
    r9 = v19832;

    // 0x18118acff: add rax, rsi
    rax = v19856;

    // 0x18118ad06: sub r9, r8
    r9 = v19878;

    // 0x18118ad09: add rax, r8
    rax = v19886;

    // 0x18118ad10: add rax, r9
    rax = v19906;

    // 0x18118ad1b: mov rsi, qword ptr [rbp - 0x110]
    rsi = v15939;

    // 0x18118ad22: mov rdi, qword ptr [rbp - 0x108]
    rdi = v16492;

    // 0x18118ad40: mov rdi, rsi
    rdi = v19959;

    // 0x18118ad54: add rsi, rax
    rsi = v19971;

    // 0x18118ad77: sub rcx, rax
    rcx = v19570;

    // 0x18118ad8c: sub rcx, rdi
    rcx = v20024;

    // 0x18118ada7: sub rcx, r8
    rcx = v20040;

    // 0x18118adb1: add rax, rdx
    rax = v20002;

    // 0x18118adb4: add rax, rdi
    rax = v20090;

    // 0x18118adb7: add rax, r8
    rax = v20098;

    // 0x18118adba: add rax, rcx
    rax = v20106;

    // 0x18118add5: pop rbp
    rbp = v13427;

    // 0x1803ec9c5: mov rsp, r12
    rsp = v18787;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v18802;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18037;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18826;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v19194;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5720;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v19231;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v19319;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v19525;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v19707;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v19742;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v19761;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5748;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v19918;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5758;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5762;

    // 0x18006d77f: mov rsi, rcx
    rsi = v20180;

    // 0x18006d796: mov r8, rdx
    r8 = v20182;

    // 0x18006d799: imul r8, rax
    r8 = t368;

    // 0x18006d79d: mov r15, r8
    r15 = v20344;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t369;

    // 0x18006d7a4: mov rcx, r8
    rcx = v20344;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t370;

    // 0x18006d7ab: shr r15, cl
    r15 = t371;

    // 0x18006d7ae: xor r15, r8
    r15 = t372;

    // 0x18006d7b1: imul r15, rax
    r15 = t373;

    // 0x18006d7b5: xor r15, rdx
    r15 = t374;

    // 0x18006d7bb: mov rcx, qword ptr [rax + 8]
    rcx = v2905;

    // 0x18006d7d3: imul rax, r15
    rax = t375;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t376;

    // 0x18006d7e4: xor rdi, rax
    rdi = t377;

    // 0x18006d7f1: imul rax, r15
    rax = t378;

    // 0x18006d7ff: xor rbx, rax
    rbx = t379;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t380;

    // 0x18006d855: sub rax, r15
    rax = t381;

    // 0x18006d858: mov rcx, rdi
    rcx = v20423;

    // 0x18006d85b: mov rdx, rbx
    rdx = v20438;

    // 0x18006d862: pop rbx
    rbx = v20200;

    // 0x18006d863: pop rdi
    rdi = v20166;

    // 0x18006d864: pop rsi
    rsi = v20208;

    // 0x18006d865: pop r12
    r12 = v20202;

    // 0x18006d867: pop r13
    r13 = v20212;

    // 0x18006d869: pop r14
    r14 = v20192;

    // 0x18006d86b: pop r15
    r15 = v20188;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t382;
    *(uint8_t*)0x7fff001fee4e = t383;
    *(uint8_t*)0x7fff001fee4d = t384;
    *(uint8_t*)0x7fff001fee4c = t385;
    *(uint8_t*)0x7fff001fee4b = t386;
    *(uint8_t*)0x7fff001fee4a = t387;
    *(uint8_t*)0x7fff001fee49 = t388;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t389;
    *(uint8_t*)0x7fff001fee7e = t390;
    *(uint8_t*)0x7fff001fee7d = t391;
    *(uint8_t*)0x7fff001fee7c = t392;
    *(uint8_t*)0x7fff001fee7b = t393;
    *(uint8_t*)0x7fff001fee7a = t394;
    *(uint8_t*)0x7fff001fee79 = t395;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t396;
    *(uint8_t*)0x7fff001fee26 = t397;
    *(uint8_t*)0x7fff001fee25 = t398;
    *(uint8_t*)0x7fff001fee24 = t399;
    *(uint8_t*)0x7fff001fee23 = t400;
    *(uint8_t*)0x7fff001fee22 = t401;
    *(uint8_t*)0x7fff001fee21 = t402;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t403;
    *(uint8_t*)0x7fff001feebe = t404;
    *(uint8_t*)0x7fff001feebd = t405;
    *(uint8_t*)0x7fff001feebc = t406;
    *(uint8_t*)0x7fff001feebb = t407;
    *(uint8_t*)0x7fff001feeba = t408;
    *(uint8_t*)0x7fff001feeb9 = t409;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t410;
    *(uint8_t*)0x7fff001feec6 = t411;
    *(uint8_t*)0x7fff001feec5 = t412;
    *(uint8_t*)0x7fff001feec4 = t413;
    *(uint8_t*)0x7fff001feec3 = t414;
    *(uint8_t*)0x7fff001feec2 = t415;
    *(uint8_t*)0x7fff001feec1 = t416;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t417;
    *(uint8_t*)0x7fff001feee6 = t418;
    *(uint8_t*)0x7fff001feee5 = t419;
    *(uint8_t*)0x7fff001feee4 = t420;
    *(uint8_t*)0x7fff001feee3 = t421;
    *(uint8_t*)0x7fff001feee2 = t422;
    *(uint8_t*)0x7fff001feee1 = t423;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t424;
    *(uint8_t*)0x7fff001feefe = t425;
    *(uint8_t*)0x7fff001feefd = t426;
    *(uint8_t*)0x7fff001feefc = t427;
    *(uint8_t*)0x7fff001feefb = t428;
    *(uint8_t*)0x7fff001feefa = t429;
    *(uint8_t*)0x7fff001feef9 = t430;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t431;
    *(uint8_t*)0x7fff001fef0e = t432;
    *(uint8_t*)0x7fff001fef0d = t433;
    *(uint8_t*)0x7fff001fef0c = t434;
    *(uint8_t*)0x7fff001fef0b = t435;
    *(uint8_t*)0x7fff001fef0a = t436;
    *(uint8_t*)0x7fff001fef09 = t437;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t438;
    *(uint8_t*)0x7fff001fef36 = t439;
    *(uint8_t*)0x7fff001fef35 = t440;
    *(uint8_t*)0x7fff001fef34 = t441;
    *(uint8_t*)0x7fff001fef33 = t442;
    *(uint8_t*)0x7fff001fef32 = t443;
    *(uint8_t*)0x7fff001fef31 = t444;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t445;
    *(uint8_t*)0x7fff001fef66 = t446;
    *(uint8_t*)0x7fff001fef65 = t447;
    *(uint8_t*)0x7fff001fef64 = t448;
    *(uint8_t*)0x7fff001fef63 = t449;
    *(uint8_t*)0x7fff001fef62 = t450;
    *(uint8_t*)0x7fff001fef61 = t451;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t452;
    *(uint8_t*)0x7fff001fef7e = t453;
    *(uint8_t*)0x7fff001fef7d = t454;
    *(uint8_t*)0x7fff001fef7c = t455;
    *(uint8_t*)0x7fff001fef7b = t456;
    *(uint8_t*)0x7fff001fef7a = t457;
    *(uint8_t*)0x7fff001fef79 = t458;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t459;
    *(uint8_t*)0x7fff001fefbe = t460;
    *(uint8_t*)0x7fff001fefbd = t461;
    *(uint8_t*)0x7fff001fefbc = t462;
    *(uint8_t*)0x7fff001fefbb = t463;
    *(uint8_t*)0x7fff001fefba = t464;
    *(uint8_t*)0x7fff001fefb9 = t465;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803df8b0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f29870: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f29881: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e2621b: push rbp
    *(uint8_t*)0x7fff001fee37 = t459;
    *(uint8_t*)0x7fff001fee36 = t460;
    *(uint8_t*)0x7fff001fee35 = t461;
    *(uint8_t*)0x7fff001fee34 = t462;
    *(uint8_t*)0x7fff001fee33 = t463;
    *(uint8_t*)0x7fff001fee32 = t464;
    *(uint8_t*)0x7fff001fee31 = t465;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e2622a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x180e2624b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xcc1e9016c43ccd22;

    // 0x180e26285: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t466;
    *(uint8_t*)0x7fff001fedc6 = t467;
    *(uint8_t*)0x7fff001fedc5 = t468;
    *(uint8_t*)0x7fff001fedc4 = t469;
    *(uint8_t*)0x7fff001fedc3 = t470;
    *(uint8_t*)0x7fff001fedc2 = t471;
    *(uint8_t*)0x7fff001fedc1 = t472;
    *(uint64_t*)0x7fff001fedc0 = v2865;

    // 0x180e262a5: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180e262bc: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e262c8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t473;
    *(uint8_t*)0x7fff001fee06 = t474;
    *(uint8_t*)0x7fff001fee05 = t475;
    *(uint8_t*)0x7fff001fee04 = t476;
    *(uint8_t*)0x7fff001fee03 = t477;
    *(uint8_t*)0x7fff001fee02 = t478;
    *(uint8_t*)0x7fff001fee01 = t479;
    *(uint64_t*)0x7fff001fee00 = v2981;

    // 0x180e262da: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2996;

    // 0x180e262e6: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t480;
    *(uint8_t*)0x7fff001fedfe = t481;
    *(uint8_t*)0x7fff001fedfd = t482;
    *(uint8_t*)0x7fff001fedfc = t483;
    *(uint8_t*)0x7fff001fedfb = t484;
    *(uint8_t*)0x7fff001fedfa = t485;
    *(uint8_t*)0x7fff001fedf9 = t486;
    *(uint64_t*)0x7fff001fedf8 = v3009;

    // 0x180e262f2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t487;
    *(uint8_t*)0x7fff001fee16 = t488;
    *(uint8_t*)0x7fff001fee15 = t489;
    *(uint8_t*)0x7fff001fee14 = t490;
    *(uint8_t*)0x7fff001fee13 = t491;
    *(uint8_t*)0x7fff001fee12 = t492;
    *(uint8_t*)0x7fff001fee11 = t493;
    *(uint64_t*)0x7fff001fee10 = v3022;

    // 0x180e262fe: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t494;
    *(uint8_t*)0x7fff001fedb6 = t495;
    *(uint8_t*)0x7fff001fedb5 = t496;
    *(uint8_t*)0x7fff001fedb4 = t497;
    *(uint8_t*)0x7fff001fedb3 = t498;
    *(uint8_t*)0x7fff001fedb2 = t499;
    *(uint8_t*)0x7fff001fedb1 = t500;
    *(uint64_t*)0x7fff001fedb0 = v3035;

    // 0x180e2630a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t501;
    *(uint8_t*)0x7fff001fee2e = t502;
    *(uint8_t*)0x7fff001fee2d = t503;
    *(uint8_t*)0x7fff001fee2c = t504;
    *(uint8_t*)0x7fff001fee2b = t505;
    *(uint8_t*)0x7fff001fee2a = t506;
    *(uint8_t*)0x7fff001fee29 = t507;
    *(uint64_t*)0x7fff001fee28 = v3048;

    // 0x180e2630e: mov qword ptr [rdx + r13], r13
    *(uint64_t*)0x0 = v2905;

    // 0x180e26334: mov edi, r14d
    *(bytes<0>*)<sym> = t508;

    // 0x180e2633c: and edi, edx
    *(bytes<0>*)<sym> = t509;

    // 0x180e2633e: lea r9d, [r14 + 8]
    *(bytes<0>*)<sym> = t510;

    // 0x180e26342: and r9d, edx
    *(bytes<0>*)<sym> = t511;

    // 0x180e26351: mov esi, edx
    *(bytes<0>*)<sym> = t512;

    // 0x180e26353: and esi, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x180e26355: cmp r9d, edi
    *(bytes<0>*)<sym> = t514;

    // 0x180e26358: mov r10d, edx
    *(bytes<0>*)<sym> = t512;

    // 0x180e2635b: adc r10d, 0
    *(bytes<0>*)<sym> = t515;

    // 0x180e26369: and ebx, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x180e2636b: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x180e26376: cmp ebx, esi
    *(bytes<0>*)<sym> = t517;

    // 0x180e26378: mov ebx, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x180e2637f: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2905;

    // 0x180e26383: mov qword ptr [r11 + rax], r13
    *(uint64_t*)0x8 = v2905;

    // 0x180e26387: movzx eax, bx
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x180e263ac: mov qword ptr [rax + r9], r13
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v2905;

    // 0x180e263b0: lea r9d, [r14 + 0x18]
    *(bytes<0>*)<sym> = t521;

    // 0x180e263b4: and r9d, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x180e263b7: cmp r9d, edi
    *(bytes<0>*)<sym> = t523;

    // 0x180e263ba: mov eax, edx
    *(bytes<0>*)<sym> = t512;

    // 0x180e263bc: adc eax, 0
    *(bytes<0>*)<sym> = t524;

    // 0x180e263c8: and edi, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x180e263cf: cmp edi, esi
    *(bytes<0>*)<sym> = t526;

    // 0x180e263d1: mov eax, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x180e263d8: movzx eax, ax
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x180e263e8: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t529;
    *(uint8_t*)0x7fff001fedd6 = t530;
    *(uint8_t*)0x7fff001fedd5 = t531;
    *(uint8_t*)0x7fff001fedd4 = t532;
    *(uint8_t*)0x7fff001fedd3 = t533;
    *(uint8_t*)0x7fff001fedd2 = t534;
    *(uint8_t*)0x7fff001fedd1 = t535;
    *(uint64_t*)0x7fff001fedd0 = v3418;

    // 0x180e263f9: movups xmmword ptr [rax + r9], xmm0
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint8_t*)0x20 = 0x0;
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint128_t*)0x18 = 0x0;

    // 0x180e263fe: lea eax, [r14 + 0x28]
    *(bytes<0>*)<sym> = t536;

    // 0x180e26402: and eax, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x180e2640c: cmp eax, 0x28
    *(bytes<0>*)<sym> = t538;

    // 0x180e26413: lea edi, [rsi + rdx]
    *(bytes<0>*)<sym> = t539;

    // 0x180e26423: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t540;

    // 0x180e2642d: and r9d, esi
    *(bytes<0>*)<sym> = t541;

    // 0x180e26430: add r9d, r12d
    *(bytes<0>*)<sym> = t542;

    // 0x180e26461: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint64_t*)0x28 = v3585;

    // 0x180e26499: lea r10d, [r14 + 0x30]
    *(bytes<0>*)<sym> = t543;

    // 0x180e2649d: and r10d, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x180e264a2: cmp r10d, 0x30
    *(bytes<0>*)<sym> = t545;

    // 0x180e264aa: lea r9d, [rsi + rdx]
    *(bytes<0>*)<sym> = t546;

    // 0x180e264bb: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t547;

    // 0x180e264c6: and r11d, esi
    *(bytes<0>*)<sym> = t548;

    // 0x180e264c9: add r11d, r12d
    *(bytes<0>*)<sym> = t549;

    // 0x180e26500: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t550;
    *(uint8_t*)0x7fff001fee26 = t551;
    *(uint8_t*)0x7fff001fee25 = t552;
    *(uint8_t*)0x7fff001fee24 = t553;
    *(uint8_t*)0x7fff001fee23 = t554;
    *(uint8_t*)0x7fff001fee22 = t555;
    *(uint8_t*)0x7fff001fee21 = t556;
    *(uint64_t*)0x7fff001fee20 = v3821;

    // 0x180e2650f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3850;

    // 0x180e26513: lea r9d, [r14 + 0x38]
    *(bytes<0>*)<sym> = t557;

    // 0x180e2651c: and r9d, esi
    *(bytes<0>*)<sym> = t558;

    // 0x180e26521: cmp r9d, 0x38
    *(bytes<0>*)<sym> = t559;

    // 0x180e26529: add edx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x180e26538: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t561;

    // 0x180e26542: and r11d, esi
    *(bytes<0>*)<sym> = t562;

    // 0x180e26545: add r11d, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x180e2655c: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x180e26583: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t564;
    *(uint8_t*)0x7fff001fedde = t565;
    *(uint8_t*)0x7fff001feddd = t566;
    *(uint8_t*)0x7fff001feddc = t567;
    *(uint8_t*)0x7fff001feddb = t568;
    *(uint8_t*)0x7fff001fedda = t569;
    *(uint8_t*)0x7fff001fedd9 = t570;
    *(uint64_t*)0x7fff001fedd8 = v4028;

    // 0x180e2669c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4359;

    // 0x180e266e4: cmp r8, rax
    *(bytes<0>*)<sym> = t571;

    // 0x180e26728: mov qword ptr [rcx + r10], r8
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint64_t*)0x30 = v4467;

    // 0x180e2672c: and r14d, esi
    *(bytes<0>*)<sym> = t572;

    // 0x180e2672f: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t573;
    *(uint8_t*)0x7fff001fee1e = t574;
    *(uint8_t*)0x7fff001fee1d = t575;
    *(uint8_t*)0x7fff001fee1c = t576;
    *(uint8_t*)0x7fff001fee1b = t577;
    *(uint8_t*)0x7fff001fee1a = t578;
    *(uint8_t*)0x7fff001fee19 = t579;
    *(uint64_t*)0x7fff001fee18 = v4529;

    // 0x180e26812: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v4732;

    // 0x180e26832: cmp r12, rcx
    *(bytes<0>*)<sym> = t580;

    // 0x180e268b8: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4847;

    // 0x180e268c3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t581;
    *(uint8_t*)0x7fff001fee26 = t582;
    *(uint8_t*)0x7fff001fee25 = t583;
    *(uint8_t*)0x7fff001fee24 = t584;
    *(uint8_t*)0x7fff001fee23 = t585;
    *(uint8_t*)0x7fff001fee22 = t586;
    *(uint8_t*)0x7fff001fee21 = t587;
    *(uint64_t*)0x7fff001fee20 = v4981;

    // 0x180e268dc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t588;
    *(uint8_t*)0x7fff001fee06 = t589;
    *(uint8_t*)0x7fff001fee05 = t590;
    *(uint8_t*)0x7fff001fee04 = t591;
    *(uint8_t*)0x7fff001fee03 = t592;
    *(uint8_t*)0x7fff001fee02 = t593;
    *(uint8_t*)0x7fff001fee01 = t594;
    *(uint64_t*)0x7fff001fee00 = v5023;

    // 0x180e268f2: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5058;

    // 0x180e26904: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t595;
    *(uint8_t*)0x7fff001fee16 = t596;
    *(uint8_t*)0x7fff001fee15 = t597;
    *(uint8_t*)0x7fff001fee14 = t598;
    *(uint8_t*)0x7fff001fee13 = t599;
    *(uint8_t*)0x7fff001fee12 = t600;
    *(uint8_t*)0x7fff001fee11 = t601;
    *(uint64_t*)0x7fff001fee10 = v5091;

    // 0x180e26949: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e26950: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e2697c: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e26987: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t602;
    *(uint8_t*)0x7fff001fee46 = t603;
    *(uint8_t*)0x7fff001fee45 = t604;
    *(uint8_t*)0x7fff001fee44 = t605;
    *(uint8_t*)0x7fff001fee43 = t606;
    *(uint8_t*)0x7fff001fee42 = t607;
    *(uint8_t*)0x7fff001fee41 = t608;
    *(uint64_t*)0x7fff001fee40 = v5315;

    // 0x180e2698f: mov qword ptr [r13 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t609;
    *(uint8_t*)0x7fff001fee7e = t610;
    *(uint8_t*)0x7fff001fee7d = t611;
    *(uint8_t*)0x7fff001fee7c = t612;
    *(uint8_t*)0x7fff001fee7b = t613;
    *(uint8_t*)0x7fff001fee7a = t614;
    *(uint8_t*)0x7fff001fee79 = t615;
    *(uint64_t*)0x7fff001fee78 = v5328;

    // 0x180e2699a: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e269b0: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e269e8: mov qword ptr [r13 + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v5468;

    // 0x180e269f0: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t616;
    *(uint8_t*)0x7fff001feec6 = t617;
    *(uint8_t*)0x7fff001feec5 = t618;
    *(uint8_t*)0x7fff001feec4 = t619;
    *(uint8_t*)0x7fff001feec3 = t620;
    *(uint8_t*)0x7fff001feec2 = t621;
    *(uint8_t*)0x7fff001feec1 = t622;
    *(uint64_t*)0x7fff001feec0 = v5481;

    // 0x180e26a05: mov qword ptr [r13 + 0xc8], rax
    *(uint64_t*)0x7fff001fef08 = v5508;

    // 0x180e26a27: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5538;

    // 0x180e26a5e: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5593;

    // 0x1800f0424: push r15
    *(uint8_t*)0x7fff001feff7 = t623;
    *(uint8_t*)0x7fff001feff6 = t624;
    *(uint8_t*)0x7fff001feff5 = t625;
    *(uint8_t*)0x7fff001feff4 = t626;
    *(uint8_t*)0x7fff001feff3 = t627;
    *(uint8_t*)0x7fff001feff2 = t628;
    *(uint8_t*)0x7fff001feff1 = t629;
    *(uint64_t*)0x7fff001feff0 = v5724;

    // 0x1800f0426: push r14
    *(uint8_t*)0x7fff001fefef = t630;
    *(uint8_t*)0x7fff001fefee = t631;
    *(uint8_t*)0x7fff001fefed = t632;
    *(uint8_t*)0x7fff001fefec = t633;
    *(uint8_t*)0x7fff001fefeb = t634;
    *(uint8_t*)0x7fff001fefea = t635;
    *(uint8_t*)0x7fff001fefe9 = t636;
    *(uint64_t*)0x7fff001fefe8 = v5728;

    // 0x1800f0428: push r12
    *(uint64_t*)0x7fff001fefe0 = v5738;

    // 0x1800f042a: push rsi
    *(uint8_t*)0x7fff001fefdf = t637;
    *(uint8_t*)0x7fff001fefde = t638;
    *(uint8_t*)0x7fff001fefdd = t639;
    *(uint8_t*)0x7fff001fefdc = t640;
    *(uint8_t*)0x7fff001fefdb = t641;
    *(uint8_t*)0x7fff001fefda = t642;
    *(uint8_t*)0x7fff001fefd9 = t643;
    *(uint64_t*)0x7fff001fefd8 = v5744;

    // 0x1800f042b: push rdi
    *(uint8_t*)0x7fff001fefd7 = t644;
    *(uint8_t*)0x7fff001fefd6 = t645;
    *(uint8_t*)0x7fff001fefd5 = t646;
    *(uint8_t*)0x7fff001fefd4 = t647;
    *(uint8_t*)0x7fff001fefd3 = t648;
    *(uint8_t*)0x7fff001fefd2 = t649;
    *(uint8_t*)0x7fff001fefd1 = t650;
    *(uint64_t*)0x7fff001fefd0 = v5702;

    // 0x1800f042c: push rbx
    *(uint8_t*)0x7fff001fefcf = t651;
    *(uint8_t*)0x7fff001fefce = t652;
    *(uint8_t*)0x7fff001fefcd = t653;
    *(uint8_t*)0x7fff001fefcc = t654;
    *(uint8_t*)0x7fff001fefcb = t655;
    *(uint8_t*)0x7fff001fefca = t656;
    *(uint8_t*)0x7fff001fefc9 = t657;
    *(uint64_t*)0x7fff001fefc8 = v5736;

    // 0x1800f0494: cmp r8, rdi
    *(bytes<0>*)<sym> = v5948;

    // 0x1800f05a9: cmp rax, rdx
    *(bytes<0>*)<sym> = v5919;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t658;
    *(uint8_t*)0x7fff001fee4e = t659;
    *(uint8_t*)0x7fff001fee4d = t660;
    *(uint8_t*)0x7fff001fee4c = t661;
    *(uint8_t*)0x7fff001fee4b = t662;
    *(uint8_t*)0x7fff001fee4a = t663;
    *(uint8_t*)0x7fff001fee49 = t664;
    *(uint64_t*)0x7fff001fee48 = v5984;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v5919;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6050;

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
    *(uint64_t*)0x7fff001fee78 = v5948;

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
    *(uint64_t*)0x7fff001fee28 = v6064;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t665;
    *(uint8_t*)0x7fff001fee26 = t666;
    *(uint8_t*)0x7fff001fee25 = t667;
    *(uint8_t*)0x7fff001fee24 = t668;
    *(uint8_t*)0x7fff001fee23 = t669;
    *(uint8_t*)0x7fff001fee22 = t670;
    *(uint8_t*)0x7fff001fee21 = t671;
    *(uint64_t*)0x7fff001fee20 = v5981;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6175;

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
    *(uint8_t*)0x7fff001feebf = t672;
    *(uint8_t*)0x7fff001feebe = t673;
    *(uint8_t*)0x7fff001feebd = t674;
    *(uint8_t*)0x7fff001feebc = t675;
    *(uint8_t*)0x7fff001feebb = t676;
    *(uint8_t*)0x7fff001feeba = t677;
    *(uint8_t*)0x7fff001feeb9 = t678;
    *(uint64_t*)0x7fff001feeb8 = v5941;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v5921;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5720;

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
    *(uint8_t*)0x7fff001feee7 = t679;
    *(uint8_t*)0x7fff001feee6 = t680;
    *(uint8_t*)0x7fff001feee5 = t681;
    *(uint8_t*)0x7fff001feee4 = t682;
    *(uint8_t*)0x7fff001feee3 = t683;
    *(uint8_t*)0x7fff001feee2 = t684;
    *(uint8_t*)0x7fff001feee1 = t685;
    *(uint64_t*)0x7fff001feee0 = v5996;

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
    *(uint8_t*)0x7fff001feeff = t686;
    *(uint8_t*)0x7fff001feefe = t687;
    *(uint8_t*)0x7fff001feefd = t688;
    *(uint8_t*)0x7fff001feefc = t689;
    *(uint8_t*)0x7fff001feefb = t690;
    *(uint8_t*)0x7fff001feefa = t691;
    *(uint8_t*)0x7fff001feef9 = t692;
    *(uint64_t*)0x7fff001feef8 = v5993;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6191;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6339;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t693;
    *(uint8_t*)0x7fff001fef0e = t694;
    *(uint8_t*)0x7fff001fef0d = t695;
    *(uint8_t*)0x7fff001fef0c = t696;
    *(uint8_t*)0x7fff001fef0b = t697;
    *(uint8_t*)0x7fff001fef0a = t698;
    *(uint8_t*)0x7fff001fef09 = t699;
    *(uint64_t*)0x7fff001fef08 = v5935;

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
    *(uint8_t*)0x7fff001fef37 = t700;
    *(uint8_t*)0x7fff001fef36 = t701;
    *(uint8_t*)0x7fff001fef35 = t702;
    *(uint8_t*)0x7fff001fef34 = t703;
    *(uint8_t*)0x7fff001fef33 = t704;
    *(uint8_t*)0x7fff001fef32 = t705;
    *(uint8_t*)0x7fff001fef31 = t706;
    *(uint64_t*)0x7fff001fef30 = v6188;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v5990;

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
    *(uint8_t*)0x7fff001fef67 = t707;
    *(uint8_t*)0x7fff001fef66 = t708;
    *(uint8_t*)0x7fff001fef65 = t709;
    *(uint8_t*)0x7fff001fef64 = t710;
    *(uint8_t*)0x7fff001fef63 = t711;
    *(uint8_t*)0x7fff001fef62 = t712;
    *(uint8_t*)0x7fff001fef61 = t713;
    *(uint64_t*)0x7fff001fef60 = v5987;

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
    *(uint8_t*)0x7fff001fef7f = t714;
    *(uint8_t*)0x7fff001fef7e = t715;
    *(uint8_t*)0x7fff001fef7d = t716;
    *(uint8_t*)0x7fff001fef7c = t717;
    *(uint8_t*)0x7fff001fef7b = t718;
    *(uint8_t*)0x7fff001fef7a = t719;
    *(uint8_t*)0x7fff001fef79 = t720;
    *(uint64_t*)0x7fff001fef78 = v5748;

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
    *(uint64_t*)0x7fff001fefb0 = v6352;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t721;
    *(uint8_t*)0x7fff001fefbe = t722;
    *(uint8_t*)0x7fff001fefbd = t723;
    *(uint8_t*)0x7fff001fefbc = t724;
    *(uint8_t*)0x7fff001fefbb = t725;
    *(uint8_t*)0x7fff001fefba = t726;
    *(uint8_t*)0x7fff001fefb9 = t727;
    *(uint64_t*)0x7fff001fefb8 = v5758;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v5762;

    // 0x1803b8d54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6618;

    // 0x181006efb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6651;

    // 0x181006f0c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6672;

    // 0x1811899f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t721;
    *(uint8_t*)0x7fff001fee36 = t722;
    *(uint8_t*)0x7fff001fee35 = t723;
    *(uint8_t*)0x7fff001fee34 = t724;
    *(uint8_t*)0x7fff001fee33 = t725;
    *(uint8_t*)0x7fff001fee32 = t726;
    *(uint8_t*)0x7fff001fee31 = t727;
    *(uint64_t*)0x7fff001fee30 = v5758;

    // 0x181189a04: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v6733;

    // 0x181189a34: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9b72be40d0de05eb;

    // 0x181189a3b: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v6776;

    // 0x181189a4e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9b72be40d0de05ec;

    // 0x181189a68: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v6814;

    // 0x181189a72: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v6833;

    // 0x181189a8c: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v6862;

    // 0x181189aa3: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6806;

    // 0x181189aae: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6905;

    // 0x181189ad6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6810;

    // 0x181189adf: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t728;
    *(uint8_t*)0x7fff001fedde = t729;
    *(uint8_t*)0x7fff001feddd = t730;
    *(uint8_t*)0x7fff001feddc = t731;
    *(uint8_t*)0x7fff001feddb = t732;
    *(uint8_t*)0x7fff001fedda = t733;
    *(uint8_t*)0x7fff001fedd9 = t734;
    *(uint64_t*)0x7fff001fedd8 = v6971;

    // 0x181189ae8: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6984;

    // 0x181189af1: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v6997;

    // 0x181189afd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t735;
    *(uint8_t*)0x7fff001feda6 = t736;
    *(uint8_t*)0x7fff001feda5 = t737;
    *(uint8_t*)0x7fff001feda4 = t738;
    *(uint8_t*)0x7fff001feda3 = t739;
    *(uint8_t*)0x7fff001feda2 = t740;
    *(uint8_t*)0x7fff001feda1 = t741;
    *(uint64_t*)0x7fff001feda0 = v7010;

    // 0x181189b0c: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v7023;

    // 0x181189b1b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t742;
    *(uint8_t*)0x7fff001fed06 = t743;
    *(uint8_t*)0x7fff001fed05 = t744;
    *(uint8_t*)0x7fff001fed04 = t745;
    *(uint8_t*)0x7fff001fed03 = t746;
    *(uint8_t*)0x7fff001fed02 = t747;
    *(uint8_t*)0x7fff001fed01 = t748;
    *(uint64_t*)0x7fff001fed00 = v7036;

    // 0x181189b2a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t749;
    *(uint8_t*)0x7fff001fecfe = t750;
    *(uint8_t*)0x7fff001fecfd = t751;
    *(uint8_t*)0x7fff001fecfc = t752;
    *(uint8_t*)0x7fff001fecfb = t753;
    *(uint8_t*)0x7fff001fecfa = t754;
    *(uint8_t*)0x7fff001fecf9 = t755;
    *(uint64_t*)0x7fff001fecf8 = v7049;

    // 0x181189b39: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t756;
    *(uint8_t*)0x7fff001fecee = t757;
    *(uint8_t*)0x7fff001feced = t758;
    *(uint8_t*)0x7fff001fecec = t759;
    *(uint8_t*)0x7fff001feceb = t760;
    *(uint8_t*)0x7fff001fecea = t761;
    *(uint8_t*)0x7fff001fece9 = t762;
    *(uint64_t*)0x7fff001fece8 = v7062;

    // 0x181189b48: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t763;
    *(uint8_t*)0x7fff001fed16 = t764;
    *(uint8_t*)0x7fff001fed15 = t765;
    *(uint8_t*)0x7fff001fed14 = t766;
    *(uint8_t*)0x7fff001fed13 = t767;
    *(uint8_t*)0x7fff001fed12 = t768;
    *(uint8_t*)0x7fff001fed11 = t769;
    *(uint64_t*)0x7fff001fed10 = v7075;

    // 0x181189b57: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v7088;

    // 0x181189b66: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t770;
    *(uint8_t*)0x7fff001fedae = t771;
    *(uint8_t*)0x7fff001fedad = t772;
    *(uint8_t*)0x7fff001fedac = t773;
    *(uint8_t*)0x7fff001fedab = t774;
    *(uint8_t*)0x7fff001fedaa = t775;
    *(uint8_t*)0x7fff001feda9 = t776;
    *(uint64_t*)0x7fff001feda8 = v7101;

    // 0x181189b75: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v7114;

    // 0x181189bed: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v7254;

    // 0x181189c23: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v7227;

    // 0x181189c39: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v7352;

    // 0x181189c83: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189c8a: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v7456;

    // 0x181189c9b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7473;

    // 0x181189ca6: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v6746;

    // 0x181189cb0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t777;
    *(uint8_t*)0x7fff001fecf6 = t778;
    *(uint8_t*)0x7fff001fecf5 = t779;
    *(uint8_t*)0x7fff001fecf4 = t780;
    *(uint8_t*)0x7fff001fecf3 = t781;
    *(uint8_t*)0x7fff001fecf2 = t782;
    *(uint8_t*)0x7fff001fecf1 = t783;
    *(uint64_t*)0x7fff001fecf0 = v7508;

    // 0x181189d0c: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v6614;

    // 0x181189d2c: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d47: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v7127;

    // 0x181189d4f: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d5c: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d83: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7796;

    // 0x181189d8e: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v7600;

    // 0x181189d99: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7846;

    // 0x181189dc7: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189dcf: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189dea: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v7683;

    // 0x181189dfd: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e04: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e12: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e40: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e4a: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e66: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e75: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8191;

    // 0x181189e7b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8210;

    // 0x181189e82: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e97: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v8265;

    // 0x181189ea7: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ead: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ebc: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ffd: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8737;

    // 0x18118a158: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc24898a8362160f;

    // 0x18118a192: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v9189;

    // 0x18118a1a0: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v9218;

    // 0x18118a1de: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9287;

    // 0x18118a1f8: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v9187;

    // 0x18118a206: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v9348;

    // 0x18118a21a: cmp rsi, rcx
    *(bytes<0>*)<sym> = v9377;

    // 0x18118a223: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18118a319: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a358: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v9771;

    // 0x18118a41d: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v9715;

    // 0x18118a466: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x792936e9fe79467a;

    // 0x18118a4d3: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v10114;

    // 0x18118a4ea: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v10259;

    // 0x18118a5a4: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x18118a5ca: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfff80010;

    // 0x18118a5cf: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x18118a630: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v10674;

    // 0x18118a637: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v10692;

    // 0x18118a648: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v10714;

    // 0x18118a656: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t784;
    *(uint8_t*)0x7fff001fed66 = t785;
    *(uint8_t*)0x7fff001fed65 = t786;
    *(uint8_t*)0x7fff001fed64 = t787;
    *(uint8_t*)0x7fff001fed63 = t788;
    *(uint8_t*)0x7fff001fed62 = t789;
    *(uint8_t*)0x7fff001fed61 = t790;
    *(uint64_t*)0x7fff001fed60 = v10736;

    // 0x18118a684: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a68b: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a6b1: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a6fb: cmp dword ptr [rbp - 0x94], esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a706: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a727: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a73c: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a7c6: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11342;

    // 0x18118a80a: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a83e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t791;
    *(uint8_t*)0x7fff001feda6 = t792;
    *(uint8_t*)0x7fff001feda5 = t793;
    *(uint8_t*)0x7fff001feda4 = t794;
    *(uint8_t*)0x7fff001feda3 = t795;
    *(uint8_t*)0x7fff001feda2 = t796;
    *(uint8_t*)0x7fff001feda1 = t797;
    *(uint64_t*)0x7fff001feda0 = v11496;

    // 0x18118a857: cmp r15d, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a870: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a891: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v11613;

    // 0x18118a8c1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11678;

    // 0x18118a8d4: and eax, r13d
    *(bytes<0>*)<sym> = t798;

    // 0x18118a8d7: add eax, eax
    *(bytes<0>*)<sym> = t799;

    // 0x18118a8d9: lea r15d, [rcx + r13]
    *(bytes<0>*)<sym> = t800;

    // 0x18118a8e3: sub r15d, eax
    *(bytes<0>*)<sym> = t801;

    // 0x18118a8f7: and edx, eax
    *(bytes<0>*)<sym> = t802;

    // 0x18118a8fc: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v11769;

    // 0x18118a904: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v11788;

    // 0x18118a914: and ecx, r8d
    *(bytes<0>*)<sym> = t803;

    // 0x18118a917: and r15d, r8d
    *(bytes<0>*)<sym> = t804;

    // 0x18118a937: add r9d, esi
    *(bytes<0>*)<sym> = t805;

    // 0x18118a93d: cmp eax, ecx
    *(bytes<0>*)<sym> = t806;

    // 0x18118a945: cmp r15d, ecx
    *(bytes<0>*)<sym> = t807;

    // 0x18118a94b: add r9d, r8d
    *(bytes<0>*)<sym> = t808;

    // 0x18118a951: and r10d, r12d
    *(bytes<0>*)<sym> = t809;

    // 0x18118a954: sub r9d, edx
    *(bytes<0>*)<sym> = t810;

    // 0x18118a957: sub r9d, eax
    *(bytes<0>*)<sym> = t811;

    // 0x18118a95a: and r12d, r9d
    *(bytes<0>*)<sym> = t812;

    // 0x18118a96b: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v11841;

    // 0x18118a976: and edi, r9d
    *(bytes<0>*)<sym> = t813;

    // 0x18118a984: cmp r14d, r10d
    *(bytes<0>*)<sym> = t814;

    // 0x18118a98a: add esi, r8d
    *(bytes<0>*)<sym> = t815;

    // 0x18118a98d: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t816;

    // 0x18118a99d: cmp r12d, r10d
    *(bytes<0>*)<sym> = t817;

    // 0x18118a9ab: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v12068;

    // 0x18118a9b6: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t818;
    *(uint8_t*)0x7fff001fee4e = t819;
    *(uint8_t*)0x7fff001fee4d = t820;
    *(uint8_t*)0x7fff001fee4c = t821;
    *(uint8_t*)0x7fff001fee4b = t822;
    *(uint8_t*)0x7fff001fee4a = t823;
    *(uint8_t*)0x7fff001fee49 = t824;
    *(uint64_t*)0x7fff001fee48 = v12081;

    // 0x18118a9bb: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t825;
    *(uint8_t*)0x7fff001fee7e = t826;
    *(uint8_t*)0x7fff001fee7d = t827;
    *(uint8_t*)0x7fff001fee7c = t828;
    *(uint8_t*)0x7fff001fee7b = t829;
    *(uint8_t*)0x7fff001fee7a = t830;
    *(uint8_t*)0x7fff001fee79 = t831;
    *(uint64_t*)0x7fff001fee78 = v11316;

    // 0x18118a9c7: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t832;
    *(uint8_t*)0x7fff001feebe = t833;
    *(uint8_t*)0x7fff001feebd = t834;
    *(uint8_t*)0x7fff001feebc = t835;
    *(uint8_t*)0x7fff001feebb = t836;
    *(uint8_t*)0x7fff001feeba = t837;
    *(uint8_t*)0x7fff001feeb9 = t838;
    *(uint64_t*)0x7fff001feeb8 = v12105;

    // 0x18118a9cf: add edx, eax
    *(bytes<0>*)<sym> = t839;

    // 0x18118a9d1: neg edx
    *(bytes<0>*)<sym> = t840;

    // 0x18118a9d3: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t841;

    // 0x18118a9f9: movzx eax, r11b
    *(bytes<0>*)<sym> = t842;
    *(bytes<0>*)<sym> = t843;

    // 0x18118aa56: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t844;
    *(uint8_t*)0x7fff001fedae = t845;
    *(uint8_t*)0x7fff001fedad = t846;
    *(uint8_t*)0x7fff001fedac = t847;
    *(uint8_t*)0x7fff001fedab = t848;
    *(uint8_t*)0x7fff001fedaa = t849;
    *(uint8_t*)0x7fff001feda9 = t850;
    *(uint64_t*)0x7fff001feda8 = v12295;

    // 0x18118aadd: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t851;
    *(uint8_t*)0x7fff001feec6 = t852;
    *(uint8_t*)0x7fff001feec5 = t853;
    *(uint8_t*)0x7fff001feec4 = t854;
    *(uint8_t*)0x7fff001feec3 = t855;
    *(uint8_t*)0x7fff001feec2 = t856;
    *(uint8_t*)0x7fff001feec1 = t857;
    *(uint64_t*)0x7fff001feec0 = v12473;

    // 0x18118ab01: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t858;
    *(uint8_t*)0x7fff001feee6 = t859;
    *(uint8_t*)0x7fff001feee5 = t860;
    *(uint8_t*)0x7fff001feee4 = t861;
    *(uint8_t*)0x7fff001feee3 = t862;
    *(uint8_t*)0x7fff001feee2 = t863;
    *(uint8_t*)0x7fff001feee1 = t864;
    *(uint64_t*)0x7fff001feee0 = v12510;

    // 0x18118ab62: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t865;
    *(uint8_t*)0x7fff001feefe = t866;
    *(uint8_t*)0x7fff001feefd = t867;
    *(uint8_t*)0x7fff001feefc = t868;
    *(uint8_t*)0x7fff001feefb = t869;
    *(uint8_t*)0x7fff001feefa = t870;
    *(uint8_t*)0x7fff001feef9 = t871;
    *(uint64_t*)0x7fff001feef8 = v12598;

    // 0x18118abbf: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t872;
    *(uint8_t*)0x7fff001fef0e = t873;
    *(uint8_t*)0x7fff001fef0d = t874;
    *(uint8_t*)0x7fff001fef0c = t875;
    *(uint8_t*)0x7fff001fef0b = t876;
    *(uint8_t*)0x7fff001fef0a = t877;
    *(uint8_t*)0x7fff001fef09 = t878;
    *(uint64_t*)0x7fff001fef08 = v12804;

    // 0x18118ac6a: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t879;
    *(uint8_t*)0x7fff001fef36 = t880;
    *(uint8_t*)0x7fff001fef35 = t881;
    *(uint8_t*)0x7fff001fef34 = t882;
    *(uint8_t*)0x7fff001fef33 = t883;
    *(uint8_t*)0x7fff001fef32 = t884;
    *(uint8_t*)0x7fff001fef31 = t885;
    *(uint64_t*)0x7fff001fef30 = v12986;

    // 0x18118ac86: mov qword ptr [r12 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v13021;

    // 0x18118ac95: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t886;
    *(uint8_t*)0x7fff001fef66 = t887;
    *(uint8_t*)0x7fff001fef65 = t888;
    *(uint8_t*)0x7fff001fef64 = t889;
    *(uint8_t*)0x7fff001fef63 = t890;
    *(uint8_t*)0x7fff001fef62 = t891;
    *(uint8_t*)0x7fff001fef61 = t892;
    *(uint64_t*)0x7fff001fef60 = v13040;

    // 0x18118ad13: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v13197;

    // 0x18118ad57: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v13262;

    // 0x1811899f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t893;
    *(uint8_t*)0x7fff001fee36 = t894;
    *(uint8_t*)0x7fff001fee35 = t895;
    *(uint8_t*)0x7fff001fee34 = t896;
    *(uint8_t*)0x7fff001fee33 = t897;
    *(uint8_t*)0x7fff001fee32 = t898;
    *(uint8_t*)0x7fff001fee31 = t899;
    *(uint64_t*)0x7fff001fee30 = v13427;

    // 0x181189a04: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x91;
    *(uint8_t*)0x7fff001fed6e = 0x79;
    *(uint8_t*)0x7fff001fed6d = 0xc6;
    *(uint8_t*)0x7fff001fed6c = 0xb5;
    *(uint8_t*)0x7fff001fed6b = 0x20;
    *(uint8_t*)0x7fff001fed6a = 0x1c;
    *(uint8_t*)0x7fff001fed69 = 0x1c;
    *(uint64_t*)0x7fff001fed68 = v13454;

    // 0x181189a34: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xffbff50dca0f747d;

    // 0x181189a3b: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v13497;

    // 0x181189a4e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xffbff50dca0f747e;

    // 0x181189a68: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xff;
    *(uint8_t*)0x7fff001fecc6 = 0xff;
    *(uint8_t*)0x7fff001fecc5 = 0xff;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0xff;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xff;
    *(uint64_t*)0x7fff001fecc0 = v13535;

    // 0x181189a72: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0x80;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xe0;
    *(uint8_t*)0x7fff001fecd9 = 0xf;
    *(uint64_t*)0x7fff001fecd8 = v13554;

    // 0x181189a8c: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v13583;

    // 0x181189aa3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x23;
    *(uint8_t*)0x7fff001fedf6 = 0x25;
    *(uint8_t*)0x7fff001fedf5 = 0x87;
    *(uint8_t*)0x7fff001fedf4 = 0xf;
    *(uint8_t*)0x7fff001fedf3 = 0xbe;
    *(uint8_t*)0x7fff001fedf2 = 0x35;
    *(uint8_t*)0x7fff001fedf1 = 0xcc;
    *(uint64_t*)0x7fff001fedf0 = v13527;

    // 0x181189aae: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13626;

    // 0x181189ad6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v13531;

    // 0x181189adf: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t900;
    *(uint8_t*)0x7fff001fedde = t901;
    *(uint8_t*)0x7fff001feddd = t902;
    *(uint8_t*)0x7fff001feddc = t903;
    *(uint8_t*)0x7fff001feddb = t904;
    *(uint8_t*)0x7fff001fedda = t905;
    *(uint8_t*)0x7fff001fedd9 = t906;
    *(uint64_t*)0x7fff001fedd8 = v13692;

    // 0x181189ae8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t907;
    *(uint8_t*)0x7fff001fedd6 = t908;
    *(uint8_t*)0x7fff001fedd5 = t909;
    *(uint8_t*)0x7fff001fedd4 = t910;
    *(uint8_t*)0x7fff001fedd3 = t911;
    *(uint8_t*)0x7fff001fedd2 = t912;
    *(uint8_t*)0x7fff001fedd1 = t913;
    *(uint64_t*)0x7fff001fedd0 = v13705;

    // 0x181189af1: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v13718;

    // 0x181189afd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t914;
    *(uint8_t*)0x7fff001feda6 = t915;
    *(uint8_t*)0x7fff001feda5 = t916;
    *(uint8_t*)0x7fff001feda4 = t917;
    *(uint8_t*)0x7fff001feda3 = t918;
    *(uint8_t*)0x7fff001feda2 = t919;
    *(uint8_t*)0x7fff001feda1 = t920;
    *(uint64_t*)0x7fff001feda0 = v13731;

    // 0x181189b0c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t921;
    *(uint8_t*)0x7fff001fed0e = t922;
    *(uint8_t*)0x7fff001fed0d = t923;
    *(uint8_t*)0x7fff001fed0c = t924;
    *(uint8_t*)0x7fff001fed0b = t925;
    *(uint8_t*)0x7fff001fed0a = t926;
    *(uint8_t*)0x7fff001fed09 = t927;
    *(uint64_t*)0x7fff001fed08 = v13744;

    // 0x181189b1b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t928;
    *(uint8_t*)0x7fff001fed06 = t929;
    *(uint8_t*)0x7fff001fed05 = t930;
    *(uint8_t*)0x7fff001fed04 = t931;
    *(uint8_t*)0x7fff001fed03 = t932;
    *(uint8_t*)0x7fff001fed02 = t933;
    *(uint8_t*)0x7fff001fed01 = t934;
    *(uint64_t*)0x7fff001fed00 = v13757;

    // 0x181189b2a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t935;
    *(uint8_t*)0x7fff001fecfe = t936;
    *(uint8_t*)0x7fff001fecfd = t937;
    *(uint8_t*)0x7fff001fecfc = t938;
    *(uint8_t*)0x7fff001fecfb = t939;
    *(uint8_t*)0x7fff001fecfa = t940;
    *(uint8_t*)0x7fff001fecf9 = t941;
    *(uint64_t*)0x7fff001fecf8 = v13770;

    // 0x181189b39: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t942;
    *(uint8_t*)0x7fff001fecee = t943;
    *(uint8_t*)0x7fff001feced = t944;
    *(uint8_t*)0x7fff001fecec = t945;
    *(uint8_t*)0x7fff001feceb = t946;
    *(uint8_t*)0x7fff001fecea = t947;
    *(uint8_t*)0x7fff001fece9 = t948;
    *(uint64_t*)0x7fff001fece8 = v13783;

    // 0x181189b48: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t949;
    *(uint8_t*)0x7fff001fed16 = t950;
    *(uint8_t*)0x7fff001fed15 = t951;
    *(uint8_t*)0x7fff001fed14 = t952;
    *(uint8_t*)0x7fff001fed13 = t953;
    *(uint8_t*)0x7fff001fed12 = t954;
    *(uint8_t*)0x7fff001fed11 = t955;
    *(uint64_t*)0x7fff001fed10 = v13796;

    // 0x181189b57: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13809;

    // 0x181189b66: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t956;
    *(uint8_t*)0x7fff001fedae = t957;
    *(uint8_t*)0x7fff001fedad = t958;
    *(uint8_t*)0x7fff001fedac = t959;
    *(uint8_t*)0x7fff001fedab = t960;
    *(uint8_t*)0x7fff001fedaa = t961;
    *(uint8_t*)0x7fff001feda9 = t962;
    *(uint64_t*)0x7fff001feda8 = v13822;

    // 0x181189b75: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v13835;

    // 0x181189bed: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13975;

    // 0x181189c23: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v13948;

    // 0x181189c39: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14073;

    // 0x181189c83: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189c8a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v14177;

    // 0x181189c9b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14194;

    // 0x181189ca6: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v13467;

    // 0x181189cb0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t963;
    *(uint8_t*)0x7fff001fecf6 = t964;
    *(uint8_t*)0x7fff001fecf5 = t965;
    *(uint8_t*)0x7fff001fecf4 = t966;
    *(uint8_t*)0x7fff001fecf3 = t967;
    *(uint8_t*)0x7fff001fecf2 = t968;
    *(uint8_t*)0x7fff001fecf1 = t969;
    *(uint64_t*)0x7fff001fecf0 = v14229;

    // 0x181189d01: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x181189d0c: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v12066;

    // 0x181189d2c: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d47: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13848;

    // 0x181189d4f: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d5c: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d83: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v14517;

    // 0x181189d8e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14321;

    // 0x181189d99: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v14567;

    // 0x181189dae: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x181189dc7: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189dcf: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189dea: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v14404;

    // 0x181189dfd: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e04: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e12: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e40: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e4a: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e66: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e75: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v14912;

    // 0x181189e7b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v14931;

    // 0x181189e82: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e97: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v14986;

    // 0x181189ea7: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ead: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ebc: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ed6: mov dword ptr [rbp - 0x48], r13d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x181189ffd: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15458;

    // 0x18118a158: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5077d7c8d0cc9494;

    // 0x18118a192: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15910;

    // 0x18118a1a0: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0xb6;
    *(uint8_t*)0x7fff001fed26 = 0x3e;
    *(uint8_t*)0x7fff001fed25 = 0x5f;
    *(uint8_t*)0x7fff001fed24 = 0x50;
    *(uint8_t*)0x7fff001fed23 = 0x3f;
    *(uint8_t*)0x7fff001fed22 = 0x99;
    *(uint8_t*)0x7fff001fed21 = 0xf5;
    *(uint64_t*)0x7fff001fed20 = v15939;

    // 0x18118a1de: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16008;

    // 0x18118a1f8: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15908;

    // 0x18118a206: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v16069;

    // 0x18118a21a: cmp rsi, rcx
    *(bytes<0>*)<sym> = v16098;

    // 0x18118a223: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18118a319: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a358: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x90;
    *(uint8_t*)0x7fff001fed2e = 0x8e;
    *(uint8_t*)0x7fff001fed2d = 0x17;
    *(uint8_t*)0x7fff001fed2c = 0x3e;
    *(uint8_t*)0x7fff001fed2b = 0x7;
    *(uint8_t*)0x7fff001fed2a = 0xfe;
    *(uint8_t*)0x7fff001fed29 = 0x34;
    *(uint64_t*)0x7fff001fed28 = v16492;

    // 0x18118a41d: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v16436;

    // 0x18118a466: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x792936e9fe79467a;

    // 0x18118a4d3: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v16835;

    // 0x18118a4ea: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0xa4;
    *(uint8_t*)0x7fff001fee2e = 0x86;
    *(uint8_t*)0x7fff001fee2d = 0x1f;
    *(uint8_t*)0x7fff001fee2c = 0x28;
    *(uint8_t*)0x7fff001fee2b = 0xa0;
    *(uint8_t*)0x7fff001fee2a = 0xe3;
    *(uint8_t*)0x7fff001fee29 = 0xb2;
    *(uint64_t*)0x7fff001fee28 = v16980;

    // 0x18118a5a4: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x18118a5ca: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfff80010;

    // 0x18118a5cf: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x18118a630: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17395;

    // 0x18118a637: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17413;

    // 0x18118a648: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v17435;

    // 0x18118a656: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v17457;

    // 0x18118a684: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a68b: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a6b1: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a6fb: cmp dword ptr [rbp - 0x94], esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a706: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a727: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a73c: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a7c6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18063;

    // 0x18118a80a: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a83e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v18217;

    // 0x18118a857: cmp r15d, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a870: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a891: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v18334;

    // 0x18118a8c1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x3f;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0x2c;
    *(uint8_t*)0x7fff001feddc = 0x62;
    *(uint8_t*)0x7fff001feddb = 0xac;
    *(uint8_t*)0x7fff001fedda = 0xac;
    *(uint8_t*)0x7fff001fedd9 = 0x5c;
    *(uint64_t*)0x7fff001fedd8 = v18399;

    // 0x18118a8d4: and eax, r13d
    *(bytes<0>*)<sym> = t970;

    // 0x18118a8d7: add eax, eax
    *(bytes<0>*)<sym> = t971;

    // 0x18118a8d9: lea r15d, [rcx + r13]
    *(bytes<0>*)<sym> = t972;

    // 0x18118a8e3: sub r15d, eax
    *(bytes<0>*)<sym> = t973;

    // 0x18118a8f7: and edx, eax
    *(bytes<0>*)<sym> = t974;

    // 0x18118a8fc: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v18490;

    // 0x18118a904: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v18509;

    // 0x18118a914: and ecx, r8d
    *(bytes<0>*)<sym> = t975;

    // 0x18118a917: and r15d, r8d
    *(bytes<0>*)<sym> = t976;

    // 0x18118a937: add r9d, esi
    *(bytes<0>*)<sym> = t977;

    // 0x18118a93d: cmp eax, ecx
    *(bytes<0>*)<sym> = t978;

    // 0x18118a945: cmp r15d, ecx
    *(bytes<0>*)<sym> = t979;

    // 0x18118a94b: add r9d, r8d
    *(bytes<0>*)<sym> = t980;

    // 0x18118a951: and r10d, r12d
    *(bytes<0>*)<sym> = t981;

    // 0x18118a954: sub r9d, edx
    *(bytes<0>*)<sym> = t982;

    // 0x18118a957: sub r9d, eax
    *(bytes<0>*)<sym> = t983;

    // 0x18118a95a: and r12d, r9d
    *(bytes<0>*)<sym> = t984;

    // 0x18118a96b: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x1d;
    *(uint8_t*)0x7fff001fede6 = 0x77;
    *(uint8_t*)0x7fff001fede5 = 0x45;
    *(uint8_t*)0x7fff001fede4 = 0xb7;
    *(uint8_t*)0x7fff001fede3 = 0xc;
    *(uint8_t*)0x7fff001fede2 = 0xe1;
    *(uint8_t*)0x7fff001fede1 = 0x94;
    *(uint64_t*)0x7fff001fede0 = v18562;

    // 0x18118a976: and edi, r9d
    *(bytes<0>*)<sym> = t985;

    // 0x18118a984: cmp r14d, r10d
    *(bytes<0>*)<sym> = t986;

    // 0x18118a98a: add esi, r8d
    *(bytes<0>*)<sym> = t987;

    // 0x18118a98d: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t988;

    // 0x18118a99d: cmp r12d, r10d
    *(bytes<0>*)<sym> = t989;

    // 0x18118a9ab: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0x86;
    *(uint8_t*)0x7fff001fee45 = 0x1f;
    *(uint8_t*)0x7fff001fee44 = 0x28;
    *(uint8_t*)0x7fff001fee43 = 0xa0;
    *(uint8_t*)0x7fff001fee42 = 0xe3;
    *(uint8_t*)0x7fff001fee41 = 0xb2;
    *(uint64_t*)0x7fff001fee40 = v18789;

    // 0x18118a9b6: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v18802;

    // 0x18118a9bb: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t990;
    *(uint8_t*)0x7fff001fee7e = t991;
    *(uint8_t*)0x7fff001fee7d = t992;
    *(uint8_t*)0x7fff001fee7c = t993;
    *(uint8_t*)0x7fff001fee7b = t994;
    *(uint8_t*)0x7fff001fee7a = t995;
    *(uint8_t*)0x7fff001fee79 = t996;
    *(uint64_t*)0x7fff001fee78 = v18037;

    // 0x18118a9c7: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v18826;

    // 0x18118a9cf: add edx, eax
    *(bytes<0>*)<sym> = t997;

    // 0x18118a9d1: neg edx
    *(bytes<0>*)<sym> = t998;

    // 0x18118a9d3: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t999;

    // 0x18118a9f9: movzx eax, r11b
    *(bytes<0>*)<sym> = t1000;
    *(bytes<0>*)<sym> = t1001;

    // 0x18118aa56: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t1002;
    *(uint8_t*)0x7fff001fedae = t1003;
    *(uint8_t*)0x7fff001fedad = t1004;
    *(uint8_t*)0x7fff001fedac = t1005;
    *(uint8_t*)0x7fff001fedab = t1006;
    *(uint8_t*)0x7fff001fedaa = t1007;
    *(uint8_t*)0x7fff001feda9 = t1008;
    *(uint64_t*)0x7fff001feda8 = v19016;

    // 0x18118aadd: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t1009;
    *(uint8_t*)0x7fff001feec6 = t1010;
    *(uint8_t*)0x7fff001feec5 = t1011;
    *(uint8_t*)0x7fff001feec4 = t1012;
    *(uint8_t*)0x7fff001feec3 = t1013;
    *(uint8_t*)0x7fff001feec2 = t1014;
    *(uint8_t*)0x7fff001feec1 = t1015;
    *(uint64_t*)0x7fff001feec0 = v19194;

    // 0x18118ab01: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t1016;
    *(uint8_t*)0x7fff001feee6 = t1017;
    *(uint8_t*)0x7fff001feee5 = t1018;
    *(uint8_t*)0x7fff001feee4 = t1019;
    *(uint8_t*)0x7fff001feee3 = t1020;
    *(uint8_t*)0x7fff001feee2 = t1021;
    *(uint8_t*)0x7fff001feee1 = t1022;
    *(uint64_t*)0x7fff001feee0 = v19231;

    // 0x18118ab62: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t1023;
    *(uint8_t*)0x7fff001feefe = t1024;
    *(uint8_t*)0x7fff001feefd = t1025;
    *(uint8_t*)0x7fff001feefc = t1026;
    *(uint8_t*)0x7fff001feefb = t1027;
    *(uint8_t*)0x7fff001feefa = t1028;
    *(uint8_t*)0x7fff001feef9 = t1029;
    *(uint64_t*)0x7fff001feef8 = v19319;

    // 0x18118abbf: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v19525;

    // 0x18118ac6a: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1030;
    *(uint8_t*)0x7fff001fef36 = t1031;
    *(uint8_t*)0x7fff001fef35 = t1032;
    *(uint8_t*)0x7fff001fef34 = t1033;
    *(uint8_t*)0x7fff001fef33 = t1034;
    *(uint8_t*)0x7fff001fef32 = t1035;
    *(uint8_t*)0x7fff001fef31 = t1036;
    *(uint64_t*)0x7fff001fef30 = v19707;

    // 0x18118ac86: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v19742;

    // 0x18118ac95: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1037;
    *(uint8_t*)0x7fff001fef66 = t1038;
    *(uint8_t*)0x7fff001fef65 = t1039;
    *(uint8_t*)0x7fff001fef64 = t1040;
    *(uint8_t*)0x7fff001fef63 = t1041;
    *(uint8_t*)0x7fff001fef62 = t1042;
    *(uint8_t*)0x7fff001fef61 = t1043;
    *(uint64_t*)0x7fff001fef60 = v19761;

    // 0x18118ad13: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x1d;
    *(uint8_t*)0x7fff001fefb6 = 0x77;
    *(uint8_t*)0x7fff001fefb5 = 0x45;
    *(uint8_t*)0x7fff001fefb4 = 0xb7;
    *(uint8_t*)0x7fff001fefb3 = 0xc;
    *(uint8_t*)0x7fff001fefb2 = 0xe1;
    *(uint8_t*)0x7fff001fefb1 = 0x94;
    *(uint64_t*)0x7fff001fefb0 = v19918;

    // 0x18118ad57: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v19983;

    // 0x1803ec9c8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ec9cd;

    // 0x1803ec9d5: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ec9da;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t1044;
    *(uint8_t*)0x7fff001feff6 = t1045;
    *(uint8_t*)0x7fff001feff5 = t1046;
    *(uint8_t*)0x7fff001feff4 = t1047;
    *(uint8_t*)0x7fff001feff3 = t1048;
    *(uint8_t*)0x7fff001feff2 = t1049;
    *(uint8_t*)0x7fff001feff1 = t1050;
    *(uint64_t*)0x7fff001feff0 = v20188;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t1051;
    *(uint8_t*)0x7fff001fefee = t1052;
    *(uint8_t*)0x7fff001fefed = t1053;
    *(uint8_t*)0x7fff001fefec = t1054;
    *(uint8_t*)0x7fff001fefeb = t1055;
    *(uint8_t*)0x7fff001fefea = t1056;
    *(uint8_t*)0x7fff001fefe9 = t1057;
    *(uint64_t*)0x7fff001fefe8 = v20192;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t1058;
    *(uint8_t*)0x7fff001fefe6 = t1059;
    *(uint8_t*)0x7fff001fefe5 = t1060;
    *(uint8_t*)0x7fff001fefe4 = t1061;
    *(uint8_t*)0x7fff001fefe3 = t1062;
    *(uint8_t*)0x7fff001fefe2 = t1063;
    *(uint8_t*)0x7fff001fefe1 = t1064;
    *(uint64_t*)0x7fff001fefe0 = v20212;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v20202;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1065;
    *(uint8_t*)0x7fff001fefd6 = t1066;
    *(uint8_t*)0x7fff001fefd5 = t1067;
    *(uint8_t*)0x7fff001fefd4 = t1068;
    *(uint8_t*)0x7fff001fefd3 = t1069;
    *(uint8_t*)0x7fff001fefd2 = t1070;
    *(uint8_t*)0x7fff001fefd1 = t1071;
    *(uint64_t*)0x7fff001fefd0 = v20208;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x7f;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x1f;
    *(uint8_t*)0x7fff001fefc9 = 0xf0;
    *(uint64_t*)0x7fff001fefc8 = v20166;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1072;
    *(uint8_t*)0x7fff001fefc6 = t1073;
    *(uint8_t*)0x7fff001fefc5 = t1074;
    *(uint8_t*)0x7fff001fefc4 = t1075;
    *(uint8_t*)0x7fff001fefc3 = t1076;
    *(uint8_t*)0x7fff001fefc2 = t1077;
    *(uint8_t*)0x7fff001fefc1 = t1078;
    *(uint64_t*)0x7fff001fefc0 = v20200;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x49928cb77b978f6c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1079;
    *(uint8_t*)0x49928cb77b978f6c = t1079;

    // 0x49928cb77b978f6e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1080;
    *(uint8_t*)0x49928cb77b978f6c = t1080;

    // 0x49928cb77b978f70: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1081;
    *(uint8_t*)0x49928cb77b978f6c = t1081;

    // 0x49928cb77b978f72: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1082;
    *(uint8_t*)0x49928cb77b978f6c = t1082;

    // 0x49928cb77b978f74: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1083;
    *(uint8_t*)0x49928cb77b978f6c = t1083;

    // 0x49928cb77b978f76: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1084;
    *(uint8_t*)0x49928cb77b978f6c = t1084;

    // 0x49928cb77b978f78: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1085;
    *(uint8_t*)0x49928cb77b978f6c = t1085;

    // 0x49928cb77b978f7a: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1086;
    *(uint8_t*)0x49928cb77b978f6c = t1086;

    // 0x49928cb77b978f7c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1087;
    *(uint8_t*)0x49928cb77b978f6c = t1087;

    // 0x49928cb77b978f7e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1088;
    *(uint8_t*)0x49928cb77b978f6c = t1088;

    // 0x49928cb77b978f80: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1089;
    *(uint8_t*)0x49928cb77b978f6c = t1089;

    // 0x49928cb77b978f82: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1090;
    *(uint8_t*)0x49928cb77b978f6c = t1090;

    // 0x49928cb77b978f84: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1091;
    *(uint8_t*)0x49928cb77b978f6c = t1091;

    // 0x49928cb77b978f86: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1092;
    *(uint8_t*)0x49928cb77b978f6c = t1092;

    // 0x49928cb77b978f88: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1093;
    *(uint8_t*)0x49928cb77b978f6c = t1093;

    // 0x49928cb77b978f8a: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1094;
    *(uint8_t*)0x49928cb77b978f6c = t1094;

    // 0x49928cb77b978f8c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1095;
    *(uint8_t*)0x49928cb77b978f6c = t1095;

    // 0x49928cb77b978f8e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1096;
    *(uint8_t*)0x49928cb77b978f6c = t1096;

    // 0x49928cb77b978f90: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1097;
    *(uint8_t*)0x49928cb77b978f6c = t1097;

    // 0x49928cb77b978f92: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1098;
    *(uint8_t*)0x49928cb77b978f6c = t1098;

    // 0x49928cb77b978f94: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1099;
    *(uint8_t*)0x49928cb77b978f6c = t1099;

    // 0x49928cb77b978f96: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1100;
    *(uint8_t*)0x49928cb77b978f6c = t1100;

    // 0x49928cb77b978f98: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1101;
    *(uint8_t*)0x49928cb77b978f6c = t1101;

    // 0x49928cb77b978f9a: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1102;
    *(uint8_t*)0x49928cb77b978f6c = t1102;

    // 0x49928cb77b978f9c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1103;
    *(uint8_t*)0x49928cb77b978f6c = t1103;

    // 0x49928cb77b978f9e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1104;
    *(uint8_t*)0x49928cb77b978f6c = t1104;

    // 0x49928cb77b978fa0: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1105;
    *(uint8_t*)0x49928cb77b978f6c = t1105;

    // 0x49928cb77b978fa2: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1106;
    *(uint8_t*)0x49928cb77b978f6c = t1106;

    // 0x49928cb77b978fa4: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1107;
    *(uint8_t*)0x49928cb77b978f6c = t1107;

    // 0x49928cb77b978fa6: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1108;
    *(uint8_t*)0x49928cb77b978f6c = t1108;

    // 0x49928cb77b978fa8: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1109;
    *(uint8_t*)0x49928cb77b978f6c = t1109;

    // 0x49928cb77b978faa: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1110;
    *(uint8_t*)0x49928cb77b978f6c = t1110;

    // 0x49928cb77b978fac: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1111;
    *(uint8_t*)0x49928cb77b978f6c = t1111;

    // 0x49928cb77b978fae: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1112;
    *(uint8_t*)0x49928cb77b978f6c = t1112;

    // 0x49928cb77b978fb0: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1113;
    *(uint8_t*)0x49928cb77b978f6c = t1113;

    // 0x49928cb77b978fb2: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1114;
    *(uint8_t*)0x49928cb77b978f6c = t1114;

    // 0x49928cb77b978fb4: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1115;
    *(uint8_t*)0x49928cb77b978f6c = t1115;

    // 0x49928cb77b978fb6: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1116;
    *(uint8_t*)0x49928cb77b978f6c = t1116;

    // 0x49928cb77b978fb8: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1117;
    *(uint8_t*)0x49928cb77b978f6c = t1117;

    // 0x49928cb77b978fba: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1118;
    *(uint8_t*)0x49928cb77b978f6c = t1118;

    // 0x49928cb77b978fbc: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t1119;
    *(uint8_t*)0x49928cb77b978f6c = t1119;
```
