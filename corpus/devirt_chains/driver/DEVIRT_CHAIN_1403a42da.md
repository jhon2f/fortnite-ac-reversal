# Devirtualized pseudocode — chain driver_1403a42da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a42da` |
| seed | `0x2704b1a27a6376a` |
| insns_emulated | `2881` |
| expected_insns | `2820` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140436a18` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2528 |
| raw mem_writes | 2869 |
| stmts after lifting | 5397 |
| constant-only writes before fold | 3381 |
| constant-only writes after fold  | 3381 |
| byte-stores coalesced | 289 |
| stmts killed by DCE | 2257 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.34 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff1a0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2809 * v2794)
    t2 = concat(extract<63:8>(v2403), 0x0)
    t3 = (v2954 * v2794)
    t4 = (0xfffffffffffffea8 + (v2782 + v2956))
    t5 = (v2982 - v2835)
    t6 = (v2984 - v2792)
    t7 = (v3000 + v2992)
    t8 = (v3145 + v2811)
    t9 = (v3729 ^ v3727)
   t10 = (v3731 * v3727)
   t11 = (v3742 >> 0x3c)
   t12 = (v3751 >> 0x20)
   t13 = (v3753 >> (zext<64>(extract<7:0>(v3744)) & 0x3f))
   t14 = (v3760 ^ v3738)
   t15 = (v3776 ^ v3774)
   t16 = (v3780 * v3774)
   t17 = (v3791 >> 0x3c)
   t18 = (v3800 >> 0x20)
   t19 = (v3802 >> (zext<64>(extract<7:0>(v3793)) & 0x3f))
   t20 = (v3767 * v3727)
   t21 = (v3809 ^ v3787)
   t22 = (v3820 * v3774)
   t23 = (v3816 ^ v3827)
   t24 = (v3838 ^ v3831)
   t25 = concat(0x0, ((v3852 == 0) ? 0x1 : 0x0))
   t26 = (v3891 ^ v3878)
   t27 = (v3893 * v3878)
   t28 = (v3904 >> 0x3c)
   t29 = (v3913 >> 0x20)
   t30 = (v3915 >> (zext<64>(extract<7:0>(v3906)) & 0x3f))
   t31 = (v3922 ^ v3900)
   t32 = (v3929 * v3878)
   t33 = (v3936 ^ v3827)
   t34 = (v3958 ^ v3951)
   t35 = concat(0x0, ((v3972 == 0) ? 0x1 : 0x0))
   t36 = (v4000 ^ v3998)
   t37 = (v4002 * v3998)
   t38 = (v4013 >> 0x3c)
   t39 = (v4022 >> 0x20)
   t40 = (v4024 >> (zext<64>(extract<7:0>(v4015)) & 0x3f))
   t41 = (v4031 ^ v4009)
   t42 = (v4038 * v3998)
   t43 = (v4045 ^ v3827)
   t44 = concat(0x0, ((v4078 == 1) ? 0x1 : 0x0))
   t45 = concat(0x0, ((v4078 == 0) ? 0x1 : 0x0))
   t46 = (v4443 ^ v4441)
   t47 = (v4445 * v4441)
   t48 = (v4456 >> 0x3c)
   t49 = (v4465 >> 0x20)
   t50 = (v4467 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
   t51 = (v4483 ^ v4481)
   t52 = (v4485 * v4481)
   t53 = (v4496 >> 0x3c)
   t54 = (v4505 >> 0x20)
   t55 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
   t56 = (v4474 ^ v4452)
   t57 = (v4521 * v4441)
   t58 = (v4514 ^ v4492)
   t59 = (v4532 * v4481)
   t60 = (v4528 ^ v4539)
   t61 = (v4550 ^ v4543)
   t62 = (v4574 ^ v4559)
   t63 = (v4576 * v4559)
   t64 = (v4587 >> 0x3c)
   t65 = (v4596 >> 0x20)
   t66 = (v4598 >> (zext<64>(extract<7:0>(v4589)) & 0x3f))
   t67 = (v4605 ^ v4583)
   t68 = (v4612 * v4559)
   t69 = (v4619 ^ v4539)
   t70 = (v4643 ^ v4623)
   t71 = (v4645 | v4552)
   t72 = concat(extract<63:8>(v4552), ((v4666 == 1) ? 0x1 : 0x0))
   t73 = (v4672 ^ v4670)
   t74 = (v4674 * v4670)
   t75 = (v4685 >> 0x3c)
   t76 = (v4694 >> 0x20)
   t77 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
   t78 = (v4703 ^ v4681)
   t79 = (v4710 * v4670)
   t80 = concat(extract<63:8>(v4552), 0x0)
   t81 = (v4717 ^ v4630)
   t82 = concat(0x0, ((v4743 == 1) ? 0x1 : 0x0))
   t83 = (v4769 | v4093)
   t84 = (v4793 | v3865)
   t85 = (v4847 | v4840)
   t86 = (v4872 * v4854)
   t87 = (v4878 + v4874)
   t88 = (v5035 | v3847)
   t89 = concat(0x0, ((v5042 == 1) ? 0x1 : 0x0))
   t90 = (v5050 ^ v5046)
   t91 = (v5052 * v5046)
   t92 = (v5063 >> 0x3c)
   t93 = (v5072 >> 0x20)
   t94 = (v5074 >> (zext<64>(extract<7:0>(v5065)) & 0x3f))
   t95 = zext<?>(v5090)
   t96 = (v5081 ^ v5059)
   t97 = (v5109 * v5046)
   t98 = (v5122 ^ v5120)
   t99 = (v5124 * v5120)
  t100 = (v5135 >> 0x3c)
  t101 = (v5144 >> 0x20)
  t102 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
  t103 = (v5153 ^ v5131)
  t104 = (v5160 * v5120)
  t105 = zext<?>(v5171)
  t106 = zext<?>(v5174)
  t107 = (v5167 ^ v5116)
  t108 = (v5189 ^ v5182)
  t109 = (v5198 + v5191)
  t110 = (v5208 & v5210)
  t111 = (v5200 >> 0x12)
  t112 = (v5229 & v5210)
  t113 = (v5020 * v5091)
  t114 = (v5276 - v5270)
  t115 = (v5270 + v4978)
  t116 = zext<?>(v5337)
  t117 = zext<?>(v5349)
  t118 = zext<?>(v5360)
  t119 = zext<?>(v5363)
  t120 = zext<?>(v5371)
  t121 = zext<?>(v5382)
  t122 = zext<?>(v5402)
  t123 = zext<?>(v5427)
  t124 = zext<?>(v5435)
  t125 = zext<?>(v5443)
  t126 = zext<?>(v5478)
  t127 = concat(0x0, (((~(v5520) & ~(v5524)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5528)
  t129 = concat(0x0, (((~(v5547) & ~(v5551)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5582)
  t131 = zext<?>(v5590)
  t132 = zext<?>(v5599)
  t133 = zext<?>(v5609)
  t134 = zext<?>(v5618)
  t135 = zext<?>(v5631)
  t136 = zext<?>(v5641)
  t137 = concat(0x0, (((~(v5660) & ~(v5664)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v5675)
  t139 = zext<?>(v5684)
  t140 = zext<?>(v5695)
  t141 = zext<?>(v5703)
  t142 = zext<?>(v5711)
  t143 = zext<?>(v5768)
  t144 = concat(0x0, (((~(v5810) & ~(v5814)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v5832)
  t146 = concat(0x0, ((v5853 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5864)
  t148 = zext<?>(v5872)
  t149 = concat(0x0, (((~(v5889) & ~(v5893)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5897)
  t151 = zext<?>(v5907)
  t152 = zext<?>(v5910)
  t153 = concat(0x0, ((v5931 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v5935)
  t155 = zext<?>(v5961)
  t156 = zext<?>(v5969)
  t157 = zext<?>(v5979)
  t158 = zext<?>(v5982)
  t159 = zext<?>(v5990)
  t160 = zext<?>(v6006)
  t161 = zext<?>(v6019)
  t162 = zext<?>(v6036)
  t163 = concat(0x0, (((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, ((v6075 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v6079)
  t166 = zext<?>(v6082)
  t167 = zext<?>(v6090)
  t168 = zext<?>(v6108)
  t169 = zext<?>(v6116)
  t170 = zext<?>(v6125)
  t171 = zext<?>(v6140)
  t172 = zext<?>(v6148)
  t173 = zext<?>(v6174)
  t174 = concat(0xfff, (((~(v6198) & ~(v6202)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v6206)
  t176 = concat(extract<63:8>(v6207), (((v5853 == 1) ? 0x1 : 0x0) & v5829))
  t177 = zext<?>(v6216)
  t178 = concat(extract<63:8>(v6217), ((((~(v5810) & ~(v5814)) == 1) ? 0x1 : 0x0) | (((v5853 == 1) ? 0x1 : 0x0) & v5829)))
  t179 = concat(extract<63:8>(v6207), ((v6231 == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v6207), (((v6231 == 1) ? 0x1 : 0x0) & ((((~(v5810) & ~(v5814)) == 1) ? 0x1 : 0x0) | (((v5853 == 1) ? 0x1 : 0x0) & v5829))))
  t181 = concat(extract<63:8>(v6207), ((((v6231 == 1) ? 0x1 : 0x0) & ((((~(v5810) & ~(v5814)) == 1) ? 0x1 : 0x0) | (((v5853 == 1) ? 0x1 : 0x0) & v5829))) | (((~(v6198) & ~(v6202)) == 1) ? 0x1 : 0x0)))
  t182 = concat(0xfff, (((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, (((v5931 == 1) ? 0x1 : 0x0) & v5535))
  t184 = zext<?>(v6268)
  t185 = concat(extract<63:8>(v6269), ((((~(v5889) & ~(v5893)) == 1) ? 0x1 : 0x0) | (((v5931 == 1) ? 0x1 : 0x0) & v5535)))
  t186 = zext<?>(v6278)
  t187 = concat(extract<63:8>(v5991), ((v6292 == 1) ? 0x1 : 0x0))
  t188 = concat(extract<63:8>(v5991), (((v6292 == 1) ? 0x1 : 0x0) & ((((~(v5889) & ~(v5893)) == 1) ? 0x1 : 0x0) | (((v5931 == 1) ? 0x1 : 0x0) & v5535))))
  t189 = concat(0x0, extract<7:0>(v6174))
  t190 = concat(0x0, (extract<7:0>(v6174) + ((((v6231 == 1) ? 0x1 : 0x0) & ((((~(v5810) & ~(v5814)) == 1) ? 0x1 : 0x0) | (((v5853 == 1) ? 0x1 : 0x0) & v5829))) | (((~(v6198) & ~(v6202)) == 1) ? 0x1 : 0x0))))
  t191 = zext<?>(v6319)
  t192 = zext<?>(v6327)
  t193 = concat(extract<63:8>(v6320), (extract<7:0>(v6319) | extract<7:0>((v6311 + v6311))))
  t194 = concat(extract<63:8>(v6320), 0x0)
  t195 = concat(extract<63:8>(v5991), ((((v6292 == 1) ? 0x1 : 0x0) & ((((~(v5889) & ~(v5893)) == 1) ? 0x1 : 0x0) | (((v5931 == 1) ? 0x1 : 0x0) & v5535))) | (((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0)))
  t196 = concat(0xfff, (((~(v6362) & ~(v6366)) == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, (((v6075 == 1) ? 0x1 : 0x0) & v5672))
  t198 = concat(0x0, ((((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0) | (((v6075 == 1) ? 0x1 : 0x0) & v5672)))
  t199 = concat(0x0, ((v6389 == 1) ? 0x1 : 0x0))
  t200 = concat(0x0, (((v6389 == 1) ? 0x1 : 0x0) & ((((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0) | (((v6075 == 1) ? 0x1 : 0x0) & v5672))))
  t201 = concat(0x0, ((((v6389 == 1) ? 0x1 : 0x0) & ((((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0) | (((v6075 == 1) ? 0x1 : 0x0) & v5672))) | (((~(v6362) & ~(v6366)) == 1) ? 0x1 : 0x0)))
  t202 = zext<?>(v6425)
  t203 = concat(0x0, ((extract<7:0>(v6174) + ((((v6231 == 1) ? 0x1 : 0x0) & ((((~(v5810) & ~(v5814)) == 1) ? 0x1 : 0x0) | (((v5853 == 1) ? 0x1 : 0x0) & v5829))) | (((~(v6198) & ~(v6202)) == 1) ? 0x1 : 0x0))) + ((((v6292 == 1) ? 0x1 : 0x0) & ((((~(v5889) & ~(v5893)) == 1) ? 0x1 : 0x0) | (((v5931 == 1) ? 0x1 : 0x0) & v5535))) | (((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0))))
  t204 = concat(0x0, (((extract<7:0>(v6174) + ((((v6231 == 1) ? 0x1 : 0x0) & ((((~(v5810) & ~(v5814)) == 1) ? 0x1 : 0x0) | (((v5853 == 1) ? 0x1 : 0x0) & v5829))) | (((~(v6198) & ~(v6202)) == 1) ? 0x1 : 0x0))) + ((((v6292 == 1) ? 0x1 : 0x0) & ((((~(v5889) & ~(v5893)) == 1) ? 0x1 : 0x0) | (((v5931 == 1) ? 0x1 : 0x0) & v5535))) | (((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0))) - ((((v6389 == 1) ? 0x1 : 0x0) & ((((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0) | (((v6075 == 1) ? 0x1 : 0x0) & v5672))) | (((~(v6362) & ~(v6366)) == 1) ? 0x1 : 0x0))))
  t205 = zext<?>(v6450)
  t206 = zext<?>(v6453)
  t207 = zext<?>(v6461)
  t208 = (v6503 * v6538)
  t209 = (v6546 - v6540)
  t210 = (v6540 + v6556)
  t211 = (v6530 * v6538)
  t212 = (v6556 + v6566)
  t213 = (v6544 - v6566)
  t214 = concat(0x0, 0x0, 0x0, 0x0, v6474, v6475, v6476, v6477)
  t215 = (v7044 ^ v7042)
  t216 = (v7046 * v7042)
  t217 = (v7057 >> 0x3c)
  t218 = (v7066 >> 0x20)
  t219 = (v7068 >> (zext<64>(extract<7:0>(v7059)) & 0x3f))
  t220 = (v7075 ^ v7053)
  t221 = (v7082 * v7042)
  t222 = (v7089 ^ v3827)
  t223 = (v7140 + v7093)
  t224 = (v7280 ^ v7278)
  t225 = (v7282 * v7278)
  t226 = (v7293 >> 0x3c)
  t227 = (v7302 >> 0x20)
  t228 = (v7304 >> (zext<64>(extract<7:0>(v7295)) & 0x3f))
  t229 = (v7311 ^ v7289)
  t230 = (v7328 * v7278)
  t231 = (v7335 ^ v4539)
  t232 = (v7456 + v7472)
  t233 = (v7518 - v7525)
  t234 = (v7535 + v7527)
  t235 = (v7551 * v7525)
  t236 = zext<?>(v7616)
  t237 = zext<?>(v7619)
  t238 = zext<?>(v7627)
  t239 = (0x69353786 + v7614)
  t240 = (v7636 - v7628)
  t241 = (v7650 & v7648)
  t242 = (v7638 & v7648)
  t243 = (v7640 & v7648)
  t244 = (v7673 >> 0x24)
  t245 = (v7614 >> 0x23)
  t246 = zext<?>(v7689)
  t247 = concat(0x0, (((~(v7708) & ~(v7712)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v7716)
  t249 = zext<?>(v7745)
  t250 = zext<?>(v7767)
  t251 = zext<?>(v7776)
  t252 = (v7777 << 0x24)
  t253 = (v7785 | v7666)
  t254 = (v7799 - v7792)
  t255 = (v7801 * v7809)
  t256 = (v7811 + v7792)
  t257 = (v7843 - v7836)
  t258 = (v7853 + v7845)
  t259 = (v7855 * v7809)
  t260 = (v7869 + v7863)
  t261 = (v8042 - v8032)
  t262 = (v8044 + v2835)
  t263 = (v8357 + v8365)
  t264 = (v10056 ^ v10052)
  t265 = (v10058 * v10052)
  t266 = (v10069 >> 0x3c)
  t267 = (v10078 >> 0x20)
  t268 = (v10080 >> (zext<64>(extract<7:0>(v10071)) & 0x3f))
  t269 = (v10096 ^ v10094)
  t270 = (v10098 * v10094)
  t271 = (v10109 >> 0x3c)
  t272 = (v10118 >> 0x20)
  t273 = (v10120 >> (zext<64>(extract<7:0>(v10111)) & 0x3f))
  t274 = (v10087 ^ v10065)
  t275 = (v10134 * v10052)
  t276 = (v10127 ^ v10105)
  t277 = (v10145 * v10094)
  t278 = (v10152 ^ v10141)
  t279 = (v10163 ^ v10156)
  t280 = (v10174 ^ v10172)
  t281 = (v10176 * v10172)
  t282 = (v10187 >> 0x3c)
  t283 = (v10196 >> 0x20)
  t284 = (v10198 >> (zext<64>(extract<7:0>(v10189)) & 0x3f))
  t285 = (v10205 ^ v10183)
  t286 = (v10212 * v10172)
  t287 = (v10219 ^ v10141)
  t288 = (v10230 ^ v10223)
  t289 = (v10241 ^ v10239)
  t290 = (v10243 * v10239)
  t291 = (v10254 >> 0x3c)
  t292 = (v10263 >> 0x20)
  t293 = (v10265 >> (zext<64>(extract<7:0>(v10256)) & 0x3f))
  t294 = (v10232 | v10165)
  t295 = (v10272 ^ v10250)
  t296 = (v10286 * v10239)
  t297 = (v10293 ^ v10141)
  t298 = (v10304 ^ v10297)
  t299 = (v10306 | v10279)
  t300 = concat(0x0, ((v10395 == 1) ? 0x1 : 0x0))
  t301 = (v10054 ^ v10471)
  t302 = (v10473 * v10471)
  t303 = (v10484 >> 0x3c)
  t304 = (v10493 >> 0x20)
  t305 = (v10495 >> (zext<64>(extract<7:0>(v10486)) & 0x3f))
  t306 = (v10502 ^ v10480)
  t307 = (v10544 * v10471)
  t308 = (v10551 ^ v10141)
  t309 = (v10774 + v10602)
  t310 = (v11078 ^ v11074)
  t311 = (v11080 * v11074)
  t312 = (v11091 >> 0x3c)
  t313 = (v11100 >> 0x20)
  t314 = (v11102 >> (zext<64>(extract<7:0>(v11093)) & 0x3f))
  t315 = (v11109 ^ v11087)
  t316 = (v11126 * v11074)
  t317 = (v11139 ^ v11137)
  t318 = (v11141 * v11137)
  t319 = (v11152 >> 0x3c)
  t320 = (v11161 >> 0x20)
  t321 = (v11163 >> (zext<64>(extract<7:0>(v11154)) & 0x3f))
  t322 = (v11170 ^ v11148)
  t323 = (v11177 * v11137)
  t324 = (v11184 ^ v11133)
  t325 = (v11195 ^ v11188)
  t326 = (v11206 ^ v11204)
  t327 = (v11208 * v11204)
  t328 = (v11219 >> 0x3c)
  t329 = (v11228 >> 0x20)
  t330 = (v11230 >> (zext<64>(extract<7:0>(v11221)) & 0x3f))
  t331 = (v11237 ^ v11215)
  t332 = (v11244 * v11204)
  t333 = (v11251 ^ v11133)
  t334 = (v11076 ^ v11262)
  t335 = (v11264 * v11262)
  t336 = (v11275 >> 0x3c)
  t337 = (v11284 >> 0x20)
  t338 = (v11286 >> (zext<64>(extract<7:0>(v11277)) & 0x3f))
  t339 = (v11300 ^ v11255)
  t340 = (v11302 | v11197)
  t341 = (v11293 ^ v11271)
  t342 = (v11316 * v11262)
  t343 = (v11323 ^ v11133)
  t344 = (v11338 ^ v11327)
  t345 = concat(0x0, ((v11352 == 1) ? 0x1 : 0x0))
  t346 = (v11347 | v11309)
  t347 = concat(0x0, ((v11361 == 0) ? 0x1 : 0x0))
  t348 = (v11702 - v11689)
  t349 = (v11768 + v11689)
  t350 = (v11813 - v11806)
  t351 = (v11823 + v11815)
  t352 = concat(0x0, ((v11845 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v11849)
  t354 = (v11859 | v11850)
  t355 = (v11877 * v11825)
  t356 = (v11890 + v11884)
  t357 = (v12389 + v10595)
  t358 = (v12427 + v12419)
  t359 = (v12479 * v12481)
  t360 = (v12487 * v12481)
  t361 = (v12651 - v12653)
  t362 = (v12663 + v12653)
  t363 = (v12675 * v12667)
  t364 = (v12681 - v12649)
  t365 = (v12677 - v12649)
  t366 = zext<?>(v13170)
  t367 = zext<?>(v13381)
  t368 = zext<?>(v13442)
  t369 = zext<?>(v13773)
  t370 = zext<?>(v13864)
  t371 = (v16251 - v16204)
  t372 = (v16394 + v7877)
  t373 = (v16406 + v16398)
  t374 = (v16458 - v16447)
  t375 = (v16470 + v16462)
  t376 = (v16482 + v16447)
  t377 = (v16494 + v16486)
  t378 = (v17072 - v17074)
  t379 = (v16356 + v17092)
  t380 = (v17128 - v17116)
  t381 = (v17146 + v17116)
  t382 = extract<63:56>(v2048)
  t383 = extract<55:48>(v2048)
  t384 = extract<47:40>(v2048)
  t385 = extract<39:32>(v2048)
  t386 = extract<31:24>(v2048)
  t387 = extract<23:16>(v2048)
  t388 = extract<15:8>(v2048)
  t389 = extract<63:56>(v2050)
  t390 = extract<55:48>(v2050)
  t391 = extract<47:40>(v2050)
  t392 = extract<39:32>(v2050)
  t393 = extract<31:24>(v2050)
  t394 = extract<23:16>(v2050)
  t395 = extract<15:8>(v2050)
  t396 = extract<63:56>(v2054)
  t397 = extract<55:48>(v2054)
  t398 = extract<47:40>(v2054)
  t399 = extract<39:32>(v2054)
  t400 = extract<31:24>(v2054)
  t401 = extract<23:16>(v2054)
  t402 = extract<15:8>(v2054)
  t403 = extract<63:56>(v2058)
  t404 = extract<55:48>(v2058)
  t405 = extract<47:40>(v2058)
  t406 = extract<39:32>(v2058)
  t407 = extract<31:24>(v2058)
  t408 = extract<23:16>(v2058)
  t409 = extract<15:8>(v2058)
  t410 = extract<63:56>(v2056)
  t411 = extract<55:48>(v2056)
  t412 = extract<47:40>(v2056)
  t413 = extract<39:32>(v2056)
  t414 = extract<31:24>(v2056)
  t415 = extract<23:16>(v2056)
  t416 = extract<15:8>(v2056)
  t417 = extract<63:56>(v2051)
  t418 = extract<55:48>(v2051)
  t419 = extract<47:40>(v2051)
  t420 = extract<39:32>(v2051)
  t421 = extract<31:24>(v2051)
  t422 = extract<23:16>(v2051)
  t423 = extract<15:8>(v2051)
  t424 = extract<63:56>(v2053)
  t425 = extract<55:48>(v2053)
  t426 = extract<47:40>(v2053)
  t427 = extract<39:32>(v2053)
  t428 = extract<31:24>(v2053)
  t429 = extract<23:16>(v2053)
  t430 = extract<15:8>(v2053)
  t431 = extract<63:56>(v2055)
  t432 = extract<55:48>(v2055)
  t433 = extract<47:40>(v2055)
  t434 = extract<39:32>(v2055)
  t435 = extract<31:24>(v2055)
  t436 = extract<23:16>(v2055)
  t437 = extract<15:8>(v2055)
  t438 = extract<63:56>(v2057)
  t439 = extract<55:48>(v2057)
  t440 = extract<47:40>(v2057)
  t441 = extract<39:32>(v2057)
  t442 = extract<31:24>(v2057)
  t443 = extract<23:16>(v2057)
  t444 = extract<15:8>(v2057)
  t445 = extract<63:56>(v2403)
  t446 = extract<55:48>(v2403)
  t447 = extract<47:40>(v2403)
  t448 = extract<39:32>(v2403)
  t449 = extract<31:24>(v2403)
  t450 = extract<23:16>(v2403)
  t451 = extract<15:8>(v2403)
  t452 = extract<63:56>(v2059)
  t453 = extract<55:48>(v2059)
  t454 = extract<47:40>(v2059)
  t455 = extract<39:32>(v2059)
  t456 = extract<31:24>(v2059)
  t457 = extract<23:16>(v2059)
  t458 = extract<15:8>(v2059)
  t459 = extract<63:56>(v2049)
  t460 = extract<55:48>(v2049)
  t461 = extract<47:40>(v2049)
  t462 = extract<39:32>(v2049)
  t463 = extract<31:24>(v2049)
  t464 = extract<23:16>(v2049)
  t465 = extract<15:8>(v2049)
  t466 = extract<63:56>(v2794)
  t467 = extract<55:48>(v2794)
  t468 = extract<47:40>(v2794)
  t469 = extract<39:32>(v2794)
  t470 = extract<31:24>(v2794)
  t471 = extract<23:16>(v2794)
  t472 = extract<15:8>(v2794)
  t473 = extract<63:56>(v3109)
  t474 = extract<55:48>(v3109)
  t475 = extract<47:40>(v3109)
  t476 = extract<39:32>(v3109)
  t477 = extract<31:24>(v3109)
  t478 = extract<23:16>(v3109)
  t479 = extract<15:8>(v3109)
  t480 = extract<63:56>(v3153)
  t481 = extract<55:48>(v3153)
  t482 = extract<47:40>(v3153)
  t483 = extract<39:32>(v3153)
  t484 = extract<31:24>(v3153)
  t485 = extract<23:16>(v3153)
  t486 = extract<15:8>(v3153)
  t487 = extract<63:56>(v3847)
  t488 = extract<55:48>(v3847)
  t489 = extract<47:40>(v3847)
  t490 = extract<39:32>(v3847)
  t491 = extract<31:24>(v3847)
  t492 = extract<23:16>(v3847)
  t493 = extract<15:8>(v3847)
  t494 = extract<63:56>(v3778)
  t495 = extract<55:48>(v3778)
  t496 = extract<47:40>(v3778)
  t497 = extract<39:32>(v3778)
  t498 = extract<31:24>(v3778)
  t499 = extract<23:16>(v3778)
  t500 = extract<15:8>(v3778)
  t501 = extract<63:56>(v3827)
  t502 = extract<55:48>(v3827)
  t503 = extract<47:40>(v3827)
  t504 = extract<39:32>(v3827)
  t505 = extract<31:24>(v3827)
  t506 = extract<23:16>(v3827)
  t507 = extract<15:8>(v3827)
  t508 = extract<63:56>(v3967)
  t509 = extract<55:48>(v3967)
  t510 = extract<47:40>(v3967)
  t511 = extract<39:32>(v3967)
  t512 = extract<31:24>(v3967)
  t513 = extract<23:16>(v3967)
  t514 = extract<15:8>(v3967)
  t515 = (v4049 - v4056)
  t516 = extract<63:56>(v4439)
  t517 = extract<55:48>(v4439)
  t518 = extract<47:40>(v4439)
  t519 = extract<39:32>(v4439)
  t520 = extract<31:24>(v4439)
  t521 = extract<23:16>(v4439)
  t522 = extract<15:8>(v4439)
  t523 = extract<63:56>(v4539)
  t524 = extract<55:48>(v4539)
  t525 = extract<47:40>(v4539)
  t526 = extract<39:32>(v4539)
  t527 = extract<31:24>(v4539)
  t528 = extract<23:16>(v4539)
  t529 = extract<15:8>(v4539)
  t530 = (v4728 - v4735)
  t531 = extract<63:56>(v4854)
  t532 = extract<55:48>(v4854)
  t533 = extract<47:40>(v4854)
  t534 = extract<39:32>(v4854)
  t535 = extract<31:24>(v4854)
  t536 = extract<23:16>(v4854)
  t537 = extract<15:8>(v4854)
  t538 = extract<63:56>(v4916)
  t539 = extract<55:48>(v4916)
  t540 = extract<47:40>(v4916)
  t541 = extract<39:32>(v4916)
  t542 = extract<31:24>(v4916)
  t543 = extract<23:16>(v4916)
  t544 = extract<15:8>(v4916)
  t545 = extract<63:56>(v4929)
  t546 = extract<55:48>(v4929)
  t547 = extract<47:40>(v4929)
  t548 = extract<39:32>(v4929)
  t549 = extract<31:24>(v4929)
  t550 = extract<23:16>(v4929)
  t551 = extract<15:8>(v4929)
  t552 = extract<63:56>(v4955)
  t553 = extract<55:48>(v4955)
  t554 = extract<47:40>(v4955)
  t555 = extract<39:32>(v4955)
  t556 = extract<31:24>(v4955)
  t557 = extract<23:16>(v4955)
  t558 = extract<15:8>(v4955)
  t559 = (extract<31:0>(v5088) & extract<31:0>(v5044))
  t560 = extract<63:56>(v5091)
  t561 = extract<55:48>(v5091)
  t562 = extract<47:40>(v5091)
  t563 = extract<39:32>(v5091)
  t564 = extract<31:24>(v5090)
  t565 = extract<23:16>(v5090)
  t566 = extract<15:8>(v5090)
  t567 = extract<31:0>(v5167)
  t568 = (v5171 ^ extract<31:0>(v5116))
  t569 = extract<63:56>(v5303)
  t570 = extract<55:48>(v5303)
  t571 = extract<47:40>(v5303)
  t572 = extract<39:32>(v5303)
  t573 = extract<31:24>(v5303)
  t574 = extract<23:16>(v5303)
  t575 = extract<15:8>(v5303)
  t576 = extract<63:56>(v5322)
  t577 = extract<55:48>(v5322)
  t578 = extract<47:40>(v5322)
  t579 = extract<39:32>(v5322)
  t580 = extract<31:24>(v5322)
  t581 = extract<23:16>(v5322)
  t582 = extract<15:8>(v5322)
  t583 = (v5174 ^ 0xcc2cf002)
  t584 = (v5337 + 0xebeaed6c)
  t585 = extract<31:0>((v5350 + v5345))
  t586 = (v5349 & 0xf1)
  t587 = (v5363 + v5363)
  t588 = (v5360 - v5371)
  t589 = extract<31:24>(v5402)
  t590 = extract<23:16>(v5402)
  t591 = extract<15:8>(v5402)
  t592 = (v5349 & 0x3ff)
  t593 = (v5360 & 0x3ff)
  t594 = (v5382 & 0x3ff)
  t595 = (v5402 >> 0xa)
  t596 = (0xf1 - extract<15:0>(v5435))
  t597 = extract<31:0>(v5526)
  t598 = -(extract<15:0>(v5427))
  t599 = (v5427 >> 0x9)
  t600 = (v5478 + extract<31:0>(v5553))
  t601 = extract<31:0>((v5583 + (v5591 * 0x2)))
  t602 = (v5609 + v5528)
  t603 = (v5618 & 0x3ff)
  t604 = (v5590 & 0x3ff)
  t605 = (extract<15:0>(v5443) - extract<15:0>(v5435))
  t606 = extract<31:0>(v5666)
  t607 = (v5618 - v5675)
  t608 = (v5684 << 0xa)
  t609 = (v5695 | v5443)
  t610 = (v5684 & 0x3ff)
  t611 = extract<31:24>(v5711)
  t612 = extract<23:16>(v5711)
  t613 = extract<15:8>(v5711)
  t614 = extract<7:0>(v5711)
  t615 = (v5402 >> 0x14)
  t616 = -(extract<15:0>(v5641))
  t617 = (((~(v5810) & ~(v5814)) == 1) ? 0x1 : 0x0)
  t618 = extract<31:0>(v5816)
  t619 = (((~(v5547) & ~(v5551)) == 1) ? 0x1 : 0x0)
  t620 = extract<31:0>(v5553)
  t621 = (v5832 & 0x3ff)
  t622 = extract<31:0>(v5855)
  t623 = (extract<31:0>(v5855) & extract<31:0>(v5553))
  t624 = (v5864 | extract<31:0>(v5816))
  t625 = -(extract<15:0>(v5631))
  t626 = extract<31:0>(v5895)
  t627 = (v5590 + v5907)
  t628 = (v5910 & 0x3ff)
  t629 = (v5872 + v5768)
  t630 = (v5641 >> 0x9)
  t631 = extract<31:0>((v5962 + (v5944 * 0x2)))
  t632 = extract<31:0>(v5933)
  t633 = (v5979 & v5907)
  t634 = (v5982 | v5897)
  t635 = (v5935 + v5990)
  t636 = (v6006 & 0x3ff)
  t637 = extract<31:24>(v6019)
  t638 = extract<23:16>(v6019)
  t639 = extract<15:8>(v6019)
  t640 = extract<7:0>(v6019)
  t641 = (v5935 & 0x3ff)
  t642 = (extract<15:0>(v5711) - extract<15:0>(v5631))
  t643 = (v5675 & 0x3ff)
  t644 = extract<31:0>(v6077)
  t645 = (v6079 & extract<31:0>(v5666))
  t646 = (v6082 | extract<31:0>(v6061))
  t647 = (v5703 & 0xfffff)
  t648 = (v6006 - v6090)
  t649 = (0x3ff & v6116)
  t650 = extract<31:24>(v6125)
  t651 = extract<23:16>(v6125)
  t652 = extract<15:8>(v6125)
  t653 = extract<7:0>(v6125)
  t654 = (v6116 << 0x14)
  t655 = (v6108 | v6140)
  t656 = (v5402 >> 0x1e)
  t657 = -(extract<15:0>(v6036))
  t658 = -(extract<15:0>(v6019))
  t659 = (v6278 & 0x3ff)
  t660 = (v6036 >> 0x9)
  t661 = extract<31:0>((v6311 + v6311))
  t662 = (extract<15:0>(v6125) - extract<15:0>(v6019))
  t663 = (v6090 & 0x3ff)
  t664 = (v6148 & 0x3fffffff)
  t665 = (((extract<7:0>(v6174) + ((((v6231 == 1) ? 0x1 : 0x0) & ((((~(v5810) & ~(v5814)) == 1) ? 0x1 : 0x0) | (((v5853 == 1) ? 0x1 : 0x0) & v5829))) | (((~(v6198) & ~(v6202)) == 1) ? 0x1 : 0x0))) + ((((v6292 == 1) ? 0x1 : 0x0) & ((((~(v5889) & ~(v5893)) == 1) ? 0x1 : 0x0) | (((v5931 == 1) ? 0x1 : 0x0) & v5535))) | (((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0))) - ((((v6389 == 1) ? 0x1 : 0x0) & ((((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0) | (((v6075 == 1) ? 0x1 : 0x0) & v5672))) | (((~(v6362) & ~(v6366)) == 1) ? 0x1 : 0x0)))
  t666 = zext<?>(v6449)
  t667 = (v6450 << 0x1e)
  t668 = (v6425 | v6453)
  t669 = extract<31:24>(v6461)
  t670 = extract<23:16>(v6461)
  t671 = extract<15:8>(v6461)
  t672 = extract<31:0>(v7614)
  t673 = (v7616 & 0x69353786)
  t674 = (v7619 + v7619)
  t675 = (extract<31:0>(v7682) & 0x4c8a966)
  t676 = (v7666 - v7659)
  t677 = (extract<31:0>(v7714) | v7689)
  t678 = (v7659 - v7652)
  t679 = (extract<31:0>(v7675) + zext<?>(v7726))
  t680 = extract<63:56>(v7606)
  t681 = extract<55:48>(v7606)
  t682 = extract<47:40>(v7606)
  t683 = extract<39:32>(v7606)
  t684 = extract<31:24>(v7606)
  t685 = extract<23:16>(v7606)
  t686 = extract<15:8>(v7606)
  t687 = (v7745 - v7716)
  t688 = (v7767 + 0xa6454b3)
  t689 = extract<63:56>(v7815)
  t690 = extract<55:48>(v7815)
  t691 = extract<47:40>(v7815)
  t692 = extract<39:32>(v7815)
  t693 = extract<31:24>(v7815)
  t694 = extract<23:16>(v7815)
  t695 = extract<15:8>(v7815)
  t696 = extract<63:56>(v7877)
  t697 = extract<55:48>(v7877)
  t698 = extract<47:40>(v7877)
  t699 = extract<39:32>(v7877)
  t700 = extract<31:24>(v7877)
  t701 = extract<23:16>(v7877)
  t702 = extract<15:8>(v7877)
  t703 = extract<63:56>(v8098)
  t704 = extract<55:48>(v8098)
  t705 = extract<47:40>(v8098)
  t706 = extract<39:32>(v8098)
  t707 = extract<31:24>(v8098)
  t708 = extract<23:16>(v8098)
  t709 = extract<15:8>(v8098)
  t710 = extract<63:56>(v8580)
  t711 = extract<55:48>(v8580)
  t712 = extract<47:40>(v8580)
  t713 = extract<39:32>(v8580)
  t714 = extract<31:24>(v8580)
  t715 = extract<23:16>(v8580)
  t716 = extract<15:8>(v8580)
  t717 = extract<63:56>(v8620)
  t718 = extract<55:48>(v8620)
  t719 = extract<47:40>(v8620)
  t720 = extract<39:32>(v8620)
  t721 = extract<31:24>(v8620)
  t722 = extract<23:16>(v8620)
  t723 = extract<15:8>(v8620)
  t724 = extract<63:56>(v8633)
  t725 = extract<55:48>(v8633)
  t726 = extract<47:40>(v8633)
  t727 = extract<39:32>(v8633)
  t728 = extract<31:24>(v8633)
  t729 = extract<23:16>(v8633)
  t730 = extract<15:8>(v8633)
  t731 = extract<63:56>(v8659)
  t732 = extract<55:48>(v8659)
  t733 = extract<47:40>(v8659)
  t734 = extract<39:32>(v8659)
  t735 = extract<31:24>(v8659)
  t736 = extract<23:16>(v8659)
  t737 = extract<15:8>(v8659)
  t738 = extract<63:56>(v8773)
  t739 = extract<55:48>(v8773)
  t740 = extract<47:40>(v8773)
  t741 = extract<39:32>(v8773)
  t742 = extract<31:24>(v8773)
  t743 = extract<23:16>(v8773)
  t744 = extract<15:8>(v8773)
  t745 = extract<63:56>(v8812)
  t746 = extract<55:48>(v8812)
  t747 = extract<47:40>(v8812)
  t748 = extract<39:32>(v8812)
  t749 = extract<31:24>(v8812)
  t750 = extract<23:16>(v8812)
  t751 = extract<15:8>(v8812)
  t752 = extract<63:56>(v8825)
  t753 = extract<55:48>(v8825)
  t754 = extract<47:40>(v8825)
  t755 = extract<39:32>(v8825)
  t756 = extract<31:24>(v8825)
  t757 = extract<23:16>(v8825)
  t758 = extract<15:8>(v8825)
  t759 = extract<63:56>(v8838)
  t760 = extract<55:48>(v8838)
  t761 = extract<47:40>(v8838)
  t762 = extract<39:32>(v8838)
  t763 = extract<31:24>(v8838)
  t764 = extract<23:16>(v8838)
  t765 = extract<15:8>(v8838)
  t766 = extract<63:56>(v8851)
  t767 = extract<55:48>(v8851)
  t768 = extract<47:40>(v8851)
  t769 = extract<39:32>(v8851)
  t770 = extract<31:24>(v8851)
  t771 = extract<23:16>(v8851)
  t772 = extract<15:8>(v8851)
  t773 = extract<63:56>(v8864)
  t774 = extract<55:48>(v8864)
  t775 = extract<47:40>(v8864)
  t776 = extract<39:32>(v8864)
  t777 = extract<31:24>(v8864)
  t778 = extract<23:16>(v8864)
  t779 = extract<15:8>(v8864)
  t780 = extract<63:56>(v10595)
  t781 = extract<55:48>(v10595)
  t782 = extract<47:40>(v10595)
  t783 = extract<39:32>(v10595)
  t784 = extract<31:24>(v10595)
  t785 = extract<23:16>(v10595)
  t786 = extract<15:8>(v10595)
  t787 = extract<63:56>(v11772)
  t788 = extract<55:48>(v11772)
  t789 = extract<47:40>(v11772)
  t790 = extract<39:32>(v11772)
  t791 = extract<31:24>(v11772)
  t792 = extract<23:16>(v11772)
  t793 = extract<15:8>(v11772)
  t794 = (extract<31:0>(v11354) & extract<31:0>(v11847))
  t795 = extract<63:56>(v11898)
  t796 = extract<55:48>(v11898)
  t797 = extract<47:40>(v11898)
  t798 = extract<39:32>(v11898)
  t799 = extract<31:24>(v11898)
  t800 = extract<23:16>(v11898)
  t801 = extract<15:8>(v11898)
  t802 = extract<63:56>(v12745)
  t803 = extract<55:48>(v12745)
  t804 = extract<47:40>(v12745)
  t805 = extract<39:32>(v12745)
  t806 = extract<31:24>(v12745)
  t807 = extract<23:16>(v12745)
  t808 = extract<15:8>(v12745)
  t809 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v12754, v12755, v12756, v12757, v12758, v12759, v12760, v12761)
  t810 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t811 = concat(v7886, v7887, v7888, v7889, v7890, v7891, v7892, v7893, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t812 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v11907, v11908, v11909, v11910, v11911, v11912, v11913, v11914)
  t813 = concat(v11794, v11795, v11796, v11797, v11798, v11799, v11800, v11801, v11783, v11784, v11785, v11786, v11787, v11788, v11789, v11790)
  t814 = extract<63:56>(v13080)
  t815 = extract<55:48>(v13080)
  t816 = extract<47:40>(v13080)
  t817 = extract<39:32>(v13080)
  t818 = extract<31:24>(v13080)
  t819 = extract<23:16>(v13080)
  t820 = extract<15:8>(v13080)
  t821 = extract<63:56>(v16330)
  t822 = extract<55:48>(v16330)
  t823 = extract<47:40>(v16330)
  t824 = extract<39:32>(v16330)
  t825 = extract<31:24>(v16330)
  t826 = extract<23:16>(v16330)
  t827 = extract<15:8>(v16330)
  t828 = extract<63:56>(v16286)
  t829 = extract<55:48>(v16286)
  t830 = extract<47:40>(v16286)
  t831 = extract<39:32>(v16286)
  t832 = extract<31:24>(v16286)
  t833 = extract<23:16>(v16286)
  t834 = extract<15:8>(v16286)
  t835 = extract<63:56>(v16508)
  t836 = extract<55:48>(v16508)
  t837 = extract<47:40>(v16508)
  t838 = extract<39:32>(v16508)
  t839 = extract<31:24>(v16508)
  t840 = extract<23:16>(v16508)
  t841 = extract<15:8>(v16508)
  t842 = extract<63:56>(v17170)
  t843 = extract<55:48>(v17170)
  t844 = extract<47:40>(v17170)
  t845 = extract<39:32>(v17170)
  t846 = extract<31:24>(v17170)
  t847 = extract<23:16>(v17170)
  t848 = extract<15:8>(v17170)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140079795: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c634bf: mov rbp, rsp
    rbp = v2770;

    // 0x141c634c9: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141c634d1: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141c634d9: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141c634f2: imul r8, r9
    r8 = t1;

    // 0x141c6350a: mov rsi, rax
    rsi = v2828;

    // 0x141c63533: seta bl
    rbx = t2;

    // 0x141c63539: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x141c63572: mov r10, rcx
    r10 = v2939;

    // 0x141c63583: imul rax, r9
    rax = t3;

    // 0x141c63592: lea rax, [rbp + rax - 0x158]
    rax = t4;

    // 0x141c6359a: sub rax, rsi
    rax = t5;

    // 0x141c6359d: sub rax, rdi
    rax = t6;

    // 0x141c635aa: add rcx, rax
    rcx = t7;

    // 0x141c635ad: mov r9, rcx
    r9 = v3002;

    // 0x141c635c0: mov rdx, rax
    rdx = v3012;

    // 0x141c635e8: add rcx, rax
    rcx = v3071;

    // 0x141c635f7: imul r9, rax
    r9 = v3010;

    // 0x141c63616: add rax, r8
    rax = t8;

    // 0x141c63620: mov rdx, rcx
    rdx = v3079;

    // 0x141c63792: mov rsi, r8
    rsi = v2811;

    // 0x141c63795: xor rsi, rax
    rsi = t9;

    // 0x141c63798: imul rsi, rax
    rsi = t10;

    // 0x141c6379c: mov rcx, rsi
    rcx = v3738;

    // 0x141c6379f: shr rcx, 0x3c
    rcx = t11;

    // 0x141c637a3: mov rdx, rsi
    rdx = v3738;

    // 0x141c637a6: shr rdx, 0x20
    rdx = t12;

    // 0x141c637aa: shr rdx, cl
    rdx = t13;

    // 0x141c637ad: xor rdx, rsi
    rdx = t14;

    // 0x141c637ba: mov r9, r8
    r9 = v2811;

    // 0x141c637bd: mov rdi, r8
    rdi = v2811;

    // 0x141c637c0: xor r9, rsi
    r9 = t15;

    // 0x141c637c3: imul r9, rsi
    r9 = t16;

    // 0x141c637c7: mov rcx, r9
    rcx = v3787;

    // 0x141c637ca: shr rcx, 0x3c
    rcx = t17;

    // 0x141c637ce: mov r8, r9
    r8 = v3787;

    // 0x141c637d1: shr r8, 0x20
    r8 = t18;

    // 0x141c637d5: shr r8, cl
    r8 = t19;

    // 0x141c637d8: imul rdx, rax
    rdx = t20;

    // 0x141c637dc: xor r8, r9
    r8 = t21;

    // 0x141c637df: imul r8, rsi
    r8 = t22;

    // 0x141c637e3: xor rdx, r8
    rdx = t23;

    // 0x141c637f2: xor rax, rdx
    rax = t24;

    // 0x141c637f9: setne cl
    rcx = t25;

    // 0x141c6380e: mov rsi, rdi
    rsi = v3778;

    // 0x141c63811: xor rsi, rdx
    rsi = t26;

    // 0x141c63814: imul rsi, rdx
    rsi = t27;

    // 0x141c63818: mov rcx, rsi
    rcx = v3900;

    // 0x141c6381b: shr rcx, 0x3c
    rcx = t28;

    // 0x141c6381f: mov r11, rsi
    r11 = v3900;

    // 0x141c63822: shr r11, 0x20
    r11 = t29;

    // 0x141c63826: shr r11, cl
    r11 = t30;

    // 0x141c63829: xor r11, rsi
    r11 = t31;

    // 0x141c6382c: imul r11, rdx
    r11 = t32;

    // 0x141c63837: xor r11, r8
    r11 = t33;

    // 0x141c63846: xor rax, r11
    rax = t34;

    // 0x141c6384d: setne cl
    rcx = t35;

    // 0x141c63861: mov r11, rdi
    r11 = v3778;

    // 0x141c63864: xor r11, rdx
    r11 = t36;

    // 0x141c63867: imul r11, rdx
    r11 = t37;

    // 0x141c6386b: mov rcx, r11
    rcx = v4009;

    // 0x141c6386e: shr rcx, 0x3c
    rcx = t38;

    // 0x141c63872: mov rbx, r11
    rbx = v4009;

    // 0x141c63875: shr rbx, 0x20
    rbx = t39;

    // 0x141c63879: shr rbx, cl
    rbx = t40;

    // 0x141c6387c: xor rbx, r11
    rbx = t41;

    // 0x141c6387f: imul rbx, rdx
    rbx = t42;

    // 0x141c63883: xor rbx, r8
    rbx = t43;

    // 0x141c63897: sete al
    rax = t44;

    // 0x141c6389e: setne dl
    rdx = t45;

    // 0x141c638af: mov r8, qword ptr [rbp - 0x98]
    r8 = v2883;

    // 0x141c638b6: mov rbx, r8
    rbx = v4108;

    // 0x141c638b9: xor rbx, r11
    rbx = v4106;

    // 0x141c638c0: mov rcx, rbx
    rcx = v4119;

    // 0x141c638c7: mov r13, rbx
    r13 = v4119;

    // 0x141c638db: mov r15, r8
    r15 = v4108;

    // 0x141c638de: xor r15, r14
    r15 = v4148;

    // 0x141c638e5: mov rcx, r15
    rcx = v4159;

    // 0x141c638ec: mov r12, r15
    r12 = v4159;

    // 0x141c6391e: mov r14, r8
    r14 = v4108;

    // 0x141c63921: xor r14, rbx
    r14 = v4226;

    // 0x141c63928: mov rcx, r14
    rcx = v4237;

    // 0x141c6392f: mov r15, r14
    r15 = v4237;

    // 0x141c6395c: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2796;

    // 0x141c63977: mov r15, r8
    r15 = v4108;

    // 0x141c6397a: xor r15, r14
    r15 = v4326;

    // 0x141c63981: mov rcx, r15
    rcx = v4337;

    // 0x141c63988: mov r12, r15
    r12 = v4337;

    // 0x141c639d5: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2673;

    // 0x141c639dc: mov rdx, qword ptr [r10 + 0x88]
    rdx = v2058;

    // 0x141c639ed: mov r15, rdx
    r15 = v4439;

    // 0x141c639f0: xor r15, r14
    r15 = t46;

    // 0x141c639f3: imul r15, r14
    r15 = t47;

    // 0x141c639f7: mov rcx, r15
    rcx = v4452;

    // 0x141c639fa: shr rcx, 0x3c
    rcx = t48;

    // 0x141c639fe: mov r11, r15
    r11 = v4452;

    // 0x141c63a01: shr r11, 0x20
    r11 = t49;

    // 0x141c63a05: shr r11, cl
    r11 = t50;

    // 0x141c63a12: mov rax, rdx
    rax = v4439;

    // 0x141c63a15: xor rax, r12
    rax = t51;

    // 0x141c63a18: imul rax, r12
    rax = t52;

    // 0x141c63a1c: mov rcx, rax
    rcx = v4492;

    // 0x141c63a1f: shr rcx, 0x3c
    rcx = t53;

    // 0x141c63a23: mov r13, rax
    r13 = v4492;

    // 0x141c63a26: shr r13, 0x20
    r13 = t54;

    // 0x141c63a2a: shr r13, cl
    r13 = t55;

    // 0x141c63a2d: xor r11, r15
    r11 = t56;

    // 0x141c63a30: imul r11, r14
    r11 = t57;

    // 0x141c63a34: xor r13, rax
    r13 = t58;

    // 0x141c63a37: imul r13, r12
    r13 = t59;

    // 0x141c63a3b: xor r11, r13
    r11 = t60;

    // 0x141c63a48: xor r14, r11
    r14 = t61;

    // 0x141c63a55: mov rax, rdx
    rax = v4439;

    // 0x141c63a5f: mov r15, rdx
    r15 = v4439;

    // 0x141c63a62: xor r15, r11
    r15 = t62;

    // 0x141c63a65: imul r15, r11
    r15 = t63;

    // 0x141c63a69: mov rcx, r15
    rcx = v4583;

    // 0x141c63a6c: shr rcx, 0x3c
    rcx = t64;

    // 0x141c63a70: mov r12, r15
    r12 = v4583;

    // 0x141c63a73: shr r12, 0x20
    r12 = t65;

    // 0x141c63a77: shr r12, cl
    r12 = t66;

    // 0x141c63a7a: xor r12, r15
    r12 = t67;

    // 0x141c63a7d: imul r12, r11
    r12 = t68;

    // 0x141c63a81: xor r12, r13
    r12 = t69;

    // 0x141c63a84: mov rdx, r13
    rdx = v4539;

    // 0x141c63a98: xor rcx, r12
    rcx = t70;

    // 0x141c63aa1: or rcx, r14
    rcx = t71;

    // 0x141c63aa4: sete r14b
    r14 = t72;

    // 0x141c63ab2: mov r12, rax
    r12 = v4561;

    // 0x141c63ab5: xor r12, r15
    r12 = t73;

    // 0x141c63ab8: imul r12, r15
    r12 = t74;

    // 0x141c63abc: mov rcx, r12
    rcx = v4681;

    // 0x141c63abf: shr rcx, 0x3c
    rcx = t75;

    // 0x141c63ac3: mov r13, r12
    r13 = v4681;

    // 0x141c63ac6: shr r13, 0x20
    r13 = t76;

    // 0x141c63aca: shr r13, cl
    r13 = t77;

    // 0x141c63acd: xor r13, r12
    r13 = t78;

    // 0x141c63ad0: imul r13, r15
    r13 = t79;

    // 0x141c63ad4: and r14b, r8b
    r14 = t80;

    // 0x141c63ad7: xor r13, rdx
    r13 = t81;

    // 0x141c63aed: sete r8b
    r8 = t82;

    // 0x141c63afc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3985;

    // 0x141c63b03: or rcx, qword ptr [rbp - 0x50]
    rcx = t83;

    // 0x141c63b11: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2939;

    // 0x141c63b15: or rsi, rax
    rsi = v4791;

    // 0x141c63b18: or rsi, qword ptr [rbp - 0x58]
    rsi = t84;

    // 0x141c63b24: mov rax, r8
    rax = v4751;

    // 0x141c63b27: or rax, rdx
    rax = v4807;

    // 0x141c63b31: or rsi, rax
    rsi = v4800;

    // 0x141c63b34: or rcx, r9
    rcx = v4771;

    // 0x141c63b37: or rcx, rsi
    rcx = t85;

    // 0x141c63b4b: imul rax, rcx
    rax = t86;

    // 0x141c63b59: add rcx, rax
    rcx = t87;

    // 0x141c63b6b: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x141c63b72: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x141c63b7d: mov rcx, qword ptr [r10 + 0x30]
    rcx = v2050;

    // 0x141c63b88: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2390;

    // 0x141c63b93: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x141c63ba1: mov rax, qword ptr [rbp - 0x38]
    rax = v3109;

    // 0x141c63ba5: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3153;

    // 0x141c63bbc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x141c63be6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3967;

    // 0x141c63bea: or rcx, qword ptr [rbp - 0x80]
    rcx = t88;

    // 0x141c63bee: sete al
    rax = t89;

    // 0x141c63bfb: mov r8, qword ptr [rbp - 0x48]
    r8 = v3778;

    // 0x141c63bff: mov rdi, r8
    rdi = v5048;

    // 0x141c63c02: xor rdi, rdx
    rdi = t90;

    // 0x141c63c05: imul rdi, rdx
    rdi = t91;

    // 0x141c63c09: mov rcx, rdi
    rcx = v5059;

    // 0x141c63c0c: shr rcx, 0x3c
    rcx = t92;

    // 0x141c63c10: mov rsi, rdi
    rsi = v5059;

    // 0x141c63c13: shr rsi, 0x20
    rsi = t93;

    // 0x141c63c17: shr rsi, cl
    rsi = t94;

    // 0x141c63c1a: mov r9, qword ptr [rbp - 0x28]
    r9 = v4080;

    // 0x141c63c1e: and r9d, eax
    r9 = t95;

    // 0x141c63c25: xor rsi, rdi
    rsi = t96;

    // 0x141c63c28: imul rsi, rdx
    rsi = t97;

    // 0x141c63c36: mov rdx, r8
    rdx = v5048;

    // 0x141c63c39: xor rdx, rax
    rdx = t98;

    // 0x141c63c3c: imul rdx, rax
    rdx = t99;

    // 0x141c63c40: mov rcx, rdx
    rcx = v5131;

    // 0x141c63c43: shr rcx, 0x3c
    rcx = t100;

    // 0x141c63c47: mov rdi, rdx
    rdi = v5131;

    // 0x141c63c4a: shr rdi, 0x20
    rdi = t101;

    // 0x141c63c4e: shr rdi, cl
    rdi = t102;

    // 0x141c63c51: xor rdi, rdx
    rdi = t103;

    // 0x141c63c54: imul rdi, rax
    rdi = t104;

    // 0x141c63c58: mov edx, edi
    rdx = t105;

    // 0x141c63c5a: xor edx, esi
    rdx = t106;

    // 0x141c63c5c: xor rdi, rsi
    rdi = t107;

    // 0x141c63c69: xor rax, rdi
    rax = t108;

    // 0x141c63c76: add rcx, rax
    rcx = t109;

    // 0x141c63c79: mov rax, rcx
    rax = v5200;

    // 0x141c63c81: and rax, rsi
    rax = t110;

    // 0x141c63c89: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3051;

    // 0x141c63c91: shr rcx, 0x12
    rcx = t111;

    // 0x141c63c95: and rcx, rsi
    rcx = t112;

    // 0x141c63c9d: add rcx, rdi
    rcx = v5225;

    // 0x141c63ca4: add rcx, rax
    rcx = v5219;

    // 0x141c63ca7: imul r10, r9
    r10 = t113;

    // 0x141c63cbc: sub rax, r10
    rax = t114;

    // 0x141c63cbf: add r10, r11
    r10 = t115;

    // 0x141c63cc6: imul rax, qword ptr [rbp - 0x68]
    rax = v5295;

    // 0x141c63cd2: xor edx, 0xcc2cf002
    rdx = t116;

    // 0x141c63cdc: lea esi, [rcx + rdx]
    rsi = t116;

    // 0x141c63cdf: add esi, 0xebeaed6c
    rsi = t117;

    // 0x141c63ce5: mov edi, esi
    rdi = t117;

    // 0x141c63ce7: lea eax, [rsi + r13]
    rax = t118;

    // 0x141c63ceb: and esi, r13d
    rsi = t119;

    // 0x141c63cee: add esi, esi
    rsi = t120;

    // 0x141c63cf0: mov r14d, eax
    r14 = t118;

    // 0x141c63cf3: sub eax, esi
    rax = t121;

    // 0x141c63d01: add edx, 0xebeaed6c
    rdx = t122;

    // 0x141c63d10: and edi, r8d
    rdi = t123;

    // 0x141c63d13: and r14d, r8d
    r14 = t124;

    // 0x141c63d16: and eax, r8d
    rax = t125;

    // 0x141c63d29: mov r9d, edx
    r9 = t122;

    // 0x141c63d2c: shr r9d, 0xa
    r9 = t126;

    // 0x141c63d46: seta r8b
    r8 = t127;

    // 0x141c63d4a: mov r12d, r8d
    r12 = t128;

    // 0x141c63d58: seta r11b
    r11 = t129;

    // 0x141c63d5c: add edx, r9d
    rdx = t126;

    // 0x141c63d5f: add esi, edx
    rsi = t126;

    // 0x141c63d61: mov r8, r13
    r8 = v5345;

    // 0x141c63d6a: shr edi, 9
    rdi = t130;

    // 0x141c63d6d: add edx, r11d
    rdx = t131;

    // 0x141c63d70: lea r13d, [rdi + rdx*2]
    r13 = t132;

    // 0x141c63d77: add esi, r11d
    rsi = t133;

    // 0x141c63d7a: add esi, r12d
    rsi = t134;

    // 0x141c63d7d: mov r12d, esi
    r12 = t134;

    // 0x141c63d85: and r12d, edi
    r12 = t135;

    // 0x141c63d88: mov r10d, edx
    r10 = t131;

    // 0x141c63d8b: and r10d, edi
    r10 = t136;

    // 0x141c63d99: seta dil
    rdi = t137;

    // 0x141c63da0: add r13d, edi
    r13 = t138;

    // 0x141c63da3: sub esi, r13d
    rsi = t139;

    // 0x141c63da6: mov edi, esi
    rdi = t139;

    // 0x141c63da8: shl esi, 0xa
    rsi = t140;

    // 0x141c63dab: or esi, eax
    rsi = t141;

    // 0x141c63dad: and edi, ebx
    rdi = t142;

    // 0x141c63dbb: mov rdi, r8
    rdi = v5571;

    // 0x141c63dcd: mov ebx, dword ptr [rbp - 0x18]
    rbx = t122;

    // 0x141c63dd0: shr ebx, 0x14
    rbx = t143;

    // 0x141c63dd3: mov r8, rcx
    r8 = v5262;

    // 0x141c63def: seta r14b
    r14 = t144;

    // 0x141c63dfe: add r9d, r11d
    r9 = t145;

    // 0x141c63e0b: sete r15b
    r15 = t146;

    // 0x141c63e16: and r15d, r11d
    r15 = t147;

    // 0x141c63e19: or r15d, r14d
    r15 = t148;

    // 0x141c63e24: seta r9b
    r9 = t149;

    // 0x141c63e28: mov r14d, r9d
    r14 = t150;

    // 0x141c63e32: mov r11d, dword ptr [rbp - 0x38]
    r11 = t151;

    // 0x141c63e36: add edx, r11d
    rdx = t152;

    // 0x141c63e42: sete r9b
    r9 = t153;

    // 0x141c63e46: add r15d, ebx
    r15 = t154;

    // 0x141c63e49: add r8d, r15d
    r8 = t154;

    // 0x141c63e51: shr r10d, 9
    r10 = t155;

    // 0x141c63e55: lea edi, [r10 + r8*2]
    rdi = t156;

    // 0x141c63e5b: mov ebx, r9d
    rbx = t157;

    // 0x141c63e5e: and ebx, r11d
    rbx = t158;

    // 0x141c63e61: or ebx, r14d
    rbx = t159;

    // 0x141c63e64: add eax, r8d
    rax = t154;

    // 0x141c63e67: add eax, ebx
    rax = t160;

    // 0x141c63e69: mov edx, eax
    rdx = t160;

    // 0x141c63e71: and edx, r10d
    rdx = t161;

    // 0x141c63e7a: mov edx, r8d
    rdx = t154;

    // 0x141c63e7d: and edx, r10d
    rdx = t162;

    // 0x141c63e8e: seta r10b
    r10 = t163;

    // 0x141c63e9c: sete r12b
    r12 = t164;

    // 0x141c63ea0: mov r11d, r12d
    r11 = t165;

    // 0x141c63ea3: and r11d, dword ptr [rbp - 0x20]
    r11 = t166;

    // 0x141c63ea7: or r11d, r10d
    r11 = t167;

    // 0x141c63eaa: add r11d, edi
    r11 = t167;

    // 0x141c63eb2: and esi, edi
    rsi = t168;

    // 0x141c63eb4: sub eax, r11d
    rax = t169;

    // 0x141c63eb7: and r14d, eax
    r14 = t170;

    // 0x141c63ebe: shl eax, 0x14
    rax = t171;

    // 0x141c63ec1: or esi, eax
    rsi = t172;

    // 0x141c63ec3: mov rax, qword ptr [rbp - 0x40]
    rax = v5571;

    // 0x141c63ecd: mov eax, dword ptr [rbp - 0x18]
    rax = t122;

    // 0x141c63ed0: shr eax, 0x1e
    rax = t173;

    // 0x141c63ee1: seta dil
    rdi = t174;

    // 0x141c63ee5: mov r14d, dword ptr [rbp - 0xb0]
    r14 = t175;

    // 0x141c63eec: and r14b, byte ptr [rbp - 0xac]
    r14 = t176;

    // 0x141c63ef3: mov r13d, dword ptr [rbp - 0xc]
    r13 = t177;

    // 0x141c63ef7: or r13b, r14b
    r13 = t178;

    // 0x141c63f01: sete r14b
    r14 = t179;

    // 0x141c63f05: and r14b, r13b
    r14 = t180;

    // 0x141c63f08: or r14b, dil
    r14 = t181;

    // 0x141c63f0b: mov r13d, dword ptr [rbp - 0xa4]
    r13 = t161;

    // 0x141c63f17: seta dil
    rdi = t182;

    // 0x141c63f1b: and r9b, byte ptr [rbp - 0x38]
    r9 = t183;

    // 0x141c63f1f: mov r15d, dword ptr [rbp - 0xa8]
    r15 = t184;

    // 0x141c63f26: or r15b, r9b
    r15 = t185;

    // 0x141c63f29: add r8d, ebx
    r8 = t186;

    // 0x141c63f33: sete bl
    rbx = t187;

    // 0x141c63f36: and bl, r15b
    rbx = t188;

    // 0x141c63f39: add cl, al
    rcx = t189;

    // 0x141c63f3b: add cl, r14b
    rcx = t190;

    // 0x141c63f3e: shr edx, 9
    rdx = t191;

    // 0x141c63f41: lea r8d, [rcx + rcx]
    r8 = t192;

    // 0x141c63f45: or dl, r8b
    rdx = t193;

    // 0x141c63f48: mov r8, qword ptr [rbp - 0x40]
    r8 = v5571;

    // 0x141c63f50: and dl, r8b
    rdx = t194;

    // 0x141c63f53: or bl, dil
    rbx = t195;

    // 0x141c63f5b: seta dil
    rdi = t196;

    // 0x141c63f5f: and r12b, byte ptr [rbp - 0x20]
    r12 = t197;

    // 0x141c63f63: or r10b, r12b
    r10 = t198;

    // 0x141c63f6d: sete r8b
    r8 = t199;

    // 0x141c63f71: and r8b, r10b
    r8 = t200;

    // 0x141c63f74: or r8b, dil
    r8 = t201;

    // 0x141c63f77: add r8b, dl
    r8 = t201;

    // 0x141c63f7a: add cl, byte ptr [rbp - 8]
    rcx = t190;

    // 0x141c63f82: and esi, eax
    rsi = t202;

    // 0x141c63f84: add cl, bl
    rcx = t203;

    // 0x141c63f86: sub cl, r8b
    rcx = t204;

    // 0x141c63f89: movzx eax, cl
    rax = t205;

    // 0x141c63f8c: shl eax, 0x1e
    rax = t206;

    // 0x141c63f8f: or esi, eax
    rsi = t207;

    // 0x141c63f91: mov rax, qword ptr [rbp - 0x88]
    rax = v5322;

    // 0x141c63f98: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5303;

    // 0x141c63fa9: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2796;

    // 0x141c63fb3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4982;

    // 0x141c63fe4: mov rax, qword ptr [rbp - 0x28]
    rax = v5091;

    // 0x141c63fe8: imul r10, rax
    r10 = t208;

    // 0x141c63fec: mov r12, qword ptr [rbp - 0x90]
    r12 = v5276;

    // 0x141c63ff3: mov r14, r12
    r14 = v6544;

    // 0x141c63ff6: sub r14, r10
    r14 = t209;

    // 0x141c64000: add r10, r13
    r10 = t210;

    // 0x141c64003: imul rsi, rax
    rsi = t211;

    // 0x141c64007: add r13, rsi
    r13 = t212;

    // 0x141c6400a: sub r12, rsi
    r12 = t213;

    // 0x141c6400d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3096;

    // 0x141c64011: imul r14, rcx
    r14 = v6548;

    // 0x141c64015: imul r12, rcx
    r12 = v6578;

    // 0x141c64041: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2883;

    // 0x141c64048: mov r9, rbx
    r9 = v6625;

    // 0x141c6404b: xor r9, r8
    r9 = v6623;

    // 0x141c64052: mov rcx, r9
    rcx = v6636;

    // 0x141c64059: mov rdi, r9
    rdi = v6636;

    // 0x141c64070: mov r11, rbx
    r11 = v6625;

    // 0x141c64073: xor r11, rax
    r11 = v6672;

    // 0x141c6407a: mov rcx, r11
    rcx = v6683;

    // 0x141c64081: mov r9, r11
    r9 = v6683;

    // 0x141c640a3: mov r11, rbx
    r11 = v6625;

    // 0x141c640a6: mov rax, rbx
    rax = v6625;

    // 0x141c640a9: xor r11, rdx
    r11 = v6734;

    // 0x141c640b0: mov rcx, r11
    rcx = v6747;

    // 0x141c640b7: mov rbx, r11
    rbx = v6747;

    // 0x141c640ef: mov r11, rax
    r11 = v6738;

    // 0x141c640f2: xor r11, rdx
    r11 = v6813;

    // 0x141c640f9: mov rcx, r11
    rcx = v6824;

    // 0x141c64100: mov rbx, r11
    rbx = v6824;

    // 0x141c64126: mov rcx, qword ptr [r14 + r10]
    rcx = t214;

    // 0x141c6413b: mov rdx, rax
    rdx = v6738;

    // 0x141c6413e: mov r11, rax
    r11 = v6738;

    // 0x141c64141: xor rdx, r10
    rdx = v6909;

    // 0x141c64148: mov rcx, rdx
    rcx = v6922;

    // 0x141c6414f: mov r9, rdx
    r9 = v6922;

    // 0x141c64182: mov rdi, rax
    rdi = v7001;

    // 0x141c64188: mov r13, r15
    r13 = v6482;

    // 0x141c64193: mov r10, rcx
    r10 = v7013;

    // 0x141c6419a: mov r12, qword ptr [rbp - 0x28]
    r12 = v5091;

    // 0x141c641ab: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3778;

    // 0x141c641af: xor rsi, rdx
    rsi = t215;

    // 0x141c641b2: imul rsi, rdx
    rsi = t216;

    // 0x141c641b6: mov rcx, rsi
    rcx = v7053;

    // 0x141c641b9: shr rcx, 0x3c
    rcx = t217;

    // 0x141c641bd: mov rax, rsi
    rax = v7053;

    // 0x141c641c0: shr rax, 0x20
    rax = t218;

    // 0x141c641c4: shr rax, cl
    rax = t219;

    // 0x141c641c7: xor rax, rsi
    rax = t220;

    // 0x141c641ca: imul rax, rdx
    rax = t221;

    // 0x141c641ce: xor rax, qword ptr [rbp - 0x118]
    rax = t222;

    // 0x141c641df: mov rsi, r11
    rsi = v6913;

    // 0x141c641e2: xor rsi, rdx
    rsi = v7100;

    // 0x141c641e9: mov rcx, rsi
    rcx = v7111;

    // 0x141c641f0: mov r8, rsi
    r8 = v7111;

    // 0x141c64204: add r9, rax
    r9 = t223;

    // 0x141c64215: mov rax, r8
    rax = v7161;

    // 0x141c6421c: mov rbx, rdi
    rbx = v7005;

    // 0x141c64230: sub r8, rdi
    r8 = v7202;

    // 0x141c64233: mov r15, rdi
    r15 = v7005;

    // 0x141c6423a: sub rbx, r8
    rbx = v7183;

    // 0x141c6423d: add r9, rbx
    r9 = v7142;

    // 0x141c64244: sub rbx, r9
    rbx = v7218;

    // 0x141c64251: add r14, rbx
    r14 = v7246;

    // 0x141c64254: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4778;

    // 0x141c6425f: add rax, rbx
    rax = v7168;

    // 0x141c64262: sub rax, r14
    rax = v7262;

    // 0x141c6426f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4439;

    // 0x141c64276: xor rdi, rdx
    rdi = t224;

    // 0x141c64279: imul rdi, rdx
    rdi = t225;

    // 0x141c6427d: mov rcx, rdi
    rcx = v7289;

    // 0x141c64280: shr rcx, 0x3c
    rcx = t226;

    // 0x141c64284: mov r11, rdi
    r11 = v7289;

    // 0x141c64287: shr r11, 0x20
    r11 = t227;

    // 0x141c6428b: shr r11, cl
    r11 = t228;

    // 0x141c6429b: xor r11, rdi
    r11 = t229;

    // 0x141c6429e: imul r11, rdx
    r11 = t230;

    // 0x141c642a2: xor r11, qword ptr [rbp - 0xf8]
    r11 = t231;

    // 0x141c642a9: add r9, r8
    r9 = v7214;

    // 0x141c642ac: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4407;

    // 0x141c642bb: sub r11, r15
    r11 = v7339;

    // 0x141c642be: mov rax, r11
    rax = v7371;

    // 0x141c642c1: sub rax, r9
    rax = v7379;

    // 0x141c642c4: sub rax, r14
    rax = v7381;

    // 0x141c642cb: sub rax, rcx
    rax = v7389;

    // 0x141c642ce: sub rbx, rdx
    rbx = v7238;

    // 0x141c642d1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4903;

    // 0x141c642d5: add rcx, r15
    rcx = v7415;

    // 0x141c642dc: add r9, rcx
    r9 = v7417;

    // 0x141c642df: add r9, rdx
    r9 = v7436;

    // 0x141c642e7: sub rax, rbx
    rax = v7399;

    // 0x141c642ea: add r9, rbx
    r9 = v7444;

    // 0x141c642f7: add rax, rcx
    rax = t232;

    // 0x141c64314: add r9, rax
    r9 = v7498;

    // 0x141c64321: mov rbx, r13
    rbx = v7009;

    // 0x141c64327: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4916;

    // 0x141c6432e: sub rax, rdx
    rax = t233;

    // 0x141c6433b: add rcx, rax
    rcx = t234;

    // 0x141c64342: mov r14, r12
    r14 = v7035;

    // 0x141c6434f: imul r12, rdx
    r12 = t235;

    // 0x141c64353: sub r12, rcx
    r12 = v7553;

    // 0x141c6435a: add r12, rcx
    r12 = v7545;

    // 0x141c6435d: add rdx, r12
    rdx = v7525;

    // 0x141c64360: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4822;

    // 0x141c64367: or r15, rdi
    r15 = v7354;

    // 0x141c64371: add r12, rdx
    r12 = v7577;

    // 0x141c64374: mov rax, qword ptr [rbp - 0x20]
    rax = v6894;

    // 0x141c64378: mov edx, eax
    rdx = t236;

    // 0x141c6437a: and edx, 0x69353786
    rdx = t237;

    // 0x141c64380: add edx, edx
    rdx = t238;

    // 0x141c64382: lea rcx, [rax + 0x69353786]
    rcx = t239;

    // 0x141c64389: mov rsi, rcx
    rsi = v7636;

    // 0x141c6438c: sub rcx, rdx
    rcx = t240;

    // 0x141c64399: mov r13, rax
    r13 = v7614;

    // 0x141c6439c: and r13, rdx
    r13 = t241;

    // 0x141c6439f: and rsi, rdx
    rsi = t242;

    // 0x141c643a2: and rcx, rdx
    rcx = t243;

    // 0x141c643a5: mov rdx, rax
    rdx = v7614;

    // 0x141c643a8: shr rdx, 0x24
    rdx = t244;

    // 0x141c643ac: shr rax, 0x23
    rax = t245;

    // 0x141c643b0: and eax, 0x4c8a966
    rax = t246;

    // 0x141c643b5: mov rdi, rax
    rdi = v7690;

    // 0x141c643bd: seta al
    rax = t247;

    // 0x141c643c0: or eax, edi
    rax = t248;

    // 0x141c643c5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2673;

    // 0x141c643cf: adc edx, 0
    rdx = t249;

    // 0x141c643d6: mov r12, rsi
    r12 = v7732;

    // 0x141c643d9: sub edx, eax
    rdx = t250;

    // 0x141c643db: add edx, 0xa6454b3
    rdx = t251;

    // 0x141c643e1: shl rdx, 0x24
    rdx = t252;

    // 0x141c643e5: or rdx, rcx
    rdx = t253;

    // 0x141c643e8: mov rax, qword ptr [rbp - 0x108]
    rax = v4929;

    // 0x141c643ef: sub rax, rdx
    rax = t254;

    // 0x141c643f2: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4854;

    // 0x141c643f9: imul rax, rsi
    rax = t255;

    // 0x141c643fd: add rax, rdx
    rax = t256;

    // 0x141c64412: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4955;

    // 0x141c64419: sub rdx, rax
    rdx = t257;

    // 0x141c64426: add rcx, rdx
    rcx = t258;

    // 0x141c64429: imul rcx, rsi
    rcx = t259;

    // 0x141c6443a: add rdx, rcx
    rdx = t260;

    // 0x141c64457: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2883;

    // 0x141c6445e: sub rax, rsi
    rax = v7898;

    // 0x141c64461: mov r8, qword ptr [rbp - 0x18]
    r8 = v7013;

    // 0x141c64476: sub rcx, rsi
    rcx = v7920;

    // 0x141c64479: sub rcx, rax
    rcx = v7927;

    // 0x141c6448d: add rdx, rax
    rdx = v7914;

    // 0x141c64490: add rsi, rdx
    rsi = v7957;

    // 0x141c64493: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4778;

    // 0x141c6449a: or r15, r13
    r15 = v7973;

    // 0x141c644a4: add rdx, rsi
    rdx = v7965;

    // 0x141c644af: mov rax, qword ptr [rbp - 0x120]
    rax = v4888;

    // 0x141c644cc: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2794;

    // 0x141c644d3: add rax, rcx
    rax = v8032;

    // 0x141c644d6: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3126;

    // 0x141c644dd: sub rdx, rcx
    rdx = t261;

    // 0x141c644e0: add rdx, qword ptr [rbp - 0x138]
    rdx = t262;

    // 0x141c644f5: add rdx, rcx
    rdx = v8052;

    // 0x141c644fc: add rax, rdx
    rax = v8034;

    // 0x141c644ff: sub rcx, rdx
    rcx = v8062;

    // 0x141c64506: add rcx, rax
    rcx = v8078;

    // 0x141c6451b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4903;

    // 0x141c64530: sub rcx, rax
    rcx = v8133;

    // 0x141c64537: mov r15, r13
    r15 = v7973;

    // 0x141c6453a: add rcx, rax
    rcx = v8129;

    // 0x141c6454b: sub rdx, rcx
    rdx = v8119;

    // 0x141c64551: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4407;

    // 0x141c6455c: add rax, rcx
    rax = v8149;

    // 0x141c64569: add rcx, rax
    rcx = v8197;

    // 0x141c6456f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4822;

    // 0x141c6457a: add rcx, rax
    rcx = v8199;

    // 0x141c6458f: or rax, qword ptr [rbp - 0x148]
    rax = v2854;

    // 0x141c64596: or rax, rsi
    rax = v8253;

    // 0x141c645a3: imul rcx, rax
    rcx = v8267;

    // 0x141c645c6: imul rcx, rax
    rcx = v8294;

    // 0x141c645e9: sub rax, qword ptr [rbp - 0x68]
    rax = v8321;

    // 0x141c645f1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7183;

    // 0x141c645f5: sub rcx, rax
    rcx = v8335;

    // 0x141c645fd: sub r11, rax
    r11 = v7371;

    // 0x141c64600: sub r11, rcx
    r11 = v8349;

    // 0x141c6460d: add r11, rdx
    r11 = t263;

    // 0x141c64615: add rax, qword ptr [rbp - 0x30]
    rax = v7417;

    // 0x141c64619: add rax, rcx
    rax = v8379;

    // 0x141c64629: add rcx, r11
    rcx = v8397;

    // 0x141c64658: add rax, rdi
    rax = v8444;

    // 0x141c6465f: sub rdi, rax
    rdi = v8440;

    // 0x141c6466c: add rcx, rdi
    rcx = v8466;

    // 0x141c64673: sub rdi, rcx
    rdi = v8458;

    // 0x141c64680: add rdx, rdi
    rdx = v8488;

    // 0x141c64687: sub rdi, rdx
    rdi = v8480;

    // 0x141c6468e: add r10, qword ptr [rbp - 0x70]
    r10 = v4942;

    // 0x141c64692: add r10, rax
    r10 = v8514;

    // 0x141c64695: add r10, rcx
    r10 = v8522;

    // 0x141c64698: add r10, rdx
    r10 = v8530;

    // 0x141c6469b: add r10, rdi
    r10 = v8538;

    // 0x141c646b5: pop rbp
    rbp = v2057;

    // 0x142385d15: mov rbp, rsp
    rbp = v8585;

    // 0x142385d1f: mov rax, qword ptr [r12]
    rax = v7506;

    // 0x142385d27: mov rax, qword ptr [r12 + 8]
    rax = v7606;

    // 0x142385d30: mov rax, qword ptr [r12 + 0x30]
    rax = v7815;

    // 0x142385d48: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142385d51: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v8405;

    // 0x142385d7a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142385d8c: mov rdx, r11
    rdx = v8706;

    // 0x142385da6: add rax, rsi
    rax = v8738;

    // 0x142385dc3: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142385dd2: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142385de1: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7994;

    // 0x142385df0: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x142385dff: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142385e0e: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142385e1d: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142385e2c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8098;

    // 0x142385e3b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8221;

    // 0x142385e4a: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v8275;

    // 0x142385e7f: mov rdx, r11
    rdx = v8706;

    // 0x142385e99: add rax, rsi
    rax = v8958;

    // 0x142385ebe: mov rdx, r11
    rdx = v8706;

    // 0x142385ed8: add rax, rsi
    rax = v9022;

    // 0x142385efd: mov rdx, r11
    rdx = v8706;

    // 0x142385f17: add rax, rsi
    rax = v9086;

    // 0x142385f36: mov rsi, rdi
    rsi = v8672;

    // 0x142385f3c: mov rax, r11
    rax = v8706;

    // 0x142385f56: add r9, rdx
    r9 = v9152;

    // 0x142385f6a: mov rax, r11
    rax = v8706;

    // 0x142385f84: add rdi, rdx
    rdi = v9212;

    // 0x142385f98: mov rax, r11
    rax = v8706;

    // 0x142385fb2: add rdi, rdx
    rdi = v9272;

    // 0x142385fc6: mov rax, r11
    rax = v8706;

    // 0x142385fe0: add r13, rdx
    r13 = v9332;

    // 0x142385ff0: mov rdx, r11
    rdx = v8706;

    // 0x142386003: mov rdx, rax
    rdx = v9369;

    // 0x142386047: sub rdi, rdx
    rdi = v9438;

    // 0x14238608a: sub rax, rdx
    rax = v9369;

    // 0x142386090: add rbx, rdx
    rbx = v9525;

    // 0x142386093: sub rax, r14
    rax = v9517;

    // 0x142386096: add rbx, r14
    rbx = v9533;

    // 0x1423860a1: add rbx, rax
    rbx = v9549;

    // 0x1423860cc: imul rax, rdx
    rax = v9610;

    // 0x142386101: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9104;

    // 0x142386105: mov rdx, rdi
    rdx = v9687;

    // 0x142386108: xor rdx, r11
    rdx = v9685;

    // 0x14238610f: mov rcx, rdx
    rcx = v9698;

    // 0x142386116: mov rsi, rdx
    rsi = v9698;

    // 0x14238612d: mov rdx, rdi
    rdx = v9687;

    // 0x142386130: xor rdx, r9
    rdx = v9734;

    // 0x142386137: mov rcx, rdx
    rcx = v9745;

    // 0x14238613e: mov r8, rdx
    r8 = v9745;

    // 0x142386160: mov rax, rdi
    rax = v9687;

    // 0x142386163: mov r9, rdi
    r9 = v9687;

    // 0x142386166: xor rax, rdx
    rax = v9796;

    // 0x14238616d: mov rcx, rax
    rcx = v9809;

    // 0x142386174: mov rdi, rax
    rdi = v9809;

    // 0x1423861ac: mov rsi, r9
    rsi = v9800;

    // 0x1423861af: xor rsi, rax
    rsi = v9875;

    // 0x1423861b6: mov rcx, rsi
    rcx = v9886;

    // 0x1423861bd: mov rdi, rsi
    rdi = v9886;

    // 0x1423861f0: mov rsi, r9
    rsi = v9800;

    // 0x1423861f3: xor rsi, rdx
    rsi = v9958;

    // 0x1423861fa: mov rcx, rsi
    rcx = v9969;

    // 0x142386201: mov rdi, rsi
    rdi = v9969;

    // 0x142386208: shr rdi, cl
    rdi = v9984;

    // 0x14238623e: mov r10, qword ptr [rbp - 0x30]
    r10 = v8620;

    // 0x142386242: mov r11, r10
    r11 = v10054;

    // 0x142386245: xor r11, rdx
    r11 = t264;

    // 0x142386248: imul r11, rdx
    r11 = t265;

    // 0x14238624c: mov rcx, r11
    rcx = v10065;

    // 0x14238624f: shr rcx, 0x3c
    rcx = t266;

    // 0x142386253: mov rax, r11
    rax = v10065;

    // 0x142386256: shr rax, 0x20
    rax = t267;

    // 0x14238625a: shr rax, cl
    rax = t268;

    // 0x142386267: mov rdi, r10
    rdi = v10054;

    // 0x14238626a: xor rdi, rsi
    rdi = t269;

    // 0x14238626d: imul rdi, rsi
    rdi = t270;

    // 0x142386271: mov rcx, rdi
    rcx = v10105;

    // 0x142386274: shr rcx, 0x3c
    rcx = t271;

    // 0x142386278: mov r8, rdi
    r8 = v10105;

    // 0x14238627b: shr r8, 0x20
    r8 = t272;

    // 0x14238627f: shr r8, cl
    r8 = t273;

    // 0x142386282: xor rax, r11
    rax = t274;

    // 0x142386285: imul rax, rdx
    rax = t275;

    // 0x142386289: xor r8, rdi
    r8 = t276;

    // 0x14238628c: imul r8, rsi
    r8 = t277;

    // 0x142386290: xor r8, rax
    r8 = t278;

    // 0x14238629d: xor r11, r8
    r11 = t279;

    // 0x1423862aa: mov rsi, r10
    rsi = v10054;

    // 0x1423862ad: xor rsi, rdx
    rsi = t280;

    // 0x1423862b0: imul rsi, rdx
    rsi = t281;

    // 0x1423862b4: mov rcx, rsi
    rcx = v10183;

    // 0x1423862b7: shr rcx, 0x3c
    rcx = t282;

    // 0x1423862bb: mov rdi, rsi
    rdi = v10183;

    // 0x1423862be: shr rdi, 0x20
    rdi = t283;

    // 0x1423862c2: shr rdi, cl
    rdi = t284;

    // 0x1423862c5: xor rdi, rsi
    rdi = t285;

    // 0x1423862c8: imul rdi, rdx
    rdi = t286;

    // 0x1423862cc: xor rdi, rax
    rdi = t287;

    // 0x1423862d9: xor rdx, rdi
    rdx = t288;

    // 0x1423862e6: mov rdi, r10
    rdi = v10054;

    // 0x1423862e9: xor rdi, rsi
    rdi = t289;

    // 0x1423862ec: imul rdi, rsi
    rdi = t290;

    // 0x1423862f0: mov rcx, rdi
    rcx = v10250;

    // 0x1423862f3: shr rcx, 0x3c
    rcx = t291;

    // 0x1423862f7: mov r8, rdi
    r8 = v10250;

    // 0x1423862fa: shr r8, 0x20
    r8 = t292;

    // 0x1423862fe: shr r8, cl
    r8 = t293;

    // 0x142386301: or rdx, r11
    rdx = t294;

    // 0x142386304: xor r8, rdi
    r8 = t295;

    // 0x142386307: imul r8, rsi
    r8 = t296;

    // 0x14238630b: xor r8, rax
    r8 = t297;

    // 0x142386318: xor rcx, r8
    rcx = t298;

    // 0x14238631b: mov r11, qword ptr [rbp - 0x78]
    r11 = v9119;

    // 0x14238632c: mov r9, qword ptr [rbp - 0x20]
    r9 = v10037;

    // 0x142386330: mov rsi, r9
    rsi = v10335;

    // 0x142386344: sub rsi, r9
    rsi = v10358;

    // 0x142386351: or rcx, rdx
    rcx = t299;

    // 0x14238635e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9160;

    // 0x142386377: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9220;

    // 0x142386390: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9280;

    // 0x1423863c2: sete sil
    rsi = t300;

    // 0x1423863c6: mov rdi, rsi
    rdi = v10467;

    // 0x1423863d3: xor r10, rdx
    r10 = t301;

    // 0x1423863d6: imul r10, rdx
    r10 = t302;

    // 0x1423863da: mov rcx, r10
    rcx = v10480;

    // 0x1423863dd: shr rcx, 0x3c
    rcx = t303;

    // 0x1423863e1: mov r8, r10
    r8 = v10480;

    // 0x1423863e4: shr r8, 0x20
    r8 = t304;

    // 0x1423863e8: shr r8, cl
    r8 = t305;

    // 0x1423863f5: mov r9, qword ptr [rbp - 0x40]
    r9 = v9666;

    // 0x142386400: mov r9, rdi
    r9 = v10524;

    // 0x142386407: xor r8, r10
    r8 = t306;

    // 0x14238640a: imul r8, rdx
    r8 = t307;

    // 0x142386418: mov rdi, rbx
    rdi = v10465;

    // 0x14238641b: xor rdi, rsi
    rdi = v10555;

    // 0x142386422: mov rcx, rdi
    rcx = v10566;

    // 0x142386429: mov rdx, rdi
    rdx = v10566;

    // 0x142386433: xor r8, rax
    r8 = t308;

    // 0x142386436: mov r10, r8
    r10 = v10595;

    // 0x14238644e: mov rdi, rbx
    rdi = v10465;

    // 0x142386451: xor rdi, rsi
    rdi = v10626;

    // 0x142386458: mov rcx, rdi
    rcx = v10637;

    // 0x14238645f: mov rax, rdi
    rax = v10637;

    // 0x14238648a: mov rsi, rbx
    rsi = v10465;

    // 0x14238648d: mov r15, rbx
    r15 = v10465;

    // 0x142386490: xor rsi, rdx
    rsi = v10693;

    // 0x142386497: mov rcx, rsi
    rcx = v10706;

    // 0x14238649e: mov r8, rsi
    r8 = v10706;

    // 0x1423864bf: mov rdx, rcx
    rdx = v10755;

    // 0x1423864c2: mov r14, qword ptr [rbp - 0x60]
    r14 = v10339;

    // 0x1423864c6: sub r14, qword ptr [rbp - 0x38]
    r14 = v10764;

    // 0x1423864d4: add rbx, r10
    rbx = t309;

    // 0x1423864d7: add rbx, r14
    rbx = v10776;

    // 0x1423864de: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9416;

    // 0x1423864e7: sub r14, rbx
    r14 = v10766;

    // 0x1423864fb: add r12, r14
    r12 = v10826;

    // 0x142386521: mov r8, r15
    r8 = v10697;

    // 0x142386528: xor r8, rdx
    r8 = v10873;

    // 0x14238652f: mov rcx, r8
    rcx = v10895;

    // 0x142386536: mov r10, r8
    r10 = v10895;

    // 0x142386566: mov rsi, rcx
    rsi = v10976;

    // 0x142386573: xor r15, rdx
    r15 = v10980;

    // 0x14238657a: mov rcx, r15
    rcx = v10989;

    // 0x142386581: mov r10, r15
    r10 = v10989;

    // 0x142386591: mov r8, rsi
    r8 = v11020;

    // 0x1423865a2: add r10, r14
    r10 = v11051;

    // 0x1423865a5: sub r10, r12
    r10 = v11058;

    // 0x1423865b2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8659;

    // 0x1423865b6: mov r15, rsi
    r15 = v11076;

    // 0x1423865b9: xor r15, rax
    r15 = t310;

    // 0x1423865bc: imul r15, rax
    r15 = t311;

    // 0x1423865c0: mov rcx, r15
    rcx = v11087;

    // 0x1423865c3: shr rcx, 0x3c
    rcx = t312;

    // 0x1423865c7: mov rdi, r15
    rdi = v11087;

    // 0x1423865ca: shr rdi, 0x20
    rdi = t313;

    // 0x1423865ce: shr rdi, cl
    rdi = t314;

    // 0x1423865de: xor rdi, r15
    rdi = t315;

    // 0x1423865e1: imul rdi, rax
    rdi = t316;

    // 0x1423865ef: mov r10, rsi
    r10 = v11076;

    // 0x1423865f2: xor r10, rax
    r10 = t317;

    // 0x1423865f5: imul r10, rax
    r10 = t318;

    // 0x1423865f9: mov rcx, r10
    rcx = v11148;

    // 0x1423865fc: shr rcx, 0x3c
    rcx = t319;

    // 0x142386600: mov r15, r10
    r15 = v11148;

    // 0x142386603: shr r15, 0x20
    r15 = t320;

    // 0x142386607: shr r15, cl
    r15 = t321;

    // 0x14238660a: xor r15, r10
    r15 = t322;

    // 0x14238660d: imul r15, rax
    r15 = t323;

    // 0x142386611: xor r15, rdi
    r15 = t324;

    // 0x14238661e: xor r10, r15
    r10 = t325;

    // 0x14238662b: mov rdx, rsi
    rdx = v11076;

    // 0x14238662e: xor rdx, r15
    rdx = t326;

    // 0x142386631: imul rdx, r15
    rdx = t327;

    // 0x142386635: mov rcx, rdx
    rcx = v11215;

    // 0x142386638: shr rcx, 0x3c
    rcx = t328;

    // 0x14238663c: mov rax, rdx
    rax = v11215;

    // 0x14238663f: shr rax, 0x20
    rax = t329;

    // 0x142386643: shr rax, cl
    rax = t330;

    // 0x142386646: xor rax, rdx
    rax = t331;

    // 0x142386649: imul rax, r15
    rax = t332;

    // 0x14238664d: xor rax, rdi
    rax = t333;

    // 0x14238665a: xor rsi, r9
    rsi = t334;

    // 0x14238665d: imul rsi, r9
    rsi = t335;

    // 0x142386661: mov rcx, rsi
    rcx = v11271;

    // 0x142386664: shr rcx, 0x3c
    rcx = t336;

    // 0x142386668: mov rdx, rsi
    rdx = v11271;

    // 0x14238666b: shr rdx, 0x20
    rdx = t337;

    // 0x14238666f: shr rdx, cl
    rdx = t338;

    // 0x14238667c: xor r15, rax
    r15 = t339;

    // 0x14238667f: or r15, r10
    r15 = t340;

    // 0x142386682: xor rdx, rsi
    rdx = t341;

    // 0x142386685: imul rdx, r9
    rdx = t342;

    // 0x142386689: xor rdx, rdi
    rdx = t343;

    // 0x14238669c: xor rax, rdx
    rax = t344;

    // 0x14238669f: sete dil
    rdi = t345;

    // 0x1423866a3: or rax, r15
    rax = t346;

    // 0x1423866ac: setne r13b
    r13 = t347;

    // 0x1423866b0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9515;

    // 0x1423866c5: sub r14, r12
    r14 = v10807;

    // 0x1423866c8: sub r14, r11
    r14 = v11396;

    // 0x1423866d5: add rax, r14
    rax = v11412;

    // 0x1423866dc: sub r14, rax
    r14 = v11404;

    // 0x1423866e9: add rdx, r14
    rdx = v11434;

    // 0x1423866ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10037;

    // 0x1423866f0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8607;

    // 0x1423866f4: add rsi, rcx
    rsi = v11446;

    // 0x1423866f7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10368;

    // 0x1423866fb: add rcx, rsi
    rcx = v11448;

    // 0x1423866fe: add rcx, rbx
    rcx = v11458;

    // 0x142386701: add rcx, r12
    rcx = v11466;

    // 0x142386704: add rcx, r11
    rcx = v11474;

    // 0x142386707: add rcx, rax
    rcx = v11482;

    // 0x142386712: mov r12, rax
    r12 = v11498;

    // 0x142386722: add rcx, rdx
    rcx = v11508;

    // 0x142386733: mov r11, qword ptr [rbp - 0x28]
    r11 = v10697;

    // 0x14238673a: add rdx, rdx
    rdx = v11539;

    // 0x142386747: add r10, r11
    r10 = v11554;

    // 0x14238674a: mov rsi, r10
    rsi = v11556;

    // 0x14238674d: sub r10, rdx
    r10 = v11556;

    // 0x142386754: mov r14, r8
    r14 = v11574;

    // 0x142386765: mov r9, r11
    r9 = v11537;

    // 0x14238676e: mov rdx, r11
    rdx = v11537;

    // 0x14238679c: mov r10, qword ptr [rbp - 0x78]
    r10 = v9119;

    // 0x1423867a6: mov r9, qword ptr [rbp - 0x30]
    r9 = v8620;

    // 0x1423867aa: sub r9, rdx
    r9 = t348;

    // 0x1423867ad: mov r11, r13
    r11 = v11369;

    // 0x1423867b0: mov rbx, r13
    rbx = v11369;

    // 0x1423867b3: or rbx, r12
    rbx = v11504;

    // 0x1423867b6: mov r13, r12
    r13 = v11504;

    // 0x1423867bf: mov r8, qword ptr [rbp - 0x90]
    r8 = v10958;

    // 0x1423867db: or rsi, rbx
    rsi = v11759;

    // 0x1423867de: imul rsi, r9
    rsi = v11704;

    // 0x1423867e2: add rsi, rdx
    rsi = t349;

    // 0x1423867e5: mov r12, qword ptr [rbp - 0xa0]
    r12 = v7765;

    // 0x142386802: mov r8, qword ptr [rbp - 0xd8]
    r8 = v8633;

    // 0x142386809: sub r8, rdx
    r8 = t350;

    // 0x142386816: add rsi, r8
    rsi = t351;

    // 0x14238681f: sete r8b
    r8 = t352;

    // 0x142386823: and edi, r8d
    rdi = t353;

    // 0x142386826: mov rax, qword ptr [rbp - 0xd0]
    rax = v9485;

    // 0x14238682d: or rax, r13
    rax = v11857;

    // 0x142386834: or rax, rdi
    rax = t354;

    // 0x142386837: imul rax, rsi
    rax = t355;

    // 0x142386848: add rsi, rax
    rsi = t356;

    // 0x142386850: mov r9, qword ptr [rbp - 0x40]
    r9 = v10836;

    // 0x142386854: mov rdx, r9
    rdx = v11917;

    // 0x142386857: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10317;

    // 0x14238685e: or rdx, r15
    rdx = v11921;

    // 0x142386861: or rdx, qword ptr [rbp - 0x10]
    rdx = v10524;

    // 0x142386865: or rdx, rbx
    rdx = v11716;

    // 0x142386868: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8646;

    // 0x14238686f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10418;

    // 0x142386876: sub rsi, rcx
    rsi = v11944;

    // 0x142386879: mov rax, qword ptr [rbp - 0x18]
    rax = v11020;

    // 0x14238687d: or rdx, rax
    rdx = v11956;

    // 0x142386884: add rsi, rcx
    rsi = v11946;

    // 0x14238688c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8659;

    // 0x142386890: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10450;

    // 0x142386897: sub rsi, rcx
    rsi = v11988;

    // 0x14238689e: add rsi, rcx
    rsi = v11990;

    // 0x1423868a6: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8773;

    // 0x1423868ad: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v10401;

    // 0x1423868b4: sub rsi, rdi
    rsi = v12023;

    // 0x1423868bb: add rsi, rdi
    rsi = v12025;

    // 0x1423868d3: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8799;

    // 0x1423868da: sub rdi, r8
    rdi = v12060;

    // 0x1423868ea: or rax, r9
    rax = v11917;

    // 0x1423868f1: mov rdi, r8
    rdi = v12067;

    // 0x1423868f4: mov r9, r8
    r9 = v12067;

    // 0x1423868f7: mov r8, qword ptr [rbp - 0xf0]
    r8 = v8877;

    // 0x142386901: imul rdi, r14
    rdi = v12111;

    // 0x14238691a: sub r8, r9
    r8 = v12133;

    // 0x14238691d: sub r8, rsi
    r8 = v12141;

    // 0x142386924: mov rcx, r11
    rcx = v11712;

    // 0x14238692b: add rsi, r9
    rsi = v12107;

    // 0x14238692e: add rsi, r8
    rsi = v12157;

    // 0x142386938: add rsi, rdi
    rsi = v12189;

    // 0x142386943: mov rsi, qword ptr [rbp - 0x110]
    rsi = v8812;

    // 0x14238694a: mov rax, qword ptr [rbp - 0xc8]
    rax = v10435;

    // 0x142386951: sub rsi, rax
    rsi = v12212;

    // 0x142386958: add rsi, rax
    rsi = v12214;

    // 0x142386963: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8825;

    // 0x14238696a: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9040;

    // 0x142386971: sub rsi, rdi
    rsi = v12247;

    // 0x142386978: add rsi, rdi
    rsi = v12249;

    // 0x142386983: mov rsi, qword ptr [rbp - 0x120]
    rsi = v8838;

    // 0x14238698a: mov rdi, qword ptr [rbp - 0x108]
    rdi = v8976;

    // 0x142386991: sub rsi, rdi
    rsi = v12282;

    // 0x142386998: add rsi, rdi
    rsi = v12284;

    // 0x1423869b0: mov rsi, rax
    rsi = v12319;

    // 0x1423869b7: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8786;

    // 0x1423869be: mov rax, qword ptr [rbp - 0x70]
    rax = v8607;

    // 0x1423869c9: mov rax, qword ptr [rbp - 0x20]
    rax = v10037;

    // 0x1423869cd: add rax, rdx
    rax = v12343;

    // 0x1423869e4: add rdx, qword ptr [rbp - 0x50]
    rdx = t357;

    // 0x1423869ec: sub rdx, rdi
    rdx = v12407;

    // 0x1423869f9: add r9, rdx
    r9 = t358;

    // 0x1423869fc: mov r13, qword ptr [rbp - 0x10]
    r13 = v10524;

    // 0x142386a04: or r13, r15
    r13 = v11921;

    // 0x142386a14: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10697;

    // 0x142386a18: sub rdx, rsi
    rdx = v12452;

    // 0x142386a32: mov r15, qword ptr [rbp - 0x128]
    r15 = v8851;

    // 0x142386a39: imul rbx, r15
    rbx = t359;

    // 0x142386a47: imul r14, r15
    r14 = t360;

    // 0x142386a4b: mov r8, qword ptr [rbp - 0x80]
    r8 = v9104;

    // 0x142386a4f: sub r15, r8
    r15 = v12481;

    // 0x142386a80: add r8, r13
    r8 = v12538;

    // 0x142386a83: sub rbx, r8
    rbx = v12483;

    // 0x142386a86: mov rax, qword ptr [rbp - 0x18]
    rax = v12087;

    // 0x142386a8e: add r13, rbx
    r13 = v12560;

    // 0x142386a91: sub r15, r13
    r15 = v12495;

    // 0x142386a98: sub r14, r8
    r14 = v12489;

    // 0x142386a9b: sub r14, r15
    r14 = v12584;

    // 0x142386a9e: sub r14, rbx
    r14 = v12592;

    // 0x142386aa1: add rbx, r8
    rbx = v12542;

    // 0x142386aa4: add rbx, r15
    rbx = v12580;

    // 0x142386aa7: mov r15, qword ptr [rbp - 0x48]
    r15 = v11723;

    // 0x142386aaf: add rbx, r14
    rbx = v12626;

    // 0x142386aba: mov r14, qword ptr [rbp - 0x138]
    r14 = v8864;

    // 0x142386ac1: mov r8, r14
    r8 = v12649;

    // 0x142386ac4: mov r11, qword ptr [rbp - 0x130]
    r11 = v8890;

    // 0x142386acb: sub r8, r11
    r8 = t361;

    // 0x142386ace: imul r8, qword ptr [rbp - 0x58]
    r8 = v12655;

    // 0x142386ad3: add r8, r11
    r8 = t362;

    // 0x142386ae0: imul r11, r8
    r11 = t363;

    // 0x142386ae4: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8659;

    // 0x142386ae8: sub rbx, r14
    rbx = t364;

    // 0x142386aef: sub r11, r14
    r11 = t365;

    // 0x142386af2: sub r11, rbx
    r11 = v12695;

    // 0x142386afd: add rbx, r14
    rbx = v12649;

    // 0x142386b00: add rbx, r11
    rbx = v12717;

    // 0x142386b0a: add rbx, r8
    rbx = v12725;

    // 0x142386b15: add r10, rsi
    r10 = v12459;

    // 0x142386b22: mov r8, qword ptr [rbp - 0x70]
    r8 = v8607;

    // 0x142386b29: sub r8, r10
    r8 = v12774;

    // 0x142386b3d: add r11, r10
    r11 = v12764;

    // 0x142386b4a: sub r8, r11
    r8 = v12814;

    // 0x142386b51: add r8, r11
    r8 = v12806;

    // 0x142386b5c: add rdi, qword ptr [rbp - 0x30]
    rdi = v12319;

    // 0x142386b60: add rdi, r9
    rdi = v12847;

    // 0x142386b81: add r8, rsi
    r8 = v12875;

    // 0x142386bac: add rdi, rsi
    rdi = v12918;

    // 0x142386bc9: mov r8, qword ptr [rbp - 0x10]
    r8 = v12523;

    // 0x142386bcd: add rsi, r8
    rsi = v12960;

    // 0x142386bd4: sub r8, rsi
    r8 = v12962;

    // 0x142386be1: add rdi, r8
    rdi = v12984;

    // 0x142386be8: sub r8, rdi
    r8 = v12976;

    // 0x142386bf5: lea rcx, [r8 + rax]
    rcx = v13006;

    // 0x142386c04: add rdx, qword ptr [rbp - 0x88]
    rdx = v8786;

    // 0x142386c0b: add rdx, rsi
    rdx = v13022;

    // 0x142386c0e: add rdx, rdi
    rdx = v13030;

    // 0x142386c11: add rdx, rcx
    rdx = v13038;

    // 0x142386c2c: pop rbp
    rbp = v8580;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v12887;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v12930;

    // 0x14038d65a: mov rsp, r12
    rsp = v11780;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t366;
    zmm0 = t367;
    zmm0 = t368;
    zmm0 = t369;
    zmm0 = t370;

    // 0x14038d691: mov r12, rsp
    r12 = v13887;

    // 0x1408731ba: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v13938;

    // 0x1408731c2: mov rbx, qword ptr [r12 + 0x1b0]
    rbx = v13966;

    // 0x1408731d4: mov rsi, rax
    rsi = v14025;

    // 0x1408731d7: mov r11, rax
    r11 = v14025;

    // 0x1408731da: xor rsi, rdx
    rsi = v14031;

    // 0x1408731e1: mov rcx, rsi
    rcx = v14044;

    // 0x1408731e8: mov rax, rsi
    rax = v14044;

    // 0x1408731fc: mov r8, r11
    r8 = v14035;

    // 0x1408731ff: xor r8, rdi
    r8 = v14073;

    // 0x140873206: mov rcx, r8
    rcx = v14084;

    // 0x14087320d: mov r9, r8
    r9 = v14084;

    // 0x14087323f: mov rdi, r11
    rdi = v14035;

    // 0x140873242: xor rdi, rsi
    rdi = v14152;

    // 0x140873249: mov rcx, rdi
    rcx = v14163;

    // 0x140873250: mov r8, rdi
    r8 = v14163;

    // 0x14087327b: mov r8, r11
    r8 = v14035;

    // 0x140873283: xor r8, rsi
    r8 = v14219;

    // 0x14087328a: mov rcx, r8
    rcx = v14241;

    // 0x140873291: mov r9, r8
    r9 = v14241;

    // 0x1408732c5: mov r8, r11
    r8 = v14035;

    // 0x1408732c8: xor r8, rdi
    r8 = v14313;

    // 0x1408732cf: mov rcx, r8
    rcx = v14324;

    // 0x1408732d6: mov r9, r8
    r9 = v14324;

    // 0x140873330: mov r15, rbx
    r15 = v14029;

    // 0x140873347: sub rdi, rax
    rdi = v14474;

    // 0x140873354: mov r9, r10
    r9 = v14027;

    // 0x14087335e: mov rcx, r9
    rcx = v14495;

    // 0x140873365: mov rsi, r9
    rsi = v14495;

    // 0x140873387: mov r9, r10
    r9 = v14027;

    // 0x14087338a: mov r14, r10
    r14 = v14027;

    // 0x140873394: mov rcx, r9
    rcx = v14556;

    // 0x14087339b: mov r10, r9
    r10 = v14556;

    // 0x1408733c6: mov r10, r14
    r10 = v14547;

    // 0x1408733d0: mov rcx, r10
    rcx = v14623;

    // 0x1408733d7: mov r11, r10
    r11 = v14623;

    // 0x140873411: mov r9, r14
    r9 = v14547;

    // 0x14087341b: mov rcx, r9
    rcx = v14714;

    // 0x140873422: mov r10, r9
    r10 = v14714;

    // 0x14087344c: mov r10, r8
    r10 = v14785;

    // 0x140873459: mov r9, r14
    r9 = v14547;

    // 0x140873463: mov rcx, r9
    rcx = v14800;

    // 0x14087346a: mov r11, r9
    r11 = v14800;

    // 0x140873471: shr r11, cl
    r11 = v14815;

    // 0x140873485: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v13951;

    // 0x1408734a4: add rdi, rax
    rdi = v14397;

    // 0x1408734a7: mov rax, r11
    rax = v14873;

    // 0x1408734aa: sub rax, rdi
    rax = v14899;

    // 0x1408734d9: add r14, rdi
    r14 = v14891;

    // 0x1408734e6: sub rcx, r14
    rcx = v14985;

    // 0x1408734ed: mov rbx, rcx
    rbx = v14995;

    // 0x14087352e: mov r9, rax
    r9 = v15061;

    // 0x140873531: xor r9, rdi
    r9 = v15063;

    // 0x140873538: mov rcx, r9
    rcx = v15074;

    // 0x14087353f: mov rsi, r9
    rsi = v15074;

    // 0x140873553: mov r11, rax
    r11 = v15061;

    // 0x140873556: xor r11, r10
    r11 = v15103;

    // 0x14087355d: mov rcx, r11
    rcx = v15114;

    // 0x140873564: mov rdx, r11
    rdx = v15114;

    // 0x14087358c: mov r10, rcx
    r10 = v15174;

    // 0x1408735a1: mov rdi, rax
    rdi = v15061;

    // 0x1408735a4: xor rdi, rsi
    rdi = v15194;

    // 0x1408735ab: mov rcx, rdi
    rcx = v15205;

    // 0x1408735b2: mov r9, rdi
    r9 = v15205;

    // 0x1408735d3: mov r11, rcx
    r11 = v15254;

    // 0x1408735e8: mov rdi, rax
    rdi = v15061;

    // 0x1408735eb: xor rdi, rsi
    rdi = v15274;

    // 0x1408735f2: mov rcx, rdi
    rcx = v15285;

    // 0x1408735f9: mov r9, rdi
    r9 = v15285;

    // 0x14087361a: mov rsi, rcx
    rsi = v15334;

    // 0x140873647: sub r13, rdi
    r13 = v15394;

    // 0x140873659: mov rcx, r11
    rcx = v15261;

    // 0x140873672: xor rax, rsi
    rax = v15446;

    // 0x140873679: mov rcx, rax
    rcx = v15455;

    // 0x140873680: mov r9, rax
    r9 = v15455;

    // 0x14087369c: mov rax, r9
    rax = v15495;

    // 0x14087369f: sub rax, r14
    rax = v15513;

    // 0x1408736a2: sub rax, rbx
    rax = v15515;

    // 0x1408736a5: sub rax, r13
    rax = v15523;

    // 0x1408736bf: mov rsi, qword ptr [rsp + 0x30]
    rsi = v14452;

    // 0x1408736d9: mov rax, rdx
    rax = v15573;

    // 0x1408736df: mov r8, rcx
    r8 = v15553;

    // 0x14087371e: mov rax, rsi
    rax = v15551;

    // 0x140873746: add rcx, r8
    rcx = v15585;

    // 0x140873767: mov r8, rdx
    r8 = v15573;

    // 0x14087376a: xor rdx, r10
    rdx = v15737;

    // 0x140873771: mov rcx, rdx
    rcx = v15748;

    // 0x140873778: mov rax, rdx
    rax = v15748;

    // 0x14087378c: mov rsi, r8
    rsi = v15739;

    // 0x14087378f: xor rsi, rbp
    rsi = v15777;

    // 0x140873796: mov rcx, rsi
    rcx = v15788;

    // 0x14087379d: mov rdi, rsi
    rdi = v15788;

    // 0x1408737cf: mov rsi, r8
    rsi = v15739;

    // 0x1408737da: xor rsi, rax
    rsi = v15855;

    // 0x1408737e1: mov rcx, rsi
    rcx = v15877;

    // 0x1408737e8: mov r10, rsi
    r10 = v15877;

    // 0x140873813: xor r8, rsi
    r8 = v15933;

    // 0x14087381a: mov rcx, r8
    rcx = v15942;

    // 0x140873821: mov rbp, r8
    rbp = v15942;

    // 0x140873856: mov r8, qword ptr [rsp + 0x78]
    r8 = v15553;

    // 0x14087385b: mov rax, qword ptr [rsp]
    rax = v15688;

    // 0x140873882: mov rax, qword ptr [rsp + 0x20]
    rax = v15381;

    // 0x140873887: add rax, r13
    rax = v15417;

    // 0x14087388a: add rax, r15
    rax = v15656;

    // 0x14087388d: mov rcx, rax
    rcx = v16114;

    // 0x14087389a: sub rax, rcx
    rax = v16124;

    // 0x14087389d: mov rcx, qword ptr [r12]
    rcx = v13919;

    // 0x1408738a6: add r14, rcx
    r14 = v16134;

    // 0x1408738a9: add r14, qword ptr [rsp + 0x10]
    r14 = v16147;

    // 0x1408738ae: add r14, r13
    r14 = v16155;

    // 0x1408738b1: add r14, r15
    r14 = v16163;

    // 0x1408738b8: add r14, rax
    r14 = v16171;

    // 0x1408738bb: mov r15, qword ptr [rsp + 0x40]
    r15 = v15638;

    // 0x1408738c0: mov rax, r15
    rax = v16191;

    // 0x1408738c3: mov rbp, qword ptr [rsp + 0x88]
    rbp = v15404;

    // 0x1408738cb: or rax, rbp
    rax = v16195;

    // 0x1408738ce: mov rcx, qword ptr [r12 + 8]
    rcx = v11772;

    // 0x1408738fd: mov r13, qword ptr [rsp + 0x30]
    r13 = v14452;

    // 0x140873912: add rdx, rcx
    rdx = v16204;

    // 0x140873915: mov rax, rdi
    rax = v16235;

    // 0x140873918: mov r10, rdi
    r10 = v16235;

    // 0x140873920: sub rax, rcx
    rax = t371;

    // 0x140873923: add rax, rsi
    rax = v16266;

    // 0x14087392a: add rax, rdx
    rax = v16243;

    // 0x140873954: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140873971: mov rbx, qword ptr [r12 + 0x170]
    rbx = v12745;

    // 0x14087398a: add r9, r8
    r9 = v16032;

    // 0x140873997: mov rsi, r9
    rsi = v16382;

    // 0x14087399e: add rsi, qword ptr [r12 + 0xe8]
    rsi = t372;

    // 0x1408739b0: add r14, rsi
    r14 = t373;

    // 0x1408739b6: mov rcx, r13
    rcx = v16224;

    // 0x1408739c4: mov rdx, r8
    rdx = v16424;

    // 0x1408739c7: or rdx, qword ptr [rsp + 0x48]
    rdx = v15018;

    // 0x1408739cc: or rdx, r15
    rdx = v16433;

    // 0x1408739cf: imul r14, rdx
    r14 = v16408;

    // 0x1408739da: sub rax, r14
    rax = t374;

    // 0x1408739e7: add rsi, rax
    rsi = t375;

    // 0x1408739f8: add rax, r14
    rax = t376;

    // 0x140873a05: add r9, rax
    r9 = t377;

    // 0x140873a0c: add r9, rsi
    r9 = v16496;

    // 0x140873a17: mov r14, qword ptr [rsp + 0x28]
    r14 = v14035;

    // 0x140873a1c: mov rax, r14
    rax = v16527;

    // 0x140873a1f: sub rax, rdi
    rax = v16529;

    // 0x140873a32: mov rsi, rdi
    rsi = v16358;

    // 0x140873a3d: add r14, rsi
    r14 = v16547;

    // 0x140873a40: add r14, r9
    r14 = v16551;

    // 0x140873a43: add rsi, r10
    rsi = v16253;

    // 0x140873a46: add rsi, r9
    rsi = v16571;

    // 0x140873a49: add rax, rdi
    rax = v16358;

    // 0x140873a5a: mov rax, r15
    rax = v16191;

    // 0x140873a5d: or rax, qword ptr [rsp + 0x60]
    rax = v14964;

    // 0x140873a62: mov r10, qword ptr [rsp + 0xc0]
    r10 = v14418;

    // 0x140873a6a: or r8, r10
    r8 = v16610;

    // 0x140873a6d: mov r13, rbp
    r13 = v16195;

    // 0x140873a70: or r8, rbp
    r8 = v16612;

    // 0x140873a73: mov rbp, qword ptr [rsp + 0xb8]
    rbp = v14831;

    // 0x140873a7b: or r8, rbp
    r8 = v16621;

    // 0x140873a7e: or r8, rax
    r8 = v16630;

    // 0x140873a8a: sub rsi, r14
    rsi = v16579;

    // 0x140873a8d: add r9, r14
    r9 = v16655;

    // 0x140873a94: add r9, rsi
    r9 = v16675;

    // 0x140873ac8: mov r15, rsi
    r15 = v16715;

    // 0x140873ad6: add r15, qword ptr [r12 + 0xf8]
    r15 = v16732;

    // 0x140873ade: imul r15, rdx
    r15 = v16747;

    // 0x140873aec: add r14, r9
    r14 = v16759;

    // 0x140873af7: mov r15, rdi
    r15 = v16358;

    // 0x140873afa: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16330;

    // 0x140873b02: sub rcx, rdi
    rcx = v16800;

    // 0x140873b05: mov rsi, qword ptr [rsp + 0x50]
    rsi = v14461;

    // 0x140873b0a: or rsi, r13
    rsi = v16619;

    // 0x140873b0d: or rsi, rbp
    rsi = v16628;

    // 0x140873b10: or rsi, rax
    rsi = v16603;

    // 0x140873b13: or rsi, r11
    rsi = v16097;

    // 0x140873b1a: add rsi, rdi
    rsi = v16358;

    // 0x140873b2f: mov r14, qword ptr [rsp + 0x90]
    r14 = v15739;

    // 0x140873b37: mov rsi, r14
    rsi = v16865;

    // 0x140873b5f: add r9, rsi
    r9 = v16881;

    // 0x140873b62: sub rcx, rsi
    rcx = v16898;

    // 0x140873b69: add rcx, r9
    rcx = v16902;

    // 0x140873b6c: mov rdi, qword ptr [rsp + 0x70]
    rdi = v16235;

    // 0x140873b71: mov rsi, rdi
    rsi = v16930;

    // 0x140873b74: mov rax, qword ptr [rsp + 8]
    rax = v16343;

    // 0x140873b79: sub rsi, rax
    rsi = v16932;

    // 0x140873b80: add rsi, rax
    rsi = v16934;

    // 0x140873b92: mov rax, qword ptr [rsp + 0xa0]
    rax = v15334;

    // 0x140873bbd: mov rax, qword ptr [rsp + 0x48]
    rax = v15018;

    // 0x140873bd7: imul rsi, rcx
    rsi = v17041;

    // 0x140873bf9: mov rcx, rbx
    rcx = v16356;

    // 0x140873bfc: mov r14, qword ptr [rsp + 0x68]
    r14 = v14547;

    // 0x140873c01: sub rcx, r14
    rcx = t378;

    // 0x140873c14: mov r9, r14
    r9 = v17074;

    // 0x140873c1f: add rbx, r9
    rbx = t379;

    // 0x140873c22: add rbx, rsi
    rbx = v17100;

    // 0x140873c25: imul rbx, r8
    rbx = v17108;

    // 0x140873c2c: add r9, rsi
    r9 = v17120;

    // 0x140873c2f: add rcx, r14
    rcx = v17074;

    // 0x140873c40: sub r9, rbx
    r9 = t380;

    // 0x140873c43: add rsi, rbx
    rsi = t381;

    // 0x140873c4a: add rsi, r9
    rsi = v17158;

    // 0x140873c55: mov r14, qword ptr [rsp + 0x18]
    r14 = v16134;

    // 0x140873c6e: lea rsi, [r14 + r8]
    rsi = v17189;

    // 0x140873c7f: mov rdx, rcx
    rdx = v17217;

    // 0x140873c82: mov r10, qword ptr [rsp + 0x60]
    r10 = v14964;

    // 0x140873c8b: add r8, rdx
    r8 = v17229;

    // 0x140873c98: sub rdi, r8
    rdi = v17241;

    // 0x140873caa: mov rax, qword ptr [rsp + 0x10]
    rax = v16317;

    // 0x140873caf: mov r9, rax
    r9 = v17260;

    // 0x140873cbc: sub rcx, rdx
    rcx = v17217;

    // 0x140873cbf: sub rcx, rdi
    rcx = v17284;

    // 0x140873cc2: mov rbx, qword ptr [rsp + 0x40]
    rbx = v15638;

    // 0x140873ccb: sub r9, rdx
    r9 = v17272;

    // 0x140873cce: sub r9, rdi
    r9 = v17306;

    // 0x140873cd1: sub r9, rcx
    r9 = v17314;

    // 0x140873ce1: add rdx, rsi
    rdx = v17213;

    // 0x140873ce4: add rdx, rdi
    rdx = v17340;

    // 0x140873ce7: add rdx, rcx
    rdx = v17348;

    // 0x140873cfb: add rcx, r8
    rcx = v17366;

    // 0x140873d10: mov r8, qword ptr [rsp + 0x50]
    r8 = v14461;

    // 0x140873d19: add rcx, rax
    rcx = v17260;

    // 0x140873d2a: mov rdi, qword ptr [rsp + 0x68]
    rdi = v14547;

    // 0x140873d32: mov rax, qword ptr [rsp + 0x28]
    rax = v16603;

    // 0x140873d3e: add rdi, rsi
    rdi = v17417;

    // 0x140873d41: sub rdx, rsi
    rdx = v17433;

    // 0x140873d55: add rsi, rdi
    rsi = v17441;

    // 0x140873d6a: mov rsi, qword ptr [rsp + 0xd0]
    rsi = v14856;

    // 0x140873d79: add rdx, rsi
    rdx = v17492;

    // 0x140873d8e: mov rsi, qword ptr [rsp + 0xd8]
    rsi = v14873;

    // 0x140873d99: mov r9, r10
    r9 = v17227;

    // 0x140873da0: mov rdx, qword ptr [rsp + 0xc8]
    rdx = v15495;

    // 0x140873dab: sub rdx, rax
    rdx = v17545;

    // 0x140873dae: mov rdi, rdx
    rdi = v17553;

    // 0x140873dc1: add rsi, rax
    rsi = v17573;

    // 0x140873dd5: add rax, rdx
    rax = v17591;

    // 0x140873de0: mov rdi, r8
    rdi = v17399;

    // 0x140873dfb: add rax, rdi
    rax = v17630;

    // 0x140873e02: sub rdi, rax
    rdi = v17626;

    // 0x140873e05: mov r10, rax
    r10 = v17640;

    // 0x140873e12: lea rdx, [rdi + rax]
    rdx = v17654;

    // 0x140873e1a: sub rdi, rdx
    rdi = v17644;

    // 0x140873e27: add rsi, rdi
    rsi = v17670;

    // 0x140873e2e: sub rdi, rsi
    rdi = v17662;

    // 0x140873e31: add rax, rdi
    rax = v17654;

    // 0x140873e38: sub rdi, rax
    rdi = v17684;

    // 0x140873e3b: mov r8, rdi
    r8 = v17704;

    // 0x140873e48: add rdi, r8
    rdi = v17714;

    // 0x140873e4f: add rcx, r10
    rcx = v17405;

    // 0x140873e52: add rcx, rdx
    rcx = v17728;

    // 0x140873e55: add rcx, rsi
    rcx = v17736;

    // 0x140873e58: add rcx, rax
    rcx = v17744;

    // 0x140873e5b: add rcx, rdi
    rcx = v17752;

    // 0x140873e77: pop rbp
    rbp = v13080;

    // 0x140436a08: mov rsp, r12
    rsp = v13896;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16286;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11898;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v16508;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16679;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v16779;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16844;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v16922;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v16948;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v17057;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v17170;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140436a18: ret
    rsp = 0x7fff001ff1a0;

    // 0x1403a42e2: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1403a42e7;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t382;
    *(uint8_t*)0x7fff001fee4e = t383;
    *(uint8_t*)0x7fff001fee4d = t384;
    *(uint8_t*)0x7fff001fee4c = t385;
    *(uint8_t*)0x7fff001fee4b = t386;
    *(uint8_t*)0x7fff001fee4a = t387;
    *(uint8_t*)0x7fff001fee49 = t388;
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
    *(uint8_t*)0x7fff001fee77 = t389;
    *(uint8_t*)0x7fff001fee76 = t390;
    *(uint8_t*)0x7fff001fee75 = t391;
    *(uint8_t*)0x7fff001fee74 = t392;
    *(uint8_t*)0x7fff001fee73 = t393;
    *(uint8_t*)0x7fff001fee72 = t394;
    *(uint8_t*)0x7fff001fee71 = t395;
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
    *(uint8_t*)0x7fff001fee97 = t396;
    *(uint8_t*)0x7fff001fee96 = t397;
    *(uint8_t*)0x7fff001fee95 = t398;
    *(uint8_t*)0x7fff001fee94 = t399;
    *(uint8_t*)0x7fff001fee93 = t400;
    *(uint8_t*)0x7fff001fee92 = t401;
    *(uint8_t*)0x7fff001fee91 = t402;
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
    *(uint8_t*)0x7fff001feecf = t403;
    *(uint8_t*)0x7fff001feece = t404;
    *(uint8_t*)0x7fff001feecd = t405;
    *(uint8_t*)0x7fff001feecc = t406;
    *(uint8_t*)0x7fff001feecb = t407;
    *(uint8_t*)0x7fff001feeca = t408;
    *(uint8_t*)0x7fff001feec9 = t409;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t417;
    *(uint8_t*)0x7fff001fef2e = t418;
    *(uint8_t*)0x7fff001fef2d = t419;
    *(uint8_t*)0x7fff001fef2c = t420;
    *(uint8_t*)0x7fff001fef2b = t421;
    *(uint8_t*)0x7fff001fef2a = t422;
    *(uint8_t*)0x7fff001fef29 = t423;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t424;
    *(uint8_t*)0x7fff001fef3e = t425;
    *(uint8_t*)0x7fff001fef3d = t426;
    *(uint8_t*)0x7fff001fef3c = t427;
    *(uint8_t*)0x7fff001fef3b = t428;
    *(uint8_t*)0x7fff001fef3a = t429;
    *(uint8_t*)0x7fff001fef39 = t430;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t431;
    *(uint8_t*)0x7fff001fef46 = t432;
    *(uint8_t*)0x7fff001fef45 = t433;
    *(uint8_t*)0x7fff001fef44 = t434;
    *(uint8_t*)0x7fff001fef43 = t435;
    *(uint8_t*)0x7fff001fef42 = t436;
    *(uint8_t*)0x7fff001fef41 = t437;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t438;
    *(uint8_t*)0x7fff001fef66 = t439;
    *(uint8_t*)0x7fff001fef65 = t440;
    *(uint8_t*)0x7fff001fef64 = t441;
    *(uint8_t*)0x7fff001fef63 = t442;
    *(uint8_t*)0x7fff001fef62 = t443;
    *(uint8_t*)0x7fff001fef61 = t444;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t445;
    *(uint8_t*)0x7fff001fef96 = t446;
    *(uint8_t*)0x7fff001fef95 = t447;
    *(uint8_t*)0x7fff001fef94 = t448;
    *(uint8_t*)0x7fff001fef93 = t449;
    *(uint8_t*)0x7fff001fef92 = t450;
    *(uint8_t*)0x7fff001fef91 = t451;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t452;
    *(uint8_t*)0x7fff001fef9e = t453;
    *(uint8_t*)0x7fff001fef9d = t454;
    *(uint8_t*)0x7fff001fef9c = t455;
    *(uint8_t*)0x7fff001fef9b = t456;
    *(uint8_t*)0x7fff001fef9a = t457;
    *(uint8_t*)0x7fff001fef99 = t458;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t459;
    *(uint8_t*)0x7fff001fefb6 = t460;
    *(uint8_t*)0x7fff001fefb5 = t461;
    *(uint8_t*)0x7fff001fefb4 = t462;
    *(uint8_t*)0x7fff001fefb3 = t463;
    *(uint8_t*)0x7fff001fefb2 = t464;
    *(uint8_t*)0x7fff001fefb1 = t465;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a42f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400797a6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400797b7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c634be: push rbp
    *(uint8_t*)0x7fff001fee37 = t438;
    *(uint8_t*)0x7fff001fee36 = t439;
    *(uint8_t*)0x7fff001fee35 = t440;
    *(uint8_t*)0x7fff001fee34 = t441;
    *(uint8_t*)0x7fff001fee33 = t442;
    *(uint8_t*)0x7fff001fee32 = t443;
    *(uint8_t*)0x7fff001fee31 = t444;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c634e1: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v2796;

    // 0x141c634f6: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t466;
    *(uint8_t*)0x7fff001fecf6 = t467;
    *(uint8_t*)0x7fff001fecf5 = t468;
    *(uint8_t*)0x7fff001fecf4 = t469;
    *(uint8_t*)0x7fff001fecf3 = t470;
    *(uint8_t*)0x7fff001fecf2 = t471;
    *(uint8_t*)0x7fff001fecf1 = t472;
    *(uint64_t*)0x7fff001fecf0 = v2794;

    // 0x141c63519: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcce2f5dc6a955b95;

    // 0x141c6351f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2854;

    // 0x141c63530: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcce2f5dc6a955b96;

    // 0x141c63541: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v2883;

    // 0x141c63554: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd1f8909474b8e7d8;

    // 0x141c6355a: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x141c6356c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd1f8909474b8e7d7;

    // 0x141c63575: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2939;

    // 0x141c63587: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v2835;

    // 0x141c6358e: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141c635b7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3012;

    // 0x141c635c6: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3031;

    // 0x141c635cf: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3051;

    // 0x141c635f3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3096;

    // 0x141c635fb: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t473;
    *(uint8_t*)0x7fff001fedfe = t474;
    *(uint8_t*)0x7fff001fedfd = t475;
    *(uint8_t*)0x7fff001fedfc = t476;
    *(uint8_t*)0x7fff001fedfb = t477;
    *(uint8_t*)0x7fff001fedfa = t478;
    *(uint8_t*)0x7fff001fedf9 = t479;
    *(uint64_t*)0x7fff001fedf8 = v3109;

    // 0x141c6360c: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3126;

    // 0x141c63619: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t480;
    *(uint8_t*)0x7fff001feda6 = t481;
    *(uint8_t*)0x7fff001feda5 = t482;
    *(uint8_t*)0x7fff001feda4 = t483;
    *(uint8_t*)0x7fff001feda3 = t484;
    *(uint8_t*)0x7fff001feda2 = t485;
    *(uint8_t*)0x7fff001feda1 = t486;
    *(uint64_t*)0x7fff001feda0 = v3153;

    // 0x141c63633: cmp di, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c63648: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c63669: cmp r9w, 0x6f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c63696: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c636a3: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c636e1: cmp r9b, 7
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141c636e9: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x5;

    // 0x141c636ef: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c63701: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141c63719: cmp r15b, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c63721: test r10b, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c6372e: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141c63735: cmp bl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x141c63763: mov qword ptr [rbp - 0x128], r13
    *(uint64_t*)0x7fff001fed08 = v3650;

    // 0x141c63782: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x76c6f1;

    // 0x141c637f5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t487;
    *(uint8_t*)0x7fff001fedb6 = t488;
    *(uint8_t*)0x7fff001fedb5 = t489;
    *(uint8_t*)0x7fff001fedb4 = t490;
    *(uint8_t*)0x7fff001fedb3 = t491;
    *(uint8_t*)0x7fff001fedb2 = t492;
    *(uint8_t*)0x7fff001fedb1 = t493;
    *(uint64_t*)0x7fff001fedb0 = v3847;

    // 0x141c637fc: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3865;

    // 0x141c6380a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t494;
    *(uint8_t*)0x7fff001fedee = t495;
    *(uint8_t*)0x7fff001feded = t496;
    *(uint8_t*)0x7fff001fedec = t497;
    *(uint8_t*)0x7fff001fedeb = t498;
    *(uint8_t*)0x7fff001fedea = t499;
    *(uint8_t*)0x7fff001fede9 = t500;
    *(uint64_t*)0x7fff001fede8 = v3778;

    // 0x141c63830: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t501;
    *(uint8_t*)0x7fff001fed1e = t502;
    *(uint8_t*)0x7fff001fed1d = t503;
    *(uint8_t*)0x7fff001fed1c = t504;
    *(uint8_t*)0x7fff001fed1b = t505;
    *(uint8_t*)0x7fff001fed1a = t506;
    *(uint8_t*)0x7fff001fed19 = t507;
    *(uint64_t*)0x7fff001fed18 = v3827;

    // 0x141c63849: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t508;
    *(uint8_t*)0x7fff001fedbe = t509;
    *(uint8_t*)0x7fff001fedbd = t510;
    *(uint8_t*)0x7fff001fedbc = t511;
    *(uint8_t*)0x7fff001fedbb = t512;
    *(uint8_t*)0x7fff001fedba = t513;
    *(uint8_t*)0x7fff001fedb9 = t514;
    *(uint64_t*)0x7fff001fedb8 = v3967;

    // 0x141c63850: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3985;

    // 0x141c63894: cmp rbx, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x141c6389a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4080;

    // 0x141c638a1: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4093;

    // 0x141c63943: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v4195;

    // 0x141c639a9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x838eca80097ae37f;

    // 0x141c639bd: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v4407;

    // 0x141c639ce: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x53881107f1210444;

    // 0x141c63a58: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t516;
    *(uint8_t*)0x7fff001fed4e = t517;
    *(uint8_t*)0x7fff001fed4d = t518;
    *(uint8_t*)0x7fff001fed4c = t519;
    *(uint8_t*)0x7fff001fed4b = t520;
    *(uint8_t*)0x7fff001fed4a = t521;
    *(uint8_t*)0x7fff001fed49 = t522;
    *(uint64_t*)0x7fff001fed48 = v4439;

    // 0x141c63a87: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t523;
    *(uint8_t*)0x7fff001fed3e = t524;
    *(uint8_t*)0x7fff001fed3d = t525;
    *(uint8_t*)0x7fff001fed3c = t526;
    *(uint8_t*)0x7fff001fed3b = t527;
    *(uint8_t*)0x7fff001fed3a = t528;
    *(uint8_t*)0x7fff001fed39 = t529;
    *(uint64_t*)0x7fff001fed38 = v4539;

    // 0x141c63ae4: cmp r13, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x141c63af8: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4751;

    // 0x141c63b0a: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4778;

    // 0x141c63b20: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4807;

    // 0x141c63b2a: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4822;

    // 0x141c63b3a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t531;
    *(uint8_t*)0x7fff001fed96 = t532;
    *(uint8_t*)0x7fff001fed95 = t533;
    *(uint8_t*)0x7fff001fed94 = t534;
    *(uint8_t*)0x7fff001fed93 = t535;
    *(uint8_t*)0x7fff001fed92 = t536;
    *(uint8_t*)0x7fff001fed91 = t537;
    *(uint64_t*)0x7fff001fed90 = v4854;

    // 0x141c63b64: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4888;

    // 0x141c63b6e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4903;

    // 0x141c63b76: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t538;
    *(uint8_t*)0x7fff001fed46 = t539;
    *(uint8_t*)0x7fff001fed45 = t540;
    *(uint8_t*)0x7fff001fed44 = t541;
    *(uint8_t*)0x7fff001fed43 = t542;
    *(uint8_t*)0x7fff001fed42 = t543;
    *(uint8_t*)0x7fff001fed41 = t544;
    *(uint64_t*)0x7fff001fed40 = v4916;

    // 0x141c63b81: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t545;
    *(uint8_t*)0x7fff001fed2e = t546;
    *(uint8_t*)0x7fff001fed2d = t547;
    *(uint8_t*)0x7fff001fed2c = t548;
    *(uint8_t*)0x7fff001fed2b = t549;
    *(uint8_t*)0x7fff001fed2a = t550;
    *(uint8_t*)0x7fff001fed29 = t551;
    *(uint64_t*)0x7fff001fed28 = v4929;

    // 0x141c63b8f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4942;

    // 0x141c63b9a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t552;
    *(uint8_t*)0x7fff001fed26 = t553;
    *(uint8_t*)0x7fff001fed25 = t554;
    *(uint8_t*)0x7fff001fed24 = t555;
    *(uint8_t*)0x7fff001fed23 = t556;
    *(uint8_t*)0x7fff001fed22 = t557;
    *(uint8_t*)0x7fff001fed21 = t558;
    *(uint64_t*)0x7fff001fed20 = v4955;

    // 0x141c63bc3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4982;

    // 0x141c63c1e: and r9d, eax
    *(bytes<0>*)<sym> = t559;

    // 0x141c63c21: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t560;
    *(uint8_t*)0x7fff001fee0e = t561;
    *(uint8_t*)0x7fff001fee0d = t562;
    *(uint8_t*)0x7fff001fee0c = t563;
    *(uint8_t*)0x7fff001fee0b = t564;
    *(uint8_t*)0x7fff001fee0a = t565;
    *(uint8_t*)0x7fff001fee09 = t566;
    *(uint64_t*)0x7fff001fee08 = v5091;

    // 0x141c63c58: mov edx, edi
    *(bytes<0>*)<sym> = t567;

    // 0x141c63c5a: xor edx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x141c63cb5: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5276;

    // 0x141c63cc2: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t569;
    *(uint8_t*)0x7fff001fedb6 = t570;
    *(uint8_t*)0x7fff001fedb5 = t571;
    *(uint8_t*)0x7fff001fedb4 = t572;
    *(uint8_t*)0x7fff001fedb3 = t573;
    *(uint8_t*)0x7fff001fedb2 = t574;
    *(uint8_t*)0x7fff001fedb1 = t575;
    *(uint64_t*)0x7fff001fedb0 = v5303;

    // 0x141c63ccb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t576;
    *(uint8_t*)0x7fff001fedae = t577;
    *(uint8_t*)0x7fff001fedad = t578;
    *(uint8_t*)0x7fff001fedac = t579;
    *(uint8_t*)0x7fff001fedab = t580;
    *(uint8_t*)0x7fff001fedaa = t581;
    *(uint8_t*)0x7fff001feda9 = t582;
    *(uint64_t*)0x7fff001feda8 = v5322;

    // 0x141c63cd2: xor edx, 0xcc2cf002
    *(bytes<0>*)<sym> = t583;

    // 0x141c63cdf: add esi, 0xebeaed6c
    *(bytes<0>*)<sym> = t584;

    // 0x141c63ce7: lea eax, [rsi + r13]
    *(bytes<0>*)<sym> = t585;

    // 0x141c63ceb: and esi, r13d
    *(bytes<0>*)<sym> = t586;

    // 0x141c63cee: add esi, esi
    *(bytes<0>*)<sym> = t587;

    // 0x141c63cf3: sub eax, esi
    *(bytes<0>*)<sym> = t588;

    // 0x141c63d01: add edx, 0xebeaed6c
    *(bytes<0>*)<sym> = t584;

    // 0x141c63d07: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = t589;
    *(uint8_t*)0x7fff001fee1a = t590;
    *(uint8_t*)0x7fff001fee19 = t591;
    *(uint32_t*)0x7fff001fee18 = v5402;

    // 0x141c63d10: and edi, r8d
    *(bytes<0>*)<sym> = t592;

    // 0x141c63d13: and r14d, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x141c63d16: and eax, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x141c63d2c: shr r9d, 0xa
    *(bytes<0>*)<sym> = t595;

    // 0x141c63d42: cmp bx, r14w
    *(bytes<0>*)<sym> = t596;

    // 0x141c63d4a: mov r12d, r8d
    *(bytes<0>*)<sym> = t597;

    // 0x141c63d4d: mov dword ptr [rbp - 0x38], r8d
    *(uint32_t*)0x7fff001fedf8 = t597;

    // 0x141c63d54: cmp r10w, di
    *(bytes<0>*)<sym> = t598;

    // 0x141c63d6a: shr edi, 9
    *(bytes<0>*)<sym> = t599;

    // 0x141c63d6d: add edx, r11d
    *(bytes<0>*)<sym> = t600;

    // 0x141c63d70: lea r13d, [rdi + rdx*2]
    *(bytes<0>*)<sym> = t601;

    // 0x141c63d77: add esi, r11d
    *(bytes<0>*)<sym> = t600;

    // 0x141c63d7a: add esi, r12d
    *(bytes<0>*)<sym> = t602;

    // 0x141c63d85: and r12d, edi
    *(bytes<0>*)<sym> = t603;

    // 0x141c63d8b: and r10d, edi
    *(bytes<0>*)<sym> = t604;

    // 0x141c63d95: cmp ax, r14w
    *(bytes<0>*)<sym> = t605;

    // 0x141c63d9d: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = t606;

    // 0x141c63da0: add r13d, edi
    *(bytes<0>*)<sym> = t606;

    // 0x141c63da3: sub esi, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x141c63da8: shl esi, 0xa
    *(bytes<0>*)<sym> = t608;

    // 0x141c63dab: or esi, eax
    *(bytes<0>*)<sym> = t609;

    // 0x141c63dad: and edi, ebx
    *(bytes<0>*)<sym> = t610;

    // 0x141c63db5: mov dword ptr [rbp - 4], edi
    *(uint8_t*)0x7fff001fee2f = t611;
    *(uint8_t*)0x7fff001fee2e = t612;
    *(uint8_t*)0x7fff001fee2d = t613;
    *(uint8_t*)0x7fff001fee2c = t614;
    *(uint32_t*)0x7fff001fee2c = v5711;

    // 0x141c63dbe: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5571;

    // 0x141c63dca: mov dword ptr [rbp - 0x78], ebx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141c63dd0: shr ebx, 0x14
    *(bytes<0>*)<sym> = t615;

    // 0x141c63de0: mov dword ptr [rbp - 0xb4], r14d
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141c63dea: cmp word ptr [rbp - 0xc], r10w
    *(bytes<0>*)<sym> = t616;

    // 0x141c63df3: mov dword ptr [rbp - 0xc], r14d
    *(uint8_t*)0x7fff001fee24 = t617;
    *(uint32_t*)0x7fff001fee24 = t618;

    // 0x141c63df7: mov dword ptr [rbp - 0xac], r11d
    *(uint8_t*)0x7fff001fed84 = t619;
    *(uint32_t*)0x7fff001fed84 = t620;

    // 0x141c63dfe: add r9d, r11d
    *(bytes<0>*)<sym> = t600;

    // 0x141c63e04: test r9d, 0x3ff
    *(bytes<0>*)<sym> = t621;

    // 0x141c63e0f: mov dword ptr [rbp - 0xb0], r15d
    *(uint32_t*)0x7fff001fed80 = t622;

    // 0x141c63e16: and r15d, r11d
    *(bytes<0>*)<sym> = t623;

    // 0x141c63e19: or r15d, r14d
    *(bytes<0>*)<sym> = t624;

    // 0x141c63e1f: cmp word ptr [rbp - 8], r12w
    *(bytes<0>*)<sym> = t625;

    // 0x141c63e28: mov r14d, r9d
    *(bytes<0>*)<sym> = t626;

    // 0x141c63e2b: mov dword ptr [rbp - 0xa8], r9d
    *(uint32_t*)0x7fff001fed88 = t626;

    // 0x141c63e32: mov r11d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t597;

    // 0x141c63e36: add edx, r11d
    *(bytes<0>*)<sym> = t627;

    // 0x141c63e3c: test edx, 0x3ff
    *(bytes<0>*)<sym> = t628;

    // 0x141c63e46: add r15d, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x141c63e51: shr r10d, 9
    *(bytes<0>*)<sym> = t630;

    // 0x141c63e55: lea edi, [r10 + r8*2]
    *(bytes<0>*)<sym> = t631;

    // 0x141c63e5b: mov ebx, r9d
    *(bytes<0>*)<sym> = t632;

    // 0x141c63e5e: and ebx, r11d
    *(bytes<0>*)<sym> = t633;

    // 0x141c63e61: or ebx, r14d
    *(bytes<0>*)<sym> = t634;

    // 0x141c63e67: add eax, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x141c63e71: and edx, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x141c63e74: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = t637;
    *(uint8_t*)0x7fff001fed8e = t638;
    *(uint8_t*)0x7fff001fed8d = t639;
    *(uint8_t*)0x7fff001fed8c = t640;
    *(uint32_t*)0x7fff001fed8c = v6019;

    // 0x141c63e7d: and edx, r10d
    *(bytes<0>*)<sym> = t641;

    // 0x141c63e89: cmp word ptr [rbp - 4], r12w
    *(bytes<0>*)<sym> = t642;

    // 0x141c63e95: test r13d, 0x3ff
    *(bytes<0>*)<sym> = t643;

    // 0x141c63ea0: mov r11d, r12d
    *(bytes<0>*)<sym> = t644;

    // 0x141c63ea3: and r11d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t645;

    // 0x141c63ea7: or r11d, r10d
    *(bytes<0>*)<sym> = t646;

    // 0x141c63eb2: and esi, edi
    *(bytes<0>*)<sym> = t647;

    // 0x141c63eb4: sub eax, r11d
    *(bytes<0>*)<sym> = t648;

    // 0x141c63eb7: and r14d, eax
    *(bytes<0>*)<sym> = t649;

    // 0x141c63eba: mov dword ptr [rbp - 4], r14d
    *(uint8_t*)0x7fff001fee2f = t650;
    *(uint8_t*)0x7fff001fee2e = t651;
    *(uint8_t*)0x7fff001fee2d = t652;
    *(uint8_t*)0x7fff001fee2c = t653;
    *(uint32_t*)0x7fff001fee2c = v6125;

    // 0x141c63ebe: shl eax, 0x14
    *(bytes<0>*)<sym> = t654;

    // 0x141c63ec1: or esi, eax
    *(bytes<0>*)<sym> = t655;

    // 0x141c63eca: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141c63ed0: shr eax, 0x1e
    *(bytes<0>*)<sym> = t656;

    // 0x141c63eda: cmp word ptr [rbp - 0xb4], dx
    *(bytes<0>*)<sym> = t657;

    // 0x141c63ee5: mov r14d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t622;

    // 0x141c63ef3: mov r13d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t618;

    // 0x141c63efa: test r15d, 0x3ff
    *(bytes<0>*)<sym> = t641;

    // 0x141c63f12: cmp word ptr [rbp - 0x78], r13w
    *(bytes<0>*)<sym> = t658;

    // 0x141c63f1f: mov r15d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t626;

    // 0x141c63f29: add r8d, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x141c63f2c: test r8d, 0x3ff
    *(bytes<0>*)<sym> = t659;

    // 0x141c63f3e: shr edx, 9
    *(bytes<0>*)<sym> = t660;

    // 0x141c63f41: lea r8d, [rcx + rcx]
    *(bytes<0>*)<sym> = t661;

    // 0x141c63f56: cmp word ptr [rbp - 4], r13w
    *(bytes<0>*)<sym> = t662;

    // 0x141c63f66: test r11d, 0x3ff
    *(bytes<0>*)<sym> = t663;

    // 0x141c63f82: and esi, eax
    *(bytes<0>*)<sym> = t664;

    // 0x141c63f89: movzx eax, cl
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x141c63f8c: shl eax, 0x1e
    *(bytes<0>*)<sym> = t667;

    // 0x141c63f8f: or esi, eax
    *(bytes<0>*)<sym> = t668;

    // 0x141c63f9c: mov dword ptr [rax + rcx], esi
    *(uint8_t*)0x7fff001fecdb = t669;
    *(uint8_t*)0x7fff001fecda = t670;
    *(uint8_t*)0x7fff001fecd9 = t671;
    *(uint32_t*)0x7fff001fecd8 = v6461;

    // 0x141c6412a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee13 = v6474;
    *(uint8_t*)0x7fff001fee12 = v6475;
    *(uint8_t*)0x7fff001fee11 = v6476;
    *(uint64_t*)0x7fff001fee10 = v6894;

    // 0x141c64159: mov qword ptr [r12 + r13], rsi
    *(uint8_t*)0x7fff001fecdf = 0x72;
    *(uint8_t*)0x7fff001fecde = 0x4d;
    *(uint8_t*)0x7fff001fecdd = 0xaf;
    *(uint8_t*)0x7fff001fecdc = 0x81;
    *(uint8_t*)0x7fff001fecdb = 0x57;
    *(uint8_t*)0x7fff001fecda = 0x92;
    *(uint8_t*)0x7fff001fecd9 = 0x55;
    *(uint64_t*)0x7fff001fecd8 = v6615;

    // 0x141c64171: cmp r9, rax
    *(bytes<0>*)<sym> = 0xca78f42c0fb42ff2;

    // 0x141c64196: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7013;

    // 0x141c64218: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v7161;

    // 0x141c64222: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v7183;

    // 0x141c642b7: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v7212;

    // 0x141c642d8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7417;

    // 0x141c64378: mov edx, eax
    *(bytes<0>*)<sym> = t672;

    // 0x141c6437a: and edx, 0x69353786
    *(bytes<0>*)<sym> = t673;

    // 0x141c64380: add edx, edx
    *(bytes<0>*)<sym> = t674;

    // 0x141c643b0: and eax, 0x4c8a966
    *(bytes<0>*)<sym> = t675;

    // 0x141c643ba: cmp rcx, rsi
    *(bytes<0>*)<sym> = t676;

    // 0x141c643c0: or eax, edi
    *(bytes<0>*)<sym> = t677;

    // 0x141c643c2: cmp rsi, r13
    *(bytes<0>*)<sym> = t678;

    // 0x141c643cc: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fee40 = v7506;

    // 0x141c643cf: adc edx, 0
    *(bytes<0>*)<sym> = t679;

    // 0x141c643d2: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t680;
    *(uint8_t*)0x7fff001fee4e = t681;
    *(uint8_t*)0x7fff001fee4d = t682;
    *(uint8_t*)0x7fff001fee4c = t683;
    *(uint8_t*)0x7fff001fee4b = t684;
    *(uint8_t*)0x7fff001fee4a = t685;
    *(uint8_t*)0x7fff001fee49 = t686;
    *(uint64_t*)0x7fff001fee48 = v7606;

    // 0x141c643d9: sub edx, eax
    *(bytes<0>*)<sym> = t687;

    // 0x141c643db: add edx, 0xa6454b3
    *(bytes<0>*)<sym> = t688;

    // 0x141c64400: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t689;
    *(uint8_t*)0x7fff001fee76 = t690;
    *(uint8_t*)0x7fff001fee75 = t691;
    *(uint8_t*)0x7fff001fee74 = t692;
    *(uint8_t*)0x7fff001fee73 = t693;
    *(uint8_t*)0x7fff001fee72 = t694;
    *(uint8_t*)0x7fff001fee71 = t695;
    *(uint64_t*)0x7fff001fee70 = v7815;

    // 0x141c6443d: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t696;
    *(uint8_t*)0x7fff001fef2e = t697;
    *(uint8_t*)0x7fff001fef2d = t698;
    *(uint8_t*)0x7fff001fef2c = t699;
    *(uint8_t*)0x7fff001fef2b = t700;
    *(uint8_t*)0x7fff001fef2a = t701;
    *(uint8_t*)0x7fff001fef29 = t702;
    *(uint64_t*)0x7fff001fef28 = v7877;

    // 0x141c644a7: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7994;

    // 0x141c644b6: mov qword ptr [r12 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v8013;

    // 0x141c64509: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t703;
    *(uint8_t*)0x7fff001fefb6 = t704;
    *(uint8_t*)0x7fff001fefb5 = t705;
    *(uint8_t*)0x7fff001fefb4 = t706;
    *(uint8_t*)0x7fff001fefb3 = t707;
    *(uint8_t*)0x7fff001fefb2 = t708;
    *(uint8_t*)0x7fff001fefb1 = t709;
    *(uint64_t*)0x7fff001fefb0 = v8098;

    // 0x141c6457d: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8221;

    // 0x141c645b4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8275;

    // 0x141c645d7: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8302;

    // 0x141c6462c: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8405;

    // 0x142385d14: push rbp
    *(uint8_t*)0x7fff001fee37 = t710;
    *(uint8_t*)0x7fff001fee36 = t711;
    *(uint8_t*)0x7fff001fee35 = t712;
    *(uint8_t*)0x7fff001fee34 = t713;
    *(uint8_t*)0x7fff001fee33 = t714;
    *(uint8_t*)0x7fff001fee32 = t715;
    *(uint8_t*)0x7fff001fee31 = t716;
    *(uint64_t*)0x7fff001fee30 = v8580;

    // 0x142385d23: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xdf;
    *(uint8_t*)0x7fff001fedc6 = 0x7a;
    *(uint8_t*)0x7fff001fedc5 = 0xdf;
    *(uint8_t*)0x7fff001fedc4 = 0xd8;
    *(uint8_t*)0x7fff001fedc3 = 0x4a;
    *(uint8_t*)0x7fff001fedc2 = 0x64;
    *(uint8_t*)0x7fff001fedc1 = 0xfb;
    *(uint64_t*)0x7fff001fedc0 = v8607;

    // 0x142385d2c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t717;
    *(uint8_t*)0x7fff001fee06 = t718;
    *(uint8_t*)0x7fff001fee05 = t719;
    *(uint8_t*)0x7fff001fee04 = t720;
    *(uint8_t*)0x7fff001fee03 = t721;
    *(uint8_t*)0x7fff001fee02 = t722;
    *(uint8_t*)0x7fff001fee01 = t723;
    *(uint64_t*)0x7fff001fee00 = v8620;

    // 0x142385d35: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t724;
    *(uint8_t*)0x7fff001fed5e = t725;
    *(uint8_t*)0x7fff001fed5d = t726;
    *(uint8_t*)0x7fff001fed5c = t727;
    *(uint8_t*)0x7fff001fed5b = t728;
    *(uint8_t*)0x7fff001fed5a = t729;
    *(uint8_t*)0x7fff001fed59 = t730;
    *(uint64_t*)0x7fff001fed58 = v8633;

    // 0x142385d41: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v8646;

    // 0x142385d4d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t731;
    *(uint8_t*)0x7fff001fedce = t732;
    *(uint8_t*)0x7fff001fedcd = t733;
    *(uint8_t*)0x7fff001fedcc = t734;
    *(uint8_t*)0x7fff001fedcb = t735;
    *(uint8_t*)0x7fff001fedca = t736;
    *(uint8_t*)0x7fff001fedc9 = t737;
    *(uint64_t*)0x7fff001fedc8 = v8659;

    // 0x142385d73: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf5fc3e9c310eb486;

    // 0x142385dcb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t738;
    *(uint8_t*)0x7fff001fed56 = t739;
    *(uint8_t*)0x7fff001fed55 = t740;
    *(uint8_t*)0x7fff001fed54 = t741;
    *(uint8_t*)0x7fff001fed53 = t742;
    *(uint8_t*)0x7fff001fed52 = t743;
    *(uint8_t*)0x7fff001fed51 = t744;
    *(uint64_t*)0x7fff001fed50 = v8773;

    // 0x142385dda: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v8786;

    // 0x142385de9: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8799;

    // 0x142385df8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t745;
    *(uint8_t*)0x7fff001fed26 = t746;
    *(uint8_t*)0x7fff001fed25 = t747;
    *(uint8_t*)0x7fff001fed24 = t748;
    *(uint8_t*)0x7fff001fed23 = t749;
    *(uint8_t*)0x7fff001fed22 = t750;
    *(uint8_t*)0x7fff001fed21 = t751;
    *(uint64_t*)0x7fff001fed20 = v8812;

    // 0x142385e07: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t752;
    *(uint8_t*)0x7fff001fed1e = t753;
    *(uint8_t*)0x7fff001fed1d = t754;
    *(uint8_t*)0x7fff001fed1c = t755;
    *(uint8_t*)0x7fff001fed1b = t756;
    *(uint8_t*)0x7fff001fed1a = t757;
    *(uint8_t*)0x7fff001fed19 = t758;
    *(uint64_t*)0x7fff001fed18 = v8825;

    // 0x142385e16: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t759;
    *(uint8_t*)0x7fff001fed16 = t760;
    *(uint8_t*)0x7fff001fed15 = t761;
    *(uint8_t*)0x7fff001fed14 = t762;
    *(uint8_t*)0x7fff001fed13 = t763;
    *(uint8_t*)0x7fff001fed12 = t764;
    *(uint8_t*)0x7fff001fed11 = t765;
    *(uint64_t*)0x7fff001fed10 = v8838;

    // 0x142385e25: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t766;
    *(uint8_t*)0x7fff001fed0e = t767;
    *(uint8_t*)0x7fff001fed0d = t768;
    *(uint8_t*)0x7fff001fed0c = t769;
    *(uint8_t*)0x7fff001fed0b = t770;
    *(uint8_t*)0x7fff001fed0a = t771;
    *(uint8_t*)0x7fff001fed09 = t772;
    *(uint64_t*)0x7fff001fed08 = v8851;

    // 0x142385e34: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t773;
    *(uint8_t*)0x7fff001fecfe = t774;
    *(uint8_t*)0x7fff001fecfd = t775;
    *(uint8_t*)0x7fff001fecfc = t776;
    *(uint8_t*)0x7fff001fecfb = t777;
    *(uint8_t*)0x7fff001fecfa = t778;
    *(uint8_t*)0x7fff001fecf9 = t779;
    *(uint64_t*)0x7fff001fecf8 = v8864;

    // 0x142385e43: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xb4;
    *(uint8_t*)0x7fff001fed46 = 0xe8;
    *(uint8_t*)0x7fff001fed45 = 0xe4;
    *(uint8_t*)0x7fff001fed44 = 0x12;
    *(uint8_t*)0x7fff001fed43 = 0xbc;
    *(uint8_t*)0x7fff001fed42 = 0xa3;
    *(uint8_t*)0x7fff001fed41 = 0xfd;
    *(uint64_t*)0x7fff001fed40 = v8877;

    // 0x142385e52: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x91;
    *(uint8_t*)0x7fff001fed06 = 0x41;
    *(uint8_t*)0x7fff001fed05 = 0xf1;
    *(uint8_t*)0x7fff001fed04 = 0xcc;
    *(uint8_t*)0x7fff001fed03 = 0xc;
    *(uint8_t*)0x7fff001fed02 = 0x32;
    *(uint8_t*)0x7fff001fed01 = 0xe0;
    *(uint64_t*)0x7fff001fed00 = v8890;

    // 0x142385e61: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x1931e9c2;

    // 0x142385e6e: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001ff048 = v8765;

    // 0x142385eaa: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8976;

    // 0x142385ee9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9040;

    // 0x142385f28: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9104;

    // 0x142385f59: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v9160;

    // 0x142385f87: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v9220;

    // 0x142385fb5: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v9280;

    // 0x142386014: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xd18ef2ba1c83a0dd;

    // 0x14238601b: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14238602c: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xd18ef2ba1c83a0de;

    // 0x142386033: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v9416;

    // 0x142386068: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xa3176804fa53c66b;

    // 0x14238606f: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9485;

    // 0x142386083: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xa3176804fa53c66c;

    // 0x14238609d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v9515;

    // 0x1423860ae: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x71;
    *(uint8_t*)0x7fff001fedbe = 0x1c;
    *(uint8_t*)0x7fff001fedbd = 0xba;
    *(uint8_t*)0x7fff001fedbc = 0x87;
    *(uint8_t*)0x7fff001fedbb = 0xce;
    *(uint8_t*)0x7fff001fedba = 0xb6;
    *(uint8_t*)0x7fff001fedb9 = 0xe5;
    *(uint64_t*)0x7fff001fedb8 = v9119;

    // 0x1423860f3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9666;

    // 0x14238621f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xaf5a90d4e2bdc9d4;

    // 0x142386230: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10037;

    // 0x142386325: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10317;

    // 0x142386336: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v10339;

    // 0x14238634b: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v10368;

    // 0x142386366: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10401;

    // 0x14238637f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10418;

    // 0x142386398: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10435;

    // 0x1423863ad: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10450;

    // 0x1423863f9: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x7fff001fecf7 = 0xab;
    *(uint8_t*)0x7fff001fecf6 = 0x49;
    *(uint8_t*)0x7fff001fecf5 = 0x3;
    *(uint8_t*)0x7fff001fecf4 = 0x23;
    *(uint8_t*)0x7fff001fecf3 = 0xf8;
    *(uint8_t*)0x7fff001fecf2 = 0x6;
    *(uint8_t*)0x7fff001fecf1 = 0x84;
    *(uint64_t*)0x7fff001fecf0 = v10511;

    // 0x142386403: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v10524;

    // 0x142386439: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t780;
    *(uint8_t*)0x7fff001fede6 = t781;
    *(uint8_t*)0x7fff001fede5 = t782;
    *(uint8_t*)0x7fff001fede4 = t783;
    *(uint8_t*)0x7fff001fede3 = t784;
    *(uint8_t*)0x7fff001fede2 = t785;
    *(uint8_t*)0x7fff001fede1 = t786;
    *(uint64_t*)0x7fff001fede0 = v10595;

    // 0x1423864ea: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v7765;

    // 0x142386501: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10836;

    // 0x14238650c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xf3;
    *(uint8_t*)0x7fff001fed9e = 0xdf;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0x9f;
    *(uint8_t*)0x7fff001fed9b = 0xfa;
    *(uint8_t*)0x7fff001fed9a = 0x5d;
    *(uint8_t*)0x7fff001fed99 = 0xfb;
    *(uint64_t*)0x7fff001fed98 = v10853;

    // 0x142386524: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10697;

    // 0x14238655c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x48;
    *(uint8_t*)0x7fff001feda6 = 0xb5;
    *(uint8_t*)0x7fff001feda5 = 0xd5;
    *(uint8_t*)0x7fff001feda4 = 0xdb;
    *(uint8_t*)0x7fff001feda3 = 0xf;
    *(uint8_t*)0x7fff001feda2 = 0x9;
    *(uint8_t*)0x7fff001feda1 = 0xa6;
    *(uint64_t*)0x7fff001feda0 = v10958;

    // 0x142386594: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v11020;

    // 0x142386725: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xe8;
    *(uint8_t*)0x7fff001fedfe = 0x7a;
    *(uint8_t*)0x7fff001fedfd = 0x53;
    *(uint8_t*)0x7fff001fedfc = 0xc9;
    *(uint8_t*)0x7fff001fedfb = 0xc5;
    *(uint8_t*)0x7fff001fedfa = 0x3;
    *(uint8_t*)0x7fff001fedf9 = 0x8c;
    *(uint64_t*)0x7fff001fedf8 = v11516;

    // 0x142386757: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11574;

    // 0x142386780: cmp rsi, r9
    *(bytes<0>*)<sym> = v11605;

    // 0x142386789: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423867ec: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe8;
    *(uint8_t*)0x7fff001fee46 = 0x7a;
    *(uint8_t*)0x7fff001fee45 = 0x53;
    *(uint8_t*)0x7fff001fee44 = 0xc9;
    *(uint8_t*)0x7fff001fee43 = 0xc5;
    *(uint8_t*)0x7fff001fee42 = 0x3;
    *(uint8_t*)0x7fff001fee41 = 0x8c;
    *(uint64_t*)0x7fff001fee40 = v11516;

    // 0x1423867f0: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t787;
    *(uint8_t*)0x7fff001fee4e = t788;
    *(uint8_t*)0x7fff001fee4d = t789;
    *(uint8_t*)0x7fff001fee4c = t790;
    *(uint8_t*)0x7fff001fee4b = t791;
    *(uint8_t*)0x7fff001fee4a = t792;
    *(uint8_t*)0x7fff001fee49 = t793;
    *(uint64_t*)0x7fff001fee48 = v11772;

    // 0x14238681c: test r15, r15
    *(bytes<0>*)<sym> = v11309;

    // 0x142386823: and edi, r8d
    *(bytes<0>*)<sym> = t794;

    // 0x142386830: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11723;

    // 0x14238684b: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t795;
    *(uint8_t*)0x7fff001fee76 = t796;
    *(uint8_t*)0x7fff001fee75 = t797;
    *(uint8_t*)0x7fff001fee74 = t798;
    *(uint8_t*)0x7fff001fee73 = t799;
    *(uint8_t*)0x7fff001fee72 = t800;
    *(uint8_t*)0x7fff001fee71 = t801;
    *(uint64_t*)0x7fff001fee70 = v11898;

    // 0x142386887: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v11969;

    // 0x1423868a1: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v12004;

    // 0x1423868be: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12039;

    // 0x1423868ed: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12087;

    // 0x14238693b: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v12193;

    // 0x14238695b: mov qword ptr [r12 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v12228;

    // 0x14238697b: mov qword ptr [r12 + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v12263;

    // 0x14238699b: mov qword ptr [r12 + 0x150], rsi
    *(uint64_t*)0x7fff001fef90 = v12298;

    // 0x1423869b3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x4;
    *(uint8_t*)0x7fff001fee06 = 0x26;
    *(uint8_t*)0x7fff001fee05 = 0x20;
    *(uint8_t*)0x7fff001fee04 = 0x89;
    *(uint8_t*)0x7fff001fee03 = 0xe1;
    *(uint8_t*)0x7fff001fee02 = 0xef;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint64_t*)0x7fff001fee00 = v12319;

    // 0x1423869c5: sub qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x20;
    *(uint8_t*)0x7fff001fedd6 = 0x85;
    *(uint8_t*)0x7fff001fedd5 = 0x20;
    *(uint8_t*)0x7fff001fedd4 = 0x26;
    *(uint8_t*)0x7fff001fedd3 = 0x75;
    *(uint8_t*)0x7fff001fedd2 = 0x9a;
    *(uint8_t*)0x7fff001fedd1 = 0xc6;
    *(uint64_t*)0x7fff001fedd0 = 0x20852026759ac64f;

    // 0x1423869d0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xdf;
    *(uint8_t*)0x7fff001fee16 = 0x7a;
    *(uint8_t*)0x7fff001fee15 = 0xdf;
    *(uint8_t*)0x7fff001fee14 = 0xd9;
    *(uint8_t*)0x7fff001fee13 = 0x8a;
    *(uint8_t*)0x7fff001fee12 = 0x65;
    *(uint8_t*)0x7fff001fee11 = 0x39;
    *(uint64_t*)0x7fff001fee10 = v12370;

    // 0x142386a78: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12523;

    // 0x142386ab2: mov qword ptr [r12 + 0x158], rbx
    *(uint64_t*)0x7fff001fef98 = v12630;

    // 0x142386b0d: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t802;
    *(uint8_t*)0x7fff001fefb6 = t803;
    *(uint8_t*)0x7fff001fefb5 = t804;
    *(uint8_t*)0x7fff001fefb4 = t805;
    *(uint8_t*)0x7fff001fefb3 = t806;
    *(uint8_t*)0x7fff001fefb2 = t807;
    *(uint8_t*)0x7fff001fefb1 = t808;
    *(uint64_t*)0x7fff001fefb0 = v12745;

    // 0x142386b54: mov qword ptr [r12 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v12828;

    // 0x142386b84: mov qword ptr [r12 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v12887;

    // 0x142386baf: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v12930;

    // 0x142386bb7: mov qword ptr [r12 + 0x1b0], rbx
    *(uint64_t*)0x7fff001feff0 = v12776;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v13084;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t809;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff157 = v2644;
    *(uint8_t*)0x7fff001ff156 = v2645;
    *(uint8_t*)0x7fff001ff155 = v2646;
    *(uint8_t*)0x7fff001ff154 = v2647;
    *(uint8_t*)0x7fff001ff153 = v2648;
    *(uint8_t*)0x7fff001ff152 = v2649;
    *(uint8_t*)0x7fff001ff151 = v2650;
    *(uint8_t*)0x7fff001ff150 = v2651;
    *(uint8_t*)0x7fff001ff14f = v12754;
    *(uint8_t*)0x7fff001ff14e = v12755;
    *(uint8_t*)0x7fff001ff14d = v12756;
    *(uint8_t*)0x7fff001ff14c = v12757;
    *(uint8_t*)0x7fff001ff14b = v12758;
    *(uint8_t*)0x7fff001ff14a = v12759;
    *(uint8_t*)0x7fff001ff149 = v12760;
    *(uint128_t*)0x7fff001ff148 = v13170;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t810;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v2494;
    *(uint8_t*)0x7fff001ff0e6 = v2495;
    *(uint8_t*)0x7fff001ff0e5 = v2496;
    *(uint8_t*)0x7fff001ff0e4 = v2497;
    *(uint8_t*)0x7fff001ff0e3 = v2498;
    *(uint8_t*)0x7fff001ff0e2 = v2499;
    *(uint8_t*)0x7fff001ff0e1 = v2500;
    *(uint8_t*)0x7fff001ff0e0 = v2501;
    *(uint8_t*)0x7fff001ff0df = v2483;
    *(uint8_t*)0x7fff001ff0de = v2484;
    *(uint8_t*)0x7fff001ff0dd = v2485;
    *(uint8_t*)0x7fff001ff0dc = v2486;
    *(uint8_t*)0x7fff001ff0db = v2487;
    *(uint8_t*)0x7fff001ff0da = v2488;
    *(uint8_t*)0x7fff001ff0d9 = v2489;
    *(uint128_t*)0x7fff001ff0d8 = v13381;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t811;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0c7 = v7886;
    *(uint8_t*)0x7fff001ff0c6 = v7887;
    *(uint8_t*)0x7fff001ff0c5 = v7888;
    *(uint8_t*)0x7fff001ff0c4 = v7889;
    *(uint8_t*)0x7fff001ff0c3 = v7890;
    *(uint8_t*)0x7fff001ff0c2 = v7891;
    *(uint8_t*)0x7fff001ff0c1 = v7892;
    *(uint8_t*)0x7fff001ff0bf = v2431;
    *(uint8_t*)0x7fff001ff0be = v2432;
    *(uint8_t*)0x7fff001ff0bd = v2433;
    *(uint8_t*)0x7fff001ff0bc = v2434;
    *(uint8_t*)0x7fff001ff0bb = v2435;
    *(uint8_t*)0x7fff001ff0ba = v2436;
    *(uint8_t*)0x7fff001ff0b9 = v2437;
    *(uint128_t*)0x7fff001ff0b8 = v13442;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x1;
    *(uint8_t*)0x7fff001ff09b = 0x40;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x3d;
    *(uint128_t*)0x7fff001ff098 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x7f;
    *(uint8_t*)0x7fff001ff084 = 0xff;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x1f;
    *(uint8_t*)0x7fff001ff081 = 0xf0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x2;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t812;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2143;
    *(uint8_t*)0x7fff001ff016 = v2144;
    *(uint8_t*)0x7fff001ff015 = v2145;
    *(uint8_t*)0x7fff001ff014 = v2146;
    *(uint8_t*)0x7fff001ff013 = v2147;
    *(uint8_t*)0x7fff001ff012 = v2148;
    *(uint8_t*)0x7fff001ff011 = v2149;
    *(uint8_t*)0x7fff001ff010 = v2150;
    *(uint8_t*)0x7fff001ff00f = v11907;
    *(uint8_t*)0x7fff001ff00e = v11908;
    *(uint8_t*)0x7fff001ff00d = v11909;
    *(uint8_t*)0x7fff001ff00c = v11910;
    *(uint8_t*)0x7fff001ff00b = v11911;
    *(uint8_t*)0x7fff001ff00a = v11912;
    *(uint8_t*)0x7fff001ff009 = v11913;
    *(uint128_t*)0x7fff001ff008 = v13773;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t813;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v11794;
    *(uint8_t*)0x7fff001fefe6 = v11795;
    *(uint8_t*)0x7fff001fefe5 = v11796;
    *(uint8_t*)0x7fff001fefe4 = v11797;
    *(uint8_t*)0x7fff001fefe3 = v11798;
    *(uint8_t*)0x7fff001fefe2 = v11799;
    *(uint8_t*)0x7fff001fefe1 = v11800;
    *(uint8_t*)0x7fff001fefdf = v11783;
    *(uint8_t*)0x7fff001fefde = v11784;
    *(uint8_t*)0x7fff001fefdd = v11785;
    *(uint8_t*)0x7fff001fefdc = v11786;
    *(uint8_t*)0x7fff001fefdb = v11787;
    *(uint8_t*)0x7fff001fefda = v11788;
    *(uint8_t*)0x7fff001fefd9 = v11789;
    *(uint128_t*)0x7fff001fefd8 = v13864;

    // 0x1400be5c5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fefd8 = v13919;

    // 0x1400be5d3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff178 = v13938;

    // 0x1400be5e5: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001ff180 = v13951;

    // 0x1400be5fa: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001ff188 = v13966;

    // 0x1408731aa: push rbp
    *(uint8_t*)0x7fff001fefc7 = t814;
    *(uint8_t*)0x7fff001fefc6 = t815;
    *(uint8_t*)0x7fff001fefc5 = t816;
    *(uint8_t*)0x7fff001fefc4 = t817;
    *(uint8_t*)0x7fff001fefc3 = t818;
    *(uint8_t*)0x7fff001fefc2 = t819;
    *(uint8_t*)0x7fff001fefc1 = t820;
    *(uint64_t*)0x7fff001fefc0 = v13080;

    // 0x14087327e: mov qword ptr [rsp + 0x28], r11
    *(uint64_t*)0x7fff001fef08 = v14035;

    // 0x1408732f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa26a58d0bff58e;

    // 0x14087330e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe059b6fd25d7896f;

    // 0x140873314: mov qword ptr [rsp + 0xc0], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v14418;

    // 0x140873328: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe059b6fd25d78970;

    // 0x140873338: mov qword ptr [rsp + 0x50], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14461;

    // 0x14087340c: mov qword ptr [rsp + 0x68], r14
    *(uint8_t*)0x7fff001fef4f = 0x9e;
    *(uint8_t*)0x7fff001fef4e = 0x27;
    *(uint8_t*)0x7fff001fef4d = 0x8c;
    *(uint8_t*)0x7fff001fef4c = 0xed;
    *(uint8_t*)0x7fff001fef4b = 0xfa;
    *(uint8_t*)0x7fff001fef4a = 0xaf;
    *(uint8_t*)0x7fff001fef49 = 0x2f;
    *(uint64_t*)0x7fff001fef48 = v14547;

    // 0x140873445: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7b540b84724b1de3;

    // 0x14087347a: mov qword ptr [rsp + 0xb8], r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v14831;

    // 0x14087348d: mov qword ptr [rsp + 0xd0], rcx
    *(uint8_t*)0x7fff001fefb7 = 0xcf;
    *(uint8_t*)0x7fff001fefb6 = 0x89;
    *(uint8_t*)0x7fff001fefb5 = 0x86;
    *(uint8_t*)0x7fff001fefb4 = 0x21;
    *(uint8_t*)0x7fff001fefb3 = 0xa9;
    *(uint8_t*)0x7fff001fefb2 = 0xc2;
    *(uint8_t*)0x7fff001fefb1 = 0xf7;
    *(uint64_t*)0x7fff001fefb0 = v14856;

    // 0x14087349c: mov qword ptr [rsp + 0xd8], r11
    *(uint8_t*)0x7fff001fefbf = 0xe8;
    *(uint8_t*)0x7fff001fefbe = 0xd9;
    *(uint8_t*)0x7fff001fefbd = 0x4b;
    *(uint8_t*)0x7fff001fefbc = 0x38;
    *(uint8_t*)0x7fff001fefbb = 0x87;
    *(uint8_t*)0x7fff001fefba = 0xcb;
    *(uint8_t*)0x7fff001fefb9 = 0x82;
    *(uint64_t*)0x7fff001fefb8 = v14873;

    // 0x1408734c1: mov dword ptr [rsp + 0x3c], ecx
    *(uint8_t*)0x7fff001fef1f = 0x2;
    *(uint8_t*)0x7fff001fef1e = 0xa7;
    *(uint8_t*)0x7fff001fef1d = 0xb;
    *(uint8_t*)0x7fff001fef1c = 0xdc;
    *(uint32_t*)0x7fff001fef1c = 0x2a70bdc;

    // 0x1408734ca: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v14939;

    // 0x1408734d4: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v14964;

    // 0x1408734fc: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc4347ce5470a885d;

    // 0x140873502: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v15018;

    // 0x140873513: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc4347ce5470a885e;

    // 0x140873516: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fef17 = 0x16;
    *(uint8_t*)0x7fff001fef16 = 0x69;
    *(uint8_t*)0x7fff001fef15 = 0xae;
    *(uint8_t*)0x7fff001fef14 = 0xdf;
    *(uint8_t*)0x7fff001fef13 = 0x73;
    *(uint8_t*)0x7fff001fef12 = 0xca;
    *(uint8_t*)0x7fff001fef11 = 0x79;
    *(uint64_t*)0x7fff001fef10 = v14452;

    // 0x14087358f: mov qword ptr [rsp + 0xa8], rcx
    *(uint8_t*)0x7fff001fef8f = 0x7c;
    *(uint8_t*)0x7fff001fef8e = 0xeb;
    *(uint8_t*)0x7fff001fef8d = 0x2c;
    *(uint8_t*)0x7fff001fef8c = 0x4;
    *(uint8_t*)0x7fff001fef8b = 0x1e;
    *(uint8_t*)0x7fff001fef8a = 0x89;
    *(uint8_t*)0x7fff001fef89 = 0xdc;
    *(uint64_t*)0x7fff001fef88 = v15174;

    // 0x1408735d6: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fef97 = 0xe6;
    *(uint8_t*)0x7fff001fef96 = 0x88;
    *(uint8_t*)0x7fff001fef95 = 0x15;
    *(uint8_t*)0x7fff001fef94 = 0xd2;
    *(uint8_t*)0x7fff001fef93 = 0xe9;
    *(uint8_t*)0x7fff001fef92 = 0x6a;
    *(uint8_t*)0x7fff001fef91 = 0x23;
    *(uint64_t*)0x7fff001fef90 = v15254;

    // 0x14087361d: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001fef87 = 0x3e;
    *(uint8_t*)0x7fff001fef86 = 0x8e;
    *(uint8_t*)0x7fff001fef85 = 0x9f;
    *(uint8_t*)0x7fff001fef84 = 0xf8;
    *(uint8_t*)0x7fff001fef83 = 0xcc;
    *(uint8_t*)0x7fff001fef82 = 0x37;
    *(uint8_t*)0x7fff001fef81 = 0xbb;
    *(uint64_t*)0x7fff001fef80 = v15334;

    // 0x14087362b: mov dword ptr [rsp + 0x18], ebp
    *(uint32_t*)0x7fff001feef8 = 0x0;

    // 0x14087362f: mov qword ptr [rsp + 0x10], rbx
    *(uint64_t*)0x7fff001feef0 = v14999;

    // 0x140873638: mov qword ptr [rsp + 0x20], rdi
    *(uint64_t*)0x7fff001fef00 = v15381;

    // 0x14087364d: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15404;

    // 0x140873694: mov qword ptr [rsp + 0xc8], r9
    *(uint8_t*)0x7fff001fefaf = 0x9f;
    *(uint8_t*)0x7fff001fefae = 0x72;
    *(uint8_t*)0x7fff001fefad = 0x3f;
    *(uint8_t*)0x7fff001fefac = 0x95;
    *(uint8_t*)0x7fff001fefab = 0x5d;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0xc6;
    *(uint64_t*)0x7fff001fefa8 = v15495;

    // 0x1408736cf: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v15560;

    // 0x1408736e2: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001fef5f = 0xb7;
    *(uint8_t*)0x7fff001fef5e = 0x13;
    *(uint8_t*)0x7fff001fef5d = 0xb4;
    *(uint8_t*)0x7fff001fef5c = 0x25;
    *(uint8_t*)0x7fff001fef5b = 0xff;
    *(uint8_t*)0x7fff001fef5a = 0x72;
    *(uint8_t*)0x7fff001fef59 = 0xdd;
    *(uint64_t*)0x7fff001fef58 = v15553;

    // 0x1408736f4: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001feee8 = v15600;

    // 0x140873715: mov qword ptr [rsp + 0x40], rdi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v15638;

    // 0x14087373e: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v15688;

    // 0x1408737d2: mov qword ptr [rsp + 0x90], r8
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v15739;

    // 0x14087386a: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001feee3 = 0xbf;
    *(uint8_t*)0x7fff001feee2 = 0xef;
    *(uint8_t*)0x7fff001feee1 = 0x17;
    *(uint32_t*)0x7fff001feee0 = 0xbfef17c3;

    // 0x1408738a1: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001feeff = 0x5a;
    *(uint8_t*)0x7fff001feefe = 0xa7;
    *(uint8_t*)0x7fff001feefd = 0xd2;
    *(uint8_t*)0x7fff001feefc = 0xe9;
    *(uint8_t*)0x7fff001feefb = 0xb1;
    *(uint8_t*)0x7fff001feefa = 0x70;
    *(uint8_t*)0x7fff001feef9 = 0x79;
    *(uint64_t*)0x7fff001feef8 = v16134;

    // 0x14087391b: mov qword ptr [rsp + 0x70], rdi
    *(uint8_t*)0x7fff001fef57 = 0x3f;
    *(uint8_t*)0x7fff001fef56 = 0xb5;
    *(uint8_t*)0x7fff001fef55 = 0x2b;
    *(uint8_t*)0x7fff001fef54 = 0x41;
    *(uint8_t*)0x7fff001fef53 = 0x21;
    *(uint8_t*)0x7fff001fef52 = 0xf8;
    *(uint8_t*)0x7fff001fef51 = 0xbb;
    *(uint64_t*)0x7fff001fef50 = v16235;

    // 0x140873942: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fef07 = 0x20;
    *(uint8_t*)0x7fff001fef06 = 0xec;
    *(uint8_t*)0x7fff001fef05 = 0x2a;
    *(uint8_t*)0x7fff001fef04 = 0x4c;
    *(uint8_t*)0x7fff001fef03 = 0x24;
    *(uint8_t*)0x7fff001fef02 = 0xea;
    *(uint8_t*)0x7fff001fef01 = 0xfc;
    *(uint64_t*)0x7fff001fef00 = v16298;

    // 0x14087394f: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x40;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x3d;
    *(uint64_t*)0x7fff001feef0 = v16317;

    // 0x14087395c: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001fef67 = t821;
    *(uint8_t*)0x7fff001fef66 = t822;
    *(uint8_t*)0x7fff001fef65 = t823;
    *(uint8_t*)0x7fff001fef64 = t824;
    *(uint8_t*)0x7fff001fef63 = t825;
    *(uint8_t*)0x7fff001fef62 = t826;
    *(uint8_t*)0x7fff001fef61 = t827;
    *(uint64_t*)0x7fff001fef60 = v16330;

    // 0x14087396c: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v16343;

    // 0x140873981: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fefdf = 0x20;
    *(uint8_t*)0x7fff001fefde = 0xec;
    *(uint8_t*)0x7fff001fefdd = 0x2a;
    *(uint8_t*)0x7fff001fefdc = 0x4c;
    *(uint8_t*)0x7fff001fefdb = 0x24;
    *(uint8_t*)0x7fff001fefda = 0xea;
    *(uint8_t*)0x7fff001fefd9 = 0xfc;
    *(uint64_t*)0x7fff001fefd8 = v16298;

    // 0x140873985: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fefe7 = t828;
    *(uint8_t*)0x7fff001fefe6 = t829;
    *(uint8_t*)0x7fff001fefe5 = t830;
    *(uint8_t*)0x7fff001fefe4 = t831;
    *(uint8_t*)0x7fff001fefe3 = t832;
    *(uint8_t*)0x7fff001fefe2 = t833;
    *(uint8_t*)0x7fff001fefe1 = t834;
    *(uint64_t*)0x7fff001fefe0 = v16286;

    // 0x140873a0f: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001ff0c7 = t835;
    *(uint8_t*)0x7fff001ff0c6 = t836;
    *(uint8_t*)0x7fff001ff0c5 = t837;
    *(uint8_t*)0x7fff001ff0c4 = t838;
    *(uint8_t*)0x7fff001ff0c3 = t839;
    *(uint8_t*)0x7fff001ff0c2 = t840;
    *(uint8_t*)0x7fff001ff0c1 = t841;
    *(uint64_t*)0x7fff001ff0c0 = v16508;

    // 0x140873a81: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v16603;

    // 0x140873a97: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v16679;

    // 0x140873aef: mov qword ptr [r12 + 0xf8], r14
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint64_t*)0x7fff001ff0d0 = v16779;

    // 0x140873b1d: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v16844;

    // 0x140873baa: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint64_t*)0x7fff001ff100 = v16922;

    // 0x140873bb2: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v16948;

    // 0x140873bf1: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint64_t*)0x7fff001ff130 = v17057;

    // 0x140873c4d: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001ff14f = t842;
    *(uint8_t*)0x7fff001ff14e = t843;
    *(uint8_t*)0x7fff001ff14d = t844;
    *(uint8_t*)0x7fff001ff14c = t845;
    *(uint8_t*)0x7fff001ff14b = t846;
    *(uint8_t*)0x7fff001ff14a = t847;
    *(uint8_t*)0x7fff001ff149 = t848;
    *(uint64_t*)0x7fff001ff148 = v17170;

    // 0x140873cfe: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff177 = 0xe7;
    *(uint8_t*)0x7fff001ff176 = 0xe;
    *(uint8_t*)0x7fff001ff175 = 0x3c;
    *(uint8_t*)0x7fff001ff174 = 0x22;
    *(uint8_t*)0x7fff001ff173 = 0x44;
    *(uint8_t*)0x7fff001ff172 = 0xe9;
    *(uint8_t*)0x7fff001ff171 = 0xf;
    *(uint64_t*)0x7fff001ff170 = v17378;

    // 0x140873d58: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff17f = 0x9e;
    *(uint8_t*)0x7fff001ff17e = 0x27;
    *(uint8_t*)0x7fff001ff17d = 0x8c;
    *(uint8_t*)0x7fff001ff17c = 0xed;
    *(uint8_t*)0x7fff001ff17b = 0xfa;
    *(uint8_t*)0x7fff001ff17a = 0xaf;
    *(uint8_t*)0x7fff001ff179 = 0x2f;
    *(uint64_t*)0x7fff001ff178 = v17471;

    // 0x140873d7c: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff187 = 0xcf;
    *(uint8_t*)0x7fff001ff186 = 0x89;
    *(uint8_t*)0x7fff001ff185 = 0x86;
    *(uint8_t*)0x7fff001ff184 = 0x21;
    *(uint8_t*)0x7fff001ff183 = 0xa9;
    *(uint8_t*)0x7fff001ff182 = 0xc2;
    *(uint8_t*)0x7fff001ff181 = 0xf7;
    *(uint64_t*)0x7fff001ff180 = v17506;

    // 0x140873dd8: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001ff18f = 0x48;
    *(uint8_t*)0x7fff001ff18e = 0x16;
    *(uint8_t*)0x7fff001ff18d = 0x87;
    *(uint8_t*)0x7fff001ff18c = 0xe9;
    *(uint8_t*)0x7fff001ff18b = 0xa3;
    *(uint8_t*)0x7fff001ff18a = 0x62;
    *(uint8_t*)0x7fff001ff189 = 0x23;
    *(uint64_t*)0x7fff001ff188 = v17603;

    // 0x140436a0b: call 0x14038d18e
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x40;
    *(uint8_t*)0x7fff001fefd2 = 0x43;
    *(uint8_t*)0x7fff001fefd1 = 0x6a;
    *(uint64_t*)0x7fff001fefd0 = 0x140436a10;
```
