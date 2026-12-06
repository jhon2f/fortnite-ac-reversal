# Devirtualized pseudocode — chain driver_14049b4d1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b4d1` |
| seed | `0xd36246264bb6793c` |
| insns_emulated | `4000` |
| expected_insns | `7848` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140c7866b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3516 |
| raw mem_writes | 3205 |
| stmts after lifting | 6721 |
| constant-only writes before fold | 4730 |
| constant-only writes after fold  | 4730 |
| byte-stores coalesced | 344 |
| stmts killed by DCE | 3162 |
| CSE duplicate RHS avoided | 37 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x2989851f8b455a39
   rcx = 0x2989851f8b455a39
   rdx = 0x19273559a4975cab
   r12 = 0x33a3d7427d49b7a9
   r13 = 0x1df889a22f7e4fd1
   rsp = 0x7fff001fe9a0
   rip = 0x140c7866e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = (v2942 - v3068)
    t3 = (v3346 - v3408)
    t4 = (v3423 + v3415)
    t5 = (v3408 + v3333)
    t6 = (v3912 ^ v3908)
    t7 = (v3914 * v3908)
    t8 = (v3925 >> 0x3c)
    t9 = (v3934 >> 0x20)
   t10 = (v3936 >> (zext<64>(extract<7:0>(v3927)) & 0x3f))
   t11 = (v3952 ^ v3950)
   t12 = (v3954 * v3950)
   t13 = (v3965 >> 0x3c)
   t14 = (v3974 >> 0x20)
   t15 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t16 = (v3943 ^ v3921)
   t17 = (v3990 * v3908)
   t18 = (v3983 ^ v3961)
   t19 = (v4001 * v3950)
   t20 = (v3997 ^ v4008)
   t21 = (v4019 ^ v4012)
   t22 = (v4030 ^ v4028)
   t23 = (v4032 * v4028)
   t24 = (v4043 >> 0x3c)
   t25 = (v4052 >> 0x20)
   t26 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
   t27 = (v4061 ^ v4039)
   t28 = (v4068 * v4028)
   t29 = (v4075 ^ v4008)
   t30 = (v4086 ^ v4079)
   t31 = (v4097 ^ v4095)
   t32 = (v4099 * v4095)
   t33 = (v4110 >> 0x3c)
   t34 = (v4119 >> 0x20)
   t35 = (v4121 >> (zext<64>(extract<7:0>(v4112)) & 0x3f))
   t36 = (v4088 | v4021)
   t37 = (v4128 ^ v4106)
   t38 = (v4142 * v4095)
   t39 = (v4149 ^ v4008)
   t40 = (v4160 ^ v4153)
   t41 = (v4162 | v4135)
   t42 = concat(0x0, ((v4221 == 1) ? 0x1 : 0x0))
   t43 = (v3910 ^ v4227)
   t44 = (v4229 * v4227)
   t45 = (v4240 >> 0x3c)
   t46 = (v4249 >> 0x20)
   t47 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
   t48 = zext<?>(v4278)
   t49 = (v4258 ^ v4236)
   t50 = (v4297 * v4227)
   t51 = (v4304 ^ v4008)
   t52 = (v4308 - v4315)
   t53 = (v4331 + v4323)
   t54 = (v4333 * v4279)
   t55 = (v4341 + v4315)
   t56 = (v4555 - v4345)
   t57 = (v4771 - v4345)
   t58 = (v4773 - v4578)
   t59 = (v4789 + v4781)
   t60 = (v5086 + v4345)
   t61 = (v5096 - v5088)
   t62 = (v5208 - v4345)
   t63 = (v5210 - v4578)
   t64 = (v5242 + v5234)
   t65 = (v5088 + v2792)
   t66 = (v5268 + v5260)
   t67 = (v5312 >> 0x22)
   t68 = (v5355 - v5314)
   t69 = (v5405 | v5387)
   t70 = (v5407 * v5359)
   t71 = (v5414 + v5314)
   t72 = (v5426 * v5357)
   t73 = (v5428 - v5418)
   t74 = (v5444 * v5357)
   t75 = (v5446 - v5418)
   t76 = zext<?>(v5627)
   t77 = zext<?>(v5630)
   t78 = zext<?>(v5638)
   t79 = zext<?>(v5649)
   t80 = zext<?>(v5654)
   t81 = zext<?>(v5662)
   t82 = zext<?>(v5671)
   t83 = zext<?>(v5674)
   t84 = zext<?>(v5683)
   t85 = (v5691 >> 0x15)
   t86 = (v5700 >> 0x14)
   t87 = zext<?>(v5709)
   t88 = concat(0x0, ((v5726 == 1) ? 0x1 : 0x0))
   t89 = concat(0x0, (((~(v5743) & ~(v5747)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5751)
   t91 = zext<?>(v5760)
   t92 = zext<?>(v5772)
   t93 = zext<?>(v5777)
   t94 = zext<?>(v5786)
   t95 = (v5787 << 0x15)
   t96 = (v5684 | v5797)
   t97 = zext<?>(v5813)
   t98 = zext<?>(v5821)
   t99 = (v5829 >> 0x2a)
  t100 = (v5838 >> 0x29)
  t101 = zext<?>(v5847)
  t102 = concat(0x0, ((v5867 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5871)
  t104 = zext<?>(v5874)
  t105 = concat(0x0, ((v5891 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v5899)
  t107 = zext<?>(v5907)
  t108 = zext<?>(v5917)
  t109 = zext<?>(v5926)
  t110 = concat(0x0, ((v5947 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v5951)
  t112 = zext<?>(v5954)
  t113 = concat(0x0, (((~(v5971) & ~(v5975)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5979)
  t115 = zext<?>(v5988)
  t116 = zext<?>(v5998)
  t117 = zext<?>(v6003)
  t118 = zext<?>(v6012)
  t119 = (v6013 << 0x2a)
  t120 = (v5804 & v6030)
  t121 = (v6032 | v6023)
  t122 = (v6046 >> 0x3e)
  t123 = (v5625 >> 0x3f)
  t124 = zext<?>(v6062)
  t125 = zext<?>(v6072)
  t126 = zext<?>(v6080)
  t127 = concat(0x19a0, ((v6090 == 1) ? 0x1 : 0x0))
  t128 = concat(0x0, (((v5867 == 1) ? 0x1 : 0x0) & v5767))
  t129 = concat(0x0, (((v5891 == 1) ? 0x1 : 0x0) | (((v5867 == 1) ? 0x1 : 0x0) & v5767)))
  t130 = concat(0x1fff, ((v6117 == 1) ? 0x1 : 0x0))
  t131 = concat(0x1fff, (((v6117 == 1) ? 0x1 : 0x0) & (((v5891 == 1) ? 0x1 : 0x0) | (((v5867 == 1) ? 0x1 : 0x0) & v5767))))
  t132 = concat(0x1fff, ((((v6117 == 1) ? 0x1 : 0x0) & (((v5891 == 1) ? 0x1 : 0x0) | (((v5867 == 1) ? 0x1 : 0x0) & v5767))) | ((v6090 == 1) ? 0x1 : 0x0)))
  t133 = concat(0x1fff, (((((v6117 == 1) ? 0x1 : 0x0) & (((v5891 == 1) ? 0x1 : 0x0) | (((v5867 == 1) ? 0x1 : 0x0) & v5767))) | ((v6090 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6062)))
  t134 = concat(0x0, (((v5947 == 1) ? 0x1 : 0x0) & v5914))
  t135 = concat(0x0, ((((~(v5971) & ~(v5975)) == 1) ? 0x1 : 0x0) | (((v5947 == 1) ? 0x1 : 0x0) & v5914)))
  t136 = zext<?>(v6156)
  t137 = zext<?>(v6165)
  t138 = concat(extract<63:8>(v5980), ((v6179 == 1) ? 0x1 : 0x0))
  t139 = concat(extract<63:8>(v5980), (((v6179 == 1) ? 0x1 : 0x0) & ((((~(v5971) & ~(v5975)) == 1) ? 0x1 : 0x0) | (((v5947 == 1) ? 0x1 : 0x0) & v5914))))
  t140 = concat(0x0, (((~(v6192) & ~(v6196)) == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, ((((~(v6192) & ~(v6196)) == 1) ? 0x1 : 0x0) | (((v6179 == 1) ? 0x1 : 0x0) & ((((~(v5971) & ~(v5975)) == 1) ? 0x1 : 0x0) | (((v5947 == 1) ? 0x1 : 0x0) & v5914)))))
  t142 = concat(0x0, (((((~(v6192) & ~(v6196)) == 1) ? 0x1 : 0x0) | (((v6179 == 1) ? 0x1 : 0x0) & ((((~(v5971) & ~(v5975)) == 1) ? 0x1 : 0x0) | (((v5947 == 1) ? 0x1 : 0x0) & v5914)))) ^ (((((v6117 == 1) ? 0x1 : 0x0) & (((v5891 == 1) ? 0x1 : 0x0) | (((v5867 == 1) ? 0x1 : 0x0) & v5767))) | ((v6090 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6062))))
  t143 = zext<?>(v6228)
  t144 = (v6229 << 0x3f)
  t145 = ((extract<0:0>((v6039 >> 0x3f)) == 0) ? v6039 : (v6039 & (v6039 - 0x8000000000000000)))
  t146 = (v6239 | v6231)
  t147 = -(v6241)
  t148 = (v6294 * v6296)
  t149 = (v6296 + v6286)
  t150 = (v6298 + v6286)
  t151 = (v6334 | v5369)
  t152 = (v6302 * v6352)
  t153 = (v6324 + v6359)
  t154 = (v6310 - v6359)
  t155 = (v6395 * v6397)
  t156 = (v6352 * v6397)
  t157 = (v6409 * v6403)
  t158 = (v6411 + v6399)
  t159 = (v6407 * v6397)
  t160 = (v6397 & 0xffffffffffffff00)
  t161 = (v6451 | v6444)
  t162 = (v6460 * v6453)
  t163 = (v6462 + v6423)
  t164 = (v6403 * v6393)
  t165 = (v6474 + v6466)
  t166 = zext<?>(v6576)
  t167 = zext<?>(v6581)
  t168 = (v6589 >> 0x15)
  t169 = zext<?>(v6598)
  t170 = zext<?>(v6601)
  t171 = concat(0x0, ((v6622 == 0) ? 0x1 : 0x0))
  t172 = concat(0x0, (((~(v6635) & ~(v6639)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v6643)
  t174 = zext<?>(v6648)
  t175 = (v6649 << 0x15)
  t176 = zext<?>(v6666)
  t177 = zext<?>(v6669)
  t178 = (v6670 | v6659)
  t179 = zext<?>(v6684)
  t180 = (v6574 >> 0x2a)
  t181 = zext<?>(v6699)
  t182 = zext<?>(v6702)
  t183 = concat(0x0, ((v6722 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v6726)
  t185 = zext<?>(v6729)
  t186 = zext<?>(v6737)
  t187 = zext<?>(v6740)
  t188 = zext<?>(v6748)
  t189 = concat(0x0, ((v6769 == 0) ? 0x1 : 0x0))
  t190 = zext<?>(v6773)
  t191 = zext<?>(v6789)
  t192 = concat(extract<63:8>(v6774), (((~(v6783) & ~(v6787)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6796)
  t194 = (v6677 & v6805)
  t195 = concat(0x0, ((((~(v6635) & ~(v6639)) == 1) ? 0x1 : 0x0) | (((~(v6783) & ~(v6787)) == 1) ? 0x1 : 0x0)))
  t196 = zext<?>(v6822)
  t197 = zext<?>(v6827)
  t198 = zext<?>(v6835)
  t199 = zext<?>(v6844)
  t200 = zext<?>(v6853)
  t201 = (v6845 << 0x2a)
  t202 = (v6807 | v6861)
  t203 = concat(0x0, (((v6722 == 1) ? 0x1 : 0x0) & ((v6622 == 0) ? 0x1 : 0x0)))
  t204 = concat(0x0, (((v6769 == 0) ? 0x1 : 0x0) | (((v6722 == 1) ? 0x1 : 0x0) & ((v6622 == 0) ? 0x1 : 0x0))))
  t205 = concat(0x0, ((v6894 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (((v6894 == 1) ? 0x1 : 0x0) & (((v6769 == 0) ? 0x1 : 0x0) | (((v6722 == 1) ? 0x1 : 0x0) & ((v6622 == 0) ? 0x1 : 0x0)))))
  t207 = concat(0x0, ((v6907 == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, (((v6907 == 1) ? 0x1 : 0x0) | (((v6894 == 1) ? 0x1 : 0x0) & (((v6769 == 0) ? 0x1 : 0x0) | (((v6722 == 1) ? 0x1 : 0x0) & ((v6622 == 0) ? 0x1 : 0x0))))))
  t209 = zext<?>(v6922)
  t210 = zext<?>(v6931)
  t211 = concat(0x0, ((v6945 == 1) ? 0x1 : 0x0))
  t212 = concat(extract<63:8>(v6823), (v6821 & ((v6945 == 1) ? 0x1 : 0x0)))
  t213 = concat(0x0, (((~(v6958) & ~(v6962)) == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, ((((~(v6958) & ~(v6962)) == 1) ? 0x1 : 0x0) | (v6821 & ((v6945 == 1) ? 0x1 : 0x0))))
  t215 = concat(0x0, (((((~(v6958) & ~(v6962)) == 1) ? 0x1 : 0x0) | (v6821 & ((v6945 == 1) ? 0x1 : 0x0))) ^ (((v6907 == 1) ? 0x1 : 0x0) | (((v6894 == 1) ? 0x1 : 0x0) & (((v6769 == 0) ? 0x1 : 0x0) | (((v6722 == 1) ? 0x1 : 0x0) & ((v6622 == 0) ? 0x1 : 0x0)))))))
  t216 = zext<?>(v7081)
  t217 = (v7082 << 0x3f)
  t218 = ((extract<0:0>((v6868 >> 0x3f)) == 0) ? v6868 : (v6868 & (v6868 - 0x8000000000000000)))
  t219 = (v7092 | v7084)
  t220 = (v7123 - v7094)
  t221 = (v7171 | v7149)
  t222 = (v7139 * v7178)
  t223 = (v7196 + v7115)
  t224 = (v7289 * v7291)
  t225 = (v7335 * v7291)
  t226 = (v7343 * v7291)
  t227 = (v7291 * v7341)
  t228 = -(v7369)
  t229 = (v7345 + v7373)
  t230 = (v7349 + v7373)
  t231 = (v7167 | v7397)
  t232 = (v7452 * v7397)
  t233 = (v7397 * v7381)
  t234 = (v7389 - v7475)
  t235 = (v7487 + v7479)
  t236 = (v7442 - v7460)
  t237 = (v7553 + v7545)
  t238 = (v7578 | v7149)
  t239 = (v7670 - v7663)
  t240 = (v7680 + v7672)
  t241 = (v7682 * v7178)
  t242 = (v7696 + v7690)
  t243 = (v7729 + v7369)
  t244 = (v7737 + v7475)
  t245 = (v7381 - v7475)
  t246 = (v7745 + v7527)
  t247 = (v7753 - v7527)
  t248 = -(v7783)
  t249 = (v7793 * v7795)
  t250 = (v7785 + v7795)
  t251 = (v7797 + v7785)
  t252 = (v7839 * v7801)
  t253 = (v7803 - v7841)
  t254 = (v7545 - v7563)
  t255 = (v7871 + v7863)
  t256 = (v7925 + v7841)
  t257 = (v7801 - v7841)
  t258 = (v7990 | v5387)
  t259 = (v7999 * v8001)
  t260 = (v7992 * v8009)
  t261 = (v8021 - v8017)
  t262 = (v8193 + v8185)
  t263 = (v8215 + v7460)
  t264 = (v8223 + v7563)
  t265 = (v8255 + v8247)
  t266 = (v8257 + v5336)
  t267 = (v8889 + v8870)
  t268 = (v8951 + v8932)
  t269 = zext<?>(v9075)
  t270 = zext<?>(v20193)
  t271 = zext<?>(v20198)
  t272 = zext<?>(v20207)
  t273 = zext<?>(v20222)
  t274 = zext<?>(v20231)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2056)
  t304 = extract<55:48>(v2056)
  t305 = extract<47:40>(v2056)
  t306 = extract<39:32>(v2056)
  t307 = extract<31:24>(v2056)
  t308 = extract<23:16>(v2056)
  t309 = extract<15:8>(v2056)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2055)
  t325 = extract<55:48>(v2055)
  t326 = extract<47:40>(v2055)
  t327 = extract<39:32>(v2055)
  t328 = extract<31:24>(v2055)
  t329 = extract<23:16>(v2055)
  t330 = extract<15:8>(v2055)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v2403)
  t339 = extract<55:48>(v2403)
  t340 = extract<47:40>(v2403)
  t341 = extract<39:32>(v2403)
  t342 = extract<31:24>(v2403)
  t343 = extract<23:16>(v2403)
  t344 = extract<15:8>(v2403)
  t345 = extract<63:56>(v2059)
  t346 = extract<55:48>(v2059)
  t347 = extract<47:40>(v2059)
  t348 = extract<39:32>(v2059)
  t349 = extract<31:24>(v2059)
  t350 = extract<23:16>(v2059)
  t351 = extract<15:8>(v2059)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<63:56>(v2972)
  t360 = extract<55:48>(v2972)
  t361 = extract<47:40>(v2972)
  t362 = extract<39:32>(v2972)
  t363 = extract<31:24>(v2972)
  t364 = extract<23:16>(v2972)
  t365 = extract<15:8>(v2972)
  t366 = extract<63:56>(v3042)
  t367 = extract<55:48>(v3042)
  t368 = extract<47:40>(v3042)
  t369 = extract<39:32>(v3042)
  t370 = extract<31:24>(v3042)
  t371 = extract<23:16>(v3042)
  t372 = extract<15:8>(v3042)
  t373 = extract<63:56>(v3096)
  t374 = extract<55:48>(v3096)
  t375 = extract<47:40>(v3096)
  t376 = extract<39:32>(v3096)
  t377 = extract<31:24>(v3096)
  t378 = extract<23:16>(v3096)
  t379 = extract<15:8>(v3096)
  t380 = extract<63:56>(v3109)
  t381 = extract<55:48>(v3109)
  t382 = extract<47:40>(v3109)
  t383 = extract<39:32>(v3109)
  t384 = extract<31:24>(v3109)
  t385 = extract<23:16>(v3109)
  t386 = extract<15:8>(v3109)
  t387 = extract<63:56>(v3135)
  t388 = extract<55:48>(v3135)
  t389 = extract<47:40>(v3135)
  t390 = extract<39:32>(v3135)
  t391 = extract<31:24>(v3135)
  t392 = extract<23:16>(v3135)
  t393 = extract<15:8>(v3135)
  t394 = extract<63:56>(v3148)
  t395 = extract<55:48>(v3148)
  t396 = extract<47:40>(v3148)
  t397 = extract<39:32>(v3148)
  t398 = extract<31:24>(v3148)
  t399 = extract<23:16>(v3148)
  t400 = extract<15:8>(v3148)
  t401 = extract<63:56>(v3161)
  t402 = extract<55:48>(v3161)
  t403 = extract<47:40>(v3161)
  t404 = extract<39:32>(v3161)
  t405 = extract<31:24>(v3161)
  t406 = extract<23:16>(v3161)
  t407 = extract<15:8>(v3161)
  t408 = extract<63:56>(v3174)
  t409 = extract<55:48>(v3174)
  t410 = extract<47:40>(v3174)
  t411 = extract<39:32>(v3174)
  t412 = extract<31:24>(v3174)
  t413 = extract<23:16>(v3174)
  t414 = extract<15:8>(v3174)
  t415 = extract<63:56>(v3068)
  t416 = extract<55:48>(v3068)
  t417 = extract<47:40>(v3068)
  t418 = extract<39:32>(v3068)
  t419 = extract<31:24>(v3068)
  t420 = extract<23:16>(v3068)
  t421 = extract<15:8>(v3068)
  t422 = extract<63:56>(v3487)
  t423 = extract<55:48>(v3487)
  t424 = extract<47:40>(v3487)
  t425 = extract<39:32>(v3487)
  t426 = extract<31:24>(v3487)
  t427 = extract<23:16>(v3487)
  t428 = extract<15:8>(v3487)
  t429 = (extract<31:0>(v4225) & 0x1)
  t430 = extract<63:56>(v4279)
  t431 = extract<55:48>(v4279)
  t432 = extract<47:40>(v4279)
  t433 = extract<39:32>(v4279)
  t434 = extract<31:24>(v4278)
  t435 = extract<23:16>(v4278)
  t436 = extract<15:8>(v4278)
  t437 = extract<63:56>(v5336)
  t438 = extract<55:48>(v5336)
  t439 = extract<47:40>(v5336)
  t440 = extract<39:32>(v5336)
  t441 = extract<31:24>(v5336)
  t442 = extract<23:16>(v5336)
  t443 = extract<15:8>(v5336)
  t444 = extract<63:56>(v5496)
  t445 = extract<55:48>(v5496)
  t446 = extract<47:40>(v5496)
  t447 = extract<39:32>(v5496)
  t448 = extract<31:24>(v5496)
  t449 = extract<23:16>(v5496)
  t450 = extract<15:8>(v5496)
  t451 = extract<31:0>(v5625)
  t452 = (v5627 & 0x2aefc)
  t453 = (v5630 + v5630)
  t454 = extract<31:0>((v5625 + v5647))
  t455 = (v5649 & 0x1fffff)
  t456 = -(v5638)
  t457 = extract<31:0>((v5625 + v5663))
  t458 = (v5671 + 0x12aefc)
  t459 = (v5674 & 0x1fffff)
  t460 = (extract<31:0>(v5702) & 0x1fdcfb)
  t461 = (v5654 - 0x12aefc)
  t462 = (v5683 - v5654)
  t463 = (extract<31:0>(v5693) + extract<31:0>(v5732))
  t464 = extract<31:0>(v5732)
  t465 = extract<31:0>((v5752 + v5770))
  t466 = (v5772 - v5709)
  t467 = (v5777 - extract<31:0>(v5749))
  t468 = (v5772 & 0x1fffff)
  t469 = (v5786 & 0x1fffff)
  t470 = (extract<31:0>(v5840) & 0x134161)
  t471 = (v5751 & 0x1fffff)
  t472 = extract<31:0>(v5869)
  t473 = (v5871 & v5760)
  t474 = (v5813 - 0x1fee7d)
  t475 = (v5874 | extract<31:0>(v5897))
  t476 = extract<31:0>(v5749)
  t477 = (((~(v5743) & ~(v5747)) == 1) ? 0x1 : 0x0)
  t478 = (v5709 + extract<31:0>(v5749))
  t479 = -(v5917)
  t480 = (v5926 & 0x1fffff)
  t481 = extract<31:0>(v5949)
  t482 = (v5951 & v5907)
  t483 = (v5821 - v5813)
  t484 = (v5899 + extract<31:0>(v5831))
  t485 = (v5954 | extract<31:0>(v5977))
  t486 = extract<31:0>((v5980 + v5996))
  t487 = (v5998 - v5847)
  t488 = (v6003 - v5988)
  t489 = (extract<31:0>(v6055) ^ extract<31:0>(v6048))
  t490 = (v5998 & 0x1fffff)
  t491 = (v6012 & 0x1fffff)
  t492 = (v6072 - 0x19a0b0)
  t493 = (v5979 & 0x1fffff)
  t494 = (v5988 + v5847)
  t495 = -(v6156)
  t496 = (v6165 & 0x1fffff)
  t497 = (v6080 - v6072)
  t498 = (((((~(v6192) & ~(v6196)) == 1) ? 0x1 : 0x0) | (((v6179 == 1) ? 0x1 : 0x0) & ((((~(v5971) & ~(v5975)) == 1) ? 0x1 : 0x0) | (((v5947 == 1) ? 0x1 : 0x0) & v5914)))) ^ (((((v6117 == 1) ? 0x1 : 0x0) & (((v5891 == 1) ? 0x1 : 0x0) | (((v5867 == 1) ? 0x1 : 0x0) & v5767))) | ((v6090 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6062)))
  t499 = zext<?>(v6227)
  t500 = extract<63:56>(v6241)
  t501 = extract<55:48>(v6241)
  t502 = extract<47:40>(v6241)
  t503 = extract<39:32>(v6241)
  t504 = extract<31:24>(v6241)
  t505 = extract<23:16>(v6241)
  t506 = extract<15:8>(v6241)
  t507 = extract<63:56>(v6334)
  t508 = extract<55:48>(v6334)
  t509 = extract<47:40>(v6334)
  t510 = extract<39:32>(v6334)
  t511 = extract<31:0>(v6574)
  t512 = (v6576 & 0x1fffff)
  t513 = extract<31:0>((0xffffffffffffffff + v6574))
  t514 = (v6598 & 0x1fffff)
  t515 = (v6601 - 0x1fffff)
  t516 = (v6581 - v6601)
  t517 = extract<31:0>((v6624 + v6591))
  t518 = (v6643 - extract<31:0>(v6641))
  t519 = (v6666 & 0x1fffff)
  t520 = (v6648 & 0x1fffff)
  t521 = extract<31:0>(v6692)
  t522 = (v6699 | 0x3f)
  t523 = (v6643 & 0x1fffff)
  t524 = extract<31:0>(v6724)
  t525 = (v6726 & extract<31:0>(v6624))
  t526 = (v6737 - 0x1)
  t527 = (v6740 & 0x1fffff)
  t528 = (v6748 - 0x1fffff)
  t529 = (v6729 | extract<31:0>(v6771))
  t530 = (v6684 - v6748)
  t531 = extract<31:0>((0x3f + (v6774 + v6692)))
  t532 = (v6773 + extract<31:0>(v6692))
  t533 = ((((~(v6635) & ~(v6639)) == 1) ? 0x1 : 0x0) | (((~(v6783) & ~(v6787)) == 1) ? 0x1 : 0x0))
  t534 = zext<?>(v6821)
  t535 = (v6789 & 0x1fffff)
  t536 = (v6789 - v6702)
  t537 = (v6835 - v6822)
  t538 = (0x1fffff & v6844)
  t539 = (v6796 & 0x1fffff)
  t540 = (v6827 - 0x3f)
  t541 = (v6702 + v6822)
  t542 = -(v6922)
  t543 = (v6931 & 0x1fffc1)
  t544 = (v6853 - v6827)
  t545 = extract<63:56>(v6966)
  t546 = extract<55:48>(v6966)
  t547 = extract<47:40>(v6966)
  t548 = extract<39:32>(v6966)
  t549 = extract<31:24>(v6966)
  t550 = extract<23:16>(v6966)
  t551 = extract<15:8>(v6966)
  t552 = extract<63:56>(v6979)
  t553 = extract<55:48>(v6979)
  t554 = extract<47:40>(v6979)
  t555 = extract<39:32>(v6979)
  t556 = extract<31:24>(v6979)
  t557 = extract<23:16>(v6979)
  t558 = extract<15:8>(v6979)
  t559 = extract<63:56>(v6385)
  t560 = extract<55:48>(v6385)
  t561 = extract<47:40>(v6385)
  t562 = extract<39:32>(v6385)
  t563 = extract<31:24>(v6385)
  t564 = extract<23:16>(v6385)
  t565 = extract<15:8>(v6385)
  t566 = extract<63:56>(v6490)
  t567 = extract<55:48>(v6490)
  t568 = extract<47:40>(v6490)
  t569 = extract<39:32>(v6490)
  t570 = extract<31:24>(v6490)
  t571 = extract<23:16>(v6490)
  t572 = extract<15:8>(v6490)
  t573 = (((((~(v6958) & ~(v6962)) == 1) ? 0x1 : 0x0) | (v6821 & ((v6945 == 1) ? 0x1 : 0x0))) ^ (((v6907 == 1) ? 0x1 : 0x0) | (((v6894 == 1) ? 0x1 : 0x0) & (((v6769 == 0) ? 0x1 : 0x0) | (((v6722 == 1) ? 0x1 : 0x0) & ((v6622 == 0) ? 0x1 : 0x0))))))
  t574 = zext<?>(v7080)
  t575 = extract<63:56>(v7149)
  t576 = extract<55:48>(v7149)
  t577 = extract<47:40>(v7149)
  t578 = extract<39:32>(v7149)
  t579 = extract<63:56>(v7178)
  t580 = extract<55:48>(v7178)
  t581 = extract<47:40>(v7178)
  t582 = extract<39:32>(v7178)
  t583 = extract<31:24>(v7178)
  t584 = extract<23:16>(v7178)
  t585 = extract<15:8>(v7178)
  t586 = extract<63:56>(v7200)
  t587 = extract<55:48>(v7200)
  t588 = extract<47:40>(v7200)
  t589 = extract<39:32>(v7200)
  t590 = extract<31:24>(v7200)
  t591 = extract<23:16>(v7200)
  t592 = extract<15:8>(v7200)
  t593 = extract<63:56>(v7293)
  t594 = extract<55:48>(v7293)
  t595 = extract<47:40>(v7293)
  t596 = extract<39:32>(v7293)
  t597 = extract<31:24>(v7293)
  t598 = extract<23:16>(v7293)
  t599 = extract<15:8>(v7293)
  t600 = extract<63:56>(v7399)
  t601 = extract<55:48>(v7399)
  t602 = extract<47:40>(v7399)
  t603 = extract<39:32>(v7399)
  t604 = extract<31:24>(v7399)
  t605 = extract<23:16>(v7399)
  t606 = extract<15:8>(v7399)
  t607 = extract<63:56>(v7460)
  t608 = extract<55:48>(v7460)
  t609 = extract<47:40>(v7460)
  t610 = extract<39:32>(v7460)
  t611 = extract<31:24>(v7460)
  t612 = extract<23:16>(v7460)
  t613 = extract<15:8>(v7460)
  t614 = extract<63:56>(v7563)
  t615 = extract<55:48>(v7563)
  t616 = extract<47:40>(v7563)
  t617 = extract<39:32>(v7563)
  t618 = extract<31:24>(v7563)
  t619 = extract<23:16>(v7563)
  t620 = extract<15:8>(v7563)
  t621 = extract<63:56>(v7704)
  t622 = extract<55:48>(v7704)
  t623 = extract<47:40>(v7704)
  t624 = extract<39:32>(v7704)
  t625 = extract<31:24>(v7704)
  t626 = extract<23:16>(v7704)
  t627 = extract<15:8>(v7704)
  t628 = extract<63:56>(v7898)
  t629 = extract<55:48>(v7898)
  t630 = extract<47:40>(v7898)
  t631 = extract<39:32>(v7898)
  t632 = extract<31:24>(v7898)
  t633 = extract<23:16>(v7898)
  t634 = extract<15:8>(v7898)
  t635 = extract<63:56>(v7969)
  t636 = extract<55:48>(v7969)
  t637 = extract<47:40>(v7969)
  t638 = extract<39:32>(v7969)
  t639 = extract<31:24>(v7969)
  t640 = extract<23:16>(v7969)
  t641 = extract<15:8>(v7969)
  t642 = extract<63:56>(v8049)
  t643 = extract<55:48>(v8049)
  t644 = extract<47:40>(v8049)
  t645 = extract<39:32>(v8049)
  t646 = extract<31:24>(v8049)
  t647 = extract<23:16>(v8049)
  t648 = extract<15:8>(v8049)
  t649 = extract<63:56>(v8281)
  t650 = extract<55:48>(v8281)
  t651 = extract<47:40>(v8281)
  t652 = extract<39:32>(v8281)
  t653 = extract<31:24>(v8281)
  t654 = extract<23:16>(v8281)
  t655 = extract<15:8>(v8281)
  t656 = extract<63:56>(v8891)
  t657 = extract<55:48>(v8891)
  t658 = extract<47:40>(v8891)
  t659 = extract<39:32>(v8891)
  t660 = extract<31:24>(v8891)
  t661 = extract<23:16>(v8891)
  t662 = extract<15:8>(v8891)
  t663 = extract<63:56>(v8953)
  t664 = extract<55:48>(v8953)
  t665 = extract<47:40>(v8953)
  t666 = extract<39:32>(v8953)
  t667 = extract<31:24>(v8953)
  t668 = extract<23:16>(v8953)
  t669 = extract<15:8>(v8953)
  t670 = extract<63:56>(v9023)
  t671 = extract<55:48>(v9023)
  t672 = extract<47:40>(v9023)
  t673 = extract<39:32>(v9023)
  t674 = extract<31:24>(v9023)
  t675 = extract<23:16>(v9023)
  t676 = extract<15:8>(v9023)
  t677 = extract<63:56>(v9036)
  t678 = extract<55:48>(v9036)
  t679 = extract<47:40>(v9036)
  t680 = extract<39:32>(v9036)
  t681 = extract<31:24>(v9036)
  t682 = extract<23:16>(v9036)
  t683 = extract<15:8>(v9036)
  t684 = extract<63:56>(v9049)
  t685 = extract<55:48>(v9049)
  t686 = extract<47:40>(v9049)
  t687 = extract<39:32>(v9049)
  t688 = extract<31:24>(v9049)
  t689 = extract<23:16>(v9049)
  t690 = extract<15:8>(v9049)
  t691 = extract<63:56>(v9062)
  t692 = extract<55:48>(v9062)
  t693 = extract<47:40>(v9062)
  t694 = extract<39:32>(v9062)
  t695 = extract<31:24>(v9062)
  t696 = extract<23:16>(v9062)
  t697 = extract<15:8>(v9062)
  t698 = extract<31:0>(v7969)
  t699 = extract<63:56>(v9076)
  t700 = extract<55:48>(v9076)
  t701 = extract<47:40>(v9076)
  t702 = extract<39:32>(v9076)
  t703 = extract<63:56>(v9115)
  t704 = extract<55:48>(v9115)
  t705 = extract<47:40>(v9115)
  t706 = extract<39:32>(v9115)
  t707 = extract<31:24>(v9115)
  t708 = extract<23:16>(v9115)
  t709 = extract<15:8>(v9115)
  t710 = (extract<31:0>(v9062) * 0x201008cb)
  t711 = (v20193 - 0xfee78f5b)
  t712 = (v20198 + 0x598b8f13)
  t713 = (0xfee78f5b + v20207)
  t714 = (v20222 + 0xa67470ed)
  t715 = extract<31:24>(v20231)
  t716 = extract<23:16>(v20231)
  t717 = extract<15:8>(v20231)
  t718 = extract<7:0>(v20231)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425325fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141180b66: mov rbp, rsp
    rbp = v2770;

    // 0x141180b70: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141180b7b: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141180b83: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141180b8b: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141180bdb: mov rsi, rdi
    rsi = v2805;

    // 0x141180bf1: imul r10, r9
    r10 = v2899;

    // 0x141180c02: setb r15b
    r15 = t1;

    // 0x141180c1f: mov rsi, rax
    rsi = v2942;

    // 0x141180c35: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141180c4d: imul r11, rbx
    r11 = v2964;

    // 0x141180c61: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141180c76: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x141180c93: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141180c9f: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141180cae: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141180cba: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141180cc9: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141180cd8: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141180ce7: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141180d1b: mov rdi, rax
    rdi = v2942;

    // 0x141180d2e: imul r10, r9
    r10 = v3231;

    // 0x141180d52: mov rsi, rax
    rsi = v2942;

    // 0x141180d55: sub rsi, rdx
    rsi = v3278;

    // 0x141180d5d: imul rcx, rsi
    rcx = v3280;

    // 0x141180d71: mov rdx, r13
    rdx = v3068;

    // 0x141180d78: sub rax, r13
    rax = t2;

    // 0x141180d91: or r15b, sil
    r15 = t1;

    // 0x141180d98: mov rsi, rcx
    rsi = v3387;

    // 0x141180db0: sub rax, rdi
    rax = t3;

    // 0x141180dbd: add r14, rax
    r14 = t4;

    // 0x141180dce: mov rbx, qword ptr [rbp - 8]
    rbx = v3055;

    // 0x141180dd2: mov rsi, rbx
    rsi = v3439;

    // 0x141180ddc: mov rcx, rsi
    rcx = v3450;

    // 0x141180de3: mov r13, rsi
    r13 = v3450;

    // 0x141180ded: add rdi, rdx
    rdi = t5;

    // 0x141180df0: add rdi, r14
    rdi = v3479;

    // 0x141180e08: mov r14, rbx
    r14 = v3439;

    // 0x141180e12: mov rcx, r14
    rcx = v3528;

    // 0x141180e19: mov rdx, r14
    rdx = v3528;

    // 0x141180e2d: mov r15, rbx
    r15 = v3439;

    // 0x141180e37: mov rcx, r15
    rcx = v3568;

    // 0x141180e45: mov r12, r15
    r12 = v3568;

    // 0x141180e77: mov rsi, rbx
    rsi = v3439;

    // 0x141180e81: mov rcx, rsi
    rcx = v3657;

    // 0x141180e88: mov r14, rsi
    r14 = v3657;

    // 0x141180eff: mov rdx, rbx
    rdx = v3439;

    // 0x141180f09: mov rcx, rdx
    rcx = v3827;

    // 0x141180f10: mov r15, rdx
    r15 = v3827;

    // 0x141180f3c: mov r8, rax
    r8 = v3888;

    // 0x141180f4d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3096;

    // 0x141180f51: mov rax, rdi
    rax = v3910;

    // 0x141180f54: xor rax, r15
    rax = t6;

    // 0x141180f57: imul rax, r15
    rax = t7;

    // 0x141180f5b: mov rcx, rax
    rcx = v3921;

    // 0x141180f5e: shr rcx, 0x3c
    rcx = t8;

    // 0x141180f62: mov r12, rax
    r12 = v3921;

    // 0x141180f65: shr r12, 0x20
    r12 = t9;

    // 0x141180f69: shr r12, cl
    r12 = t10;

    // 0x141180f76: mov r13, rdi
    r13 = v3910;

    // 0x141180f79: xor r13, rsi
    r13 = t11;

    // 0x141180f7c: imul r13, rsi
    r13 = t12;

    // 0x141180f80: mov rcx, r13
    rcx = v3961;

    // 0x141180f83: shr rcx, 0x3c
    rcx = t13;

    // 0x141180f87: mov rdx, r13
    rdx = v3961;

    // 0x141180f8a: shr rdx, 0x20
    rdx = t14;

    // 0x141180f8e: shr rdx, cl
    rdx = t15;

    // 0x141180f91: xor r12, rax
    r12 = t16;

    // 0x141180f94: imul r12, r15
    r12 = t17;

    // 0x141180f98: xor rdx, r13
    rdx = t18;

    // 0x141180f9b: imul rdx, rsi
    rdx = t19;

    // 0x141180f9f: xor r12, rdx
    r12 = t20;

    // 0x141180fac: xor r15, r12
    r15 = t21;

    // 0x141180fb9: mov rsi, rdi
    rsi = v3910;

    // 0x141180fbc: xor rsi, rax
    rsi = t22;

    // 0x141180fbf: imul rsi, rax
    rsi = t23;

    // 0x141180fc3: mov rcx, rsi
    rcx = v4039;

    // 0x141180fc6: shr rcx, 0x3c
    rcx = t24;

    // 0x141180fca: mov r13, rsi
    r13 = v4039;

    // 0x141180fcd: shr r13, 0x20
    r13 = t25;

    // 0x141180fd1: shr r13, cl
    r13 = t26;

    // 0x141180fd4: xor r13, rsi
    r13 = t27;

    // 0x141180fd7: imul r13, rax
    r13 = t28;

    // 0x141180fdb: xor r13, rdx
    r13 = t29;

    // 0x141180fe8: xor r12, r13
    r12 = t30;

    // 0x141180ff5: mov rsi, rdi
    rsi = v3910;

    // 0x141180ff8: xor rsi, rax
    rsi = t31;

    // 0x141180ffb: imul rsi, rax
    rsi = t32;

    // 0x141180fff: mov rcx, rsi
    rcx = v4106;

    // 0x141181002: shr rcx, 0x3c
    rcx = t33;

    // 0x141181006: mov r13, rsi
    r13 = v4106;

    // 0x141181009: shr r13, 0x20
    r13 = t34;

    // 0x14118100d: shr r13, cl
    r13 = t35;

    // 0x141181010: or r12, r15
    r12 = t36;

    // 0x141181013: xor r13, rsi
    r13 = t37;

    // 0x141181016: imul r13, rax
    r13 = t38;

    // 0x14118101a: xor r13, rdx
    r13 = t39;

    // 0x141181027: xor rax, r13
    rax = t40;

    // 0x14118102e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2809;

    // 0x141181048: sub r15, r14
    r15 = v4195;

    // 0x14118104b: imul r15, rcx
    r15 = v4197;

    // 0x141181051: or rax, r12
    rax = t41;

    // 0x141181054: sete cl
    rcx = t42;

    // 0x141181057: mov r8, rcx
    r8 = v4223;

    // 0x141181064: xor rdi, rax
    rdi = t43;

    // 0x141181067: imul rdi, rax
    rdi = t44;

    // 0x14118106b: mov rcx, rdi
    rcx = v4236;

    // 0x14118106e: shr rcx, 0x3c
    rcx = t45;

    // 0x141181072: mov r12, rdi
    r12 = v4236;

    // 0x141181075: shr r12, 0x20
    r12 = t46;

    // 0x141181079: shr r12, cl
    r12 = t47;

    // 0x14118108a: and r8d, r9d
    r8 = t48;

    // 0x141181091: xor r12, rdi
    r12 = t49;

    // 0x141181094: imul r12, rax
    r12 = t50;

    // 0x141181098: xor r12, rdx
    r12 = t51;

    // 0x14118109b: add r15, r14
    r15 = v4205;

    // 0x14118109e: sub r12, r15
    r12 = t52;

    // 0x1411810ab: add r13, r12
    r13 = t53;

    // 0x1411810ae: imul r13, r8
    r13 = t54;

    // 0x1411810b2: add r13, r15
    r13 = t55;

    // 0x1411810bf: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3122;

    // 0x1411810c3: mov rax, rsi
    rax = v4355;

    // 0x1411810c6: xor rax, r14
    rax = v4353;

    // 0x1411810cd: mov rcx, rax
    rcx = v4366;

    // 0x1411810d4: mov r10, rax
    r10 = v4366;

    // 0x1411810eb: mov rdx, rsi
    rdx = v4355;

    // 0x1411810ee: xor rdx, rax
    rdx = v4402;

    // 0x1411810f5: mov rcx, rdx
    rcx = v4413;

    // 0x1411810fc: mov r11, rdx
    r11 = v4413;

    // 0x14118111e: mov rdx, rsi
    rdx = v4355;

    // 0x141181121: mov r8, rsi
    r8 = v4355;

    // 0x141181124: xor rdx, rax
    rdx = v4464;

    // 0x14118112b: mov rcx, rdx
    rcx = v4477;

    // 0x141181132: mov rsi, rdx
    rsi = v4477;

    // 0x141181160: mov r9, qword ptr [rbp - 0x68]
    r9 = v2940;

    // 0x141181169: mov r10, rbx
    r10 = v4173;

    // 0x141181176: sub r12, r13
    r12 = t56;

    // 0x141181183: imul r12, rdx
    r12 = v4557;

    // 0x14118118a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3189;

    // 0x141181191: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3297;

    // 0x1411811a8: mov rsi, r8
    rsi = v4468;

    // 0x1411811ab: xor rsi, rdx
    rsi = v4601;

    // 0x1411811b2: mov rcx, rsi
    rcx = v4612;

    // 0x1411811b9: mov r14, rsi
    r14 = v4612;

    // 0x1411811c3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3068;

    // 0x1411811c7: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3391;

    // 0x1411811f9: mov r15, rcx
    r15 = v4693;

    // 0x141181206: mov rdx, r8
    rdx = v4468;

    // 0x141181209: xor rdx, rax
    rdx = v4702;

    // 0x141181210: mov rcx, rdx
    rcx = v4713;

    // 0x141181217: mov rsi, rdx
    rsi = v4713;

    // 0x141181232: mov rcx, rsi
    rcx = v4753;

    // 0x141181235: sub rcx, r13
    rcx = t57;

    // 0x141181238: sub rcx, r12
    rcx = t58;

    // 0x141181245: add r9, rcx
    r9 = t59;

    // 0x141181252: mov rax, qword ptr [rbp - 8]
    rax = v3055;

    // 0x141181256: mov rdx, rax
    rdx = v4801;

    // 0x141181260: mov rcx, rdx
    rcx = v4812;

    // 0x141181267: mov rdi, rdx
    rdi = v4812;

    // 0x14118127e: mov r11, rax
    r11 = v4801;

    // 0x141181288: mov rcx, r11
    rcx = v4859;

    // 0x14118128f: mov rsi, r11
    rsi = v4859;

    // 0x1411812b1: mov r8, rax
    r8 = v4801;

    // 0x1411812bb: mov rcx, r8
    rcx = v4921;

    // 0x1411812c2: mov r14, r8
    r14 = v4921;

    // 0x1411812fd: mov rdi, rax
    rdi = v4801;

    // 0x141181307: mov rcx, rdi
    rcx = v5004;

    // 0x14118130e: mov r8, rdi
    r8 = v5004;

    // 0x14118133f: lea rdi, [r12 + r9]
    rdi = v4578;

    // 0x141181343: add rdi, r13
    rdi = t60;

    // 0x141181350: sub r8, rdi
    r8 = t61;

    // 0x14118135a: mov r14, rdx
    r14 = v5106;

    // 0x14118137c: mov rcx, rax
    rcx = v5150;

    // 0x141181383: mov r11, rax
    r11 = v5150;

    // 0x14118139e: mov rcx, r11
    rcx = v5190;

    // 0x1411813a1: sub rcx, r13
    rcx = t62;

    // 0x1411813a4: sub rcx, r12
    rcx = t63;

    // 0x1411813a7: sub rcx, r9
    rcx = v5218;

    // 0x1411813aa: sub rcx, r8
    rcx = v5226;

    // 0x1411813b7: add rax, rcx
    rax = t64;

    // 0x1411813ba: add rdi, qword ptr [rbp - 0xd0]
    rdi = t65;

    // 0x1411813c1: add rdi, r8
    rdi = v5252;

    // 0x1411813ce: add rcx, rdi
    rcx = t66;

    // 0x1411813d1: mov r8, rcx
    r8 = v5270;

    // 0x1411813d9: mov r9, rcx
    r9 = v5282;

    // 0x1411813dc: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2809;

    // 0x1411813e8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2972;

    // 0x1411813ec: mov rdx, rdi
    rdx = v5310;

    // 0x1411813ef: shr rdx, cl
    rdx = t67;

    // 0x1411813fa: add r8, rax
    r8 = v5278;

    // 0x141181401: mov rcx, rdi
    rcx = v5310;

    // 0x141181404: mov r8, rdi
    r8 = v5310;

    // 0x141181407: sub rcx, rdx
    rcx = t68;

    // 0x14118140a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4177;

    // 0x14118141c: or rdi, qword ptr [rbp - 0x30]
    rdi = v5369;

    // 0x141181427: mov rax, qword ptr [rbp - 0x18]
    rax = v4279;

    // 0x14118142b: or rax, rdi
    rax = t69;

    // 0x14118142e: imul rax, rcx
    rax = t70;

    // 0x141181432: add rax, rdx
    rax = t71;

    // 0x14118143f: imul rcx, r8
    rcx = t72;

    // 0x141181443: sub rcx, rax
    rcx = t73;

    // 0x141181454: imul rdx, r8
    rdx = t74;

    // 0x141181458: sub rdx, rax
    rdx = t75;

    // 0x14118145b: add rax, rcx
    rax = v5418;

    // 0x14118145e: sub rdx, rcx
    rdx = v5450;

    // 0x141181461: or r9, r14
    r9 = v5112;

    // 0x14118146c: add rdx, rax
    rdx = v5458;

    // 0x14118147c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2993;

    // 0x141181483: mov rax, rsi
    rax = v5529;

    // 0x1411814ac: mov r8, qword ptr [rbp - 0x20]
    r8 = v3029;

    // 0x1411814b8: add rdi, rdx
    rdi = v5557;

    // 0x1411814bb: add rdi, rcx
    rdi = v5550;

    // 0x1411814be: add rax, rsi
    rax = v5529;

    // 0x1411814cf: mov r15, qword ptr [rbp - 0x28]
    r15 = v3096;

    // 0x1411814d3: mov eax, r15d
    rax = t76;

    // 0x1411814d6: and eax, 0x2aefc
    rax = t77;

    // 0x1411814db: add eax, eax
    rax = t78;

    // 0x1411814e2: lea edx, [r15 + rcx]
    rdx = t79;

    // 0x1411814eb: and edx, esi
    rdx = t80;

    // 0x1411814ed: neg eax
    rax = t81;

    // 0x1411814ef: lea r9d, [r15 + rax]
    r9 = t82;

    // 0x1411814f3: add r9d, 0x12aefc
    r9 = t83;

    // 0x1411814fa: and r9d, esi
    r9 = t84;

    // 0x1411814fd: mov rax, r15
    rax = v5625;

    // 0x141181500: shr rax, 0x15
    rax = t85;

    // 0x141181504: mov r10, r15
    r10 = v5625;

    // 0x141181507: shr r10, 0x14
    r10 = t86;

    // 0x14118150b: and r10d, 0x1fdcfb
    r10 = t87;

    // 0x141181516: setb sil
    rsi = t88;

    // 0x141181520: seta r14b
    r14 = t89;

    // 0x141181524: add eax, esi
    rax = t90;

    // 0x141181526: mov ebx, esi
    rbx = t91;

    // 0x141181530: lea esi, [rax + rdx]
    rsi = t92;

    // 0x141181533: mov edi, esi
    rdi = t92;

    // 0x141181535: sub esi, r10d
    rsi = t93;

    // 0x141181538: sub esi, r14d
    rsi = t94;

    // 0x14118153b: mov r11d, esi
    r11 = t94;

    // 0x14118153e: shl rsi, 0x15
    rsi = t95;

    // 0x141181542: or r9, rsi
    r9 = t96;

    // 0x14118154a: and edi, ecx
    rdi = t97;

    // 0x14118154c: and r11d, ecx
    r11 = t98;

    // 0x14118154f: mov r8, r15
    r8 = v5625;

    // 0x141181552: shr r8, 0x2a
    r8 = t99;

    // 0x141181556: mov r12, r15
    r12 = v5625;

    // 0x141181559: shr r12, 0x29
    r12 = t100;

    // 0x14118155d: and r12d, 0x134161
    r12 = t101;

    // 0x14118156b: sete sil
    rsi = t102;

    // 0x14118156f: mov ecx, esi
    rcx = t103;

    // 0x141181571: and ecx, ebx
    rcx = t104;

    // 0x141181577: setb bl
    rbx = t105;

    // 0x14118157a: or ecx, ebx
    rcx = t106;

    // 0x14118157c: mov eax, r14d
    rax = t107;

    // 0x141181586: add r10d, r14d
    r10 = t108;

    // 0x141181589: neg r10d
    r10 = t109;

    // 0x141181595: sete dl
    rdx = t110;

    // 0x141181598: mov r14d, edx
    r14 = t111;

    // 0x14118159b: and r14d, eax
    r14 = t112;

    // 0x1411815a4: seta r10b
    r10 = t113;

    // 0x1411815a8: add ecx, r8d
    rcx = t114;

    // 0x1411815ab: or r14d, r10d
    r14 = t115;

    // 0x1411815b4: lea eax, [rcx + r11]
    rax = t116;

    // 0x1411815b8: mov edi, eax
    rdi = t116;

    // 0x1411815ba: sub eax, r12d
    rax = t117;

    // 0x1411815bd: sub eax, r14d
    rax = t118;

    // 0x1411815c0: mov r13d, eax
    r13 = t118;

    // 0x1411815c3: shl rax, 0x2a
    rax = t119;

    // 0x1411815d1: and r9, r8
    r9 = t120;

    // 0x1411815d4: or r9, rax
    r9 = t121;

    // 0x1411815d7: mov rax, r15
    rax = v5625;

    // 0x1411815da: shr rax, 0x3e
    rax = t122;

    // 0x1411815de: shr r15, 0x3f
    r15 = t123;

    // 0x1411815e2: xor r15d, eax
    r15 = t124;

    // 0x1411815ea: and edi, eax
    rdi = t125;

    // 0x1411815ec: and r13d, eax
    r13 = t126;

    // 0x1411815f2: setb r11b
    r11 = t127;

    // 0x1411815f6: and sil, byte ptr [rbp - 0x20]
    rsi = t128;

    // 0x1411815fa: or bl, sil
    rbx = t129;

    // 0x141181603: sete al
    rax = t130;

    // 0x141181606: and al, bl
    rax = t131;

    // 0x141181608: or al, r11b
    rax = t132;

    // 0x14118160b: xor al, r15b
    rax = t133;

    // 0x14118160e: and dl, byte ptr [rbp - 0xb4]
    rdx = t134;

    // 0x141181614: or r10b, dl
    r10 = t135;

    // 0x141181617: add r14d, r12d
    r14 = t136;

    // 0x14118161a: neg r14d
    r14 = t137;

    // 0x141181624: sete cl
    rcx = t138;

    // 0x141181627: and cl, r10b
    rcx = t139;

    // 0x14118162d: seta dl
    rdx = t140;

    // 0x14118163a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3487;

    // 0x141181647: or dl, cl
    rdx = t141;

    // 0x141181649: xor dl, al
    rdx = t142;

    // 0x14118164b: movzx eax, dl
    rax = t143;

    // 0x14118164e: shl rax, 0x3f
    rax = t144;

    // 0x141181652: btr r9, 0x3f
    r9 = t145;

    // 0x141181657: or r9, rax
    r9 = t146;

    // 0x14118165a: mov rax, r9
    rax = v6241;

    // 0x141181666: mov rcx, rax
    rcx = v6261;

    // 0x141181677: mov rdx, rcx
    rdx = v6265;

    // 0x14118167e: sub rax, r9
    rax = t147;

    // 0x14118168b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3042;

    // 0x141181692: imul r13, rcx
    r13 = t148;

    // 0x141181696: add rcx, rax
    rcx = t149;

    // 0x141181699: add r13, rax
    r13 = t150;

    // 0x1411816aa: add rax, r9
    rax = v6241;

    // 0x1411816ad: mov r15, qword ptr [rbp - 0x60]
    r15 = v4700;

    // 0x1411816b1: or r15, qword ptr [rbp - 0x18]
    r15 = v4279;

    // 0x1411816b9: or r15, qword ptr [rbp - 8]
    r15 = t151;

    // 0x1411816bd: imul rcx, r15
    rcx = t152;

    // 0x1411816c1: add rax, rcx
    rax = t153;

    // 0x1411816c4: sub r13, rcx
    r13 = t154;

    // 0x1411816c7: mov r9, qword ptr [rbp - 0x48]
    r9 = v5474;

    // 0x1411816cf: add r13, rax
    r13 = v6363;

    // 0x1411816e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v3068;

    // 0x1411816e4: imul rdx, r8
    rdx = t155;

    // 0x1411816e8: imul r15, r8
    r15 = t156;

    // 0x1411816fa: imul rcx, r15
    rcx = t157;

    // 0x1411816fe: add rcx, rdx
    rcx = t158;

    // 0x141181701: imul rdi, r8
    rdi = t159;

    // 0x141181705: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2809;

    // 0x14118170f: and r8, 0xffffffffffffff00
    r8 = t160;

    // 0x141181719: or rdx, r8
    rdx = t161;

    // 0x141181726: imul r8, rdx
    r8 = t162;

    // 0x14118172a: add r8, rdi
    r8 = t163;

    // 0x14118172d: imul r15, rax
    r15 = t164;

    // 0x141181731: add r15, r8
    r15 = t165;

    // 0x141181738: add r15, rcx
    r15 = v6415;

    // 0x14118173b: mov r8, qword ptr [rbp - 0x100]
    r8 = v3070;

    // 0x141181742: mov rax, r8
    rax = v6498;

    // 0x141181745: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5522;

    // 0x14118176b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3083;

    // 0x14118177a: add rcx, rdx
    rcx = v6517;

    // 0x14118177d: add rcx, rdi
    rcx = v6510;

    // 0x141181780: add rax, r8
    rax = v6498;

    // 0x14118178a: mov rax, qword ptr [rbp - 0x58]
    rax = v2972;

    // 0x14118178e: mov edx, eax
    rdx = t166;

    // 0x141181795: and edx, esi
    rdx = t167;

    // 0x141181797: mov r8, rax
    r8 = v6574;

    // 0x14118179a: shr r8, 0x15
    r8 = t168;

    // 0x14118179e: lea ebx, [rax - 1]
    rbx = t169;

    // 0x1411817a1: and ebx, esi
    rbx = t170;

    // 0x1411817a8: setne r10b
    r10 = t171;

    // 0x1411817b0: seta dil
    rdi = t172;

    // 0x1411817b4: lea r14d, [r10 + r8]
    r14 = t173;

    // 0x1411817b8: mov r11d, r14d
    r11 = t173;

    // 0x1411817bb: sub r11d, edi
    r11 = t174;

    // 0x1411817be: mov r9d, r11d
    r9 = t174;

    // 0x1411817c1: shl r11, 0x15
    r11 = t175;

    // 0x1411817c5: mov edx, eax
    rdx = t176;

    // 0x1411817c7: and edx, 0x1fffff
    rdx = t177;

    // 0x1411817cd: or rdx, r11
    rdx = t178;

    // 0x1411817d0: and r9d, esi
    r9 = t179;

    // 0x1411817d3: shr rax, 0x2a
    rax = t180;

    // 0x1411817d7: mov r11d, eax
    r11 = t181;

    // 0x1411817da: or r11d, 0x3f
    r11 = t182;

    // 0x1411817e7: sete bl
    rbx = t183;

    // 0x1411817ea: mov r14d, ebx
    r14 = t184;

    // 0x1411817ed: and r14d, r10d
    r14 = t185;

    // 0x1411817f0: lea r12d, [r10 + r8]
    r12 = t186;

    // 0x1411817f4: dec r12d
    r12 = t187;

    // 0x1411817f7: and r12d, esi
    r12 = t188;

    // 0x141181800: setne r8b
    r8 = t189;

    // 0x141181804: or r14d, r8d
    r14 = t190;

    // 0x14118180a: lea r12d, [r14 + rax + 0x3f]
    r12 = t191;

    // 0x14118180f: mov r9d, r14d
    r9 = t190;

    // 0x141181812: seta r14b
    r14 = t192;

    // 0x141181816: add r9d, eax
    r9 = t193;

    // 0x141181823: and rdx, rax
    rdx = t194;

    // 0x141181826: or dil, r14b
    rdi = t195;

    // 0x141181829: movzx edi, dil
    rdi = t196;

    // 0x14118182d: mov r14d, r12d
    r14 = t191;

    // 0x141181830: and r14d, esi
    r14 = t197;

    // 0x141181833: sub r12d, r11d
    r12 = t198;

    // 0x141181836: sub r12d, edi
    r12 = t199;

    // 0x141181839: and esi, r12d
    rsi = t200;

    // 0x14118183c: shl r12, 0x2a
    r12 = t201;

    // 0x141181840: or rdx, r12
    rdx = t202;

    // 0x141181843: and bl, r10b
    rbx = t203;

    // 0x141181846: or r8b, bl
    r8 = t204;

    // 0x141181850: sete bl
    rbx = t205;

    // 0x141181853: and bl, r8b
    rbx = t206;

    // 0x14118185a: setb r8b
    r8 = t207;

    // 0x14118185e: or r8b, bl
    r8 = t208;

    // 0x141181861: add r11d, edi
    r11 = t209;

    // 0x141181864: neg r11d
    r11 = t210;

    // 0x14118186e: sete bl
    rbx = t211;

    // 0x141181871: and dil, bl
    rdi = t212;

    // 0x141181877: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2673;

    // 0x14118187e: mov rax, qword ptr [rbp - 0x70]
    rax = v5336;

    // 0x141181885: mov rax, qword ptr [rbp - 0xe0]
    rax = v5496;

    // 0x141181890: mov rax, qword ptr [rbp - 0x88]
    rax = v5587;

    // 0x14118189b: mov rax, qword ptr [rbp - 0x80]
    rax = v5606;

    // 0x1411818ab: mov rax, qword ptr [rbp - 0x10]
    rax = v6547;

    // 0x1411818b7: seta al
    rax = t213;

    // 0x1411818ba: or al, dil
    rax = t214;

    // 0x1411818bd: xor al, r8b
    rax = t215;

    // 0x1411818c0: movzx eax, al
    rax = t216;

    // 0x1411818c3: shl rax, 0x3f
    rax = t217;

    // 0x1411818c7: btr rdx, 0x3f
    rdx = t218;

    // 0x1411818cc: or rdx, rax
    rdx = t219;

    // 0x1411818cf: mov rax, rdx
    rax = v7094;

    // 0x1411818d2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3888;

    // 0x1411818e8: add rcx, rdx
    rcx = v7094;

    // 0x1411818eb: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3109;

    // 0x1411818f2: sub rsi, rdx
    rsi = t220;

    // 0x141181903: add rdx, rsi
    rdx = v7125;

    // 0x141181906: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6334;

    // 0x14118190a: or rsi, qword ptr [rbp - 0x68]
    rsi = v7147;

    // 0x141181912: mov r10, qword ptr [rbp - 8]
    r10 = v5369;

    // 0x141181916: mov rax, r10
    rax = v7167;

    // 0x141181919: or rax, qword ptr [rbp - 0x38]
    rax = v7169;

    // 0x14118191d: or rax, rsi
    rax = t221;

    // 0x141181924: imul rdx, rax
    rdx = t222;

    // 0x141181928: add rdx, rcx
    rdx = t223;

    // 0x141181940: mov r14, qword ptr [rbp - 0x78]
    r14 = v3122;

    // 0x14118195c: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3189;

    // 0x141181963: sub rbx, r14
    rbx = v7263;

    // 0x141181976: mov rax, qword ptr [rbp - 0xa0]
    rax = v3148;

    // 0x14118197d: imul rcx, rax
    rcx = t224;

    // 0x1411819b9: imul rsi, rax
    rsi = t225;

    // 0x1411819cb: imul rcx, rax
    rcx = t226;

    // 0x1411819cf: imul rax, rdx
    rax = t227;

    // 0x1411819e1: add rsi, rdx
    rsi = v7337;

    // 0x1411819e4: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4177;

    // 0x1411819eb: imul rsi, r8
    rsi = v7359;

    // 0x1411819ef: sub rdx, rsi
    rdx = t228;

    // 0x1411819f2: add rcx, rdx
    rcx = t229;

    // 0x1411819f5: add rax, rdx
    rax = t230;

    // 0x1411819f8: mov r12, qword ptr [rbp - 0x18]
    r12 = v4279;

    // 0x1411819fc: or r10, r12
    r10 = t231;

    // 0x141181a0d: add rdx, r11
    rdx = v7417;

    // 0x141181a10: imul rdx, r8
    rdx = v7419;

    // 0x141181a28: imul rdi, r12
    rdi = t232;

    // 0x141181a33: imul r12, rcx
    r12 = t233;

    // 0x141181a37: sub rax, r12
    rax = t234;

    // 0x141181a44: add r13, rax
    r13 = t235;

    // 0x141181a47: imul rbx, r8
    rbx = v7281;

    // 0x141181a55: mov rax, qword ptr [rbp - 0x110]
    rax = v3772;

    // 0x141181a5f: imul rdx, r8
    rdx = v7505;

    // 0x141181a66: mov rax, qword ptr [rbp - 0xc0]
    rax = v4565;

    // 0x141181a6d: imul r13, rax
    r13 = v7489;

    // 0x141181a7e: imul r10, rax
    r10 = v7533;

    // 0x141181a82: sub r11, rdi
    r11 = t236;

    // 0x141181a8f: add rdi, r11
    rdi = t237;

    // 0x141181a92: imul rdi, rax
    rdi = v7555;

    // 0x141181a9a: or rax, qword ptr [rbp - 0x38]
    rax = v7525;

    // 0x141181a9e: or rax, qword ptr [rbp - 0x58]
    rax = t238;

    // 0x141181aa2: mov r8, qword ptr [rbp - 0x78]
    r8 = v7240;

    // 0x141181aa6: sub r8, r14
    r8 = v7592;

    // 0x141181ab0: add r14, r15
    r14 = v7221;

    // 0x141181ac3: add rax, r8
    rax = v7610;

    // 0x141181ac6: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2673;

    // 0x141181ae2: mov r14, qword ptr [rbp - 0x118]
    r14 = v3135;

    // 0x141181ae9: sub r14, rax
    r14 = t239;

    // 0x141181af6: add rbx, r14
    rbx = t240;

    // 0x141181af9: imul rbx, qword ptr [rbp - 0x10]
    rbx = t241;

    // 0x141181b0b: add r14, rbx
    r14 = t242;

    // 0x141181b27: add rbx, qword ptr [rbp - 0x98]
    rbx = v7293;

    // 0x141181b2e: add rbx, rsi
    rbx = t243;

    // 0x141181b31: add rbx, r12
    rbx = t244;

    // 0x141181b34: sub rcx, r12
    rcx = t245;

    // 0x141181b37: add rbx, r13
    rbx = t246;

    // 0x141181b3a: sub rcx, r13
    rcx = t247;

    // 0x141181b4c: mov r15, qword ptr [rbp - 0x20]
    r15 = v6241;

    // 0x141181b50: sub rax, r15
    rax = t248;

    // 0x141181b5d: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3161;

    // 0x141181b64: imul r12, rsi
    r12 = t249;

    // 0x141181b68: lea r14, [rax + rsi]
    r14 = t250;

    // 0x141181b6c: add r12, rax
    r12 = t251;

    // 0x141181b6f: mov rax, qword ptr [rbp - 0x108]
    rax = v4753;

    // 0x141181b89: mov r8, qword ptr [rbp - 8]
    r8 = v7399;

    // 0x141181b8d: imul r8, r14
    r8 = t252;

    // 0x141181b91: sub r12, r8
    r12 = t253;

    // 0x141181b94: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4700;

    // 0x141181ba0: sub r11, qword ptr [rbp - 0x18]
    r11 = t254;

    // 0x141181bae: add rax, r11
    rax = t255;

    // 0x141181bb5: mov r13, qword ptr [rbp - 0x48]
    r13 = v5474;

    // 0x141181bb9: or rsi, r13
    rsi = v7885;

    // 0x141181bc0: add rcx, rbx
    rcx = v7761;

    // 0x141181bc3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x141181be0: add rcx, r15
    rcx = v7783;

    // 0x141181be3: add rcx, r8
    rcx = t256;

    // 0x141181be6: sub r14, r8
    r14 = t257;

    // 0x141181be9: add rcx, r12
    rcx = v7933;

    // 0x141181bec: sub r14, r12
    r14 = v7941;

    // 0x141181bf3: add r14, rcx
    r14 = v7949;

    // 0x141181bfd: mov r12, rsi
    r12 = v7906;

    // 0x141181c00: mov r8, qword ptr [rbp - 0x28]
    r8 = v6334;

    // 0x141181c04: or r8, qword ptr [rbp - 0xe8]
    r8 = t258;

    // 0x141181c15: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3174;

    // 0x141181c1c: imul rcx, rsi
    rcx = t259;

    // 0x141181c20: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3189;

    // 0x141181c27: sub rsi, rbx
    rsi = v8001;

    // 0x141181c2a: imul r8, rsi
    r8 = t260;

    // 0x141181c2e: sub rcx, rbx
    rcx = v8003;

    // 0x141181c31: sub rcx, r8
    rcx = t261;

    // 0x141181c38: add rcx, r8
    rcx = v8017;

    // 0x141181c3b: add rcx, rbx
    rcx = v8041;

    // 0x141181c46: lea rcx, [r10 + rdi]
    rcx = v7541;

    // 0x141181c5f: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5190;

    // 0x141181c6c: sub rbx, rdi
    rbx = v8102;

    // 0x141181c6f: sub rbx, rsi
    rbx = v8110;

    // 0x141181c8b: add rcx, rsi
    rcx = v8140;

    // 0x141181c9b: add rsi, rdx
    rsi = v8158;

    // 0x141181ca6: sub r11, rax
    r11 = v7863;

    // 0x141181cb3: add rcx, r11
    rcx = t262;

    // 0x141181cba: add r9, qword ptr [rbp - 0x130]
    r9 = v2807;

    // 0x141181cc5: add r9, qword ptr [rbp - 0xa0]
    r9 = t263;

    // 0x141181ccc: add r9, qword ptr [rbp - 0x18]
    r9 = t264;

    // 0x141181cd0: add r9, rax
    r9 = v8231;

    // 0x141181cd3: add r9, rcx
    r9 = v8239;

    // 0x141181ce0: add rax, r9
    rax = t265;

    // 0x141181ce3: add rax, qword ptr [rbp - 0x70]
    rax = t266;

    // 0x141181cee: pop rbp
    rbp = v2057;

    // 0x140c756ea: mov rbp, rsp
    rbp = v8286;

    // 0x140c756ed: sub rsp, 0x490
    rsp = 0x7fff001fe9a0;

    // 0x140c756f4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140c75700: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7640;

    // 0x140c7570c: mov r13, qword ptr [r12 + 0x198]
    r13 = v8166;

    // 0x140c75738: mov r8, rax
    r8 = v8366;

    // 0x140c7574e: mov rdx, rcx
    rdx = v8387;

    // 0x140c75751: mov rdi, rcx
    rdi = v8387;

    // 0x140c75754: xor rdx, rax
    rdx = v8389;

    // 0x140c7575b: mov rcx, rdx
    rcx = v8402;

    // 0x140c75762: mov rsi, rdx
    rsi = v8402;

    // 0x140c7577a: mov r9, rsi
    r9 = v8440;

    // 0x140c75787: mov rsi, rdi
    rsi = v8393;

    // 0x140c7578a: mov r11, rdi
    r11 = v8393;

    // 0x140c7578d: xor rsi, rax
    rsi = v8446;

    // 0x140c75794: mov rcx, rsi
    rcx = v8459;

    // 0x140c7579b: mov rdi, rsi
    rdi = v8459;

    // 0x140c757a2: mov rdx, r8
    rdx = v8374;

    // 0x140c757c7: mov r10, rax
    r10 = v8532;

    // 0x140c757db: mov rdi, r11
    rdi = v8450;

    // 0x140c757de: mov r14, r11
    r14 = v8450;

    // 0x140c757e8: xor rdi, rax
    rdi = v8547;

    // 0x140c757ef: mov rcx, rdi
    rcx = v8571;

    // 0x140c757f6: mov r8, rdi
    r8 = v8571;

    // 0x140c7580a: mov r11, r9
    r11 = v8444;

    // 0x140c7582e: mov r8, r14
    r8 = v8551;

    // 0x140c75831: xor r8, rax
    r8 = v8646;

    // 0x140c75838: mov rcx, r8
    rcx = v8657;

    // 0x140c7583f: mov r9, r8
    r9 = v8657;

    // 0x140c7587f: imul rdx, rax
    rdx = v8490;

    // 0x140c7589e: or rdi, rsi
    rdi = v8525;

    // 0x140c758ae: imul r9, r8
    r9 = v8804;

    // 0x140c758c6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140c758f3: mov rsi, qword ptr [r12 + 8]
    rsi = v6979;

    // 0x140c758f8: add rsi, rax
    rsi = t267;

    // 0x140c7592a: mov rax, qword ptr [r12 + 0x30]
    rax = v6385;

    // 0x140c7592f: add rax, rsi
    rax = t268;

    // 0x140c75946: mov rax, r15
    rax = v8431;

    // 0x140c75949: mov r13, qword ptr [rbp - 0x50]
    r13 = v8308;

    // 0x140c75961: or rdi, rcx
    rdi = v8715;

    // 0x140c75968: mov rcx, qword ptr [r12]
    rcx = v6966;

    // 0x140c75973: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6490;

    // 0x140c7597f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7200;

    // 0x140c7598e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7898;

    // 0x140c7599d: mov ecx, dword ptr [r12 + 0x158]
    rcx = t269;

    // 0x140c759ca: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8049;

    // 0x140c75a48: mov r14, rdi
    r14 = v9154;

    // 0x140c75a4b: xor r14, rax
    r14 = v9282;

    // 0x140c75a52: mov rcx, r14
    rcx = v9293;

    // 0x140c75a59: mov r11, r14
    r11 = v9293;

    // 0x140c75a74: mov r12, rdi
    r12 = v9154;

    // 0x140c75a77: xor r12, r15
    r12 = v9322;

    // 0x140c75a7e: mov rcx, r12
    rcx = v9344;

    // 0x140c75a85: mov r10, r12
    r10 = v9344;

    // 0x140c75ab7: mov r11, rdi
    r11 = v9154;

    // 0x140c75aba: xor r11, rax
    r11 = v9411;

    // 0x140c75ac1: mov rcx, r11
    rcx = v9422;

    // 0x140c75ac8: mov r15, r11
    r15 = v9422;

    // 0x140c75af6: xor rdi, r11
    rdi = v9485;

    // 0x140c75afd: mov rcx, rdi
    rcx = v9494;

    // 0x140c75b04: mov r14, rdi
    r14 = v9494;

    // 0x140c75b45: mov r11, qword ptr [rbp - 0x40]
    r11 = v8985;

    // 0x140c75b4d: imul rax, rdi
    rax = v9611;

    // 0x140c75b5e: mov rbx, rcx
    rbx = v9619;

    // 0x140c75b6a: mov r10, qword ptr [rbp - 0x100]
    r10 = v8774;

    // 0x140c75b71: imul r8, r10
    r8 = v9637;

    // 0x140c75b90: mov r15, qword ptr [rbp - 0xb8]
    r15 = v8334;

    // 0x140c75bab: imul rsi, rdi
    rsi = v9700;

    // 0x140c75bbf: imul rax, r10
    rax = v9725;

    // 0x140c75be4: imul rsi, rdi
    rsi = v9780;

    // 0x140c75bf4: imul rax, r10
    rax = v9794;

    // 0x140c75bf8: mov r13, r10
    r13 = v9661;

    // 0x140c75c36: mov rax, r12
    rax = v9677;

    // 0x140c75c41: or r8, rax
    r8 = v9900;

    // 0x140c75c4e: mov rax, r8
    rax = v9907;

    // 0x140c75c51: xor rax, rdx
    rax = v9914;

    // 0x140c75c58: mov rcx, rax
    rcx = v9925;

    // 0x140c75c5f: mov r11, rax
    r11 = v9925;

    // 0x140c75c73: mov rbx, r8
    rbx = v9907;

    // 0x140c75c76: xor rbx, r9
    rbx = v9954;

    // 0x140c75c7d: mov rcx, rbx
    rcx = v9965;

    // 0x140c75c84: mov r10, rbx
    r10 = v9965;

    // 0x140c75cd6: mov r11, r8
    r11 = v9907;

    // 0x140c75cd9: xor r11, rax
    r11 = v10058;

    // 0x140c75ce0: mov rcx, r11
    rcx = v10069;

    // 0x140c75ce7: mov r14, r11
    r14 = v10069;

    // 0x140c75d1a: xor r8, rax
    r8 = v10132;

    // 0x140c75d21: mov rcx, r8
    rcx = v10141;

    // 0x140c75d28: mov r11, r8
    r11 = v10141;

    // 0x140c75d5f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8985;

    // 0x140c75d66: imul rax, rcx
    rax = v10238;

    // 0x140c75d78: imul r9, r13
    r9 = v10258;

    // 0x140c75d7f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8321;

    // 0x140c75da3: mov rdi, r9
    rdi = v10327;

    // 0x140c75da6: xor rdi, rax
    rdi = v10329;

    // 0x140c75dad: mov rcx, rdi
    rcx = v10340;

    // 0x140c75db4: mov r8, rdi
    r8 = v10340;

    // 0x140c75dcb: mov r10, r9
    r10 = v10327;

    // 0x140c75dce: xor r10, rdi
    r10 = v10376;

    // 0x140c75dd5: mov rcx, r10
    rcx = v10387;

    // 0x140c75ddc: mov r14, r10
    r14 = v10387;

    // 0x140c75e20: mov rdx, rcx
    rdx = v10474;

    // 0x140c75e34: mov r8, r9
    r8 = v10327;

    // 0x140c75e37: xor r8, rax
    r8 = v10489;

    // 0x140c75e3e: mov rcx, r8
    rcx = v10500;

    // 0x140c75e45: mov r15, r8
    r15 = v10500;

    // 0x140c75e4c: shr r15, cl
    r15 = v10515;

    // 0x140c75e6b: mov rsi, rcx
    rsi = v10564;

    // 0x140c75e7f: xor r9, rax
    r9 = v10579;

    // 0x140c75e86: mov rcx, r9
    rcx = v10588;

    // 0x140c75e8d: mov r15, r9
    r15 = v10588;

    // 0x140c75ea1: mov r14, rsi
    r14 = v10566;

    // 0x140c75ec7: mov rdi, rcx
    rdi = v10665;

    // 0x140c75ece: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9849;

    // 0x140c75eda: mov rax, qword ptr [rbp - 0x78]
    rax = v9834;

    // 0x140c75ee9: or rdx, rax
    rdx = v10698;

    // 0x140c75f03: mov r13, rdx
    r13 = v10725;

    // 0x140c75f06: xor r13, rsi
    r13 = v10732;

    // 0x140c75f0d: mov rcx, r13
    rcx = v10743;

    // 0x140c75f14: mov r12, r13
    r12 = v10743;

    // 0x140c75f2b: mov rax, rdx
    rax = v10725;

    // 0x140c75f2e: xor rax, r13
    rax = v10779;

    // 0x140c75f35: mov rcx, rax
    rcx = v10790;

    // 0x140c75f3c: mov r15, rax
    r15 = v10790;

    // 0x140c75f72: mov r15, rdx
    r15 = v10725;

    // 0x140c75f75: xor r15, rax
    r15 = v10860;

    // 0x140c75f7c: mov rcx, r15
    rcx = v10871;

    // 0x140c75f83: mov rsi, r15
    rsi = v10871;

    // 0x140c75fb5: xor rdx, rax
    rdx = v10937;

    // 0x140c75fbc: mov rcx, rdx
    rcx = v10946;

    // 0x140c75fc3: mov rsi, rdx
    rsi = v10946;

    // 0x140c75fe9: or rcx, r15
    rcx = v11010;

    // 0x140c75fec: mov r9, qword ptr [rbp - 0x330]
    r9 = v9587;

    // 0x140c75ff3: mov rax, r9
    rax = v11019;

    // 0x140c75ff9: or rax, r14
    rax = v11023;

    // 0x140c76009: mov rax, qword ptr [rbp - 0x40]
    rax = v8985;

    // 0x140c76010: imul r13, rax
    r13 = v11064;

    // 0x140c76022: imul r11, qword ptr [rbp - 0x100]
    r11 = v11084;

    // 0x140c7602d: mov rcx, qword ptr [rbp - 8]
    rcx = v9677;

    // 0x140c7603f: mov rdx, rcx
    rdx = v11122;

    // 0x140c76042: mov rdi, rcx
    rdi = v11122;

    // 0x140c76045: xor rdx, rax
    rdx = v11129;

    // 0x140c7604c: mov rcx, rdx
    rcx = v11142;

    // 0x140c76053: mov r12, rdx
    r12 = v11142;

    // 0x140c7606a: mov rsi, rdi
    rsi = v11133;

    // 0x140c7606d: xor rsi, rdx
    rsi = v11178;

    // 0x140c76074: mov rcx, rsi
    rcx = v11189;

    // 0x140c7607b: mov r8, rsi
    r8 = v11189;

    // 0x140c760da: mov rdx, rdi
    rdx = v11133;

    // 0x140c760dd: xor rdx, rax
    rdx = v11284;

    // 0x140c760e4: mov rcx, rdx
    rcx = v11306;

    // 0x140c760eb: mov rsi, rdx
    rsi = v11306;

    // 0x140c76129: mov rdx, rdi
    rdx = v11133;

    // 0x140c7612c: xor rdx, rax
    rdx = v11393;

    // 0x140c76133: mov rcx, rdx
    rcx = v11404;

    // 0x140c7613a: mov rsi, rdx
    rsi = v11404;

    // 0x140c7618e: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9849;

    // 0x140c76199: or r10, rax
    r10 = v11508;

    // 0x140c7619c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9834;

    // 0x140c761b1: or r10, rcx
    r10 = v11544;

    // 0x140c761be: mov rdx, r10
    rdx = v11560;

    // 0x140c761c1: xor rdx, rbx
    rdx = v11567;

    // 0x140c761c8: mov rcx, rdx
    rcx = v11578;

    // 0x140c761cf: mov rax, rdx
    rax = v11578;

    // 0x140c761e6: mov r13, r10
    r13 = v11560;

    // 0x140c761e9: xor r13, rdx
    r13 = v11614;

    // 0x140c761f0: mov rcx, r13
    rcx = v11625;

    // 0x140c761f7: mov rsi, r13
    rsi = v11625;

    // 0x140c76221: mov r8, rdx
    r8 = v11693;

    // 0x140c76235: mov rdx, r10
    rdx = v11560;

    // 0x140c76238: xor rdx, rax
    rdx = v11708;

    // 0x140c7623f: mov rcx, rdx
    rcx = v11719;

    // 0x140c76246: mov r13, rdx
    r13 = v11719;

    // 0x140c76276: xor r10, rax
    r10 = v11785;

    // 0x140c7627d: mov rcx, r10
    rcx = v11794;

    // 0x140c76284: mov rdx, r10
    rdx = v11794;

    // 0x140c762ba: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10564;

    // 0x140c762c5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10474;

    // 0x140c762cf: or rdx, rcx
    rdx = v11889;

    // 0x140c762d2: mov rcx, rdi
    rcx = v11488;

    // 0x140c762d5: or rcx, r9
    rcx = v11912;

    // 0x140c762db: or rsi, rbx
    rsi = v11858;

    // 0x140c762eb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8985;

    // 0x140c762f3: imul rax, rcx
    rax = v11962;

    // 0x140c762f7: mov r8, qword ptr [rbp - 0x38]
    r8 = v9635;

    // 0x140c76301: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8308;

    // 0x140c7630b: mov r9, qword ptr [rbp - 0x100]
    r9 = v8774;

    // 0x140c76312: imul r14, r9
    r14 = v11978;

    // 0x140c76323: movdqu xmm0, xmmword ptr [rax + r11]
    zmm0 = 0x0;

    // 0x140c76333: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8334;

    // 0x140c76350: imul rsi, rcx
    rsi = v12043;

    // 0x140c7635d: imul rdx, r9
    rdx = v12063;

    // 0x140c76380: mov r8, qword ptr [rbp - 0x240]
    r8 = v8836;

    // 0x140c763a2: imul rdi, rcx
    rdi = v12134;

    // 0x140c763bc: imul rsi, r9
    rsi = v12158;

    // 0x140c763f0: imul rdi, rcx
    rdi = v12217;

    // 0x140c76400: imul rsi, r9
    rsi = v12231;

    // 0x140c76437: pshufd xmm4, xmm3, 0xee
    zmm4 = 0x0;

    // 0x140c76463: mov rax, r9
    rax = v12374;

    // 0x140c76466: mov rdi, qword ptr [rbp - 8]
    rdi = v9677;

    // 0x140c764a3: movdqu xmm1, xmmword ptr [rsi + rdx]
    zmm1 = 0x0;

    // 0x140c764cc: or rax, rcx
    rax = v12493;

    // 0x140c764d6: mov r9, rcx
    r9 = v12516;

    // 0x140c764f4: mov rsi, rdi
    rsi = v12561;

    // 0x140c764f7: mov r8, rdi
    r8 = v12561;

    // 0x140c76512: or rax, rsi
    rax = v12578;

    // 0x140c7655a: or rax, rcx
    rax = v12699;

    // 0x140c7655d: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x140c76562: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x140c7656e: mov r10, rcx
    r10 = v12726;

    // 0x140c7657b: mov r11, rsi
    r11 = v12739;

    // 0x140c76586: mov rdx, rsi
    rdx = v12760;

    // 0x140c76589: mov rdi, rsi
    rdi = v12760;

    // 0x140c765a4: or rax, rdx
    rax = v12777;

    // 0x140c765e6: or rax, rcx
    rax = v12891;

    // 0x140c765fe: mov rsi, rdi
    rsi = v12942;

    // 0x140c76601: mov r8, rdi
    r8 = v12942;

    // 0x140c7661c: or rax, rsi
    rax = v12959;

    // 0x140c76664: or rax, rcx
    rax = v13080;

    // 0x140c76671: mov rdx, rax
    rdx = v13096;

    // 0x140c76674: xor rdx, rdi
    rdx = v13103;

    // 0x140c7667b: mov rcx, rdx
    rcx = v13114;

    // 0x140c76682: mov rsi, rdx
    rsi = v13114;

    // 0x140c76689: shr rsi, cl
    rsi = v13129;

    // 0x140c76699: mov r9, rax
    r9 = v13096;

    // 0x140c7669c: xor r9, r8
    r9 = v13150;

    // 0x140c766a3: mov rcx, r9
    rcx = v13161;

    // 0x140c766aa: mov rdx, r9
    rdx = v13161;

    // 0x140c766e6: mov rdi, rax
    rdi = v13096;

    // 0x140c766e9: xor rdi, rsi
    rdi = v13242;

    // 0x140c766f0: mov rcx, rdi
    rcx = v13253;

    // 0x140c766f7: mov r8, rdi
    r8 = v13253;

    // 0x140c7672f: xor rax, rsi
    rax = v13330;

    // 0x140c76736: mov rcx, rax
    rcx = v13339;

    // 0x140c7673d: mov rdi, rax
    rdi = v13339;

    // 0x140c7676a: mov rdx, r10
    rdx = v12730;

    // 0x140c76779: mov rcx, r11
    rcx = v12743;

    // 0x140c76782: mov rdi, rdx
    rdi = v13454;

    // 0x140c76791: mov rsi, r10
    rsi = v12730;

    // 0x140c76798: mov rdx, r11
    rdx = v12743;

    // 0x140c767cc: mov r11, qword ptr [rbp - 0x38]
    r11 = v12516;

    // 0x140c767fe: mov r9, r8
    r9 = v13660;

    // 0x140c76818: mov rax, r14
    rax = v12340;

    // 0x140c76826: mov rdi, r11
    rdi = v13592;

    // 0x140c7682d: mov rax, r13
    rax = v12320;

    // 0x140c7683b: mov r8, r12
    r8 = v12540;

    // 0x140c7683e: mov r11, r12
    r11 = v12540;

    // 0x140c76871: mov rsi, r13
    rsi = v12320;

    // 0x140c76878: mov rcx, r14
    rcx = v12340;

    // 0x140c76888: mov r8, rdi
    r8 = v13871;

    // 0x140c768a3: mov rsi, r13
    rsi = v12320;

    // 0x140c768aa: mov rdi, r14
    rdi = v12340;

    // 0x140c768ad: mov r12, r14
    r12 = v12340;

    // 0x140c768dd: mov rax, r10
    rax = v12730;

    // 0x140c768e5: mov r14, qword ptr [rbp - 0x48]
    r14 = v12743;

    // 0x140c768f8: mov r8, rdi
    r8 = v14057;

    // 0x140c76913: mov rsi, r10
    rsi = v12730;

    // 0x140c7691a: mov rdi, r14
    rdi = v14038;

    // 0x140c76957: mov rsi, rdx
    rsi = v14204;

    // 0x140c7695a: xor rsi, r8
    rsi = v14211;

    // 0x140c76961: mov rcx, rsi
    rcx = v14222;

    // 0x140c76968: mov rdi, rsi
    rdi = v14222;

    // 0x140c7697f: mov r10, rdx
    r10 = v14204;

    // 0x140c76982: xor r10, r9
    r10 = v14258;

    // 0x140c76989: mov rcx, r10
    rcx = v14269;

    // 0x140c76990: mov rsi, r10
    rsi = v14269;

    // 0x140c76997: shr rsi, cl
    rsi = v14284;

    // 0x140c769cd: mov r8, rdx
    r8 = v14204;

    // 0x140c769d0: xor r8, rdi
    r8 = v14350;

    // 0x140c769d7: mov rcx, r8
    rcx = v14361;

    // 0x140c769de: mov r9, r8
    r9 = v14361;

    // 0x140c76a16: xor rdx, rdi
    rdx = v14438;

    // 0x140c76a1d: mov rcx, rdx
    rcx = v14447;

    // 0x140c76a24: mov r8, rdx
    r8 = v14447;

    // 0x140c76a55: mov rsi, r13
    rsi = v12320;

    // 0x140c76a65: mov rdx, r12
    rdx = v13937;

    // 0x140c76a6f: mov rdi, rsi
    rdi = v14573;

    // 0x140c76a82: mov rsi, r12
    rsi = v13937;

    // 0x140c76aaa: mov r12, qword ptr [rbp - 0x38]
    r12 = v12516;

    // 0x140c76aae: mov rdx, r12
    rdx = v14691;

    // 0x140c76ab5: mov r13, r11
    r13 = v13755;

    // 0x140c76ab8: mov rsi, r11
    rsi = v13755;

    // 0x140c76ace: mov r9, rdi
    r9 = v14736;

    // 0x140c76adb: mov r8, rdx
    r8 = v14753;

    // 0x140c76ae5: mov rdx, r12
    rdx = v14691;

    // 0x140c76ae8: mov r10, r12
    r10 = v14691;

    // 0x140c76aef: mov rdi, r11
    rdi = v13755;

    // 0x140c76b4d: mov r8, rdi
    r8 = v14926;

    // 0x140c76bc2: mov rdi, rsi
    rdi = v15117;

    // 0x140c76c13: mov rdx, r14
    rdx = v14038;

    // 0x140c76c1e: mov rcx, rax
    rcx = v14027;

    // 0x140c76c2d: mov rdx, r8
    rdx = v15308;

    // 0x140c76c34: or rbx, rdx
    rbx = v15312;

    // 0x140c76c7c: or rbx, rcx
    rbx = v15425;

    // 0x140c76c90: mov rdx, rsi
    rdx = v15474;

    // 0x140c76c93: mov rdi, rsi
    rdi = v15474;

    // 0x140c76cae: or rbx, rdx
    rbx = v15491;

    // 0x140c76cf1: or rbx, rcx
    rbx = v15603;

    // 0x140c76cf4: mov rdx, r10
    rdx = v14775;

    // 0x140c76cfb: mov rcx, r13
    rcx = v14702;

    // 0x140c76d07: mov rdx, rsi
    rdx = v15652;

    // 0x140c76d0a: mov rdi, rsi
    rdi = v15652;

    // 0x140c76d25: or rbx, rdx
    rbx = v15669;

    // 0x140c76d28: mov rax, qword ptr [rbp - 0x60]
    rax = v13937;

    // 0x140c76d2c: mov rdx, rax
    rdx = v15692;

    // 0x140c76d3a: mov r14, qword ptr [rbp - 0x58]
    r14 = v12320;

    // 0x140c76d3e: mov rdx, r14
    rdx = v15714;

    // 0x140c76d51: mov rdx, rax
    rdx = v15692;

    // 0x140c76d5f: mov rdx, r10
    rdx = v14775;

    // 0x140c76d66: mov rsi, r14
    rsi = v15714;

    // 0x140c76d69: mov r8, r14
    r8 = v15714;

    // 0x140c76d77: mov rsi, r13
    rsi = v14702;

    // 0x140c76dad: or rbx, rcx
    rbx = v15867;

    // 0x140c76db0: mov rdx, r10
    rdx = v14775;

    // 0x140c76db7: mov rcx, r13
    rcx = v14702;

    // 0x140c76dc3: mov rdx, rsi
    rdx = v15916;

    // 0x140c76dc6: mov rdi, rsi
    rdi = v15916;

    // 0x140c76de1: or rbx, rdx
    rbx = v15933;

    // 0x140c76de4: mov rdx, rax
    rdx = v15692;

    // 0x140c76df2: mov rdx, r14
    rdx = v15714;

    // 0x140c76e05: mov rdx, rax
    rdx = v15692;

    // 0x140c76e13: mov rdx, r10
    rdx = v14775;

    // 0x140c76e1a: mov rsi, r14
    rsi = v15714;

    // 0x140c76e28: mov rsi, r13
    rsi = v14702;

    // 0x140c76e5e: or rbx, rcx
    rbx = v16125;

    // 0x140c76e6b: mov rdi, rbx
    rdi = v16141;

    // 0x140c76e6e: xor rdi, rdx
    rdi = v16148;

    // 0x140c76e75: mov rcx, rdi
    rcx = v16159;

    // 0x140c76e7c: mov r9, rdi
    r9 = v16159;

    // 0x140c76e90: mov r10, rbx
    r10 = v16141;

    // 0x140c76e93: xor r10, rsi
    r10 = v16188;

    // 0x140c76e9a: mov rcx, r10
    rcx = v16199;

    // 0x140c76ea1: mov r14, r10
    r14 = v16199;

    // 0x140c76ee3: mov r9, r8
    r9 = v15782;

    // 0x140c76f32: mov rax, qword ptr [rbp - 0x38]
    rax = v12516;

    // 0x140c76f5c: mov r9, rdi
    r9 = v16498;

    // 0x140c76f69: mov r10, rcx
    r10 = v16515;

    // 0x140c76fb4: mov rcx, r15
    rcx = v15087;

    // 0x140c76fbb: mov rdi, r12
    rdi = v15098;

    // 0x140c76fca: mov rsi, rdx
    rsi = v16667;

    // 0x140c76fe9: mov r14, qword ptr [rbp - 0x48]
    r14 = v12743;

    // 0x140c76fed: mov rcx, r14
    rcx = v16722;

    // 0x140c76ff5: mov rdx, r12
    rdx = v15098;

    // 0x140c7700d: mov r8, qword ptr [rbp - 0x70]
    r8 = v14027;

    // 0x140c7703a: mov rsi, rdx
    rsi = v16799;

    // 0x140c770c6: mov rdx, rsi
    rdx = v17046;

    // 0x140c770cd: or r9, rdx
    r9 = v17050;

    // 0x140c770e7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v13706;

    // 0x140c77115: or r9, rax
    r9 = v17153;

    // 0x140c77118: mov rcx, r8
    rcx = v16777;

    // 0x140c7711f: mov r10, r14
    r10 = v16722;

    // 0x140c77122: mov rdx, r14
    rdx = v16722;

    // 0x140c77130: mov rcx, rsi
    rcx = v17206;

    // 0x140c7714b: or r9, rcx
    r9 = v17221;

    // 0x140c77155: mov rcx, r8
    rcx = v16777;

    // 0x140c7715c: mov rdi, r14
    rdi = v16722;

    // 0x140c77194: or r9, rax
    r9 = v17344;

    // 0x140c771a8: mov rcx, rdx
    rcx = v17393;

    // 0x140c771ab: mov rsi, rdx
    rsi = v17393;

    // 0x140c771c6: or r9, rcx
    r9 = v17410;

    // 0x140c771cd: mov rcx, r15
    rcx = v15087;

    // 0x140c771d4: mov rdx, r12
    rdx = v15098;

    // 0x140c77209: or r9, rax
    r9 = v17522;

    // 0x140c7720c: mov rcx, r15
    rcx = v15087;

    // 0x140c77213: mov rax, r12
    rax = v15098;

    // 0x140c7721f: mov rcx, rdx
    rcx = v17571;

    // 0x140c77222: mov rsi, rdx
    rsi = v17571;

    // 0x140c7723d: or r9, rcx
    r9 = v17588;

    // 0x140c77244: mov rcx, r15
    rcx = v15087;

    // 0x140c7724b: mov rdx, r12
    rdx = v15098;

    // 0x140c77280: or r9, rax
    r9 = v17700;

    // 0x140c7728d: mov rdx, r9
    rdx = v17716;

    // 0x140c77290: xor rdx, r8
    rdx = v17723;

    // 0x140c77297: mov rcx, rdx
    rcx = v17734;

    // 0x140c7729e: mov rax, rdx
    rax = v17734;

    // 0x140c772a5: shr rax, cl
    rax = v17749;

    // 0x140c772b2: mov rsi, r9
    rsi = v17716;

    // 0x140c772b5: xor rsi, rdi
    rsi = v17763;

    // 0x140c772bc: mov rcx, rsi
    rcx = v17774;

    // 0x140c772c3: mov r14, rsi
    r14 = v17774;

    // 0x140c772f7: mov rdx, r12
    rdx = v15098;

    // 0x140c77302: mov rcx, r15
    rcx = v15087;

    // 0x140c7730b: mov rdi, rdx
    rdi = v17889;

    // 0x140c7731a: mov rsi, r12
    rsi = v15098;

    // 0x140c77321: mov rdx, r15
    rdx = v15087;

    // 0x140c77347: mov r8, r10
    r8 = v17185;

    // 0x140c7734a: mov rcx, r10
    rcx = v17185;

    // 0x140c77351: mov r11, qword ptr [rbp - 0x70]
    r11 = v14027;

    // 0x140c77355: mov rdx, r11
    rdx = v18022;

    // 0x140c7737b: mov rcx, r8
    rcx = v18011;

    // 0x140c77382: mov rsi, r11
    rsi = v18022;

    // 0x140c773c9: mov rcx, r8
    rcx = v18011;

    // 0x140c773d4: mov rsi, rdx
    rsi = v18220;

    // 0x140c77427: mov rdx, r15
    rdx = v15087;

    // 0x140c7742e: mov rcx, r12
    rcx = v15098;

    // 0x140c77479: mov r11, qword ptr [rbp - 0x38]
    r11 = v12516;

    // 0x140c77480: mov rdi, qword ptr [rbp - 0x158]
    rdi = v14702;

    // 0x140c774a2: mov rcx, r8
    rcx = v18521;

    // 0x140c774a9: or rax, rcx
    rax = v18561;

    // 0x140c774f0: or rax, rcx
    rax = v18673;

    // 0x140c774f3: mov rcx, r11
    rcx = v18507;

    // 0x140c774fa: mov rdx, rdi
    rdx = v18511;

    // 0x140c774fd: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12320;

    // 0x140c77510: mov rcx, r13
    rcx = v18731;

    // 0x140c77524: or rax, rcx
    rax = v18735;

    // 0x140c77527: mov rcx, r11
    rcx = v18507;

    // 0x140c7752e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v13937;

    // 0x140c7756c: or rax, rcx
    rax = v18844;

    // 0x140c7756f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v15718;

    // 0x140c77576: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v15696;

    // 0x140c77583: mov rcx, rdx
    rcx = v18879;

    // 0x140c7759b: or rax, rcx
    rax = v18894;

    // 0x140c7759e: mov rcx, rsi
    rcx = v18867;

    // 0x140c775a6: mov rsi, rcx
    rsi = v18927;

    // 0x140c775b7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v15753;

    // 0x140c775e5: or rax, rcx
    rax = v18996;

    // 0x140c775e8: mov rdx, qword ptr [rbp - 0x3c0]
    rdx = v15958;

    // 0x140c775f1: mov rdi, qword ptr [rbp - 0x3c8]
    rdi = v15978;

    // 0x140c775fe: mov rdx, rsi
    rdx = v19033;

    // 0x140c77619: or rax, rdx
    rax = v19048;

    // 0x140c7761f: mov rdx, rdi
    rdx = v19023;

    // 0x140c77627: mov rdi, rdx
    rdi = v19088;

    // 0x140c77637: mov rcx, qword ptr [rbp - 0x110]
    rcx = v16013;

    // 0x140c77662: or rax, rcx
    rax = v19157;

    // 0x140c7766f: mov r11, rax
    r11 = v19173;

    // 0x140c77672: xor r11, rdx
    r11 = v19180;

    // 0x140c77679: mov rcx, r11
    rcx = v19191;

    // 0x140c77680: mov r8, r11
    r8 = v19191;

    // 0x140c77694: mov r15, rax
    r15 = v19173;

    // 0x140c77697: xor r15, rsi
    r15 = v19220;

    // 0x140c7769e: mov rcx, r15
    rcx = v19231;

    // 0x140c776a5: mov r12, r15
    r12 = v19231;

    // 0x140c776de: mov rsi, rbx
    rsi = v16141;

    // 0x140c776e1: xor rsi, rdx
    rsi = v19308;

    // 0x140c776e8: mov rcx, rsi
    rcx = v19319;

    // 0x140c776ef: mov r11, rsi
    r11 = v19319;

    // 0x140c77700: mov rdi, qword ptr [rbp - 0x268]
    rdi = v16235;

    // 0x140c7772a: mov rsi, rax
    rsi = v19173;

    // 0x140c7772d: xor rsi, rdx
    rsi = v19398;

    // 0x140c77734: mov rcx, rsi
    rcx = v19409;

    // 0x140c7773b: mov r11, rsi
    r11 = v19409;

    // 0x140c7776d: mov rsi, r9
    rsi = v17716;

    // 0x140c77770: xor rsi, rdx
    rsi = v19475;

    // 0x140c77777: mov rcx, rsi
    rcx = v19486;

    // 0x140c7777e: mov r11, rsi
    r11 = v19486;

    // 0x140c777b5: xor rax, rdx
    rax = v19563;

    // 0x140c777bc: mov rcx, rax
    rcx = v19572;

    // 0x140c777c3: mov rsi, rax
    rsi = v19572;

    // 0x140c777fa: xor r9, rdx
    r9 = v19649;

    // 0x140c77801: mov rcx, r9
    rcx = v19658;

    // 0x140c77808: mov rax, r9
    rax = v19658;

    // 0x140c7783a: xor rbx, rax
    rbx = v19724;

    // 0x140c77841: mov rcx, rbx
    rcx = v19733;

    // 0x140c77848: mov rdx, rbx
    rdx = v19733;

    // 0x140c77879: mov rax, qword ptr [rbp - 0xa0]
    rax = v8450;

    // 0x140c77880: xor rax, rcx
    rax = v19799;

    // 0x140c7788e: mov rcx, rax
    rcx = v19810;

    // 0x140c778a0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10296;

    // 0x140c778a4: add rdx, qword ptr [rbp - 0x1f8]
    rdx = v11508;

    // 0x140c778b5: mov r10, rdx
    r10 = v19861;

    // 0x140c778bc: xor r10, rcx
    r10 = v19869;

    // 0x140c778c3: mov rcx, r10
    rcx = v19891;

    // 0x140c778ca: mov r8, r10
    r8 = v19891;

    // 0x140c778de: xor rdx, rax
    rdx = v19920;

    // 0x140c778e5: mov rcx, rdx
    rcx = v19929;

    // 0x140c778ec: mov r14, rdx
    r14 = v19929;

    // 0x140c778f6: mov rax, qword ptr [rbp - 0x210]
    rax = v11030;

    // 0x140c7790b: or rax, qword ptr [rbp - 0x2e0]
    rax = v19967;

    // 0x140c77912: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v13403;

    // 0x140c77923: mov rax, qword ptr [rbp - 0x280]
    rax = v14425;

    // 0x140c7792a: or rax, qword ptr [rbp - 0x2b0]
    rax = v14337;

    // 0x140c77931: or rax, qword ptr [rbp - 0x278]
    rax = v14511;

    // 0x140c77938: or rax, rcx
    rax = v19990;

    // 0x140c7793b: or rax, qword ptr [rbp - 0x3b8]
    rax = v20013;

    // 0x140c77942: or r11, qword ptr [rbp - 0x110]
    r11 = v19550;

    // 0x140c77949: or r11, rax
    r11 = v20020;

    // 0x140c7794c: or r15, qword ptr [rbp - 0x270]
    r15 = v16285;

    // 0x140c77953: or r15, r11
    r15 = v20034;

    // 0x140c77956: or r12, qword ptr [rbp - 0x48]
    r12 = v19385;

    // 0x140c7795a: or r12, qword ptr [rbp - 0x108]
    r12 = v19636;

    // 0x140c77961: or r12, r15
    r12 = v20048;

    // 0x140c77964: or r12, rsi
    r12 = v20069;

    // 0x140c77971: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8334;

    // 0x140c7797b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8308;

    // 0x140c7797f: mov rsi, rdi
    rsi = v20094;

    // 0x140c77982: mov r11, qword ptr [rbp - 0x240]
    r11 = v8836;

    // 0x140c7798f: mov rcx, qword ptr [rbp - 0x300]
    rcx = v12297;

    // 0x140c77996: imul rcx, r12
    rcx = v20116;

    // 0x140c7799a: mov rax, qword ptr [rbp - 0x318]
    rax = v12269;

    // 0x140c779a7: mov rbx, rcx
    rbx = v20118;

    // 0x140c779bd: mov r11, qword ptr [rbp - 0x100]
    r11 = v8774;

    // 0x140c779c4: imul rcx, r11
    rcx = v20144;

    // 0x140c779cb: mov rbx, rax
    rbx = v20174;

    // 0x140c779d7: imul esi, dword ptr [rbp - 0x218], 0x201008cb
    rsi = t270;

    // 0x140c779e1: sub esi, ecx
    rsi = t271;

    // 0x140c779e3: add esi, 0x598b8f13
    rsi = t272;

    // 0x140c779e9: imul esi, r11d
    rsi = t272;

    // 0x140c779ed: mov rax, r11
    rax = v20168;

    // 0x140c779f0: add ecx, esi
    rcx = t273;

    // 0x140c779f2: add ecx, 0xa67470ed
    rcx = t274;

    // 0x140c77a12: mov rsi, rdi
    rsi = v20094;

    // 0x140c77a15: mov rbx, rdi
    rbx = v20094;

    // 0x140c77a4c: imul r11, rax
    r11 = v20282;

    // 0x140c77a71: imul rsi, rax
    rsi = v20343;

    // 0x140c77a75: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8870;

    // 0x140c77a7c: add rcx, qword ptr [rsi + rdi]
    rcx = v20355;

    // 0x140c77a94: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8985;

    // 0x140c77abb: imul rsi, r12
    rsi = v20422;

    // 0x140c77ad2: imul r11, rax
    r11 = v20444;

    // 0x140c77afa: mov r15, r9
    r15 = v20085;

    // 0x140c77b21: imul r11, rax
    r11 = v20513;

    // 0x140c77b2f: mov r9, qword ptr [rbp - 0x38]
    r9 = v19841;

    // 0x140c77bbe: mov r8, qword ptr [rbp - 0x18]
    r8 = v19861;

    // 0x140c77bc2: mov rdx, r8
    rdx = v20703;

    // 0x140c77bc5: xor rdx, rax
    rdx = v20701;

    // 0x140c77bcc: mov rcx, rdx
    rcx = v20714;

    // 0x140c77bd3: mov rsi, rdx
    rsi = v20714;

    // 0x140c77c1b: mov rdx, r8
    rdx = v20703;

    // 0x140c77c1e: xor rdx, rax
    rdx = v20820;

    // 0x140c77c25: mov rcx, rdx
    rcx = v20831;

    // 0x140c77c2c: mov rsi, rdx
    rsi = v20831;

    // 0x140c77c33: shr rsi, cl
    rsi = v20846;

    // 0x140c77c74: mov rsi, r8
    rsi = v20703;

    // 0x140c77c77: xor rsi, rcx
    rsi = v20933;

    // 0x140c77c82: mov rcx, rsi
    rcx = v20944;

    // 0x140c77c9a: mov rdx, qword ptr [rbp - 0x230]
    rdx = v11133;

    // 0x140c77ca1: xor rdx, rax
    rdx = v20982;

    // 0x140c77ca8: mov rcx, rdx
    rcx = v20993;

    // 0x140c77caf: mov r14, rdx
    r14 = v20993;

    // 0x140c77cd6: mov rax, qword ptr [rbp - 0x1b0]
    rax = v12480;

    // 0x140c77ce6: mov rbx, qword ptr [rbp - 0x170]
    rbx = v12561;

    // 0x140c77cfc: mov rax, qword ptr [rbp - 0x1a8]
    rax = v12686;

    // 0x140c77d0f: mov rax, qword ptr [rbp - 0xe8]
    rax = v12760;

    // 0x140c77d22: mov rax, qword ptr [rbp - 0xb0]
    rax = v12878;

    // 0x140c77d35: mov rax, qword ptr [rbp - 0xc8]
    rax = v12942;

    // 0x140c77d48: mov rax, qword ptr [rbp - 0x1c8]
    rax = v13067;

    // 0x140c77d6d: or rbx, rax
    rbx = v21245;

    // 0x140c77d8f: or rbx, rax
    rbx = v21272;

    // 0x140c77d92: mov rax, qword ptr [rbp - 0x290]
    rax = v14736;

    // 0x140c77daa: or rbx, rax
    rbx = v21297;

    // 0x140c77dad: mov rax, qword ptr [rbp - 0x378]
    rax = v14840;

    // 0x140c77dc5: or rbx, rax
    rbx = v21322;

    // 0x140c77dc8: mov rax, qword ptr [rbp - 0x1b8]
    rax = v14926;

    // 0x140c77de0: or rbx, rax
    rbx = v21347;

    // 0x140c77de3: mov rax, qword ptr [rbp - 0x128]
    rax = v15051;

    // 0x140c77dfb: or rbx, rax
    rbx = v21372;

    // 0x140c77dfe: mov rax, qword ptr [rbp - 0x288]
    rax = v15117;

    // 0x140c77e16: or rbx, rax
    rbx = v21397;

    // 0x140c77e19: mov rax, qword ptr [rbp - 0x168]
    rax = v15233;

    // 0x140c77e31: or rbx, rax
    rbx = v21422;

    // 0x140c77e3e: mov r8, rbx
    r8 = v21438;

    // 0x140c77e41: xor r8, r10
    r8 = v21445;

    // 0x140c77e48: mov rcx, r8
    rcx = v21456;

    // 0x140c77e4f: mov rdi, r8
    rdi = v21456;

    // 0x140c77e63: mov r15, rbx
    r15 = v21438;

    // 0x140c77e66: xor r15, r9
    r15 = v21485;

    // 0x140c77e6d: mov rcx, r15
    rcx = v21496;

    // 0x140c77e74: mov r12, r15
    r12 = v21496;

    // 0x140c77e98: mov rcx, rsi
    rcx = v21540;

    // 0x140c77e9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v20631;

    // 0x140c77e9f: sub rcx, rdx
    rcx = v21547;

    // 0x140c77ec1: add rax, rdx
    rax = v21549;

    // 0x140c77ec4: sub r14, rax
    r14 = v21057;

    // 0x140c77f08: mov rax, qword ptr [rbp - 0x130]
    rax = v11380;

    // 0x140c77f30: sub rcx, rsi
    rcx = v21638;

    // 0x140c77f4b: mov rax, qword ptr [rbp - 0x258]
    rax = v17140;

    // 0x140c77f5b: mov r10, qword ptr [rbp - 0x250]
    r10 = v17206;

    // 0x140c77f73: mov rax, qword ptr [rbp - 0xe0]
    rax = v17331;

    // 0x140c77f88: mov rax, qword ptr [rbp - 0x350]
    rax = v17393;

    // 0x140c77f9d: mov rax, qword ptr [rbp - 0x90]
    rax = v17509;

    // 0x140c77fb2: mov rax, qword ptr [rbp - 0x248]
    rax = v17571;

    // 0x140c77fc7: mov rax, qword ptr [rbp - 0x160]
    rax = v17687;

    // 0x140c77fee: or r10, rax
    r10 = v21980;

    // 0x140c78010: or r10, rax
    r10 = v22007;

    // 0x140c78013: mov rax, qword ptr [rbp - 0x3f0]
    rax = v18056;

    // 0x140c7802b: or r10, rax
    r10 = v22032;

    // 0x140c7802e: mov rax, qword ptr [rbp - 0x228]
    rax = v18163;

    // 0x140c78046: or r10, rax
    r10 = v22057;

    // 0x140c78049: mov rax, qword ptr [rbp - 0x3e8]
    rax = v18220;

    // 0x140c78061: or r10, rax
    r10 = v22082;

    // 0x140c78064: mov rax, qword ptr [rbp - 0xd0]
    rax = v18324;

    // 0x140c7807c: or r10, rax
    r10 = v22107;

    // 0x140c7807f: mov rax, qword ptr [rbp - 0x150]
    rax = v18388;

    // 0x140c78097: or r10, rax
    r10 = v22132;

    // 0x140c7809a: mov rax, qword ptr [rbp - 0x70]
    rax = v18523;

    // 0x140c780af: or r10, rax
    r10 = v22157;

    // 0x140c780bc: mov rdx, r10
    rdx = v22173;

    // 0x140c780bf: xor rdx, rax
    rdx = v22180;

    // 0x140c780c6: mov rcx, rdx
    rcx = v22191;

    // 0x140c780cd: mov r11, rdx
    r11 = v22191;

    // 0x140c780e1: mov r8, r10
    r8 = v22173;

    // 0x140c780e4: xor r8, rsi
    r8 = v22220;

    // 0x140c780eb: mov rcx, r8
    rcx = v22231;

    // 0x140c780f2: mov r9, r8
    r9 = v22231;

    // 0x140c780ff: imul r11, rax
    r11 = 0x8206aefe4ed99a13;

    // 0x140c78121: mov rax, qword ptr [rbp - 0x3d8]
    rax = v18660;

    // 0x140c78142: mov rax, qword ptr [rbp - 0x158]
    rax = v18831;

    // 0x140c78157: mov rax, qword ptr [rbp - 0x58]
    rax = v18879;

    // 0x140c78169: mov rax, qword ptr [rbp - 0xd8]
    rax = v18983;

    // 0x140c7817e: mov rax, qword ptr [rbp - 0x1a0]
    rax = v19033;

    // 0x140c78193: mov rax, qword ptr [rbp - 0x60]
    rax = v19144;

    // 0x140c781b0: or r13, rax
    r13 = v22474;

    // 0x140c781cb: or r13, rax
    r13 = v22490;

    // 0x140c781ce: mov rax, qword ptr [rbp - 0x1d8]
    rax = v13660;

    // 0x140c781dc: or r13, rax
    r13 = v22515;

    // 0x140c781df: mov rax, qword ptr [rbp - 0x198]
    rax = v13809;

    // 0x140c781f7: or r13, rax
    r13 = v22538;

    // 0x140c781fa: mov rax, qword ptr [rbp - 0x1d0]
    rax = v13871;

    // 0x140c78208: or r13, rax
    r13 = v22563;

    // 0x140c7820b: mov rax, qword ptr [rbp - 0x78]
    rax = v13991;

    // 0x140c78220: or r13, rax
    r13 = v22586;

    // 0x140c78223: mov rax, qword ptr [rbp - 0x1c0]
    rax = v14057;

    // 0x140c78231: or r13, rax
    r13 = v22611;

    // 0x140c78234: mov rax, qword ptr [rbp - 0xa8]
    rax = v14175;

    // 0x140c78242: or r13, rax
    r13 = v22634;

    // 0x140c7824f: mov r8, r13
    r8 = v22648;

    // 0x140c78252: xor r8, rsi
    r8 = v22655;

    // 0x140c78259: mov rcx, r8
    rcx = v22666;

    // 0x140c78260: mov rax, r8
    rax = v22666;

    // 0x140c78274: mov r14, r13
    r14 = v22648;

    // 0x140c78277: xor r14, r9
    r14 = v22695;

    // 0x140c7827e: mov rcx, r14
    rcx = v22706;

    // 0x140c78285: mov rdx, r14
    rdx = v22706;

    // 0x140c782b7: mov rsi, r13
    rsi = v22648;

    // 0x140c782c1: xor rsi, rax
    rsi = v22774;

    // 0x140c782c8: mov rcx, rsi
    rcx = v22789;

    // 0x140c782cf: mov r8, rsi
    r8 = v22789;

    // 0x140c782fa: mov rsi, r10
    rsi = v22173;

    // 0x140c78304: xor rsi, rax
    rsi = v22846;

    // 0x140c7830b: mov rcx, rsi
    rcx = v22861;

    // 0x140c78312: mov r8, rsi
    r8 = v22861;

    // 0x140c7834c: mov rsi, rbx
    rsi = v21438;

    // 0x140c78356: xor rsi, rax
    rsi = v22931;

    // 0x140c7835d: mov rcx, rsi
    rcx = v22946;

    // 0x140c78364: mov r8, rsi
    r8 = v22946;

    // 0x140c78375: mov rdi, qword ptr [rbp - 0x40]
    rdi = v21664;

    // 0x140c78390: mov rax, qword ptr [rbp - 0x308]
    rax = v15412;

    // 0x140c783a0: mov rsi, qword ptr [rbp - 0x118]
    rsi = v15474;

    // 0x140c783bb: mov rcx, qword ptr [rbp - 0x358]
    rcx = v15590;

    // 0x140c783d6: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v15652;

    // 0x140c783f0: mov rcx, qword ptr [rbp - 0x180]
    rcx = v15854;

    // 0x140c783fc: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v15916;

    // 0x140c78416: mov rcx, qword ptr [rbp - 0x190]
    rcx = v16112;

    // 0x140c78422: mov rcx, r9
    rcx = v22890;

    // 0x140c78429: or rax, rcx
    rax = v23201;

    // 0x140c7844b: or rax, rcx
    rax = v23237;

    // 0x140c7844e: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v16498;

    // 0x140c7845c: or rax, rcx
    rax = v23253;

    // 0x140c7846c: mov rcx, qword ptr [rbp - 0x360]
    rcx = v16596;

    // 0x140c78477: or rax, rcx
    rax = v23285;

    // 0x140c7847a: mov rcx, qword ptr [rbp - 0x188]
    rcx = v16667;

    // 0x140c78492: or rax, rcx
    rax = v23301;

    // 0x140c784a2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v16801;

    // 0x140c784ad: or rax, rcx
    rax = v23335;

    // 0x140c784b0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v16799;

    // 0x140c784be: or rax, rcx
    rax = v23351;

    // 0x140c784ce: mov rcx, qword ptr [rbp - 0x120]
    rcx = v16996;

    // 0x140c784d9: or rax, rcx
    rax = v23383;

    // 0x140c784e6: mov r14, rax
    r14 = v23390;

    // 0x140c784e9: xor r14, r9
    r14 = v23397;

    // 0x140c784f0: mov rcx, r14
    rcx = v23408;

    // 0x140c784f7: mov r8, r14
    r8 = v23408;

    // 0x140c78501: movabs r15, 0x9c97145a629bb673
    r15 = 0x9c97145a629bb673;

    // 0x140c7850b: mov r12, rax
    r12 = v23390;

    // 0x140c7850e: xor r12, r15
    r12 = v23437;

    // 0x140c78511: imul r12, r15
    r12 = 0x33a3d7427d49b7a9;

    // 0x140c78515: mov rcx, r12
    rcx = v23448;

    // 0x140c7851c: mov rsi, r12
    rsi = v23448;

    // 0x140c78530: imul rsi, r15
    rsi = 0x4b2b7a53750a6a33;

    // 0x140c7854e: setne r14b
    r14 = 0x39a171e84e011f00;

    // 0x140c78559: xor rbx, r8
    rbx = v23516;

    // 0x140c78560: mov rcx, rbx
    rcx = v23531;

    // 0x140c78567: mov r9, rbx
    r9 = v23531;

    // 0x140c78592: setne bl
    rbx = 0xd547600389813200;

    // 0x140c78595: xor r13, r8
    r13 = v23588;

    // 0x140c78598: imul r13, r8
    r13 = 0x1df889a22f7e4fd1;

    // 0x140c7859c: mov rcx, r13
    rcx = v23599;

    // 0x140c785a3: mov r9, r13
    r9 = v23599;

    // 0x140c785ce: setne r9b
    r9 = 0x3193a3cfa3f2ef00;

    // 0x140c785d9: xor r10, rdx
    r10 = v23656;

    // 0x140c785e0: mov rcx, r10
    rcx = v23671;

    // 0x140c785e7: mov rdi, r10
    rdi = v23671;

    // 0x140c78612: mov rdi, rax
    rdi = v23390;

    // 0x140c78615: setne r10b
    r10 = 0x80091d945c048300;

    // 0x140c78620: xor rdi, rdx
    rdi = v23728;

    // 0x140c78623: imul rdi, rdx
    rdi = 0x33b7b9559d118959;

    // 0x140c78627: mov rcx, rdi
    rcx = v23745;

    // 0x140c7862e: mov r8, rdi
    r8 = v23745;

    // 0x140c7864f: movabs rdx, 0x19273559a4975cab
    rdx = 0x19273559a4975cab;

    // 0x140c78659: setne r8b
    r8 = 0xae6b919060b46100;

    // 0x140c78664: xor rax, rdx
    rax = v23802;

    // 0x140c78667: imul rax, rdx
    rax = 0x2989851f8b455a39;

    // 0x140c7866b: mov rcx, rax
    rcx = v23817;

    // 0x14049b4d9: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x14049b4de;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t282;
    *(uint8_t*)0x7fff001fee76 = t283;
    *(uint8_t*)0x7fff001fee75 = t284;
    *(uint8_t*)0x7fff001fee74 = t285;
    *(uint8_t*)0x7fff001fee73 = t286;
    *(uint8_t*)0x7fff001fee72 = t287;
    *(uint8_t*)0x7fff001fee71 = t288;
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
    *(uint8_t*)0x7fff001fee97 = t289;
    *(uint8_t*)0x7fff001fee96 = t290;
    *(uint8_t*)0x7fff001fee95 = t291;
    *(uint8_t*)0x7fff001fee94 = t292;
    *(uint8_t*)0x7fff001fee93 = t293;
    *(uint8_t*)0x7fff001fee92 = t294;
    *(uint8_t*)0x7fff001fee91 = t295;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t296;
    *(uint8_t*)0x7fff001feece = t297;
    *(uint8_t*)0x7fff001feecd = t298;
    *(uint8_t*)0x7fff001feecc = t299;
    *(uint8_t*)0x7fff001feecb = t300;
    *(uint8_t*)0x7fff001feeca = t301;
    *(uint8_t*)0x7fff001feec9 = t302;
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
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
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
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t317;
    *(uint8_t*)0x7fff001fef3e = t318;
    *(uint8_t*)0x7fff001fef3d = t319;
    *(uint8_t*)0x7fff001fef3c = t320;
    *(uint8_t*)0x7fff001fef3b = t321;
    *(uint8_t*)0x7fff001fef3a = t322;
    *(uint8_t*)0x7fff001fef39 = t323;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t324;
    *(uint8_t*)0x7fff001fef46 = t325;
    *(uint8_t*)0x7fff001fef45 = t326;
    *(uint8_t*)0x7fff001fef44 = t327;
    *(uint8_t*)0x7fff001fef43 = t328;
    *(uint8_t*)0x7fff001fef42 = t329;
    *(uint8_t*)0x7fff001fef41 = t330;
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
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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
    *(uint8_t*)0x7fff001fef97 = t338;
    *(uint8_t*)0x7fff001fef96 = t339;
    *(uint8_t*)0x7fff001fef95 = t340;
    *(uint8_t*)0x7fff001fef94 = t341;
    *(uint8_t*)0x7fff001fef93 = t342;
    *(uint8_t*)0x7fff001fef92 = t343;
    *(uint8_t*)0x7fff001fef91 = t344;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t345;
    *(uint8_t*)0x7fff001fef9e = t346;
    *(uint8_t*)0x7fff001fef9d = t347;
    *(uint8_t*)0x7fff001fef9c = t348;
    *(uint8_t*)0x7fff001fef9b = t349;
    *(uint8_t*)0x7fff001fef9a = t350;
    *(uint8_t*)0x7fff001fef99 = t351;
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
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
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

    // 0x14049b4e8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14253260c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14253261d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141180b65: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141180b74: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141180baa: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1fb33caf2cbfac3f;

    // 0x141180bbd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1fb33caf2cbfac40;

    // 0x141180bd4: mov qword ptr [rbp - 0x130], r14
    *(uint64_t*)0x7fff001fed00 = v2807;

    // 0x141180bff: cmp r8, rax
    *(bytes<0>*)<sym> = 0x351a2718a13bd1f;

    // 0x141180c12: cmp r8, rax
    *(bytes<0>*)<sym> = 0x351a2718a13bd20;

    // 0x141180c3a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t359;
    *(uint8_t*)0x7fff001fedde = t360;
    *(uint8_t*)0x7fff001feddd = t361;
    *(uint8_t*)0x7fff001feddc = t362;
    *(uint8_t*)0x7fff001feddb = t363;
    *(uint8_t*)0x7fff001fedda = t364;
    *(uint8_t*)0x7fff001fedd9 = t365;
    *(uint64_t*)0x7fff001fedd8 = v2972;

    // 0x141180c46: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2993;

    // 0x141180c51: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v2940;

    // 0x141180c5d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3029;

    // 0x141180c66: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t366;
    *(uint8_t*)0x7fff001fed3e = t367;
    *(uint8_t*)0x7fff001fed3d = t368;
    *(uint8_t*)0x7fff001fed3c = t369;
    *(uint8_t*)0x7fff001fed3b = t370;
    *(uint8_t*)0x7fff001fed3a = t371;
    *(uint8_t*)0x7fff001fed39 = t372;
    *(uint64_t*)0x7fff001fed38 = v3042;

    // 0x141180c72: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3055;

    // 0x141180c80: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3070;

    // 0x141180c8c: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3083;

    // 0x141180c9b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t373;
    *(uint8_t*)0x7fff001fee0e = t374;
    *(uint8_t*)0x7fff001fee0d = t375;
    *(uint8_t*)0x7fff001fee0c = t376;
    *(uint8_t*)0x7fff001fee0b = t377;
    *(uint8_t*)0x7fff001fee0a = t378;
    *(uint8_t*)0x7fff001fee09 = t379;
    *(uint64_t*)0x7fff001fee08 = v3096;

    // 0x141180ca7: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t380;
    *(uint8_t*)0x7fff001fed9e = t381;
    *(uint8_t*)0x7fff001fed9d = t382;
    *(uint8_t*)0x7fff001fed9c = t383;
    *(uint8_t*)0x7fff001fed9b = t384;
    *(uint8_t*)0x7fff001fed9a = t385;
    *(uint8_t*)0x7fff001fed99 = t386;
    *(uint64_t*)0x7fff001fed98 = v3109;

    // 0x141180cb6: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3122;

    // 0x141180cc2: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t387;
    *(uint8_t*)0x7fff001fed1e = t388;
    *(uint8_t*)0x7fff001fed1d = t389;
    *(uint8_t*)0x7fff001fed1c = t390;
    *(uint8_t*)0x7fff001fed1b = t391;
    *(uint8_t*)0x7fff001fed1a = t392;
    *(uint8_t*)0x7fff001fed19 = t393;
    *(uint64_t*)0x7fff001fed18 = v3135;

    // 0x141180cd1: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t394;
    *(uint8_t*)0x7fff001fed96 = t395;
    *(uint8_t*)0x7fff001fed95 = t396;
    *(uint8_t*)0x7fff001fed94 = t397;
    *(uint8_t*)0x7fff001fed93 = t398;
    *(uint8_t*)0x7fff001fed92 = t399;
    *(uint8_t*)0x7fff001fed91 = t400;
    *(uint64_t*)0x7fff001fed90 = v3148;

    // 0x141180ce0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t401;
    *(uint8_t*)0x7fff001fed16 = t402;
    *(uint8_t*)0x7fff001fed15 = t403;
    *(uint8_t*)0x7fff001fed14 = t404;
    *(uint8_t*)0x7fff001fed13 = t405;
    *(uint8_t*)0x7fff001fed12 = t406;
    *(uint8_t*)0x7fff001fed11 = t407;
    *(uint64_t*)0x7fff001fed10 = v3161;

    // 0x141180cef: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t408;
    *(uint8_t*)0x7fff001fed0e = t409;
    *(uint8_t*)0x7fff001fed0d = t410;
    *(uint8_t*)0x7fff001fed0c = t411;
    *(uint8_t*)0x7fff001fed0b = t412;
    *(uint8_t*)0x7fff001fed0a = t413;
    *(uint8_t*)0x7fff001fed09 = t414;
    *(uint64_t*)0x7fff001fed08 = v3174;

    // 0x141180d04: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3189;

    // 0x141180d61: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3297;

    // 0x141180d74: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t415;
    *(uint8_t*)0x7fff001fee26 = t416;
    *(uint8_t*)0x7fff001fee25 = t417;
    *(uint8_t*)0x7fff001fee24 = t418;
    *(uint8_t*)0x7fff001fee23 = t419;
    *(uint8_t*)0x7fff001fee22 = t420;
    *(uint8_t*)0x7fff001fee21 = t421;
    *(uint64_t*)0x7fff001fee20 = v3068;

    // 0x141180d87: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa95af3dc113d117a;

    // 0x141180d8e: mov dword ptr [rbp - 0x80], esi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x141180d9f: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3391;

    // 0x141180df3: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t422;
    *(uint8_t*)0x7fff001fede6 = t423;
    *(uint8_t*)0x7fff001fede5 = t424;
    *(uint8_t*)0x7fff001fede4 = t425;
    *(uint8_t*)0x7fff001fede3 = t426;
    *(uint8_t*)0x7fff001fede2 = t427;
    *(uint8_t*)0x7fff001fede1 = t428;
    *(uint64_t*)0x7fff001fede0 = v3487;

    // 0x141180e3e: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141180ea9: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x141180ebc: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0xedac0001;

    // 0x141180ece: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x40000009;

    // 0x141180ed7: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3772;

    // 0x141180f2e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x53f34ae1bd081bdf;

    // 0x141180f3f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3888;

    // 0x141181037: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4177;

    // 0x141181086: mov qword ptr [rcx + r10], r11
    *(uint64_t*)0x7fff001fecf8 = v3270;

    // 0x14118108a: and r8d, r9d
    *(bytes<0>*)<sym> = t429;

    // 0x14118108d: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t430;
    *(uint8_t*)0x7fff001fee1e = t431;
    *(uint8_t*)0x7fff001fee1d = t432;
    *(uint8_t*)0x7fff001fee1c = t433;
    *(uint8_t*)0x7fff001fee1b = t434;
    *(uint8_t*)0x7fff001fee1a = t435;
    *(uint8_t*)0x7fff001fee19 = t436;
    *(uint64_t*)0x7fff001fee18 = v4279;

    // 0x14118117c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4565;

    // 0x1411811ce: mov word ptr [rdi + rcx], bx
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x1;
    *(uint16_t*)0x0 = 0x1;

    // 0x1411811e9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5bd2220eb095721e;

    // 0x14118122b: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v4753;

    // 0x14118132f: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v4700;

    // 0x14118135d: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5106;

    // 0x141181397: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v5190;

    // 0x1411813f6: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5289;

    // 0x1411813fd: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t437;
    *(uint8_t*)0x7fff001fedc6 = t438;
    *(uint8_t*)0x7fff001fedc5 = t439;
    *(uint8_t*)0x7fff001fedc4 = t440;
    *(uint8_t*)0x7fff001fedc3 = t441;
    *(uint8_t*)0x7fff001fedc2 = t442;
    *(uint8_t*)0x7fff001fedc1 = t443;
    *(uint64_t*)0x7fff001fedc0 = v5336;

    // 0x141181418: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5369;

    // 0x141181420: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v5387;

    // 0x141181464: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v5474;

    // 0x14118146f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t444;
    *(uint8_t*)0x7fff001fed56 = t445;
    *(uint8_t*)0x7fff001fed55 = t446;
    *(uint8_t*)0x7fff001fed54 = t447;
    *(uint8_t*)0x7fff001fed53 = t448;
    *(uint8_t*)0x7fff001fed52 = t449;
    *(uint8_t*)0x7fff001fed51 = t450;
    *(uint64_t*)0x7fff001fed50 = v5496;

    // 0x14118148a: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v5522;

    // 0x1411814c1: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5587;

    // 0x1411814cb: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5606;

    // 0x1411814d3: mov eax, r15d
    *(bytes<0>*)<sym> = t451;

    // 0x1411814d6: and eax, 0x2aefc
    *(bytes<0>*)<sym> = t452;

    // 0x1411814db: add eax, eax
    *(bytes<0>*)<sym> = t453;

    // 0x1411814e2: lea edx, [r15 + rcx]
    *(bytes<0>*)<sym> = t454;

    // 0x1411814eb: and edx, esi
    *(bytes<0>*)<sym> = t455;

    // 0x1411814ed: neg eax
    *(bytes<0>*)<sym> = t456;

    // 0x1411814ef: lea r9d, [r15 + rax]
    *(bytes<0>*)<sym> = t457;

    // 0x1411814f3: add r9d, 0x12aefc
    *(bytes<0>*)<sym> = t458;

    // 0x1411814fa: and r9d, esi
    *(bytes<0>*)<sym> = t459;

    // 0x14118150b: and r10d, 0x1fdcfb
    *(bytes<0>*)<sym> = t460;

    // 0x141181514: cmp edx, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x14118151d: cmp r9d, edx
    *(bytes<0>*)<sym> = t462;

    // 0x141181524: add eax, esi
    *(bytes<0>*)<sym> = t463;

    // 0x141181526: mov ebx, esi
    *(bytes<0>*)<sym> = t464;

    // 0x141181528: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = t464;

    // 0x141181530: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t465;

    // 0x141181535: sub esi, r10d
    *(bytes<0>*)<sym> = t466;

    // 0x141181538: sub esi, r14d
    *(bytes<0>*)<sym> = t467;

    // 0x14118154a: and edi, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x14118154c: and r11d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x14118155d: and r12d, 0x134161
    *(bytes<0>*)<sym> = t470;

    // 0x141181566: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t471;

    // 0x14118156f: mov ecx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x141181571: and ecx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x141181575: cmp edi, edx
    *(bytes<0>*)<sym> = t474;

    // 0x14118157a: or ecx, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x14118157c: mov eax, r14d
    *(bytes<0>*)<sym> = t476;

    // 0x14118157f: mov dword ptr [rbp - 0xb4], r14d
    *(uint8_t*)0x7fff001fed7c = t477;
    *(uint32_t*)0x7fff001fed7c = t476;

    // 0x141181586: add r10d, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x141181589: neg r10d
    *(bytes<0>*)<sym> = t479;

    // 0x14118158e: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t480;

    // 0x141181598: mov r14d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x14118159b: and r14d, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1411815a1: cmp r11d, edi
    *(bytes<0>*)<sym> = t483;

    // 0x1411815a8: add ecx, r8d
    *(bytes<0>*)<sym> = t484;

    // 0x1411815ab: or r14d, r10d
    *(bytes<0>*)<sym> = t485;

    // 0x1411815b4: lea eax, [rcx + r11]
    *(bytes<0>*)<sym> = t486;

    // 0x1411815ba: sub eax, r12d
    *(bytes<0>*)<sym> = t487;

    // 0x1411815bd: sub eax, r14d
    *(bytes<0>*)<sym> = t488;

    // 0x1411815e2: xor r15d, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1411815ea: and edi, eax
    *(bytes<0>*)<sym> = t490;

    // 0x1411815ec: and r13d, eax
    *(bytes<0>*)<sym> = t491;

    // 0x1411815ef: cmp edi, r11d
    *(bytes<0>*)<sym> = t492;

    // 0x1411815fd: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t493;

    // 0x141181617: add r14d, r12d
    *(bytes<0>*)<sym> = t494;

    // 0x14118161a: neg r14d
    *(bytes<0>*)<sym> = t495;

    // 0x14118161d: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t496;

    // 0x14118162a: cmp r13d, edi
    *(bytes<0>*)<sym> = t497;

    // 0x141181644: mov dword ptr [rsi + rdi], ebx
    *(uint8_t*)0x7 = 0x40;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x9;
    *(uint32_t*)0x4 = 0x40000009;

    // 0x14118164b: movzx eax, dl
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x14118165d: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t500;
    *(uint8_t*)0x7fff001fee16 = t501;
    *(uint8_t*)0x7fff001fee15 = t502;
    *(uint8_t*)0x7fff001fee14 = t503;
    *(uint8_t*)0x7fff001fee13 = t504;
    *(uint8_t*)0x7fff001fee12 = t505;
    *(uint8_t*)0x7fff001fee11 = t506;
    *(uint64_t*)0x7fff001fee10 = v6241;

    // 0x14118167a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6265;

    // 0x1411816b5: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t507;
    *(uint8_t*)0x7fff001fee0e = t508;
    *(uint8_t*)0x7fff001fee0d = t509;
    *(uint8_t*)0x7fff001fee0c = t510;
    *(uint8_t*)0x7fff001fee0b = t434;
    *(uint8_t*)0x7fff001fee0a = t435;
    *(uint8_t*)0x7fff001fee09 = t436;
    *(uint64_t*)0x7fff001fee08 = v6334;

    // 0x141181783: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6547;

    // 0x14118178e: mov edx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x141181795: and edx, esi
    *(bytes<0>*)<sym> = t512;

    // 0x14118179e: lea ebx, [rax - 1]
    *(bytes<0>*)<sym> = t513;

    // 0x1411817a1: and ebx, esi
    *(bytes<0>*)<sym> = t514;

    // 0x1411817a6: cmp ebx, esi
    *(bytes<0>*)<sym> = t515;

    // 0x1411817ae: cmp edx, ebx
    *(bytes<0>*)<sym> = t516;

    // 0x1411817b4: lea r14d, [r10 + r8]
    *(bytes<0>*)<sym> = t517;

    // 0x1411817bb: sub r11d, edi
    *(bytes<0>*)<sym> = t518;

    // 0x1411817c5: mov edx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x1411817c7: and edx, 0x1fffff
    *(bytes<0>*)<sym> = t519;

    // 0x1411817d0: and r9d, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1411817d7: mov r11d, eax
    *(bytes<0>*)<sym> = t521;

    // 0x1411817da: or r11d, 0x3f
    *(bytes<0>*)<sym> = t522;

    // 0x1411817e0: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t523;

    // 0x1411817ea: mov r14d, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x1411817ed: and r14d, r10d
    *(bytes<0>*)<sym> = t525;

    // 0x1411817f0: lea r12d, [r10 + r8]
    *(bytes<0>*)<sym> = t517;

    // 0x1411817f4: dec r12d
    *(bytes<0>*)<sym> = t526;

    // 0x1411817f7: and r12d, esi
    *(bytes<0>*)<sym> = t527;

    // 0x1411817fd: cmp r12d, esi
    *(bytes<0>*)<sym> = t528;

    // 0x141181804: or r14d, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x141181807: cmp r9d, r12d
    *(bytes<0>*)<sym> = t530;

    // 0x14118180a: lea r12d, [r14 + rax + 0x3f]
    *(bytes<0>*)<sym> = t531;

    // 0x141181816: add r9d, eax
    *(bytes<0>*)<sym> = t532;

    // 0x141181829: movzx edi, dil
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x141181830: and r14d, esi
    *(bytes<0>*)<sym> = t535;

    // 0x141181833: sub r12d, r11d
    *(bytes<0>*)<sym> = t536;

    // 0x141181836: sub r12d, edi
    *(bytes<0>*)<sym> = t537;

    // 0x141181839: and esi, r12d
    *(bytes<0>*)<sym> = t538;

    // 0x141181849: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t539;

    // 0x141181856: cmp r14d, 0x3f
    *(bytes<0>*)<sym> = t540;

    // 0x141181861: add r11d, edi
    *(bytes<0>*)<sym> = t541;

    // 0x141181864: neg r11d
    *(bytes<0>*)<sym> = t542;

    // 0x141181867: test r11d, 0x1fffc1
    *(bytes<0>*)<sym> = t543;

    // 0x141181874: cmp esi, r14d
    *(bytes<0>*)<sym> = t544;

    // 0x141181882: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t545;
    *(uint8_t*)0x7fff001fee46 = t546;
    *(uint8_t*)0x7fff001fee45 = t547;
    *(uint8_t*)0x7fff001fee44 = t548;
    *(uint8_t*)0x7fff001fee43 = t549;
    *(uint8_t*)0x7fff001fee42 = t550;
    *(uint8_t*)0x7fff001fee41 = t551;
    *(uint64_t*)0x7fff001fee40 = v6966;

    // 0x14118188c: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t552;
    *(uint8_t*)0x7fff001fee4e = t553;
    *(uint8_t*)0x7fff001fee4d = t554;
    *(uint8_t*)0x7fff001fee4c = t555;
    *(uint8_t*)0x7fff001fee4b = t556;
    *(uint8_t*)0x7fff001fee4a = t557;
    *(uint8_t*)0x7fff001fee49 = t558;
    *(uint64_t*)0x7fff001fee48 = v6979;

    // 0x141181897: mov qword ptr [r9 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6992;

    // 0x14118189f: mov qword ptr [r9 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7005;

    // 0x1411818a3: mov qword ptr [r9 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t559;
    *(uint8_t*)0x7fff001fee76 = t560;
    *(uint8_t*)0x7fff001fee75 = t561;
    *(uint8_t*)0x7fff001fee74 = t562;
    *(uint8_t*)0x7fff001fee73 = t563;
    *(uint8_t*)0x7fff001fee72 = t564;
    *(uint8_t*)0x7fff001fee71 = t565;
    *(uint64_t*)0x7fff001fee70 = v6385;

    // 0x1411818a7: mov qword ptr [r9 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t566;
    *(uint8_t*)0x7fff001fee96 = t567;
    *(uint8_t*)0x7fff001fee95 = t568;
    *(uint8_t*)0x7fff001fee94 = t569;
    *(uint8_t*)0x7fff001fee93 = t570;
    *(uint8_t*)0x7fff001fee92 = t571;
    *(uint8_t*)0x7fff001fee91 = t572;
    *(uint64_t*)0x7fff001fee90 = v6490;

    // 0x1411818af: mov qword ptr [r9 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v7040;

    // 0x1411818b3: mov qword ptr [r9 + 0x60], rcx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v6566;

    // 0x1411818c0: movzx eax, al
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x14118190e: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t575;
    *(uint8_t*)0x7fff001fedde = t576;
    *(uint8_t*)0x7fff001feddd = t577;
    *(uint8_t*)0x7fff001feddc = t578;
    *(uint8_t*)0x7fff001feddb = t434;
    *(uint8_t*)0x7fff001fedda = t435;
    *(uint8_t*)0x7fff001fedd9 = t436;
    *(uint64_t*)0x7fff001fedd8 = v7149;

    // 0x141181920: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t579;
    *(uint8_t*)0x7fff001fee26 = t580;
    *(uint8_t*)0x7fff001fee25 = t581;
    *(uint8_t*)0x7fff001fee24 = t582;
    *(uint8_t*)0x7fff001fee23 = t583;
    *(uint8_t*)0x7fff001fee22 = t584;
    *(uint8_t*)0x7fff001fee21 = t585;
    *(uint64_t*)0x7fff001fee20 = v7178;

    // 0x14118192b: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t586;
    *(uint8_t*)0x7fff001fef2e = t587;
    *(uint8_t*)0x7fff001fef2d = t588;
    *(uint8_t*)0x7fff001fef2c = t589;
    *(uint8_t*)0x7fff001fef2b = t590;
    *(uint8_t*)0x7fff001fef2a = t591;
    *(uint8_t*)0x7fff001fef29 = t592;
    *(uint64_t*)0x7fff001fef28 = v7200;

    // 0x141181954: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v7240;

    // 0x141181981: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t593;
    *(uint8_t*)0x7fff001fed9e = t594;
    *(uint8_t*)0x7fff001fed9d = t595;
    *(uint8_t*)0x7fff001fed9c = t596;
    *(uint8_t*)0x7fff001fed9b = t597;
    *(uint8_t*)0x7fff001fed9a = t598;
    *(uint8_t*)0x7fff001fed99 = t599;
    *(uint64_t*)0x7fff001fed98 = v7293;

    // 0x1411819a8: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v7320;

    // 0x1411819ff: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t600;
    *(uint8_t*)0x7fff001fee2e = t601;
    *(uint8_t*)0x7fff001fee2d = t602;
    *(uint8_t*)0x7fff001fee2c = t603;
    *(uint8_t*)0x7fff001fee2b = t604;
    *(uint8_t*)0x7fff001fee2a = t605;
    *(uint8_t*)0x7fff001fee29 = t606;
    *(uint64_t*)0x7fff001fee28 = v7399;

    // 0x141181a14: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7427;

    // 0x141181a2c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t607;
    *(uint8_t*)0x7fff001fed96 = t608;
    *(uint8_t*)0x7fff001fed95 = t609;
    *(uint8_t*)0x7fff001fed94 = t610;
    *(uint8_t*)0x7fff001fed93 = t611;
    *(uint8_t*)0x7fff001fed92 = t612;
    *(uint8_t*)0x7fff001fed91 = t613;
    *(uint64_t*)0x7fff001fed90 = v7460;

    // 0x141181a96: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t614;
    *(uint8_t*)0x7fff001fee1e = t615;
    *(uint8_t*)0x7fff001fee1d = t616;
    *(uint8_t*)0x7fff001fee1c = t617;
    *(uint8_t*)0x7fff001fee1b = t618;
    *(uint8_t*)0x7fff001fee1a = t619;
    *(uint8_t*)0x7fff001fee19 = t620;
    *(uint64_t*)0x7fff001fee18 = v7563;

    // 0x141181acd: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7640;

    // 0x141181b0e: mov qword ptr [rdi + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t621;
    *(uint8_t*)0x7fff001fef46 = t622;
    *(uint8_t*)0x7fff001fef45 = t623;
    *(uint8_t*)0x7fff001fef44 = t624;
    *(uint8_t*)0x7fff001fef43 = t625;
    *(uint8_t*)0x7fff001fef42 = t626;
    *(uint8_t*)0x7fff001fef41 = t627;
    *(uint64_t*)0x7fff001fef40 = v7704;

    // 0x141181bca: mov qword ptr [rsi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t628;
    *(uint8_t*)0x7fff001fef66 = t629;
    *(uint8_t*)0x7fff001fef65 = t630;
    *(uint8_t*)0x7fff001fef64 = t631;
    *(uint8_t*)0x7fff001fef63 = t632;
    *(uint8_t*)0x7fff001fef62 = t633;
    *(uint8_t*)0x7fff001fef61 = t634;
    *(uint64_t*)0x7fff001fef60 = v7898;

    // 0x141181bf6: mov qword ptr [rsi + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t635;
    *(uint8_t*)0x7fff001fef9e = t636;
    *(uint8_t*)0x7fff001fef9d = t637;
    *(uint8_t*)0x7fff001fef9c = t638;
    *(uint8_t*)0x7fff001fef9b = t639;
    *(uint8_t*)0x7fff001fef9a = t640;
    *(uint8_t*)0x7fff001fef99 = t641;
    *(uint64_t*)0x7fff001fef98 = v7969;

    // 0x141181c3e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t642;
    *(uint8_t*)0x7fff001fefb6 = t643;
    *(uint8_t*)0x7fff001fefb5 = t644;
    *(uint8_t*)0x7fff001fefb4 = t645;
    *(uint8_t*)0x7fff001fefb3 = t646;
    *(uint8_t*)0x7fff001fefb2 = t647;
    *(uint8_t*)0x7fff001fefb1 = t648;
    *(uint64_t*)0x7fff001fefb0 = v8049;

    // 0x141181c9e: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x90;
    *(uint8_t*)0x7fff001fefde = 0x2e;
    *(uint8_t*)0x7fff001fefdd = 0xfa;
    *(uint8_t*)0x7fff001fefdc = 0xd2;
    *(uint8_t*)0x7fff001fefdb = 0xd8;
    *(uint8_t*)0x7fff001fefda = 0x61;
    *(uint8_t*)0x7fff001fefd9 = 0xf4;
    *(uint64_t*)0x7fff001fefd8 = v8166;

    // 0x140c756e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t649;
    *(uint8_t*)0x7fff001fee36 = t650;
    *(uint8_t*)0x7fff001fee35 = t651;
    *(uint8_t*)0x7fff001fee34 = t652;
    *(uint8_t*)0x7fff001fee33 = t653;
    *(uint8_t*)0x7fff001fee32 = t654;
    *(uint8_t*)0x7fff001fee31 = t655;
    *(uint64_t*)0x7fff001fee30 = v8281;

    // 0x140c756fc: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v8308;

    // 0x140c75708: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8321;

    // 0x140c75724: mov qword ptr [rbp - 0x480], rcx
    *(uint8_t*)0x7fff001fe9b7 = 0x57;
    *(uint8_t*)0x7fff001fe9b6 = 0x8d;
    *(uint8_t*)0x7fff001fe9b5 = 0x77;
    *(uint8_t*)0x7fff001fe9b4 = 0xb6;
    *(uint8_t*)0x7fff001fe9b3 = 0x76;
    *(uint8_t*)0x7fff001fe9b2 = 0x52;
    *(uint8_t*)0x7fff001fe9b1 = 0x23;
    *(uint64_t*)0x7fff001fe9b0 = v8345;

    // 0x140c7573b: mov qword ptr [rbp - 0x478], rax
    *(uint8_t*)0x7fff001fe9bf = 0x59;
    *(uint8_t*)0x7fff001fe9be = 0xec;
    *(uint8_t*)0x7fff001fe9bd = 0x94;
    *(uint8_t*)0x7fff001fe9bc = 0x7c;
    *(uint8_t*)0x7fff001fe9bb = 0x24;
    *(uint8_t*)0x7fff001fe9ba = 0x2;
    *(uint8_t*)0x7fff001fe9b9 = 0xa3;
    *(uint64_t*)0x7fff001fe9b8 = v8366;

    // 0x140c757ca: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8532;

    // 0x140c757e1: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v8450;

    // 0x140c7580d: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v8444;

    // 0x140c75821: mov byte ptr [rbp - 0x2b], bl
    *(uint8_t*)0x7fff001fee05 = 0x1;

    // 0x140c7586d: mov dword ptr [rbp - 0x348], ebx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x1;
    *(uint32_t*)0x7fff001feae8 = 0x1;

    // 0x140c75878: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8735;

    // 0x140c75890: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3548ff0593ce366;

    // 0x140c75897: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8774;

    // 0x140c758bc: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x90;
    *(uint8_t*)0x7fff001fed7e = 0x2e;
    *(uint8_t*)0x7fff001fed7d = 0xfa;
    *(uint8_t*)0x7fff001fed7c = 0xd2;
    *(uint8_t*)0x7fff001fed7b = 0xd8;
    *(uint8_t*)0x7fff001fed7a = 0x61;
    *(uint8_t*)0x7fff001fed79 = 0xf4;
    *(uint64_t*)0x7fff001fed78 = v8334;

    // 0x140c758ce: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x1;
    *(uint8_t*)0x7fff001febf3 = 0x40;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x3d;
    *(uint64_t*)0x7fff001febf0 = v8836;

    // 0x140c758d8: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = 0x69;
    *(uint8_t*)0x7fff001feb6e = 0xce;
    *(uint8_t*)0x7fff001feb6d = 0xf8;
    *(uint8_t*)0x7fff001feb6c = 0xef;
    *(uint8_t*)0x7fff001feb6b = 0x8c;
    *(uint8_t*)0x7fff001feb6a = 0xd4;
    *(uint8_t*)0x7fff001feb69 = 0x55;
    *(uint64_t*)0x7fff001feb68 = v8849;

    // 0x140c758ec: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v8870;

    // 0x140c758fb: mov qword ptr [rbp - 0x430], rsi
    *(uint8_t*)0x7fff001fea07 = t656;
    *(uint8_t*)0x7fff001fea06 = t657;
    *(uint8_t*)0x7fff001fea05 = t658;
    *(uint8_t*)0x7fff001fea04 = t659;
    *(uint8_t*)0x7fff001fea03 = t660;
    *(uint8_t*)0x7fff001fea02 = t661;
    *(uint8_t*)0x7fff001fea01 = t662;
    *(uint64_t*)0x7fff001fea00 = v8891;

    // 0x140c7590f: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x72;
    *(uint8_t*)0x7fff001feb66 = 0x11;
    *(uint8_t*)0x7fff001feb65 = 0xec;
    *(uint8_t*)0x7fff001feb64 = 0x3e;
    *(uint8_t*)0x7fff001feb63 = 0x3e;
    *(uint8_t*)0x7fff001feb62 = 0xaa;
    *(uint8_t*)0x7fff001feb61 = 0xf7;
    *(uint64_t*)0x7fff001feb60 = v8912;

    // 0x140c75923: mov qword ptr [rbp - 0x440], rsi
    *(uint8_t*)0x7fff001fe9f7 = 0x66;
    *(uint8_t*)0x7fff001fe9f6 = 0x2c;
    *(uint8_t*)0x7fff001fe9f5 = 0xc;
    *(uint8_t*)0x7fff001fe9f4 = 0x74;
    *(uint8_t*)0x7fff001fe9f3 = 0xdc;
    *(uint8_t*)0x7fff001fe9f2 = 0x2c;
    *(uint8_t*)0x7fff001fe9f1 = 0x49;
    *(uint64_t*)0x7fff001fe9f0 = v8932;

    // 0x140c75932: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = t663;
    *(uint8_t*)0x7fff001feb76 = t664;
    *(uint8_t*)0x7fff001feb75 = t665;
    *(uint8_t*)0x7fff001feb74 = t666;
    *(uint8_t*)0x7fff001feb73 = t667;
    *(uint8_t*)0x7fff001feb72 = t668;
    *(uint8_t*)0x7fff001feb71 = t669;
    *(uint64_t*)0x7fff001feb70 = v8953;

    // 0x140c75950: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8985;

    // 0x140c7596c: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = t670;
    *(uint8_t*)0x7fff001feafe = t671;
    *(uint8_t*)0x7fff001feafd = t672;
    *(uint8_t*)0x7fff001feafc = t673;
    *(uint8_t*)0x7fff001feafb = t674;
    *(uint8_t*)0x7fff001feafa = t675;
    *(uint8_t*)0x7fff001feaf9 = t676;
    *(uint64_t*)0x7fff001feaf8 = v9023;

    // 0x140c75978: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = t677;
    *(uint8_t*)0x7fff001feb0e = t678;
    *(uint8_t*)0x7fff001feb0d = t679;
    *(uint8_t*)0x7fff001feb0c = t680;
    *(uint8_t*)0x7fff001feb0b = t681;
    *(uint8_t*)0x7fff001feb0a = t682;
    *(uint8_t*)0x7fff001feb09 = t683;
    *(uint64_t*)0x7fff001feb08 = v9036;

    // 0x140c75987: mov qword ptr [rbp - 0x438], rcx
    *(uint8_t*)0x7fff001fe9ff = t684;
    *(uint8_t*)0x7fff001fe9fe = t685;
    *(uint8_t*)0x7fff001fe9fd = t686;
    *(uint8_t*)0x7fff001fe9fc = t687;
    *(uint8_t*)0x7fff001fe9fb = t688;
    *(uint8_t*)0x7fff001fe9fa = t689;
    *(uint8_t*)0x7fff001fe9f9 = t690;
    *(uint64_t*)0x7fff001fe9f8 = v9049;

    // 0x140c75996: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t691;
    *(uint8_t*)0x7fff001fec1e = t692;
    *(uint8_t*)0x7fff001fec1d = t693;
    *(uint8_t*)0x7fff001fec1c = t694;
    *(uint8_t*)0x7fff001fec1b = t695;
    *(uint8_t*)0x7fff001fec1a = t696;
    *(uint8_t*)0x7fff001fec19 = t697;
    *(uint64_t*)0x7fff001fec18 = v9062;

    // 0x140c7599d: mov ecx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t698;

    // 0x140c759a5: mov qword ptr [rbp - 0x428], rcx
    *(uint8_t*)0x7fff001fea0f = t699;
    *(uint8_t*)0x7fff001fea0e = t700;
    *(uint8_t*)0x7fff001fea0d = t701;
    *(uint8_t*)0x7fff001fea0c = t702;
    *(uint8_t*)0x7fff001fea0b = t639;
    *(uint8_t*)0x7fff001fea0a = t640;
    *(uint8_t*)0x7fff001fea09 = t641;
    *(uint64_t*)0x7fff001fea08 = v9076;

    // 0x140c759b4: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v9089;

    // 0x140c759c3: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v9102;

    // 0x140c759d2: mov qword ptr [rbp - 0x470], rcx
    *(uint8_t*)0x7fff001fe9c7 = t703;
    *(uint8_t*)0x7fff001fe9c6 = t704;
    *(uint8_t*)0x7fff001fe9c5 = t705;
    *(uint8_t*)0x7fff001fe9c4 = t706;
    *(uint8_t*)0x7fff001fe9c3 = t707;
    *(uint8_t*)0x7fff001fe9c2 = t708;
    *(uint8_t*)0x7fff001fe9c1 = t709;
    *(uint64_t*)0x7fff001fe9c0 = v9115;

    // 0x140c759e1: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v9128;

    // 0x140c759f0: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v9141;

    // 0x140c75a1b: cmp ax, 1
    *(bytes<0>*)<sym> = 0xffff;

    // 0x140c75a22: cmp bx, ax
    *(bytes<0>*)<sym> = 0x60;

    // 0x140c75a6d: mov qword ptr [rbp - 0x388], r12
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x7f;
    *(uint8_t*)0x7fff001feaac = 0xff;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x1f;
    *(uint8_t*)0x7fff001feaa9 = 0xee;
    *(uint64_t*)0x7fff001feaa8 = v7988;

    // 0x140c75b39: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v9587;

    // 0x140c75baf: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v9635;

    // 0x140c75c0c: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v9834;

    // 0x140c75c1f: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9849;

    // 0x140c75c39: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9677;

    // 0x140c75cc3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd4bed6c61661df0;

    // 0x140c75cc9: mov byte ptr [rbp - 0xa], dl
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x140c75d05: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe3a695255d6bf36f;

    // 0x140c75d0c: mov byte ptr [rbp - 0xb], sil
    *(uint8_t*)0x7fff001fee25 = 0x1;

    // 0x140c75d46: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6ec2e28666837766;

    // 0x140c75d4c: mov byte ptr [rbp - 9], cl
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x140c75d87: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10296;

    // 0x140c75d8e: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v10314;

    // 0x140c75e1a: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe5406f61fb497fe4;

    // 0x140c75e23: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v10474;

    // 0x140c75e65: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa899ed9093e57e76;

    // 0x140c75e6e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10564;

    // 0x140c75eb3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x641f340c87c7bcd2;

    // 0x140c75eca: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10665;

    // 0x140c75ee2: mov qword ptr [rbp - 0x450], rax
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v10698;

    // 0x140c75f61: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd92f083f7fdeb1bd;

    // 0x140c75fa4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x45a8cbf74c4f5bd1;

    // 0x140c75fe3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf8b77576e87fc2d0;

    // 0x140c75ffc: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v11030;

    // 0x140c760c3: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x140c760d3: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11133;

    // 0x140c760fc: mov qword ptr [rbp - 0x220], r8
    *(uint8_t*)0x7fff001fec17 = 0xf2;
    *(uint8_t*)0x7fff001fec16 = 0x72;
    *(uint8_t*)0x7fff001fec15 = 0x1b;
    *(uint8_t*)0x7fff001fec14 = 0xb2;
    *(uint8_t*)0x7fff001fec13 = 0x8d;
    *(uint8_t*)0x7fff001fec12 = 0xd5;
    *(uint8_t*)0x7fff001fec11 = 0xdd;
    *(uint64_t*)0x7fff001fec10 = v11229;

    // 0x140c76118: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11380;

    // 0x140c7615c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa799ecabca0cdd11;

    // 0x140c76171: mov dword ptr [rbp - 0x1e0], ecx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x140c7617b: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11488;

    // 0x140c76187: mov qword ptr [rbp - 0x1f8], rax
    *(uint64_t*)0x7fff001fec38 = v11508;

    // 0x140c7621b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6a5bcfd510673f64;

    // 0x140c76224: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v11693;

    // 0x140c76266: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4d91b4e26bb8e360;

    // 0x140c762a4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xceea952e6b11bc8d;

    // 0x140c762b3: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v11874;

    // 0x140c762de: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11928;

    // 0x140c76414: mov qword ptr [rbp - 0x318], rax
    *(uint64_t*)0x7fff001feb18 = v12269;

    // 0x140c7642b: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x5a;
    *(uint8_t*)0x7fff001feb36 = 0x14;
    *(uint8_t*)0x7fff001feb35 = 0x8b;
    *(uint8_t*)0x7fff001feb34 = 0x70;
    *(uint8_t*)0x7fff001feb33 = 0xe4;
    *(uint8_t*)0x7fff001feb32 = 0x51;
    *(uint8_t*)0x7fff001feb31 = 0x80;
    *(uint64_t*)0x7fff001feb30 = v12297;

    // 0x140c7648b: mov qword ptr [rbp - 0x200], r9
    *(uint64_t*)0x7fff001fec30 = v12424;

    // 0x140c76492: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c764a8: cmp bl, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c764b4: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v12480;

    // 0x140c764d9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v12516;

    // 0x140c764fa: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v12561;

    // 0x140c76532: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76538: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c76542: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12686;

    // 0x140c7658c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12760;

    // 0x140c765b8: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c765c3: mov byte ptr [rbp - 0x2e], bl
    *(uint8_t*)0x7fff001fee02 = 0x0;

    // 0x140c765c6: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c765ce: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12878;

    // 0x140c76604: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v12942;

    // 0x140c76639: mov byte ptr [rbp - 0x22], bl
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x140c7663c: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76642: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c7664c: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v13067;

    // 0x140c766ce: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd88fd35eff0256d6;

    // 0x140c766d5: mov qword ptr [rbp - 0x2e0], rdi
    *(uint64_t*)0x7fff001feb50 = v13229;

    // 0x140c76717: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc1e6bc5f941fec84;

    // 0x140c7671e: mov qword ptr [rbp - 0x2d8], rsi
    *(uint64_t*)0x7fff001feb58 = v13317;

    // 0x140c7675d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3ffd5d663445c613;

    // 0x140c76763: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint64_t*)0x7fff001feb78 = v13403;

    // 0x140c76775: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v12743;

    // 0x140c76785: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v13454;

    // 0x140c7679f: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c767aa: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c767b0: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v13541;

    // 0x140c767c6: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x140c767e1: mov dword ptr [rbp - 0x1a0], eax
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x140c76801: mov qword ptr [rbp - 0x1d8], r8
    *(uint64_t*)0x7fff001fec58 = v13660;

    // 0x140c7680f: mov qword ptr [rbp - 0x380], rdi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v13684;

    // 0x140c7681f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v13706;

    // 0x140c76834: mov qword ptr [rbp - 0x228], rax
    *(uint64_t*)0x7fff001fec08 = v13735;

    // 0x140c7684b: mov byte ptr [rbp - 0x1f], bl
    *(uint8_t*)0x7fff001fee11 = 0x0;

    // 0x140c7684e: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76854: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c7685e: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v13809;

    // 0x140c7688b: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v13871;

    // 0x140c768ba: mov byte ptr [rbp - 0x2f], bl
    *(uint8_t*)0x7fff001fee01 = 0x0;

    // 0x140c768bd: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c768c3: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c768cd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13991;

    // 0x140c768fb: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v14057;

    // 0x140c76921: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c7692d: mov byte ptr [rbp - 0x2d], bl
    *(uint8_t*)0x7fff001fee03 = 0x0;

    // 0x140c76930: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7693a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v14175;

    // 0x140c769b5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c769bc: mov qword ptr [rbp - 0x2b0], r8
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v14337;

    // 0x140c769fe: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76a05: mov qword ptr [rbp - 0x280], rdi
    *(uint64_t*)0x7fff001febb0 = v14425;

    // 0x140c76a44: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76a4a: mov qword ptr [rbp - 0x278], rdx
    *(uint64_t*)0x7fff001febb8 = v14511;

    // 0x140c76a51: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v12320;

    // 0x140c76a61: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v13937;

    // 0x140c76a72: mov qword ptr [rbp - 0x2a0], rsi
    *(uint64_t*)0x7fff001feb90 = v14573;

    // 0x140c76a8d: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76a94: cmp r15b, dl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c76a9a: mov qword ptr [rbp - 0x298], r13
    *(uint64_t*)0x7fff001feb98 = v14656;

    // 0x140c76ad1: mov qword ptr [rbp - 0x290], rdi
    *(uint64_t*)0x7fff001feba0 = v14736;

    // 0x140c76ade: mov qword ptr [rbp - 0x410], rdx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v14753;

    // 0x140c76afc: mov byte ptr [rbp - 0x29], bl
    *(uint8_t*)0x7fff001fee07 = 0x0;

    // 0x140c76aff: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76b05: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c76b11: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v14840;

    // 0x140c76b1b: mov dword ptr [rbp - 0x340], edx
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x140c76b24: mov qword ptr [rbp - 0x468], rcx
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v14867;

    // 0x140c76b50: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v14926;

    // 0x140c76b78: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c76b85: mov byte ptr [rbp - 0x2c], sil
    *(uint8_t*)0x7fff001fee04 = 0x0;

    // 0x140c76b89: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76b92: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15051;

    // 0x140c76bc5: mov qword ptr [rbp - 0x288], rsi
    *(uint64_t*)0x7fff001feba8 = v15117;

    // 0x140c76bed: mov byte ptr [rbp - 0x1b], dil
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x140c76bf1: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76bf7: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c76c00: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v15233;

    // 0x140c76c1a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v14027;

    // 0x140c76c4c: mov qword ptr [rbp - 0x310], r8
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v15362;

    // 0x140c76c53: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76c5a: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c76c64: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v15412;

    // 0x140c76c96: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v15474;

    // 0x140c76cc6: mov byte ptr [rbp - 0x26], dil
    *(uint8_t*)0x7fff001fee0a = 0x0;

    // 0x140c76cca: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76cd0: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c76cd9: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v15590;

    // 0x140c76d0d: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v15652;

    // 0x140c76d33: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v15696;

    // 0x140c76d45: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v15718;

    // 0x140c76d58: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v15753;

    // 0x140c76d70: mov qword ptr [rbp - 0x320], rsi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v15784;

    // 0x140c76d82: mov byte ptr [rbp - 0x1d], dil
    *(uint8_t*)0x7fff001fee13 = 0x0;

    // 0x140c76d86: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76d8c: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c76d95: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v15854;

    // 0x140c76dc9: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v15916;

    // 0x140c76deb: mov qword ptr [rbp - 0x3c0], rdx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v15958;

    // 0x140c76df9: mov qword ptr [rbp - 0x3c8], rdx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v15978;

    // 0x140c76e0c: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v16013;

    // 0x140c76e21: mov qword ptr [rbp - 0x3d0], rsi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v16042;

    // 0x140c76e33: mov byte ptr [rbp - 0x1e], dil
    *(uint8_t*)0x7fff001fee12 = 0x0;

    // 0x140c76e37: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76e3d: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c76e46: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v16112;

    // 0x140c76eb2: mov qword ptr [rbp - 0x268], r9
    *(uint64_t*)0x7fff001febc8 = v16235;

    // 0x140c76ecf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76ed5: mov qword ptr [rbp - 0x270], rdx
    *(uint64_t*)0x7fff001febc0 = v16285;

    // 0x140c76eeb: mov byte ptr [rbp - 0xbc], dl
    *(uint8_t*)0x7fff001fed74 = 0x0;

    // 0x140c76f0a: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76f11: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c76f17: mov dword ptr [rbp - 0xc0], r8d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140c76f2b: mov qword ptr [rbp - 0x460], r8
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v16422;

    // 0x140c76f40: mov qword ptr [rbp - 0x158], r13
    *(uint64_t*)0x7fff001fecd8 = v14702;

    // 0x140c76f5f: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v16498;

    // 0x140c76f6c: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v16515;

    // 0x140c76f86: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76f8c: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c76f95: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v16596;

    // 0x140c76f9f: mov dword ptr [rbp - 0x33c], ecx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x140c76fcd: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16667;

    // 0x140c77000: mov byte ptr [rbp - 0x27], sil
    *(uint8_t*)0x7fff001fee09 = 0x0;

    // 0x140c77004: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7700a: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c77023: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v16801;

    // 0x140c7703d: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v16799;

    // 0x140c77066: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140c77078: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x140c77085: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c77090: mov byte ptr [rbp - 0x23], dl
    *(uint8_t*)0x7fff001fee0d = 0x0;

    // 0x140c77093: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7709d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v16996;

    // 0x140c770dd: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v17088;

    // 0x140c770e4: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c770f1: cmp r11b, al
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c770fd: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v17140;

    // 0x140c77133: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v17206;

    // 0x140c77163: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c77171: mov byte ptr [rbp - 0x21], dl
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x140c77174: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7717c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v17331;

    // 0x140c771ae: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v17393;

    // 0x140c771df: mov byte ptr [rbp - 0x25], sil
    *(uint8_t*)0x7fff001fee0b = 0x0;

    // 0x140c771e3: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c771e9: cmp r11b, al
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c771f1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v17509;

    // 0x140c77225: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v17571;

    // 0x140c77256: mov byte ptr [rbp - 0x1a], sil
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x140c7725a: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77260: cmp r11b, al
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c77268: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v17687;

    // 0x140c772ea: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c772f0: mov qword ptr [rbp - 0x3b8], rdx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v17849;

    // 0x140c7730e: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v17889;

    // 0x140c77328: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c77333: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77339: mov qword ptr [rbp - 0x400], rsi
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v17976;

    // 0x140c77369: mov qword ptr [rbp - 0x3f0], rdi
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v18056;

    // 0x140c77374: mov qword ptr [rbp - 0x418], r10
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v18071;

    // 0x140c7738d: mov byte ptr [rbp - 0x2a], dil
    *(uint8_t*)0x7fff001fee06 = 0x0;

    // 0x140c77391: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77397: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c773a0: mov qword ptr [rbp - 0x448], rdx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v18150;

    // 0x140c773aa: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v18163;

    // 0x140c773b6: mov dword ptr [rbp - 0x344], ecx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x140c773d7: mov qword ptr [rbp - 0x3e8], rdx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v18220;

    // 0x140c773f6: mov byte ptr [rbp - 0x1c], cl
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x140c773f9: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77405: cmp r13b, r11b
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c77414: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v18324;

    // 0x140c7743e: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v18388;

    // 0x140c77469: mov byte ptr [rbp - 0x24], dl
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x140c7746c: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77473: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c77492: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18523;

    // 0x140c774c2: mov qword ptr [rbp - 0x3e0], r8
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v18610;

    // 0x140c774c9: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c774cf: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c774d8: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v18660;

    // 0x140c77541: mov byte ptr [rbp - 0x19], sil
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x140c77545: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7754b: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c77554: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v18831;

    // 0x140c77586: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18879;

    // 0x140c775b4: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c775c1: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c775cd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18983;

    // 0x140c77601: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v19033;

    // 0x140c77635: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77641: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x18;

    // 0x140c7764d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19144;

    // 0x140c776cd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77716: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7771c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v19385;

    // 0x140c7775c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7779e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c777a4: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v19550;

    // 0x140c777e3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c777e9: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v19636;

    // 0x140c77829: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77868: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77887: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x37;
    *(uint8_t*)0x7fff001fed96 = 0x35;
    *(uint8_t*)0x7fff001fed95 = 0xd;
    *(uint8_t*)0x7fff001fed94 = 0x10;
    *(uint8_t*)0x7fff001fed93 = 0x5e;
    *(uint8_t*)0x7fff001fed92 = 0xfd;
    *(uint8_t*)0x7fff001fed91 = 0x4e;
    *(uint64_t*)0x7fff001fed90 = v19810;

    // 0x140c7789c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v19841;

    // 0x140c778b8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v19861;

    // 0x140c779d7: imul esi, dword ptr [rbp - 0x218], 0x201008cb
    *(bytes<0>*)<sym> = t710;

    // 0x140c779e1: sub esi, ecx
    *(bytes<0>*)<sym> = t711;

    // 0x140c779e3: add esi, 0x598b8f13
    *(bytes<0>*)<sym> = t712;

    // 0x140c779f0: add ecx, esi
    *(bytes<0>*)<sym> = t713;

    // 0x140c779f2: add ecx, 0xa67470ed
    *(bytes<0>*)<sym> = t714;

    // 0x140c77a02: mov dword ptr [rsi + rbx], ecx
    *(uint8_t*)0x7fff001ff023 = t715;
    *(uint8_t*)0x7fff001ff022 = t716;
    *(uint8_t*)0x7fff001ff021 = t717;
    *(uint8_t*)0x7fff001ff020 = t718;
    *(uint32_t*)0x7fff001ff020 = v20231;

    // 0x140c77a50: mov qword ptr [r11 + rdi], r15
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v20301;

    // 0x140c77a80: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5a;
    *(uint8_t*)0x7fff001fed46 = 0x13;
    *(uint8_t*)0x7fff001fed45 = 0xf3;
    *(uint8_t*)0x7fff001fed44 = 0x73;
    *(uint8_t*)0x7fff001fed43 = 0xdb;
    *(uint8_t*)0x7fff001fed42 = 0xa2;
    *(uint8_t*)0x7fff001fed41 = 0xd4;
    *(uint64_t*)0x7fff001fed40 = v20357;

    // 0x140c77ad9: mov qword ptr [rbp - 0x2e0], r15
    *(uint8_t*)0x7fff001feb57 = 0x15;
    *(uint8_t*)0x7fff001feb56 = 0xd1;
    *(uint8_t*)0x7fff001feb55 = 0x1a;
    *(uint8_t*)0x7fff001feb54 = 0xb6;
    *(uint8_t*)0x7fff001feb53 = 0x26;
    *(uint8_t*)0x7fff001feb52 = 0x1;
    *(uint8_t*)0x7fff001feb51 = 0x29;
    *(uint64_t*)0x7fff001feb50 = v20464;

    // 0x140c77b28: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint8_t*)0x7fff001feb5b = 0x40;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x47;
    *(uint64_t*)0x7fff001feb58 = v20543;

    // 0x140c77b4c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xd;
    *(uint8_t*)0x7fff001fedfe = 0x7d;
    *(uint8_t*)0x7fff001fedfd = 0x94;
    *(uint8_t*)0x7fff001fedfc = 0xc6;
    *(uint8_t*)0x7fff001fedfb = 0x21;
    *(uint8_t*)0x7fff001fedfa = 0x63;
    *(uint8_t*)0x7fff001fedf9 = 0x37;
    *(uint64_t*)0x7fff001fedf8 = v20577;

    // 0x140c77b87: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v20631;

    // 0x140c77b9c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6880d0b4904d7d02;

    // 0x140c77ba2: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v20677;

    // 0x140c77bae: mov dword ptr [rbp - 0x2b0], ecx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x140c77be4: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0xbb;
    *(uint8_t*)0x7fff001fede6 = 0x7e;
    *(uint8_t*)0x7fff001fede5 = 0x8e;
    *(uint8_t*)0x7fff001fede4 = 0xc8;
    *(uint8_t*)0x7fff001fede3 = 0xf;
    *(uint8_t*)0x7fff001fede2 = 0xe;
    *(uint8_t*)0x7fff001fede1 = 0x3e;
    *(uint64_t*)0x7fff001fede0 = v20617;

    // 0x140c77bf9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9627f50ac68f9f6;

    // 0x140c77bff: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v20796;

    // 0x140c77c0b: mov dword ptr [rbp - 0x2b8], ecx
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x140c77c54: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdefc0b9b988bf2b0;

    // 0x140c77c5a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v20911;

    // 0x140c77c64: mov dword ptr [rbp - 0x178], ecx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x140c77c7e: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x32;
    *(uint8_t*)0x7fff001fee1e = 0xaa;
    *(uint8_t*)0x7fff001fee1d = 0x1c;
    *(uint8_t*)0x7fff001fee1c = 0x35;
    *(uint8_t*)0x7fff001fee1b = 0x83;
    *(uint8_t*)0x7fff001fee1a = 0x8c;
    *(uint8_t*)0x7fff001fee19 = 0x78;
    *(uint64_t*)0x7fff001fee18 = v20944;

    // 0x140c77cf3: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v21087;

    // 0x140c77d62: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v21232;

    // 0x140c77d77: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v21259;

    // 0x140c77eba: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v21569;

    // 0x140c77ec7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21591;

    // 0x140c77ee8: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x2;
    *(uint8_t*)0x7fff001feb1e = 0xb8;
    *(uint8_t*)0x7fff001feb1d = 0x15;
    *(uint8_t*)0x7fff001feb1c = 0xd8;
    *(uint8_t*)0x7fff001feb1b = 0xbe;
    *(uint8_t*)0x7fff001feb1a = 0x6f;
    *(uint8_t*)0x7fff001feb19 = 0x1d;
    *(uint64_t*)0x7fff001feb18 = v21638;

    // 0x140c77ef6: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x4b;
    *(uint8_t*)0x7fff001fedf6 = 0x26;
    *(uint8_t*)0x7fff001fedf5 = 0xe;
    *(uint8_t*)0x7fff001fedf4 = 0x80;
    *(uint8_t*)0x7fff001fedf3 = 0x49;
    *(uint8_t*)0x7fff001fedf2 = 0xd7;
    *(uint8_t*)0x7fff001fedf1 = 0x2a;
    *(uint64_t*)0x7fff001fedf0 = v21664;

    // 0x140c77f01: add qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = t670;
    *(uint8_t*)0x7fff001feafe = t671;
    *(uint8_t*)0x7fff001feafd = t672;
    *(uint8_t*)0x7fff001feafc = t673;
    *(uint8_t*)0x7fff001feafb = t674;
    *(uint8_t*)0x7fff001feafa = t675;
    *(uint8_t*)0x7fff001feaf9 = t676;
    *(uint64_t*)0x7fff001feaf8 = v9023;

    // 0x140c77f1e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v21723;

    // 0x140c77f29: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v21741;

    // 0x140c77f33: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x2;
    *(uint8_t*)0x7fff001fedb6 = 0xb8;
    *(uint8_t*)0x7fff001fedb5 = 0x15;
    *(uint8_t*)0x7fff001fedb4 = 0xd8;
    *(uint8_t*)0x7fff001fedb3 = 0xbe;
    *(uint8_t*)0x7fff001fedb2 = 0x6f;
    *(uint8_t*)0x7fff001fedb1 = 0x1d;
    *(uint64_t*)0x7fff001fedb0 = v21756;

    // 0x140c77f44: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77f69: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v21822;

    // 0x140c77fe3: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v21967;

    // 0x140c77ff8: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v21994;

    // 0x140c78117: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78138: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v22327;

    // 0x140c782aa: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c782ed: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78324: mov qword ptr [rbp - 0x280], r9
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v22890;

    // 0x140c7833f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78386: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c783aa: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v23028;

    // 0x140c783b4: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v23046;

    // 0x140c783c5: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x140c78440: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v23224;

    // 0x140c78541: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78585: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c785c1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78605: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7864c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;
```
