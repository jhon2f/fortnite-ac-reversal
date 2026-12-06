# Devirtualized pseudocode — chain bdll_1803b123b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b123b` |
| seed | `0x10d21539e93ca805` |
| insns_emulated | `3497` |
| expected_insns | `965` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efab0cd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 976 |
| raw mem_writes | 6041 |
| stmts after lifting | 2303 |
| constant-only writes before fold | 1141 |
| constant-only writes after fold  | 1141 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 622 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.30 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x4
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efab0cf
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2792)
    t2 = (v2828 - v2809)
    t3 = (v2838 + v2830)
    t4 = (v2809 + v2792)
    t5 = (v3421 + v3510)
    t6 = zext<?>(v3739)
    t7 = zext<?>(v3742)
    t8 = zext<?>(v3750)
    t9 = zext<?>(v3755)
   t10 = (v3763 >> 0x1d)
   t11 = zext<?>(v3774)
   t12 = zext<?>(v3777)
   t13 = zext<?>(v3793)
   t14 = (v3794 << 0x1d)
   t15 = (v3756 | v3804)
   t16 = zext<?>(v3818)
   t17 = (v3826 >> 0x3a)
   t18 = concat(extract<63:8>(v3828), (extract<7:0>(v3828) + zext<?>(v3837)))
   t19 = zext<?>(v3852)
   t20 = (v3853 << 0x3a)
   t21 = (v3811 & v3862)
   t22 = (v3864 - v3871)
   t23 = (v3873 + v3855)
   t24 = zext<?>(v3895)
   t25 = zext<?>(v3898)
   t26 = zext<?>(v3906)
   t27 = (v3914 >> 0x17)
   t28 = zext<?>(v3923)
   t29 = zext<?>(v3926)
   t30 = zext<?>(v3942)
   t31 = zext<?>(v3951)
   t32 = (v3943 << 0x17)
   t33 = (v3907 | v3959)
   t34 = (v3973 >> 0x2e)
   t35 = zext<?>(v3990)
   t36 = (v4006 & v3966)
   t37 = (v3991 << 0x2e)
   t38 = (v4008 | v4015)
   t39 = (v4031 - v4022)
   t40 = (v4056 - v4022)
   t41 = (v4058 + v4047)
   t42 = (v4090 + v4082)
   t43 = (v4442 ^ v4440)
   t44 = (v4444 * v4440)
   t45 = (v4455 >> 0x3c)
   t46 = (v4464 >> 0x20)
   t47 = (v4466 >> (zext<64>(extract<7:0>(v4457)) & 0x3f))
   t48 = (v4482 ^ v4480)
   t49 = (v4484 * v4480)
   t50 = (v4495 >> 0x3c)
   t51 = (v4504 >> 0x20)
   t52 = (v4506 >> (zext<64>(extract<7:0>(v4497)) & 0x3f))
   t53 = (v4473 ^ v4451)
   t54 = (v4520 * v4440)
   t55 = (v4513 ^ v4491)
   t56 = (v4531 * v4480)
   t57 = (v4527 ^ v4538)
   t58 = (v4549 ^ v4542)
   t59 = (v4560 ^ v4558)
   t60 = (v4562 * v4558)
   t61 = (v4573 >> 0x3c)
   t62 = (v4582 >> 0x20)
   t63 = (v4584 >> (zext<64>(extract<7:0>(v4575)) & 0x3f))
   t64 = (v4591 ^ v4569)
   t65 = (v4598 * v4558)
   t66 = (v4605 ^ v4538)
   t67 = (v4616 ^ v4609)
   t68 = (v4627 ^ v4625)
   t69 = (v4629 * v4625)
   t70 = (v4640 >> 0x3c)
   t71 = (v4649 >> 0x20)
   t72 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
   t73 = (v4618 | v4551)
   t74 = (v4658 ^ v4636)
   t75 = (v4672 * v4625)
   t76 = (v4679 ^ v4538)
   t77 = (v4690 ^ v4683)
   t78 = (v4692 | v4665)
   t79 = concat(0x0, ((v4756 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4762)
   t81 = (v4785 ^ v4783)
   t82 = (v4787 * v4783)
   t83 = (v4798 >> 0x3c)
   t84 = (v4807 >> 0x20)
   t85 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
   t86 = (v4816 ^ v4794)
   t87 = (v4823 * v4783)
   t88 = (v4830 ^ v4538)
   t89 = (v4860 - v4852)
   t90 = (v4870 + v4862)
   t91 = (v4872 * v4770)
   t92 = (v4888 ^ v4884)
   t93 = (v4890 * v4884)
   t94 = (v4901 >> 0x3c)
   t95 = (v4910 >> 0x20)
   t96 = (v4912 >> (zext<64>(extract<7:0>(v4903)) & 0x3f))
   t97 = (v4880 + v4852)
   t98 = (v4919 ^ v4897)
   t99 = (v4934 * v4884)
  t100 = (v4947 ^ v4945)
  t101 = (v4949 * v4945)
  t102 = (v4960 >> 0x3c)
  t103 = (v4969 >> 0x20)
  t104 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
  t105 = (v4978 ^ v4956)
  t106 = (v4985 * v4945)
  t107 = (v4992 ^ v4941)
  t108 = (v5003 ^ v4996)
  t109 = (v5014 ^ v5012)
  t110 = (v5016 * v5012)
  t111 = (v5027 >> 0x3c)
  t112 = (v5036 >> 0x20)
  t113 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
  t114 = (v5045 ^ v5023)
  t115 = (v5052 * v5012)
  t116 = (v5059 ^ v4941)
  t117 = (v5072 ^ v5070)
  t118 = (v5076 * v5070)
  t119 = (v5087 >> 0x3c)
  t120 = (v5096 >> 0x20)
  t121 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
  t122 = (v5112 ^ v5063)
  t123 = (v5114 | v5005)
  t124 = (v5105 ^ v5083)
  t125 = (v5128 * v5070)
  t126 = (v5135 ^ v4941)
  t127 = (v5146 ^ v5139)
  t128 = (v5164 - v4926)
  t129 = (v5148 | v5121)
  t130 = concat(0x0, ((v5203 == 1) ? 0x1 : 0x0))
  t131 = (v5211 ^ v5209)
  t132 = (v5213 * v5209)
  t133 = (v5224 >> 0x3c)
  t134 = (v5233 >> 0x20)
  t135 = (v5235 >> (zext<64>(extract<7:0>(v5226)) & 0x3f))
  t136 = (v5242 ^ v5220)
  t137 = (v5269 * v5209)
  t138 = (v5276 ^ v4941)
  t139 = (v5298 - v4926)
  t140 = (v5358 + v5308)
  t141 = (v5538 - v5530)
  t142 = (v5725 - v4926)
  t143 = (v5759 + v5751)
  t144 = (v5530 + v3330)
  t145 = (v5777 + v5785)
  t146 = (v5824 - v5831)
  t147 = (v5841 + v5833)
  t148 = (v5851 | v4734)
  t149 = (v5843 * v5853)
  t150 = (v5831 + v5860)
  t151 = (v5876 - v5866)
  t152 = (v5891 + v5883)
  t153 = (v5916 - v5866)
  t154 = (v5939 + v5931)
  t155 = -(v5979)
  t156 = (v6022 ^ v3408)
  t157 = (v6037 - v6030)
  t158 = -(v6055)
  t159 = (v6065 * v5864)
  t160 = (v6039 - v6077)
  t161 = (v6095 - v6055)
  t162 = (v6097 - v6073)
  t163 = (v6115 - v6073)
  t164 = (v6073 + v6055)
  t165 = (v6093 + v6225)
  t166 = (v6256 + v6254)
  t167 = (v6272 + v6254)
  t168 = (v6288 * v5864)
  t169 = (v6305 - v6301)
  t170 = (v6321 + v6313)
  t171 = (v6280 - v6301)
  t172 = (v6374 - v6301)
  t173 = (v6390 + v6301)
  t174 = (v6464 - v6466)
  t175 = (v6487 * v6468)
  t176 = (v6466 + v6489)
  t177 = zext<?>(v6516)
  t178 = zext<?>(v6519)
  t179 = zext<?>(v6527)
  t180 = zext<?>(v6536)
  t181 = zext<?>(v6541)
  t182 = zext<?>(v6549)
  t183 = zext<?>(v6558)
  t184 = zext<?>(v6561)
  t185 = zext<?>(v6570)
  t186 = (v6580 >> 0x1d)
  t187 = (v6589 >> 0x1c)
  t188 = zext<?>(v6598)
  t189 = concat(0x0, ((v6615 == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, (((~(v6632) & ~(v6636)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6640)
  t192 = zext<?>(v6651)
  t193 = zext<?>(v6656)
  t194 = zext<?>(v6664)
  t195 = zext<?>(v6673)
  t196 = zext<?>(v6682)
  t197 = (v6674 << 0x1d)
  t198 = (v6571 | v6690)
  t199 = (v6704 >> 0x3a)
  t200 = (v6514 >> 0x39)
  t201 = concat(extract<63:8>(v6713), (extract<7:0>(v6713) & 0x11))
  t202 = concat(0x1f7e70, ((v6729 == 1) ? 0x1 : 0x0))
  t203 = concat(extract<63:8>(v6641), ((v6742 == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, (((v6615 == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)))
  t205 = concat(0x0, ((((v6615 == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | ((v6729 == 1) ? 0x1 : 0x0)))
  t206 = concat(extract<63:8>(v6770), (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v6820)
  t208 = zext<?>(v6828)
  t209 = concat(extract<63:8>(v6657), ((v6842 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, ((((~(v6632) & ~(v6636)) == 1) ? 0x1 : 0x0) & ((v6842 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, (((((~(v6632) & ~(v6636)) == 1) ? 0x1 : 0x0) & ((v6842 == 1) ? 0x1 : 0x0)) | (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, ((((((~(v6632) & ~(v6636)) == 1) ? 0x1 : 0x0) & ((v6842 == 1) ? 0x1 : 0x0)) | (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6713) & 0x11)))
  t213 = concat(0x0, (((((v6615 == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | ((v6729 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6706)))
  t214 = concat(0x0, ((((((v6615 == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | ((v6729 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6706)) - ((((((~(v6632) & ~(v6636)) == 1) ? 0x1 : 0x0) & ((v6842 == 1) ? 0x1 : 0x0)) | (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6713) & 0x11))))
  t215 = (v6697 & v6884)
  t216 = concat(0x0, (((((((v6615 == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | ((v6729 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6706)) - ((((((~(v6632) & ~(v6636)) == 1) ? 0x1 : 0x0) & ((v6842 == 1) ? 0x1 : 0x0)) | (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6713) & 0x11))) + 0x28))
  t217 = zext<?>(v6902)
  t218 = (v6903 << 0x3a)
  t219 = (v6886 | v6905)
  t220 = (v6919 * v6912)
  t221 = (v6912 - v6925)
  t222 = (v6921 - v6925)
  t223 = (v6995 - v6987)
  t224 = -(v7019)
  t225 = (v7289 * v7123)
  t226 = (v7279 - v7297)
  t227 = (v7309 + v7301)
  t228 = (v7331 + v7323)
  t229 = (v7353 + v7345)
  t230 = (v7399 * 0x60891e0bab7190be)
  t231 = (v7406 + v6345)
  t232 = (v7502 - v7500)
  t233 = (v7512 + v7504)
  t234 = (v7514 * v4763)
  t235 = (v7522 + v7500)
  t236 = (v7534 - v7526)
  t237 = (v7544 + v7536)
  t238 = (v7560 + v7526)
  t239 = (v7570 - v7562)
  t240 = (v7526 + v7558)
  t241 = (v7596 + v7588)
  t242 = (v7666 + v7658)
  t243 = (v7680 + v7297)
  t244 = (v7728 + v7720)
  t245 = (v7730 + v5801)
  t246 = (v7964 * v7962)
  t247 = (v7970 >> 0x20)
  t248 = (v7979 >> 0x3c)
  t249 = (v7972 >> (zext<64>(extract<7:0>(v7981)) & 0x3f))
  t250 = (v7966 ^ v7988)
  t251 = (v8028 * v7962)
  t252 = (v8035 ^ v7802)
  t253 = (v8090 * v8039)
  t254 = (v8107 ^ v8092)
  t255 = zext<?>(v8118)
  t256 = (v8128 * v8039)
  t257 = (v8134 ^ v8130)
  t258 = (((v8162 | v8166) == 1) ? v8080 : v8152)
  t259 = (((~(v8183) & ~(v8187)) == 1) ? v8136 : v8179)
  t260 = (v8191 * v8039)
  t261 = (v8197 ^ v7802)
  t262 = (v8210 ^ v8193)
  t263 = (v8224 * v8039)
  t264 = (v8230 - v8226)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2054)
  t308 = extract<55:48>(v2054)
  t309 = extract<47:40>(v2054)
  t310 = extract<39:32>(v2054)
  t311 = extract<31:24>(v2054)
  t312 = extract<23:16>(v2054)
  t313 = extract<15:8>(v2054)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2247)
  t322 = extract<55:48>(v2247)
  t323 = extract<47:40>(v2247)
  t324 = extract<39:32>(v2247)
  t325 = extract<31:24>(v2247)
  t326 = extract<23:16>(v2247)
  t327 = extract<15:8>(v2247)
  t328 = extract<63:56>(v2058)
  t329 = extract<55:48>(v2058)
  t330 = extract<47:40>(v2058)
  t331 = extract<39:32>(v2058)
  t332 = extract<31:24>(v2058)
  t333 = extract<23:16>(v2058)
  t334 = extract<15:8>(v2058)
  t335 = extract<63:56>(v2053)
  t336 = extract<55:48>(v2053)
  t337 = extract<47:40>(v2053)
  t338 = extract<39:32>(v2053)
  t339 = extract<31:24>(v2053)
  t340 = extract<23:16>(v2053)
  t341 = extract<15:8>(v2053)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v3343)
  t350 = extract<55:48>(v3343)
  t351 = extract<47:40>(v3343)
  t352 = extract<39:32>(v3343)
  t353 = extract<31:24>(v3343)
  t354 = extract<23:16>(v3343)
  t355 = extract<15:8>(v3343)
  t356 = extract<63:56>(v3356)
  t357 = extract<55:48>(v3356)
  t358 = extract<47:40>(v3356)
  t359 = extract<39:32>(v3356)
  t360 = extract<31:24>(v3356)
  t361 = extract<23:16>(v3356)
  t362 = extract<15:8>(v3356)
  t363 = extract<63:56>(v3369)
  t364 = extract<55:48>(v3369)
  t365 = extract<47:40>(v3369)
  t366 = extract<39:32>(v3369)
  t367 = extract<31:24>(v3369)
  t368 = extract<23:16>(v3369)
  t369 = extract<15:8>(v3369)
  t370 = extract<63:56>(v3382)
  t371 = extract<55:48>(v3382)
  t372 = extract<47:40>(v3382)
  t373 = extract<39:32>(v3382)
  t374 = extract<31:24>(v3382)
  t375 = extract<23:16>(v3382)
  t376 = extract<15:8>(v3382)
  t377 = extract<63:56>(v3395)
  t378 = extract<55:48>(v3395)
  t379 = extract<47:40>(v3395)
  t380 = extract<39:32>(v3395)
  t381 = extract<31:24>(v3395)
  t382 = extract<23:16>(v3395)
  t383 = extract<15:8>(v3395)
  t384 = extract<63:56>(v3408)
  t385 = extract<55:48>(v3408)
  t386 = extract<47:40>(v3408)
  t387 = extract<39:32>(v3408)
  t388 = extract<31:24>(v3408)
  t389 = extract<23:16>(v3408)
  t390 = extract<15:8>(v3408)
  t391 = extract<63:56>(v3529)
  t392 = extract<55:48>(v3529)
  t393 = extract<47:40>(v3529)
  t394 = extract<39:32>(v3529)
  t395 = extract<31:24>(v3529)
  t396 = extract<23:16>(v3529)
  t397 = extract<15:8>(v3529)
  t398 = extract<31:0>(v3737)
  t399 = (v3739 & 0x1fffffff)
  t400 = extract<31:0>((0x8 + v3737))
  t401 = (v3750 & 0x1fffffff)
  t402 = extract<31:0>(v3767)
  t403 = (v3774 & 0x1fffffff)
  t404 = (v3755 - v3742)
  t405 = (extract<31:0>(v3767) + zext<?>(v3787))
  t406 = (v3793 & 0x1fffffff)
  t407 = (v3818 - v3777)
  t408 = (extract<7:0>(v3828) + zext<?>(v3837))
  t409 = zext<?>(v3851)
  t410 = extract<31:0>(v3765)
  t411 = (v3895 & 0x7fffff)
  t412 = (v3750 & 0x7fffff)
  t413 = extract<31:0>(v3916)
  t414 = (v3923 & 0x7fffff)
  t415 = (v3906 - v3898)
  t416 = (extract<31:0>(v3916) + zext<?>(v3936))
  t417 = (0x7fffff & v3942)
  t418 = (v3951 - v3926)
  t419 = (extract<31:0>(v3975) + zext<?>(v3984))
  t420 = (extract<31:0>(v4760) & 0x1)
  t421 = extract<63:56>(v4763)
  t422 = extract<55:48>(v4763)
  t423 = extract<47:40>(v4763)
  t424 = extract<39:32>(v4763)
  t425 = extract<31:24>(v4762)
  t426 = extract<23:16>(v4762)
  t427 = extract<15:8>(v4762)
  t428 = extract<63:56>(v4834)
  t429 = extract<55:48>(v4834)
  t430 = extract<47:40>(v4834)
  t431 = extract<39:32>(v4834)
  t432 = extract<31:24>(v4834)
  t433 = extract<23:16>(v4834)
  t434 = extract<15:8>(v4834)
  t435 = extract<63:56>(v5280)
  t436 = extract<55:48>(v5280)
  t437 = extract<47:40>(v5280)
  t438 = extract<39:32>(v5280)
  t439 = extract<31:24>(v5280)
  t440 = extract<23:16>(v5280)
  t441 = extract<15:8>(v5280)
  t442 = extract<63:56>(v5801)
  t443 = extract<55:48>(v5801)
  t444 = extract<47:40>(v5801)
  t445 = extract<39:32>(v5801)
  t446 = extract<31:24>(v5801)
  t447 = extract<23:16>(v5801)
  t448 = extract<15:8>(v5801)
  t449 = extract<63:56>(v5864)
  t450 = extract<55:48>(v5864)
  t451 = extract<47:40>(v5864)
  t452 = extract<39:32>(v5864)
  t453 = extract<31:24>(v5864)
  t454 = extract<23:16>(v5864)
  t455 = extract<15:8>(v5864)
  t456 = extract<63:56>(v6468)
  t457 = extract<55:48>(v6468)
  t458 = extract<47:40>(v6468)
  t459 = extract<39:32>(v6468)
  t460 = extract<31:24>(v6468)
  t461 = extract<23:16>(v6468)
  t462 = extract<15:8>(v6468)
  t463 = extract<63:56>(v6493)
  t464 = extract<55:48>(v6493)
  t465 = extract<47:40>(v6493)
  t466 = extract<39:32>(v6493)
  t467 = extract<31:24>(v6493)
  t468 = extract<23:16>(v6493)
  t469 = extract<15:8>(v6493)
  t470 = extract<31:0>(v6514)
  t471 = (v6516 & 0x5be715)
  t472 = (v6519 + v6519)
  t473 = extract<31:0>((v6514 + v6512))
  t474 = (v6536 & 0x1fffffff)
  t475 = -(v6527)
  t476 = extract<31:0>((v6514 + v6550))
  t477 = (v6558 + 0x5be715)
  t478 = (v6561 & 0x1fffffff)
  t479 = (extract<31:0>(v6591) & 0x1efce1f4)
  t480 = (v6541 - 0x5be715)
  t481 = (v6570 - v6541)
  t482 = (extract<31:0>(v6582) + extract<31:0>(v6621))
  t483 = extract<31:0>((v6641 + v6649))
  t484 = (v6651 & 0x1fffffff)
  t485 = (v6651 - v6598)
  t486 = (v6664 - extract<31:0>(v6638))
  t487 = (0x1fffffff & v6673)
  t488 = (v6656 - 0x1f7e70fa)
  t489 = (v6640 & 0x1fffffff)
  t490 = (v6682 - v6656)
  t491 = extract<63:56>(v6770)
  t492 = extract<55:48>(v6770)
  t493 = extract<47:40>(v6770)
  t494 = extract<39:32>(v6770)
  t495 = extract<31:24>(v6770)
  t496 = extract<23:16>(v6770)
  t497 = extract<15:8>(v6770)
  t498 = extract<63:56>(v6001)
  t499 = extract<55:48>(v6001)
  t500 = extract<47:40>(v6001)
  t501 = extract<39:32>(v6001)
  t502 = extract<31:24>(v6001)
  t503 = extract<23:16>(v6001)
  t504 = extract<15:8>(v6001)
  t505 = extract<63:56>(v6217)
  t506 = extract<55:48>(v6217)
  t507 = extract<47:40>(v6217)
  t508 = extract<39:32>(v6217)
  t509 = extract<31:24>(v6217)
  t510 = extract<23:16>(v6217)
  t511 = extract<15:8>(v6217)
  t512 = extract<63:56>(v6456)
  t513 = extract<55:48>(v6456)
  t514 = extract<47:40>(v6456)
  t515 = extract<39:32>(v6456)
  t516 = extract<31:24>(v6456)
  t517 = extract<23:16>(v6456)
  t518 = extract<15:8>(v6456)
  t519 = (v6598 | extract<31:0>(v6638))
  t520 = -(v6820)
  t521 = (v6828 & 0x1fffffff)
  t522 = (((((((v6615 == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | ((v6729 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6706)) - ((((((~(v6632) & ~(v6636)) == 1) ? 0x1 : 0x0) & ((v6842 == 1) ? 0x1 : 0x0)) | (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6713) & 0x11))) + 0x28)
  t523 = zext<?>(v6901)
  t524 = extract<63:56>(v7041)
  t525 = extract<55:48>(v7041)
  t526 = extract<47:40>(v7041)
  t527 = extract<39:32>(v7041)
  t528 = extract<31:24>(v7041)
  t529 = extract<23:16>(v7041)
  t530 = extract<15:8>(v7041)
  t531 = extract<63:56>(v7410)
  t532 = extract<55:48>(v7410)
  t533 = extract<47:40>(v7410)
  t534 = extract<39:32>(v7410)
  t535 = extract<31:24>(v7410)
  t536 = extract<23:16>(v7410)
  t537 = extract<15:8>(v7410)
  t538 = extract<63:56>(v7610)
  t539 = extract<55:48>(v7610)
  t540 = extract<47:40>(v7610)
  t541 = extract<39:32>(v7610)
  t542 = extract<31:24>(v7610)
  t543 = extract<23:16>(v7610)
  t544 = extract<15:8>(v7610)
  t545 = extract<63:56>(v7796)
  t546 = extract<55:48>(v7796)
  t547 = extract<47:40>(v7796)
  t548 = extract<39:32>(v7796)
  t549 = extract<31:24>(v7796)
  t550 = extract<23:16>(v7796)
  t551 = extract<15:8>(v7796)
  t552 = extract<63:56>(v7800)
  t553 = extract<55:48>(v7800)
  t554 = extract<47:40>(v7800)
  t555 = extract<39:32>(v7800)
  t556 = extract<31:24>(v7800)
  t557 = extract<23:16>(v7800)
  t558 = extract<15:8>(v7800)
  t559 = extract<63:56>(v7820)
  t560 = extract<55:48>(v7820)
  t561 = extract<47:40>(v7820)
  t562 = extract<39:32>(v7820)
  t563 = extract<31:24>(v7820)
  t564 = extract<23:16>(v7820)
  t565 = extract<15:8>(v7820)
  t566 = extract<63:56>(v7810)
  t567 = extract<55:48>(v7810)
  t568 = extract<47:40>(v7810)
  t569 = extract<39:32>(v7810)
  t570 = extract<31:24>(v7810)
  t571 = extract<23:16>(v7810)
  t572 = extract<15:8>(v7810)
  t573 = extract<63:56>(v7816)
  t574 = extract<55:48>(v7816)
  t575 = extract<47:40>(v7816)
  t576 = extract<39:32>(v7816)
  t577 = extract<31:24>(v7816)
  t578 = extract<23:16>(v7816)
  t579 = extract<15:8>(v7816)
  t580 = extract<63:56>(v7774)
  t581 = extract<55:48>(v7774)
  t582 = extract<47:40>(v7774)
  t583 = extract<39:32>(v7774)
  t584 = extract<31:24>(v7774)
  t585 = extract<23:16>(v7774)
  t586 = extract<15:8>(v7774)
  t587 = extract<63:56>(v7830)
  t588 = extract<55:48>(v7830)
  t589 = extract<47:40>(v7830)
  t590 = extract<39:32>(v7830)
  t591 = extract<31:24>(v7830)
  t592 = extract<23:16>(v7830)
  t593 = extract<15:8>(v7830)
  t594 = extract<63:56>(v7808)
  t595 = extract<55:48>(v7808)
  t596 = extract<47:40>(v7808)
  t597 = extract<39:32>(v7808)
  t598 = extract<31:24>(v7808)
  t599 = extract<23:16>(v7808)
  t600 = extract<15:8>(v7808)
  t601 = extract<63:56>(v7958)
  t602 = extract<55:48>(v7958)
  t603 = extract<47:40>(v7958)
  t604 = extract<39:32>(v7958)
  t605 = extract<31:24>(v7958)
  t606 = extract<23:16>(v7958)
  t607 = extract<15:8>(v7958)
  t608 = extract<31:0>(v8109)
  t609 = -(v8080)
  t610 = extract<63:56>(v8080)
  t611 = extract<55:48>(v8080)
  t612 = extract<47:40>(v8080)
  t613 = extract<39:32>(v8080)
  t614 = extract<31:24>(v8080)
  t615 = extract<23:16>(v8080)
  t616 = extract<15:8>(v8080)
  t617 = -(v8145)
  t618 = extract<63:56>(v7802)
  t619 = extract<55:48>(v7802)
  t620 = extract<47:40>(v7802)
  t621 = extract<39:32>(v7802)
  t622 = extract<31:24>(v7802)
  t623 = extract<23:16>(v7802)
  t624 = extract<15:8>(v7802)
  t625 = extract<7:0>(v8226)
  t626 = (0x2 * extract<7:0>(v8226))
  t627 = (0x3 * extract<7:0>(v8226))
  t628 = (0x4 * extract<7:0>(v8226))
  t629 = (0x5 * extract<7:0>(v8226))
  t630 = (0x6 * extract<7:0>(v8226))
  t631 = (0x7 * extract<7:0>(v8226))
  t632 = (0x8 * extract<7:0>(v8226))
  t633 = (0x9 * extract<7:0>(v8226))
  t634 = (0xa * extract<7:0>(v8226))
  t635 = (0xb * extract<7:0>(v8226))
  t636 = (0xc * extract<7:0>(v8226))
  t637 = (0xd * extract<7:0>(v8226))
  t638 = (0xe * extract<7:0>(v8226))
  t639 = (0xf * extract<7:0>(v8226))
  t640 = (0x10 * extract<7:0>(v8226))
  t641 = (0x11 * extract<7:0>(v8226))
  t642 = (0x12 * extract<7:0>(v8226))
  t643 = (0x13 * extract<7:0>(v8226))
  t644 = (0x14 * extract<7:0>(v8226))
  t645 = (0x15 * extract<7:0>(v8226))
  t646 = (0x16 * extract<7:0>(v8226))
  t647 = (0x17 * extract<7:0>(v8226))
  t648 = (0x18 * extract<7:0>(v8226))
  t649 = (0x19 * extract<7:0>(v8226))
  t650 = (0x1a * extract<7:0>(v8226))
  t651 = (0x1b * extract<7:0>(v8226))
  t652 = (0x1c * extract<7:0>(v8226))
  t653 = (0x1d * extract<7:0>(v8226))
  t654 = (0x1e * extract<7:0>(v8226))
  t655 = (0x1f * extract<7:0>(v8226))
  t656 = (0x20 * extract<7:0>(v8226))
  t657 = (0x21 * extract<7:0>(v8226))
  t658 = (0x22 * extract<7:0>(v8226))
  t659 = (0x23 * extract<7:0>(v8226))
  t660 = (0x24 * extract<7:0>(v8226))
  t661 = (0x25 * extract<7:0>(v8226))
  t662 = (0x26 * extract<7:0>(v8226))
  t663 = (0x27 * extract<7:0>(v8226))
  t664 = (0x28 * extract<7:0>(v8226))
  t665 = (0x29 * extract<7:0>(v8226))
  t666 = (0x2a * extract<7:0>(v8226))
  t667 = (0x2b * extract<7:0>(v8226))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bd96bb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181425b86: mov rbp, rsp
    rbp = v2770;

    // 0x181425b90: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x181425b98: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x181425bb1: mov rsi, r12
    rsi = v2673;

    // 0x181425bb8: sub r11, rax
    r11 = t1;

    // 0x181425bbb: mov rcx, r11
    rcx = v2820;

    // 0x181425bbe: sub rcx, rdx
    rcx = t2;

    // 0x181425bcb: add r8, rcx
    r8 = t3;

    // 0x181425be2: mov r10, r9
    r10 = v2865;

    // 0x181425c01: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x181425c31: mov rdi, r9
    rdi = v2910;

    // 0x181425c34: mov rbx, r9
    rbx = v2910;

    // 0x181425c37: xor rbx, r10
    rbx = v2941;

    // 0x181425c3e: mov rcx, rbx
    rcx = v2954;

    // 0x181425c45: mov r9, rbx
    r9 = v2954;

    // 0x181425c4f: add rdx, rax
    rdx = t4;

    // 0x181425c52: add rdx, r8
    rdx = v2983;

    // 0x181425c66: mov rbx, rdi
    rbx = v2943;

    // 0x181425c69: xor rbx, r10
    rbx = v3010;

    // 0x181425c70: mov rcx, rbx
    rcx = v3021;

    // 0x181425c77: mov r8, rbx
    r8 = v3021;

    // 0x181425c95: mov rbx, rdi
    rbx = v2943;

    // 0x181425c9c: xor rbx, r10
    rbx = v3068;

    // 0x181425ca3: mov rcx, rbx
    rcx = v3090;

    // 0x181425caa: mov r14, rbx
    r14 = v3090;

    // 0x181425cb1: shr r14, cl
    r14 = v3105;

    // 0x181425cd8: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2398;

    // 0x181425ce0: mov r10, r12
    r10 = v3155;

    // 0x181425cfc: mov r14, rdi
    r14 = v2943;

    // 0x181425cff: xor r14, r8
    r14 = v3194;

    // 0x181425d06: mov rcx, r14
    rcx = v3205;

    // 0x181425d0d: mov r15, r14
    r15 = v3205;

    // 0x181425d38: mov rdi, rcx
    rdi = v3266;

    // 0x181425d5b: add rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x181425d66: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x181425d70: mov rcx, qword ptr [rsi + 8]
    rcx = v2059;

    // 0x181425d78: mov rcx, qword ptr [rsi + 0x38]
    rcx = v2050;

    // 0x181425d83: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x181425d8b: mov rcx, qword ptr [rsi + 0xa0]
    rcx = v2055;

    // 0x181425d96: mov rcx, qword ptr [rsi + 0xc8]
    rcx = v2051;

    // 0x181425da1: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2058;

    // 0x181425daf: mov r14, qword ptr [rsi + 0x80]
    r14 = v2049;

    // 0x181425de0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2794;

    // 0x181425de7: mov rdx, r10
    rdx = v3170;

    // 0x181425ded: mov r15, rax
    r15 = v3450;

    // 0x181425e1f: add r14, rdx
    r14 = t5;

    // 0x181425e85: mov r15, rcx
    r15 = v3696;

    // 0x181425ea5: mov rax, qword ptr [rbp - 0x30]
    rax = v3343;

    // 0x181425ea9: mov ebx, eax
    rbx = t6;

    // 0x181425eab: and ebx, ecx
    rbx = t7;

    // 0x181425ead: lea r10d, [rax + 8]
    r10 = t8;

    // 0x181425eb1: mov r11d, r10d
    r11 = t8;

    // 0x181425eb4: and r11d, ecx
    r11 = t9;

    // 0x181425eb7: mov r13, rax
    r13 = v3737;

    // 0x181425eba: mov r12, rax
    r12 = v3737;

    // 0x181425ebd: shr r13, 0x1d
    r13 = t10;

    // 0x181425ec1: mov eax, r13d
    rax = t11;

    // 0x181425ec4: and eax, ecx
    rax = t12;

    // 0x181425ec9: adc r13d, 0
    r13 = t13;

    // 0x181425ecd: mov ebx, r13d
    rbx = t13;

    // 0x181425ed0: shl r13, 0x1d
    r13 = t14;

    // 0x181425ed4: or r11, r13
    r11 = t15;

    // 0x181425ed7: and ebx, ecx
    rbx = t16;

    // 0x181425ed9: mov r13, r12
    r13 = v3765;

    // 0x181425edc: shr r13, 0x3a
    r13 = t17;

    // 0x181425ee2: adc r13b, 0
    r13 = t18;

    // 0x181425ee6: movzx eax, r13b
    rax = t19;

    // 0x181425eea: shl rax, 0x3a
    rax = t20;

    // 0x181425ef8: and r11, rcx
    r11 = t21;

    // 0x181425eff: sub r11, rcx
    r11 = t22;

    // 0x181425f02: add r11, rax
    r11 = t23;

    // 0x181425f0e: mov ebx, r12d
    rbx = t24;

    // 0x181425f11: and ebx, eax
    rbx = t25;

    // 0x181425f13: and r10d, eax
    r10 = t26;

    // 0x181425f16: mov r13, r12
    r13 = v3765;

    // 0x181425f19: shr r13, 0x17
    r13 = t27;

    // 0x181425f1d: mov ecx, r13d
    rcx = t28;

    // 0x181425f20: and ecx, eax
    rcx = t29;

    // 0x181425f25: adc r13d, 0
    r13 = t30;

    // 0x181425f29: and eax, r13d
    rax = t31;

    // 0x181425f2c: shl r13, 0x17
    r13 = t32;

    // 0x181425f30: or r10, r13
    r10 = t33;

    // 0x181425f33: mov rbx, r12
    rbx = v3765;

    // 0x181425f36: shr rbx, 0x2e
    rbx = t34;

    // 0x181425f3c: adc ebx, 0
    rbx = t35;

    // 0x181425f4d: and rax, r10
    rax = t36;

    // 0x181425f50: shl rbx, 0x2e
    rbx = t37;

    // 0x181425f54: or rax, rbx
    rax = t38;

    // 0x181425f5b: mov rcx, r15
    rcx = v4029;

    // 0x181425f5e: sub rcx, rax
    rcx = t39;

    // 0x181425f73: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3155;

    // 0x181425f77: mov r10, rbx
    r10 = v4054;

    // 0x181425f7a: sub r10, rax
    r10 = t40;

    // 0x181425f7d: add r10, rdx
    r10 = t41;

    // 0x181425f80: add rax, rcx
    rax = v4022;

    // 0x181425f83: sub r10, rcx
    r10 = v4066;

    // 0x181425f90: add rcx, r10
    rcx = t42;

    // 0x181425faa: mov rdx, rbx
    rdx = v4054;

    // 0x181425fcd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2897;

    // 0x181425fd1: imul rcx, rbx
    rcx = v4159;

    // 0x181426008: mov r13, qword ptr [rbp - 0x28]
    r13 = v2865;

    // 0x181426010: add r15, rcx
    r15 = v4173;

    // 0x181426013: sub rax, rcx
    rax = v4225;

    // 0x18142604c: add rdi, r10
    rdi = v3482;

    // 0x18142604f: sub rdi, rsi
    rdi = v4307;

    // 0x181426052: add rsi, r14
    rsi = v3591;

    // 0x18142605d: add rsi, rdi
    rsi = v4323;

    // 0x18142606e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2943;

    // 0x181426072: xor rdi, rax
    rdi = v4358;

    // 0x181426079: mov rcx, rdi
    rcx = v4369;

    // 0x181426080: mov r10, rdi
    r10 = v4369;

    // 0x181426098: mov r11, r10
    r11 = v4420;

    // 0x1814260ac: mov rdi, r12
    rdi = v3765;

    // 0x1814260af: xor rdi, rdx
    rdi = t43;

    // 0x1814260b2: imul rdi, rdx
    rdi = t44;

    // 0x1814260b6: mov rcx, rdi
    rcx = v4451;

    // 0x1814260b9: shr rcx, 0x3c
    rcx = t45;

    // 0x1814260bd: mov rsi, rdi
    rsi = v4451;

    // 0x1814260c0: shr rsi, 0x20
    rsi = t46;

    // 0x1814260c4: shr rsi, cl
    rsi = t47;

    // 0x1814260d1: mov r10, r12
    r10 = v3765;

    // 0x1814260d4: xor r10, r9
    r10 = t48;

    // 0x1814260d7: imul r10, r9
    r10 = t49;

    // 0x1814260db: mov rcx, r10
    rcx = v4491;

    // 0x1814260de: shr rcx, 0x3c
    rcx = t50;

    // 0x1814260e2: mov rax, r10
    rax = v4491;

    // 0x1814260e5: shr rax, 0x20
    rax = t51;

    // 0x1814260e9: shr rax, cl
    rax = t52;

    // 0x1814260ec: xor rsi, rdi
    rsi = t53;

    // 0x1814260ef: imul rsi, rdx
    rsi = t54;

    // 0x1814260f3: xor rax, r10
    rax = t55;

    // 0x1814260f6: imul rax, r9
    rax = t56;

    // 0x1814260fa: xor rsi, rax
    rsi = t57;

    // 0x181426107: xor rdx, rsi
    rdx = t58;

    // 0x181426114: mov rdi, r12
    rdi = v3765;

    // 0x181426117: xor rdi, rsi
    rdi = t59;

    // 0x18142611a: imul rdi, rsi
    rdi = t60;

    // 0x18142611e: mov rcx, rdi
    rcx = v4569;

    // 0x181426121: shr rcx, 0x3c
    rcx = t61;

    // 0x181426125: mov r9, rdi
    r9 = v4569;

    // 0x181426128: shr r9, 0x20
    r9 = t62;

    // 0x18142612c: shr r9, cl
    r9 = t63;

    // 0x18142612f: xor r9, rdi
    r9 = t64;

    // 0x181426132: imul r9, rsi
    r9 = t65;

    // 0x181426136: xor r9, rax
    r9 = t66;

    // 0x181426143: xor rsi, r9
    rsi = t67;

    // 0x181426150: mov r9, r12
    r9 = v3765;

    // 0x181426153: xor r9, rdi
    r9 = t68;

    // 0x181426156: imul r9, rdi
    r9 = t69;

    // 0x18142615a: mov rcx, r9
    rcx = v4636;

    // 0x18142615d: shr rcx, 0x3c
    rcx = t70;

    // 0x181426161: mov r10, r9
    r10 = v4636;

    // 0x181426164: shr r10, 0x20
    r10 = t71;

    // 0x181426168: shr r10, cl
    r10 = t72;

    // 0x18142616b: or rsi, rdx
    rsi = t73;

    // 0x18142616e: xor r10, r9
    r10 = t74;

    // 0x181426171: imul r10, rdi
    r10 = t75;

    // 0x181426175: xor r10, rax
    r10 = t76;

    // 0x181426182: xor rcx, r10
    rcx = t77;

    // 0x181426197: mov r8, rbx
    r8 = v4167;

    // 0x18142619a: mov r14, qword ptr [rbp - 0x10]
    r14 = v2794;

    // 0x1814261ab: sub rdx, rdi
    rdx = v4724;

    // 0x1814261b6: imul rdx, r9
    rdx = v4726;

    // 0x1814261ba: or rcx, rsi
    rcx = t78;

    // 0x1814261c2: sete cl
    rcx = t79;

    // 0x1814261c5: and ecx, r8d
    rcx = t80;

    // 0x1814261c8: mov r10, rcx
    r10 = v4763;

    // 0x1814261d9: mov r9, r12
    r9 = v3765;

    // 0x1814261dc: xor r9, rsi
    r9 = t81;

    // 0x1814261df: imul r9, rsi
    r9 = t82;

    // 0x1814261e3: mov rcx, r9
    rcx = v4794;

    // 0x1814261e6: shr rcx, 0x3c
    rcx = t83;

    // 0x1814261ea: mov r11, r9
    r11 = v4794;

    // 0x1814261ed: shr r11, 0x20
    r11 = t84;

    // 0x1814261f1: shr r11, cl
    r11 = t85;

    // 0x1814261f4: xor r11, r9
    r11 = t86;

    // 0x1814261f7: imul r11, rsi
    r11 = t87;

    // 0x1814261fb: xor r11, rax
    r11 = t88;

    // 0x181426205: add rdx, rdi
    rdx = v4747;

    // 0x181426208: mov rax, r11
    rax = v4834;

    // 0x18142620b: sub rax, rdx
    rax = t89;

    // 0x181426218: add r12, rax
    r12 = t90;

    // 0x18142621b: imul r12, r10
    r12 = t91;

    // 0x181426229: mov r15, qword ptr [rbp - 0x80]
    r15 = v3369;

    // 0x18142622d: mov r9, r15
    r9 = v4886;

    // 0x181426230: xor r9, rsi
    r9 = t92;

    // 0x181426233: imul r9, rsi
    r9 = t93;

    // 0x181426237: mov rcx, r9
    rcx = v4897;

    // 0x18142623a: shr rcx, 0x3c
    rcx = t94;

    // 0x18142623e: mov rax, r9
    rax = v4897;

    // 0x181426241: shr rax, 0x20
    rax = t95;

    // 0x181426245: shr rax, cl
    rax = t96;

    // 0x181426248: add r12, rdx
    r12 = t97;

    // 0x18142624b: xor rax, r9
    rax = t98;

    // 0x18142624e: imul rax, rsi
    rax = t99;

    // 0x18142625c: mov rsi, r15
    rsi = v4886;

    // 0x18142625f: xor rsi, rdx
    rsi = t100;

    // 0x181426262: imul rsi, rdx
    rsi = t101;

    // 0x181426266: mov rcx, rsi
    rcx = v4956;

    // 0x181426269: shr rcx, 0x3c
    rcx = t102;

    // 0x18142626d: mov r9, rsi
    r9 = v4956;

    // 0x181426270: shr r9, 0x20
    r9 = t103;

    // 0x181426274: shr r9, cl
    r9 = t104;

    // 0x181426277: xor r9, rsi
    r9 = t105;

    // 0x18142627a: imul r9, rdx
    r9 = t106;

    // 0x18142627e: xor r9, rax
    r9 = t107;

    // 0x18142628b: xor rdx, r9
    rdx = t108;

    // 0x181426298: mov r10, r15
    r10 = v4886;

    // 0x18142629b: xor r10, r9
    r10 = t109;

    // 0x18142629e: imul r10, r9
    r10 = t110;

    // 0x1814262a2: mov rcx, r10
    rcx = v5023;

    // 0x1814262a5: shr rcx, 0x3c
    rcx = t111;

    // 0x1814262a9: mov rsi, r10
    rsi = v5023;

    // 0x1814262ac: shr rsi, 0x20
    rsi = t112;

    // 0x1814262b0: shr rsi, cl
    rsi = t113;

    // 0x1814262b3: xor rsi, r10
    rsi = t114;

    // 0x1814262b6: imul rsi, r9
    rsi = t115;

    // 0x1814262ba: xor rsi, rax
    rsi = t116;

    // 0x1814262c7: mov r10, r15
    r10 = v4886;

    // 0x1814262ca: mov rdi, r15
    rdi = v4886;

    // 0x1814262cd: xor r10, r9
    r10 = t117;

    // 0x1814262d0: imul r10, r9
    r10 = t118;

    // 0x1814262d4: mov rcx, r10
    rcx = v5083;

    // 0x1814262d7: shr rcx, 0x3c
    rcx = t119;

    // 0x1814262db: mov r11, r10
    r11 = v5083;

    // 0x1814262de: shr r11, 0x20
    r11 = t120;

    // 0x1814262e2: shr r11, cl
    r11 = t121;

    // 0x1814262ef: xor rcx, rsi
    rcx = t122;

    // 0x1814262f2: or rcx, rdx
    rcx = t123;

    // 0x1814262f5: xor r11, r10
    r11 = t124;

    // 0x1814262f8: imul r11, r9
    r11 = t125;

    // 0x1814262fc: xor r11, rax
    r11 = t126;

    // 0x181426309: xor rdx, r11
    rdx = t127;

    // 0x18142631c: sub r15, r12
    r15 = t128;

    // 0x181426330: or rdx, rcx
    rdx = t129;

    // 0x181426333: sete r9b
    r9 = t130;

    // 0x181426337: mov r10, r9
    r10 = v5205;

    // 0x181426344: mov r9, rdi
    r9 = v5074;

    // 0x181426347: xor r9, rdx
    r9 = t131;

    // 0x18142634a: imul r9, rdx
    r9 = t132;

    // 0x18142634e: mov rcx, r9
    rcx = v5220;

    // 0x181426351: shr rcx, 0x3c
    rcx = t133;

    // 0x181426355: mov r11, r9
    r11 = v5220;

    // 0x181426358: shr r11, 0x20
    r11 = t134;

    // 0x18142635c: shr r11, cl
    r11 = t135;

    // 0x181426362: mov rsi, r10
    rsi = v5249;

    // 0x181426369: xor r11, r9
    r11 = t136;

    // 0x18142636c: imul r11, rdx
    r11 = t137;

    // 0x181426370: xor r11, rax
    r11 = t138;

    // 0x18142637a: mov rdx, r11
    rdx = v5280;

    // 0x18142637d: sub rdx, r12
    rdx = t139;

    // 0x181426380: sub rdx, r15
    rdx = v5300;

    // 0x18142638d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2943;

    // 0x181426391: mov r10, rdi
    r10 = v5318;

    // 0x181426394: xor r10, r9
    r10 = v5316;

    // 0x18142639b: mov rcx, r10
    rcx = v5329;

    // 0x1814263a2: mov rax, r10
    rax = v5329;

    // 0x1814263b6: add r13, rdx
    r13 = t140;

    // 0x1814263ca: mov r9, rdi
    r9 = v5318;

    // 0x1814263cd: xor r9, rdx
    r9 = v5379;

    // 0x1814263d4: mov rcx, r9
    rcx = v5390;

    // 0x1814263db: mov r10, r9
    r10 = v5390;

    // 0x181426406: mov r10, rdi
    r10 = v5318;

    // 0x181426409: xor r10, rdx
    r10 = v5446;

    // 0x181426410: mov rcx, r10
    rcx = v5457;

    // 0x181426417: mov r11, r10
    r11 = v5457;

    // 0x18142643f: mov r8, qword ptr [rbp - 0x38]
    r8 = v3733;

    // 0x18142644a: add rsi, r12
    rsi = v4926;

    // 0x181426457: sub rdx, rsi
    rdx = t141;

    // 0x181426462: mov rbx, r10
    rbx = v5548;

    // 0x181426476: mov r11, rdi
    r11 = v5318;

    // 0x181426479: xor r11, r10
    r11 = v5565;

    // 0x181426480: mov rcx, r11
    rcx = v5576;

    // 0x181426487: mov r14, r11
    r14 = v5576;

    // 0x1814264bc: xor rdi, r10
    rdi = v5649;

    // 0x1814264c3: mov rcx, rdi
    rcx = v5658;

    // 0x1814264ca: mov r14, rdi
    r14 = v5658;

    // 0x1814264ec: mov rax, r14
    rax = v5707;

    // 0x1814264ef: sub rax, r12
    rax = t142;

    // 0x1814264f2: sub rax, r15
    rax = v5727;

    // 0x1814264f5: sub rax, r13
    rax = v5735;

    // 0x1814264f8: sub rax, rdx
    rax = v5743;

    // 0x181426505: add rcx, rax
    rcx = t143;

    // 0x181426508: add rsi, qword ptr [rbp - 0xa8]
    rsi = t144;

    // 0x18142650f: add rsi, rdx
    rsi = v5769;

    // 0x18142651c: add rsi, rax
    rsi = t145;

    // 0x181426523: mov rdi, r8
    rdi = v5689;

    // 0x181426526: add rsi, rcx
    rsi = v5787;

    // 0x181426537: mov r9, qword ptr [rbp - 0x10]
    r9 = v2794;

    // 0x18142653e: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3356;

    // 0x181426545: sub rcx, rsi
    rcx = t146;

    // 0x181426552: add rax, rcx
    rax = t147;

    // 0x181426555: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4763;

    // 0x181426559: or rcx, qword ptr [rbp - 0x40]
    rcx = t148;

    // 0x18142655d: imul rax, rcx
    rax = t149;

    // 0x181426561: mov r14, rcx
    r14 = v5853;

    // 0x181426564: add rsi, rax
    rsi = t150;

    // 0x181426574: sub rcx, rsi
    rcx = t151;

    // 0x181426581: add r10, rcx
    r10 = t152;

    // 0x181426584: mov r13, qword ptr [rbp - 0x28]
    r13 = v5249;

    // 0x181426588: or r13, qword ptr [rbp - 0x88]
    r13 = v5174;

    // 0x1814265a0: sub rcx, rsi
    rcx = t153;

    // 0x1814265a3: sub rcx, r10
    rcx = v5923;

    // 0x1814265b0: add rdx, rcx
    rdx = t154;

    // 0x1814265b3: add rsi, r10
    rsi = v5866;

    // 0x1814265b6: add r10, rax
    r10 = v5860;

    // 0x1814265b9: mov r8, rbx
    r8 = v5554;

    // 0x1814265c0: add rsi, rdx
    rsi = v5949;

    // 0x1814265c3: add r10, rdx
    r10 = v5957;

    // 0x1814265c6: neg r10
    r10 = t155;

    // 0x1814265cd: mov r15, rdi
    r15 = v5799;

    // 0x1814265d0: add r10, rsi
    r10 = v5971;

    // 0x1814265e0: mov rbx, r9
    rbx = v5822;

    // 0x1814265f0: xor rax, qword ptr [rbp - 0x90]
    rax = t156;

    // 0x1814265f7: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3369;

    // 0x1814265fb: sub rdx, rax
    rdx = t157;

    // 0x1814265fe: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3266;

    // 0x181426602: mov rcx, rsi
    rcx = v6047;

    // 0x181426609: add rax, rcx
    rax = v6030;

    // 0x18142660c: mov r9, qword ptr [rbp - 0x48]
    r9 = v4117;

    // 0x181426610: sub r9, rax
    r9 = t158;

    // 0x181426613: imul r9, r14
    r9 = t159;

    // 0x181426617: add rcx, r9
    rcx = v6073;

    // 0x18142661a: sub rdx, rcx
    rdx = t160;

    // 0x18142661d: mov r11, qword ptr [rbp - 0x30]
    r11 = v3343;

    // 0x181426621: mov rcx, r11
    rcx = v6093;

    // 0x181426624: sub rcx, rax
    rcx = t161;

    // 0x181426627: sub rcx, r9
    rcx = t162;

    // 0x18142662a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4100;

    // 0x181426631: sub rdi, rax
    rdi = t158;

    // 0x181426634: sub rdi, r9
    rdi = t163;

    // 0x181426637: add r9, rax
    r9 = t164;

    // 0x18142663e: sub rdi, rcx
    rdi = v6123;

    // 0x181426641: mov rax, rdx
    rax = v6085;

    // 0x181426644: sub rax, rcx
    rax = v6151;

    // 0x181426647: add r9, rcx
    r9 = v6131;

    // 0x18142664e: mov r12, r8
    r12 = v5965;

    // 0x181426658: sub rax, rdi
    rax = v6153;

    // 0x18142665b: add r9, rdi
    r9 = v6161;

    // 0x181426669: add r9, rax
    r9 = v6194;

    // 0x18142666c: mov rax, qword ptr [rbp - 0xe8]
    rax = v3510;

    // 0x181426673: add r11, rax
    r11 = t165;

    // 0x181426676: mov r8, r11
    r8 = v6227;

    // 0x181426693: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3529;

    // 0x18142669a: add rdi, rax
    rdi = t166;

    // 0x18142669d: mov rdx, rsi
    rdx = v6047;

    // 0x1814266a4: sub r8, rdx
    r8 = v6235;

    // 0x1814266a7: add r8, rax
    r8 = t167;

    // 0x1814266aa: mov rax, r8
    rax = v6280;

    // 0x1814266b4: imul rax, r14
    rax = t168;

    // 0x1814266b8: sub rcx, rdx
    rcx = v6246;

    // 0x1814266bb: sub rcx, rax
    rcx = t169;

    // 0x1814266c8: add rsi, rcx
    rsi = t170;

    // 0x1814266e8: sub r8, rax
    r8 = t171;

    // 0x1814266eb: mov rcx, rdi
    rcx = v6258;

    // 0x1814266ee: sub rcx, rdx
    rcx = v6372;

    // 0x1814266f1: sub rcx, rax
    rcx = t172;

    // 0x1814266f4: add rdx, r11
    rdx = v6345;

    // 0x1814266f7: add rdx, rax
    rdx = t173;

    // 0x1814266fa: sub r8, rsi
    r8 = v6364;

    // 0x1814266fd: sub rcx, rsi
    rcx = v6382;

    // 0x181426700: add rdx, rsi
    rdx = v6398;

    // 0x181426703: mov rax, r8
    rax = v6406;

    // 0x18142670a: sub rcx, rax
    rcx = v6414;

    // 0x18142670d: add rdx, rax
    rdx = v6422;

    // 0x181426714: add rdx, rcx
    rdx = v6444;

    // 0x181426717: mov rax, qword ptr [rbp - 0x60]
    rax = v3382;

    // 0x18142671b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3395;

    // 0x18142671f: sub rax, rcx
    rax = t174;

    // 0x181426726: mov r15, r14
    r15 = v5864;

    // 0x181426729: imul r15, rax
    r15 = t175;

    // 0x18142672d: add rcx, r15
    rcx = t176;

    // 0x181426739: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3408;

    // 0x181426740: mov eax, ebx
    rax = t177;

    // 0x181426742: and eax, ecx
    rax = t178;

    // 0x181426744: add eax, eax
    rax = t179;

    // 0x181426746: lea esi, [rbx + rcx]
    rsi = t180;

    // 0x18142674f: and esi, r8d
    rsi = t181;

    // 0x181426752: neg eax
    rax = t182;

    // 0x181426754: lea edi, [rbx + rax]
    rdi = t183;

    // 0x181426757: add edi, 0x5be715
    rdi = t184;

    // 0x18142675d: and edi, r8d
    rdi = t185;

    // 0x181426766: mov rax, rbx
    rax = v6514;

    // 0x181426769: shr rax, 0x1d
    rax = t186;

    // 0x18142676d: mov r13, rbx
    r13 = v6514;

    // 0x181426770: shr r13, 0x1c
    r13 = t187;

    // 0x181426774: and r13d, 0x1efce1f4
    r13 = t188;

    // 0x181426780: setb r12b
    r12 = t189;

    // 0x181426789: seta r8b
    r8 = t190;

    // 0x18142678d: add eax, r12d
    rax = t191;

    // 0x181426796: lea esi, [rax + r14]
    rsi = t192;

    // 0x18142679a: mov ecx, esi
    rcx = t192;

    // 0x18142679c: and ecx, r11d
    rcx = t193;

    // 0x18142679f: sub esi, r13d
    rsi = t194;

    // 0x1814267a2: sub esi, r8d
    rsi = t195;

    // 0x1814267a5: and r11d, esi
    r11 = t196;

    // 0x1814267a8: shl rsi, 0x1d
    rsi = t197;

    // 0x1814267ac: or rdi, rsi
    rdi = t198;

    // 0x1814267af: mov rsi, rbx
    rsi = v6514;

    // 0x1814267b2: shr rsi, 0x3a
    rsi = t199;

    // 0x1814267b6: shr rbx, 0x39
    rbx = t200;

    // 0x1814267ba: and bl, 0x11
    rbx = t201;

    // 0x1814267c0: setb r14b
    r14 = t202;

    // 0x1814267c9: sete al
    rax = t203;

    // 0x1814267cc: and r12b, al
    r12 = t204;

    // 0x1814267cf: or r12b, r14b
    r12 = t205;

    // 0x1814267d5: mov r14, qword ptr [rbp - 0x98]
    r14 = v2816;

    // 0x1814267dc: mov rax, qword ptr [rbp - 0x38]
    rax = v5801;

    // 0x1814267f2: mov rdx, r14
    rdx = v6768;

    // 0x1814267f5: seta al
    rax = t206;

    // 0x1814267f8: or r13d, r8d
    r13 = t207;

    // 0x1814267fb: neg r13d
    r13 = t208;

    // 0x181426805: sete cl
    rcx = t209;

    // 0x181426808: and r8b, cl
    r8 = t210;

    // 0x18142680b: or r8b, al
    r8 = t211;

    // 0x18142680e: add r8b, bl
    r8 = t212;

    // 0x181426811: add r12b, sil
    r12 = t213;

    // 0x181426814: sub r12b, r8b
    r12 = t214;

    // 0x181426821: and rdi, rax
    rdi = t215;

    // 0x181426824: add r12b, 0x28
    r12 = t216;

    // 0x181426828: movzx eax, r12b
    rax = t217;

    // 0x18142682c: shl rax, 0x3a
    rax = t218;

    // 0x181426830: or rdi, rax
    rdi = t219;

    // 0x18142683d: imul rax, rdi
    rax = t220;

    // 0x181426841: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6493;

    // 0x181426845: sub rdi, rcx
    rdi = t221;

    // 0x181426848: mov r8, qword ptr [rbp - 0x88]
    r8 = v5174;

    // 0x181426853: sub rax, rcx
    rax = t222;

    // 0x181426856: add rcx, rdi
    rcx = v6925;

    // 0x181426859: sub rax, rdi
    rax = v6941;

    // 0x18142685c: add rdi, r15
    rdi = v6489;

    // 0x18142685f: mov r14, qword ptr [rbp - 0x28]
    r14 = v5249;

    // 0x181426867: add rcx, rax
    rcx = v6949;

    // 0x18142686a: add rdi, rax
    rdi = v6965;

    // 0x18142686d: mov rax, qword ptr [rbp - 0x60]
    rax = v6468;

    // 0x181426871: sub rax, rdi
    rax = t223;

    // 0x181426874: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5965;

    // 0x18142687f: add rcx, rax
    rcx = v6979;

    // 0x181426882: add rax, rdi
    rax = v6987;

    // 0x181426885: neg rax
    rax = t224;

    // 0x181426888: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5999;

    // 0x181426893: add rax, rcx
    rax = v7011;

    // 0x1814268bf: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x1814268ca: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2943;

    // 0x1814268ce: mov r10, qword ptr [rbp - 0x70]
    r10 = v3696;

    // 0x1814268d2: sub rbx, r10
    rbx = v7102;

    // 0x1814268db: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4763;

    // 0x1814268df: or rcx, rdi
    rcx = v7123;

    // 0x1814268e6: add r10, rcx
    r10 = v7132;

    // 0x1814268e9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3155;

    // 0x1814268ed: sub rsi, r10
    rsi = v7144;

    // 0x1814268fb: mov r15, r8
    r15 = v6935;

    // 0x1814268fe: add rcx, r9
    rcx = v7173;

    // 0x181426901: mov rsi, r9
    rsi = v7173;

    // 0x181426908: sub rbx, rcx
    rbx = v7106;

    // 0x18142690b: mov r9, rbx
    r9 = v7200;

    // 0x18142691c: mov r11, qword ptr [rbp - 0x50]
    r11 = v3266;

    // 0x18142692e: add rcx, rdx
    rcx = v7229;

    // 0x181426931: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7231;

    // 0x18142693a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4117;

    // 0x18142693e: sub rbx, r10
    rbx = v7247;

    // 0x181426941: sub rbx, rsi
    rbx = v7249;

    // 0x181426944: sub rbx, r9
    rbx = v7257;

    // 0x18142694b: mov r10, r12
    r10 = v7005;

    // 0x18142695e: imul rsi, rdi
    rsi = t225;

    // 0x181426962: sub rdx, rsi
    rdx = t226;

    // 0x18142696f: add rdi, rdx
    rdi = t227;

    // 0x181426976: sub rdx, rdi
    rdx = v7301;

    // 0x181426983: add r8, rdx
    r8 = t228;

    // 0x18142698a: sub rdx, r8
    rdx = v7323;

    // 0x181426997: add r12, rdx
    r12 = t229;

    // 0x18142699e: or r10, r15
    r10 = v7177;

    // 0x1814269a1: or r10, r14
    r10 = v6973;

    // 0x1814269a4: mov r15, r14
    r15 = v6973;

    // 0x1814269a7: or r10, qword ptr [rbp - 0xc0]
    r10 = v5864;

    // 0x1814269ae: mov r14, r13
    r14 = v7035;

    // 0x1814269b1: or r11, r13
    r11 = v7035;

    // 0x1814269b4: or r11, r10
    r11 = v7383;

    // 0x1814269b7: imul r11, qword ptr [rbp - 0xa0]
    r11 = t230;

    // 0x1814269bf: add r11, qword ptr [rbp - 0x30]
    r11 = t231;

    // 0x1814269c3: mov r13, qword ptr [rbp - 0x98]
    r13 = v2816;

    // 0x1814269d1: mov rax, qword ptr [rbp - 0x70]
    rax = v7136;

    // 0x1814269d5: mov r10, qword ptr [rbp - 0x10]
    r10 = v7173;

    // 0x1814269d9: add rax, r10
    rax = v7433;

    // 0x1814269dc: add rax, r9
    rax = v7243;

    // 0x1814269df: mov r10, qword ptr [rbp - 0x20]
    r10 = v7200;

    // 0x1814269e3: sub r10, r9
    r10 = v7451;

    // 0x1814269e6: add rax, rbx
    rax = v7273;

    // 0x1814269e9: sub r10, rbx
    r10 = v7453;

    // 0x1814269f0: add r10, rax
    r10 = v7461;

    // 0x1814269fa: mov r9, qword ptr [rbp - 0x108]
    r9 = v4420;

    // 0x181426a01: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4834;

    // 0x181426a08: sub r10, r9
    r10 = t232;

    // 0x181426a15: add rax, r10
    rax = t233;

    // 0x181426a18: imul rax, qword ptr [rbp - 0x18]
    rax = t234;

    // 0x181426a1d: add rax, r9
    rax = t235;

    // 0x181426a20: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5280;

    // 0x181426a27: sub r10, rax
    r10 = t236;

    // 0x181426a34: add r9, r10
    r9 = t237;

    // 0x181426a3b: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3330;

    // 0x181426a42: lea r10, [r9 + rbx]
    r10 = v7558;

    // 0x181426a46: add r10, rax
    r10 = t238;

    // 0x181426a53: sub r11, r10
    r11 = t239;

    // 0x181426a56: add rax, rbx
    rax = t240;

    // 0x181426a59: add rax, r9
    rax = v7580;

    // 0x181426a66: add r9, rax
    r9 = t241;

    // 0x181426a6d: add r9, r11
    r9 = v7598;

    // 0x181426a92: sub rdx, r12
    rdx = v7345;

    // 0x181426a9f: add rax, rdx
    rax = t242;

    // 0x181426aad: add rcx, rsi
    rcx = t243;

    // 0x181426ab0: add rcx, rdi
    rcx = v7688;

    // 0x181426ab3: add rcx, r8
    rcx = v7696;

    // 0x181426ab6: add rcx, r12
    rcx = v7704;

    // 0x181426ab9: add rcx, rax
    rcx = v7712;

    // 0x181426ac6: add rax, rcx
    rax = t244;

    // 0x181426ac9: add rax, qword ptr [rbp - 0x38]
    rax = t245;

    // 0x181426acd: mov r12, r13
    r12 = v7418;

    // 0x181426ad7: pop rbp
    rbp = v2057;

    // 0x1803d0f0d: mov rsp, r12
    rsp = v7746;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6001;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6217;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6456;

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
    r9 = v7041;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7410;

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
    rax = v7481;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v7780;

    // 0x18006d4e7: mov r12, rdx
    r12 = v7790;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v7788;

    // 0x18006d4f7: mov rdi, r9
    rdi = v7802;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t246;

    // 0x18006d4fe: mov r8, rdi
    r8 = v7966;

    // 0x18006d501: shr r8, 0x20
    r8 = t247;

    // 0x18006d505: mov rcx, rdi
    rcx = v7966;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t248;

    // 0x18006d50c: shr r8, cl
    r8 = t249;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v4346;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v8007;

    // 0x18006d52d: sub rcx, r15
    rcx = v8009;

    // 0x18006d539: xor rdi, r8
    rdi = t250;

    // 0x18006d53c: imul rdi, rdx
    rdi = t251;

    // 0x18006d540: xor rdi, r9
    rdi = t252;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v8005;

    // 0x18006d54f: sub rcx, r12
    rcx = v8059;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v7956;

    // 0x18006d55b: sub rax, r12
    rax = v8007;

    // 0x18006d568: imul rcx, rdi
    rcx = t253;

    // 0x18006d57b: xor r13, rcx
    r13 = t254;

    // 0x18006d57e: mov rbp, rax
    rbp = v8082;

    // 0x18006d581: mov ecx, r13d
    rcx = t255;

    // 0x18006d591: imul rcx, rdi
    rcx = t256;

    // 0x18006d59f: xor rdx, rcx
    rdx = t257;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v8136;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v8143;

    // 0x18006d5a8: add rbp, rax
    rbp = v8082;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t258;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t259;

    // 0x18006d5c8: imul rax, rdi
    rax = t260;

    // 0x18006d5db: xor rcx, r9
    rcx = t261;

    // 0x18006d5de: xor rcx, rax
    rcx = t262;

    // 0x18006d5eb: imul rax, rdi
    rax = t263;

    // 0x18006d5f6: sub r8, rax
    r8 = t264;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v8189;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee7f = t272;
    *(uint8_t*)0x7fff001fee7e = t273;
    *(uint8_t*)0x7fff001fee7d = t274;
    *(uint8_t*)0x7fff001fee7c = t275;
    *(uint8_t*)0x7fff001fee7b = t276;
    *(uint8_t*)0x7fff001fee7a = t277;
    *(uint8_t*)0x7fff001fee79 = t278;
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
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001feebf = t286;
    *(uint8_t*)0x7fff001feebe = t287;
    *(uint8_t*)0x7fff001feebd = t288;
    *(uint8_t*)0x7fff001feebc = t289;
    *(uint8_t*)0x7fff001feebb = t290;
    *(uint8_t*)0x7fff001feeba = t291;
    *(uint8_t*)0x7fff001feeb9 = t292;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t293;
    *(uint8_t*)0x7fff001feec6 = t294;
    *(uint8_t*)0x7fff001feec5 = t295;
    *(uint8_t*)0x7fff001feec4 = t296;
    *(uint8_t*)0x7fff001feec3 = t297;
    *(uint8_t*)0x7fff001feec2 = t298;
    *(uint8_t*)0x7fff001feec1 = t299;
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
    *(uint8_t*)0x7fff001feee7 = t300;
    *(uint8_t*)0x7fff001feee6 = t301;
    *(uint8_t*)0x7fff001feee5 = t302;
    *(uint8_t*)0x7fff001feee4 = t303;
    *(uint8_t*)0x7fff001feee3 = t304;
    *(uint8_t*)0x7fff001feee2 = t305;
    *(uint8_t*)0x7fff001feee1 = t306;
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
    *(uint8_t*)0x7fff001feeff = t307;
    *(uint8_t*)0x7fff001feefe = t308;
    *(uint8_t*)0x7fff001feefd = t309;
    *(uint8_t*)0x7fff001feefc = t310;
    *(uint8_t*)0x7fff001feefb = t311;
    *(uint8_t*)0x7fff001feefa = t312;
    *(uint8_t*)0x7fff001feef9 = t313;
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
    *(uint8_t*)0x7fff001fef0f = t314;
    *(uint8_t*)0x7fff001fef0e = t315;
    *(uint8_t*)0x7fff001fef0d = t316;
    *(uint8_t*)0x7fff001fef0c = t317;
    *(uint8_t*)0x7fff001fef0b = t318;
    *(uint8_t*)0x7fff001fef0a = t319;
    *(uint8_t*)0x7fff001fef09 = t320;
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
    *(uint8_t*)0x7fff001fef37 = t321;
    *(uint8_t*)0x7fff001fef36 = t322;
    *(uint8_t*)0x7fff001fef35 = t323;
    *(uint8_t*)0x7fff001fef34 = t324;
    *(uint8_t*)0x7fff001fef33 = t325;
    *(uint8_t*)0x7fff001fef32 = t326;
    *(uint8_t*)0x7fff001fef31 = t327;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef7f = t335;
    *(uint8_t*)0x7fff001fef7e = t336;
    *(uint8_t*)0x7fff001fef7d = t337;
    *(uint8_t*)0x7fff001fef7c = t338;
    *(uint8_t*)0x7fff001fef7b = t339;
    *(uint8_t*)0x7fff001fef7a = t340;
    *(uint8_t*)0x7fff001fef79 = t341;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t342;
    *(uint8_t*)0x7fff001fefbe = t343;
    *(uint8_t*)0x7fff001fefbd = t344;
    *(uint8_t*)0x7fff001fefbc = t345;
    *(uint8_t*)0x7fff001fefbb = t346;
    *(uint8_t*)0x7fff001fefba = t347;
    *(uint8_t*)0x7fff001fefb9 = t348;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b1252: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bd96cc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bd96dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181425b85: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181425ba0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x181425bdb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe56612b94659db10;

    // 0x181425be5: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2865;

    // 0x181425bf6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe11d4927017b95e;

    // 0x181425bfd: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2897;

    // 0x181425c13: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe11d4927017b95d;

    // 0x181425c19: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181425c98: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2943;

    // 0x181425ce3: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v3155;

    // 0x181425d2b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x75b419802793575c;

    // 0x181425d3b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3266;

    // 0x181425d54: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2816;

    // 0x181425d5f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v3311;

    // 0x181425d69: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x6c;
    *(uint8_t*)0x7fff001fed8e = 0x19;
    *(uint8_t*)0x7fff001fed8d = 0x69;
    *(uint8_t*)0x7fff001fed8c = 0xf8;
    *(uint8_t*)0x7fff001fed8b = 0x5f;
    *(uint8_t*)0x7fff001fed8a = 0xf2;
    *(uint8_t*)0x7fff001fed89 = 0x33;
    *(uint64_t*)0x7fff001fed88 = v3330;

    // 0x181425d74: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t349;
    *(uint8_t*)0x7fff001fee06 = t350;
    *(uint8_t*)0x7fff001fee05 = t351;
    *(uint8_t*)0x7fff001fee04 = t352;
    *(uint8_t*)0x7fff001fee03 = t353;
    *(uint8_t*)0x7fff001fee02 = t354;
    *(uint8_t*)0x7fff001fee01 = t355;
    *(uint64_t*)0x7fff001fee00 = v3343;

    // 0x181425d7c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t356;
    *(uint8_t*)0x7fff001fed56 = t357;
    *(uint8_t*)0x7fff001fed55 = t358;
    *(uint8_t*)0x7fff001fed54 = t359;
    *(uint8_t*)0x7fff001fed53 = t360;
    *(uint8_t*)0x7fff001fed52 = t361;
    *(uint8_t*)0x7fff001fed51 = t362;
    *(uint64_t*)0x7fff001fed50 = v3356;

    // 0x181425d87: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t363;
    *(uint8_t*)0x7fff001fedb6 = t364;
    *(uint8_t*)0x7fff001fedb5 = t365;
    *(uint8_t*)0x7fff001fedb4 = t366;
    *(uint8_t*)0x7fff001fedb3 = t367;
    *(uint8_t*)0x7fff001fedb2 = t368;
    *(uint8_t*)0x7fff001fedb1 = t369;
    *(uint64_t*)0x7fff001fedb0 = v3369;

    // 0x181425d92: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t370;
    *(uint8_t*)0x7fff001fedd6 = t371;
    *(uint8_t*)0x7fff001fedd5 = t372;
    *(uint8_t*)0x7fff001fedd4 = t373;
    *(uint8_t*)0x7fff001fedd3 = t374;
    *(uint8_t*)0x7fff001fedd2 = t375;
    *(uint8_t*)0x7fff001fedd1 = t376;
    *(uint64_t*)0x7fff001fedd0 = v3382;

    // 0x181425d9d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t377;
    *(uint8_t*)0x7fff001fedde = t378;
    *(uint8_t*)0x7fff001feddd = t379;
    *(uint8_t*)0x7fff001feddc = t380;
    *(uint8_t*)0x7fff001feddb = t381;
    *(uint8_t*)0x7fff001fedda = t382;
    *(uint8_t*)0x7fff001fedd9 = t383;
    *(uint64_t*)0x7fff001fedd8 = v3395;

    // 0x181425da8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t384;
    *(uint8_t*)0x7fff001feda6 = t385;
    *(uint8_t*)0x7fff001feda5 = t386;
    *(uint8_t*)0x7fff001feda4 = t387;
    *(uint8_t*)0x7fff001feda3 = t388;
    *(uint8_t*)0x7fff001feda2 = t389;
    *(uint8_t*)0x7fff001feda1 = t390;
    *(uint64_t*)0x7fff001feda0 = v3408;

    // 0x181425dca: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2935;

    // 0x181425df0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3450;

    // 0x181425e0e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xb;
    *(uint8_t*)0x7fff001fed36 = 0x99;
    *(uint8_t*)0x7fff001fed35 = 0xfc;
    *(uint8_t*)0x7fff001fed34 = 0xe3;
    *(uint8_t*)0x7fff001fed33 = 0x6a;
    *(uint8_t*)0x7fff001fed32 = 0x13;
    *(uint8_t*)0x7fff001fed31 = 0xe2;
    *(uint64_t*)0x7fff001fed30 = v3492;

    // 0x181425e18: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xf4;
    *(uint8_t*)0x7fff001fed4e = 0x65;
    *(uint8_t*)0x7fff001fed4d = 0x83;
    *(uint8_t*)0x7fff001fed4c = 0x1d;
    *(uint8_t*)0x7fff001fed4b = 0x95;
    *(uint8_t*)0x7fff001fed4a = 0xcc;
    *(uint8_t*)0x7fff001fed49 = 0x2d;
    *(uint64_t*)0x7fff001fed48 = v3510;

    // 0x181425e22: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t391;
    *(uint8_t*)0x7fff001fed46 = t392;
    *(uint8_t*)0x7fff001fed45 = t393;
    *(uint8_t*)0x7fff001fed44 = t394;
    *(uint8_t*)0x7fff001fed43 = t395;
    *(uint8_t*)0x7fff001fed42 = t396;
    *(uint8_t*)0x7fff001fed41 = t397;
    *(uint64_t*)0x7fff001fed40 = v3529;

    // 0x181425e2c: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v3548;

    // 0x181425e6a: cmp ebx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181425e75: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181425e88: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3696;

    // 0x181425e99: cmp rsi, r10
    *(bytes<0>*)<sym> = 0xa31407bb081b68c2;

    // 0x181425ea9: mov ebx, eax
    *(bytes<0>*)<sym> = t398;

    // 0x181425eab: and ebx, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x181425ead: lea r10d, [rax + 8]
    *(bytes<0>*)<sym> = t400;

    // 0x181425eb4: and r11d, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x181425ec1: mov eax, r13d
    *(bytes<0>*)<sym> = t402;

    // 0x181425ec4: and eax, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x181425ec6: cmp r11d, ebx
    *(bytes<0>*)<sym> = t404;

    // 0x181425ec9: adc r13d, 0
    *(bytes<0>*)<sym> = t405;

    // 0x181425ed7: and ebx, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x181425ee0: cmp ebx, eax
    *(bytes<0>*)<sym> = t407;

    // 0x181425ee6: movzx eax, r13b
    *(bytes<0>*)<sym> = t408;
    *(bytes<0>*)<sym> = t409;

    // 0x181425f0e: mov ebx, r12d
    *(bytes<0>*)<sym> = t410;

    // 0x181425f11: and ebx, eax
    *(bytes<0>*)<sym> = t411;

    // 0x181425f13: and r10d, eax
    *(bytes<0>*)<sym> = t412;

    // 0x181425f1d: mov ecx, r13d
    *(bytes<0>*)<sym> = t413;

    // 0x181425f20: and ecx, eax
    *(bytes<0>*)<sym> = t414;

    // 0x181425f22: cmp r10d, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x181425f25: adc r13d, 0
    *(bytes<0>*)<sym> = t416;

    // 0x181425f29: and eax, r13d
    *(bytes<0>*)<sym> = t417;

    // 0x181425f3a: cmp eax, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x181425f3c: adc ebx, 0
    *(bytes<0>*)<sym> = t419;

    // 0x181425f3f: mov dword ptr [rdx + r14], r15d
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint32_t*)0x7fff001ff038 = 0x0;

    // 0x181425f97: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4100;

    // 0x181425fa6: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4117;

    // 0x181426030: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x86;
    *(uint8_t*)0x7fff001fed26 = 0xc6;
    *(uint8_t*)0x7fff001fed25 = 0xc4;
    *(uint8_t*)0x7fff001fed24 = 0x8c;
    *(uint8_t*)0x7fff001fed23 = 0x30;
    *(uint8_t*)0x7fff001fed22 = 0xc7;
    *(uint8_t*)0x7fff001fed21 = 0x96;
    *(uint64_t*)0x7fff001fed20 = v4267;

    // 0x181426055: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3733;

    // 0x18142608a: mov qword ptr [rdx + r15], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4346;

    // 0x18142609b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x85;
    *(uint8_t*)0x7fff001fed2e = 0xdb;
    *(uint8_t*)0x7fff001fed2d = 0x2d;
    *(uint8_t*)0x7fff001fed2c = 0x96;
    *(uint8_t*)0x7fff001fed2b = 0xa3;
    *(uint8_t*)0x7fff001fed2a = 0xce;
    *(uint8_t*)0x7fff001fed29 = 0xa;
    *(uint64_t*)0x7fff001fed28 = v4420;

    // 0x1814261b2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4734;

    // 0x1814261c5: and ecx, r8d
    *(bytes<0>*)<sym> = t420;

    // 0x1814261cb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t421;
    *(uint8_t*)0x7fff001fee1e = t422;
    *(uint8_t*)0x7fff001fee1d = t423;
    *(uint8_t*)0x7fff001fee1c = t424;
    *(uint8_t*)0x7fff001fee1b = t425;
    *(uint8_t*)0x7fff001fee1a = t426;
    *(uint8_t*)0x7fff001fee19 = t427;
    *(uint64_t*)0x7fff001fee18 = v4763;

    // 0x1814261fe: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t428;
    *(uint8_t*)0x7fff001fed3e = t429;
    *(uint8_t*)0x7fff001fed3d = t430;
    *(uint8_t*)0x7fff001fed3c = t431;
    *(uint8_t*)0x7fff001fed3b = t432;
    *(uint8_t*)0x7fff001fed3a = t433;
    *(uint8_t*)0x7fff001fed39 = t434;
    *(uint64_t*)0x7fff001fed38 = v4834;

    // 0x181426322: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5174;

    // 0x181426365: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5249;

    // 0x181426373: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t435;
    *(uint8_t*)0x7fff001fed5e = t436;
    *(uint8_t*)0x7fff001fed5d = t437;
    *(uint8_t*)0x7fff001fed5c = t438;
    *(uint8_t*)0x7fff001fed5b = t439;
    *(uint8_t*)0x7fff001fed5a = t440;
    *(uint8_t*)0x7fff001fed59 = t441;
    *(uint64_t*)0x7fff001fed58 = v5280;

    // 0x1814264ab: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x92d5ea3379536b7a;

    // 0x1814264e5: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xb6;
    *(uint8_t*)0x7fff001fed6e = 0xab;
    *(uint8_t*)0x7fff001fed6d = 0x6f;
    *(uint8_t*)0x7fff001fed6c = 0x6f;
    *(uint8_t*)0x7fff001fed6b = 0x35;
    *(uint8_t*)0x7fff001fed6a = 0xbb;
    *(uint8_t*)0x7fff001fed69 = 0xed;
    *(uint64_t*)0x7fff001fed68 = v5707;

    // 0x181426529: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t442;
    *(uint8_t*)0x7fff001fedfe = t443;
    *(uint8_t*)0x7fff001fedfd = t444;
    *(uint8_t*)0x7fff001fedfc = t445;
    *(uint8_t*)0x7fff001fedfb = t446;
    *(uint8_t*)0x7fff001fedfa = t447;
    *(uint8_t*)0x7fff001fedf9 = t448;
    *(uint64_t*)0x7fff001fedf8 = v5801;

    // 0x181426651: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5965;

    // 0x181426662: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5999;

    // 0x1814266ad: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t449;
    *(uint8_t*)0x7fff001fed76 = t450;
    *(uint8_t*)0x7fff001fed75 = t451;
    *(uint8_t*)0x7fff001fed74 = t452;
    *(uint8_t*)0x7fff001fed73 = t453;
    *(uint8_t*)0x7fff001fed72 = t454;
    *(uint8_t*)0x7fff001fed71 = t455;
    *(uint64_t*)0x7fff001fed70 = v5864;

    // 0x1814266e4: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x9f;
    *(uint8_t*)0x7fff001fee06 = 0x77;
    *(uint8_t*)0x7fff001fee05 = 0x41;
    *(uint8_t*)0x7fff001fee04 = 0xf4;
    *(uint8_t*)0x7fff001fee03 = 0x54;
    *(uint8_t*)0x7fff001fee02 = 0x8e;
    *(uint8_t*)0x7fff001fee01 = 0x73;
    *(uint64_t*)0x7fff001fee00 = v6345;

    // 0x181426722: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t456;
    *(uint8_t*)0x7fff001fedd6 = t457;
    *(uint8_t*)0x7fff001fedd5 = t458;
    *(uint8_t*)0x7fff001fedd4 = t459;
    *(uint8_t*)0x7fff001fedd3 = t460;
    *(uint8_t*)0x7fff001fedd2 = t461;
    *(uint8_t*)0x7fff001fedd1 = t462;
    *(uint64_t*)0x7fff001fedd0 = v6468;

    // 0x181426730: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t463;
    *(uint8_t*)0x7fff001fedde = t464;
    *(uint8_t*)0x7fff001feddd = t465;
    *(uint8_t*)0x7fff001feddc = t466;
    *(uint8_t*)0x7fff001feddb = t467;
    *(uint8_t*)0x7fff001fedda = t468;
    *(uint8_t*)0x7fff001fedd9 = t469;
    *(uint64_t*)0x7fff001fedd8 = v6493;

    // 0x181426740: mov eax, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x181426742: and eax, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x181426744: add eax, eax
    *(bytes<0>*)<sym> = t472;

    // 0x181426746: lea esi, [rbx + rcx]
    *(bytes<0>*)<sym> = t473;

    // 0x18142674f: and esi, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x181426752: neg eax
    *(bytes<0>*)<sym> = t475;

    // 0x181426754: lea edi, [rbx + rax]
    *(bytes<0>*)<sym> = t476;

    // 0x181426757: add edi, 0x5be715
    *(bytes<0>*)<sym> = t477;

    // 0x18142675d: and edi, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x181426774: and r13d, 0x1efce1f4
    *(bytes<0>*)<sym> = t479;

    // 0x18142677e: cmp esi, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x181426787: cmp edi, esi
    *(bytes<0>*)<sym> = t481;

    // 0x18142678d: add eax, r12d
    *(bytes<0>*)<sym> = t482;

    // 0x181426796: lea esi, [rax + r14]
    *(bytes<0>*)<sym> = t483;

    // 0x18142679c: and ecx, r11d
    *(bytes<0>*)<sym> = t484;

    // 0x18142679f: sub esi, r13d
    *(bytes<0>*)<sym> = t485;

    // 0x1814267a2: sub esi, r8d
    *(bytes<0>*)<sym> = t486;

    // 0x1814267a5: and r11d, esi
    *(bytes<0>*)<sym> = t487;

    // 0x1814267bd: cmp ecx, r14d
    *(bytes<0>*)<sym> = t488;

    // 0x1814267c4: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t489;

    // 0x1814267d2: cmp r11d, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x1814267e0: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t491;
    *(uint8_t*)0x7fff001fee46 = t492;
    *(uint8_t*)0x7fff001fee45 = t493;
    *(uint8_t*)0x7fff001fee44 = t494;
    *(uint8_t*)0x7fff001fee43 = t495;
    *(uint8_t*)0x7fff001fee42 = t496;
    *(uint8_t*)0x7fff001fee41 = t497;
    *(uint64_t*)0x7fff001fee40 = v6770;

    // 0x1814267e3: mov qword ptr [r14 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t498;
    *(uint8_t*)0x7fff001fee7e = t499;
    *(uint8_t*)0x7fff001fee7d = t500;
    *(uint8_t*)0x7fff001fee7c = t501;
    *(uint8_t*)0x7fff001fee7b = t502;
    *(uint8_t*)0x7fff001fee7a = t503;
    *(uint8_t*)0x7fff001fee79 = t504;
    *(uint64_t*)0x7fff001fee78 = v6001;

    // 0x1814267e7: mov qword ptr [r14 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t505;
    *(uint8_t*)0x7fff001feebe = t506;
    *(uint8_t*)0x7fff001feebd = t507;
    *(uint8_t*)0x7fff001feebc = t508;
    *(uint8_t*)0x7fff001feebb = t509;
    *(uint8_t*)0x7fff001feeba = t510;
    *(uint8_t*)0x7fff001feeb9 = t511;
    *(uint64_t*)0x7fff001feeb8 = v6217;

    // 0x1814267eb: mov qword ptr [r14 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t512;
    *(uint8_t*)0x7fff001feec6 = t513;
    *(uint8_t*)0x7fff001feec5 = t514;
    *(uint8_t*)0x7fff001feec4 = t515;
    *(uint8_t*)0x7fff001feec3 = t516;
    *(uint8_t*)0x7fff001feec2 = t517;
    *(uint8_t*)0x7fff001feec1 = t518;
    *(uint64_t*)0x7fff001feec0 = v6456;

    // 0x1814267f8: or r13d, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x1814267fb: neg r13d
    *(bytes<0>*)<sym> = t520;

    // 0x1814267fe: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t521;

    // 0x181426828: movzx eax, r12b
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x181426896: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t524;
    *(uint8_t*)0x7fff001fef0e = t525;
    *(uint8_t*)0x7fff001fef0d = t526;
    *(uint8_t*)0x7fff001fef0c = t527;
    *(uint8_t*)0x7fff001fef0b = t528;
    *(uint8_t*)0x7fff001fef0a = t529;
    *(uint8_t*)0x7fff001fef09 = t530;
    *(uint64_t*)0x7fff001fef08 = v7041;

    // 0x1814268a7: add qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x60;
    *(uint8_t*)0x7fff001fed96 = 0x89;
    *(uint8_t*)0x7fff001fed95 = 0x1e;
    *(uint8_t*)0x7fff001fed94 = 0xb;
    *(uint8_t*)0x7fff001fed93 = 0xab;
    *(uint8_t*)0x7fff001fed92 = 0x71;
    *(uint8_t*)0x7fff001fed91 = 0x90;
    *(uint64_t*)0x7fff001fed90 = 0x60891e0bab7190be;

    // 0x1814268f0: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7136;

    // 0x181426904: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7173;

    // 0x18142690e: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7200;

    // 0x1814269ca: mov qword ptr [r13 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t531;
    *(uint8_t*)0x7fff001fef3e = t532;
    *(uint8_t*)0x7fff001fef3d = t533;
    *(uint8_t*)0x7fff001fef3c = t534;
    *(uint8_t*)0x7fff001fef3b = t535;
    *(uint8_t*)0x7fff001fef3a = t536;
    *(uint8_t*)0x7fff001fef39 = t537;
    *(uint64_t*)0x7fff001fef38 = v7410;

    // 0x1814269f3: mov qword ptr [r13 + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v7481;

    // 0x181426a70: mov qword ptr [r13 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t538;
    *(uint8_t*)0x7fff001fefde = t539;
    *(uint8_t*)0x7fff001fefdd = t540;
    *(uint8_t*)0x7fff001fefdc = t541;
    *(uint8_t*)0x7fff001fefdb = t542;
    *(uint8_t*)0x7fff001fefda = t543;
    *(uint8_t*)0x7fff001fefd9 = t544;
    *(uint64_t*)0x7fff001fefd8 = v7610;

    // 0x181426a8b: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7639;

    // 0x1803d0f10: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x1803d0f15;

    // 0x1803d0f1d: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x1803d0f22;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t545;
    *(uint8_t*)0x7fff001feff6 = t546;
    *(uint8_t*)0x7fff001feff5 = t547;
    *(uint8_t*)0x7fff001feff4 = t548;
    *(uint8_t*)0x7fff001feff3 = t549;
    *(uint8_t*)0x7fff001feff2 = t550;
    *(uint8_t*)0x7fff001feff1 = t551;
    *(uint64_t*)0x7fff001feff0 = v7796;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t552;
    *(uint8_t*)0x7fff001fefee = t553;
    *(uint8_t*)0x7fff001fefed = t554;
    *(uint8_t*)0x7fff001fefec = t555;
    *(uint8_t*)0x7fff001fefeb = t556;
    *(uint8_t*)0x7fff001fefea = t557;
    *(uint8_t*)0x7fff001fefe9 = t558;
    *(uint64_t*)0x7fff001fefe8 = v7800;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t559;
    *(uint8_t*)0x7fff001fefe6 = t560;
    *(uint8_t*)0x7fff001fefe5 = t561;
    *(uint8_t*)0x7fff001fefe4 = t562;
    *(uint8_t*)0x7fff001fefe3 = t563;
    *(uint8_t*)0x7fff001fefe2 = t564;
    *(uint8_t*)0x7fff001fefe1 = t565;
    *(uint64_t*)0x7fff001fefe0 = v7820;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v7810;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t573;
    *(uint8_t*)0x7fff001fefd6 = t574;
    *(uint8_t*)0x7fff001fefd5 = t575;
    *(uint8_t*)0x7fff001fefd4 = t576;
    *(uint8_t*)0x7fff001fefd3 = t577;
    *(uint8_t*)0x7fff001fefd2 = t578;
    *(uint8_t*)0x7fff001fefd1 = t579;
    *(uint64_t*)0x7fff001fefd0 = v7816;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t580;
    *(uint8_t*)0x7fff001fefce = t581;
    *(uint8_t*)0x7fff001fefcd = t582;
    *(uint8_t*)0x7fff001fefcc = t583;
    *(uint8_t*)0x7fff001fefcb = t584;
    *(uint8_t*)0x7fff001fefca = t585;
    *(uint8_t*)0x7fff001fefc9 = t586;
    *(uint64_t*)0x7fff001fefc8 = v7774;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t587;
    *(uint8_t*)0x7fff001fefc6 = t588;
    *(uint8_t*)0x7fff001fefc5 = t589;
    *(uint8_t*)0x7fff001fefc4 = t590;
    *(uint8_t*)0x7fff001fefc3 = t591;
    *(uint8_t*)0x7fff001fefc2 = t592;
    *(uint8_t*)0x7fff001fefc1 = t593;
    *(uint64_t*)0x7fff001fefc0 = v7830;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t594;
    *(uint8_t*)0x7fff001fefbe = t595;
    *(uint8_t*)0x7fff001fefbd = t596;
    *(uint8_t*)0x7fff001fefbc = t597;
    *(uint8_t*)0x7fff001fefbb = t598;
    *(uint8_t*)0x7fff001fefba = t599;
    *(uint8_t*)0x7fff001fefb9 = t600;
    *(uint64_t*)0x7fff001fefb8 = v7808;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v7956;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v7956;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v7958;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8061;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v8003;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t608;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t609;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t610;
    *(uint8_t*)0x7fff001fefae = t611;
    *(uint8_t*)0x7fff001fefad = t612;
    *(uint8_t*)0x7fff001fefac = t613;
    *(uint8_t*)0x7fff001fefab = t614;
    *(uint8_t*)0x7fff001fefaa = t615;
    *(uint8_t*)0x7fff001fefa9 = t616;
    *(uint64_t*)0x7fff001fefa8 = v8080;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t617;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t618;
    *(uint8_t*)0x7fff001fefa6 = t619;
    *(uint8_t*)0x7fff001fefa5 = t620;
    *(uint8_t*)0x7fff001fefa4 = t621;
    *(uint8_t*)0x7fff001fefa3 = t622;
    *(uint8_t*)0x7fff001fefa2 = t623;
    *(uint8_t*)0x7fff001fefa1 = t624;
    *(uint64_t*)0x7fff001fefa0 = v7802;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x57523b773efa9e0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x57523b773efa9e11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x57523b773efa9e13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x57523b773efa9e15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x57523b773efa9e17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x57523b773efa9e19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x57523b773efa9e1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x57523b773efa9e1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x57523b773efa9e1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x57523b773efa9e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x57523b773efa9e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x57523b773efa9e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x57523b773efa9e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x57523b773efa9e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x57523b773efa9e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x57523b773efa9e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x57523b773efa9e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x57523b773efa9e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x57523b773efa9e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x57523b773efa9e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x57523b773efa9e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x57523b773efa9e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x57523b773efa9e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x57523b773efa9e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x57523b773efa9e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x57523b773efa9e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x57523b773efa9e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x57523b773efa9e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x57523b773efa9e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x57523b773efa9e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x57523b773efa9e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x57523b773efa9e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x57523b773efa9e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x57523b773efa9e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x57523b773efa9e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x57523b773efa9e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x57523b773efa9e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x57523b773efa9e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x57523b773efa9e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x57523b773efa9e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x57523b773efa9e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x57523b773efa9e61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x57523b773efa9e63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;
```
