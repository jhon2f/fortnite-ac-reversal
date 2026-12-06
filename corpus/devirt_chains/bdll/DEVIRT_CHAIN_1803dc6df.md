# Devirtualized pseudocode — chain bdll_1803dc6df

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dc6df` |
| seed | `0xf08ebe47c6e5809` |
| insns_emulated | `3674` |
| expected_insns | `1076` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803afa9b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3276 |
| raw mem_writes | 3231 |
| stmts after lifting | 6507 |
| constant-only writes before fold | 4192 |
| constant-only writes after fold  | 4192 |
| byte-stores coalesced | 337 |
| stmts killed by DCE | 2923 |
| CSE duplicate RHS avoided | 44 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff1c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3239 + v3220)
    t2 = (v3299 + v3280)
    t3 = (v3475 * v3382)
    t4 = (v3481 & v3464)
    t5 = (v3490 + 0x18)
    t6 = (v3492 & v3464)
    t7 = (v3514 >> 0x24)
    t8 = zext<?>(v3525)
    t9 = concat(0x0, (((~(v3543) & ~(v3547)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3559)
   t11 = (v3560 << 0x24)
   t12 = (v3500 - v3460)
   t13 = (v3575 + v3568)
   t14 = (v3658 + 0x18)
   t15 = zext<?>(v3675)
   t16 = (v3656 & v3464)
   t17 = concat(0x0, (((~(v3707) & ~(v3711)) == 1) ? 0x1 : 0x0))
   t18 = (v3660 & v3464)
   t19 = zext<?>(v3730)
   t20 = (v3731 << 0x24)
   t21 = (v3715 - v3622)
   t22 = (v3746 + v3739)
   t23 = (v3762 * v3369)
   t24 = zext<?>(v3785)
   t25 = concat(extract<63:8>(v3786), extract<7:0>(v3764))
   t26 = zext<?>(v3809)
   t27 = zext<?>(v3812)
   t28 = concat(extract<63:8>(v3813), 0x0)
   t29 = concat(extract<63:8>(v3790), (extract<7:0>(v3764) & 0x7))
   t30 = zext<?>(v3876)
   t31 = zext<?>(v3879)
   t32 = concat(0x0, extract<7:0>(v3879))
   t33 = concat(0x0, (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0))
   t34 = concat(extract<63:8>(v3786), (extract<7:0>(v3764) & 0x7))
   t35 = concat(extract<63:8>(v3790), 0x0)
   t36 = concat(0x0, (extract<7:0>(v3879) + (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)))
   t37 = zext<?>(v3930)
   t38 = zext<?>(v3949)
   t39 = concat(0x0, ((extract<7:0>(v3879) + (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) << 0x3))
   t40 = concat(0x0, (((extract<7:0>(v3879) + (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v3764) & 0x7)))
   t41 = concat(extract<63:8>(v3931), ((extract<7:0>(v3879) + (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) & 0x7))
   t42 = concat(extract<63:8>(v3950), ((extract<7:0>(v3879) + (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) & 0x7))
   t43 = zext<?>(v4018)
   t44 = concat(extract<63:8>(v4019), (extract<7:0>(v3788) >> 0x6))
   t45 = concat(0x0, (((~(v4037) & ~(v4041)) == 1) ? 0x1 : 0x0))
   t46 = concat(extract<63:8>(v3880), (extract<7:0>(v3879) + (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)))
   t47 = concat(extract<63:8>(v3880), ((v4058 == 1) ? 0x1 : 0x0))
   t48 = concat(extract<63:8>(v3880), (((v4058 == 1) ? 0x1 : 0x0) & (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)))
   t49 = concat(extract<63:8>(v3880), ((((v4058 == 1) ? 0x1 : 0x0) & (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) | (((~(v4037) & ~(v4041)) == 1) ? 0x1 : 0x0)))
   t50 = concat(extract<63:8>(v3931), 0x0)
   t51 = concat(extract<63:8>(v3813), 0x1)
   t52 = concat(extract<63:8>(v4019), ((extract<7:0>(v3788) >> 0x6) + ((((v4058 == 1) ? 0x1 : 0x0) & (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) | (((~(v4037) & ~(v4041)) == 1) ? 0x1 : 0x0))))
   t53 = concat(extract<63:8>(v4019), (((extract<7:0>(v3788) >> 0x6) + ((((v4058 == 1) ? 0x1 : 0x0) & (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) | (((~(v4037) & ~(v4041)) == 1) ? 0x1 : 0x0))) << 0x6))
   t54 = concat(0x0, ((((extract<7:0>(v3879) + (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v3764) & 0x7)) & 0x3f))
   t55 = concat(0x0, (((((extract<7:0>(v3879) + (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v3764) & 0x7)) & 0x3f) | (((extract<7:0>(v3788) >> 0x6) + ((((v4058 == 1) ? 0x1 : 0x0) & (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) | (((~(v4037) & ~(v4041)) == 1) ? 0x1 : 0x0))) << 0x6)))
   t56 = (v4620 ^ v4616)
   t57 = (v4622 * v4616)
   t58 = (v4633 >> 0x3c)
   t59 = (v4642 >> 0x20)
   t60 = (v4644 >> (zext<64>(extract<7:0>(v4635)) & 0x3f))
   t61 = (v4651 ^ v4629)
   t62 = (v4668 * v4616)
   t63 = (v4681 ^ v4679)
   t64 = (v4683 * v4679)
   t65 = (v4694 >> 0x3c)
   t66 = (v4703 >> 0x20)
   t67 = (v4705 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
   t68 = (v4712 ^ v4690)
   t69 = (v4719 * v4679)
   t70 = (v4675 ^ v4726)
   t71 = (v4739 ^ v4737)
   t72 = (v4741 * v4737)
   t73 = (v4752 >> 0x3c)
   t74 = (v4761 >> 0x20)
   t75 = (v4763 >> (zext<64>(extract<7:0>(v4754)) & 0x3f))
   t76 = (v4777 ^ v4730)
   t77 = (v4770 ^ v4748)
   t78 = (v4786 * v4737)
   t79 = (v4793 ^ v4726)
   t80 = (v4815 ^ v4797)
   t81 = (v4817 | v4779)
   t82 = concat(0x0, ((v4861 == 1) ? 0x1 : 0x0))
   t83 = (v4867 ^ v4865)
   t84 = (v4869 * v4865)
   t85 = (v4880 >> 0x3c)
   t86 = (v4889 >> 0x20)
   t87 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
   t88 = (v4898 ^ v4876)
   t89 = (v4905 * v4865)
   t90 = (v4912 ^ v4726)
   t91 = concat(0x0, ((v4931 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4937)
   t93 = (v4660 * v4938)
   t94 = (v4956 + v4841)
   t95 = (v5002 - v4824)
   t96 = (v6421 ^ v6419)
   t97 = (v6423 * v6419)
   t98 = (v6434 >> 0x3c)
   t99 = (v6443 >> 0x20)
  t100 = (v6445 >> (zext<64>(extract<7:0>(v6436)) & 0x3f))
  t101 = (v6452 ^ v6430)
  t102 = (v6475 * v6419)
  t103 = (v6482 ^ v4726)
  t104 = (v6486 - v5500)
  t105 = (v6493 - v5569)
  t106 = (v6501 - v5806)
  t107 = (v6533 + v6525)
  t108 = (v6610 + v3241)
  t109 = (v6650 - v6633)
  t110 = (v6666 + v6658)
  t111 = (v6612 - v6633)
  t112 = (v6737 - v6695)
  t113 = (v6685 - v6633)
  t114 = (v6757 - v6695)
  t115 = (v6765 - v6753)
  t116 = (v6781 + v6773)
  t117 = (v6795 + v6633)
  t118 = (v6803 + v6695)
  t119 = (v6811 + v6753)
  t120 = (v6827 + v6819)
  t121 = (v6886 & v6888)
  t122 = (v6890 + v6890)
  t123 = (v6888 + v6905)
  t124 = (v6907 - v6897)
  t125 = (v6909 & v6919)
  t126 = (v6928 >> 0x25)
  t127 = (v6888 >> 0x24)
  t128 = zext<?>(v6944)
  t129 = zext<?>(v6960)
  t130 = (v6911 & v6919)
  t131 = zext<?>(v6984)
  t132 = zext<?>(v6993)
  t133 = (v6994 << 0x25)
  t134 = (v7002 | v6969)
  t135 = (v7090 - v7041)
  t136 = (v7119 + v7111)
  t137 = (v7129 - v7009)
  t138 = (v7098 + v7158)
  t139 = (v7020 - v7162)
  t140 = (v7225 * v7227)
  t141 = (v7229 - v7009)
  t142 = (v7227 - v7009)
  t143 = (v7247 - v7243)
  t144 = (v7009 + v7152)
  t145 = -(v7322)
  t146 = (v7152 + v7334)
  t147 = (v7346 - v7338)
  t148 = zext<?>(v7393)
  t149 = (v7401 * v7394)
  t150 = (v7403 - v7322)
  t151 = (v7411 - v7334)
  t152 = (v7419 - v7407)
  t153 = (v7407 + v7334)
  t154 = (v7324 - v7435)
  t155 = (v7435 + v7322)
  t156 = (v7508 - v7512)
  t157 = (v7526 + v7524)
  t158 = (v7536 - v7041)
  t159 = (v7544 - v7158)
  t160 = (v7183 + v7512)
  t161 = (v7552 - v7512)
  t162 = (v7596 + v7588)
  t163 = (v7635 + v7633)
  t164 = (v7651 - v7647)
  t165 = (v7653 + v7633)
  t166 = (v7637 - v7647)
  t167 = (v7677 - v7673)
  t168 = (v7699 + v7685)
  t169 = (v7661 - v7673)
  t170 = (v7701 + v7673)
  t171 = (v7709 - v7695)
  t172 = (v7717 + v7695)
  t173 = (v7741 + v7733)
  t174 = (v7840 + v7243)
  t175 = (v7842 + v7009)
  t176 = (v8501 + v8482)
  t177 = zext<?>(v9421)
  t178 = zext<?>(v9465)
  t179 = zext<?>(v9473)
  t180 = zext<?>(v9481)
  t181 = zext<?>(v9511)
  t182 = zext<?>(v9521)
  t183 = zext<?>(v9582)
  t184 = zext<?>(v9606)
  t185 = zext<?>(v9614)
  t186 = zext<?>(v9622)
  t187 = zext<?>(v9639)
  t188 = zext<?>(v9804)
  t189 = zext<?>(v9812)
  t190 = zext<?>(v9820)
  t191 = zext<?>(v9839)
  t192 = zext<?>(v9848)
  t193 = (v11356 * v8587)
  t194 = (v11373 + v11358)
  t195 = concat(0xfffffffffffffe, v9875)
  t196 = zext<?>(v12047)
  t197 = concat(extract<63:8>(v12048), (v9875 >> 0x3))
  t198 = zext<?>(v12057)
  t199 = concat(extract<63:8>(v12058), (v9875 >> 0x2))
  t200 = concat(extract<63:8>(v12058), ((v9875 >> 0x2) & 0x3))
  t201 = zext<?>(v12074)
  t202 = concat(0x0, ((v12082 == 1) ? 0x1 : 0x0))
  t203 = concat(extract<63:8>(v12048), ((v9875 >> 0x3) + ((v12082 == 1) ? 0x1 : 0x0)))
  t204 = zext<?>(v12094)
  t205 = concat(extract<63:8>(v12095), (extract<7:0>((0x1 + v12086)) - ((v9875 >> 0x2) & 0x3)))
  t206 = zext<?>(v12107)
  t207 = concat(extract<63:8>(v12095), ((extract<7:0>((0x1 + v12086)) - ((v9875 >> 0x2) & 0x3)) << 0x3))
  t208 = concat(extract<63:8>(v12075), (extract<7:0>((0x4 + v11763)) & 0x7))
  t209 = concat(extract<63:8>(v12075), ((extract<7:0>((0x4 + v11763)) & 0x7) | ((extract<7:0>((0x1 + v12086)) - ((v9875 >> 0x2) & 0x3)) << 0x3)))
  t210 = concat(extract<63:8>(v12097), (extract<7:0>((0x1 + v12086)) & 0x7))
  t211 = concat(extract<63:8>(v12108), ((extract<7:0>((0x1 + v12086)) - ((v9875 >> 0x2) & 0x3)) & 0x7))
  t212 = zext<?>(v12145)
  t213 = concat(extract<63:8>(v12146), (v9875 >> 0x6))
  t214 = concat(0xfffffffffffffe, (v9875 >> 0x5))
  t215 = concat(0xfffffffffffffe, ((v9875 >> 0x5) & 0x2))
  t216 = concat(extract<63:8>(v12048), ((v12174 == 1) ? 0x1 : 0x0))
  t217 = concat(extract<63:8>(v12048), (((v12174 == 1) ? 0x1 : 0x0) & ((v12082 == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, ((v12190 == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, (((v12190 == 1) ? 0x1 : 0x0) | (((v12174 == 1) ? 0x1 : 0x0) & ((v12082 == 1) ? 0x1 : 0x0))))
  t220 = concat(extract<63:8>(v12048), (((~(v12203) & ~(v12207)) == 1) ? 0x1 : 0x0))
  t221 = concat(extract<63:8>(v12048), ((((~(v12203) & ~(v12207)) == 1) ? 0x1 : 0x0) | ((v9875 >> 0x5) & 0x2)))
  t222 = concat(0x0, ((((v12190 == 1) ? 0x1 : 0x0) | (((v12174 == 1) ? 0x1 : 0x0) & ((v12082 == 1) ? 0x1 : 0x0))) + (v9875 >> 0x6)))
  t223 = concat(0x0, (((((v12190 == 1) ? 0x1 : 0x0) | (((v12174 == 1) ? 0x1 : 0x0) & ((v12082 == 1) ? 0x1 : 0x0))) + (v9875 >> 0x6)) - ((((~(v12203) & ~(v12207)) == 1) ? 0x1 : 0x0) | ((v9875 >> 0x5) & 0x2))))
  t224 = concat(0x0, ((((((v12190 == 1) ? 0x1 : 0x0) | (((v12174 == 1) ? 0x1 : 0x0) & ((v12082 == 1) ? 0x1 : 0x0))) + (v9875 >> 0x6)) - ((((~(v12203) & ~(v12207)) == 1) ? 0x1 : 0x0) | ((v9875 >> 0x5) & 0x2))) << 0x6))
  t225 = concat(extract<63:8>(v12075), (((extract<7:0>((0x4 + v11763)) & 0x7) | ((extract<7:0>((0x1 + v12086)) - ((v9875 >> 0x2) & 0x3)) << 0x3)) & 0x3f))
  t226 = concat(extract<63:8>(v12075), ((((extract<7:0>((0x4 + v11763)) & 0x7) | ((extract<7:0>((0x1 + v12086)) - ((v9875 >> 0x2) & 0x3)) << 0x3)) & 0x3f) | ((((((v12190 == 1) ? 0x1 : 0x0) | (((v12174 == 1) ? 0x1 : 0x0) & ((v12082 == 1) ? 0x1 : 0x0))) + (v9875 >> 0x6)) - ((((~(v12203) & ~(v12207)) == 1) ? 0x1 : 0x0) | ((v9875 >> 0x5) & 0x2))) << 0x6)))
  t227 = concat(extract<63:8>(v12075), (((((extract<7:0>((0x4 + v11763)) & 0x7) | ((extract<7:0>((0x1 + v12086)) - ((v9875 >> 0x2) & 0x3)) << 0x3)) & 0x3f) | ((((((v12190 == 1) ? 0x1 : 0x0) | (((v12174 == 1) ? 0x1 : 0x0) & ((v12082 == 1) ? 0x1 : 0x0))) + (v9875 >> 0x6)) - ((((~(v12203) & ~(v12207)) == 1) ? 0x1 : 0x0) | ((v9875 >> 0x5) & 0x2))) << 0x6)) + 0x40))
  t228 = (v14156 ^ v14152)
  t229 = (v14158 * v14152)
  t230 = (v14169 >> 0x3c)
  t231 = (v14178 >> 0x20)
  t232 = (v14180 >> (zext<64>(extract<7:0>(v14171)) & 0x3f))
  t233 = (v14187 ^ v14165)
  t234 = (v14204 * v14152)
  t235 = (v14217 ^ v14215)
  t236 = (v14219 * v14215)
  t237 = (v14230 >> 0x3c)
  t238 = (v14239 >> 0x20)
  t239 = (v14241 >> (zext<64>(extract<7:0>(v14232)) & 0x3f))
  t240 = (v14248 ^ v14226)
  t241 = (v14255 * v14215)
  t242 = (v14211 ^ v14262)
  t243 = (v14361 ^ v14357)
  t244 = (v14363 * v14357)
  t245 = (v14374 >> 0x3c)
  t246 = (v14383 >> 0x20)
  t247 = (v14385 >> (zext<64>(extract<7:0>(v14376)) & 0x3f))
  t248 = (v14392 ^ v14370)
  t249 = (v14399 * v14357)
  t250 = (v14406 ^ v14262)
  t251 = concat(0x2dd5d1c51aa96d, ((v14425 == 1) ? 0x1 : 0x0))
  t252 = (v14435 ^ v14433)
  t253 = (v14437 * v14433)
  t254 = (v14448 >> 0x3c)
  t255 = (v14457 >> 0x20)
  t256 = (v14459 >> (zext<64>(extract<7:0>(v14450)) & 0x3f))
  t257 = (v14466 ^ v14444)
  t258 = (v14473 * v14433)
  t259 = (v14480 ^ v14262)
  t260 = concat(extract<63:8>(v14154), ((v14499 == 1) ? 0x1 : 0x0))
  t261 = (v14359 ^ v14507)
  t262 = (v14509 * v14507)
  t263 = (v14520 >> 0x3c)
  t264 = (v14529 >> 0x20)
  t265 = (v14531 >> (zext<64>(extract<7:0>(v14522)) & 0x3f))
  t266 = (v14538 ^ v14516)
  t267 = (v14562 * v14507)
  t268 = (v14569 ^ v14262)
  t269 = (v14573 - v13695)
  t270 = (v14612 + v14604)
  t271 = concat(0x2dd5d1c51aa96d, (((v14425 == 1) ? 0x1 : 0x0) & ((v14351 == 1) ? 0x1 : 0x0)))
  t272 = concat(0x2dd5d1c51aa96d, ((((v14425 == 1) ? 0x1 : 0x0) & ((v14351 == 1) ? 0x1 : 0x0)) & ((v14499 == 1) ? 0x1 : 0x0)))
  t273 = zext<?>(v14637)
  t274 = (v14852 - v14854)
  t275 = -(v14854)
  t276 = (v14923 - v14884)
  t277 = (v14884 + v14854)
  t278 = zext<?>(v14991)
  t279 = zext<?>(v15005)
  t280 = zext<?>(v15014)
  t281 = (v15023 * v15015)
  t282 = (v15029 * v15015)
  t283 = (v15035 + v15031)
  t284 = (v15077 + v15069)
  t285 = (v15091 + v15069)
  t286 = (v15093 - v15087)
  t287 = (v15079 - v15087)
  t288 = (v15141 - v15087)
  t289 = (v15131 + v15087)
  t290 = (v15228 - v15230)
  t291 = (v15246 + v15244)
  t292 = (v15248 - v15230)
  t293 = (v15256 - v15240)
  t294 = (v15240 + v9313)
  t295 = (v15327 - v15320)
  t296 = (v15337 + v15329)
  t297 = (v15367 + v15361)
  t298 = concat(0x0, ((v14499 == 1) ? 0x1 : 0x0))
  t299 = concat(0x0, (((v14499 == 1) ? 0x1 : 0x0) & ((v14425 == 1) ? 0x1 : 0x0)))
  t300 = concat(0x0, ((((v14499 == 1) ? 0x1 : 0x0) & ((v14425 == 1) ? 0x1 : 0x0)) & ((v14351 == 1) ? 0x1 : 0x0)))
  t301 = zext<?>(v15627)
  t302 = zext<?>(v15640)
  t303 = (v16037 & 0xffffffffffffff00)
  t304 = (v16039 - v16035)
  t305 = (v16046 + v15881)
  t306 = -(v16035)
  t307 = (v16054 - v16072)
  t308 = (v16035 + v16090)
  t309 = -(v16090)
  t310 = zext<?>(v16817)
  t311 = zext<?>(v17148)
  t312 = zext<?>(v17209)
  t313 = zext<?>(v17270)
  t314 = zext<?>(v17301)
  t315 = zext<?>(v17422)
  t316 = (v20522 - v20533)
  t317 = -(v20640)
  t318 = -(v20720)
  t319 = extract<63:56>(v2059)
  t320 = extract<55:48>(v2059)
  t321 = extract<47:40>(v2059)
  t322 = extract<39:32>(v2059)
  t323 = extract<31:24>(v2059)
  t324 = extract<23:16>(v2059)
  t325 = extract<15:8>(v2059)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2048)
  t341 = extract<55:48>(v2048)
  t342 = extract<47:40>(v2048)
  t343 = extract<39:32>(v2048)
  t344 = extract<31:24>(v2048)
  t345 = extract<23:16>(v2048)
  t346 = extract<15:8>(v2048)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2054)
  t362 = extract<55:48>(v2054)
  t363 = extract<47:40>(v2054)
  t364 = extract<39:32>(v2054)
  t365 = extract<31:24>(v2054)
  t366 = extract<23:16>(v2054)
  t367 = extract<15:8>(v2054)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2247)
  t376 = extract<55:48>(v2247)
  t377 = extract<47:40>(v2247)
  t378 = extract<39:32>(v2247)
  t379 = extract<31:24>(v2247)
  t380 = extract<23:16>(v2247)
  t381 = extract<15:8>(v2247)
  t382 = extract<63:56>(v2058)
  t383 = extract<55:48>(v2058)
  t384 = extract<47:40>(v2058)
  t385 = extract<39:32>(v2058)
  t386 = extract<31:24>(v2058)
  t387 = extract<23:16>(v2058)
  t388 = extract<15:8>(v2058)
  t389 = extract<63:56>(v2053)
  t390 = extract<55:48>(v2053)
  t391 = extract<47:40>(v2053)
  t392 = extract<39:32>(v2053)
  t393 = extract<31:24>(v2053)
  t394 = extract<23:16>(v2053)
  t395 = extract<15:8>(v2053)
  t396 = extract<63:56>(v2057)
  t397 = extract<55:48>(v2057)
  t398 = extract<47:40>(v2057)
  t399 = extract<39:32>(v2057)
  t400 = extract<31:24>(v2057)
  t401 = extract<23:16>(v2057)
  t402 = extract<15:8>(v2057)
  t403 = extract<63:56>(v3241)
  t404 = extract<55:48>(v3241)
  t405 = extract<47:40>(v3241)
  t406 = extract<39:32>(v3241)
  t407 = extract<31:24>(v3241)
  t408 = extract<23:16>(v3241)
  t409 = extract<15:8>(v3241)
  t410 = extract<63:56>(v3301)
  t411 = extract<55:48>(v3301)
  t412 = extract<47:40>(v3301)
  t413 = extract<39:32>(v3301)
  t414 = extract<31:24>(v3301)
  t415 = extract<23:16>(v3301)
  t416 = extract<15:8>(v3301)
  t417 = extract<63:56>(v3369)
  t418 = extract<55:48>(v3369)
  t419 = extract<47:40>(v3369)
  t420 = extract<39:32>(v3369)
  t421 = extract<31:24>(v3369)
  t422 = extract<23:16>(v3369)
  t423 = extract<15:8>(v3369)
  t424 = extract<63:56>(v3382)
  t425 = extract<55:48>(v3382)
  t426 = extract<47:40>(v3382)
  t427 = extract<39:32>(v3382)
  t428 = extract<31:24>(v3382)
  t429 = extract<23:16>(v3382)
  t430 = extract<15:8>(v3382)
  t431 = extract<63:56>(v3395)
  t432 = extract<55:48>(v3395)
  t433 = extract<47:40>(v3395)
  t434 = extract<39:32>(v3395)
  t435 = extract<31:24>(v3395)
  t436 = extract<23:16>(v3395)
  t437 = extract<15:8>(v3395)
  t438 = extract<63:56>(v3421)
  t439 = extract<55:48>(v3421)
  t440 = extract<47:40>(v3421)
  t441 = extract<39:32>(v3421)
  t442 = extract<31:24>(v3421)
  t443 = extract<23:16>(v3421)
  t444 = extract<15:8>(v3421)
  t445 = extract<63:56>(v3434)
  t446 = extract<55:48>(v3434)
  t447 = extract<47:40>(v3434)
  t448 = extract<39:32>(v3434)
  t449 = extract<31:24>(v3434)
  t450 = extract<23:16>(v3434)
  t451 = extract<15:8>(v3434)
  t452 = extract<31:0>(v3518)
  t453 = -(v3483)
  t454 = (v3500 - v3483)
  t455 = ((extract<31:0>(v3549) + v3525) + zext<?>(v3553))
  t456 = extract<63:56>(v3516)
  t457 = extract<55:48>(v3516)
  t458 = extract<47:40>(v3516)
  t459 = extract<39:32>(v3516)
  t460 = extract<31:24>(v3516)
  t461 = extract<23:16>(v3516)
  t462 = extract<15:8>(v3516)
  t463 = -(v3691)
  t464 = (v3715 - 0x18)
  t465 = ((extract<31:0>(v3713) + v3675) + zext<?>(v3724))
  t466 = extract<31:0>(v3764)
  t467 = extract<31:0>(v3788)
  t468 = (v3809 >> 0x2)
  t469 = (v3876 >> 0x3)
  t470 = -((extract<7:0>(v3764) & 0x7))
  t471 = extract<31:0>(v3922)
  t472 = extract<31:0>(v3941)
  t473 = extract<63:56>(v3788)
  t474 = extract<55:48>(v3788)
  t475 = extract<47:40>(v3788)
  t476 = extract<39:32>(v3788)
  t477 = extract<31:24>(v3788)
  t478 = extract<23:16>(v3788)
  t479 = extract<15:8>(v3788)
  t480 = -(((extract<7:0>(v3879) + (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) & 0x7))
  t481 = ((extract<7:0>(v3879) + (((~(v3897) & ~(v3901)) == 1) ? 0x1 : 0x0)) & 0x7)
  t482 = extract<63:56>(v4726)
  t483 = extract<55:48>(v4726)
  t484 = extract<47:40>(v4726)
  t485 = extract<39:32>(v4726)
  t486 = extract<31:24>(v4726)
  t487 = extract<23:16>(v4726)
  t488 = extract<15:8>(v4726)
  t489 = (v4916 - v4923)
  t490 = (extract<31:0>(v4935) & extract<31:0>(v4863))
  t491 = extract<63:56>(v4938)
  t492 = extract<55:48>(v4938)
  t493 = extract<47:40>(v4938)
  t494 = extract<39:32>(v4938)
  t495 = extract<31:24>(v4937)
  t496 = extract<23:16>(v4937)
  t497 = extract<15:8>(v4937)
  t498 = extract<63:56>(v6854)
  t499 = extract<55:48>(v6854)
  t500 = extract<47:40>(v6854)
  t501 = extract<39:32>(v6854)
  t502 = extract<31:24>(v6854)
  t503 = extract<23:16>(v6854)
  t504 = extract<15:8>(v6854)
  t505 = (extract<31:0>(v6937) & 0x222816d)
  t506 = (v6921 - v6905)
  t507 = (extract<31:0>(v6930) + zext<?>(v6954))
  t508 = (v6921 - v6969)
  t509 = (v6960 - (v6944 + zext<?>(v6978)))
  t510 = (v6984 + 0x51140b6)
  t511 = extract<63:56>(v7041)
  t512 = extract<55:48>(v7041)
  t513 = extract<47:40>(v7041)
  t514 = extract<39:32>(v7041)
  t515 = extract<31:24>(v7041)
  t516 = extract<23:16>(v7041)
  t517 = extract<15:8>(v7041)
  t518 = extract<63:56>(v7131)
  t519 = extract<55:48>(v7131)
  t520 = extract<47:40>(v7131)
  t521 = extract<39:32>(v7131)
  t522 = extract<31:24>(v7131)
  t523 = extract<23:16>(v7131)
  t524 = extract<15:8>(v7131)
  t525 = extract<63:56>(v7164)
  t526 = extract<55:48>(v7164)
  t527 = extract<47:40>(v7164)
  t528 = extract<39:32>(v7164)
  t529 = extract<31:24>(v7164)
  t530 = extract<23:16>(v7164)
  t531 = extract<15:8>(v7164)
  t532 = extract<63:56>(v7263)
  t533 = extract<55:48>(v7263)
  t534 = extract<47:40>(v7263)
  t535 = extract<39:32>(v7263)
  t536 = extract<31:24>(v7263)
  t537 = extract<23:16>(v7263)
  t538 = extract<15:8>(v7263)
  t539 = extract<63:56>(v7303)
  t540 = extract<55:48>(v7303)
  t541 = extract<47:40>(v7303)
  t542 = extract<39:32>(v7303)
  t543 = extract<31:24>(v7303)
  t544 = extract<23:16>(v7303)
  t545 = extract<15:8>(v7303)
  t546 = (extract<31:0>(v7391) >> 0xa)
  t547 = extract<63:56>(v7487)
  t548 = extract<55:48>(v7487)
  t549 = extract<47:40>(v7487)
  t550 = extract<39:32>(v7487)
  t551 = extract<31:24>(v7487)
  t552 = extract<23:16>(v7487)
  t553 = extract<15:8>(v7487)
  t554 = extract<63:56>(v7612)
  t555 = extract<55:48>(v7612)
  t556 = extract<47:40>(v7612)
  t557 = extract<39:32>(v7612)
  t558 = extract<31:24>(v7612)
  t559 = extract<23:16>(v7612)
  t560 = extract<15:8>(v7612)
  t561 = extract<63:56>(v7755)
  t562 = extract<55:48>(v7755)
  t563 = extract<47:40>(v7755)
  t564 = extract<39:32>(v7755)
  t565 = extract<31:24>(v7755)
  t566 = extract<23:16>(v7755)
  t567 = extract<15:8>(v7755)
  t568 = extract<63:56>(v7827)
  t569 = extract<55:48>(v7827)
  t570 = extract<47:40>(v7827)
  t571 = extract<39:32>(v7827)
  t572 = extract<31:24>(v7827)
  t573 = extract<23:16>(v7827)
  t574 = extract<15:8>(v7827)
  t575 = extract<63:56>(v7850)
  t576 = extract<55:48>(v7850)
  t577 = extract<47:40>(v7850)
  t578 = extract<39:32>(v7850)
  t579 = extract<31:24>(v7850)
  t580 = extract<23:16>(v7850)
  t581 = extract<15:8>(v7850)
  t582 = extract<63:56>(v8283)
  t583 = extract<55:48>(v8283)
  t584 = extract<47:40>(v8283)
  t585 = extract<39:32>(v8283)
  t586 = extract<31:24>(v8283)
  t587 = extract<23:16>(v8283)
  t588 = extract<15:8>(v8283)
  t589 = extract<63:56>(v8323)
  t590 = extract<55:48>(v8323)
  t591 = extract<47:40>(v8323)
  t592 = extract<39:32>(v8323)
  t593 = extract<31:24>(v8323)
  t594 = extract<23:16>(v8323)
  t595 = extract<15:8>(v8323)
  t596 = extract<63:56>(v8503)
  t597 = extract<55:48>(v8503)
  t598 = extract<47:40>(v8503)
  t599 = extract<39:32>(v8503)
  t600 = extract<31:24>(v8503)
  t601 = extract<23:16>(v8503)
  t602 = extract<15:8>(v8503)
  t603 = extract<63:56>(v8522)
  t604 = extract<55:48>(v8522)
  t605 = extract<47:40>(v8522)
  t606 = extract<39:32>(v8522)
  t607 = extract<31:24>(v8522)
  t608 = extract<23:16>(v8522)
  t609 = extract<15:8>(v8522)
  t610 = extract<63:56>(v8548)
  t611 = extract<55:48>(v8548)
  t612 = extract<47:40>(v8548)
  t613 = extract<39:32>(v8548)
  t614 = extract<31:24>(v8548)
  t615 = extract<23:16>(v8548)
  t616 = extract<15:8>(v8548)
  t617 = extract<63:56>(v8561)
  t618 = extract<55:48>(v8561)
  t619 = extract<47:40>(v8561)
  t620 = extract<39:32>(v8561)
  t621 = extract<31:24>(v8561)
  t622 = extract<23:16>(v8561)
  t623 = extract<15:8>(v8561)
  t624 = extract<63:56>(v8574)
  t625 = extract<55:48>(v8574)
  t626 = extract<47:40>(v8574)
  t627 = extract<39:32>(v8574)
  t628 = extract<31:24>(v8574)
  t629 = extract<23:16>(v8574)
  t630 = extract<15:8>(v8574)
  t631 = extract<63:56>(v8587)
  t632 = extract<55:48>(v8587)
  t633 = extract<47:40>(v8587)
  t634 = extract<39:32>(v8587)
  t635 = extract<31:24>(v8587)
  t636 = extract<23:16>(v8587)
  t637 = extract<15:8>(v8587)
  t638 = extract<63:56>(v8613)
  t639 = extract<55:48>(v8613)
  t640 = extract<47:40>(v8613)
  t641 = extract<39:32>(v8613)
  t642 = extract<31:24>(v8613)
  t643 = extract<23:16>(v8613)
  t644 = extract<15:8>(v8613)
  t645 = extract<63:56>(v8626)
  t646 = extract<55:48>(v8626)
  t647 = extract<47:40>(v8626)
  t648 = extract<39:32>(v8626)
  t649 = extract<31:24>(v8626)
  t650 = extract<23:16>(v8626)
  t651 = extract<15:8>(v8626)
  t652 = extract<63:56>(v8678)
  t653 = extract<55:48>(v8678)
  t654 = extract<47:40>(v8678)
  t655 = extract<39:32>(v8678)
  t656 = extract<31:24>(v8678)
  t657 = extract<23:16>(v8678)
  t658 = extract<15:8>(v8678)
  t659 = (extract<31:0>(v8548) * 0x392c5e6d)
  t660 = (v9421 & 0x7ff)
  t661 = extract<63:56>(v9422)
  t662 = extract<55:48>(v9422)
  t663 = extract<47:40>(v9422)
  t664 = extract<39:32>(v9422)
  t665 = extract<31:24>(v9421)
  t666 = extract<23:16>(v9421)
  t667 = extract<15:8>(v9421)
  t668 = (v9421 >> 0xb)
  t669 = (v9511 & 0x7ff)
  t670 = (0x7ff & v9511)
  t671 = (v9511 << 0xb)
  t672 = (v9614 | v9481)
  t673 = (v9421 >> 0x16)
  t674 = (v9639 << 0x16)
  t675 = (v9622 & 0x3fffff)
  t676 = (v9812 | v9804)
  t677 = (0x738f7dc2 - v9820)
  t678 = (v9839 + 0xea04e530)
  t679 = extract<31:24>(v9820)
  t680 = extract<23:16>(v9820)
  t681 = extract<15:8>(v9820)
  t682 = extract<63:56>(v11358)
  t683 = extract<55:48>(v11358)
  t684 = extract<47:40>(v11358)
  t685 = extract<39:32>(v11358)
  t686 = extract<31:24>(v11358)
  t687 = extract<23:16>(v11358)
  t688 = extract<15:8>(v11358)
  t689 = extract<31:0>(v11763)
  t690 = extract<31:0>((0x4 + v11763))
  t691 = (extract<7:0>((0x4 + v11763)) & 0x4)
  t692 = extract<31:0>((0x1 + v12086))
  t693 = extract<31:0>(v12099)
  t694 = (((v9875 >> 0x3) + ((v12082 == 1) ? 0x1 : 0x0)) & 0x7)
  t695 = (extract<7:0>((0x1 + v12086)) & 0x7)
  t696 = (((extract<7:0>((0x1 + v12086)) - ((v9875 >> 0x2) & 0x3)) & 0x7) - (extract<7:0>((0x1 + v12086)) & 0x7))
  t697 = (v14336 - v14343)
  t698 = (v14410 - v14417)
  t699 = ((v14425 == 1) ? 0x1 : 0x0)
  t700 = (v14484 - v14491)
  t701 = ((v14499 == 1) ? 0x1 : 0x0)
  t702 = ((((v14425 == 1) ? 0x1 : 0x0) & ((v14351 == 1) ? 0x1 : 0x0)) & ((v14499 == 1) ? 0x1 : 0x0))
  t703 = zext<?>(v14636)
  t704 = extract<63:56>(v14953)
  t705 = extract<55:48>(v14953)
  t706 = extract<47:40>(v14953)
  t707 = extract<39:32>(v14953)
  t708 = extract<31:24>(v14953)
  t709 = extract<23:16>(v14953)
  t710 = extract<15:8>(v14953)
  t711 = (0xcb4530f9 * v9421)
  t712 = (v14991 + 0xe8bfdeed)
  t713 = (v15005 + 0xe84c717c)
  t714 = extract<63:56>(v15209)
  t715 = extract<55:48>(v15209)
  t716 = extract<47:40>(v15209)
  t717 = extract<39:32>(v15209)
  t718 = extract<31:24>(v15209)
  t719 = extract<23:16>(v15209)
  t720 = extract<15:8>(v15209)
  t721 = extract<63:56>(v15286)
  t722 = extract<55:48>(v15286)
  t723 = extract<47:40>(v15286)
  t724 = extract<39:32>(v15286)
  t725 = extract<31:24>(v15286)
  t726 = extract<23:16>(v15286)
  t727 = extract<15:8>(v15286)
  t728 = extract<63:56>(v15375)
  t729 = extract<55:48>(v15375)
  t730 = extract<47:40>(v15375)
  t731 = extract<39:32>(v15375)
  t732 = extract<31:24>(v15375)
  t733 = extract<23:16>(v15375)
  t734 = extract<15:8>(v15375)
  t735 = extract<31:0>(v15620)
  t736 = ((((v14499 == 1) ? 0x1 : 0x0) & ((v14425 == 1) ? 0x1 : 0x0)) & ((v14351 == 1) ? 0x1 : 0x0))
  t737 = zext<?>(v15639)
  t738 = extract<63:56>(v16127)
  t739 = extract<55:48>(v16127)
  t740 = extract<47:40>(v16127)
  t741 = extract<39:32>(v16127)
  t742 = extract<31:24>(v16127)
  t743 = extract<23:16>(v16127)
  t744 = extract<15:8>(v16127)
  t745 = concat(v16211, v16212, v16213, v16214, v16215, v16216, v16217, v16218, v16025, v16026, v16027, v16028, v16029, v16030, v16031, v16032)
  t746 = concat(v15384, v15385, v15386, v15387, v15388, v15389, v15390, v15391, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t747 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t748 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v15295, v15296, v15297, v15298, v15299, v15300, v15301, v15302)
  t749 = concat(v15218, v15219, v15220, v15221, v15222, v15223, v15224, v15225, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t750 = concat(v14962, v14963, v14964, v14965, v14966, v14967, v14968, v14969, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t751 = extract<63:56>(v16727)
  t752 = extract<55:48>(v16727)
  t753 = extract<47:40>(v16727)
  t754 = extract<39:32>(v16727)
  t755 = extract<31:24>(v16727)
  t756 = extract<23:16>(v16727)
  t757 = extract<15:8>(v16727)
  t758 = extract<63:56>(v19004)
  t759 = extract<55:48>(v19004)
  t760 = extract<47:40>(v19004)
  t761 = extract<39:32>(v19004)
  t762 = extract<31:24>(v19004)
  t763 = extract<23:16>(v19004)
  t764 = extract<15:8>(v19004)
  t765 = extract<63:56>(v19017)
  t766 = extract<55:48>(v19017)
  t767 = extract<47:40>(v19017)
  t768 = extract<39:32>(v19017)
  t769 = extract<31:24>(v19017)
  t770 = extract<23:16>(v19017)
  t771 = extract<15:8>(v19017)
  t772 = extract<63:56>(v19030)
  t773 = extract<55:48>(v19030)
  t774 = extract<47:40>(v19030)
  t775 = extract<39:32>(v19030)
  t776 = extract<31:24>(v19030)
  t777 = extract<23:16>(v19030)
  t778 = extract<15:8>(v19030)
  t779 = extract<63:56>(v19043)
  t780 = extract<55:48>(v19043)
  t781 = extract<47:40>(v19043)
  t782 = extract<39:32>(v19043)
  t783 = extract<31:24>(v19043)
  t784 = extract<23:16>(v19043)
  t785 = extract<15:8>(v19043)
  t786 = extract<63:56>(v20628)
  t787 = extract<55:48>(v20628)
  t788 = extract<47:40>(v20628)
  t789 = extract<39:32>(v20628)
  t790 = extract<31:24>(v20628)
  t791 = extract<23:16>(v20628)
  t792 = extract<15:8>(v20628)
  t793 = extract<63:56>(v20708)
  t794 = extract<55:48>(v20708)
  t795 = extract<47:40>(v20708)
  t796 = extract<39:32>(v20708)
  t797 = extract<31:24>(v20708)
  t798 = extract<23:16>(v20708)
  t799 = extract<15:8>(v20708)
  t800 = extract<63:56>(v20786)
  t801 = extract<55:48>(v20786)
  t802 = extract<47:40>(v20786)
  t803 = extract<39:32>(v20786)
  t804 = extract<31:24>(v20786)
  t805 = extract<23:16>(v20786)
  t806 = extract<15:8>(v20786)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815038fd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814ca361: mov rbp, rsp
    rbp = v2770;

    // 0x1814ca36b: mov r13, r12
    r13 = v2673;

    // 0x1814ca36e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1814ca376: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1814ca392: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1814ca3a1: mov r15, rcx
    r15 = v2794;

    // 0x1814ca3a4: mov r11, rcx
    r11 = v2794;

    // 0x1814ca3d6: mov r9, rsi
    r9 = v2817;

    // 0x1814ca3d9: xor r9, r8
    r9 = v2874;

    // 0x1814ca3e0: mov rcx, r9
    rcx = v2885;

    // 0x1814ca3e7: mov r12, r9
    r12 = v2885;

    // 0x1814ca405: mov r8, rsi
    r8 = v2817;

    // 0x1814ca408: xor r8, rdx
    r8 = v2933;

    // 0x1814ca40f: mov rcx, r8
    rcx = v2944;

    // 0x1814ca416: mov r9, r8
    r9 = v2944;

    // 0x1814ca441: mov r9, rsi
    r9 = v2817;

    // 0x1814ca448: xor r9, rdx
    r9 = v3000;

    // 0x1814ca44f: mov rcx, r9
    rcx = v3022;

    // 0x1814ca456: mov r10, r9
    r10 = v3022;

    // 0x1814ca480: or rcx, r8
    rcx = v2993;

    // 0x1814ca490: mov r9, rsi
    r9 = v2817;

    // 0x1814ca493: xor r9, r8
    r9 = v3106;

    // 0x1814ca49a: mov rcx, r9
    rcx = v3117;

    // 0x1814ca4a1: mov r10, r9
    r10 = v3117;

    // 0x1814ca4cc: mov rdx, rcx
    rdx = v3178;

    // 0x1814ca4e4: mov rsi, r11
    rsi = v3062;

    // 0x1814ca4f1: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x1814ca4f5: add rcx, rsi
    rcx = t1;

    // 0x1814ca51a: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x1814ca521: add rcx, r11
    rcx = t2;

    // 0x1814ca535: imul rcx, rdx
    rcx = v3320;

    // 0x1814ca54b: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1814ca556: mov rsi, qword ptr [r13 + 0x78]
    rsi = v2048;

    // 0x1814ca55e: mov rdx, qword ptr [r13 + 0x80]
    rdx = v2049;

    // 0x1814ca569: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x1814ca585: mov rcx, qword ptr [r13 + 0x138]
    rcx = v2053;

    // 0x1814ca593: mov rcx, qword ptr [r13 + 0x178]
    rcx = v2057;

    // 0x1814ca5ac: mov r13, rbx
    r13 = v2819;

    // 0x1814ca5bd: mov r9, r8
    r9 = v3462;

    // 0x1814ca5cd: imul r11, rdx
    r11 = t3;

    // 0x1814ca5d1: lea r10, [r8 + r11]
    r10 = v3477;

    // 0x1814ca5d5: and r10, rax
    r10 = t4;

    // 0x1814ca5d8: lea rdx, [r8 + r11]
    rdx = v3477;

    // 0x1814ca5dc: add rdx, 0x18
    rdx = t5;

    // 0x1814ca5e0: and rdx, rax
    rdx = t6;

    // 0x1814ca5e7: mov rcx, r11
    rcx = v3477;

    // 0x1814ca5ea: mov rbx, r11
    rbx = v3477;

    // 0x1814ca5ed: shr rcx, 0x24
    rcx = t7;

    // 0x1814ca5f1: add r8d, ecx
    r8 = t8;

    // 0x1814ca5fa: seta r11b
    r11 = t9;

    // 0x1814ca601: adc r11d, r8d
    r11 = t10;

    // 0x1814ca604: shl r11, 0x24
    r11 = t11;

    // 0x1814ca608: sub rdx, r13
    rdx = t12;

    // 0x1814ca60b: add rdx, r11
    rdx = t13;

    // 0x1814ca62f: mov r15, r13
    r15 = v3460;

    // 0x1814ca643: mov r8, rdx
    r8 = v3641;

    // 0x1814ca64a: lea r9, [rdx + rbx]
    r9 = v3516;

    // 0x1814ca64e: lea r10, [rdx + rbx]
    r10 = v3516;

    // 0x1814ca652: add r10, 0x18
    r10 = t14;

    // 0x1814ca65a: add edx, ecx
    rdx = t15;

    // 0x1814ca65f: and r9, rax
    r9 = t16;

    // 0x1814ca667: seta cl
    rcx = t17;

    // 0x1814ca66a: and r10, rax
    r10 = t18;

    // 0x1814ca671: adc ecx, edx
    rcx = t19;

    // 0x1814ca673: shl rcx, 0x24
    rcx = t20;

    // 0x1814ca677: sub r10, r15
    r10 = t21;

    // 0x1814ca67a: add r10, rcx
    r10 = t22;

    // 0x1814ca687: imul rdx, rsi
    rdx = t23;

    // 0x1814ca692: lea ecx, [rdx + r13]
    rcx = t24;

    // 0x1814ca696: mov rsi, rdx
    rsi = v3764;

    // 0x1814ca699: mov edx, ecx
    rdx = t24;

    // 0x1814ca69b: sub cl, al
    rcx = t25;

    // 0x1814ca6a3: mov eax, esi
    rax = t26;

    // 0x1814ca6a5: shr eax, 2
    rax = t27;

    // 0x1814ca6a8: and al, bl
    rax = t28;

    // 0x1814ca6b9: and dl, 7
    rdx = t29;

    // 0x1814ca6c9: mov r8d, esi
    r8 = t30;

    // 0x1814ca6cc: shr r8d, 3
    r8 = t31;

    // 0x1814ca6d0: add bl, r8b
    rbx = t32;

    // 0x1814ca6d6: seta r10b
    r10 = t33;

    // 0x1814ca6da: and cl, 7
    rcx = t34;

    // 0x1814ca6df: seta dl
    rdx = t35;

    // 0x1814ca6e2: add bl, r10b
    rbx = t36;

    // 0x1814ca6e5: mov r9d, ebx
    r9 = t37;

    // 0x1814ca6e8: sub bl, al
    rbx = t36;

    // 0x1814ca6ea: sub bl, dl
    rbx = t36;

    // 0x1814ca6ec: mov r14d, ebx
    r14 = t38;

    // 0x1814ca6ef: shl bl, 3
    rbx = t39;

    // 0x1814ca6f2: or bl, cl
    rbx = t40;

    // 0x1814ca6f4: and r9b, 7
    r9 = t41;

    // 0x1814ca6f8: and r14b, 7
    r14 = t42;

    // 0x1814ca714: mov ecx, esi
    rcx = t43;

    // 0x1814ca716: shr cl, 6
    rcx = t44;

    // 0x1814ca720: seta r11b
    r11 = t45;

    // 0x1814ca724: add r8b, r10b
    r8 = t46;

    // 0x1814ca72b: sete r8b
    r8 = t47;

    // 0x1814ca72f: and r8b, r10b
    r8 = t48;

    // 0x1814ca732: or r8b, r11b
    r8 = t49;

    // 0x1814ca738: seta r9b
    r9 = t50;

    // 0x1814ca73c: add al, dl
    rax = t28;

    // 0x1814ca73e: neg al
    rax = t28;

    // 0x1814ca742: sete al
    rax = t51;

    // 0x1814ca745: and al, dl
    rax = t28;

    // 0x1814ca747: or al, r9b
    rax = t28;

    // 0x1814ca74a: add al, r13b
    rax = t28;

    // 0x1814ca74d: add cl, r15b
    rcx = t44;

    // 0x1814ca750: add cl, r8b
    rcx = t52;

    // 0x1814ca753: sub cl, al
    rcx = t52;

    // 0x1814ca755: shl cl, 6
    rcx = t53;

    // 0x1814ca758: and bl, 0x3f
    rbx = t54;

    // 0x1814ca75b: or bl, cl
    rbx = t55;

    // 0x1814ca769: mov rsi, rdi
    rsi = v2796;

    // 0x1814ca78e: mov r9, r15
    r9 = v4230;

    // 0x1814ca791: mov r13, qword ptr [rbp - 0x28]
    r13 = v2794;

    // 0x1814ca7a5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2817;

    // 0x1814ca7a9: mov r11, rdi
    r11 = v4254;

    // 0x1814ca7ac: xor r11, r10
    r11 = v4252;

    // 0x1814ca7b3: mov rcx, r11
    rcx = v4265;

    // 0x1814ca7ba: mov rax, r11
    rax = v4265;

    // 0x1814ca7e2: mov r10, rdi
    r10 = v4254;

    // 0x1814ca7e5: xor r10, r9
    r10 = v4315;

    // 0x1814ca7ec: mov rcx, r10
    rcx = v4326;

    // 0x1814ca7f3: mov r11, r10
    r11 = v4326;

    // 0x1814ca81e: mov r11, rdi
    r11 = v4254;

    // 0x1814ca821: xor r11, r9
    r11 = v4382;

    // 0x1814ca828: mov rcx, r11
    rcx = v4393;

    // 0x1814ca82f: mov r14, r11
    r14 = v4393;

    // 0x1814ca853: or rcx, r10
    rcx = v4375;

    // 0x1814ca864: mov r11, rdi
    r11 = v4254;

    // 0x1814ca867: xor r11, r10
    r11 = v4465;

    // 0x1814ca86e: mov rcx, r11
    rcx = v4476;

    // 0x1814ca875: mov r14, r11
    r14 = v4476;

    // 0x1814ca8a1: mov rdi, rcx
    rdi = v4537;

    // 0x1814ca8b9: imul r8, rdi
    r8 = v4296;

    // 0x1814ca8c0: mov r11, rcx
    r11 = v4579;

    // 0x1814ca8d0: mov rdi, r13
    rdi = v4234;

    // 0x1814ca8e3: mov r13, qword ptr [rbp - 0x18]
    r13 = v3516;

    // 0x1814ca8e7: mov r9, r13
    r9 = v4618;

    // 0x1814ca8ea: xor r9, r8
    r9 = t56;

    // 0x1814ca8ed: imul r9, r8
    r9 = t57;

    // 0x1814ca8f1: mov rcx, r9
    rcx = v4629;

    // 0x1814ca8f4: shr rcx, 0x3c
    rcx = t58;

    // 0x1814ca8f8: mov rdx, r9
    rdx = v4629;

    // 0x1814ca8fb: shr rdx, 0x20
    rdx = t59;

    // 0x1814ca8ff: shr rdx, cl
    rdx = t60;

    // 0x1814ca90f: xor rdx, r9
    rdx = t61;

    // 0x1814ca912: imul rdx, r8
    rdx = t62;

    // 0x1814ca920: mov r8, r13
    r8 = v4618;

    // 0x1814ca923: xor r8, rdi
    r8 = t63;

    // 0x1814ca926: imul r8, rdi
    r8 = t64;

    // 0x1814ca92a: mov rcx, r8
    rcx = v4690;

    // 0x1814ca92d: shr rcx, 0x3c
    rcx = t65;

    // 0x1814ca931: mov rsi, r8
    rsi = v4690;

    // 0x1814ca934: shr rsi, 0x20
    rsi = t66;

    // 0x1814ca938: shr rsi, cl
    rsi = t67;

    // 0x1814ca93b: xor rsi, r8
    rsi = t68;

    // 0x1814ca93e: imul rsi, rdi
    rsi = t69;

    // 0x1814ca942: xor rdx, rsi
    rdx = t70;

    // 0x1814ca94f: mov r8, r13
    r8 = v4618;

    // 0x1814ca952: xor r8, rdi
    r8 = t71;

    // 0x1814ca955: imul r8, rdi
    r8 = t72;

    // 0x1814ca959: mov rcx, r8
    rcx = v4748;

    // 0x1814ca95c: shr rcx, 0x3c
    rcx = t73;

    // 0x1814ca960: mov r9, r8
    r9 = v4748;

    // 0x1814ca963: shr r9, 0x20
    r9 = t74;

    // 0x1814ca967: shr r9, cl
    r9 = t75;

    // 0x1814ca974: xor rcx, rdx
    rcx = t76;

    // 0x1814ca977: xor r9, r8
    r9 = t77;

    // 0x1814ca97a: imul r9, rdi
    r9 = t78;

    // 0x1814ca97e: xor r9, rsi
    r9 = t79;

    // 0x1814ca992: xor rdi, r9
    rdi = t80;

    // 0x1814ca995: imul r11, qword ptr [rbp - 8]
    r11 = v4587;

    // 0x1814ca9aa: or rdi, rcx
    rdi = t81;

    // 0x1814ca9ad: sete dl
    rdx = t82;

    // 0x1814ca9ba: mov r8, r13
    r8 = v4618;

    // 0x1814ca9bd: xor r8, rdi
    r8 = t83;

    // 0x1814ca9c0: imul r8, rdi
    r8 = t84;

    // 0x1814ca9c4: mov rcx, r8
    rcx = v4876;

    // 0x1814ca9c7: shr rcx, 0x3c
    rcx = t85;

    // 0x1814ca9cb: mov r9, r8
    r9 = v4876;

    // 0x1814ca9ce: shr r9, 0x20
    r9 = t86;

    // 0x1814ca9d2: shr r9, cl
    r9 = t87;

    // 0x1814ca9d5: xor r9, r8
    r9 = t88;

    // 0x1814ca9d8: imul r9, rdi
    r9 = t89;

    // 0x1814ca9dc: xor r9, rsi
    r9 = t90;

    // 0x1814ca9f1: sete cl
    rcx = t91;

    // 0x1814ca9f4: and ecx, edx
    rcx = t92;

    // 0x1814ca9fd: imul r14, rcx
    r14 = t93;

    // 0x1814caa0b: mov r8, qword ptr [rbp - 0x60]
    r8 = v2817;

    // 0x1814caa0f: mov rdi, r8
    rdi = v4962;

    // 0x1814caa12: xor rdi, rdx
    rdi = v4960;

    // 0x1814caa19: mov rcx, rdi
    rcx = v4973;

    // 0x1814caa20: mov rsi, rdi
    rsi = v4973;

    // 0x1814caa2a: add r14, r15
    r14 = t94;

    // 0x1814caa37: mov r11, rsi
    r11 = v5021;

    // 0x1814caa4b: mov rdi, r8
    rdi = v4962;

    // 0x1814caa4e: mov r15, r8
    r15 = v4962;

    // 0x1814caa51: xor rdi, rsi
    rdi = v5041;

    // 0x1814caa58: mov rcx, rdi
    rcx = v5054;

    // 0x1814caa5f: mov rdx, rdi
    rdx = v5054;

    // 0x1814caa73: mov r9, r15
    r9 = v5045;

    // 0x1814caa76: xor r9, r8
    r9 = v5083;

    // 0x1814caa7d: mov rcx, r9
    rcx = v5094;

    // 0x1814caa84: mov r10, r9
    r10 = v5094;

    // 0x1814caab6: mov rdi, r15
    rdi = v5045;

    // 0x1814caab9: xor rdi, rsi
    rdi = v5161;

    // 0x1814caac0: mov rcx, rdi
    rcx = v5172;

    // 0x1814caac7: mov r9, rdi
    r9 = v5172;

    // 0x1814caace: shr r9, cl
    r9 = v5187;

    // 0x1814caae8: sub r14, qword ptr [rbp - 0x10]
    r14 = t95;

    // 0x1814cab05: imul rdi, qword ptr [rbp - 0x40]
    rdi = v5253;

    // 0x1814cab1d: mov r9, r15
    r9 = v5045;

    // 0x1814cab20: xor r9, r8
    r9 = v5281;

    // 0x1814cab27: mov rcx, r9
    rcx = v5292;

    // 0x1814cab2e: mov r10, r9
    r10 = v5292;

    // 0x1814cab56: mov r10, r8
    r10 = v5356;

    // 0x1814cab63: mov r9, r15
    r9 = v5045;

    // 0x1814cab66: xor r9, r8
    r9 = v5360;

    // 0x1814cab6d: mov rcx, r9
    rcx = v5371;

    // 0x1814cab74: mov r11, r9
    r11 = v5371;

    // 0x1814cab81: mov r14, r10
    r14 = v5400;

    // 0x1814cabaf: mov rsi, r15
    rsi = v5045;

    // 0x1814cabb2: xor rsi, rdx
    rsi = v5456;

    // 0x1814cabb9: mov rcx, rsi
    rcx = v5467;

    // 0x1814cabc0: mov r8, rsi
    r8 = v5467;

    // 0x1814cabce: add r10, rdi
    r10 = v5261;

    // 0x1814cabe2: mov rax, qword ptr [rbp - 0x68]
    rax = v2796;

    // 0x1814cabe6: mov rdi, qword ptr [rbp - 8]
    rdi = v4197;

    // 0x1814cac00: imul r12, rax
    r12 = v5561;

    // 0x1814cac04: mov rax, r8
    rax = v5519;

    // 0x1814cac24: mov rax, r15
    rax = v5045;

    // 0x1814cac27: xor rax, rsi
    rax = v5601;

    // 0x1814cac2e: mov rcx, rax
    rcx = v5612;

    // 0x1814cac35: mov rdx, rax
    rdx = v5612;

    // 0x1814cac3c: shr rdx, cl
    rdx = v5627;

    // 0x1814cac4c: mov r11, r15
    r11 = v5045;

    // 0x1814cac4f: xor r11, r8
    r11 = v5648;

    // 0x1814cac56: mov rcx, r11
    rcx = v5659;

    // 0x1814cac5d: mov rax, r11
    rax = v5659;

    // 0x1814cac7f: mov r8, r15
    r8 = v5045;

    // 0x1814cac82: xor r8, rsi
    r8 = v5710;

    // 0x1814cac89: mov rcx, r8
    rcx = v5721;

    // 0x1814cac90: mov r11, r8
    r11 = v5721;

    // 0x1814cacbe: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4537;

    // 0x1814cacc8: imul r13, rsi
    r13 = v5593;

    // 0x1814cacdc: mov r8, r15
    r8 = v5045;

    // 0x1814cacdf: xor r8, rsi
    r8 = v5819;

    // 0x1814cace6: mov rcx, r8
    rcx = v5830;

    // 0x1814caced: mov r11, r8
    r11 = v5830;

    // 0x1814cacfe: mov rsi, rdi
    rsi = v5539;

    // 0x1814cad19: mov rdi, rdx
    rdi = v5903;

    // 0x1814cad2a: mov r8, r15
    r8 = v5045;

    // 0x1814cad2d: xor r8, rsi
    r8 = v5909;

    // 0x1814cad34: mov rcx, r8
    rcx = v5920;

    // 0x1814cad3b: mov r9, r8
    r9 = v5920;

    // 0x1814cad45: mov rcx, rdi
    rcx = v5905;

    // 0x1814cad5f: mov rax, r9
    rax = v5980;

    // 0x1814cad8a: add rax, rdi
    rax = v6051;

    // 0x1814cada4: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3624;

    // 0x1814cadab: mov r14, rdx
    r14 = v6079;

    // 0x1814cadae: xor r14, rsi
    r14 = v6077;

    // 0x1814cadb5: mov rcx, r14
    rcx = v6090;

    // 0x1814cadbc: mov r15, r14
    r15 = v6090;

    // 0x1814cadd0: mov r11, rdx
    r11 = v6079;

    // 0x1814cadd3: xor r11, r8
    r11 = v6119;

    // 0x1814cadda: mov rcx, r11
    rcx = v6130;

    // 0x1814cade1: mov rax, r11
    rax = v6130;

    // 0x1814cae13: mov r11, rdx
    r11 = v6079;

    // 0x1814cae16: xor r11, r8
    r11 = v6197;

    // 0x1814cae1d: mov rcx, r11
    rcx = v6208;

    // 0x1814cae24: mov r14, r11
    r14 = v6208;

    // 0x1814cae52: xor rdx, rsi
    rdx = v6271;

    // 0x1814cae59: mov rcx, rdx
    rcx = v6280;

    // 0x1814cae60: mov r11, rdx
    r11 = v6280;

    // 0x1814cae81: mov r11, qword ptr [rbp - 0x30]
    r11 = v2815;

    // 0x1814cae88: mov r14, qword ptr [rbp - 0x68]
    r14 = v2796;

    // 0x1814cae96: mov r15, rcx
    r15 = v6349;

    // 0x1814caea9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3827;

    // 0x1814caeb0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4824;

    // 0x1814caebb: mov rax, qword ptr [rbp - 0x90]
    rax = v3280;

    // 0x1814caec2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5236;

    // 0x1814caec9: add rax, qword ptr [rsi + rcx]
    rax = v6396;

    // 0x1814caede: mov r8, qword ptr [rbp - 0x18]
    r8 = v3516;

    // 0x1814caee2: xor r8, rax
    r8 = t96;

    // 0x1814caee5: imul r8, rax
    r8 = t97;

    // 0x1814caee9: mov rcx, r8
    rcx = v6430;

    // 0x1814caeec: shr rcx, 0x3c
    rcx = t98;

    // 0x1814caef0: mov rsi, r8
    rsi = v6430;

    // 0x1814caef3: shr rsi, 0x20
    rsi = t99;

    // 0x1814caef7: shr rsi, cl
    rsi = t100;

    // 0x1814caefa: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4938;

    // 0x1814caf06: xor rsi, r8
    rsi = t101;

    // 0x1814caf09: imul rsi, rax
    rsi = t102;

    // 0x1814caf0d: xor rsi, qword ptr [rbp - 0xe0]
    rsi = t103;

    // 0x1814caf14: sub rsi, r10
    rsi = t104;

    // 0x1814caf17: sub rsi, r12
    rsi = t105;

    // 0x1814caf1a: sub rsi, r13
    rsi = t106;

    // 0x1814caf1d: sub rsi, rdi
    rsi = v6509;

    // 0x1814caf20: sub rsi, r9
    rsi = v6517;

    // 0x1814caf2d: add rax, rsi
    rax = t107;

    // 0x1814caf3e: add r10, rdi
    r10 = v6551;

    // 0x1814caf41: add r10, r9
    r10 = v6559;

    // 0x1814caf48: mov r12, rdx
    r12 = v6468;

    // 0x1814caf58: add r10, rax
    r10 = v6583;

    // 0x1814caf69: add rax, qword ptr [rbp - 0x50]
    rax = t108;

    // 0x1814caf6d: mov r9, qword ptr [rbp - 0x98]
    r9 = v5400;

    // 0x1814caf74: mov r8, r9
    r8 = v6620;

    // 0x1814caf77: or r8, qword ptr [rbp - 0x40]
    r8 = v3178;

    // 0x1814caf7b: mov rcx, r8
    rcx = v6624;

    // 0x1814caf7e: imul rcx, rax
    rcx = v6612;

    // 0x1814caf8c: mov r11, r14
    r11 = v6340;

    // 0x1814caf92: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3220;

    // 0x1814caf9c: sub rsi, rcx
    rsi = t109;

    // 0x1814cafa9: add rdx, rsi
    rdx = t110;

    // 0x1814cafbc: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5541;

    // 0x1814cafc3: imul rdx, rbx
    rdx = v6668;

    // 0x1814cafc7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5951;

    // 0x1814cafcb: or rdi, qword ptr [rbp - 0x38]
    rdi = v5788;

    // 0x1814cafd3: or rdi, r15
    rdi = v6701;

    // 0x1814cafda: sub rax, rcx
    rax = t111;

    // 0x1814cafdd: sub rax, rdx
    rax = t112;

    // 0x1814cafe0: imul rax, rdi
    rax = v6745;

    // 0x1814cafe4: sub rsi, rcx
    rsi = t113;

    // 0x1814cafe7: sub rsi, rdx
    rsi = t114;

    // 0x1814cafea: sub rsi, rax
    rsi = t115;

    // 0x1814caff7: add rdi, rsi
    rdi = t116;

    // 0x1814caffa: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3200;

    // 0x1814caffe: mov r14, qword ptr [rbp - 0x28]
    r14 = v2794;

    // 0x1814cb005: add rsi, rcx
    rsi = t117;

    // 0x1814cb008: add rsi, rdx
    rsi = t118;

    // 0x1814cb00b: add rsi, rax
    rsi = t119;

    // 0x1814cb018: add rax, rsi
    rax = t120;

    // 0x1814cb01f: mov r15, r12
    r15 = v6579;

    // 0x1814cb026: add rax, rdi
    rax = v6829;

    // 0x1814cb029: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x1814cb041: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3395;

    // 0x1814cb048: and rcx, rdi
    rcx = t121;

    // 0x1814cb04b: add rcx, rcx
    rcx = t122;

    // 0x1814cb058: lea rax, [rdi + rdx]
    rax = t123;

    // 0x1814cb05c: mov rsi, rax
    rsi = v6907;

    // 0x1814cb05f: sub rax, rcx
    rax = t124;

    // 0x1814cb06c: and rsi, rcx
    rsi = t125;

    // 0x1814cb06f: mov r12, rdi
    r12 = v6888;

    // 0x1814cb072: shr r12, 0x25
    r12 = t126;

    // 0x1814cb076: shr rdi, 0x24
    rdi = t127;

    // 0x1814cb07a: and edi, 0x222816d
    rdi = t128;

    // 0x1814cb083: adc r12d, 0
    r12 = t129;

    // 0x1814cb087: and rax, rcx
    rax = t130;

    // 0x1814cb08d: sbb r12d, edi
    r12 = t131;

    // 0x1814cb090: add r12d, 0x51140b6
    r12 = t132;

    // 0x1814cb097: shl r12, 0x25
    r12 = t133;

    // 0x1814cb09b: or r12, rax
    r12 = t134;

    // 0x1814cb09e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3382;

    // 0x1814cb0a2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2817;

    // 0x1814cb0a6: sub rdi, rdx
    rdi = v7016;

    // 0x1814cb0ad: mov rcx, r8
    rcx = v6624;

    // 0x1814cb0b0: imul rcx, rdi
    rcx = v7020;

    // 0x1814cb0c8: sub r14, rdx
    r14 = v6793;

    // 0x1814cb0d2: mov rsi, rcx
    rsi = v7041;

    // 0x1814cb0d9: sub rax, rcx
    rax = t135;

    // 0x1814cb0e6: add r13, rax
    r13 = t136;

    // 0x1814cb0e9: mov rax, qword ptr [rbp - 0x78]
    rax = v3369;

    // 0x1814cb0ed: sub rax, r12
    rax = t137;

    // 0x1814cb0f4: mov rcx, r8
    rcx = v6624;

    // 0x1814cb0f7: imul rcx, rax
    rcx = v7131;

    // 0x1814cb0fb: mov rax, rbx
    rax = v6693;

    // 0x1814cb0fe: imul r13, rbx
    r13 = v7121;

    // 0x1814cb102: lea rbx, [rsi + r13]
    rbx = t138;

    // 0x1814cb106: sub rdi, rbx
    rdi = t139;

    // 0x1814cb10d: add rbx, rdx
    rbx = v7162;

    // 0x1814cb110: mov rsi, rax
    rsi = v7156;

    // 0x1814cb113: mov r14, rax
    r14 = v7156;

    // 0x1814cb116: or rsi, qword ptr [rbp - 8]
    rsi = v7191;

    // 0x1814cb11a: or rsi, r9
    rsi = v7195;

    // 0x1814cb11d: mov r10, qword ptr [rbp - 0x10]
    r10 = v6701;

    // 0x1814cb124: or rsi, r15
    rsi = v7211;

    // 0x1814cb131: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3434;

    // 0x1814cb135: imul r11, rdi
    r11 = t140;

    // 0x1814cb139: sub r11, r12
    r11 = t141;

    // 0x1814cb13c: mov rax, qword ptr [rbp - 0x40]
    rax = v3178;

    // 0x1814cb140: imul r11, rax
    r11 = v7233;

    // 0x1814cb144: sub rdi, r12
    rdi = t142;

    // 0x1814cb147: sub rdi, r11
    rdi = t143;

    // 0x1814cb14a: imul rdi, rsi
    rdi = v7255;

    // 0x1814cb152: mov r15, rsi
    r15 = v7218;

    // 0x1814cb158: mov rsi, rdx
    rsi = v7018;

    // 0x1814cb15b: mov rax, qword ptr [rbp - 0x88]
    rax = v3421;

    // 0x1814cb162: sub rax, rdx
    rax = v7289;

    // 0x1814cb165: imul rax, r15
    rax = v7291;

    // 0x1814cb169: add rax, rdx
    rax = v7299;

    // 0x1814cb173: lea r9, [r12 + rcx]
    r9 = t144;

    // 0x1814cb177: sub rsi, r9
    rsi = t145;

    // 0x1814cb17a: mov r8, rsi
    r8 = v7324;

    // 0x1814cb17d: imul r8, r14
    r8 = v7332;

    // 0x1814cb181: add rcx, r8
    rcx = t146;

    // 0x1814cb184: mov rax, qword ptr [rbp - 0x78]
    rax = v7131;

    // 0x1814cb188: sub rax, rcx
    rax = t147;

    // 0x1814cb195: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2796;

    // 0x1814cb1af: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3788;

    // 0x1814cb1b6: shr edi, cl
    rdi = t148;

    // 0x1814cb1c2: imul rcx, rdi
    rcx = t149;

    // 0x1814cb1c6: imul rax, r10
    rax = v7348;

    // 0x1814cb1ca: sub rcx, r9
    rcx = t150;

    // 0x1814cb1cd: sub rcx, r8
    rcx = t151;

    // 0x1814cb1d0: sub rcx, rax
    rcx = t152;

    // 0x1814cb1d3: add rax, r8
    rax = t153;

    // 0x1814cb1d6: sub rsi, rax
    rsi = t154;

    // 0x1814cb1d9: add rax, r9
    rax = t155;

    // 0x1814cb1dc: mov rdi, qword ptr [rbp - 8]
    rdi = v6349;

    // 0x1814cb1e4: sub rsi, rcx
    rsi = v7443;

    // 0x1814cb1e7: add rax, rcx
    rax = v7451;

    // 0x1814cb1ea: mov r8, qword ptr [rbp - 0x48]
    r8 = v6579;

    // 0x1814cb1f2: add rax, rsi
    rax = v7473;

    // 0x1814cb1f5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2792;

    // 0x1814cb200: mov rax, qword ptr [rbp - 0x70]
    rax = v7164;

    // 0x1814cb204: mov rcx, rax
    rcx = v7508;

    // 0x1814cb207: imul rcx, r10
    rcx = v7510;

    // 0x1814cb20b: sub rax, rcx
    rax = t156;

    // 0x1814cb20e: mov r9, rax
    r9 = v7516;

    // 0x1814cb21b: add rax, r9
    rax = t157;

    // 0x1814cb222: sub rdx, qword ptr [rbp - 0x58]
    rdx = t158;

    // 0x1814cb226: sub rdx, r13
    rdx = t159;

    // 0x1814cb229: add rbx, rcx
    rbx = t160;

    // 0x1814cb22c: sub rdx, rcx
    rdx = t161;

    // 0x1814cb233: add rbx, rax
    rbx = v7560;

    // 0x1814cb236: sub rdx, rax
    rdx = v7568;

    // 0x1814cb243: add rcx, rdx
    rcx = t162;

    // 0x1814cb24a: mov r13, r8
    r13 = v7481;

    // 0x1814cb24d: add rcx, rbx
    rcx = v7580;

    // 0x1814cb257: mov r8, rsi
    r8 = v7495;

    // 0x1814cb264: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3301;

    // 0x1814cb26b: add rsi, rax
    rsi = t163;

    // 0x1814cb26e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6624;

    // 0x1814cb272: imul rdx, rsi
    rdx = v7637;

    // 0x1814cb276: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6400;

    // 0x1814cb27d: sub rcx, rdx
    rcx = t164;

    // 0x1814cb280: add rcx, rax
    rcx = t165;

    // 0x1814cb283: mov rax, rcx
    rax = v7661;

    // 0x1814cb286: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5541;

    // 0x1814cb28d: imul rax, rbx
    rax = v7669;

    // 0x1814cb291: sub rsi, rdx
    rsi = t166;

    // 0x1814cb294: mov rdi, rdx
    rdi = v7647;

    // 0x1814cb297: sub rsi, rax
    rsi = t167;

    // 0x1814cb29a: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7687;

    // 0x1814cb2a6: add rdx, rdi
    rdx = t168;

    // 0x1814cb2a9: sub rcx, rax
    rcx = t169;

    // 0x1814cb2ac: add rdx, rax
    rdx = t170;

    // 0x1814cb2af: sub rcx, rsi
    rcx = t171;

    // 0x1814cb2b2: add rdx, rsi
    rdx = t172;

    // 0x1814cb2bf: add rax, rdx
    rax = t173;

    // 0x1814cb2c6: add rax, rcx
    rax = v7743;

    // 0x1814cb2d0: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3408;

    // 0x1814cb2e7: imul rax, r15
    rax = v7786;

    // 0x1814cb302: mov rax, qword ptr [rbp - 0x88]
    rax = v7303;

    // 0x1814cb310: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7263;

    // 0x1814cb314: add rcx, r11
    rcx = t174;

    // 0x1814cb317: add rcx, r12
    rcx = t175;

    // 0x1814cb321: mov r12, r8
    r12 = v7631;

    // 0x1814cb32e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3447;

    // 0x1814cb33d: add rax, rcx
    rax = v7873;

    // 0x1814cb347: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3356;

    // 0x1814cb34e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5021;

    // 0x1814cb366: mov r9, qword ptr [rbp - 0x38]
    r9 = v5788;

    // 0x1814cb36a: imul rcx, r9
    rcx = v7910;

    // 0x1814cb371: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5980;

    // 0x1814cb388: mov r10, qword ptr [rbp - 0x20]
    r10 = v5951;

    // 0x1814cb390: add rsi, rdx
    rsi = v7924;

    // 0x1814cb393: mov r8, rsi
    r8 = v7958;

    // 0x1814cb3a6: add rcx, rdx
    rcx = v7978;

    // 0x1814cb3b6: mov r11, qword ptr [rbp - 8]
    r11 = v6349;

    // 0x1814cb3be: add rax, rsi
    rax = v7996;

    // 0x1814cb401: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8071;

    // 0x1814cb41b: sub rcx, rax
    rcx = v8073;

    // 0x1814cb42b: imul rdx, rbx
    rdx = v8101;

    // 0x1814cb43f: imul rsi, r9
    rsi = v8123;

    // 0x1814cb457: sub rcx, rdi
    rcx = v8135;

    // 0x1814cb472: sub rcx, r8
    rcx = v8157;

    // 0x1814cb486: add rax, qword ptr [rbp - 0x138]
    rax = v3337;

    // 0x1814cb493: add rax, rdi
    rax = v8225;

    // 0x1814cb496: add rax, r8
    rax = v8233;

    // 0x1814cb499: add rax, r9
    rax = v8241;

    // 0x1814cb4b4: pop rbp
    rbp = v2057;

    // 0x1810a1139: mov rbp, rsp
    rbp = v8288;

    // 0x1810a1143: mov rax, qword ptr [r12]
    rax = v6591;

    // 0x1810a114e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1810a115a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1810a1162: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v8052;

    // 0x1810a11aa: mov rdx, r13
    rdx = v8395;

    // 0x1810a11c1: imul rax, r15
    rax = v8426;

    // 0x1810a11d9: mov rdi, rdx
    rdi = v8459;

    // 0x1810a11f4: mov rdx, qword ptr [r12 + 0x80]
    rdx = v7612;

    // 0x1810a11fc: add rdx, rcx
    rdx = t176;

    // 0x1810a1206: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6854;

    // 0x1810a1212: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1810a121e: mov rcx, qword ptr [r12 + 0x78]
    rcx = v7487;

    // 0x1810a122a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1810a1239: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v7755;

    // 0x1810a1248: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1810a1257: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7808;

    // 0x1810a1266: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1810a1275: mov rcx, qword ptr [r12 + 0x138]
    rcx = v7827;

    // 0x1810a12a2: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1810a12b1: mov rcx, qword ptr [r12 + 0x178]
    rcx = v7850;

    // 0x1810a12de: mov rcx, qword ptr [r12 + 0x198]
    rcx = v8010;

    // 0x1810a12ed: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v8029;

    // 0x1810a1321: mov r10, r9
    r10 = v8743;

    // 0x1810a1328: mov rdx, rdi
    rdx = v8747;

    // 0x1810a134e: or rax, r8
    rax = v8829;

    // 0x1810a1358: mov r8, rdi
    r8 = v8747;

    // 0x1810a1392: or rax, r9
    rax = v8917;

    // 0x1810a139c: mov r9, r11
    r9 = v8940;

    // 0x1810a139f: sub r9, rax
    r9 = v8942;

    // 0x1810a13a2: mov r14, r15
    r14 = v8391;

    // 0x1810a13a5: imul r9, r15
    r9 = v8944;

    // 0x1810a13bb: mov r15, qword ptr [rbp - 0x28]
    r15 = v8338;

    // 0x1810a13e6: imul r10, r14
    r10 = v8992;

    // 0x1810a13ea: mov r13, r14
    r13 = v8952;

    // 0x1810a13f1: mov r14, qword ptr [rbp - 0x18]
    r14 = v8336;

    // 0x1810a1408: mov r9, rax
    r9 = v9042;

    // 0x1810a1422: or rdi, rdx
    rdi = v9105;

    // 0x1810a1458: or rdi, rax
    rdi = v9184;

    // 0x1810a145b: sub r11, rdi
    r11 = v8940;

    // 0x1810a145e: mov rax, r11
    rax = v9207;

    // 0x1810a1461: imul rax, r13
    rax = v9215;

    // 0x1810a1490: mov rsi, rdx
    rsi = v9268;

    // 0x1810a14c2: mov rcx, rdx
    rcx = v9313;

    // 0x1810a14c5: sub rcx, rdi
    rcx = v9332;

    // 0x1810a14cf: lea r12, [rax + rdi]
    r12 = v9217;

    // 0x1810a14da: add r12, rcx
    r12 = v9353;

    // 0x1810a14f7: sub r11, rcx
    r11 = v9405;

    // 0x1810a14fa: imul ecx, dword ptr [rbp - 0x100], 0x392c5e6d
    rcx = t177;

    // 0x1810a1504: mov r15, qword ptr [rbp - 0x20]
    r15 = v8958;

    // 0x1810a150e: lea r13d, [r15 + rcx]
    r13 = t177;

    // 0x1810a1512: mov edx, r13d
    rdx = t177;

    // 0x1810a1515: sub r13d, r14d
    r13 = t177;

    // 0x1810a1518: sub r13d, r14d
    r13 = t177;

    // 0x1810a1524: mov r9d, ecx
    r9 = t177;

    // 0x1810a1527: and r9d, ebx
    r9 = t178;

    // 0x1810a152a: and edx, ebx
    rdx = t179;

    // 0x1810a152c: and r13d, ebx
    r13 = t180;

    // 0x1810a1536: mov eax, ecx
    rax = t177;

    // 0x1810a153f: shr eax, 0xb
    rax = t181;

    // 0x1810a1542: lea esi, [r10 + rax]
    rsi = t181;

    // 0x1810a1546: and eax, ebx
    rax = t182;

    // 0x1810a1564: add esi, edi
    rsi = t181;

    // 0x1810a1566: mov edx, esi
    rdx = t181;

    // 0x1810a1568: and edx, ebx
    rdx = t183;

    // 0x1810a156a: sub esi, r8d
    rsi = t181;

    // 0x1810a156d: sub esi, r9d
    rsi = t181;

    // 0x1810a1570: and ebx, esi
    rbx = t184;

    // 0x1810a1572: shl esi, 0xb
    rsi = t185;

    // 0x1810a1575: or esi, r13d
    rsi = t186;

    // 0x1810a157c: mov r13d, ecx
    r13 = t177;

    // 0x1810a157f: shr r13d, 0x16
    r13 = t187;

    // 0x1810a15c4: add r13d, r15d
    r13 = t187;

    // 0x1810a15c7: add r13d, eax
    r13 = t187;

    // 0x1810a15ca: sub r13d, edx
    r13 = t187;

    // 0x1810a15cd: shl r13d, 0x16
    r13 = t188;

    // 0x1810a15d1: and esi, 0x3fffff
    rsi = t189;

    // 0x1810a15d7: or esi, r13d
    rsi = t190;

    // 0x1810a15da: mov r15, qword ptr [rbp - 0x28]
    r15 = v8338;

    // 0x1810a15e6: sub eax, esi
    rax = t191;

    // 0x1810a15e8: add eax, 0xea04e530
    rax = t192;

    // 0x1810a15ed: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9268;

    // 0x1810a15f4: add eax, esi
    rax = t190;

    // 0x1810a1607: mov r8, qword ptr [rbp - 0x10]
    r8 = v8395;

    // 0x1810a160b: mov rcx, r8
    rcx = v9887;

    // 0x1810a162b: mov rsi, rcx
    rsi = v9918;

    // 0x1810a1635: mov r13, qword ptr [rbp - 0x18]
    r13 = v8336;

    // 0x1810a163c: add rax, rdx
    rax = v9939;

    // 0x1810a169e: mov rcx, r8
    rcx = v9887;

    // 0x1810a16b8: add rax, rdx
    rax = v10082;

    // 0x1810a16de: mov rcx, r13
    rcx = v9937;

    // 0x1810a16e1: mov rbx, r13
    rbx = v9937;

    // 0x1810a16ea: mov rsi, rcx
    rsi = v10134;

    // 0x1810a1716: mov rdx, rcx
    rdx = v10164;

    // 0x1810a1719: mov r10, rcx
    r10 = v10164;

    // 0x1810a171c: xor rdx, rax
    rdx = v10168;

    // 0x1810a1723: mov rcx, rdx
    rcx = v10181;

    // 0x1810a172a: mov r9, rdx
    r9 = v10181;

    // 0x1810a173e: mov r8, r10
    r8 = v10172;

    // 0x1810a1741: xor r8, rdi
    r8 = v10210;

    // 0x1810a1748: mov rcx, r8
    rcx = v10221;

    // 0x1810a174f: mov r11, r8
    r11 = v10221;

    // 0x1810a1785: mov rdi, r10
    rdi = v10172;

    // 0x1810a1788: xor rdi, rax
    rdi = v10288;

    // 0x1810a178f: mov rcx, rdi
    rcx = v10310;

    // 0x1810a1796: mov r8, rdi
    r8 = v10310;

    // 0x1810a17cd: mov rdi, r10
    rdi = v10172;

    // 0x1810a17d0: xor rdi, rdx
    rdi = v10393;

    // 0x1810a17d7: mov rcx, rdi
    rcx = v10404;

    // 0x1810a17de: mov r8, rdi
    r8 = v10404;

    // 0x1810a1840: mov r9, rbx
    r9 = v10132;

    // 0x1810a1866: mov r12, qword ptr [rbp - 0x30]
    r12 = v8952;

    // 0x1810a186a: imul rdi, r12
    rdi = v10529;

    // 0x1810a1879: mov rbx, rsi
    rbx = v10150;

    // 0x1810a187c: sub rsi, r13
    rsi = v10150;

    // 0x1810a1886: imul rdx, r12
    rdx = v10605;

    // 0x1810a1894: mov r10, rsi
    r10 = v10619;

    // 0x1810a189b: sub r10, r13
    r10 = v10627;

    // 0x1810a18a5: mov r11, r10
    r11 = v10640;

    // 0x1810a18ab: lea rcx, [r14 + r13]
    rcx = v10128;

    // 0x1810a18b6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9268;

    // 0x1810a18cc: mov rdi, r15
    rdi = v9828;

    // 0x1810a18d2: mov r11, qword ptr [rbp - 0x10]
    r11 = v8395;

    // 0x1810a18e6: mov r13, qword ptr [rbp - 0xc8]
    r13 = v9918;

    // 0x1810a18f4: add rdx, r14
    rdx = v10744;

    // 0x1810a1960: sub rbx, rdx
    rbx = v10584;

    // 0x1810a196d: imul r11, r12
    r11 = v10875;

    // 0x1810a1971: sub rsi, rdx
    rsi = v10619;

    // 0x1810a1978: mov r14, rsi
    r14 = v10887;

    // 0x1810a1985: lea r9, [rdx + rsi]
    r9 = v10916;

    // 0x1810a19a5: mov r12, qword ptr [rbp - 0x10]
    r12 = v8395;

    // 0x1810a19a9: mov r11, r12
    r11 = v10963;

    // 0x1810a19c0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8336;

    // 0x1810a19c7: add rax, r14
    rax = v10991;

    // 0x1810a19e7: mov r11, r12
    r11 = v10963;

    // 0x1810a1a01: add rax, r14
    rax = v11044;

    // 0x1810a1a26: mov r11, r12
    r11 = v10963;

    // 0x1810a1a40: add rax, r14
    rax = v11108;

    // 0x1810a1a65: mov r11, r12
    r11 = v10963;

    // 0x1810a1a7f: add rax, r14
    rax = v11172;

    // 0x1810a1aa4: mov r11, r12
    r11 = v10963;

    // 0x1810a1abe: add rax, r14
    rax = v11236;

    // 0x1810a1ae3: mov r11, r12
    r11 = v10963;

    // 0x1810a1afd: add rax, r14
    rax = v11300;

    // 0x1810a1b41: imul rsi, qword ptr [rbp - 0x108]
    rsi = t193;

    // 0x1810a1b53: add r11, rsi
    r11 = t194;

    // 0x1810a1b56: sub r11, r14
    r11 = v11381;

    // 0x1810a1b5c: add rax, r14
    rax = v11397;

    // 0x1810a1b5f: mov r14, qword ptr [rbp - 0x70]
    r14 = v9392;

    // 0x1810a1b67: add rax, r11
    rax = v11405;

    // 0x1810a1baa: mov r13, rdi
    r13 = v10709;

    // 0x1810a1bad: mov r8, qword ptr [rbp - 0x120]
    r8 = v8535;

    // 0x1810a1bc1: mov r11, qword ptr [rbp - 0x30]
    r11 = v8952;

    // 0x1810a1bc5: imul rsi, r11
    rsi = v11461;

    // 0x1810a1bc9: mov rax, qword ptr [rbp - 0x48]
    rax = v10669;

    // 0x1810a1bd6: sub r8, qword ptr [rbp - 0xc0]
    r8 = v11524;

    // 0x1810a1bdd: mov rbx, rcx
    rbx = v10690;

    // 0x1810a1be4: add rax, r10
    rax = v11508;

    // 0x1810a1be7: mov rcx, rax
    rcx = v11546;

    // 0x1810a1bea: sub r8, r10
    r8 = v11532;

    // 0x1810a1c16: mov rsi, rdi
    rsi = v11578;

    // 0x1810a1c19: mov r8, rdi
    r8 = v11578;

    // 0x1810a1c37: or rax, rsi
    rax = v11593;

    // 0x1810a1c3d: mov rsi, r8
    rsi = v11604;

    // 0x1810a1c62: add rax, rcx
    rax = v11715;

    // 0x1810a1c65: mov r10, qword ptr [rbp - 0x58]
    r10 = v10465;

    // 0x1810a1c6d: mov r9, qword ptr [rbp - 0x20]
    r9 = v10619;

    // 0x1810a1c71: mov rcx, r9
    rcx = v11737;

    // 0x1810a1c74: sub rcx, rax
    rcx = v11739;

    // 0x1810a1c77: add rax, r12
    rax = v11482;

    // 0x1810a1c7a: mov r8, r11
    r8 = v11500;

    // 0x1810a1c7d: imul rcx, r11
    rcx = v11741;

    // 0x1810a1c81: mov cl, byte ptr [rcx + rax]
    rcx = t195;

    // 0x1810a1ca5: imul rsi, r11
    rsi = v11784;

    // 0x1810a1cb3: add rdx, rax
    rdx = v11798;

    // 0x1810a1cb6: mov rax, qword ptr [rbp - 0x60]
    rax = v10887;

    // 0x1810a1cbd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10918;

    // 0x1810a1cc8: add rsi, rax
    rsi = v11826;

    // 0x1810a1ccb: add rdx, rax
    rdx = v11806;

    // 0x1810a1ce7: mov rsi, rdi
    rsi = v11866;

    // 0x1810a1cea: mov r11, rdi
    r11 = v11866;

    // 0x1810a1d07: or rax, rsi
    rax = v11881;

    // 0x1810a1d0a: mov rdx, r11
    rdx = v11890;

    // 0x1810a1d2a: mov r15, r12
    r15 = v11482;

    // 0x1810a1d30: add rax, rdx
    rax = v12001;

    // 0x1810a1d37: mov r12, r10
    r12 = v11731;

    // 0x1810a1d3a: mov rdx, r9
    rdx = v11737;

    // 0x1810a1d3d: sub rdx, rax
    rdx = v12023;

    // 0x1810a1d40: add rax, r15
    rax = v11999;

    // 0x1810a1d43: imul rdx, r8
    rdx = v12025;

    // 0x1810a1d47: mov r10, r8
    r10 = v11757;

    // 0x1810a1d4a: mov edi, ecx
    rdi = t196;

    // 0x1810a1d4c: shr dil, 3
    rdi = t197;

    // 0x1810a1d50: mov r8d, ecx
    r8 = t198;

    // 0x1810a1d53: shr r8b, 2
    r8 = t199;

    // 0x1810a1d57: and r8b, 3
    r8 = t200;

    // 0x1810a1d5b: lea esi, [rcx + 4]
    rsi = t201;

    // 0x1810a1d62: sete bl
    rbx = t202;

    // 0x1810a1d65: add dil, bl
    rdi = t203;

    // 0x1810a1d68: lea r11d, [rdi + 1]
    r11 = t204;

    // 0x1810a1d6c: mov r14d, r11d
    r14 = t204;

    // 0x1810a1d6f: sub r11b, r8b
    r11 = t205;

    // 0x1810a1d72: mov r8d, r11d
    r8 = t206;

    // 0x1810a1d75: shl r11b, 3
    r11 = t207;

    // 0x1810a1d79: and sil, 7
    rsi = t208;

    // 0x1810a1d7d: or sil, r11b
    rsi = t209;

    // 0x1810a1d80: and r14b, 7
    r14 = t210;

    // 0x1810a1d84: and r8b, 7
    r8 = t211;

    // 0x1810a1d88: mov r11d, ecx
    r11 = t212;

    // 0x1810a1d8b: shr r11b, 6
    r11 = t213;

    // 0x1810a1d8f: shr cl, 5
    rcx = t214;

    // 0x1810a1d92: and cl, 2
    rcx = t215;

    // 0x1810a1d99: sete dil
    rdi = t216;

    // 0x1810a1d9d: and dil, bl
    rdi = t217;

    // 0x1810a1da3: sete bl
    rbx = t218;

    // 0x1810a1da6: or bl, dil
    rbx = t219;

    // 0x1810a1dac: seta dil
    rdi = t220;

    // 0x1810a1db0: or dil, cl
    rdi = t221;

    // 0x1810a1db3: add bl, r11b
    rbx = t222;

    // 0x1810a1db6: sub bl, dil
    rbx = t223;

    // 0x1810a1db9: shl bl, 6
    rbx = t224;

    // 0x1810a1dbc: and sil, 0x3f
    rsi = t225;

    // 0x1810a1dc0: or sil, bl
    rsi = t226;

    // 0x1810a1dc3: add sil, 0x40
    rsi = t227;

    // 0x1810a1dd8: mov r11, qword ptr [rbp - 0xb0]
    r11 = v10584;

    // 0x1810a1e0d: mov r8, r9
    r8 = v11737;

    // 0x1810a1e10: mov rax, r9
    rax = v11737;

    // 0x1810a1e13: sub rax, rcx
    rax = v12321;

    // 0x1810a1e16: add rcx, r15
    rcx = v11999;

    // 0x1810a1e19: imul rax, r10
    rax = v12323;

    // 0x1810a1e2b: mov rdx, r13
    rdx = v11478;

    // 0x1810a1e4f: mov rbx, rdx
    rbx = v12356;

    // 0x1810a1e52: mov rax, qword ptr [rbp - 0x10]
    rax = v8395;

    // 0x1810a1e66: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9238;

    // 0x1810a1e6d: or rdx, qword ptr [rbp - 0x70]
    rdx = v12417;

    // 0x1810a1e71: imul rcx, rdx
    rcx = v12409;

    // 0x1810a1e75: mov r9, qword ptr [rbp - 0x18]
    r9 = v8336;

    // 0x1810a1e7f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9002;

    // 0x1810a1e99: mov r11, qword ptr [rbp - 0x38]
    r11 = v8459;

    // 0x1810a1e9d: mov rdx, r15
    rdx = v11999;

    // 0x1810a1ea3: mov rdi, r12
    rdi = v12021;

    // 0x1810a1eaa: mov r12, r8
    r12 = v12319;

    // 0x1810a1ead: mov rax, r8
    rax = v12319;

    // 0x1810a1eb0: sub rax, r11
    rax = v12495;

    // 0x1810a1eb7: add r11, r15
    r11 = v11999;

    // 0x1810a1ec2: add rdx, rsi
    rdx = v12477;

    // 0x1810a1ec5: mov rax, rdx
    rax = v12539;

    // 0x1810a1ec8: sub r12, rsi
    r12 = v12493;

    // 0x1810a1ecb: sub rcx, rsi
    rcx = v12467;

    // 0x1810a1ece: mov rdx, r12
    rdx = v12549;

    // 0x1810a1ed1: imul rdx, r10
    rdx = v12565;

    // 0x1810a1eeb: mov r15, qword ptr [rbp - 0x68]
    r15 = v9268;

    // 0x1810a1ef3: add rax, rsi
    rax = v12589;

    // 0x1810a1efa: sub r12, rsi
    r12 = v12597;

    // 0x1810a1f0e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8600;

    // 0x1810a1f18: mov rax, qword ptr [rbp - 0xb8]
    rax = v10805;

    // 0x1810a1f33: mov rax, qword ptr [rbp - 0x78]
    rax = v10172;

    // 0x1810a1f37: xor rax, rdi
    rax = v12698;

    // 0x1810a1f3e: mov rcx, rax
    rcx = v12709;

    // 0x1810a1f45: mov rbx, rax
    rbx = v12709;

    // 0x1810a1f6d: mov r12, qword ptr [rbp - 0x90]
    r12 = v11866;

    // 0x1810a1f74: mov r8, r12
    r8 = v12761;

    // 0x1810a1f77: xor r8, rdi
    r8 = v12759;

    // 0x1810a1f7e: mov rcx, r8
    rcx = v12772;

    // 0x1810a1f85: mov rdx, r8
    rdx = v12772;

    // 0x1810a1fab: mov r9, r12
    r9 = v12761;

    // 0x1810a1fae: xor r9, r8
    r9 = v12830;

    // 0x1810a1fb5: mov rcx, r9
    rcx = v12841;

    // 0x1810a1fbc: mov rdi, r9
    rdi = v12841;

    // 0x1810a1fe7: mov r9, r12
    r9 = v12761;

    // 0x1810a1fea: xor r9, rdx
    r9 = v12897;

    // 0x1810a1ff1: mov rcx, r9
    rcx = v12908;

    // 0x1810a1ff8: mov r10, r9
    r10 = v12908;

    // 0x1810a2019: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8952;

    // 0x1810a201d: mov r14, qword ptr [rbp - 0x60]
    r14 = v10887;

    // 0x1810a2021: imul r14, rsi
    r14 = v12966;

    // 0x1810a2025: mov rax, qword ptr [rbp - 0x10]
    rax = v12497;

    // 0x1810a2029: imul rax, rsi
    rax = v12972;

    // 0x1810a2031: mov rax, qword ptr [rbp - 0x20]
    rax = v12630;

    // 0x1810a2042: mov r15, qword ptr [rbp - 0x18]
    r15 = v12671;

    // 0x1810a2046: add r11, r15
    r11 = v13010;

    // 0x1810a206f: mov r9, r12
    r9 = v12761;

    // 0x1810a2072: xor r9, r8
    r9 = v13057;

    // 0x1810a2079: mov rcx, r9
    rcx = v13068;

    // 0x1810a2080: mov r10, r9
    r10 = v13068;

    // 0x1810a20ae: mov r12, rcx
    r12 = v13136;

    // 0x1810a20bf: mov rax, qword ptr [rbp - 0xf8]
    rax = v11062;

    // 0x1810a20c6: mov r9, rax
    r9 = v13158;

    // 0x1810a20c9: xor r9, r8
    r9 = v13156;

    // 0x1810a20d0: mov rcx, r9
    rcx = v13169;

    // 0x1810a20d7: mov rdi, r9
    rdi = v13169;

    // 0x1810a20eb: mov rbx, rax
    rbx = v13158;

    // 0x1810a20ee: xor rbx, r11
    rbx = v13198;

    // 0x1810a20f5: mov rcx, rbx
    rcx = v13209;

    // 0x1810a20fc: mov r10, rbx
    r10 = v13209;

    // 0x1810a2118: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8338;

    // 0x1810a2138: sub r9, rdx
    r9 = v13299;

    // 0x1810a213b: imul r9, r8
    r9 = v13301;

    // 0x1810a2160: mov r12, rax
    r12 = v13158;

    // 0x1810a2163: mov r11, rax
    r11 = v13158;

    // 0x1810a2166: xor r11, rdi
    r11 = v13333;

    // 0x1810a216d: mov rcx, r11
    rcx = v13346;

    // 0x1810a2174: mov rbx, r11
    rbx = v13346;

    // 0x1810a217b: shr rbx, cl
    rbx = v13361;

    // 0x1810a21a9: mov r8, rax
    r8 = v13158;

    // 0x1810a21ac: xor r8, rdi
    r8 = v13415;

    // 0x1810a21b3: mov rcx, r8
    rcx = v13426;

    // 0x1810a21ba: mov r11, r8
    r11 = v13426;

    // 0x1810a21c4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10918;

    // 0x1810a21c8: mov rax, qword ptr [rbp - 0x48]
    rax = v12367;

    // 0x1810a21d0: mov rax, qword ptr [rbp - 0x10]
    rax = v12974;

    // 0x1810a21d4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12516;

    // 0x1810a2216: mov rsi, rcx
    rsi = v13534;

    // 0x1810a2227: mov r8, r12
    r8 = v13335;

    // 0x1810a222a: xor r8, rax
    r8 = v13554;

    // 0x1810a2231: mov rcx, r8
    rcx = v13565;

    // 0x1810a2238: mov rdi, r8
    rdi = v13565;

    // 0x1810a2253: add r9, rdx
    r9 = v13309;

    // 0x1810a2256: mov rax, rdi
    rax = v13605;

    // 0x1810a2277: mov r8, r11
    r8 = v13522;

    // 0x1810a2281: mov rcx, r8
    rcx = v13666;

    // 0x1810a2288: mov rax, r8
    rax = v13666;

    // 0x1810a228f: shr rax, cl
    rax = v13681;

    // 0x1810a2292: add r13, r9
    r13 = v13623;

    // 0x1810a22a6: mov r8, r11
    r8 = v13522;

    // 0x1810a22b0: mov rcx, r8
    rcx = v13725;

    // 0x1810a22b7: mov r10, r8
    r10 = v13725;

    // 0x1810a22c8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8338;

    // 0x1810a22cc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9268;

    // 0x1810a22eb: mov r9, rdx
    r9 = v13799;

    // 0x1810a2315: mov r8, r11
    r8 = v13522;

    // 0x1810a231f: mov rcx, r8
    rcx = v13851;

    // 0x1810a2326: mov r10, r8
    r10 = v13851;

    // 0x1810a2361: mov r10, r11
    r10 = v13522;

    // 0x1810a2364: mov rbx, r11
    rbx = v13522;

    // 0x1810a2375: mov rcx, r10
    rcx = v13957;

    // 0x1810a237c: mov r11, r10
    r11 = v13957;

    // 0x1810a23b0: mov rdi, rcx
    rdi = v14027;

    // 0x1810a23c4: mov rcx, rbx
    rcx = v14045;

    // 0x1810a23cb: mov rsi, rbx
    rsi = v14045;

    // 0x1810a23d2: shr rsi, cl
    rsi = v14060;

    // 0x1810a23d7: mov rdx, rdi
    rdx = v14074;

    // 0x1810a23ec: mov rax, rsi
    rax = v14105;

    // 0x1810a23f9: sub rax, r9
    rax = v14125;

    // 0x1810a2406: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8323;

    // 0x1810a240d: mov r14, rdi
    r14 = v14154;

    // 0x1810a2410: xor r14, r11
    r14 = t228;

    // 0x1810a2413: imul r14, r11
    r14 = t229;

    // 0x1810a2417: mov rcx, r14
    rcx = v14165;

    // 0x1810a241a: shr rcx, 0x3c
    rcx = t230;

    // 0x1810a241e: mov rbx, r14
    rbx = v14165;

    // 0x1810a2421: shr rbx, 0x20
    rbx = t231;

    // 0x1810a2425: shr rbx, cl
    rbx = t232;

    // 0x1810a2435: xor rbx, r14
    rbx = t233;

    // 0x1810a2438: imul rbx, r11
    rbx = t234;

    // 0x1810a2446: mov r11, rdi
    r11 = v14154;

    // 0x1810a2449: xor r11, rax
    r11 = t235;

    // 0x1810a244c: imul r11, rax
    r11 = t236;

    // 0x1810a2450: mov rcx, r11
    rcx = v14226;

    // 0x1810a2453: shr rcx, 0x3c
    rcx = t237;

    // 0x1810a2457: mov r15, r11
    r15 = v14226;

    // 0x1810a245a: shr r15, 0x20
    r15 = t238;

    // 0x1810a245e: shr r15, cl
    r15 = t239;

    // 0x1810a2461: xor r15, r11
    r15 = t240;

    // 0x1810a2464: imul r15, rax
    r15 = t241;

    // 0x1810a2470: add r11, r13
    r11 = v13695;

    // 0x1810a2473: mov rax, qword ptr [rbp - 0x28]
    rax = v8338;

    // 0x1810a2479: mov r9, qword ptr [rbp - 0x70]
    r9 = v9392;

    // 0x1810a249f: add r11, rdx
    r11 = v14303;

    // 0x1810a24a2: xor rbx, r15
    rbx = t242;

    // 0x1810a24c0: mov rax, rdi
    rax = v14154;

    // 0x1810a24c3: mov r14, rdi
    r14 = v14154;

    // 0x1810a24c6: xor r14, rbx
    r14 = t243;

    // 0x1810a24c9: imul r14, rbx
    r14 = t244;

    // 0x1810a24cd: mov rcx, r14
    rcx = v14370;

    // 0x1810a24d0: shr rcx, 0x3c
    rcx = t245;

    // 0x1810a24d4: mov r12, r14
    r12 = v14370;

    // 0x1810a24d7: shr r12, 0x20
    r12 = t246;

    // 0x1810a24db: shr r12, cl
    r12 = t247;

    // 0x1810a24de: xor r12, r14
    r12 = t248;

    // 0x1810a24e1: imul r12, rbx
    r12 = t249;

    // 0x1810a24e5: xor r12, r15
    r12 = t250;

    // 0x1810a24f5: sete r8b
    r8 = t251;

    // 0x1810a2507: mov r14, rdi
    r14 = v14154;

    // 0x1810a250a: xor r14, rbx
    r14 = t252;

    // 0x1810a250d: imul r14, rbx
    r14 = t253;

    // 0x1810a2511: mov rcx, r14
    rcx = v14444;

    // 0x1810a2514: shr rcx, 0x3c
    rcx = t254;

    // 0x1810a2518: mov r12, r14
    r12 = v14444;

    // 0x1810a251b: shr r12, 0x20
    r12 = t255;

    // 0x1810a251f: shr r12, cl
    r12 = t256;

    // 0x1810a2522: xor r12, r14
    r12 = t257;

    // 0x1810a2525: imul r12, rbx
    r12 = t258;

    // 0x1810a2529: xor r12, r15
    r12 = t259;

    // 0x1810a2539: sete dil
    rdi = t260;

    // 0x1810a254b: xor rax, r14
    rax = t261;

    // 0x1810a254e: imul rax, r14
    rax = t262;

    // 0x1810a2552: mov rcx, rax
    rcx = v14516;

    // 0x1810a2555: shr rcx, 0x3c
    rcx = t263;

    // 0x1810a2559: mov r12, rax
    r12 = v14516;

    // 0x1810a255c: shr r12, 0x20
    r12 = t264;

    // 0x1810a2560: shr r12, cl
    r12 = t265;

    // 0x1810a2563: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12611;

    // 0x1810a2567: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12991;

    // 0x1810a256b: mov r10, qword ptr [rbp - 0xa8]
    r10 = v13012;

    // 0x1810a2576: xor r12, rax
    r12 = t266;

    // 0x1810a2579: imul r12, r14
    r12 = t267;

    // 0x1810a257d: xor r12, r15
    r12 = t268;

    // 0x1810a2580: sub r12, r13
    r12 = t269;

    // 0x1810a2583: sub r12, qword ptr [rbp - 0x130]
    r12 = v14580;

    // 0x1810a258a: sub r12, rsi
    r12 = v14588;

    // 0x1810a258d: sub r12, rdx
    r12 = v14596;

    // 0x1810a259a: add rcx, r12
    rcx = t270;

    // 0x1810a259d: and r8b, byte ptr [rbp - 0x78]
    r8 = t271;

    // 0x1810a25a1: and r8b, dil
    r8 = t272;

    // 0x1810a25a4: movzx eax, r8b
    rax = t273;

    // 0x1810a25af: mov r14, rax
    r14 = v14640;

    // 0x1810a25b6: add rcx, r11
    rcx = v14328;

    // 0x1810a25b9: mov r9, rcx
    r9 = v14664;

    // 0x1810a25d3: mov r8, qword ptr [rbp - 0x148]
    r8 = v11190;

    // 0x1810a25da: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8323;

    // 0x1810a25e1: sub rdi, r8
    rdi = v14714;

    // 0x1810a25f5: or r14, qword ptr [rbp - 0x50]
    r14 = v14311;

    // 0x1810a25f9: mov r13, r14
    r13 = v14753;

    // 0x1810a25fc: mov r15, qword ptr [rbp - 0x18]
    r15 = v13786;

    // 0x1810a2600: or r13, r15
    r13 = v14762;

    // 0x1810a2603: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14074;

    // 0x1810a2607: or r13, rsi
    r13 = v14771;

    // 0x1810a2614: or r13, rax
    r13 = v14780;

    // 0x1810a2617: mov rax, rdi
    rax = v14716;

    // 0x1810a261e: add rax, r8
    rax = v14712;

    // 0x1810a2621: mov r8, qword ptr [rbp - 0x168]
    r8 = v7869;

    // 0x1810a2632: or rcx, qword ptr [rbp - 0x98]
    rcx = v9238;

    // 0x1810a2639: mov rax, qword ptr [rbp - 0xd0]
    rax = v8522;

    // 0x1810a2640: mov r11, qword ptr [rbp - 0x108]
    r11 = v8587;

    // 0x1810a2647: sub rax, r11
    rax = t274;

    // 0x1810a264a: mov rdx, rcx
    rdx = v14845;

    // 0x1810a264d: or rdx, rsi
    rdx = v14864;

    // 0x1810a2657: imul rax, rdx
    rax = v14856;

    // 0x1810a265b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8561;

    // 0x1810a2662: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11578;

    // 0x1810a2669: sub rsi, rdx
    rsi = v14888;

    // 0x1810a2670: add rsi, rdx
    rsi = v14890;

    // 0x1810a267a: sub rdx, r11
    rdx = t275;

    // 0x1810a267d: sub rdx, rax
    rdx = t276;

    // 0x1810a2680: add rax, r11
    rax = t277;

    // 0x1810a2683: mov rdi, r14
    rdi = v14753;

    // 0x1810a268a: add rdx, rax
    rdx = v14939;

    // 0x1810a2691: mov r10, qword ptr [rbp - 0x28]
    r10 = v8338;

    // 0x1810a26a4: imul edx, dword ptr [rbp - 0x170]
    rdx = t278;

    // 0x1810a26b5: add edx, r9d
    rdx = t279;

    // 0x1810a26b8: add edx, 0xe84c717c
    rdx = t280;

    // 0x1810a26c8: imul r14, rdx
    r14 = t281;

    // 0x1810a26d6: imul r12, rdx
    r12 = t282;

    // 0x1810a26e4: add rdx, r12
    rdx = t283;

    // 0x1810a26ec: mov r9, qword ptr [rbp - 0x38]
    r9 = v13534;

    // 0x1810a26f0: or r9, qword ptr [rbp - 0x60]
    r9 = v13281;

    // 0x1810a26fb: sub r12, rdx
    r12 = v15031;

    // 0x1810a26fe: mov rax, qword ptr [rbp - 0x100]
    rax = v8548;

    // 0x1810a2705: add rax, r12
    rax = t284;

    // 0x1810a2708: imul r9, rax
    r9 = v15079;

    // 0x1810a270c: mov rbx, qword ptr [rbp - 0x138]
    rbx = v13522;

    // 0x1810a2713: add rbx, r12
    rbx = t285;

    // 0x1810a2716: sub rbx, r9
    rbx = t286;

    // 0x1810a2719: mov rsi, r15
    rsi = v14762;

    // 0x1810a2720: sub rax, r9
    rax = t287;

    // 0x1810a2723: sub rax, rbx
    rax = v15115;

    // 0x1810a2726: add rdx, r14
    rdx = v15025;

    // 0x1810a2729: mov r14, qword ptr [rbp - 0x140]
    r14 = v11429;

    // 0x1810a2730: add r12, r14
    r12 = v15069;

    // 0x1810a2733: sub r12, r9
    r12 = t288;

    // 0x1810a2736: add rdx, r9
    rdx = t289;

    // 0x1810a2739: sub r12, rbx
    r12 = v15149;

    // 0x1810a273c: add rdx, rbx
    rdx = v15157;

    // 0x1810a273f: mov r15, qword ptr [rbp - 0x10]
    r15 = v14074;

    // 0x1810a2747: sub r12, rax
    r12 = v15165;

    // 0x1810a274a: add rdx, rax
    rdx = v15173;

    // 0x1810a274d: mov rbx, rdi
    rbx = v14947;

    // 0x1810a2754: add rdx, r12
    rdx = v15195;

    // 0x1810a275b: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v8503;

    // 0x1810a2762: mov r9, qword ptr [rbp - 0x178]
    r9 = v9285;

    // 0x1810a2769: sub rdx, r9
    rdx = t290;

    // 0x1810a276c: imul rdx, qword ptr [rbp - 0xd0]
    rdx = v15232;

    // 0x1810a2774: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v8613;

    // 0x1810a277b: mov rax, qword ptr [rbp - 0x1b0]
    rax = v8482;

    // 0x1810a2782: add rax, rdi
    rax = t291;

    // 0x1810a2785: sub rax, r9
    rax = t292;

    // 0x1810a2788: sub rax, rdx
    rax = t293;

    // 0x1810a278b: add rdx, qword ptr [rbp - 0x180]
    rdx = t294;

    // 0x1810a2796: mov r12, rbx
    r12 = v15203;

    // 0x1810a2799: add rdx, rax
    rdx = v15272;

    // 0x1810a27a3: mov rax, qword ptr [rbp - 0xd8]
    rax = v14904;

    // 0x1810a27be: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v8574;

    // 0x1810a27c5: sub r9, rax
    r9 = t295;

    // 0x1810a27d2: add rdx, r9
    rdx = t296;

    // 0x1810a27d5: or rcx, rbx
    rcx = v14845;

    // 0x1810a27d8: or rcx, r15
    rcx = v15347;

    // 0x1810a27db: imul rcx, rdx
    rcx = v15339;

    // 0x1810a27ec: add rdx, rcx
    rdx = t297;

    // 0x1810a27f6: or rsi, r15
    rsi = v15181;

    // 0x1810a27f9: or rsi, qword ptr [rbp - 0xa8]
    rsi = v14780;

    // 0x1810a2800: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v11062;

    // 0x1810a2807: sub r11, rdx
    r11 = v14854;

    // 0x1810a280e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v11358;

    // 0x1810a2815: sub r9, rdx
    r9 = v15422;

    // 0x1810a2818: sub r9, rsi
    r9 = v15424;

    // 0x1810a281f: add r9, rsi
    r9 = v15418;

    // 0x1810a2822: add r9, rdx
    r9 = v15408;

    // 0x1810a282c: mov rax, qword ptr [rbp - 0x110]
    rax = v8600;

    // 0x1810a2833: mov rcx, qword ptr [rbp - 0x150]
    rcx = v11318;

    // 0x1810a283a: sub rax, rcx
    rax = v15471;

    // 0x1810a2841: add rax, rcx
    rax = v15473;

    // 0x1810a284b: mov rax, rdi
    rax = v15244;

    // 0x1810a284e: mov rcx, qword ptr [rbp - 0x158]
    rcx = v11254;

    // 0x1810a2855: sub rax, rcx
    rax = v15506;

    // 0x1810a285c: add rax, rcx
    rax = v15508;

    // 0x1810a2866: mov rax, qword ptr [rbp - 0x1c0]
    rax = v8626;

    // 0x1810a286d: sub rax, r14
    rax = v15541;

    // 0x1810a2874: add rax, r14
    rax = v15139;

    // 0x1810a2888: mov r14, qword ptr [rbp - 0x1c8]
    r14 = v8652;

    // 0x1810a288f: sub r14, rdi
    r14 = v15578;

    // 0x1810a2897: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v8639;

    // 0x1810a289e: sbb r9, r15
    r9 = v15590;

    // 0x1810a28a1: mov rax, qword ptr [rbp - 0x68]
    rax = v9268;

    // 0x1810a28ae: mov cl, byte ptr [rbp - 2]
    rcx = t298;

    // 0x1810a28b1: and cl, byte ptr [rbp - 3]
    rcx = t299;

    // 0x1810a28b4: and cl, byte ptr [rbp - 0x78]
    rcx = t300;

    // 0x1810a28b7: mov edx, ecx
    rdx = t301;

    // 0x1810a28b9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9392;

    // 0x1810a28bf: movzx edx, dl
    rdx = t302;

    // 0x1810a28f8: or rcx, rdx
    rcx = v15659;

    // 0x1810a28fb: or rcx, rax
    rcx = v15677;

    // 0x1810a2902: mov rax, rcx
    rax = v15725;

    // 0x1810a2908: add rdx, r9
    rdx = v15732;

    // 0x1810a290b: add rax, rdi
    rax = v15576;

    // 0x1810a292c: mov r9, qword ptr [rbp - 0x118]
    r9 = v8665;

    // 0x1810a2933: sub rdx, r9
    rdx = v15791;

    // 0x1810a2943: mov r13, qword ptr [rbp - 0x58]
    r13 = v13136;

    // 0x1810a2955: sub rdx, rax
    rdx = v15824;

    // 0x1810a2958: mov r11, rdx
    r11 = v15826;

    // 0x1810a295b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v15051;

    // 0x1810a2962: imul r11, rsi
    r11 = v15834;

    // 0x1810a2966: mov rdi, rdx
    rdi = v15826;

    // 0x1810a2969: sub rdi, r9
    rdi = v15842;

    // 0x1810a296c: add rax, r9
    rax = v15798;

    // 0x1810a296f: mov r15, qword ptr [rbp - 0x1d8]
    r15 = v8717;

    // 0x1810a2979: mov r14, qword ptr [rbp - 0x1e0]
    r14 = v8730;

    // 0x1810a2989: imul r9, rbx
    r9 = v15862;

    // 0x1810a2990: add r9, rdi
    r9 = v15844;

    // 0x1810a2999: mov r10, qword ptr [rbp - 0x90]
    r10 = v11866;

    // 0x1810a29a0: add rdi, r10
    rdi = v15844;

    // 0x1810a29a6: add rax, r11
    rax = v15838;

    // 0x1810a29a9: mov r11, qword ptr [rbp - 0x18]
    r11 = v13786;

    // 0x1810a29b1: sub rdx, r9
    rdx = v15916;

    // 0x1810a29b4: sub rdi, r9
    rdi = v15934;

    // 0x1810a29b7: add rax, r9
    rax = v15942;

    // 0x1810a29ba: mov r9, qword ptr [rbp - 0x10]
    r9 = v14074;

    // 0x1810a29c2: sub rdi, rdx
    rdi = v15964;

    // 0x1810a29c5: add rax, rdx
    rax = v15972;

    // 0x1810a29d9: add rdx, rdi
    rdx = v16012;

    // 0x1810a29e3: mov rax, qword ptr [rbp - 0x1e8]
    rax = v8678;

    // 0x1810a29ea: mov rdi, rax
    rdi = v16035;

    // 0x1810a29ed: and rdi, 0xffffffffffffff00
    rdi = t303;

    // 0x1810a29f4: sub rdi, rax
    rdi = t304;

    // 0x1810a29f7: add rdi, rbx
    rdi = t305;

    // 0x1810a29fa: mov rdx, qword ptr [rbp - 0x160]
    rdx = v11126;

    // 0x1810a2a01: sub rdx, rax
    rdx = t306;

    // 0x1810a2a04: imul rdx, rsi
    rdx = v16064;

    // 0x1810a2a08: mov rbx, rsi
    rbx = v15836;

    // 0x1810a2a0b: sub rdi, rdx
    rdi = t307;

    // 0x1810a2a12: add rdi, rdx
    rdi = v16072;

    // 0x1810a2a15: add rax, rdi
    rax = t308;

    // 0x1810a2a18: or r12, r9
    r12 = v15980;

    // 0x1810a2a1b: mov r11, r9
    r11 = v15980;

    // 0x1810a2a1e: neg rdi
    rdi = t309;

    // 0x1810a2a25: add rdi, rax
    rdi = v16098;

    // 0x1810a2a28: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v8704;

    // 0x1810a2a40: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v8691;

    // 0x1810a2a5e: mov rax, rcx
    rax = v15725;

    // 0x1810a2a64: add rdx, rsi
    rdx = v16175;

    // 0x1810a2a67: add rax, qword ptr [rbp - 0x190]
    rax = v9984;

    // 0x1810a2a8a: mov r12, r8
    r12 = v14814;

    // 0x1810a2a97: mov r9, qword ptr [rbp - 0x128]
    r9 = v8310;

    // 0x1810a2ab6: sub rcx, rax
    rcx = v16269;

    // 0x1810a2ab9: mov rdx, r10
    rdx = v15924;

    // 0x1810a2abc: add rdx, rcx
    rdx = v16271;

    // 0x1810a2ac2: imul rdx, rbx
    rdx = v16281;

    // 0x1810a2ac9: add rdx, rax
    rdx = v16297;

    // 0x1810a2add: add rax, rcx
    rax = v16327;

    // 0x1810a2b02: imul rcx, rbx
    rcx = v16361;

    // 0x1810a2b06: mov rdx, r14
    rdx = v15870;

    // 0x1810a2b2a: add rdx, rax
    rdx = v16395;

    // 0x1810a2b3e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8535;

    // 0x1810a2b48: imul rcx, qword ptr [rbp - 0x60]
    rcx = v16430;

    // 0x1810a2b5b: add rax, rdx
    rax = v16428;

    // 0x1810a2b88: sub rdx, rsi
    rdx = v16456;

    // 0x1810a2b91: add rcx, rsi
    rcx = v16512;

    // 0x1810a2ba5: add rdx, rdi
    rdx = v16530;

    // 0x1810a2bc7: lea rsi, [rcx + rdx]
    rsi = v16567;

    // 0x1810a2bcb: imul rsi, rbx
    rsi = v16569;

    // 0x1810a2be4: sub rcx, rdi
    rcx = v16575;

    // 0x1810a2bee: sub rcx, rdx
    rcx = v16597;

    // 0x1810a2c03: sub rcx, r8
    rcx = v16617;

    // 0x1810a2c1b: add rax, rdi
    rax = v16661;

    // 0x1810a2c1e: add rax, rdx
    rax = v16669;

    // 0x1810a2c21: add rax, r8
    rax = v16677;

    // 0x1810a2c24: add rax, r9
    rax = v16685;

    // 0x1810a2c3f: pop rbp
    rbp = v8283;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v16407;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v16542;

    // 0x180390c4e: mov rsp, r12
    rsp = v16243;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t310;
    zmm0 = t311;
    zmm0 = t312;
    zmm0 = t313;
    zmm0 = t314;
    zmm0 = t315;

    // 0x180390c85: mov r12, rsp
    r12 = v17535;

    // 0x1806c240e: mov rbp, rsp
    rbp = v17627;

    // 0x1806c242c: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v17588;

    // 0x1806c248f: mov rsi, rcx
    rsi = v17754;

    // 0x1806c24a2: imul rdi, rax
    rdi = v17774;

    // 0x1806c24bd: mov rsi, rcx
    rsi = v17754;

    // 0x1806c24d0: imul rdi, rax
    rdi = v17834;

    // 0x1806c24f7: imul rsi, rax
    rsi = v17881;

    // 0x1806c250f: mov rdi, r15
    rdi = v17662;

    // 0x1806c2512: xor rdi, rsi
    rdi = v17920;

    // 0x1806c2519: mov rcx, rdi
    rcx = v17931;

    // 0x1806c2520: mov rax, rdi
    rax = v17931;

    // 0x1806c2534: mov r10, r15
    r10 = v17662;

    // 0x1806c2537: xor r10, r8
    r10 = v17960;

    // 0x1806c253e: mov rcx, r10
    rcx = v17971;

    // 0x1806c2545: mov r11, r10
    r11 = v17971;

    // 0x1806c2577: mov r8, r15
    r8 = v17662;

    // 0x1806c257a: xor r8, rdi
    r8 = v18039;

    // 0x1806c2581: mov rcx, r8
    rcx = v18050;

    // 0x1806c2588: mov r10, r8
    r10 = v18050;

    // 0x1806c25b3: mov r10, r15
    r10 = v17662;

    // 0x1806c25ba: xor r10, r8
    r10 = v18106;

    // 0x1806c25c1: mov rcx, r10
    rcx = v18128;

    // 0x1806c25c8: mov r11, r10
    r11 = v18128;

    // 0x1806c25fd: mov r10, r15
    r10 = v17662;

    // 0x1806c2600: xor r10, rdi
    r10 = v18200;

    // 0x1806c2607: mov rcx, r10
    rcx = v18211;

    // 0x1806c260e: mov r11, r10
    r11 = v18211;

    // 0x1806c264b: mov r13, r14
    r13 = v17664;

    // 0x1806c2652: mov rsi, r12
    rsi = v17544;

    // 0x1806c2667: mov r8, r12
    r8 = v18320;

    // 0x1806c266a: xor r8, r11
    r8 = v18324;

    // 0x1806c2671: mov rcx, r8
    rcx = v18335;

    // 0x1806c2678: mov r10, r8
    r10 = v18335;

    // 0x1806c268f: mov r15, r12
    r15 = v18320;

    // 0x1806c2692: xor r15, r14
    r15 = v18371;

    // 0x1806c2699: mov rcx, r15
    rcx = v18382;

    // 0x1806c26a0: mov r8, r15
    r8 = v18382;

    // 0x1806c26c2: mov r14, r12
    r14 = v18320;

    // 0x1806c26c5: xor r14, r11
    r14 = v18433;

    // 0x1806c26cc: mov rcx, r14
    rcx = v18444;

    // 0x1806c26d3: mov r15, r14
    r15 = v18444;

    // 0x1806c270e: mov r14, r12
    r14 = v18320;

    // 0x1806c2711: xor r14, r11
    r14 = v18516;

    // 0x1806c2718: mov rcx, r14
    rcx = v18527;

    // 0x1806c271f: mov r15, r14
    r15 = v18527;

    // 0x1806c2783: add r8, rcx
    r8 = v18646;

    // 0x1806c2790: mov r10, r8
    r10 = v18659;

    // 0x1806c2793: mov rsi, r8
    rsi = v18659;

    // 0x1806c2796: xor r10, r11
    r10 = v18667;

    // 0x1806c279d: mov rcx, r10
    rcx = v18680;

    // 0x1806c27a4: mov r8, r10
    r8 = v18680;

    // 0x1806c27b8: mov r15, rsi
    r15 = v18671;

    // 0x1806c27bb: xor r15, r14
    r15 = v18709;

    // 0x1806c27c2: mov rcx, r15
    rcx = v18720;

    // 0x1806c27c9: mov r13, r15
    r13 = v18720;

    // 0x1806c27fb: mov r14, rsi
    r14 = v18671;

    // 0x1806c27fe: xor r14, r10
    r14 = v18787;

    // 0x1806c2805: mov rcx, r14
    rcx = v18798;

    // 0x1806c280c: mov r15, r14
    r15 = v18798;

    // 0x1806c2813: shr r15, cl
    r15 = v18813;

    // 0x1806c283d: sub r14, rdi
    r14 = v18872;

    // 0x1806c285c: mov r15, rsi
    r15 = v18671;

    // 0x1806c2866: xor r15, r11
    r15 = v18903;

    // 0x1806c286d: mov rcx, r15
    rcx = v18925;

    // 0x1806c2874: mov r13, r15
    r13 = v18925;

    // 0x1806c2898: mov rcx, qword ptr [rbp - 0x38]
    rcx = v18318;

    // 0x1806c289c: mov rax, qword ptr [rcx]
    rax = v17567;

    // 0x1806c28a3: mov rax, qword ptr [rcx + 0x38]
    rax = v14953;

    // 0x1806c28ab: mov rax, qword ptr [rcx + 0x78]
    rax = v15209;

    // 0x1806c28b6: mov rax, qword ptr [rcx + 0x80]
    rax = v15286;

    // 0x1806c28c4: mov rax, qword ptr [rcx + 0xa0]
    rax = v2055;

    // 0x1806c2906: mov rax, qword ptr [rbp - 0x28]
    rax = v17794;

    // 0x1806c2932: xor rsi, r9
    rsi = v19120;

    // 0x1806c2939: mov rcx, rsi
    rcx = v19129;

    // 0x1806c2940: mov rax, rsi
    rax = v19129;

    // 0x1806c2964: add r14, rdi
    r14 = v18284;

    // 0x1806c2967: mov rcx, rax
    rcx = v19189;

    // 0x1806c296a: sub rcx, r14
    rcx = v19215;

    // 0x1806c297e: add r15, r14
    r15 = v19207;

    // 0x1806c298b: mov rax, r11
    rax = v19114;

    // 0x1806c298e: mov r8, r11
    r8 = v19114;

    // 0x1806c2991: xor r8, rdi
    r8 = v19247;

    // 0x1806c2998: mov rcx, r8
    rcx = v19260;

    // 0x1806c299f: mov rsi, r8
    rsi = v19260;

    // 0x1806c29b3: xor r11, r10
    r11 = v19289;

    // 0x1806c29ba: mov rcx, r11
    rcx = v19298;

    // 0x1806c29c1: mov rbx, r11
    rbx = v19298;

    // 0x1806c29e9: mov rbx, rcx
    rbx = v19358;

    // 0x1806c29fd: mov r8, rax
    r8 = v19249;

    // 0x1806c2a00: mov rdx, rax
    rdx = v19249;

    // 0x1806c2a03: xor r8, rdi
    r8 = v19378;

    // 0x1806c2a0a: mov rcx, r8
    rcx = v19391;

    // 0x1806c2a11: mov r10, r8
    r10 = v19391;

    // 0x1806c2a39: mov rax, qword ptr [rbp - 0x40]
    rax = v17664;

    // 0x1806c2a52: sub r11, r15
    r11 = v19480;

    // 0x1806c2a59: mov rcx, rbx
    rcx = v19365;

    // 0x1806c2a6c: mov r8, rdx
    r8 = v19382;

    // 0x1806c2a6f: mov r14, rdx
    r14 = v19382;

    // 0x1806c2a79: xor r8, rdi
    r8 = v19505;

    // 0x1806c2a80: mov rcx, r8
    rcx = v19529;

    // 0x1806c2a87: mov r10, r8
    r10 = v19529;

    // 0x1806c2ac1: mov r13, rax
    r13 = v19611;

    // 0x1806c2ad2: mov rdi, r14
    rdi = v19509;

    // 0x1806c2ad5: xor rdi, rdx
    rdi = v19631;

    // 0x1806c2adc: mov rcx, rdi
    rcx = v19642;

    // 0x1806c2ae3: mov r8, rdi
    r8 = v19642;

    // 0x1806c2af7: sub r8, r15
    r8 = v19682;

    // 0x1806c2afa: sub r8, r11
    r8 = v19689;

    // 0x1806c2b07: mov r10, r12
    r10 = v18320;

    // 0x1806c2b0a: xor r10, rsi
    r10 = v19705;

    // 0x1806c2b11: mov rcx, r10
    rcx = v19716;

    // 0x1806c2b18: mov rdx, r10
    rdx = v19716;

    // 0x1806c2b40: mov r10, r12
    r10 = v18320;

    // 0x1806c2b43: xor r10, rsi
    r10 = v19766;

    // 0x1806c2b4a: mov rcx, r10
    rcx = v19777;

    // 0x1806c2b51: mov r8, r10
    r8 = v19777;

    // 0x1806c2b6f: mov rbx, r12
    rbx = v18320;

    // 0x1806c2b72: xor rbx, r10
    rbx = v19824;

    // 0x1806c2b79: mov rcx, rbx
    rcx = v19835;

    // 0x1806c2b80: mov rsi, rbx
    rsi = v19835;

    // 0x1806c2bab: xor r12, r8
    r12 = v19891;

    // 0x1806c2bb2: mov rcx, r12
    rcx = v19900;

    // 0x1806c2bb9: mov r10, r12
    r10 = v19900;

    // 0x1806c2c02: mov rdi, qword ptr [rbp - 0x58]
    rdi = v17662;

    // 0x1806c2c06: mov rax, rdi
    rax = v19994;

    // 0x1806c2c09: xor rax, rsi
    rax = v19992;

    // 0x1806c2c10: mov rcx, rax
    rcx = v20005;

    // 0x1806c2c17: mov rdx, rax
    rdx = v20005;

    // 0x1806c2c2e: mov r10, rdi
    r10 = v19994;

    // 0x1806c2c31: xor r10, r8
    r10 = v20041;

    // 0x1806c2c38: mov rcx, r10
    rcx = v20052;

    // 0x1806c2c3f: mov rax, r10
    rax = v20052;

    // 0x1806c2c61: mov r8, rdi
    r8 = v19994;

    // 0x1806c2c64: xor r8, rsi
    r8 = v20103;

    // 0x1806c2c6b: mov rcx, r8
    rcx = v20114;

    // 0x1806c2c72: mov r10, r8
    r10 = v20114;

    // 0x1806c2cab: add rbx, r15
    rbx = v19239;

    // 0x1806c2cb8: sub rdx, rbx
    rdx = v20198;

    // 0x1806c2cd4: mov r10, rdi
    r10 = v19994;

    // 0x1806c2cd7: xor r10, r8
    r10 = v20232;

    // 0x1806c2cde: mov rcx, r10
    rcx = v20243;

    // 0x1806c2ce5: mov r13, r10
    r13 = v20243;

    // 0x1806c2d16: mov rsi, qword ptr [rbp - 0x10]
    rsi = v17901;

    // 0x1806c2d2f: mov r8, r10
    r8 = v20321;

    // 0x1806c2d3c: xor rdi, r10
    rdi = v20330;

    // 0x1806c2d43: mov rcx, rdi
    rcx = v20339;

    // 0x1806c2d4a: mov r14, rdi
    r14 = v20339;

    // 0x1806c2d62: mov rax, r14
    rax = v20379;

    // 0x1806c2d65: sub rax, r15
    rax = v20397;

    // 0x1806c2d68: sub rax, r11
    rax = v20399;

    // 0x1806c2d6b: sub rax, r9
    rax = v20407;

    // 0x1806c2d6e: sub rax, rdx
    rax = v20415;

    // 0x1806c2d7e: add rbx, qword ptr [rbp - 0x68]
    rbx = v18991;

    // 0x1806c2d82: add rbx, rdx
    rbx = v20441;

    // 0x1806c2d92: mov r10, r8
    r10 = v20328;

    // 0x1806c2d9d: add rax, rcx
    rax = v20459;

    // 0x1806c2dbf: xor rcx, qword ptr [rbp - 0x30]
    rcx = v20514;

    // 0x1806c2dc3: mov r9, qword ptr [rbp - 0x50]
    r9 = v19160;

    // 0x1806c2dc7: mov rax, r9
    rax = v20529;

    // 0x1806c2dca: mov rdi, qword ptr [rbp - 0x80]
    rdi = v19004;

    // 0x1806c2de0: add rdx, rdi
    rdx = v20533;

    // 0x1806c2de3: sub rcx, rdi
    rcx = t316;

    // 0x1806c2df4: mov rdi, qword ptr [rbp - 0x20]
    rdi = v19611;

    // 0x1806c2df8: or rdi, qword ptr [rbp - 0x28]
    rdi = v19462;

    // 0x1806c2dfc: add rcx, r8
    rcx = v20553;

    // 0x1806c2e03: add rdx, rcx
    rdx = v20545;

    // 0x1806c2e06: sub r8, rcx
    r8 = v20563;

    // 0x1806c2e09: or r10, r12
    r10 = v20181;

    // 0x1806c2e10: mov rbx, r10
    rbx = v20604;

    // 0x1806c2e17: add r8, rdx
    r8 = v20588;

    // 0x1806c2e1a: mov rax, r9
    rax = v20529;

    // 0x1806c2e1d: mov rcx, r9
    rcx = v20529;

    // 0x1806c2e20: mov r9, qword ptr [rbp - 0x88]
    r9 = v19017;

    // 0x1806c2e39: add rdx, r9
    rdx = v20640;

    // 0x1806c2e3c: mov r10, qword ptr [rbp - 0x70]
    r10 = v19099;

    // 0x1806c2e40: sub r10, r9
    r10 = t317;

    // 0x1806c2e51: add r10, r11
    r10 = v20662;

    // 0x1806c2e58: add rdx, r10
    rdx = v20652;

    // 0x1806c2e5b: sub r11, r10
    r11 = v20672;

    // 0x1806c2e62: add r11, rdx
    r11 = v20688;

    // 0x1806c2e65: mov rcx, rax
    rcx = v20636;

    // 0x1806c2e68: mov r10, rax
    r10 = v20636;

    // 0x1806c2e6b: mov rax, qword ptr [rbp - 0x90]
    rax = v19030;

    // 0x1806c2e84: add rdx, rax
    rdx = v20720;

    // 0x1806c2e87: sub rsi, rax
    rsi = t318;

    // 0x1806c2e98: add rsi, r9
    rsi = v20740;

    // 0x1806c2e9f: add rdx, rsi
    rdx = v20732;

    // 0x1806c2ea2: sub r9, rsi
    r9 = v20750;

    // 0x1806c2ea9: add r9, rdx
    r9 = v20766;

    // 0x1806c2eac: mov rax, qword ptr [rbp - 0xa0]
    rax = v19043;

    // 0x1806c2eb3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v19082;

    // 0x1806c2eba: sub rax, rcx
    rax = v20794;

    // 0x1806c2ebd: or rdi, rbx
    rdi = v20615;

    // 0x1806c2ec0: mov r14, qword ptr [rbp - 0x60]
    r14 = v18854;

    // 0x1806c2ec4: mov r15, r14
    r15 = v20813;

    // 0x1806c2ec7: or r15, r10
    r15 = v20718;

    // 0x1806c2eca: or r15, rdi
    r15 = v20806;

    // 0x1806c2ed1: add r15, rcx
    r15 = v20796;

    // 0x1806c2ede: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v18646;

    // 0x1806c2ef3: mov r12, qword ptr [rbp - 0xb0]
    r12 = v18671;

    // 0x1806c2efa: mov r10, r12
    r10 = v20853;

    // 0x1806c2efd: xor r10, rcx
    r10 = v20851;

    // 0x1806c2f04: mov rcx, r10
    rcx = v20864;

    // 0x1806c2f0b: mov r13, r10
    r13 = v20864;

    // 0x1806c2f1f: add rsi, rax
    rsi = v20893;

    // 0x1806c2f2c: mov rax, r12
    rax = v20853;

    // 0x1806c2f2f: xor rax, rdx
    rax = v20903;

    // 0x1806c2f36: mov rcx, rax
    rcx = v20914;

    // 0x1806c2f3d: mov r12, rax
    r12 = v20914;

    // 0x1806c2f79: mov r10, rbx
    r10 = v20845;

    // 0x1806c2f8b: sub r10, rsi
    r10 = v20987;

    // 0x1806c2f8e: add r10, rcx
    r10 = v20998;

    // 0x1806c2f9e: mov r14, qword ptr [rbp - 0x50]
    r14 = v19160;

    // 0x1806c2fa6: add rdx, rsi
    rdx = v21002;

    // 0x1806c2fa9: mov rax, rbx
    rax = v20845;

    // 0x1806c2fac: add rax, rdx
    rax = v21038;

    // 0x1806c2fb6: add rdx, rax
    rdx = v21048;

    // 0x1806c2fc3: mov r10, qword ptr [rbp - 0x58]
    r10 = v17662;

    // 0x1806c2fd5: add rsi, rcx
    rsi = v21084;

    // 0x1806c2fe2: mov rdi, r10
    rdi = v21078;

    // 0x1806c2fe5: mov rbx, r10
    rbx = v21078;

    // 0x1806c2fe8: xor rdi, rax
    rdi = v21094;

    // 0x1806c2fef: mov rcx, rdi
    rcx = v21107;

    // 0x1806c2ff6: mov r10, rdi
    r10 = v21107;

    // 0x1806c300c: mov rax, rbx
    rax = v21098;

    // 0x1806c300f: add rbx, rsi
    rbx = v21147;

    // 0x1806c3012: mov r12, rax
    r12 = v21151;

    // 0x1806c301f: xor rax, rdi
    rax = v21163;

    // 0x1806c3026: mov rcx, rax
    rcx = v21172;

    // 0x1806c302d: mov r13, rax
    r13 = v21172;

    // 0x1806c3063: add rdi, r12
    rdi = v21241;

    // 0x1806c3066: sub rdi, rsi
    rdi = v21245;

    // 0x1806c307b: add rax, rbx
    rax = v21153;

    // 0x1806c307e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v19587;

    // 0x1806c308c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v17664;

    // 0x1806c3092: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v19056;

    // 0x1806c3099: mov r10, qword ptr [rbp - 0xa8]
    r10 = v19382;

    // 0x1806c30a0: sub rdi, r10
    rdi = v21296;

    // 0x1806c30b1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v20484;

    // 0x1806c30b5: mov r12, qword ptr [rbp - 0x38]
    r12 = v18318;

    // 0x1806c30f2: or rax, qword ptr [rbp - 0x30]
    rax = v21421;

    // 0x1806c30fa: add rax, r10
    rax = v21298;

    // 0x1806c310f: mov r12, qword ptr [rbp - 0x60]
    r12 = v18854;

    // 0x1806c312f: add rcx, r12
    rcx = v21467;

    // 0x1806c3136: sub r12, rcx
    r12 = v21463;

    // 0x1806c3143: add rdx, r12
    rdx = v21489;

    // 0x1806c314b: sub r12, rdx
    r12 = v21481;

    // 0x1806c3158: add rsi, r12
    rsi = v21511;

    // 0x1806c316e: mov r13, r14
    r13 = v21032;

    // 0x1806c3171: mov r14, qword ptr [rbp - 0x68]
    r14 = v18991;

    // 0x1806c3175: add r10, r14
    r10 = v21533;

    // 0x1806c3185: mov r8, qword ptr [rbp - 0x48]
    r8 = v20181;

    // 0x1806c318d: sub r12, rsi
    r12 = v21503;

    // 0x1806c319a: add rdi, r12
    rdi = v21567;

    // 0x1806c31a1: mov r15, qword ptr [rbp - 0xe8]
    r15 = v19069;

    // 0x1806c31ba: add r11, r15
    r11 = v21581;

    // 0x1806c31d9: add r15, rbx
    r15 = v21603;

    // 0x1806c31dc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v20328;

    // 0x1806c31e4: add r15, r11
    r15 = v21593;

    // 0x1806c31e7: mov r11, qword ptr [rbp - 0x38]
    r11 = v18318;

    // 0x1806c31f6: sub r10, r9
    r10 = v21648;

    // 0x1806c3214: add r9, r10
    r9 = v21676;

    // 0x1806c3221: add r10, r9
    r10 = v21688;

    // 0x1806c3228: add r10, r8
    r10 = v21690;

    // 0x1806c3254: add r9, r8
    r9 = v21743;

    // 0x1806c3272: sub r12, rdi
    r12 = v21559;

    // 0x1806c327f: add r8, r12
    r8 = v21793;

    // 0x1806c3286: add rax, qword ptr [rbp - 0xf0]
    rax = v17649;

    // 0x1806c328d: add rax, rcx
    rax = v21807;

    // 0x1806c3290: add rax, rdx
    rax = v21815;

    // 0x1806c3293: add rax, rsi
    rax = v21823;

    // 0x1806c3296: add rax, rdi
    rax = v21831;

    // 0x1806c3299: add rax, r8
    rax = v21839;

    // 0x1806c32ad: mov r12, r11
    r12 = v21635;

    // 0x1806c32b7: pop rbp
    rbp = v16727;

    // 0x1803afa8b: mov rsp, r12
    rsp = v21873;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v20628;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v20708;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v20786;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v20835;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15375;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v21068;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v21275;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v21434;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v21627;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v16127;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803afa9b: ret
    rsp = 0x7fff001ff1c0;

    // 0x1803dc6e7: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x1803dc6ec;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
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
    *(uint8_t*)0x7fff001fee7f = t326;
    *(uint8_t*)0x7fff001fee7e = t327;
    *(uint8_t*)0x7fff001fee7d = t328;
    *(uint8_t*)0x7fff001fee7c = t329;
    *(uint8_t*)0x7fff001fee7b = t330;
    *(uint8_t*)0x7fff001fee7a = t331;
    *(uint8_t*)0x7fff001fee79 = t332;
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
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001feebf = t340;
    *(uint8_t*)0x7fff001feebe = t341;
    *(uint8_t*)0x7fff001feebd = t342;
    *(uint8_t*)0x7fff001feebc = t343;
    *(uint8_t*)0x7fff001feebb = t344;
    *(uint8_t*)0x7fff001feeba = t345;
    *(uint8_t*)0x7fff001feeb9 = t346;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t347;
    *(uint8_t*)0x7fff001feec6 = t348;
    *(uint8_t*)0x7fff001feec5 = t349;
    *(uint8_t*)0x7fff001feec4 = t350;
    *(uint8_t*)0x7fff001feec3 = t351;
    *(uint8_t*)0x7fff001feec2 = t352;
    *(uint8_t*)0x7fff001feec1 = t353;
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
    *(uint8_t*)0x7fff001feee7 = t354;
    *(uint8_t*)0x7fff001feee6 = t355;
    *(uint8_t*)0x7fff001feee5 = t356;
    *(uint8_t*)0x7fff001feee4 = t357;
    *(uint8_t*)0x7fff001feee3 = t358;
    *(uint8_t*)0x7fff001feee2 = t359;
    *(uint8_t*)0x7fff001feee1 = t360;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t361;
    *(uint8_t*)0x7fff001feefe = t362;
    *(uint8_t*)0x7fff001feefd = t363;
    *(uint8_t*)0x7fff001feefc = t364;
    *(uint8_t*)0x7fff001feefb = t365;
    *(uint8_t*)0x7fff001feefa = t366;
    *(uint8_t*)0x7fff001feef9 = t367;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t368;
    *(uint8_t*)0x7fff001fef0e = t369;
    *(uint8_t*)0x7fff001fef0d = t370;
    *(uint8_t*)0x7fff001fef0c = t371;
    *(uint8_t*)0x7fff001fef0b = t372;
    *(uint8_t*)0x7fff001fef0a = t373;
    *(uint8_t*)0x7fff001fef09 = t374;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t375;
    *(uint8_t*)0x7fff001fef36 = t376;
    *(uint8_t*)0x7fff001fef35 = t377;
    *(uint8_t*)0x7fff001fef34 = t378;
    *(uint8_t*)0x7fff001fef33 = t379;
    *(uint8_t*)0x7fff001fef32 = t380;
    *(uint8_t*)0x7fff001fef31 = t381;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t389;
    *(uint8_t*)0x7fff001fef7e = t390;
    *(uint8_t*)0x7fff001fef7d = t391;
    *(uint8_t*)0x7fff001fef7c = t392;
    *(uint8_t*)0x7fff001fef7b = t393;
    *(uint8_t*)0x7fff001fef7a = t394;
    *(uint8_t*)0x7fff001fef79 = t395;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t396;
    *(uint8_t*)0x7fff001fefbe = t397;
    *(uint8_t*)0x7fff001fefbd = t398;
    *(uint8_t*)0x7fff001fefbc = t399;
    *(uint8_t*)0x7fff001fefbb = t400;
    *(uint8_t*)0x7fff001fefba = t401;
    *(uint8_t*)0x7fff001fefb9 = t402;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dc6f6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18150390e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18150391f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814ca360: push rbp
    *(uint8_t*)0x7fff001fee37 = t396;
    *(uint8_t*)0x7fff001fee36 = t397;
    *(uint8_t*)0x7fff001fee35 = t398;
    *(uint8_t*)0x7fff001fee34 = t399;
    *(uint8_t*)0x7fff001fee33 = t400;
    *(uint8_t*)0x7fff001fee32 = t401;
    *(uint8_t*)0x7fff001fee31 = t402;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814ca38b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe168e58291cefca6;

    // 0x1814ca3a7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1814ca3be: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2836;

    // 0x1814ca444: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2817;

    // 0x1814ca4bf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814ca4cf: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3178;

    // 0x1814ca4e0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3200;

    // 0x1814ca4ea: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v3220;

    // 0x1814ca4f8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t403;
    *(uint8_t*)0x7fff001fede6 = t404;
    *(uint8_t*)0x7fff001fede5 = t405;
    *(uint8_t*)0x7fff001fede4 = t406;
    *(uint8_t*)0x7fff001fede3 = t407;
    *(uint8_t*)0x7fff001fede2 = t408;
    *(uint8_t*)0x7fff001fede1 = t409;
    *(uint64_t*)0x7fff001fede0 = v3241;

    // 0x1814ca509: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3262;

    // 0x1814ca513: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3280;

    // 0x1814ca524: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t410;
    *(uint8_t*)0x7fff001fed16 = t411;
    *(uint8_t*)0x7fff001fed15 = t412;
    *(uint8_t*)0x7fff001fed14 = t413;
    *(uint8_t*)0x7fff001fed13 = t414;
    *(uint8_t*)0x7fff001fed12 = t415;
    *(uint8_t*)0x7fff001fed11 = t416;
    *(uint64_t*)0x7fff001fed10 = v3301;

    // 0x1814ca539: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1814ca544: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3337;

    // 0x1814ca54f: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3356;

    // 0x1814ca55a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t417;
    *(uint8_t*)0x7fff001fedbe = t418;
    *(uint8_t*)0x7fff001fedbd = t419;
    *(uint8_t*)0x7fff001fedbc = t420;
    *(uint8_t*)0x7fff001fedbb = t421;
    *(uint8_t*)0x7fff001fedba = t422;
    *(uint8_t*)0x7fff001fedb9 = t423;
    *(uint64_t*)0x7fff001fedb8 = v3369;

    // 0x1814ca565: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t424;
    *(uint8_t*)0x7fff001fedc6 = t425;
    *(uint8_t*)0x7fff001fedc5 = t426;
    *(uint8_t*)0x7fff001fedc4 = t427;
    *(uint8_t*)0x7fff001fedc3 = t428;
    *(uint8_t*)0x7fff001fedc2 = t429;
    *(uint8_t*)0x7fff001fedc1 = t430;
    *(uint64_t*)0x7fff001fedc0 = v3382;

    // 0x1814ca570: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t431;
    *(uint8_t*)0x7fff001fed26 = t432;
    *(uint8_t*)0x7fff001fed25 = t433;
    *(uint8_t*)0x7fff001fed24 = t434;
    *(uint8_t*)0x7fff001fed23 = t435;
    *(uint8_t*)0x7fff001fed22 = t436;
    *(uint8_t*)0x7fff001fed21 = t437;
    *(uint64_t*)0x7fff001fed20 = v3395;

    // 0x1814ca57e: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3408;

    // 0x1814ca58c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t438;
    *(uint8_t*)0x7fff001fedae = t439;
    *(uint8_t*)0x7fff001fedad = t440;
    *(uint8_t*)0x7fff001fedac = t441;
    *(uint8_t*)0x7fff001fedab = t442;
    *(uint8_t*)0x7fff001fedaa = t443;
    *(uint8_t*)0x7fff001feda9 = t444;
    *(uint64_t*)0x7fff001feda8 = v3421;

    // 0x1814ca59a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t445;
    *(uint8_t*)0x7fff001fedb6 = t446;
    *(uint8_t*)0x7fff001fedb5 = t447;
    *(uint8_t*)0x7fff001fedb4 = t448;
    *(uint8_t*)0x7fff001fedb3 = t449;
    *(uint8_t*)0x7fff001fedb2 = t450;
    *(uint8_t*)0x7fff001fedb1 = t451;
    *(uint64_t*)0x7fff001fedb0 = v3434;

    // 0x1814ca5a5: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3447;

    // 0x1814ca5f1: add r8d, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x1814ca5f7: cmp r9, r10
    *(bytes<0>*)<sym> = t453;

    // 0x1814ca5fe: cmp rdx, r10
    *(bytes<0>*)<sym> = t454;

    // 0x1814ca601: adc r11d, r8d
    *(bytes<0>*)<sym> = t455;

    // 0x1814ca63b: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2815;

    // 0x1814ca646: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t456;
    *(uint8_t*)0x7fff001fee1e = t457;
    *(uint8_t*)0x7fff001fee1d = t458;
    *(uint8_t*)0x7fff001fee1c = t459;
    *(uint8_t*)0x7fff001fee1b = t460;
    *(uint8_t*)0x7fff001fee1a = t461;
    *(uint8_t*)0x7fff001fee19 = t462;
    *(uint64_t*)0x7fff001fee18 = v3516;

    // 0x1814ca65a: add edx, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x1814ca664: cmp r8, r9
    *(bytes<0>*)<sym> = t463;

    // 0x1814ca66d: cmp r10, 0x18
    *(bytes<0>*)<sym> = t464;

    // 0x1814ca671: adc ecx, edx
    *(bytes<0>*)<sym> = t465;

    // 0x1814ca692: lea ecx, [rdx + r13]
    *(bytes<0>*)<sym> = t466;

    // 0x1814ca6a3: mov eax, esi
    *(bytes<0>*)<sym> = t467;

    // 0x1814ca6a5: shr eax, 2
    *(bytes<0>*)<sym> = t468;

    // 0x1814ca6ae: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3827;

    // 0x1814ca6c9: mov r8d, esi
    *(bytes<0>*)<sym> = t467;

    // 0x1814ca6cc: shr r8d, 3
    *(bytes<0>*)<sym> = t469;

    // 0x1814ca6d3: cmp r9b, dl
    *(bytes<0>*)<sym> = t470;

    // 0x1814ca6dd: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814ca6e5: mov r9d, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x1814ca6ec: mov r14d, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x1814ca6fc: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3624;

    // 0x1814ca70a: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t473;
    *(uint8_t*)0x7fff001fed1e = t474;
    *(uint8_t*)0x7fff001fed1d = t475;
    *(uint8_t*)0x7fff001fed1c = t476;
    *(uint8_t*)0x7fff001fed1b = t477;
    *(uint8_t*)0x7fff001fed1a = t478;
    *(uint8_t*)0x7fff001fed19 = t479;
    *(uint64_t*)0x7fff001fed18 = v3788;

    // 0x1814ca714: mov ecx, esi
    *(bytes<0>*)<sym> = t467;

    // 0x1814ca71d: cmp r11b, r9b
    *(bytes<0>*)<sym> = t480;

    // 0x1814ca727: test r8b, 7
    *(bytes<0>*)<sym> = t481;

    // 0x1814ca735: cmp r14b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814ca740: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814ca76c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xdddbef1d7c078a0;

    // 0x1814ca772: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4197;

    // 0x1814ca783: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x1814ca893: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814ca8a4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4537;

    // 0x1814ca981: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t482;
    *(uint8_t*)0x7fff001fed56 = t483;
    *(uint8_t*)0x7fff001fed55 = t484;
    *(uint8_t*)0x7fff001fed54 = t485;
    *(uint8_t*)0x7fff001fed53 = t486;
    *(uint8_t*)0x7fff001fed52 = t487;
    *(uint8_t*)0x7fff001fed51 = t488;
    *(uint64_t*)0x7fff001fed50 = v4726;

    // 0x1814ca99a: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4824;

    // 0x1814ca9e9: cmp r9, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x1814ca9f4: and ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x1814ca9f6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t491;
    *(uint8_t*)0x7fff001fed5e = t492;
    *(uint8_t*)0x7fff001fed5d = t493;
    *(uint8_t*)0x7fff001fed5c = t494;
    *(uint8_t*)0x7fff001fed5b = t495;
    *(uint8_t*)0x7fff001fed5a = t496;
    *(uint8_t*)0x7fff001fed59 = t497;
    *(uint64_t*)0x7fff001fed58 = v4938;

    // 0x1814caa3a: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v5021;

    // 0x1814caaf1: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v5236;

    // 0x1814cab4f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd2ecd0195107689c;

    // 0x1814cab84: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v5400;

    // 0x1814cabdb: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v5519;

    // 0x1814cabec: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5541;

    // 0x1814cacc4: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5788;

    // 0x1814cad13: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x92e40d7994147a27;

    // 0x1814cad4a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5951;

    // 0x1814cad58: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v5980;

    // 0x1814cad80: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v6038;

    // 0x1814cae99: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6349;

    // 0x1814caecd: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6400;

    // 0x1814caf5b: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v6591;

    // 0x1814cafcf: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6701;

    // 0x1814cafd6: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6719;

    // 0x1814cb022: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v6579;

    // 0x1814cb030: mov qword ptr [rcx], r10
    *(uint64_t*)0x7fff001fee40 = v6591;

    // 0x1814cb033: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t498;
    *(uint8_t*)0x7fff001fee7e = t499;
    *(uint8_t*)0x7fff001fee7d = t500;
    *(uint8_t*)0x7fff001fee7c = t501;
    *(uint8_t*)0x7fff001fee7b = t502;
    *(uint8_t*)0x7fff001fee7a = t503;
    *(uint8_t*)0x7fff001fee79 = t504;
    *(uint64_t*)0x7fff001fee78 = v6854;

    // 0x1814cb07a: and edi, 0x222816d
    *(bytes<0>*)<sym> = t505;

    // 0x1814cb080: cmp rsi, rdx
    *(bytes<0>*)<sym> = t506;

    // 0x1814cb083: adc r12d, 0
    *(bytes<0>*)<sym> = t507;

    // 0x1814cb08a: cmp rsi, rax
    *(bytes<0>*)<sym> = t508;

    // 0x1814cb08d: sbb r12d, edi
    *(bytes<0>*)<sym> = t509;

    // 0x1814cb090: add r12d, 0x51140b6
    *(bytes<0>*)<sym> = t510;

    // 0x1814cb0a9: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6624;

    // 0x1814cb0cb: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v7071;

    // 0x1814cb0d5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t511;
    *(uint8_t*)0x7fff001fedde = t512;
    *(uint8_t*)0x7fff001feddd = t513;
    *(uint8_t*)0x7fff001feddc = t514;
    *(uint8_t*)0x7fff001feddb = t515;
    *(uint8_t*)0x7fff001fedda = t516;
    *(uint8_t*)0x7fff001fedd9 = t517;
    *(uint64_t*)0x7fff001fedd8 = v7041;

    // 0x1814cb0f0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t518;
    *(uint8_t*)0x7fff001fedbe = t519;
    *(uint8_t*)0x7fff001fedbd = t520;
    *(uint8_t*)0x7fff001fedbc = t521;
    *(uint8_t*)0x7fff001fedbb = t522;
    *(uint8_t*)0x7fff001fedba = t523;
    *(uint8_t*)0x7fff001fedb9 = t524;
    *(uint64_t*)0x7fff001fedb8 = v7131;

    // 0x1814cb109: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t525;
    *(uint8_t*)0x7fff001fedc6 = t526;
    *(uint8_t*)0x7fff001fedc5 = t527;
    *(uint8_t*)0x7fff001fedc4 = t528;
    *(uint8_t*)0x7fff001fedc3 = t529;
    *(uint8_t*)0x7fff001fedc2 = t530;
    *(uint8_t*)0x7fff001fedc1 = t531;
    *(uint64_t*)0x7fff001fedc0 = v7164;

    // 0x1814cb14e: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t532;
    *(uint8_t*)0x7fff001fedb6 = t533;
    *(uint8_t*)0x7fff001fedb5 = t534;
    *(uint8_t*)0x7fff001fedb4 = t535;
    *(uint8_t*)0x7fff001fedb3 = t536;
    *(uint8_t*)0x7fff001fedb2 = t537;
    *(uint8_t*)0x7fff001fedb1 = t538;
    *(uint64_t*)0x7fff001fedb0 = v7263;

    // 0x1814cb16c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t539;
    *(uint8_t*)0x7fff001fedae = t540;
    *(uint8_t*)0x7fff001fedad = t541;
    *(uint8_t*)0x7fff001fedac = t542;
    *(uint8_t*)0x7fff001fedab = t543;
    *(uint8_t*)0x7fff001fedaa = t544;
    *(uint8_t*)0x7fff001feda9 = t545;
    *(uint64_t*)0x7fff001feda8 = v7303;

    // 0x1814cb1b6: shr edi, cl
    *(bytes<0>*)<sym> = t546;

    // 0x1814cb1fc: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t547;
    *(uint8_t*)0x7fff001feebe = t548;
    *(uint8_t*)0x7fff001feebd = t549;
    *(uint8_t*)0x7fff001feebc = t550;
    *(uint8_t*)0x7fff001feebb = t551;
    *(uint8_t*)0x7fff001feeba = t552;
    *(uint8_t*)0x7fff001feeb9 = t553;
    *(uint64_t*)0x7fff001feeb8 = v7487;

    // 0x1814cb250: mov qword ptr [rsi + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t554;
    *(uint8_t*)0x7fff001feec6 = t555;
    *(uint8_t*)0x7fff001feec5 = t556;
    *(uint8_t*)0x7fff001feec4 = t557;
    *(uint8_t*)0x7fff001feec3 = t558;
    *(uint8_t*)0x7fff001feec2 = t559;
    *(uint8_t*)0x7fff001feec1 = t560;
    *(uint64_t*)0x7fff001feec0 = v7612;

    // 0x1814cb2c9: mov qword ptr [r8 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t561;
    *(uint8_t*)0x7fff001fef0e = t562;
    *(uint8_t*)0x7fff001fef0d = t563;
    *(uint8_t*)0x7fff001fef0c = t564;
    *(uint8_t*)0x7fff001fef0b = t565;
    *(uint8_t*)0x7fff001fef0a = t566;
    *(uint8_t*)0x7fff001fef09 = t567;
    *(uint64_t*)0x7fff001fef08 = v7755;

    // 0x1814cb2fb: mov qword ptr [r8 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v7808;

    // 0x1814cb309: mov qword ptr [r8 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t568;
    *(uint8_t*)0x7fff001fef7e = t569;
    *(uint8_t*)0x7fff001fef7d = t570;
    *(uint8_t*)0x7fff001fef7c = t571;
    *(uint8_t*)0x7fff001fef7b = t572;
    *(uint8_t*)0x7fff001fef7a = t573;
    *(uint8_t*)0x7fff001fef79 = t574;
    *(uint64_t*)0x7fff001fef78 = v7827;

    // 0x1814cb31a: mov qword ptr [r8 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t575;
    *(uint8_t*)0x7fff001fefbe = t576;
    *(uint8_t*)0x7fff001fefbd = t577;
    *(uint8_t*)0x7fff001fefbc = t578;
    *(uint8_t*)0x7fff001fefbb = t579;
    *(uint8_t*)0x7fff001fefba = t580;
    *(uint8_t*)0x7fff001fefb9 = t581;
    *(uint64_t*)0x7fff001fefb8 = v7850;

    // 0x1814cb340: mov qword ptr [r8 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7883;

    // 0x1814cb3c1: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8010;

    // 0x1814cb3d3: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8029;

    // 0x1814cb3ef: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8052;

    // 0x1810a1138: push rbp
    *(uint8_t*)0x7fff001fee37 = t582;
    *(uint8_t*)0x7fff001fee36 = t583;
    *(uint8_t*)0x7fff001fee35 = t584;
    *(uint8_t*)0x7fff001fee34 = t585;
    *(uint8_t*)0x7fff001fee33 = t586;
    *(uint8_t*)0x7fff001fee32 = t587;
    *(uint8_t*)0x7fff001fee31 = t588;
    *(uint64_t*)0x7fff001fee30 = v8283;

    // 0x1810a1147: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x1a;
    *(uint8_t*)0x7fff001fed0e = 0xd4;
    *(uint8_t*)0x7fff001fed0d = 0x3f;
    *(uint8_t*)0x7fff001fed0c = 0x97;
    *(uint8_t*)0x7fff001fed0b = 0x8d;
    *(uint8_t*)0x7fff001fed0a = 0x6c;
    *(uint8_t*)0x7fff001fed09 = 0xca;
    *(uint64_t*)0x7fff001fed08 = v8310;

    // 0x1810a1153: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t589;
    *(uint8_t*)0x7fff001fed96 = t590;
    *(uint8_t*)0x7fff001fed95 = t591;
    *(uint8_t*)0x7fff001fed94 = t592;
    *(uint8_t*)0x7fff001fed93 = t593;
    *(uint8_t*)0x7fff001fed92 = t594;
    *(uint8_t*)0x7fff001fed91 = t595;
    *(uint64_t*)0x7fff001fed90 = v8323;

    // 0x1810a116a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x6c;
    *(uint8_t*)0x7fff001fee0e = 0x41;
    *(uint8_t*)0x7fff001fee0d = 0x36;
    *(uint8_t*)0x7fff001fee0c = 0x8d;
    *(uint8_t*)0x7fff001fee0b = 0x6b;
    *(uint8_t*)0x7fff001fee0a = 0x42;
    *(uint8_t*)0x7fff001fee09 = 0xbe;
    *(uint64_t*)0x7fff001fee08 = v8338;

    // 0x1810a1185: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3bef3840d3f8c319;

    // 0x1810a1188: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1810a1199: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3bef3840d3f8c31a;

    // 0x1810a11ad: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v8395;

    // 0x1810a11cf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8336;

    // 0x1810a11dc: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8459;

    // 0x1810a11ed: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xdf;
    *(uint8_t*)0x7fff001fec86 = 0xa4;
    *(uint8_t*)0x7fff001fec85 = 0xc1;
    *(uint8_t*)0x7fff001fec84 = 0x94;
    *(uint8_t*)0x7fff001fec83 = 0xdd;
    *(uint8_t*)0x7fff001fec82 = 0x21;
    *(uint8_t*)0x7fff001fec81 = 0xae;
    *(uint64_t*)0x7fff001fec80 = v8482;

    // 0x1810a11ff: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t596;
    *(uint8_t*)0x7fff001fec8e = t597;
    *(uint8_t*)0x7fff001fec8d = t598;
    *(uint8_t*)0x7fff001fec8c = t599;
    *(uint8_t*)0x7fff001fec8b = t600;
    *(uint8_t*)0x7fff001fec8a = t601;
    *(uint8_t*)0x7fff001fec89 = t602;
    *(uint64_t*)0x7fff001fec88 = v8503;

    // 0x1810a120b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t603;
    *(uint8_t*)0x7fff001fed66 = t604;
    *(uint8_t*)0x7fff001fed65 = t605;
    *(uint8_t*)0x7fff001fed64 = t606;
    *(uint8_t*)0x7fff001fed63 = t607;
    *(uint8_t*)0x7fff001fed62 = t608;
    *(uint8_t*)0x7fff001fed61 = t609;
    *(uint64_t*)0x7fff001fed60 = v8522;

    // 0x1810a1217: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v8535;

    // 0x1810a1223: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t610;
    *(uint8_t*)0x7fff001fed36 = t611;
    *(uint8_t*)0x7fff001fed35 = t612;
    *(uint8_t*)0x7fff001fed34 = t613;
    *(uint8_t*)0x7fff001fed33 = t614;
    *(uint8_t*)0x7fff001fed32 = t615;
    *(uint8_t*)0x7fff001fed31 = t616;
    *(uint64_t*)0x7fff001fed30 = v8548;

    // 0x1810a1232: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t617;
    *(uint8_t*)0x7fff001fed5e = t618;
    *(uint8_t*)0x7fff001fed5d = t619;
    *(uint8_t*)0x7fff001fed5c = t620;
    *(uint8_t*)0x7fff001fed5b = t621;
    *(uint8_t*)0x7fff001fed5a = t622;
    *(uint8_t*)0x7fff001fed59 = t623;
    *(uint64_t*)0x7fff001fed58 = v8561;

    // 0x1810a1241: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t624;
    *(uint8_t*)0x7fff001fec7e = t625;
    *(uint8_t*)0x7fff001fec7d = t626;
    *(uint8_t*)0x7fff001fec7c = t627;
    *(uint8_t*)0x7fff001fec7b = t628;
    *(uint8_t*)0x7fff001fec7a = t629;
    *(uint8_t*)0x7fff001fec79 = t630;
    *(uint64_t*)0x7fff001fec78 = v8574;

    // 0x1810a1250: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t631;
    *(uint8_t*)0x7fff001fed2e = t632;
    *(uint8_t*)0x7fff001fed2d = t633;
    *(uint8_t*)0x7fff001fed2c = t634;
    *(uint8_t*)0x7fff001fed2b = t635;
    *(uint8_t*)0x7fff001fed2a = t636;
    *(uint8_t*)0x7fff001fed29 = t637;
    *(uint64_t*)0x7fff001fed28 = v8587;

    // 0x1810a125f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v8600;

    // 0x1810a126e: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t638;
    *(uint8_t*)0x7fff001fec96 = t639;
    *(uint8_t*)0x7fff001fec95 = t640;
    *(uint8_t*)0x7fff001fec94 = t641;
    *(uint8_t*)0x7fff001fec93 = t642;
    *(uint8_t*)0x7fff001fec92 = t643;
    *(uint8_t*)0x7fff001fec91 = t644;
    *(uint64_t*)0x7fff001fec90 = v8613;

    // 0x1810a127d: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t645;
    *(uint8_t*)0x7fff001fec76 = t646;
    *(uint8_t*)0x7fff001fec75 = t647;
    *(uint8_t*)0x7fff001fec74 = t648;
    *(uint8_t*)0x7fff001fec73 = t649;
    *(uint8_t*)0x7fff001fec72 = t650;
    *(uint8_t*)0x7fff001fec71 = t651;
    *(uint64_t*)0x7fff001fec70 = v8626;

    // 0x1810a128c: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v8639;

    // 0x1810a129b: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8652;

    // 0x1810a12aa: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8665;

    // 0x1810a12b9: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t652;
    *(uint8_t*)0x7fff001fec4e = t653;
    *(uint8_t*)0x7fff001fec4d = t654;
    *(uint8_t*)0x7fff001fec4c = t655;
    *(uint8_t*)0x7fff001fec4b = t656;
    *(uint8_t*)0x7fff001fec4a = t657;
    *(uint8_t*)0x7fff001fec49 = t658;
    *(uint64_t*)0x7fff001fec48 = v8678;

    // 0x1810a12c8: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v8691;

    // 0x1810a12d7: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v8704;

    // 0x1810a12e6: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0xd4;
    *(uint8_t*)0x7fff001fec5e = 0xd0;
    *(uint8_t*)0x7fff001fec5d = 0xf2;
    *(uint8_t*)0x7fff001fec5c = 0xe2;
    *(uint8_t*)0x7fff001fec5b = 0xfe;
    *(uint8_t*)0x7fff001fec5a = 0x45;
    *(uint8_t*)0x7fff001fec59 = 0x10;
    *(uint64_t*)0x7fff001fec58 = v8717;

    // 0x1810a12f5: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0xf8;
    *(uint8_t*)0x7fff001fec56 = 0xf1;
    *(uint8_t*)0x7fff001fec55 = 0xac;
    *(uint8_t*)0x7fff001fec54 = 0x6f;
    *(uint8_t*)0x7fff001fec53 = 0xdb;
    *(uint8_t*)0x7fff001fec52 = 0x1c;
    *(uint8_t*)0x7fff001fec51 = 0xe;
    *(uint64_t*)0x7fff001fec50 = v8730;

    // 0x1810a133b: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1362: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1369: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a13ad: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8958;

    // 0x1810a13df: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x53;
    *(uint8_t*)0x7fff001fedae = 0xe4;
    *(uint8_t*)0x7fff001fedad = 0x16;
    *(uint8_t*)0x7fff001fedac = 0x3c;
    *(uint8_t*)0x7fff001fedab = 0x76;
    *(uint8_t*)0x7fff001fedaa = 0xfc;
    *(uint8_t*)0x7fff001feda9 = 0x80;
    *(uint64_t*)0x7fff001feda8 = v9002;

    // 0x1810a13ed: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8952;

    // 0x1810a1411: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a142f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1434: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1471: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcb43ece8427b8433;

    // 0x1810a1477: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v9238;

    // 0x1810a148a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcb43ece8427b8434;

    // 0x1810a1493: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9268;

    // 0x1810a14a4: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x12;
    *(uint8_t*)0x7fff001fecbe = 0x6a;
    *(uint8_t*)0x7fff001fecbd = 0xb;
    *(uint8_t*)0x7fff001fecbc = 0x80;
    *(uint8_t*)0x7fff001fecbb = 0xbb;
    *(uint8_t*)0x7fff001fecba = 0x35;
    *(uint8_t*)0x7fff001fecb9 = 0xf9;
    *(uint64_t*)0x7fff001fecb8 = v9285;

    // 0x1810a14bb: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x32;
    *(uint8_t*)0x7fff001fecb6 = 0xc5;
    *(uint8_t*)0x7fff001fecb5 = 0x49;
    *(uint8_t*)0x7fff001fecb4 = 0xeb;
    *(uint8_t*)0x7fff001fecb3 = 0xde;
    *(uint8_t*)0x7fff001fecb2 = 0x14;
    *(uint8_t*)0x7fff001fecb1 = 0x4b;
    *(uint64_t*)0x7fff001fecb0 = v9313;

    // 0x1810a14c8: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v7869;

    // 0x1810a14e9: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xb346778975680770;

    // 0x1810a14f0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9392;

    // 0x1810a14fa: imul ecx, dword ptr [rbp - 0x100], 0x392c5e6d
    *(bytes<0>*)<sym> = t659;

    // 0x1810a1527: and r9d, ebx
    *(bytes<0>*)<sym> = t660;

    // 0x1810a152a: and edx, ebx
    *(bytes<0>*)<sym> = t660;

    // 0x1810a152c: and r13d, ebx
    *(bytes<0>*)<sym> = t660;

    // 0x1810a1538: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t661;
    *(uint8_t*)0x7fff001fecc6 = t662;
    *(uint8_t*)0x7fff001fecc5 = t663;
    *(uint8_t*)0x7fff001fecc4 = t664;
    *(uint8_t*)0x7fff001fecc3 = t665;
    *(uint8_t*)0x7fff001fecc2 = t666;
    *(uint8_t*)0x7fff001fecc1 = t667;
    *(uint64_t*)0x7fff001fecc0 = v9422;

    // 0x1810a153f: shr eax, 0xb
    *(bytes<0>*)<sym> = t668;

    // 0x1810a1546: and eax, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x1810a1551: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a155c: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1568: and edx, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x1810a1570: and ebx, esi
    *(bytes<0>*)<sym> = t670;

    // 0x1810a1572: shl esi, 0xb
    *(bytes<0>*)<sym> = t671;

    // 0x1810a1575: or esi, r13d
    *(bytes<0>*)<sym> = t672;

    // 0x1810a157f: shr r13d, 0x16
    *(bytes<0>*)<sym> = t673;

    // 0x1810a1589: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1594: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a15a4: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a15b2: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a15cd: shl r13d, 0x16
    *(bytes<0>*)<sym> = t674;

    // 0x1810a15d1: and esi, 0x3fffff
    *(bytes<0>*)<sym> = t675;

    // 0x1810a15d7: or esi, r13d
    *(bytes<0>*)<sym> = t676;

    // 0x1810a15e6: sub eax, esi
    *(bytes<0>*)<sym> = t677;

    // 0x1810a15e8: add eax, 0xea04e530
    *(bytes<0>*)<sym> = t678;

    // 0x1810a15f6: mov dword ptr [r11 + r12], eax
    *(uint8_t*)0x7fff001fec23 = t679;
    *(uint8_t*)0x7fff001fec22 = t680;
    *(uint8_t*)0x7fff001fec21 = t681;
    *(uint32_t*)0x7fff001fec20 = v9820;

    // 0x1810a162e: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v9918;

    // 0x1810a164c: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x1b;
    *(uint8_t*)0x7fff001fecae = 0xed;
    *(uint8_t*)0x7fff001fecad = 0x48;
    *(uint8_t*)0x7fff001fecac = 0x3f;
    *(uint8_t*)0x7fff001fecab = 0xd6;
    *(uint8_t*)0x7fff001fecaa = 0xfa;
    *(uint8_t*)0x7fff001feca9 = 0xa3;
    *(uint64_t*)0x7fff001feca8 = v9957;

    // 0x1810a1662: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9984;

    // 0x1810a166d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10003;

    // 0x1810a168c: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x1810a16c5: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001ff0b0 = 0x0;

    // 0x1810a1781: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10172;

    // 0x1810a17a7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x7c;
    *(uint8_t*)0x7fff001fedb6 = 0x10;
    *(uint8_t*)0x7fff001fedb5 = 0x88;
    *(uint8_t*)0x7fff001fedb4 = 0x29;
    *(uint8_t*)0x7fff001fedb3 = 0xb4;
    *(uint8_t*)0x7fff001fedb2 = 0xaf;
    *(uint8_t*)0x7fff001fedb1 = 0x80;
    *(uint64_t*)0x7fff001fedb0 = v10257;

    // 0x1810a17fc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfb9dae21147ec45d;

    // 0x1810a1871: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v10465;

    // 0x1810a187f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v10586;

    // 0x1810a1897: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v10619;

    // 0x1810a189e: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v10580;

    // 0x1810a18af: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10669;

    // 0x1810a18be: mov qword ptr [r11 + rdx], rax
    *(uint64_t*)0x7fff001ff0c0 = v10561;

    // 0x1810a1912: mov word ptr [r14 + rdx], r11w
    *(uint16_t*)0x7fff001ff0c8 = 0x0;

    // 0x1810a193e: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v10805;

    // 0x1810a1945: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v10584;

    // 0x1810a1963: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v10856;

    // 0x1810a1974: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v10887;

    // 0x1810a1989: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v10918;

    // 0x1810a1994: mov qword ptr [r14 + r11], rax
    *(uint64_t*)0x7fff001ff158 = v10561;

    // 0x1810a1a12: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11062;

    // 0x1810a1a51: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11126;

    // 0x1810a1a90: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11190;

    // 0x1810a1acf: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11254;

    // 0x1810a1b0e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11318;

    // 0x1810a1b49: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t682;
    *(uint8_t*)0x7fff001fed6e = t683;
    *(uint8_t*)0x7fff001fed6d = t684;
    *(uint8_t*)0x7fff001fed6c = t685;
    *(uint8_t*)0x7fff001fed6b = t686;
    *(uint8_t*)0x7fff001fed6a = t687;
    *(uint8_t*)0x7fff001fed69 = t688;
    *(uint64_t*)0x7fff001fed68 = v11358;

    // 0x1810a1b78: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11429;

    // 0x1810a1c1c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11578;

    // 0x1810a1c2c: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xc;

    // 0x1810a1c44: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1ced: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11866;

    // 0x1810a1cfc: cmp eax, edx
    *(bytes<0>*)<sym> = 0xc;

    // 0x1810a1d11: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1d4a: mov edi, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x1810a1d50: mov r8d, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x1810a1d5b: lea esi, [rcx + 4]
    *(bytes<0>*)<sym> = t690;

    // 0x1810a1d5e: test sil, 4
    *(bytes<0>*)<sym> = t691;

    // 0x1810a1d68: lea r11d, [rdi + 1]
    *(bytes<0>*)<sym> = t692;

    // 0x1810a1d72: mov r8d, r11d
    *(bytes<0>*)<sym> = t693;

    // 0x1810a1d88: mov r11d, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x1810a1d95: test dil, 7
    *(bytes<0>*)<sym> = t694;

    // 0x1810a1da0: test r14b, r14b
    *(bytes<0>*)<sym> = t695;

    // 0x1810a1da9: cmp r8b, r14b
    *(bytes<0>*)<sym> = t696;

    // 0x1810a1e1d: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fec20 = v12307;

    // 0x1810a1e3e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12367;

    // 0x1810a1eb3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12497;

    // 0x1810a1eba: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v12516;

    // 0x1810a1ef6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12611;

    // 0x1810a1efd: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v12630;

    // 0x1810a1f22: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12671;

    // 0x1810a1f93: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x9;
    *(uint8_t*)0x7fff001fed7e = 0xb8;
    *(uint8_t*)0x7fff001fed7d = 0x8b;
    *(uint8_t*)0x7fff001fed7c = 0x47;
    *(uint8_t*)0x7fff001fed7b = 0xa9;
    *(uint8_t*)0x7fff001fed7a = 0xf7;
    *(uint8_t*)0x7fff001fed79 = 0x1f;
    *(uint64_t*)0x7fff001fed78 = v12801;

    // 0x1810a202d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12974;

    // 0x1810a203a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12991;

    // 0x1810a2049: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v13012;

    // 0x1810a209e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6d63b5e35fe16a7a;

    // 0x1810a20b1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13136;

    // 0x1810a2121: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x14;

    // 0x1810a212a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13281;

    // 0x1810a21cc: mov qword ptr [r14 + rcx], rax
    *(uint64_t*)0x7fff001fec20 = v13457;

    // 0x1810a21d8: mov qword ptr [rax + rcx], r15
    *(uint64_t*)0x7fff001fec20 = v13010;

    // 0x1810a21f3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbd95747fd5d1ebe3;

    // 0x1810a2219: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13534;

    // 0x1810a224c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x98;
    *(uint8_t*)0x7fff001fed86 = 0xd9;
    *(uint8_t*)0x7fff001fed85 = 0x53;
    *(uint8_t*)0x7fff001fed84 = 0xab;
    *(uint8_t*)0x7fff001fed83 = 0x67;
    *(uint8_t*)0x7fff001fed82 = 0x51;
    *(uint8_t*)0x7fff001fed81 = 0x7f;
    *(uint64_t*)0x7fff001fed80 = v13605;

    // 0x1810a22e3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13786;

    // 0x1810a22fd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x19ef53498f6de01;

    // 0x1810a2305: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1810a234a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1baef95c6fe998e1;

    // 0x1810a2351: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x1810a2367: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0xe7;
    *(uint8_t*)0x7fff001fecfa = 0x2c;
    *(uint8_t*)0x7fff001fecf9 = 0x6f;
    *(uint64_t*)0x7fff001fecf8 = v13522;

    // 0x1810a239a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf45c31df6046bcbd;

    // 0x1810a23a6: mov dword ptr [rbp - 0xe8], edi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1810a23da: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14074;

    // 0x1810a23e8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xae;
    *(uint8_t*)0x7fff001fedee = 0xd4;
    *(uint8_t*)0x7fff001feded = 0x4d;
    *(uint8_t*)0x7fff001fedec = 0xbd;
    *(uint8_t*)0x7fff001fedeb = 0xf;
    *(uint8_t*)0x7fff001fedea = 0x7b;
    *(uint8_t*)0x7fff001fede9 = 0xb6;
    *(uint64_t*)0x7fff001fede8 = v14105;

    // 0x1810a23f2: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13803;

    // 0x1810a2497: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14311;

    // 0x1810a24af: cmp rbx, rcx
    *(bytes<0>*)<sym> = t697;

    // 0x1810a24f2: cmp r12, rcx
    *(bytes<0>*)<sym> = t698;

    // 0x1810a24f9: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t699;
    *(uint8_t*)0x7fff001fee2d = t699;

    // 0x1810a2536: cmp r12, rcx
    *(bytes<0>*)<sym> = t700;

    // 0x1810a253d: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = t701;
    *(uint8_t*)0x7fff001fee2e = t701;

    // 0x1810a2572: mov qword ptr [rbx + rcx], r10
    *(uint8_t*)0x7fff001fec27 = 0x14;
    *(uint8_t*)0x7fff001fec26 = 0x1c;
    *(uint8_t*)0x7fff001fec25 = 0x81;
    *(uint8_t*)0x7fff001fec24 = 0xba;
    *(uint8_t*)0x7fff001fec23 = 0xe7;
    *(uint8_t*)0x7fff001fec22 = 0x2c;
    *(uint8_t*)0x7fff001fec21 = 0x6f;
    *(uint64_t*)0x7fff001fec20 = v14549;

    // 0x1810a25a4: movzx eax, r8b
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x1810a25b2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14640;

    // 0x1810a25bc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xee;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x4;
    *(uint8_t*)0x7fff001fee14 = 0x7d;
    *(uint8_t*)0x7fff001fee13 = 0x24;
    *(uint8_t*)0x7fff001fee12 = 0x9;
    *(uint8_t*)0x7fff001fee11 = 0xa4;
    *(uint64_t*)0x7fff001fee10 = v14664;

    // 0x1810a25ec: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14728;

    // 0x1810a260d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v14780;

    // 0x1810a2628: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = 0xee;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x4;
    *(uint8_t*)0x7fff001fee44 = 0x7d;
    *(uint8_t*)0x7fff001fee43 = 0x24;
    *(uint8_t*)0x7fff001fee42 = 0x9;
    *(uint8_t*)0x7fff001fee41 = 0xa4;
    *(uint64_t*)0x7fff001fee40 = v14672;

    // 0x1810a262b: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v14806;

    // 0x1810a2650: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14866;

    // 0x1810a2673: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14904;

    // 0x1810a268d: mov qword ptr [r8 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t704;
    *(uint8_t*)0x7fff001fee7e = t705;
    *(uint8_t*)0x7fff001fee7d = t706;
    *(uint8_t*)0x7fff001fee7c = t707;
    *(uint8_t*)0x7fff001fee7b = t708;
    *(uint8_t*)0x7fff001fee7a = t709;
    *(uint8_t*)0x7fff001fee79 = t710;
    *(uint64_t*)0x7fff001fee78 = v14953;

    // 0x1810a26a4: imul edx, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = t711;

    // 0x1810a26b5: add edx, r9d
    *(bytes<0>*)<sym> = t712;

    // 0x1810a26b8: add edx, 0xe84c717c
    *(bytes<0>*)<sym> = t713;

    // 0x1810a26f4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15051;

    // 0x1810a2757: mov qword ptr [r8 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t714;
    *(uint8_t*)0x7fff001feebe = t715;
    *(uint8_t*)0x7fff001feebd = t716;
    *(uint8_t*)0x7fff001feebc = t717;
    *(uint8_t*)0x7fff001feebb = t718;
    *(uint8_t*)0x7fff001feeba = t719;
    *(uint8_t*)0x7fff001feeb9 = t720;
    *(uint64_t*)0x7fff001feeb8 = v15209;

    // 0x1810a279c: mov qword ptr [r8 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t721;
    *(uint8_t*)0x7fff001feec6 = t722;
    *(uint8_t*)0x7fff001feec5 = t723;
    *(uint8_t*)0x7fff001feec4 = t724;
    *(uint8_t*)0x7fff001feec3 = t725;
    *(uint8_t*)0x7fff001feec2 = t726;
    *(uint8_t*)0x7fff001feec1 = t727;
    *(uint64_t*)0x7fff001feec0 = v15286;

    // 0x1810a27aa: mov qword ptr [r8 + 0xb8], rax
    *(uint64_t*)0x7fff001feef8 = v15305;

    // 0x1810a27ef: mov qword ptr [r8 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t728;
    *(uint8_t*)0x7fff001fef0e = t729;
    *(uint8_t*)0x7fff001fef0d = t730;
    *(uint8_t*)0x7fff001fef0c = t731;
    *(uint8_t*)0x7fff001fef0b = t732;
    *(uint8_t*)0x7fff001fef0a = t733;
    *(uint8_t*)0x7fff001fef09 = t734;
    *(uint64_t*)0x7fff001fef08 = v15375;

    // 0x1810a2825: mov qword ptr [r8 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v15452;

    // 0x1810a2844: mov qword ptr [r8 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v15487;

    // 0x1810a285f: mov qword ptr [r8 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v15522;

    // 0x1810a2877: mov qword ptr [r8 + 0x138], rax
    *(uint64_t*)0x7fff001fef78 = v15555;

    // 0x1810a28b7: mov edx, ecx
    *(bytes<0>*)<sym> = t735;

    // 0x1810a28bf: movzx edx, dl
    *(bytes<0>*)<sym> = t736;
    *(bytes<0>*)<sym> = t737;

    // 0x1810a2911: mov qword ptr [r8 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v15751;

    // 0x1810a2918: mov qword ptr [r8 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v15759;

    // 0x1810a29dc: mov qword ptr [r8 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v16016;

    // 0x1810a2a75: mov qword ptr [r8 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t738;
    *(uint8_t*)0x7fff001fefbe = t739;
    *(uint8_t*)0x7fff001fefbd = t740;
    *(uint8_t*)0x7fff001fefbc = t741;
    *(uint8_t*)0x7fff001fefbb = t742;
    *(uint8_t*)0x7fff001fefba = t743;
    *(uint8_t*)0x7fff001fefb9 = t744;
    *(uint64_t*)0x7fff001fefb8 = v16127;

    // 0x1810a2a7c: mov qword ptr [r8 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v16194;

    // 0x1810a2a83: mov qword ptr [r8 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v16202;

    // 0x1810a2ae0: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v16331;

    // 0x1810a2b2d: mov qword ptr [r8 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v16407;

    // 0x1810a2ba8: mov qword ptr [r8 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3d;
    *(uint8_t*)0x7fff001fefe9 = 0x11;
    *(uint64_t*)0x7fff001fefe8 = v16542;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v16731;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t745;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff177 = v16211;
    *(uint8_t*)0x7fff001ff176 = v16212;
    *(uint8_t*)0x7fff001ff175 = v16213;
    *(uint8_t*)0x7fff001ff174 = v16214;
    *(uint8_t*)0x7fff001ff173 = v16215;
    *(uint8_t*)0x7fff001ff172 = v16216;
    *(uint8_t*)0x7fff001ff171 = v16217;
    *(uint8_t*)0x7fff001ff170 = v16218;
    *(uint8_t*)0x7fff001ff16f = v16025;
    *(uint8_t*)0x7fff001ff16e = v16026;
    *(uint8_t*)0x7fff001ff16d = v16027;
    *(uint8_t*)0x7fff001ff16c = v16028;
    *(uint8_t*)0x7fff001ff16b = v16029;
    *(uint8_t*)0x7fff001ff16a = v16030;
    *(uint8_t*)0x7fff001ff169 = v16031;
    *(uint128_t*)0x7fff001ff168 = v16817;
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
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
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
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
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
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t746;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0c7 = v15384;
    *(uint8_t*)0x7fff001ff0c6 = v15385;
    *(uint8_t*)0x7fff001ff0c5 = v15386;
    *(uint8_t*)0x7fff001ff0c4 = v15387;
    *(uint8_t*)0x7fff001ff0c3 = v15388;
    *(uint8_t*)0x7fff001ff0c2 = v15389;
    *(uint8_t*)0x7fff001ff0c1 = v15390;
    *(uint8_t*)0x7fff001ff0bf = v2401;
    *(uint8_t*)0x7fff001ff0be = v2402;
    *(uint8_t*)0x7fff001ff0bd = v2403;
    *(uint8_t*)0x7fff001ff0bc = v2404;
    *(uint8_t*)0x7fff001ff0bb = v2405;
    *(uint8_t*)0x7fff001ff0ba = v2406;
    *(uint8_t*)0x7fff001ff0b9 = v2407;
    *(uint128_t*)0x7fff001ff0b8 = v17148;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t747;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2365;
    *(uint8_t*)0x7fff001ff0a6 = v2366;
    *(uint8_t*)0x7fff001ff0a5 = v2367;
    *(uint8_t*)0x7fff001ff0a4 = v2368;
    *(uint8_t*)0x7fff001ff0a3 = v2369;
    *(uint8_t*)0x7fff001ff0a2 = v2370;
    *(uint8_t*)0x7fff001ff0a1 = v2371;
    *(uint8_t*)0x7fff001ff0a0 = v2372;
    *(uint8_t*)0x7fff001ff09f = v2346;
    *(uint8_t*)0x7fff001ff09e = v2347;
    *(uint8_t*)0x7fff001ff09d = v2348;
    *(uint8_t*)0x7fff001ff09c = v2349;
    *(uint8_t*)0x7fff001ff09b = v2350;
    *(uint8_t*)0x7fff001ff09a = v2351;
    *(uint8_t*)0x7fff001ff099 = v2352;
    *(uint128_t*)0x7fff001ff098 = v17209;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t748;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2316;
    *(uint8_t*)0x7fff001ff086 = v2317;
    *(uint8_t*)0x7fff001ff085 = v2318;
    *(uint8_t*)0x7fff001ff084 = v2319;
    *(uint8_t*)0x7fff001ff083 = v2320;
    *(uint8_t*)0x7fff001ff082 = v2321;
    *(uint8_t*)0x7fff001ff081 = v2322;
    *(uint8_t*)0x7fff001ff080 = v2323;
    *(uint8_t*)0x7fff001ff07f = v15295;
    *(uint8_t*)0x7fff001ff07e = v15296;
    *(uint8_t*)0x7fff001ff07d = v15297;
    *(uint8_t*)0x7fff001ff07c = v15298;
    *(uint8_t*)0x7fff001ff07b = v15299;
    *(uint8_t*)0x7fff001ff07a = v15300;
    *(uint8_t*)0x7fff001ff079 = v15301;
    *(uint128_t*)0x7fff001ff078 = v17270;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t749;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v15218;
    *(uint8_t*)0x7fff001ff076 = v15219;
    *(uint8_t*)0x7fff001ff075 = v15220;
    *(uint8_t*)0x7fff001ff074 = v15221;
    *(uint8_t*)0x7fff001ff073 = v15222;
    *(uint8_t*)0x7fff001ff072 = v15223;
    *(uint8_t*)0x7fff001ff071 = v15224;
    *(uint8_t*)0x7fff001ff06f = v2275;
    *(uint8_t*)0x7fff001ff06e = v2276;
    *(uint8_t*)0x7fff001ff06d = v2277;
    *(uint8_t*)0x7fff001ff06c = v2278;
    *(uint8_t*)0x7fff001ff06b = v2279;
    *(uint8_t*)0x7fff001ff06a = v2280;
    *(uint8_t*)0x7fff001ff069 = v2281;
    *(uint128_t*)0x7fff001ff068 = v17301;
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
    *(uint8_t*)0x7fff001ff04c = 0x1;
    *(uint8_t*)0x7fff001ff04b = 0x7f;
    *(uint8_t*)0x7fff001ff04a = 0xff;
    *(uint8_t*)0x7fff001ff049 = 0xb6;
    *(uint128_t*)0x7fff001ff048 = 0x17fffb669;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t750;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v14962;
    *(uint8_t*)0x7fff001ff036 = v14963;
    *(uint8_t*)0x7fff001ff035 = v14964;
    *(uint8_t*)0x7fff001ff034 = v14965;
    *(uint8_t*)0x7fff001ff033 = v14966;
    *(uint8_t*)0x7fff001ff032 = v14967;
    *(uint8_t*)0x7fff001ff031 = v14968;
    *(uint8_t*)0x7fff001ff02f = v2146;
    *(uint8_t*)0x7fff001ff02e = v2147;
    *(uint8_t*)0x7fff001ff02d = v2148;
    *(uint8_t*)0x7fff001ff02c = v2149;
    *(uint8_t*)0x7fff001ff02b = v2150;
    *(uint8_t*)0x7fff001ff02a = v2151;
    *(uint8_t*)0x7fff001ff029 = v2152;
    *(uint128_t*)0x7fff001ff028 = v17422;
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
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x2;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0xee00047d2409a4dd;

    // 0x180e084b5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feff8 = v17567;

    // 0x180e084c6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff198 = v17588;

    // 0x1806c240d: push rbp
    *(uint8_t*)0x7fff001fefe7 = t751;
    *(uint8_t*)0x7fff001fefe6 = t752;
    *(uint8_t*)0x7fff001fefe5 = t753;
    *(uint8_t*)0x7fff001fefe4 = t754;
    *(uint8_t*)0x7fff001fefe3 = t755;
    *(uint8_t*)0x7fff001fefe2 = t756;
    *(uint8_t*)0x7fff001fefe1 = t757;
    *(uint64_t*)0x7fff001fefe0 = v16727;

    // 0x1806c241d: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x7f;
    *(uint8_t*)0x7fff001feef2 = 0xff;
    *(uint8_t*)0x7fff001feef1 = 0xb6;
    *(uint64_t*)0x7fff001feef0 = v17649;

    // 0x1806c244d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6e9b7bb37435eecc;

    // 0x1806c2454: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fefc8 = 0x0;

    // 0x1806c2463: cmp r14, rax
    *(bytes<0>*)<sym> = 0xab8946190ac48702;

    // 0x1806c2469: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fefc0 = 0x0;

    // 0x1806c2476: cmp r14, rax
    *(bytes<0>*)<sym> = 0xab8946190ac48701;

    // 0x1806c247c: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fefdf = 0x1;

    // 0x1806c24ac: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fefb8 = v17794;

    // 0x1806c2501: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fefd0 = v17901;

    // 0x1806c25b6: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v17662;

    // 0x1806c262e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x17ca0608bbf43730;

    // 0x1806c2648: cmp r14, rax
    *(bytes<0>*)<sym> = 0xea61a61696739414;

    // 0x1806c264e: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fefa7 = 0x38;
    *(uint8_t*)0x7fff001fefa6 = 0x61;
    *(uint8_t*)0x7fff001fefa5 = 0x97;
    *(uint8_t*)0x7fff001fefa4 = 0x8f;
    *(uint8_t*)0x7fff001fefa3 = 0xc1;
    *(uint8_t*)0x7fff001fefa2 = 0xe7;
    *(uint8_t*)0x7fff001fefa1 = 0xa8;
    *(uint64_t*)0x7fff001fefa0 = v17664;

    // 0x1806c2762: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x7f;
    *(uint8_t*)0x7fff001fefac = 0xff;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x1f;
    *(uint8_t*)0x7fff001fefa9 = 0xef;
    *(uint64_t*)0x7fff001fefa8 = v18318;

    // 0x1806c276d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fefb0 = v18629;

    // 0x1806c277c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v18646;

    // 0x1806c282f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v18854;

    // 0x1806c285f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18671;

    // 0x1806c2895: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaf03433cbf8eae65;

    // 0x1806c289f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fef7f = 0x87;
    *(uint8_t*)0x7fff001fef7e = 0xec;
    *(uint8_t*)0x7fff001fef7d = 0xce;
    *(uint8_t*)0x7fff001fef7c = 0x5a;
    *(uint8_t*)0x7fff001fef7b = 0x81;
    *(uint8_t*)0x7fff001fef7a = 0x7e;
    *(uint8_t*)0x7fff001fef79 = 0x54;
    *(uint64_t*)0x7fff001fef78 = v18991;

    // 0x1806c28a7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fef67 = t758;
    *(uint8_t*)0x7fff001fef66 = t759;
    *(uint8_t*)0x7fff001fef65 = t760;
    *(uint8_t*)0x7fff001fef64 = t761;
    *(uint8_t*)0x7fff001fef63 = t762;
    *(uint8_t*)0x7fff001fef62 = t763;
    *(uint8_t*)0x7fff001fef61 = t764;
    *(uint64_t*)0x7fff001fef60 = v19004;

    // 0x1806c28af: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fef5f = t765;
    *(uint8_t*)0x7fff001fef5e = t766;
    *(uint8_t*)0x7fff001fef5d = t767;
    *(uint8_t*)0x7fff001fef5c = t768;
    *(uint8_t*)0x7fff001fef5b = t769;
    *(uint8_t*)0x7fff001fef5a = t770;
    *(uint8_t*)0x7fff001fef59 = t771;
    *(uint64_t*)0x7fff001fef58 = v19017;

    // 0x1806c28bd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fef57 = t772;
    *(uint8_t*)0x7fff001fef56 = t773;
    *(uint8_t*)0x7fff001fef55 = t774;
    *(uint8_t*)0x7fff001fef54 = t775;
    *(uint8_t*)0x7fff001fef53 = t776;
    *(uint8_t*)0x7fff001fef52 = t777;
    *(uint8_t*)0x7fff001fef51 = t778;
    *(uint64_t*)0x7fff001fef50 = v19030;

    // 0x1806c28cb: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fef47 = t779;
    *(uint8_t*)0x7fff001fef46 = t780;
    *(uint8_t*)0x7fff001fef45 = t781;
    *(uint8_t*)0x7fff001fef44 = t782;
    *(uint8_t*)0x7fff001fef43 = t783;
    *(uint8_t*)0x7fff001fef42 = t784;
    *(uint8_t*)0x7fff001fef41 = t785;
    *(uint64_t*)0x7fff001fef40 = v19043;

    // 0x1806c28d9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v19056;

    // 0x1806c28e7: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v19069;

    // 0x1806c28f5: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v19082;

    // 0x1806c290e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v19099;

    // 0x1806c294f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v19160;

    // 0x1806c295d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fef07 = 0x6f;
    *(uint8_t*)0x7fff001fef06 = 0x87;
    *(uint8_t*)0x7fff001fef05 = 0x4d;
    *(uint8_t*)0x7fff001fef04 = 0xcc;
    *(uint8_t*)0x7fff001fef03 = 0x80;
    *(uint8_t*)0x7fff001fef02 = 0x54;
    *(uint8_t*)0x7fff001fef01 = 0xd;
    *(uint64_t*)0x7fff001fef00 = v19189;

    // 0x1806c29ec: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x85;
    *(uint8_t*)0x7fff001fef26 = 0xf5;
    *(uint8_t*)0x7fff001fef25 = 0x9b;
    *(uint8_t*)0x7fff001fef24 = 0xb7;
    *(uint8_t*)0x7fff001fef23 = 0x1;
    *(uint8_t*)0x7fff001fef22 = 0x55;
    *(uint8_t*)0x7fff001fef21 = 0x5b;
    *(uint64_t*)0x7fff001fef20 = v19358;

    // 0x1806c2a32: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fef1f = 0x97;
    *(uint8_t*)0x7fff001fef1e = 0xf6;
    *(uint8_t*)0x7fff001fef1d = 0x81;
    *(uint8_t*)0x7fff001fef1c = 0x88;
    *(uint8_t*)0x7fff001fef1b = 0xba;
    *(uint8_t*)0x7fff001fef1a = 0xe4;
    *(uint8_t*)0x7fff001fef19 = 0x5b;
    *(uint64_t*)0x7fff001fef18 = v19440;

    // 0x1806c2a44: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v19462;

    // 0x1806c2a72: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v19382;

    // 0x1806c2aad: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fef2f = 0xb;
    *(uint8_t*)0x7fff001fef2e = 0x89;
    *(uint8_t*)0x7fff001fef2d = 0x32;
    *(uint8_t*)0x7fff001fef2c = 0x39;
    *(uint8_t*)0x7fff001fef2b = 0x83;
    *(uint8_t*)0x7fff001fef2a = 0xa2;
    *(uint8_t*)0x7fff001fef29 = 0x4c;
    *(uint64_t*)0x7fff001fef28 = v19587;

    // 0x1806c2ac4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v19611;

    // 0x1806c2cbf: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v20181;

    // 0x1806c2d09: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf8696e5802a3e391;

    // 0x1806c2d5e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fef6f = 0x52;
    *(uint8_t*)0x7fff001fef6e = 0x31;
    *(uint8_t*)0x7fff001fef6d = 0xa1;
    *(uint8_t*)0x7fff001fef6c = 0x4c;
    *(uint8_t*)0x7fff001fef6b = 0x4e;
    *(uint8_t*)0x7fff001fef6a = 0x77;
    *(uint8_t*)0x7fff001fef69 = 0x4e;
    *(uint64_t*)0x7fff001fef68 = v20379;

    // 0x1806c2d95: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v20328;

    // 0x1806c2da0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fefcf = 0xac;
    *(uint8_t*)0x7fff001fefce = 0x8f;
    *(uint8_t*)0x7fff001fefcd = 0xa6;
    *(uint8_t*)0x7fff001fefcc = 0xc;
    *(uint8_t*)0x7fff001fefcb = 0x2;
    *(uint8_t*)0x7fff001fefca = 0x74;
    *(uint8_t*)0x7fff001fefc9 = 0x28;
    *(uint64_t*)0x7fff001fefc8 = v20484;

    // 0x1806c2e13: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v20604;

    // 0x1806c30b9: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fefff = 0xac;
    *(uint8_t*)0x7fff001feffe = 0x8f;
    *(uint8_t*)0x7fff001feffd = 0xa6;
    *(uint8_t*)0x7fff001feffc = 0xc;
    *(uint8_t*)0x7fff001feffb = 0x2;
    *(uint8_t*)0x7fff001feffa = 0x74;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = v21324;

    // 0x1806c30bd: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001ff037 = t786;
    *(uint8_t*)0x7fff001ff036 = t787;
    *(uint8_t*)0x7fff001ff035 = t788;
    *(uint8_t*)0x7fff001ff034 = t789;
    *(uint8_t*)0x7fff001ff033 = t790;
    *(uint8_t*)0x7fff001ff032 = t791;
    *(uint8_t*)0x7fff001ff031 = t792;
    *(uint64_t*)0x7fff001ff030 = v20628;

    // 0x1806c30c2: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001ff077 = t793;
    *(uint8_t*)0x7fff001ff076 = t794;
    *(uint8_t*)0x7fff001ff075 = t795;
    *(uint8_t*)0x7fff001ff074 = t796;
    *(uint8_t*)0x7fff001ff073 = t797;
    *(uint8_t*)0x7fff001ff072 = t798;
    *(uint8_t*)0x7fff001ff071 = t799;
    *(uint64_t*)0x7fff001ff070 = v20708;

    // 0x1806c30c7: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001ff07f = t800;
    *(uint8_t*)0x7fff001ff07e = t801;
    *(uint8_t*)0x7fff001ff07d = t802;
    *(uint8_t*)0x7fff001ff07c = t803;
    *(uint8_t*)0x7fff001ff07b = t804;
    *(uint8_t*)0x7fff001ff07a = t805;
    *(uint8_t*)0x7fff001ff079 = t806;
    *(uint64_t*)0x7fff001ff078 = v20786;

    // 0x1806c30cf: mov qword ptr [r12 + 0xa0], r15
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v20835;

    // 0x1806c30d7: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v21068;

    // 0x1806c30df: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v21275;

    // 0x1806c30fd: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint64_t*)0x7fff001ff118 = v21434;

    // 0x1806c31eb: mov qword ptr [r11 + 0x170], r15
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint64_t*)0x7fff001ff168 = v21627;

    // 0x1806c322b: mov qword ptr [r11 + 0x198], r10
    *(uint8_t*)0x7fff001ff197 = 0xb5;
    *(uint8_t*)0x7fff001ff196 = 0xb1;
    *(uint8_t*)0x7fff001ff195 = 0x54;
    *(uint8_t*)0x7fff001ff194 = 0xae;
    *(uint8_t*)0x7fff001ff193 = 0xe0;
    *(uint8_t*)0x7fff001ff192 = 0x59;
    *(uint8_t*)0x7fff001ff191 = 0x59;
    *(uint64_t*)0x7fff001ff190 = v21702;

    // 0x1806c3257: mov qword ptr [r11 + 0x1a0], r9
    *(uint8_t*)0x7fff001ff19f = 0x16;
    *(uint8_t*)0x7fff001ff19e = 0x61;
    *(uint8_t*)0x7fff001ff19d = 0xef;
    *(uint8_t*)0x7fff001ff19c = 0x14;
    *(uint8_t*)0x7fff001ff19b = 0xc2;
    *(uint8_t*)0x7fff001ff19a = 0x5e;
    *(uint8_t*)0x7fff001ff199 = 0xaa;
    *(uint64_t*)0x7fff001ff198 = v21745;

    // 0x1806c326b: mov qword ptr [r11 + 0x1a8], r8
    *(uint8_t*)0x7fff001ff1a7 = 0xbf;
    *(uint8_t*)0x7fff001ff1a6 = 0x98;
    *(uint8_t*)0x7fff001ff1a5 = 0x9c;
    *(uint8_t*)0x7fff001ff1a4 = 0x14;
    *(uint8_t*)0x7fff001ff1a3 = 0x91;
    *(uint8_t*)0x7fff001ff1a2 = 0x17;
    *(uint8_t*)0x7fff001ff1a1 = 0x98;
    *(uint64_t*)0x7fff001ff1a0 = v21766;

    // 0x1803afa8e: call 0x180390039
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0x80;
    *(uint8_t*)0x7fff001feff2 = 0x3a;
    *(uint8_t*)0x7fff001feff1 = 0xfa;
    *(uint64_t*)0x7fff001feff0 = 0x1803afa93;
```
