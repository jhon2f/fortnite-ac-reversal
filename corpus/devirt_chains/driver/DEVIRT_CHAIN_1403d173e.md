# Devirtualized pseudocode — chain driver_1403d173e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d173e` |
| seed | `0xaac096c36045b417` |
| insns_emulated | `4000` |
| expected_insns | `2278` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8c78b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2065 |
| raw mem_writes | 5110 |
| stmts after lifting | 3935 |
| constant-only writes before fold | 2665 |
| constant-only writes after fold  | 2665 |
| byte-stores coalesced | 170 |
| stmts killed by DCE | 1779 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.54 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8c78d
```

## CSE common sub-expressions

```
    t1 = (v3838 ^ v3836)
    t2 = (v3842 * v3836)
    t3 = (v3853 >> 0x3c)
    t4 = (v3862 >> 0x20)
    t5 = (v3864 >> (zext<64>(extract<7:0>(v3855)) & 0x3f))
    t6 = (v3871 ^ v3849)
    t7 = (v3887 ^ v3885)
    t8 = (v3891 * v3885)
    t9 = (v3902 >> 0x3c)
   t10 = (v3911 >> 0x20)
   t11 = (v3913 >> (zext<64>(extract<7:0>(v3904)) & 0x3f))
   t12 = (v3878 * v3836)
   t13 = (v3920 ^ v3898)
   t14 = (v3931 * v3885)
   t15 = (v3927 ^ v3938)
   t16 = (v3949 ^ v3942)
   t17 = concat(0x0, ((v3963 == 0) ? 0x1 : 0x0))
   t18 = (v4002 ^ v3989)
   t19 = (v4004 * v3989)
   t20 = (v4015 >> 0x3c)
   t21 = (v4024 >> 0x20)
   t22 = (v4026 >> (zext<64>(extract<7:0>(v4017)) & 0x3f))
   t23 = (v4033 ^ v4011)
   t24 = (v4040 * v3989)
   t25 = (v4047 ^ v3938)
   t26 = (v4069 ^ v4051)
   t27 = concat(0x0, ((v4083 == 0) ? 0x1 : 0x0))
   t28 = (v4100 ^ v4098)
   t29 = (v4102 * v4098)
   t30 = (v4113 >> 0x3c)
   t31 = (v4122 >> 0x20)
   t32 = (v4124 >> (zext<64>(extract<7:0>(v4115)) & 0x3f))
   t33 = (v4131 ^ v4109)
   t34 = (v4138 * v4098)
   t35 = (v4145 ^ v3938)
   t36 = (v4156 ^ v4149)
   t37 = concat(0x0, ((v4170 == 0) ? 0x1 : 0x0))
   t38 = (v4183 | v3976)
   t39 = (v4096 | v5083)
   t40 = (v5151 * v5144)
   t41 = (v5157 + v5153)
   t42 = (v5159 * v2051)
   t43 = (v5306 * v5276)
   t44 = zext<?>(v5312)
   t45 = zext<?>(v5317)
   t46 = zext<?>(v5325)
   t47 = zext<?>(v5328)
   t48 = zext<?>(v5336)
   t49 = zext<?>(v5345)
   t50 = zext<?>(v5355)
   t51 = zext<?>(v5364)
   t52 = (v5372 >> 0x1e)
   t53 = zext<?>(v5394)
   t54 = zext<?>(v5397)
   t55 = (v5308 >> 0x1e)
   t56 = zext<?>(v5412)
   t57 = zext<?>(v5417)
   t58 = concat(0x0, (((~(v5436) & ~(v5440)) == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v5444)
   t60 = zext<?>(v5458)
   t61 = zext<?>(v5469)
   t62 = concat(0x0, ((v5486 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5494)
   t64 = zext<?>(v5503)
   t65 = (v5506 << 0x1e)
   t66 = (v5508 | v5365)
   t67 = (v5522 >> 0x3c)
   t68 = (v5531 >> 0x3c)
   t69 = concat(extract<63:8>(v5470), (((~(v5553) & ~(v5557)) == 1) ? 0x1 : 0x0))
   t70 = concat(extract<63:8>(v5398), ((v5566 == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, ((((~(v5436) & ~(v5440)) == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0)))
   t72 = concat(0x0, (((((~(v5436) & ~(v5440)) == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0)) | (((~(v5553) & ~(v5557)) == 1) ? 0x1 : 0x0)))
   t73 = concat(extract<63:8>(v5495), ((v5589 == 1) ? 0x1 : 0x0))
   t74 = concat(0x0, (((v5486 == 1) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)))
   t75 = zext<?>(v5600)
   t76 = concat(extract<63:8>(v5495), ((v5608 == 0) ? 0x1 : 0x0))
   t77 = concat(extract<63:8>(v5495), (((v5608 == 0) ? 0x1 : 0x0) | (((v5486 == 1) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0))))
   t78 = concat(extract<63:8>(v5524), (extract<7:0>(v5524) + extract<7:0>(v5544)))
   t79 = concat(extract<63:8>(v5524), ((extract<7:0>(v5524) + extract<7:0>(v5544)) + (((((~(v5436) & ~(v5440)) == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0)) | (((~(v5553) & ~(v5557)) == 1) ? 0x1 : 0x0))))
   t80 = concat(extract<63:8>(v5524), (((extract<7:0>(v5524) + extract<7:0>(v5544)) + (((((~(v5436) & ~(v5440)) == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0)) | (((~(v5553) & ~(v5557)) == 1) ? 0x1 : 0x0))) + (((v5608 == 0) ? 0x1 : 0x0) | (((v5486 == 1) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)))))
   t81 = concat(extract<63:8>(v5524), ((((extract<7:0>(v5524) + extract<7:0>(v5544)) + (((((~(v5436) & ~(v5440)) == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0)) | (((~(v5553) & ~(v5557)) == 1) ? 0x1 : 0x0))) + (((v5608 == 0) ? 0x1 : 0x0) | (((v5486 == 1) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)))) - 0x1))
   t82 = zext<?>(v5662)
   t83 = (v5663 << 0x3c)
   t84 = (v5515 & v5672)
   t85 = (v5674 - v5681)
   t86 = (v5683 + v5665)
   t87 = zext<?>(v5720)
   t88 = zext<?>(v5725)
   t89 = (v5733 >> 0x1e)
   t90 = concat(0x0, (((~(v5753) & ~(v5757)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5761)
   t92 = zext<?>(v5770)
   t93 = (v5771 << 0x1e)
   t94 = (v5775 | v5726)
   t95 = zext<?>(v5789)
   t96 = (v5735 >> 0x3c)
   t97 = concat(extract<63:8>(v5797), (extract<7:0>(v5797) + extract<7:0>(v5544)))
   t98 = concat(0x3fffff, (((~(v5814) & ~(v5818)) == 1) ? 0x1 : 0x0))
   t99 = concat(extract<63:8>(v5762), ((v5827 == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, ((((~(v5753) & ~(v5757)) == 1) ? 0x1 : 0x0) & ((v5827 == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, (((((~(v5753) & ~(v5757)) == 1) ? 0x1 : 0x0) & ((v5827 == 1) ? 0x1 : 0x0)) | (((~(v5814) & ~(v5818)) == 1) ? 0x1 : 0x0)))
  t102 = concat(0x0, ((((((~(v5753) & ~(v5757)) == 1) ? 0x1 : 0x0) & ((v5827 == 1) ? 0x1 : 0x0)) | (((~(v5814) & ~(v5818)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5797) + extract<7:0>(v5544))))
  t103 = zext<?>(v5854)
  t104 = (v5855 << 0x3c)
  t105 = (v5864 & v5672)
  t106 = (v5866 - v5681)
  t107 = (v5873 + v5857)
  t108 = concat(extract<63:8>(v5857), 0x0)
  t109 = zext<?>(v7627)
  t110 = concat(extract<63:8>(v7628), extract<7:0>((v7609 + v7618)))
  t111 = concat(extract<63:8>(v7630), (extract<7:0>((v7609 + v7618)) & 0x7))
  t112 = zext<?>(v7649)
  t113 = concat(extract<63:8>(v7650), 0x0)
  t114 = zext<?>(v7668)
  t115 = concat(0x23682e, (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))
  t116 = concat(extract<63:8>(v7628), (extract<7:0>((v7609 + v7618)) & 0x7))
  t117 = concat(extract<63:8>(v7630), 0x0)
  t118 = concat(extract<63:8>(v7669), (extract<7:0>((v7661 + v7652)) + (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)))
  t119 = zext<?>(v7722)
  t120 = zext<?>(v7741)
  t121 = concat(extract<63:8>(v7669), ((extract<7:0>((v7661 + v7652)) + (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) << 0x3))
  t122 = concat(extract<63:8>(v7669), (((extract<7:0>((v7661 + v7652)) + (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v7609 + v7618)) & 0x7)))
  t123 = concat(extract<63:8>(v7723), ((extract<7:0>((v7661 + v7652)) + (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) & 0x7))
  t124 = concat(extract<63:8>(v7742), ((extract<7:0>((v7661 + v7652)) + (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) & 0x7))
  t125 = concat(extract<63:8>(v7628), (((~(v7795) & ~(v7799)) == 1) ? 0x1 : 0x0))
  t126 = concat(0xe09ec, (0xac + (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)))
  t127 = concat(0xe09ec, ((v7816 == 1) ? 0x1 : 0x0))
  t128 = concat(0xe09ec, (((v7816 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)))
  t129 = concat(0xe09ec, ((((v7816 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) | (((~(v7795) & ~(v7799)) == 1) ? 0x1 : 0x0)))
  t130 = concat(extract<63:8>(v7628), 0x0)
  t131 = concat(0x704f65, (0x1 + ((((v7816 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) | (((~(v7795) & ~(v7799)) == 1) ? 0x1 : 0x0))))
  t132 = concat(0x704f65, ((0x1 + ((((v7816 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) | (((~(v7795) & ~(v7799)) == 1) ? 0x1 : 0x0))) << 0x6))
  t133 = concat(extract<63:8>(v7669), ((((extract<7:0>((v7661 + v7652)) + (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v7609 + v7618)) & 0x7)) & 0x3f))
  t134 = concat(extract<63:8>(v7669), (((((extract<7:0>((v7661 + v7652)) + (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v7609 + v7618)) & 0x7)) & 0x3f) | ((0x1 + ((((v7816 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) | (((~(v7795) & ~(v7799)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t135 = (v8439 | v3958)
  t136 = (v8441 | v4165)
  t137 = concat(0x0, ((v8487 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v8491)
  t139 = (v8552 | v8492)
  t140 = (v8561 | v8325)
  t141 = (v8584 * v8577)
  t142 = (v8590 + v8586)
  t143 = (v8592 * v8600)
  t144 = (v8600 ^ v8617)
  t145 = (v8619 * v8617)
  t146 = (v8630 >> 0x3c)
  t147 = (v8639 >> 0x20)
  t148 = (v8641 >> (zext<64>(extract<7:0>(v8632)) & 0x3f))
  t149 = (v8648 ^ v8626)
  t150 = (v8655 * v8617)
  t151 = (v8662 ^ v3938)
  t152 = (v8684 - v8431)
  t153 = (v8686 - v8469)
  t154 = (v8702 + v8694)
  t155 = (v8704 * v8559)
  t156 = (v8469 + v8770)
  t157 = (v8793 - v8770)
  t158 = (v8801 + v8431)
  t159 = (v8813 - v8811)
  t160 = (v8835 + v8827)
  t161 = (v8924 - v8916)
  t162 = (v8946 + v8938)
  t163 = (v8956 + v8801)
  t164 = (v9013 - v9011)
  t165 = (v9027 * v9011)
  t166 = (v9029 - v9023)
  t167 = (v9033 * v8559)
  t168 = (v9041 + v9023)
  t169 = (v9011 + v9045)
  t170 = -(v9045)
  t171 = zext<?>(v12435)
  t172 = zext<?>(v12619)
  t173 = (v12662 - v12664)
  t174 = (v12682 - v12664)
  t175 = (v12754 * v8559)
  t176 = (v12762 + v12746)
  t177 = zext<?>(v12776)
  t178 = zext<?>(v12785)
  t179 = zext<?>(v12796)
  t180 = zext<?>(v12804)
  t181 = zext<?>(v12817)
  t182 = zext<?>(v12828)
  t183 = zext<?>(v12836)
  t184 = concat(0x0, (((~(v12869) & ~(v12873)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v12877)
  t186 = zext<?>(v12898)
  t187 = (v12907 << 0x1e)
  t188 = (v12837 | v12909)
  t189 = concat(extract<63:8>(v12829), ((v12928 == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, ((((~(v12869) & ~(v12873)) == 1) ? 0x1 : 0x0) & ((v12928 == 1) ? 0x1 : 0x0)))
  t191 = concat(0x0, (((((~(v12869) & ~(v12873)) == 1) ? 0x1 : 0x0) & ((v12928 == 1) ? 0x1 : 0x0)) - zext<?>(v12941)))
  t192 = zext<?>(v12956)
  t193 = (v12957 << 0x3c)
  t194 = (v12916 & v12966)
  t195 = (v12968 | v12959)
  t196 = (v12982 * v12975)
  t197 = (v12984 - v12766)
  t198 = zext<?>(v13010)
  t199 = zext<?>(v13021)
  t200 = zext<?>(v13029)
  t201 = zext<?>(v13040)
  t202 = zext<?>(v13058)
  t203 = zext<?>(v13066)
  t204 = zext<?>(v13100)
  t205 = zext<?>(v13119)
  t206 = (v13128 << 0x1e)
  t207 = (v13067 | v13130)
  t208 = concat(0x0, (((~(v13146) & ~(v13150)) == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, ((((~(v13146) & ~(v13150)) == 1) ? 0x1 : 0x0) - zext<?>(v13156)))
  t210 = zext<?>(v13171)
  t211 = (v13172 << 0x3c)
  t212 = (v13137 & v12966)
  t213 = (v13181 | v13174)
  t214 = (v13195 * v13188)
  t215 = (v13188 - v13000)
  t216 = (v13197 - v13000)
  t217 = (v13261 & 0xffffffffffffff00)
  t218 = (v13270 | v13263)
  t219 = (v13279 * v13272)
  t220 = (v13285 * v13272)
  t221 = (v13415 | v13263)
  t222 = (v13424 * v13417)
  t223 = (v13430 + v13287)
  t224 = (v13426 + v13287)
  t225 = (v13454 + v13478)
  t226 = (v13470 - v13478)
  t227 = (v13498 | v8559)
  t228 = (v13507 * v13490)
  t229 = (v13514 + v13482)
  t230 = -(v13861)
  t231 = zext<?>(v13915)
  t232 = zext<?>(v13918)
  t233 = concat(0x0, (((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v13963)
  t235 = zext<?>(v13972)
  t236 = zext<?>(v13981)
  t237 = (v13973 << 0x1e)
  t238 = (v13919 | v13989)
  t239 = concat(0x0, (0x5 + v5635))
  t240 = (0x204fb + (v14026 + v14028))
  t241 = concat(extract<63:8>(v14117), (((~(v14020) & ~(v14024)) == 1) ? 0x1 : 0x0))
  t242 = concat(extract<63:8>(v13241), ((v14159 == 1) ? 0x1 : 0x0))
  t243 = concat(0x0, ((((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0) & ((v14159 == 1) ? 0x1 : 0x0)))
  t244 = concat(0x0, (((((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0) & ((v14159 == 1) ? 0x1 : 0x0)) | (((~(v14020) & ~(v14024)) == 1) ? 0x1 : 0x0)))
  t245 = concat(0x0, ((((((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0) & ((v14159 == 1) ? 0x1 : 0x0)) | (((~(v14020) & ~(v14024)) == 1) ? 0x1 : 0x0)) + (0x5 + v5635)))
  t246 = (v13996 & v14185)
  t247 = zext<?>(v14195)
  t248 = (v14196 << 0x3c)
  t249 = (v14187 | v14198)
  t250 = (v14212 * v14205)
  t251 = (v14205 + v13877)
  t252 = (v14214 + v13877)
  t253 = (v14319 - v14317)
  t254 = (v14329 + v14321)
  t255 = (v14331 * v8559)
  t256 = (v14345 - v14339)
  t257 = (v14375 - v14339)
  t258 = (v14403 + v14395)
  t259 = (v14421 + v14339)
  t260 = (v14445 + v14437)
  t261 = (v14627 * v8559)
  t262 = (v14617 - v14635)
  t263 = (v14026 + v14639)
  t264 = (v14609 + v14659)
  t265 = (v14687 + v14679)
  t266 = (v14709 + v14635)
  t267 = (v14749 + v14741)
  t268 = (v14751 + v14030)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2403)
  t333 = extract<55:48>(v2403)
  t334 = extract<47:40>(v2403)
  t335 = extract<39:32>(v2403)
  t336 = extract<31:24>(v2403)
  t337 = extract<23:16>(v2403)
  t338 = extract<15:8>(v2403)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v3958)
  t354 = extract<55:48>(v3958)
  t355 = extract<47:40>(v3958)
  t356 = extract<39:32>(v3958)
  t357 = extract<31:24>(v3958)
  t358 = extract<23:16>(v3958)
  t359 = extract<15:8>(v3958)
  t360 = extract<63:56>(v3889)
  t361 = extract<55:48>(v3889)
  t362 = extract<47:40>(v3889)
  t363 = extract<39:32>(v3889)
  t364 = extract<31:24>(v3889)
  t365 = extract<23:16>(v3889)
  t366 = extract<15:8>(v3889)
  t367 = extract<63:56>(v3938)
  t368 = extract<55:48>(v3938)
  t369 = extract<47:40>(v3938)
  t370 = extract<39:32>(v3938)
  t371 = extract<31:24>(v3938)
  t372 = extract<23:16>(v3938)
  t373 = extract<15:8>(v3938)
  t374 = extract<63:56>(v4078)
  t375 = extract<55:48>(v4078)
  t376 = extract<47:40>(v4078)
  t377 = extract<39:32>(v4078)
  t378 = extract<31:24>(v4078)
  t379 = extract<23:16>(v4078)
  t380 = extract<15:8>(v4078)
  t381 = extract<63:56>(v4165)
  t382 = extract<55:48>(v4165)
  t383 = extract<47:40>(v4165)
  t384 = extract<39:32>(v4165)
  t385 = extract<31:24>(v4165)
  t386 = extract<23:16>(v4165)
  t387 = extract<15:8>(v4165)
  t388 = extract<63:56>(v5169)
  t389 = extract<55:48>(v5169)
  t390 = extract<47:40>(v5169)
  t391 = extract<39:32>(v5169)
  t392 = extract<31:24>(v5169)
  t393 = extract<23:16>(v5169)
  t394 = extract<15:8>(v5169)
  t395 = extract<63:56>(v5222)
  t396 = extract<55:48>(v5222)
  t397 = extract<47:40>(v5222)
  t398 = extract<39:32>(v5222)
  t399 = extract<31:24>(v5222)
  t400 = extract<23:16>(v5222)
  t401 = extract<15:8>(v5222)
  t402 = extract<63:56>(v5235)
  t403 = extract<55:48>(v5235)
  t404 = extract<47:40>(v5235)
  t405 = extract<39:32>(v5235)
  t406 = extract<31:24>(v5235)
  t407 = extract<23:16>(v5235)
  t408 = extract<15:8>(v5235)
  t409 = extract<63:56>(v5248)
  t410 = extract<55:48>(v5248)
  t411 = extract<47:40>(v5248)
  t412 = extract<39:32>(v5248)
  t413 = extract<31:24>(v5248)
  t414 = extract<23:16>(v5248)
  t415 = extract<15:8>(v5248)
  t416 = extract<63:56>(v5263)
  t417 = extract<55:48>(v5263)
  t418 = extract<47:40>(v5263)
  t419 = extract<39:32>(v5263)
  t420 = extract<31:24>(v5263)
  t421 = extract<23:16>(v5263)
  t422 = extract<15:8>(v5263)
  t423 = extract<63:56>(v5276)
  t424 = extract<55:48>(v5276)
  t425 = extract<47:40>(v5276)
  t426 = extract<39:32>(v5276)
  t427 = extract<31:24>(v5276)
  t428 = extract<23:16>(v5276)
  t429 = extract<15:8>(v5276)
  t430 = extract<31:0>(v5308)
  t431 = (v5312 & 0x3fffffff)
  t432 = extract<31:0>(v5261)
  t433 = (v5325 & 0x3fffffff)
  t434 = extract<31:0>((v5308 + v5261))
  t435 = (v5336 & 0x3fffffff)
  t436 = (v5336 + 0x3fffffdc)
  t437 = (v5355 & 0x3fffffff)
  t438 = extract<63:56>(v5339)
  t439 = extract<55:48>(v5339)
  t440 = extract<47:40>(v5339)
  t441 = extract<39:32>(v5339)
  t442 = extract<31:24>(v5339)
  t443 = extract<23:16>(v5339)
  t444 = extract<15:8>(v5339)
  t445 = extract<31:0>(v5387)
  t446 = (v5394 & 0x3fffffff)
  t447 = extract<31:0>(v5405)
  t448 = (v5412 & 0x3fffffff)
  t449 = (v5328 - v5345)
  t450 = extract<31:0>((v5442 + v5415))
  t451 = extract<63:56>(v5415)
  t452 = extract<55:48>(v5415)
  t453 = extract<47:40>(v5415)
  t454 = extract<39:32>(v5415)
  t455 = extract<31:24>(v5415)
  t456 = extract<23:16>(v5415)
  t457 = extract<15:8>(v5415)
  t458 = (extract<31:0>(v5387) + v5444)
  t459 = (v5458 & 0x3fffffff)
  t460 = (v5364 - 0x3fffffdc)
  t461 = (v5458 + extract<31:0>(v5492))
  t462 = extract<31:0>((v5495 + v5425))
  t463 = extract<63:56>(v5341)
  t464 = extract<55:48>(v5341)
  t465 = extract<47:40>(v5341)
  t466 = extract<39:32>(v5341)
  t467 = extract<31:24>(v5341)
  t468 = extract<23:16>(v5341)
  t469 = extract<15:8>(v5341)
  t470 = (v5397 - v5469)
  t471 = (v5444 & 0x3fffffff)
  t472 = (v5494 & 0x3fffffff)
  t473 = ~(v5503)
  t474 = (v5600 & 0x3fffffff)
  t475 = extract<63:56>(v5544)
  t476 = extract<55:48>(v5544)
  t477 = extract<47:40>(v5544)
  t478 = extract<39:32>(v5544)
  t479 = extract<31:24>(v5544)
  t480 = extract<23:16>(v5544)
  t481 = extract<15:8>(v5544)
  t482 = ((((extract<7:0>(v5524) + extract<7:0>(v5544)) + (((((~(v5436) & ~(v5440)) == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0)) | (((~(v5553) & ~(v5557)) == 1) ? 0x1 : 0x0))) + (((v5608 == 0) ? 0x1 : 0x0) | (((v5486 == 1) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)))) - 0x1)
  t483 = zext<?>(v5661)
  t484 = extract<31:0>((v5718 + v5341))
  t485 = (v5720 & 0x3fffffff)
  t486 = (v5317 - v5725)
  t487 = (extract<31:0>(v5737) + extract<31:0>(v5759))
  t488 = extract<31:0>((v5762 + v5415))
  t489 = (v5770 & 0x3fffffff)
  t490 = (v5417 - v5789)
  t491 = (v5761 & 0x3fffffff)
  t492 = ((((((~(v5753) & ~(v5757)) == 1) ? 0x1 : 0x0) & ((v5827 == 1) ? 0x1 : 0x0)) | (((~(v5814) & ~(v5818)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5797) + extract<7:0>(v5544)))
  t493 = zext<?>(v5853)
  t494 = extract<63:56>(v5857)
  t495 = extract<55:48>(v5857)
  t496 = extract<47:40>(v5857)
  t497 = extract<39:32>(v5857)
  t498 = extract<31:24>(v5857)
  t499 = extract<23:16>(v5857)
  t500 = extract<15:8>(v5857)
  t501 = extract<31:0>((v7609 + v7618))
  t502 = extract<31:0>(v7618)
  t503 = extract<31:0>((v7661 + v7652))
  t504 = -((extract<7:0>((v7609 + v7618)) & 0x7))
  t505 = extract<31:0>(v7714)
  t506 = extract<31:0>(v7733)
  t507 = -(((extract<7:0>((v7661 + v7652)) + (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) & 0x7))
  t508 = ((0xac + (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) & 0x7)
  t509 = extract<31:24>((v7661 + v7652))
  t510 = extract<23:16>((v7661 + v7652))
  t511 = extract<15:8>((v7661 + v7652))
  t512 = (((((extract<7:0>((v7661 + v7652)) + (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v7609 + v7618)) & 0x7)) & 0x3f) | ((0x1 + ((((v7816 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)) | (((~(v7795) & ~(v7799)) == 1) ? 0x1 : 0x0))) << 0x6))
  t513 = extract<31:0>(v7969)
  t514 = (extract<31:0>(v8489) & 0x1)
  t515 = extract<63:56>(v8602)
  t516 = extract<55:48>(v8602)
  t517 = extract<47:40>(v8602)
  t518 = extract<39:32>(v8602)
  t519 = extract<31:24>(v8602)
  t520 = extract<23:16>(v8602)
  t521 = extract<15:8>(v8602)
  t522 = extract<63:56>(v8666)
  t523 = extract<55:48>(v8666)
  t524 = extract<47:40>(v8666)
  t525 = extract<39:32>(v8666)
  t526 = extract<31:24>(v8666)
  t527 = extract<23:16>(v8666)
  t528 = extract<15:8>(v8666)
  t529 = extract<63:56>(v8559)
  t530 = extract<55:48>(v8559)
  t531 = extract<47:40>(v8559)
  t532 = extract<39:32>(v8559)
  t533 = extract<31:24>(v8491)
  t534 = extract<23:16>(v8491)
  t535 = extract<15:8>(v8491)
  t536 = extract<63:56>(v8992)
  t537 = extract<55:48>(v8992)
  t538 = extract<47:40>(v8992)
  t539 = extract<39:32>(v8992)
  t540 = extract<31:24>(v8992)
  t541 = extract<23:16>(v8992)
  t542 = extract<15:8>(v8992)
  t543 = extract<63:56>(v9084)
  t544 = extract<55:48>(v9084)
  t545 = extract<47:40>(v9084)
  t546 = extract<39:32>(v9084)
  t547 = extract<31:24>(v9084)
  t548 = extract<23:16>(v9084)
  t549 = extract<15:8>(v9084)
  t550 = zext<?>(v12618)
  t551 = (0xf6561 + v12619)
  t552 = (v12776 + 0x70400000)
  t553 = (0x8d4f6561 & v12619)
  t554 = (v12796 + v12796)
  t555 = (v12785 - v12804)
  t556 = (v12785 & 0x3fffffff)
  t557 = (v12817 & 0x3fffffff)
  t558 = (v12619 - v12828)
  t559 = (0x1 + extract<31:0>(v12875))
  t560 = (v12828 - v12836)
  t561 = (v12877 - zext<?>(v12888))
  t562 = (v12877 - v12898)
  t563 = (((((~(v12869) & ~(v12873)) == 1) ? 0x1 : 0x0) & ((v12928 == 1) ? 0x1 : 0x0)) - zext<?>(v12941))
  t564 = zext<?>(v12955)
  t565 = (0x223f6b3f + v12619)
  t566 = (0x3f6b3f & v12619)
  t567 = (v13021 + v13021)
  t568 = (v13010 - v13029)
  t569 = (v13010 & 0x3fffffff)
  t570 = (v13040 & 0x3fffffff)
  t571 = (v13058 - 0x223f6b3f)
  t572 = zext<?>(v13092)
  t573 = (v13058 - v13066)
  t574 = (v13100 - zext<?>(v13111))
  t575 = -(v13100)
  t576 = (v13100 - v13119)
  t577 = ((((~(v13146) & ~(v13150)) == 1) ? 0x1 : 0x0) - zext<?>(v13156))
  t578 = zext<?>(v13170)
  t579 = extract<63:56>(v13518)
  t580 = extract<55:48>(v13518)
  t581 = extract<47:40>(v13518)
  t582 = extract<39:32>(v13518)
  t583 = extract<31:24>(v13518)
  t584 = extract<23:16>(v13518)
  t585 = extract<15:8>(v13518)
  t586 = extract<31:0>((v13896 + v13913))
  t587 = (v13915 & 0x3fffffff)
  t588 = (0x24498409 - v13918)
  t589 = (extract<31:0>(v13961) + extract<31:0>(v13959))
  t590 = (0x79aaa4bd + v13963)
  t591 = (0x3fffffff & v13972)
  t592 = (0x39aaa4bd - v13981)
  t593 = extract<63:56>(v14030)
  t594 = extract<55:48>(v14030)
  t595 = extract<47:40>(v14030)
  t596 = extract<39:32>(v14030)
  t597 = extract<31:24>(v14030)
  t598 = extract<23:16>(v14030)
  t599 = extract<15:8>(v14030)
  t600 = extract<63:56>(v14056)
  t601 = extract<55:48>(v14056)
  t602 = extract<47:40>(v14056)
  t603 = extract<39:32>(v14056)
  t604 = extract<31:24>(v14056)
  t605 = extract<23:16>(v14056)
  t606 = extract<15:8>(v14056)
  t607 = extract<63:56>(v14069)
  t608 = extract<55:48>(v14069)
  t609 = extract<47:40>(v14069)
  t610 = extract<39:32>(v14069)
  t611 = extract<31:24>(v14069)
  t612 = extract<23:16>(v14069)
  t613 = extract<15:8>(v14069)
  t614 = extract<63:56>(v12716)
  t615 = extract<55:48>(v12716)
  t616 = extract<47:40>(v12716)
  t617 = extract<39:32>(v12716)
  t618 = extract<31:24>(v12716)
  t619 = extract<23:16>(v12716)
  t620 = extract<15:8>(v12716)
  t621 = extract<63:56>(v14093)
  t622 = extract<55:48>(v14093)
  t623 = extract<47:40>(v14093)
  t624 = extract<39:32>(v14093)
  t625 = extract<31:24>(v14093)
  t626 = extract<23:16>(v14093)
  t627 = extract<15:8>(v14093)
  t628 = extract<63:56>(v13241)
  t629 = extract<55:48>(v13241)
  t630 = extract<47:40>(v13241)
  t631 = extract<39:32>(v13241)
  t632 = extract<31:24>(v13241)
  t633 = extract<23:16>(v13241)
  t634 = extract<15:8>(v13241)
  t635 = extract<63:56>(v14117)
  t636 = extract<55:48>(v14117)
  t637 = extract<47:40>(v14117)
  t638 = extract<39:32>(v14117)
  t639 = extract<31:24>(v14117)
  t640 = extract<23:16>(v14117)
  t641 = extract<15:8>(v14117)
  t642 = (v13963 & 0x3fffffff)
  t643 = ((((((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0) & ((v14159 == 1) ? 0x1 : 0x0)) | (((~(v14020) & ~(v14024)) == 1) ? 0x1 : 0x0)) + (0x5 + v5635))
  t644 = zext<?>(v14194)
  t645 = extract<63:56>(v14254)
  t646 = extract<55:48>(v14254)
  t647 = extract<47:40>(v14254)
  t648 = extract<39:32>(v14254)
  t649 = extract<31:24>(v14254)
  t650 = extract<23:16>(v14254)
  t651 = extract<15:8>(v14254)
  t652 = extract<63:56>(v14459)
  t653 = extract<55:48>(v14459)
  t654 = extract<47:40>(v14459)
  t655 = extract<39:32>(v14459)
  t656 = extract<31:24>(v14459)
  t657 = extract<23:16>(v14459)
  t658 = extract<15:8>(v14459)
  t659 = extract<7:0>(v14825)
  t660 = (0x2 * extract<7:0>(v14825))
  t661 = (0x3 * extract<7:0>(v14825))
  t662 = (0x4 * extract<7:0>(v14825))
  t663 = (0x5 * extract<7:0>(v14825))
  t664 = (0x6 * extract<7:0>(v14825))
  t665 = (0x7 * extract<7:0>(v14825))
  t666 = (0x8 * extract<7:0>(v14825))
  t667 = (0x9 * extract<7:0>(v14825))
  t668 = (0xa * extract<7:0>(v14825))
  t669 = (0xb * extract<7:0>(v14825))
  t670 = (0xc * extract<7:0>(v14825))
  t671 = (0xd * extract<7:0>(v14825))
  t672 = (0xe * extract<7:0>(v14825))
  t673 = (0xf * extract<7:0>(v14825))
  t674 = (0x10 * extract<7:0>(v14825))
  t675 = (0x11 * extract<7:0>(v14825))
  t676 = (0x12 * extract<7:0>(v14825))
  t677 = (0x13 * extract<7:0>(v14825))
  t678 = (0x14 * extract<7:0>(v14825))
  t679 = (0x15 * extract<7:0>(v14825))
  t680 = (0x16 * extract<7:0>(v14825))
  t681 = (0x17 * extract<7:0>(v14825))
  t682 = (0x18 * extract<7:0>(v14825))
  t683 = (0x19 * extract<7:0>(v14825))
  t684 = (0x1a * extract<7:0>(v14825))
  t685 = (0x1b * extract<7:0>(v14825))
  t686 = (0x1c * extract<7:0>(v14825))
  t687 = (0x1d * extract<7:0>(v14825))
  t688 = (0x1e * extract<7:0>(v14825))
  t689 = (0x1f * extract<7:0>(v14825))
  t690 = (0x20 * extract<7:0>(v14825))
  t691 = (0x21 * extract<7:0>(v14825))
  t692 = (0x22 * extract<7:0>(v14825))
  t693 = (0x23 * extract<7:0>(v14825))
  t694 = (0x24 * extract<7:0>(v14825))
  t695 = (0x25 * extract<7:0>(v14825))
  t696 = (0x26 * extract<7:0>(v14825))
  t697 = (0x27 * extract<7:0>(v14825))
  t698 = (0x28 * extract<7:0>(v14825))
  t699 = (0x29 * extract<7:0>(v14825))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14269d984: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14218f7c6: mov rbp, rsp
    rbp = v2770;

    // 0x14218f7d0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14218f7fc: mov r8, rsi
    r8 = v2831;

    // 0x14218f803: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14218f83a: or rcx, r8
    rcx = v2833;

    // 0x14218f860: add rdi, rax
    rdi = v2906;

    // 0x14218f874: mov rdi, rsi
    rdi = v2846;

    // 0x14218f885: mov rax, rdi
    rax = v2961;

    // 0x14218f88b: mov r8, rax
    r8 = v2972;

    // 0x14218f8ab: mov rax, rcx
    rax = v2979;

    // 0x14218f8b1: add rax, r8
    rax = v2977;

    // 0x14218f8e2: mov r10, rax
    r10 = v3023;

    // 0x14218f8e9: mov r8, rax
    r8 = v3023;

    // 0x14218f918: mov r11, r12
    r11 = v2673;

    // 0x14218f931: mov r13, rax
    r13 = v3023;

    // 0x14218f991: mov r13, r11
    r13 = v3180;

    // 0x14218f9c3: mov rdi, r8
    rdi = v3390;

    // 0x14218f9c6: mov rax, r8
    rax = v3390;

    // 0x14218f9d0: mov rcx, rax
    rcx = v3457;

    // 0x14218f9d7: mov r14, rax
    r14 = v3457;

    // 0x14218f9f5: mov rcx, r8
    rcx = v3502;

    // 0x14218f9fc: mov rax, r8
    rax = v3502;

    // 0x14218fa10: mov r10, rdi
    r10 = v3446;

    // 0x14218fa13: mov r15, rdi
    r15 = v3446;

    // 0x14218fa24: mov rcx, r10
    rcx = v3555;

    // 0x14218fa2b: mov rdi, r10
    rdi = v3555;

    // 0x14218fa32: shr rdi, cl
    rdi = v3570;

    // 0x14218fa4d: mov r8, r15
    r8 = v3535;

    // 0x14218fa57: mov rcx, r8
    rcx = v3617;

    // 0x14218fa5e: mov r9, r8
    r9 = v3617;

    // 0x14218fa7d: mov r15, rcx
    r15 = v3659;

    // 0x14218fab0: mov rsi, rdx
    rsi = v3738;

    // 0x14218faf1: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x14218faff: mov rdi, rax
    rdi = v3834;

    // 0x14218fb02: mov rsi, rax
    rsi = v3834;

    // 0x14218fb05: xor rdi, rdx
    rdi = t1;

    // 0x14218fb08: imul rdi, rdx
    rdi = t2;

    // 0x14218fb0c: mov rcx, rdi
    rcx = v3849;

    // 0x14218fb0f: shr rcx, 0x3c
    rcx = t3;

    // 0x14218fb13: mov rax, rdi
    rax = v3849;

    // 0x14218fb16: shr rax, 0x20
    rax = t4;

    // 0x14218fb1a: shr rax, cl
    rax = t5;

    // 0x14218fb1d: xor rax, rdi
    rax = t6;

    // 0x14218fb2a: mov r8, rsi
    r8 = v3840;

    // 0x14218fb2d: mov r9, rsi
    r9 = v3840;

    // 0x14218fb30: xor r8, rdi
    r8 = t7;

    // 0x14218fb33: imul r8, rdi
    r8 = t8;

    // 0x14218fb37: mov rcx, r8
    rcx = v3898;

    // 0x14218fb3a: shr rcx, 0x3c
    rcx = t9;

    // 0x14218fb3e: mov rsi, r8
    rsi = v3898;

    // 0x14218fb41: shr rsi, 0x20
    rsi = t10;

    // 0x14218fb45: shr rsi, cl
    rsi = t11;

    // 0x14218fb48: imul rax, rdx
    rax = t12;

    // 0x14218fb4c: xor rsi, r8
    rsi = t13;

    // 0x14218fb4f: imul rsi, rdi
    rsi = t14;

    // 0x14218fb53: xor rax, rsi
    rax = t15;

    // 0x14218fb62: xor rcx, rax
    rcx = t16;

    // 0x14218fb6c: setne dl
    rdx = t17;

    // 0x14218fb84: mov rdx, r9
    rdx = v3889;

    // 0x14218fb87: xor rdx, rax
    rdx = t18;

    // 0x14218fb8a: imul rdx, rax
    rdx = t19;

    // 0x14218fb8e: mov rcx, rdx
    rcx = v4011;

    // 0x14218fb91: shr rcx, 0x3c
    rcx = t20;

    // 0x14218fb95: mov r8, rdx
    r8 = v4011;

    // 0x14218fb98: shr r8, 0x20
    r8 = t21;

    // 0x14218fb9c: shr r8, cl
    r8 = t22;

    // 0x14218fb9f: xor r8, rdx
    r8 = t23;

    // 0x14218fba2: imul r8, rax
    r8 = t24;

    // 0x14218fba6: xor r8, rsi
    r8 = t25;

    // 0x14218fbbd: xor rax, r8
    rax = t26;

    // 0x14218fbc7: setne r10b
    r10 = t27;

    // 0x14218fbd5: mov rdx, r9
    rdx = v3889;

    // 0x14218fbd8: xor rdx, rax
    rdx = t28;

    // 0x14218fbdb: imul rdx, rax
    rdx = t29;

    // 0x14218fbdf: mov rcx, rdx
    rcx = v4109;

    // 0x14218fbe2: shr rcx, 0x3c
    rcx = t30;

    // 0x14218fbe6: mov r9, rdx
    r9 = v4109;

    // 0x14218fbe9: shr r9, 0x20
    r9 = t31;

    // 0x14218fbed: shr r9, cl
    r9 = t32;

    // 0x14218fbf0: xor r9, rdx
    r9 = t33;

    // 0x14218fbf3: imul r9, rax
    r9 = t34;

    // 0x14218fbf7: xor r9, rsi
    r9 = t35;

    // 0x14218fc07: xor rax, r9
    rax = t36;

    // 0x14218fc0e: setne r8b
    r8 = t37;

    // 0x14218fc1c: mov r9, r15
    r9 = v3663;

    // 0x14218fc1f: xor r9, rdx
    r9 = v4185;

    // 0x14218fc26: mov rcx, r9
    rcx = v4196;

    // 0x14218fc2d: mov rax, r9
    rax = v4196;

    // 0x14218fc41: mov r11, r15
    r11 = v3663;

    // 0x14218fc44: xor r15, r14
    r15 = v4225;

    // 0x14218fc4b: mov rcx, r15
    rcx = v4236;

    // 0x14218fc52: mov rsi, r15
    rsi = v4236;

    // 0x14218fc88: mov r9, r11
    r9 = v4227;

    // 0x14218fc8b: xor r9, rax
    r9 = v4303;

    // 0x14218fc92: mov rcx, r9
    rcx = v4325;

    // 0x14218fc99: mov r14, r9
    r14 = v4325;

    // 0x14218fcc1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2792;

    // 0x14218fcc8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2831;

    // 0x14218fcdf: mov r9, r11
    r9 = v4227;

    // 0x14218fce2: xor r9, rdx
    r9 = v4414;

    // 0x14218fce9: mov rcx, r9
    rcx = v4425;

    // 0x14218fcf0: mov r14, r9
    r14 = v4425;

    // 0x14218fd04: mov r11, rdi
    r11 = v4396;

    // 0x14218fd7f: mov r14, rcx
    r14 = v4567;

    // 0x14218fd86: mov r13, rax
    r13 = v4541;

    // 0x14218fda8: or rdi, r13
    rdi = v4653;

    // 0x14218fde4: or rdi, rax
    rdi = v4739;

    // 0x14218fdf1: mov rdx, rdi
    rdx = v4755;

    // 0x14218fdf4: mov rsi, rdi
    rsi = v4755;

    // 0x14218fdf7: xor rdx, rax
    rdx = v4762;

    // 0x14218fdfe: mov rcx, rdx
    rcx = v4775;

    // 0x14218fe05: mov rdi, rdx
    rdi = v4775;

    // 0x14218fe16: mov r9, rdi
    r9 = v4811;

    // 0x14218fe23: mov rdx, rsi
    rdx = v4766;

    // 0x14218fe26: mov rdi, rsi
    rdi = v4766;

    // 0x14218fe29: xor rdx, rax
    rdx = v4817;

    // 0x14218fe30: mov rcx, rdx
    rcx = v4830;

    // 0x14218fe37: mov rsi, rdx
    rsi = v4830;

    // 0x14218fe62: mov rsi, rdi
    rsi = v4821;

    // 0x14218fe69: xor rsi, rdx
    rsi = v4886;

    // 0x14218fe70: mov rcx, rsi
    rcx = v4908;

    // 0x14218fe77: mov r14, rsi
    r14 = v4908;

    // 0x14218feac: mov rsi, rdi
    rsi = v4821;

    // 0x14218feaf: xor rsi, rdx
    rsi = v4984;

    // 0x14218feb6: mov rcx, rsi
    rcx = v4995;

    // 0x14218febd: mov r14, rsi
    r14 = v4995;

    // 0x14218fef5: or r8, qword ptr [rbp - 0x88]
    r8 = t38;

    // 0x14218fefc: or r10, r8
    r10 = t39;

    // 0x14218feff: or r10, qword ptr [rbp - 0x50]
    r10 = v5090;

    // 0x14218ff03: mov rax, rcx
    rax = v5065;

    // 0x14218ff06: or rax, rbx
    rax = v4497;

    // 0x14218ff18: or r10, rcx
    r10 = v5097;

    // 0x14218ff1b: or r10, rax
    r10 = v5137;

    // 0x14218ff28: imul rax, r10
    rax = t40;

    // 0x14218ff36: add rcx, rax
    rcx = t41;

    // 0x14218ff39: mov r11, qword ptr [rbp - 0x160]
    r11 = v3392;

    // 0x14218ff40: imul rcx, qword ptr [r11 + 0xe8]
    rcx = t42;

    // 0x14218ff61: add rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x14218ff6f: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x14218ff79: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x14218ff84: mov rax, qword ptr [r11 + 0x88]
    rax = v2058;

    // 0x14218ff92: mov rax, qword ptr [r11 + 0xf8]
    rax = v2053;

    // 0x14218ffa0: mov r8, qword ptr [r11 + 0x100]
    r8 = v2055;

    // 0x14218ffa7: mov rax, qword ptr [r11 + 0x158]
    rax = v2059;

    // 0x14218ffb5: mov rsi, qword ptr [r11 + 0x170]
    rsi = v2049;

    // 0x14218ffcd: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3426;

    // 0x14218ffd4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2938;

    // 0x14218ffe9: imul rax, rsi
    rax = t43;

    // 0x14218ffed: mov edi, eax
    rdi = t44;

    // 0x14218fff5: and edi, r15d
    rdi = t45;

    // 0x14218fff8: mov esi, r8d
    rsi = t46;

    // 0x14218fffb: and esi, r15d
    rsi = t47;

    // 0x14218fffe: lea r10d, [rax + r8]
    r10 = t48;

    // 0x142190002: mov r9, r8
    r9 = v5261;

    // 0x142190005: mov r8, rax
    r8 = v5308;

    // 0x142190008: mov ebx, r10d
    rbx = t48;

    // 0x14219000b: and ebx, r15d
    rbx = t49;

    // 0x142190014: add r10d, r14d
    r10 = t50;

    // 0x142190017: and r10d, r15d
    r10 = t51;

    // 0x14219001a: mov rdx, r9
    rdx = v5339;

    // 0x14219001d: mov r13, r9
    r13 = v5339;

    // 0x142190027: shr rdx, 0x1e
    rdx = t52;

    // 0x14219002b: mov r11d, edx
    r11 = t53;

    // 0x14219002e: and r11d, r15d
    r11 = t54;

    // 0x142190031: shr rax, 0x1e
    rax = t55;

    // 0x142190035: mov r9d, eax
    r9 = t56;

    // 0x142190038: mov r12, rax
    r12 = v5405;

    // 0x14219003b: and r9d, r15d
    r9 = t57;

    // 0x142190047: seta al
    rax = t58;

    // 0x14219004a: lea r15d, [rax + r12]
    r15 = t59;

    // 0x142190055: add edx, r15d
    rdx = t60;

    // 0x142190058: mov esi, edx
    rsi = t60;

    // 0x14219005a: and esi, ecx
    rsi = t61;

    // 0x142190061: setb bl
    rbx = t62;

    // 0x142190064: add edx, ebx
    rdx = t63;

    // 0x142190066: lea r14d, [rdx + rcx]
    r14 = t64;

    // 0x14219006a: mov rcx, r14
    rcx = v5504;

    // 0x14219006d: shl rcx, 0x1e
    rcx = t65;

    // 0x142190071: or rcx, r10
    rcx = t66;

    // 0x142190074: mov r10, r13
    r10 = v5374;

    // 0x142190077: shr r10, 0x3c
    r10 = t67;

    // 0x14219007b: mov r13, r8
    r13 = v5341;

    // 0x142190085: shr r13, 0x3c
    r13 = t68;

    // 0x14219008c: seta sil
    rsi = t69;

    // 0x142190097: sete r11b
    r11 = t70;

    // 0x14219009b: and al, r11b
    rax = t71;

    // 0x14219009e: or al, sil
    rax = t72;

    // 0x1421900a7: sete dl
    rdx = t73;

    // 0x1421900aa: and bl, dl
    rbx = t74;

    // 0x1421900ac: not r14d
    r14 = t75;

    // 0x1421900b6: setne dl
    rdx = t76;

    // 0x1421900b9: or dl, bl
    rdx = t77;

    // 0x1421900bb: add r10b, r13b
    r10 = t78;

    // 0x1421900c5: add r10b, al
    r10 = t79;

    // 0x1421900c8: add r10b, dl
    r10 = t80;

    // 0x1421900cb: dec r10b
    r10 = t81;

    // 0x1421900ce: movzx eax, r10b
    rax = t82;

    // 0x1421900d2: shl rax, 0x3c
    rax = t83;

    // 0x1421900e0: and rcx, r10
    rcx = t84;

    // 0x1421900ea: sub rcx, r14
    rcx = t85;

    // 0x1421900ed: add rcx, rax
    rcx = t86;

    // 0x1421900f0: mov r15, qword ptr [rbp - 0x30]
    r15 = v2831;

    // 0x1421900f8: mov r11, rcx
    r11 = v5701;

    // 0x142190102: mov rax, qword ptr [rbp - 0x110]
    rax = v5248;

    // 0x142190109: lea esi, [rax + r8]
    rsi = t87;

    // 0x142190112: and esi, ebx
    rsi = t88;

    // 0x142190114: mov rdx, rax
    rdx = v5718;

    // 0x142190117: mov r8, rax
    r8 = v5718;

    // 0x14219011a: shr rdx, 0x1e
    rdx = t89;

    // 0x142190122: seta al
    rax = t90;

    // 0x142190125: add edx, eax
    rdx = t91;

    // 0x142190127: lea ecx, [rdx + r12]
    rcx = t92;

    // 0x14219012b: mov edi, ecx
    rdi = t92;

    // 0x14219012d: shl rcx, 0x1e
    rcx = t93;

    // 0x142190131: or rcx, rsi
    rcx = t94;

    // 0x142190134: and edi, ebx
    rdi = t95;

    // 0x142190136: shr r8, 0x3c
    r8 = t96;

    // 0x14219013a: add r8b, r13b
    r8 = t97;

    // 0x142190140: seta bl
    rbx = t98;

    // 0x142190149: sete dl
    rdx = t99;

    // 0x14219014c: and al, dl
    rax = t100;

    // 0x14219014e: or al, bl
    rax = t101;

    // 0x142190150: add al, r8b
    rax = t102;

    // 0x142190153: movzx eax, al
    rax = t103;

    // 0x142190156: shl rax, 0x3c
    rax = t104;

    // 0x14219015a: mov rdx, rcx
    rdx = v5782;

    // 0x14219015d: and rdx, r10
    rdx = t105;

    // 0x142190160: sub rdx, r14
    rdx = t106;

    // 0x142190163: add rdx, rax
    rdx = t107;

    // 0x142190171: mov al, byte ptr [r11 + r14]
    rax = t108;

    // 0x14219017c: and al, 7
    rax = t108;

    // 0x14219019a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2792;

    // 0x1421901b3: mov r9, qword ptr [rbp - 0x18]
    r9 = v4227;

    // 0x142190227: mov r8, r9
    r8 = v5987;

    // 0x142190580: mov r15, qword ptr [rbp - 0x100]
    r15 = v5904;

    // 0x14219058a: lea esi, [r8 + r15]
    rsi = t109;

    // 0x14219058e: mov ebx, esi
    rbx = t109;

    // 0x142190593: sub sil, cl
    rsi = t110;

    // 0x142190596: and bl, 7
    rbx = t111;

    // 0x142190599: mov edi, r15d
    rdi = t112;

    // 0x14219059c: shr dil, 3
    rdi = t113;

    // 0x1421905a6: lea r14d, [rdx + rdi]
    r14 = t114;

    // 0x1421905aa: and dil, 7
    rdi = t113;

    // 0x1421905b6: seta r10b
    r10 = t115;

    // 0x1421905ba: and sil, 7
    rsi = t116;

    // 0x1421905c1: seta bl
    rbx = t117;

    // 0x1421905c4: add r14b, r10b
    r14 = t118;

    // 0x1421905c7: mov r11d, r14d
    r11 = t119;

    // 0x1421905ca: sub r14b, cl
    r14 = t118;

    // 0x1421905cd: sub r14b, bl
    r14 = t118;

    // 0x1421905d0: mov r9d, r14d
    r9 = t120;

    // 0x1421905d3: shl r14b, 3
    r14 = t121;

    // 0x1421905d7: or r14b, sil
    r14 = t122;

    // 0x1421905da: and r11b, 7
    r11 = t123;

    // 0x1421905de: and r9b, 7
    r9 = t124;

    // 0x1421905e2: shr r15b, 6
    r15 = t108;

    // 0x1421905f0: seta sil
    rsi = t125;

    // 0x1421905f4: add dl, r10b
    rdx = t126;

    // 0x1421905fa: sete dl
    rdx = t127;

    // 0x1421905fd: and dl, r10b
    rdx = t128;

    // 0x142190600: or dl, sil
    rdx = t129;

    // 0x142190606: seta sil
    rsi = t130;

    // 0x14219061e: add r8b, dl
    r8 = t131;

    // 0x142190621: sub r8b, cl
    r8 = t131;

    // 0x142190624: shl r8b, 6
    r8 = t132;

    // 0x142190632: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3446;

    // 0x142190640: mov rcx, rsi
    rcx = v7933;

    // 0x142190647: mov rax, rsi
    rax = v7933;

    // 0x142190651: and r14b, 0x3f
    r14 = t133;

    // 0x142190655: or r14b, r8b
    r14 = t134;

    // 0x142190662: mov r8, rax
    r8 = v7983;

    // 0x142190676: mov rdi, rax
    rdi = v7992;

    // 0x142190679: mov r10, rax
    r10 = v7992;

    // 0x14219067c: xor rdi, rsi
    rdi = v7994;

    // 0x142190683: mov rcx, rdi
    rcx = v8007;

    // 0x14219068a: mov rax, rdi
    rax = v8007;

    // 0x14219069f: mov r9, r8
    r9 = v8040;

    // 0x1421906ba: mov rdi, r10
    rdi = v7998;

    // 0x1421906bd: xor rdi, rdx
    rdi = v8071;

    // 0x1421906c4: mov rcx, rdi
    rcx = v8082;

    // 0x1421906cb: mov rsi, rdi
    rsi = v8082;

    // 0x1421906e9: mov rdi, r10
    rdi = v7998;

    // 0x1421906ec: xor rdi, rdx
    rdi = v8129;

    // 0x1421906f3: mov rcx, rdi
    rcx = v8140;

    // 0x1421906fa: mov r8, rdi
    r8 = v8140;

    // 0x14219073f: or rdi, rcx
    rdi = v8171;

    // 0x14219074f: mov r8, r10
    r8 = v7998;

    // 0x142190759: xor r8, rdi
    r8 = v8235;

    // 0x142190760: mov rcx, r8
    rcx = v8257;

    // 0x142190767: mov r9, r8
    r9 = v8257;

    // 0x142190792: mov r8, rcx
    r8 = v8318;

    // 0x14219079f: mov rdi, r10
    rdi = v7998;

    // 0x1421907a2: xor rdi, rdx
    rdi = v8327;

    // 0x1421907a9: mov rcx, rdi
    rcx = v8338;

    // 0x1421907b0: mov r9, rdi
    r9 = v8338;

    // 0x1421907cb: mov rcx, r9
    rcx = v8378;

    // 0x1421907ce: sub rcx, rax
    rcx = v8396;

    // 0x1421907de: imul r14, r8
    r14 = v8408;

    // 0x1421907e9: add r14, rax
    r14 = v8416;

    // 0x1421907ec: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4078;

    // 0x1421907f3: or rsi, qword ptr [rbp - 0xb8]
    rsi = t135;

    // 0x1421907fa: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x142190810: imul rdi, rax
    rdi = v8461;

    // 0x142190814: mov rcx, rax
    rcx = v8452;

    // 0x142190819: or rsi, qword ptr [rbp - 0x20]
    rsi = t136;

    // 0x14219081d: sete al
    rax = t137;

    // 0x142190820: and eax, edx
    rax = t138;

    // 0x142190822: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3758;

    // 0x14219082a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3787;

    // 0x142190831: mov rsi, rcx
    rsi = v8473;

    // 0x142190834: mov r15, rcx
    r15 = v8473;

    // 0x14219083e: mov r13, qword ptr [rbp - 0x50]
    r13 = v5124;

    // 0x142190842: or rsi, r13
    rsi = v8517;

    // 0x14219084c: mov rbx, rax
    rbx = v8492;

    // 0x14219084f: or rdx, rax
    rdx = t139;

    // 0x142190852: or rdx, r8
    rdx = t140;

    // 0x142190855: mov r11, qword ptr [rbp - 0x88]
    r11 = v5106;

    // 0x14219085c: or rdx, r11
    rdx = v8568;

    // 0x142190869: imul rax, rdx
    rax = t141;

    // 0x142190877: add rcx, rax
    rcx = t142;

    // 0x14219087a: mov rax, qword ptr [rbp - 0x28]
    rax = v3889;

    // 0x14219087e: imul rcx, rax
    rcx = t143;

    // 0x142190893: xor rax, rdx
    rax = t144;

    // 0x142190896: imul rax, rdx
    rax = t145;

    // 0x14219089a: mov rcx, rax
    rcx = v8626;

    // 0x14219089d: shr rcx, 0x3c
    rcx = t146;

    // 0x1421908a1: mov rsi, rax
    rsi = v8626;

    // 0x1421908a4: shr rsi, 0x20
    rsi = t147;

    // 0x1421908a8: shr rsi, cl
    rsi = t148;

    // 0x1421908ab: xor rsi, rax
    rsi = t149;

    // 0x1421908ae: imul rsi, rdx
    rsi = t150;

    // 0x1421908b2: xor rsi, qword ptr [rbp - 0xa8]
    rsi = t151;

    // 0x1421908c0: mov rax, rsi
    rax = v8666;

    // 0x1421908c3: sub rax, r14
    rax = t152;

    // 0x1421908c6: sub rax, rdi
    rax = t153;

    // 0x1421908d3: add rdx, rax
    rdx = t154;

    // 0x1421908e0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4227;

    // 0x1421908e4: xor rsi, rax
    rsi = v8712;

    // 0x1421908eb: mov rcx, rsi
    rcx = v8723;

    // 0x1421908f2: mov r8, rsi
    r8 = v8723;

    // 0x14219090a: imul rdx, rbx
    rdx = t155;

    // 0x142190918: lea rax, [rdi + rdx]
    rax = t156;

    // 0x14219091c: sub r8, rdx
    r8 = t157;

    // 0x14219091f: lea rdx, [rax + r14]
    rdx = t158;

    // 0x14219092d: sub rsi, rdx
    rsi = t159;

    // 0x142190934: sub r8, rsi
    r8 = v8803;

    // 0x142190941: add rdi, r8
    rdi = t160;

    // 0x14219094e: mov r10, qword ptr [rbp - 0x40]
    r10 = v4821;

    // 0x142190952: mov r9, r10
    r9 = v8847;

    // 0x142190955: xor r9, r8
    r9 = v8845;

    // 0x14219095c: mov rcx, r9
    rcx = v8858;

    // 0x142190963: mov r12, r9
    r12 = v8858;

    // 0x14219097f: add rdx, rsi
    rdx = v8811;

    // 0x142190982: mov rcx, r12
    rcx = v8898;

    // 0x142190985: sub rcx, rdx
    rcx = t161;

    // 0x142190990: sub rcx, rdi
    rcx = v8926;

    // 0x14219099d: add rdx, rcx
    rdx = t162;

    // 0x1421909a7: add r14, rax
    r14 = t163;

    // 0x1421909aa: add r14, rsi
    r14 = v8964;

    // 0x1421909ad: add r14, rdi
    r14 = v8972;

    // 0x1421909b8: add r14, rdx
    r14 = v8980;

    // 0x1421909c2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5222;

    // 0x1421909c9: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5263;

    // 0x1421909d0: sub rdx, rcx
    rdx = t164;

    // 0x1421909d3: imul rdx, r15
    rdx = v9015;

    // 0x1421909e1: imul rax, rcx
    rax = t165;

    // 0x1421909e5: sub rax, rdx
    rax = t166;

    // 0x1421909e8: imul rax, rbx
    rax = t167;

    // 0x1421909ec: add rax, rdx
    rax = t168;

    // 0x1421909ef: add rcx, rax
    rcx = t169;

    // 0x1421909f2: mov rdx, rcx
    rdx = v9053;

    // 0x1421909f5: neg rax
    rax = t170;

    // 0x1421909f8: mov rcx, r11
    rcx = v8575;

    // 0x1421909fb: or rcx, r13
    rcx = v8532;

    // 0x142190a02: add rcx, rdx
    rcx = v9061;

    // 0x142190a16: mov rsi, r10
    rsi = v8847;

    // 0x142190a19: xor rsi, rdx
    rsi = v9103;

    // 0x142190a20: mov rcx, rsi
    rcx = v9114;

    // 0x142190a27: mov rax, rsi
    rax = v9114;

    // 0x142190a42: xor r10, rdx
    r10 = v9154;

    // 0x142190a49: mov rcx, r10
    rcx = v9163;

    // 0x142190a50: mov rdi, r10
    rdi = v9163;

    // 0x142190aa5: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x142190abb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5991;

    // 0x142190adb: mov rdi, rsi
    rdi = v9348;

    // 0x142190c4f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4227;

    // 0x142190c59: mov rcx, rsi
    rcx = v9939;

    // 0x142190ce7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9537;

    // 0x142190cf8: mov r11, rcx
    r11 = v10203;

    // 0x142190d81: mov rcx, rdx
    rcx = v10193;

    // 0x142190d9f: mov rax, qword ptr [rbp - 0x20]
    rax = v9537;

    // 0x142190de4: mov r11, qword ptr [rbp - 0x18]
    r11 = v10453;

    // 0x142190df4: mov rcx, r11
    rcx = v10574;

    // 0x142190e0d: mov rax, qword ptr [rbp - 0xd0]
    rax = v9260;

    // 0x142190eff: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10203;

    // 0x142190f3c: mov rax, qword ptr [rbp - 0x68]
    rax = v10432;

    // 0x142190f4f: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x1421910a6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11387;

    // 0x142191104: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9241;

    // 0x14219114c: mov rcx, qword ptr [rbp - 0x190]
    rcx = v9445;

    // 0x1421911b5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2792;

    // 0x14219124c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12043;

    // 0x1421912c0: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v5889;

    // 0x1421912c7: mov r13d, dword ptr [rbp - 0x14c]
    r13 = t171;

    // 0x14219133d: mov rax, qword ptr [rbp - 0x1d0]
    rax = v5701;

    // 0x142191344: movzx edi, byte ptr [rax + r9]
    rdi = t172;

    // 0x142191359: mov r8, rsi
    r8 = v12655;

    // 0x14219135c: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v5235;

    // 0x142191363: sub r8, r9
    r8 = t173;

    // 0x142191366: mov r13, qword ptr [rbp - 0x90]
    r13 = v4497;

    // 0x14219137f: sub rax, r9
    rax = t174;

    // 0x142191382: add r9, r8
    r9 = v12664;

    // 0x142191385: sub rax, r8
    rax = v12686;

    // 0x142191388: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5065;

    // 0x142191393: add rax, r9
    rax = v12694;

    // 0x142191396: mov r8, qword ptr [rbp - 0x168]
    r8 = v2846;

    // 0x14219139d: mov r10, qword ptr [rbp - 0x178]
    r10 = v3426;

    // 0x1421913a4: sub r10, r8
    r10 = v12726;

    // 0x1421913a7: imul r10, qword ptr [rbp - 0xb8]
    r10 = v12728;

    // 0x1421913bd: add r8, r10
    r8 = v12736;

    // 0x1421913c3: imul r9, qword ptr [rbp - 0x30]
    r9 = t175;

    // 0x1421913c8: add r9, r8
    r9 = t176;

    // 0x1421913cb: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v7587;

    // 0x1421913d2: add r12d, edi
    r12 = t177;

    // 0x1421913d5: add r12d, dword ptr [rbp - 0x1c0]
    r12 = t178;

    // 0x1421913df: and ebx, edi
    rbx = t179;

    // 0x1421913e1: add ebx, ebx
    rbx = t180;

    // 0x1421913e3: mov r8d, ebx
    r8 = t180;

    // 0x1421913e6: mov ebx, r12d
    rbx = t178;

    // 0x1421913e9: sub r12d, r8d
    r12 = t181;

    // 0x1421913f2: and ebx, r8d
    rbx = t182;

    // 0x1421913f5: and r12d, r8d
    r12 = t183;

    // 0x142191409: seta r8b
    r8 = t184;

    // 0x14219140d: add r11d, r8d
    r11 = t185;

    // 0x142191413: mov r10d, r11d
    r10 = t185;

    // 0x142191416: mov r15d, r11d
    r15 = t185;

    // 0x142191419: sbb r10d, 0
    r10 = t186;

    // 0x14219141d: mov r11, r10
    r11 = v12899;

    // 0x142191420: shl r11, 0x1e
    r11 = t187;

    // 0x142191424: or r12, r11
    r12 = t188;

    // 0x14219142a: sete bl
    rbx = t189;

    // 0x14219142d: and r8b, bl
    r8 = t190;

    // 0x142191433: sbb r8b, 0
    r8 = t191;

    // 0x142191437: movzx r8d, r8b
    r8 = t192;

    // 0x14219143b: shl r8, 0x3c
    r8 = t193;

    // 0x142191449: and r12, r10
    r12 = t194;

    // 0x14219144c: or r12, r8
    r12 = t195;

    // 0x142191459: imul r8, r12
    r8 = t196;

    // 0x14219145d: sub r8, r9
    r8 = t197;

    // 0x142191465: add r8, r9
    r8 = v12766;

    // 0x14219146a: add esi, edi
    rsi = t198;

    // 0x14219146f: and ecx, edi
    rcx = t199;

    // 0x142191471: add ecx, ecx
    rcx = t200;

    // 0x142191473: mov edi, esi
    rdi = t198;

    // 0x142191475: sub esi, ecx
    rsi = t201;

    // 0x14219147e: and edi, ecx
    rdi = t202;

    // 0x142191480: and esi, ecx
    rsi = t203;

    // 0x142191492: adc ecx, 0
    rcx = t204;

    // 0x142191497: mov edi, ecx
    rdi = t204;

    // 0x142191499: sbb edi, 0
    rdi = t205;

    // 0x14219149c: mov r9, rdi
    r9 = v13120;

    // 0x14219149f: shl r9, 0x1e
    r9 = t206;

    // 0x1421914a3: or rsi, r9
    rsi = t207;

    // 0x1421914a8: seta dl
    rdx = t208;

    // 0x1421914ad: sbb dl, 0
    rdx = t209;

    // 0x1421914b0: movzx ecx, dl
    rcx = t210;

    // 0x1421914b3: shl rcx, 0x3c
    rcx = t211;

    // 0x1421914b7: and rsi, r10
    rsi = t212;

    // 0x1421914ba: or rsi, rcx
    rsi = t213;

    // 0x1421914c7: imul rdx, rsi
    rdx = t214;

    // 0x1421914cb: sub rsi, r8
    rsi = t215;

    // 0x1421914d2: sub rdx, r8
    rdx = t216;

    // 0x1421914d5: add r8, rsi
    r8 = v13000;

    // 0x1421914d8: sub rdx, rsi
    rdx = v13213;

    // 0x1421914df: add rdx, r8
    rdx = v13221;

    // 0x1421914e2: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v5947;

    // 0x1421914ec: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v5339;

    // 0x1421914f3: mov rdi, r14
    rdi = v13259;

    // 0x1421914f6: and rdi, 0xffffffffffffff00
    rdi = t217;

    // 0x142191500: or rcx, rdi
    rcx = t218;

    // 0x14219150d: imul rsi, rcx
    rsi = t219;

    // 0x14219151b: imul r8, rcx
    r8 = t220;

    // 0x142191529: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v7998;

    // 0x142191530: mov r10, r15
    r10 = v13293;

    // 0x142191533: xor r10, r9
    r10 = v13291;

    // 0x14219153a: mov rcx, r10
    rcx = v13304;

    // 0x142191541: mov r11, r10
    r11 = v13304;

    // 0x142191558: xor r15, r11
    r15 = v13340;

    // 0x14219155f: mov rcx, r15
    rcx = v13349;

    // 0x142191566: mov rbx, r15
    rbx = v13349;

    // 0x14219158a: or rcx, rdi
    rcx = t221;

    // 0x142191597: imul rdi, rcx
    rdi = t222;

    // 0x14219159b: mov r9, r14
    r9 = v13259;

    // 0x14219159e: add r9, r8
    r9 = t223;

    // 0x1421915a1: add rdi, r8
    rdi = t224;

    // 0x1421915a4: mov rcx, r9
    rcx = v13432;

    // 0x1421915af: add rsi, rcx
    rsi = v13281;

    // 0x1421915b2: sub rdi, rcx
    rdi = v13440;

    // 0x1421915b5: sub r9, rcx
    r9 = v13432;

    // 0x1421915b8: imul rdi, qword ptr [rbp - 0xb0]
    rdi = v13462;

    // 0x1421915c0: add rsi, rdi
    rsi = t225;

    // 0x1421915c3: sub r9, rdi
    r9 = t226;

    // 0x1421915c6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8534;

    // 0x1421915ca: or rcx, qword ptr [rbp - 0x30]
    rcx = t227;

    // 0x1421915ce: or rcx, qword ptr [rbp - 0x88]
    rcx = v13500;

    // 0x1421915d5: imul rcx, r9
    rcx = t228;

    // 0x1421915d9: add rcx, rsi
    rcx = t229;

    // 0x1421915ea: mov r13, qword ptr [rbp - 0x50]
    r13 = v5124;

    // 0x1421915f2: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4526;

    // 0x1421915f9: add rcx, rdi
    rcx = v13545;

    // 0x14219160a: sub rsi, rdi
    rsi = v13557;

    // 0x14219162b: mov r9, qword ptr [rbp - 0x110]
    r9 = v5930;

    // 0x14219163f: mov r14, r9
    r14 = v13588;

    // 0x142191642: mov r15, r9
    r15 = v13588;

    // 0x14219164f: mov r10, r8
    r10 = v13580;

    // 0x1421916bd: add rdi, rsi
    rdi = v13774;

    // 0x1421916c0: add r9, rsi
    r9 = v13783;

    // 0x1421916cb: add rcx, rdi
    rcx = v13803;

    // 0x1421916ce: sub r9, rdi
    r9 = v13795;

    // 0x1421916d9: add r9, rcx
    r9 = v13807;

    // 0x1421916e6: mov rcx, qword ptr [rbp - 0x210]
    rcx = v4545;

    // 0x1421916f9: add r15, rcx
    r15 = v13837;

    // 0x14219170a: mov rcx, qword ptr [rbp - 0x200]
    rcx = v5276;

    // 0x142191711: add rdi, rcx
    rdi = v13861;

    // 0x142191722: sub r8, rcx
    r8 = t230;

    // 0x142191749: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v5341;

    // 0x142191750: lea r10d, [r11 + rsi]
    r10 = t231;

    // 0x142191754: and r10d, r12d
    r10 = t232;

    // 0x142191757: mov rsi, r11
    rsi = v13896;

    // 0x142191769: seta bl
    rbx = t233;

    // 0x14219176c: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v5415;

    // 0x142191773: add ecx, ebx
    rcx = t234;

    // 0x142191775: add esi, ecx
    rsi = t235;

    // 0x142191777: and r12d, esi
    r12 = t236;

    // 0x14219177a: shl rsi, 0x1e
    rsi = t237;

    // 0x14219177e: or r10, rsi
    r10 = t238;

    // 0x142191785: add r11b, byte ptr [rbp - 0x118]
    r11 = t239;

    // 0x142191799: mov r14, qword ptr [rbp - 0x198]
    r14 = v8992;

    // 0x1421917a0: lea r14, [rsi + r14 + 0x204fb]
    r14 = t240;

    // 0x1421917ac: mov r12, qword ptr [rbp - 0x160]
    r12 = v3392;

    // 0x1421917b7: mov r14, qword ptr [rbp - 0xf0]
    r14 = v9084;

    // 0x1421917c3: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v8602;

    // 0x1421917d7: mov rax, qword ptr [rbp - 0x208]
    rax = v5169;

    // 0x1421917ee: mov rax, qword ptr [rbp - 0x80]
    rax = v13518;

    // 0x14219180a: seta al
    rax = t241;

    // 0x142191813: sete dl
    rdx = t242;

    // 0x142191816: and bl, dl
    rbx = t243;

    // 0x142191818: or bl, al
    rbx = t244;

    // 0x14219181a: add bl, r11b
    rbx = t245;

    // 0x142191827: and r10, rax
    r10 = t246;

    // 0x14219182a: movzx eax, bl
    rax = t247;

    // 0x14219182d: shl rax, 0x3c
    rax = t248;

    // 0x142191831: or r10, rax
    r10 = t249;

    // 0x14219183e: imul rax, r10
    rax = t250;

    // 0x142191842: lea rdx, [r10 + r8]
    rdx = t251;

    // 0x142191846: add rax, r8
    rax = t252;

    // 0x142191851: add rdi, rdx
    rdi = v13863;

    // 0x142191854: sub rax, rdx
    rax = v14220;

    // 0x142191857: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5065;

    // 0x142191862: add rax, rdi
    rax = v14232;

    // 0x142191877: mov r11, qword ptr [rbp - 0x170]
    r11 = v5209;

    // 0x142191881: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3816;

    // 0x14219188c: mov rcx, qword ptr [rbp - 0x100]
    rcx = v8378;

    // 0x142191893: sub rcx, rax
    rcx = v14291;

    // 0x1421918a3: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v8325;

    // 0x1421918aa: imul rdx, rbx
    rdx = v14303;

    // 0x1421918ae: lea r9, [rax + rdx]
    r9 = v14313;

    // 0x1421918b2: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v8666;

    // 0x1421918b9: sub rcx, r9
    rcx = t253;

    // 0x1421918c6: add r8, rcx
    r8 = t254;

    // 0x1421918c9: imul r8, qword ptr [rbp - 0x30]
    r8 = t255;

    // 0x1421918db: sub r10, r8
    r10 = t256;

    // 0x1421918de: mov rdi, r11
    rdi = v14275;

    // 0x1421918e1: mov r14, r11
    r14 = v14275;

    // 0x1421918e7: mov r11, rdi
    r11 = v14365;

    // 0x1421918f2: sub r11, r8
    r11 = t257;

    // 0x1421918f5: sub r11, r10
    r11 = v14387;

    // 0x142191902: add r9, r11
    r9 = t258;

    // 0x142191905: add rax, r14
    rax = v14363;

    // 0x14219190b: add rax, r8
    rax = t259;

    // 0x14219190e: add rax, r10
    rax = v14429;

    // 0x14219191b: add rdx, rax
    rdx = t260;

    // 0x142191922: add rdx, r9
    rdx = v14447;

    // 0x14219192d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8040;

    // 0x142191958: add rdx, rax
    rdx = v14508;

    // 0x1421919a9: add rax, rdi
    rax = v14587;

    // 0x1421919ac: imul rax, rbx
    rax = v14589;

    // 0x1421919c1: imul r8, qword ptr [rbp - 0xb8]
    r8 = v14611;

    // 0x1421919d9: imul r9, qword ptr [rbp - 0x30]
    r9 = t261;

    // 0x1421919de: sub rdi, r9
    rdi = t262;

    // 0x1421919e1: add rsi, rdi
    rsi = t263;

    // 0x1421919e9: sub rdi, rsi
    rdi = v14639;

    // 0x1421919ec: add rdx, rdi
    rdx = t264;

    // 0x1421919f7: sub rdi, rdx
    rdi = v14659;

    // 0x142191a04: add r10, rdi
    r10 = t265;

    // 0x142191a15: add rax, r9
    rax = t266;

    // 0x142191a18: add rax, rsi
    rax = v14717;

    // 0x142191a1b: add rax, rdx
    rax = v14725;

    // 0x142191a1e: add rax, r10
    rax = v14733;

    // 0x142191a2b: add rdx, rax
    rdx = t267;

    // 0x142191a2e: add rdx, qword ptr [rbp - 0x10]
    rdx = t268;

    // 0x142191a39: pop rbp
    rbp = v2057;

    // 0x14041e3b0: mov rsp, r12
    rsp = v14043;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14056;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14069;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12716;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14093;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13241;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14117;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13827;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13847;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14254;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041e3c0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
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
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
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
    *(uint8_t*)0x7fff001feecf = t290;
    *(uint8_t*)0x7fff001feece = t291;
    *(uint8_t*)0x7fff001feecd = t292;
    *(uint8_t*)0x7fff001feecc = t293;
    *(uint8_t*)0x7fff001feecb = t294;
    *(uint8_t*)0x7fff001feeca = t295;
    *(uint8_t*)0x7fff001feec9 = t296;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t339;
    *(uint8_t*)0x7fff001fef9e = t340;
    *(uint8_t*)0x7fff001fef9d = t341;
    *(uint8_t*)0x7fff001fef9c = t342;
    *(uint8_t*)0x7fff001fef9b = t343;
    *(uint8_t*)0x7fff001fef9a = t344;
    *(uint8_t*)0x7fff001fef99 = t345;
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
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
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

    // 0x1403d1755: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14269d995: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14269d9a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14218f7c5: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14218f7d8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x14218f7f5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf405397c7b9068f8;

    // 0x14218f7ff: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x14218f817: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb01e60a08139ea2;

    // 0x14218f81e: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x14218f82b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb01e60a08139ea1;

    // 0x14218f836: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2886;

    // 0x14218f863: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v2938;

    // 0x14218f891: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2846;

    // 0x14218f8fa: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14218f904: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14218f94a: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14218f954: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14218f968: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14218f977: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14218f9b2: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xb4;
    *(uint8_t*)0x7fff001fecbe = 0x73;
    *(uint8_t*)0x7fff001fecbd = 0xee;
    *(uint8_t*)0x7fff001fecbc = 0x7a;
    *(uint8_t*)0x7fff001fecbb = 0xc7;
    *(uint8_t*)0x7fff001fecba = 0xc8;
    *(uint8_t*)0x7fff001fecb9 = 0xba;
    *(uint64_t*)0x7fff001fecb8 = v3426;

    // 0x14218fa16: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v3446;

    // 0x14218fa84: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v3584;

    // 0x14218faa2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x69fe2ef0fd32071f;

    // 0x14218faa9: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3725;

    // 0x14218fac5: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3758;

    // 0x14218fadc: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3787;

    // 0x14218faea: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3816;

    // 0x14218fb65: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t353;
    *(uint8_t*)0x7fff001fed7e = t354;
    *(uint8_t*)0x7fff001fed7d = t355;
    *(uint8_t*)0x7fff001fed7c = t356;
    *(uint8_t*)0x7fff001fed7b = t357;
    *(uint8_t*)0x7fff001fed7a = t358;
    *(uint8_t*)0x7fff001fed79 = t359;
    *(uint64_t*)0x7fff001fed78 = v3958;

    // 0x14218fb6f: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3976;

    // 0x14218fb80: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t360;
    *(uint8_t*)0x7fff001fee0e = t361;
    *(uint8_t*)0x7fff001fee0d = t362;
    *(uint8_t*)0x7fff001fee0c = t363;
    *(uint8_t*)0x7fff001fee0b = t364;
    *(uint8_t*)0x7fff001fee0a = t365;
    *(uint8_t*)0x7fff001fee09 = t366;
    *(uint64_t*)0x7fff001fee08 = v3889;

    // 0x14218fba9: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t367;
    *(uint8_t*)0x7fff001fed8e = t368;
    *(uint8_t*)0x7fff001fed8d = t369;
    *(uint8_t*)0x7fff001fed8c = t370;
    *(uint8_t*)0x7fff001fed8b = t371;
    *(uint8_t*)0x7fff001fed8a = t372;
    *(uint8_t*)0x7fff001fed89 = t373;
    *(uint64_t*)0x7fff001fed88 = v3938;

    // 0x14218fbc0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t374;
    *(uint8_t*)0x7fff001fed9e = t375;
    *(uint8_t*)0x7fff001fed9d = t376;
    *(uint8_t*)0x7fff001fed9c = t377;
    *(uint8_t*)0x7fff001fed9b = t378;
    *(uint8_t*)0x7fff001fed9a = t379;
    *(uint8_t*)0x7fff001fed99 = t380;
    *(uint64_t*)0x7fff001fed98 = v4078;

    // 0x14218fc0a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t381;
    *(uint8_t*)0x7fff001fee16 = t382;
    *(uint8_t*)0x7fff001fee15 = t383;
    *(uint8_t*)0x7fff001fee14 = t384;
    *(uint8_t*)0x7fff001fee13 = t385;
    *(uint8_t*)0x7fff001fee12 = t386;
    *(uint8_t*)0x7fff001fee11 = t387;
    *(uint64_t*)0x7fff001fee10 = v4165;

    // 0x14218fc84: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4227;

    // 0x14218fcad: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xe7;
    *(uint8_t*)0x7fff001fed96 = 0xb9;
    *(uint8_t*)0x7fff001fed95 = 0xb8;
    *(uint8_t*)0x7fff001fed94 = 0xa1;
    *(uint64_t*)0x7fff001fed90 = v4283;

    // 0x14218fd14: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1867c117c8bbab87;

    // 0x14218fd24: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4497;

    // 0x14218fd2b: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v3392;

    // 0x14218fd39: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4526;

    // 0x14218fd55: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v4545;

    // 0x14218fd95: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14218fdb8: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14218fdbe: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14218fe65: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4821;

    // 0x14218fe8b: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x3a;
    *(uint8_t*)0x7fff001fedfe = 0x8b;
    *(uint8_t*)0x7fff001fedfd = 0xf1;
    *(uint8_t*)0x7fff001fedfc = 0x6a;
    *(uint64_t*)0x7fff001fedf8 = v4815;

    // 0x14218fede: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdbca9f85ebfa0eff;

    // 0x14218feee: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5065;

    // 0x14218ff09: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5106;

    // 0x14218ff14: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5124;

    // 0x14218ff48: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t388;
    *(uint8_t*)0x7fff001fec2e = t389;
    *(uint8_t*)0x7fff001fec2d = t390;
    *(uint8_t*)0x7fff001fec2c = t391;
    *(uint8_t*)0x7fff001fec2b = t392;
    *(uint8_t*)0x7fff001fec2a = t393;
    *(uint8_t*)0x7fff001fec29 = t394;
    *(uint64_t*)0x7fff001fec28 = v5169;

    // 0x14218ff68: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint8_t*)0x7fff001fec1b = 0x40;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x3d;
    *(uint64_t*)0x7fff001fec18 = v5190;

    // 0x14218ff72: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xbb;
    *(uint8_t*)0x7fff001fecc6 = 0x7e;
    *(uint8_t*)0x7fff001fecc5 = 0x51;
    *(uint8_t*)0x7fff001fecc4 = 0xcb;
    *(uint8_t*)0x7fff001fecc3 = 0x8c;
    *(uint8_t*)0x7fff001fecc2 = 0x31;
    *(uint8_t*)0x7fff001fecc1 = 0x44;
    *(uint64_t*)0x7fff001fecc0 = v5209;

    // 0x14218ff7d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t395;
    *(uint8_t*)0x7fff001fed46 = t396;
    *(uint8_t*)0x7fff001fed45 = t397;
    *(uint8_t*)0x7fff001fed44 = t398;
    *(uint8_t*)0x7fff001fed43 = t399;
    *(uint8_t*)0x7fff001fed42 = t400;
    *(uint8_t*)0x7fff001fed41 = t401;
    *(uint64_t*)0x7fff001fed40 = v5222;

    // 0x14218ff8b: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t402;
    *(uint8_t*)0x7fff001fec56 = t403;
    *(uint8_t*)0x7fff001fec55 = t404;
    *(uint8_t*)0x7fff001fec54 = t405;
    *(uint8_t*)0x7fff001fec53 = t406;
    *(uint8_t*)0x7fff001fec52 = t407;
    *(uint8_t*)0x7fff001fec51 = t408;
    *(uint64_t*)0x7fff001fec50 = v5235;

    // 0x14218ff99: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t409;
    *(uint8_t*)0x7fff001fed26 = t410;
    *(uint8_t*)0x7fff001fed25 = t411;
    *(uint8_t*)0x7fff001fed24 = t412;
    *(uint8_t*)0x7fff001fed23 = t413;
    *(uint8_t*)0x7fff001fed22 = t414;
    *(uint8_t*)0x7fff001fed21 = t415;
    *(uint64_t*)0x7fff001fed20 = v5248;

    // 0x14218ffae: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t416;
    *(uint8_t*)0x7fff001fed4e = t417;
    *(uint8_t*)0x7fff001fed4d = t418;
    *(uint8_t*)0x7fff001fed4c = t419;
    *(uint8_t*)0x7fff001fed4b = t420;
    *(uint8_t*)0x7fff001fed4a = t421;
    *(uint8_t*)0x7fff001fed49 = t422;
    *(uint64_t*)0x7fff001fed48 = v5263;

    // 0x14218ffbc: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = t423;
    *(uint8_t*)0x7fff001fec36 = t424;
    *(uint8_t*)0x7fff001fec35 = t425;
    *(uint8_t*)0x7fff001fec34 = t426;
    *(uint8_t*)0x7fff001fec33 = t427;
    *(uint8_t*)0x7fff001fec32 = t428;
    *(uint8_t*)0x7fff001fec31 = t429;
    *(uint64_t*)0x7fff001fec30 = v5276;

    // 0x14218ffdb: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5291;

    // 0x14218ffed: mov edi, eax
    *(bytes<0>*)<sym> = t430;

    // 0x14218fff5: and edi, r15d
    *(bytes<0>*)<sym> = t431;

    // 0x14218fff8: mov esi, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x14218fffb: and esi, r15d
    *(bytes<0>*)<sym> = t433;

    // 0x14218fffe: lea r10d, [rax + r8]
    *(bytes<0>*)<sym> = t434;

    // 0x14219000b: and ebx, r15d
    *(bytes<0>*)<sym> = t435;

    // 0x142190014: add r10d, r14d
    *(bytes<0>*)<sym> = t436;

    // 0x142190017: and r10d, r15d
    *(bytes<0>*)<sym> = t437;

    // 0x142190020: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t438;
    *(uint8_t*)0x7fff001fec4e = t439;
    *(uint8_t*)0x7fff001fec4d = t440;
    *(uint8_t*)0x7fff001fec4c = t441;
    *(uint8_t*)0x7fff001fec4b = t442;
    *(uint8_t*)0x7fff001fec4a = t443;
    *(uint8_t*)0x7fff001fec49 = t444;
    *(uint64_t*)0x7fff001fec48 = v5339;

    // 0x14219002b: mov r11d, edx
    *(bytes<0>*)<sym> = t445;

    // 0x14219002e: and r11d, r15d
    *(bytes<0>*)<sym> = t446;

    // 0x142190035: mov r9d, eax
    *(bytes<0>*)<sym> = t447;

    // 0x14219003b: and r9d, r15d
    *(bytes<0>*)<sym> = t448;

    // 0x142190045: cmp esi, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x14219004a: lea r15d, [rax + r12]
    *(bytes<0>*)<sym> = t450;

    // 0x14219004e: mov qword ptr [rbp - 0x1f0], r12
    *(uint8_t*)0x7fff001fec47 = t451;
    *(uint8_t*)0x7fff001fec46 = t452;
    *(uint8_t*)0x7fff001fec45 = t453;
    *(uint8_t*)0x7fff001fec44 = t454;
    *(uint8_t*)0x7fff001fec43 = t455;
    *(uint8_t*)0x7fff001fec42 = t456;
    *(uint8_t*)0x7fff001fec41 = t457;
    *(uint64_t*)0x7fff001fec40 = v5415;

    // 0x142190055: add edx, r15d
    *(bytes<0>*)<sym> = t458;

    // 0x14219005a: and esi, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x14219005e: cmp r10d, r14d
    *(bytes<0>*)<sym> = t460;

    // 0x142190064: add edx, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x142190066: lea r14d, [rdx + rcx]
    *(bytes<0>*)<sym> = t462;

    // 0x14219007e: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = t463;
    *(uint8_t*)0x7fff001fec3e = t464;
    *(uint8_t*)0x7fff001fec3d = t465;
    *(uint8_t*)0x7fff001fec3c = t466;
    *(uint8_t*)0x7fff001fec3b = t467;
    *(uint8_t*)0x7fff001fec3a = t468;
    *(uint8_t*)0x7fff001fec39 = t469;
    *(uint64_t*)0x7fff001fec38 = v5341;

    // 0x142190089: cmp r11d, esi
    *(bytes<0>*)<sym> = t470;

    // 0x142190090: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t471;

    // 0x1421900a1: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t472;

    // 0x1421900ac: not r14d
    *(bytes<0>*)<sym> = t473;

    // 0x1421900af: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t474;

    // 0x1421900be: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t475;
    *(uint8_t*)0x7fff001fed1e = t476;
    *(uint8_t*)0x7fff001fed1d = t477;
    *(uint8_t*)0x7fff001fed1c = t478;
    *(uint8_t*)0x7fff001fed1b = t479;
    *(uint8_t*)0x7fff001fed1a = t480;
    *(uint8_t*)0x7fff001fed19 = t481;
    *(uint64_t*)0x7fff001fed18 = v5544;

    // 0x1421900ce: movzx eax, r10b
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x1421900fb: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5701;

    // 0x142190109: lea esi, [rax + r8]
    *(bytes<0>*)<sym> = t484;

    // 0x142190112: and esi, ebx
    *(bytes<0>*)<sym> = t485;

    // 0x142190120: cmp edi, esi
    *(bytes<0>*)<sym> = t486;

    // 0x142190125: add edx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x142190127: lea ecx, [rdx + r12]
    *(bytes<0>*)<sym> = t488;

    // 0x142190134: and edi, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x14219013d: cmp r9d, edi
    *(bytes<0>*)<sym> = t490;

    // 0x142190143: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t491;

    // 0x142190153: movzx eax, al
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x14219016a: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5889;

    // 0x142190175: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t494;
    *(uint8_t*)0x7fff001fed36 = t495;
    *(uint8_t*)0x7fff001fed35 = t496;
    *(uint8_t*)0x7fff001fed34 = t497;
    *(uint8_t*)0x7fff001fed33 = t498;
    *(uint8_t*)0x7fff001fed32 = t499;
    *(uint8_t*)0x7fff001fed31 = t500;
    *(uint64_t*)0x7fff001fed30 = v5904;

    // 0x142190193: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5930;

    // 0x1421901a1: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x8a;
    *(uint8_t*)0x7fff001fec5e = 0xb1;
    *(uint8_t*)0x7fff001fec5d = 0x7a;
    *(uint8_t*)0x7fff001fec5c = 0x95;
    *(uint8_t*)0x7fff001fec5b = 0xe8;
    *(uint8_t*)0x7fff001fec5a = 0x1d;
    *(uint8_t*)0x7fff001fec59 = 0x86;
    *(uint64_t*)0x7fff001fec58 = v5947;

    // 0x1421901ad: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0xe81d8600;

    // 0x1421901bd: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5991;

    // 0x1421901cf: cmp cl, 7
    *(bytes<0>*)<sym> = 0xff;

    // 0x1421901d5: cmp al, dl
    *(bytes<0>*)<sym> = 0x7;

    // 0x1421901dd: cmp al, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1421901f8: test sil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x142190200: cmp dil, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x142190209: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x14219020f: cmp dl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x14219026b: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190271: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190354: cmp dword ptr [rbp - 0x5c], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219035f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190369: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xc236d;

    // 0x1421903a7: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x84000;

    // 0x1421903ae: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0xfffc236d;

    // 0x142190434: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x20608;

    // 0x14219043c: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x1836d;

    // 0x142190469: cmp esi, eax
    *(bytes<0>*)<sym> = 0x80000;

    // 0x14219046f: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x4a06b;

    // 0x1421904fb: mov dword ptr [rbp - 0x5c], r9d
    *(uint8_t*)0x7fff001fedd7 = 0xd;
    *(uint8_t*)0x7fff001fedd6 = 0x35;
    *(uint8_t*)0x7fff001fedd5 = 0x61;
    *(uint8_t*)0x7fff001fedd4 = 0x70;
    *(uint32_t*)0x7fff001fedd4 = 0xd356170;

    // 0x142190518: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfa878000;

    // 0x142190523: cmp edx, edi
    *(bytes<0>*)<sym> = 0xc20000;

    // 0x14219052e: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xfffe125f;

    // 0x142190549: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x8d;
    *(uint8_t*)0x7fff001fedda = 0x4f;
    *(uint8_t*)0x7fff001fedd9 = 0x65;
    *(uint8_t*)0x7fff001fedd8 = 0x61;
    *(uint32_t*)0x7fff001fedd8 = 0x8d4f6561;

    // 0x14219055d: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x70;
    *(uint8_t*)0x7fff001fec72 = 0x40;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7567;

    // 0x142190569: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0xf;
    *(uint8_t*)0x7fff001fec79 = 0x65;
    *(uint64_t*)0x7fff001fec78 = v7587;

    // 0x14219058a: lea esi, [r8 + r15]
    *(bytes<0>*)<sym> = t501;

    // 0x142190599: mov edi, r15d
    *(bytes<0>*)<sym> = t502;

    // 0x1421905a6: lea r14d, [rdx + rdi]
    *(bytes<0>*)<sym> = t503;

    // 0x1421905b3: cmp byte ptr [rbp - 0x30], bl
    *(bytes<0>*)<sym> = t504;

    // 0x1421905be: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421905c7: mov r11d, r14d
    *(bytes<0>*)<sym> = t505;

    // 0x1421905d0: mov r9d, r14d
    *(bytes<0>*)<sym> = t506;

    // 0x1421905ed: cmp dil, r11b
    *(bytes<0>*)<sym> = t507;

    // 0x1421905f7: test dl, 7
    *(bytes<0>*)<sym> = t508;

    // 0x142190603: cmp r9b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219060e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190658: mov dword ptr [rbp - 0x14c], r14d
    *(uint8_t*)0x7fff001fece7 = t509;
    *(uint8_t*)0x7fff001fece6 = t510;
    *(uint8_t*)0x7fff001fece5 = t511;
    *(uint8_t*)0x7fff001fece4 = t512;
    *(uint32_t*)0x7fff001fece4 = t513;

    // 0x1421906a2: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x7a;
    *(uint8_t*)0x7fff001fed2e = 0x7b;
    *(uint8_t*)0x7fff001fed2d = 0xee;
    *(uint8_t*)0x7fff001fed2c = 0xa5;
    *(uint8_t*)0x7fff001fed2b = 0x4f;
    *(uint8_t*)0x7fff001fed2a = 0x96;
    *(uint8_t*)0x7fff001fed29 = 0x93;
    *(uint64_t*)0x7fff001fed28 = v8040;

    // 0x142190752: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7998;

    // 0x142190785: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421907c4: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x39;
    *(uint8_t*)0x7fff001fed36 = 0x4c;
    *(uint8_t*)0x7fff001fed35 = 0x3e;
    *(uint8_t*)0x7fff001fed34 = 0xef;
    *(uint8_t*)0x7fff001fed33 = 0x2c;
    *(uint8_t*)0x7fff001fed32 = 0x7;
    *(uint8_t*)0x7fff001fed31 = 0x2f;
    *(uint64_t*)0x7fff001fed30 = v8378;

    // 0x1421907e2: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8325;

    // 0x142190820: and eax, edx
    *(bytes<0>*)<sym> = t514;

    // 0x142190837: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8473;

    // 0x142190845: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v8534;

    // 0x142190882: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t515;
    *(uint8_t*)0x7fff001fec8e = t516;
    *(uint8_t*)0x7fff001fec8d = t517;
    *(uint8_t*)0x7fff001fec8c = t518;
    *(uint8_t*)0x7fff001fec8b = t519;
    *(uint8_t*)0x7fff001fec8a = t520;
    *(uint8_t*)0x7fff001fec89 = t521;
    *(uint64_t*)0x7fff001fec88 = v8602;

    // 0x1421908b9: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t522;
    *(uint8_t*)0x7fff001fec86 = t523;
    *(uint8_t*)0x7fff001fec85 = t524;
    *(uint8_t*)0x7fff001fec84 = t525;
    *(uint8_t*)0x7fff001fec83 = t526;
    *(uint8_t*)0x7fff001fec82 = t527;
    *(uint8_t*)0x7fff001fec81 = t528;
    *(uint64_t*)0x7fff001fec80 = v8666;

    // 0x14219090e: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t529;
    *(uint8_t*)0x7fff001fee06 = t530;
    *(uint8_t*)0x7fff001fee05 = t531;
    *(uint8_t*)0x7fff001fee04 = t532;
    *(uint8_t*)0x7fff001fee03 = t533;
    *(uint8_t*)0x7fff001fee02 = t534;
    *(uint8_t*)0x7fff001fee01 = t535;
    *(uint64_t*)0x7fff001fee00 = v8559;

    // 0x142190978: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0xd9;
    *(uint8_t*)0x7fff001fed3e = 0x62;
    *(uint8_t*)0x7fff001fed3d = 0x24;
    *(uint8_t*)0x7fff001fed3c = 0x3d;
    *(uint8_t*)0x7fff001fed3b = 0xe5;
    *(uint8_t*)0x7fff001fed3a = 0x45;
    *(uint8_t*)0x7fff001fed39 = 0x72;
    *(uint64_t*)0x7fff001fed38 = v8898;

    // 0x1421909bb: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = t536;
    *(uint8_t*)0x7fff001fec9e = t537;
    *(uint8_t*)0x7fff001fec9d = t538;
    *(uint8_t*)0x7fff001fec9c = t539;
    *(uint8_t*)0x7fff001fec9b = t540;
    *(uint8_t*)0x7fff001fec9a = t541;
    *(uint8_t*)0x7fff001fec99 = t542;
    *(uint64_t*)0x7fff001fec98 = v8992;

    // 0x142190a05: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t543;
    *(uint8_t*)0x7fff001fed46 = t544;
    *(uint8_t*)0x7fff001fed45 = t545;
    *(uint8_t*)0x7fff001fed44 = t546;
    *(uint8_t*)0x7fff001fed43 = t547;
    *(uint8_t*)0x7fff001fed42 = t548;
    *(uint8_t*)0x7fff001fed41 = t549;
    *(uint64_t*)0x7fff001fed40 = v9084;

    // 0x142190a6a: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xf5;
    *(uint8_t*)0x7fff001fed8e = 0xd9;
    *(uint8_t*)0x7fff001fed8d = 0xec;
    *(uint8_t*)0x7fff001fed8c = 0xca;
    *(uint8_t*)0x7fff001fed8b = 0x64;
    *(uint8_t*)0x7fff001fed8a = 0x74;
    *(uint8_t*)0x7fff001fed89 = 0x32;
    *(uint64_t*)0x7fff001fed88 = v9212;

    // 0x142190aee: mov dword ptr [rbp - 0x148], edi
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x4;
    *(uint32_t*)0x7fff001fece8 = 0x4;

    // 0x142190afb: mov dword ptr [rbp - 0xa0], edi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x10;

    // 0x142190b16: mov dword ptr [rbp - 0x98], edi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x10;

    // 0x142190b25: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x90;
    *(uint8_t*)0x7fff001feca2 = 0x58;
    *(uint8_t*)0x7fff001feca1 = 0x5e;
    *(uint64_t*)0x7fff001feca0 = v9445;

    // 0x142190b32: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = 0x9c;
    *(uint8_t*)0x7fff001fed52 = 0xfd;
    *(uint8_t*)0x7fff001fed51 = 0xd3;
    *(uint32_t*)0x7fff001fed50 = 0x9cfdd309;

    // 0x142190b3f: mov dword ptr [rbp - 0xe8], edi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0xd;
    *(uint8_t*)0x7fff001fed49 = 0xd3;
    *(uint32_t*)0x7fff001fed48 = 0xdd309;

    // 0x142190b45: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v9241;

    // 0x142190b61: mov dword ptr [rbp - 0x144], r9d
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x3e;
    *(uint8_t*)0x7fff001fecec = 0xe5;
    *(uint32_t*)0x7fff001fecec = 0x3ee5;

    // 0x142190b72: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9537;

    // 0x142190b76: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x61;
    *(uint8_t*)0x7fff001fed66 = 0x9b;
    *(uint8_t*)0x7fff001fed65 = 0x66;
    *(uint8_t*)0x7fff001fed64 = 0xf3;
    *(uint64_t*)0x7fff001fed60 = v9260;

    // 0x142190bbb: cmp bl, sil
    *(bytes<0>*)<sym> = 0x5;

    // 0x142190bc2: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190be3: cmp dl, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x142190c03: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190c0f: cmp r14b, r15b
    *(bytes<0>*)<sym> = 0x2;

    // 0x142190c19: test r10b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x142190c27: cmp sil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190c2e: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190c81: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190c87: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190cb3: mov dword ptr [rbp - 0x13c], esi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x142190cfb: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10203;

    // 0x142190d10: mov dword ptr [rbp - 0x124], esi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x20;
    *(uint32_t*)0x7fff001fed0c = 0x20;

    // 0x142190d2a: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x20;
    *(uint32_t*)0x7fff001fecf0 = 0x20;

    // 0x142190d39: mov dword ptr [rbp - 0x120], esi
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3;
    *(uint8_t*)0x7fff001fed10 = 0x75;
    *(uint32_t*)0x7fff001fed10 = 0x375;

    // 0x142190d44: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x6e;
    *(uint8_t*)0x7fff001fed08 = 0xa0;
    *(uint32_t*)0x7fff001fed08 = 0x6ea0;

    // 0x142190d50: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0xe9;
    *(uint32_t*)0x7fff001fed00 = 0xe9;

    // 0x142190d59: mov dword ptr [rbp - 0x134], eax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x1d;
    *(uint8_t*)0x7fff001fecfc = 0x20;
    *(uint32_t*)0x7fff001fecfc = 0x1d20;

    // 0x142190d71: mov dword ptr [rbp - 0x12c], eax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x142190d84: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x94;
    *(uint8_t*)0x7fff001fecaa = 0x43;
    *(uint8_t*)0x7fff001feca9 = 0xa7;
    *(uint64_t*)0x7fff001feca8 = v10193;

    // 0x142190d9b: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10432;

    // 0x142190da8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10453;

    // 0x142190dc6: mov dword ptr [rbp - 0x11c], esi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x6e;
    *(uint8_t*)0x7fff001fed14 = 0xa0;
    *(uint32_t*)0x7fff001fed14 = 0x6ea0;

    // 0x142190dd5: mov dword ptr [rbp - 0x138], edx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x4;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint8_t*)0x7fff001fecf8 = 0xa0;
    *(uint32_t*)0x7fff001fecf8 = 0x4eea0;

    // 0x142190dec: cmp dword ptr [rbp - 0x40], eax
    *(bytes<0>*)<sym> = 0x3a775;

    // 0x142190df7: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10574;

    // 0x142190e36: cmp dword ptr [rbp - 0x13c], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190e45: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190eae: cmp dword ptr [rbp - 0x128], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142190ef5: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x48000;

    // 0x142190f19: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x14c40;

    // 0x142190f1f: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x3a775;

    // 0x142190f97: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x142190fab: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x142190ffd: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x14219100d: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11387;

    // 0x142191017: cmp r14d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142191020: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142191066: cmp dword ptr [rbp - 0x68], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421910ad: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421910da: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421910e0: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142191110: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0xb2;
    *(uint8_t*)0x7fff001fedc2 = 0xcb;
    *(uint8_t*)0x7fff001fedc1 = 0xcc;
    *(uint64_t*)0x7fff001fedc0 = v11795;

    // 0x14219115e: mov dword ptr [rbp - 0x28], r15d
    *(uint8_t*)0x7fff001fee0b = 0xd2;
    *(uint8_t*)0x7fff001fee0a = 0x23;
    *(uint8_t*)0x7fff001fee09 = 0xf4;
    *(uint32_t*)0x7fff001fee08 = 0xd223f492;

    // 0x14219117b: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x9;
    *(uint32_t*)0x7fff001fedf0 = 0x920;

    // 0x142191184: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x14219118e: mov dword ptr [rbp - 0x20], r8d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1421911a2: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0xf;
    *(uint32_t*)0x7fff001fedf8 = 0xfd0;

    // 0x1421911cc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12043;

    // 0x1421911ee: mov dword ptr [rbp - 4], edx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0xf;
    *(uint8_t*)0x7fff001fee2d = 0x49;
    *(uint8_t*)0x7fff001fee2c = 0x20;
    *(uint32_t*)0x7fff001fee2c = 0xf4920;

    // 0x1421911f6: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0xf;
    *(uint8_t*)0x7fff001fee19 = 0x49;
    *(uint32_t*)0x7fff001fee18 = 0xf4920;

    // 0x142191212: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0xf4108000;

    // 0x14219121b: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0xe8ed0000;

    // 0x142191235: cmp r12d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0xfff62189;

    // 0x14219125e: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x3f6b3f;

    // 0x14219128a: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x6b;
    *(uint32_t*)0x7fff001fede8 = 0x6b5f;

    // 0x1421912b2: cmp dword ptr [rbp - 0x40], ecx
    *(bytes<0>*)<sym> = 0xfff0c000;

    // 0x1421912c7: mov r13d, dword ptr [rbp - 0x14c]
    *(bytes<0>*)<sym> = t513;

    // 0x1421912ce: mov byte ptr [r8 + r9], r13b
    *(uint8_t*)0x7fff001fecb0 = t512;
    *(uint8_t*)0x7fff001fecb0 = t512;

    // 0x142191316: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142191332: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfff10020;

    // 0x14219133a: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xfff1223f;

    // 0x142191344: movzx edi, byte ptr [rax + r9]
    *(bytes<0>*)<sym> = t512;
    *(bytes<0>*)<sym> = t550;

    // 0x1421913d2: add r12d, edi
    *(bytes<0>*)<sym> = t551;

    // 0x1421913d5: add r12d, dword ptr [rbp - 0x1c0]
    *(bytes<0>*)<sym> = t552;

    // 0x1421913df: and ebx, edi
    *(bytes<0>*)<sym> = t553;

    // 0x1421913e1: add ebx, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x1421913e9: sub r12d, r8d
    *(bytes<0>*)<sym> = t555;

    // 0x1421913f2: and ebx, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x1421913f5: and r12d, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x142191407: cmp edi, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x14219140d: add r11d, r8d
    *(bytes<0>*)<sym> = t559;

    // 0x142191410: cmp ebx, r12d
    *(bytes<0>*)<sym> = t560;

    // 0x142191419: sbb r10d, 0
    *(bytes<0>*)<sym> = t561;

    // 0x142191427: test r15d, r15d
    *(bytes<0>*)<sym> = v12877;

    // 0x142191430: cmp r15d, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x142191437: movzx r8d, r8b
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x14219146a: add esi, edi
    *(bytes<0>*)<sym> = t565;

    // 0x14219146f: and ecx, edi
    *(bytes<0>*)<sym> = t566;

    // 0x142191471: add ecx, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x142191475: sub esi, ecx
    *(bytes<0>*)<sym> = t568;

    // 0x14219147e: and edi, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x142191480: and esi, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x14219148e: cmp edi, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x142191492: adc ecx, 0
    *(bytes<0>*)<sym> = t572;

    // 0x142191495: cmp edi, esi
    *(bytes<0>*)<sym> = t573;

    // 0x142191499: sbb edi, 0
    *(bytes<0>*)<sym> = t574;

    // 0x1421914a6: cmp edx, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x1421914ab: cmp ecx, edi
    *(bytes<0>*)<sym> = t576;

    // 0x1421914b0: movzx ecx, dl
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x1421915dc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t579;
    *(uint8_t*)0x7fff001fedb6 = t580;
    *(uint8_t*)0x7fff001fedb5 = t581;
    *(uint8_t*)0x7fff001fedb4 = t582;
    *(uint8_t*)0x7fff001fedb3 = t583;
    *(uint8_t*)0x7fff001fedb2 = t584;
    *(uint8_t*)0x7fff001fedb1 = t585;
    *(uint64_t*)0x7fff001fedb0 = v13518;

    // 0x142191658: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xe2b68400;

    // 0x14219167c: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0xc2aca4be;

    // 0x142191683: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3d535b42;

    // 0x142191750: lea r10d, [r11 + rsi]
    *(bytes<0>*)<sym> = t586;

    // 0x142191754: and r10d, r12d
    *(bytes<0>*)<sym> = t587;

    // 0x142191766: cmp ecx, r10d
    *(bytes<0>*)<sym> = t588;

    // 0x142191773: add ecx, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x142191775: add esi, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x142191777: and r12d, esi
    *(bytes<0>*)<sym> = t591;

    // 0x14219178c: cmp r14d, r12d
    *(bytes<0>*)<sym> = t592;

    // 0x1421917a8: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t593;
    *(uint8_t*)0x7fff001fee26 = t594;
    *(uint8_t*)0x7fff001fee25 = t595;
    *(uint8_t*)0x7fff001fee24 = t596;
    *(uint8_t*)0x7fff001fee23 = t597;
    *(uint8_t*)0x7fff001fee22 = t598;
    *(uint8_t*)0x7fff001fee21 = t599;
    *(uint64_t*)0x7fff001fee20 = v14030;

    // 0x1421917b3: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t593;
    *(uint8_t*)0x7fff001fee46 = t594;
    *(uint8_t*)0x7fff001fee45 = t595;
    *(uint8_t*)0x7fff001fee44 = t596;
    *(uint8_t*)0x7fff001fee43 = t597;
    *(uint8_t*)0x7fff001fee42 = t598;
    *(uint8_t*)0x7fff001fee41 = t599;
    *(uint64_t*)0x7fff001fee40 = v14030;

    // 0x1421917be: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t600;
    *(uint8_t*)0x7fff001fee4e = t601;
    *(uint8_t*)0x7fff001fee4d = t602;
    *(uint8_t*)0x7fff001fee4c = t603;
    *(uint8_t*)0x7fff001fee4b = t604;
    *(uint8_t*)0x7fff001fee4a = t605;
    *(uint8_t*)0x7fff001fee49 = t606;
    *(uint64_t*)0x7fff001fee48 = v14056;

    // 0x1421917ca: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t607;
    *(uint8_t*)0x7fff001fee96 = t608;
    *(uint8_t*)0x7fff001fee95 = t609;
    *(uint8_t*)0x7fff001fee94 = t610;
    *(uint8_t*)0x7fff001fee93 = t611;
    *(uint8_t*)0x7fff001fee92 = t612;
    *(uint8_t*)0x7fff001fee91 = t613;
    *(uint64_t*)0x7fff001fee90 = v14069;

    // 0x1421917cf: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t614;
    *(uint8_t*)0x7fff001feece = t615;
    *(uint8_t*)0x7fff001feecd = t616;
    *(uint8_t*)0x7fff001feecc = t617;
    *(uint8_t*)0x7fff001feecb = t618;
    *(uint8_t*)0x7fff001feeca = t619;
    *(uint8_t*)0x7fff001feec9 = t620;
    *(uint64_t*)0x7fff001feec8 = v12716;

    // 0x1421917de: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t621;
    *(uint8_t*)0x7fff001fef2e = t622;
    *(uint8_t*)0x7fff001fef2d = t623;
    *(uint8_t*)0x7fff001fef2c = t624;
    *(uint8_t*)0x7fff001fef2b = t625;
    *(uint8_t*)0x7fff001fef2a = t626;
    *(uint8_t*)0x7fff001fef29 = t627;
    *(uint64_t*)0x7fff001fef28 = v14093;

    // 0x1421917e6: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t628;
    *(uint8_t*)0x7fff001fef36 = t629;
    *(uint8_t*)0x7fff001fef35 = t630;
    *(uint8_t*)0x7fff001fef34 = t631;
    *(uint8_t*)0x7fff001fef33 = t632;
    *(uint8_t*)0x7fff001fef32 = t633;
    *(uint8_t*)0x7fff001fef31 = t634;
    *(uint64_t*)0x7fff001fef30 = v13241;

    // 0x1421917f2: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t635;
    *(uint8_t*)0x7fff001fef46 = t636;
    *(uint8_t*)0x7fff001fef45 = t637;
    *(uint8_t*)0x7fff001fef44 = t638;
    *(uint8_t*)0x7fff001fef43 = t639;
    *(uint8_t*)0x7fff001fef42 = t640;
    *(uint8_t*)0x7fff001fef41 = t641;
    *(uint64_t*)0x7fff001fef40 = v14117;

    // 0x1421917fa: mov qword ptr [r12 + 0x108], r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13827;

    // 0x142191802: mov qword ptr [r12 + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13847;

    // 0x14219180d: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t642;

    // 0x14219182a: movzx eax, bl
    *(bytes<0>*)<sym> = t643;
    *(bytes<0>*)<sym> = t644;

    // 0x142191865: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t645;
    *(uint8_t*)0x7fff001fefb6 = t646;
    *(uint8_t*)0x7fff001fefb5 = t647;
    *(uint8_t*)0x7fff001fefb4 = t648;
    *(uint8_t*)0x7fff001fefb3 = t649;
    *(uint8_t*)0x7fff001fefb2 = t650;
    *(uint8_t*)0x7fff001fefb1 = t651;
    *(uint64_t*)0x7fff001fefb0 = v14254;

    // 0x142191925: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t652;
    *(uint8_t*)0x7fff001fefde = t653;
    *(uint8_t*)0x7fff001fefdd = t654;
    *(uint8_t*)0x7fff001fefdc = t655;
    *(uint8_t*)0x7fff001fefdb = t656;
    *(uint8_t*)0x7fff001fefda = t657;
    *(uint8_t*)0x7fff001fefd9 = t658;
    *(uint64_t*)0x7fff001fefd8 = v14459;

    // 0x14219195b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x60;
    *(uint8_t*)0x7fff001fefe6 = 0x64;
    *(uint8_t*)0x7fff001fefe5 = 0x93;
    *(uint8_t*)0x7fff001fefe4 = 0xf8;
    *(uint8_t*)0x7fff001fefe3 = 0xf0;
    *(uint8_t*)0x7fff001fefe2 = 0x12;
    *(uint8_t*)0x7fff001fefe1 = 0x96;
    *(uint64_t*)0x7fff001fefe0 = v14520;

    // 0x14219196d: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xb3;
    *(uint8_t*)0x7fff001fefee = 0x73;
    *(uint8_t*)0x7fff001fefed = 0x27;
    *(uint8_t*)0x7fff001fefec = 0x64;
    *(uint8_t*)0x7fff001fefeb = 0x7;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0x79;
    *(uint64_t*)0x7fff001fefe8 = v14539;

    // 0x142191989: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xe;
    *(uint8_t*)0x7fff001feff6 = 0xad;
    *(uint8_t*)0x7fff001feff5 = 0xe4;
    *(uint8_t*)0x7fff001feff4 = 0x69;
    *(uint8_t*)0x7fff001feff3 = 0x6d;
    *(uint8_t*)0x7fff001feff2 = 0x2a;
    *(uint8_t*)0x7fff001feff1 = 0xcc;
    *(uint64_t*)0x7fff001feff0 = v14562;

    // 0x14041e3b3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xe3;
    *(uint64_t*)0x7fff001fee38 = 0x14041e3b8;

    // 0x14041e3c0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xe3;
    *(uint64_t*)0x7fff001feff8 = 0x14041e3c4;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t659;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t659;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t660;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t660;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t661;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t661;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t662;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t662;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t663;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t663;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t664;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t664;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t665;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t665;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t666;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t666;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t667;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t667;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t668;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t668;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t669;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t669;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t670;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t670;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t671;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t671;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t672;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t672;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t673;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t673;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t674;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t674;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t675;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t675;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t676;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t676;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t677;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t677;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t678;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t678;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t679;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t679;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t680;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t680;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t681;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t681;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t682;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t682;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t683;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t683;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t684;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t684;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t685;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t685;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t686;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t686;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t687;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t687;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t688;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t688;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t689;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t689;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t690;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t690;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t691;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t691;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t692;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t692;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t693;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t693;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t694;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t694;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t695;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t695;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t696;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t696;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t697;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t697;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t698;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t698;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t699;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t699;
```
