# Devirtualized pseudocode — chain driver_14048d016

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048d016` |
| seed | `0x7d3de0400735386a` |
| insns_emulated | `1737` |
| expected_insns | `3199` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1559 |
| raw mem_writes | 1630 |
| stmts after lifting | 3189 |
| constant-only writes before fold | 1452 |
| constant-only writes after fold  | 1452 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 947 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2831)
    t2 = (v2824 + v2833)
    t3 = (v2849 + v2841)
    t4 = (v3209 + v2833)
    t5 = (v3224 + v3216)
    t6 = (v3248 - v3157)
    t7 = (v3157 + v2831)
    t8 = (v2831 + v3279)
    t9 = (v3240 - v3279)
   t10 = (v3719 ^ v3717)
   t11 = (v3721 * v3717)
   t12 = (v3732 >> 0x3c)
   t13 = (v3741 >> 0x20)
   t14 = (v3743 >> (zext<64>(extract<7:0>(v3734)) & 0x3f))
   t15 = (v3750 ^ v3728)
   t16 = (v3791 * v3717)
   t17 = (v3804 ^ v3802)
   t18 = (v3806 * v3802)
   t19 = (v3817 >> 0x3c)
   t20 = (v3826 >> 0x20)
   t21 = (v3828 >> (zext<64>(extract<7:0>(v3819)) & 0x3f))
   t22 = (v3844 ^ v3842)
   t23 = (v3846 * v3842)
   t24 = (v3857 >> 0x3c)
   t25 = (v3866 >> 0x20)
   t26 = (v3868 >> (zext<64>(extract<7:0>(v3859)) & 0x3f))
   t27 = (v3835 ^ v3813)
   t28 = (v3882 * v3802)
   t29 = (v3875 ^ v3853)
   t30 = (v3893 * v3842)
   t31 = (v3889 ^ v3798)
   t32 = (v3937 + v3919)
   t33 = (v3900 ^ v3798)
   t34 = concat(extract<63:8>(v3947), ((v3962 == 1) ? 0x1 : 0x0))
   t35 = (v3972 ^ v3970)
   t36 = (v3974 * v3970)
   t37 = (v3985 >> 0x3c)
   t38 = (v3994 >> 0x20)
   t39 = (v3996 >> (zext<64>(extract<7:0>(v3987)) & 0x3f))
   t40 = (v4003 ^ v3981)
   t41 = (v4010 * v3970)
   t42 = (v4017 ^ v3798)
   t43 = concat(0x0, ((v4043 == 1) ? 0x1 : 0x0))
   t44 = (v4062 ^ v4060)
   t45 = (v4064 * v4060)
   t46 = (v4075 >> 0x3c)
   t47 = (v4084 >> 0x20)
   t48 = (v4086 >> (zext<64>(extract<7:0>(v4077)) & 0x3f))
   t49 = (v4093 ^ v4071)
   t50 = (v4100 * v4060)
   t51 = (v4107 ^ v3798)
   t52 = zext<?>(v4118)
   t53 = concat(extract<63:8>(v4119), (((v4043 == 1) ? 0x1 : 0x0) & ((v3962 == 1) ? 0x1 : 0x0)))
   t54 = concat(0x0, ((v4143 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4147)
   t56 = zext<?>(v4227)
   t57 = zext<?>(v4237)
   t58 = (v3939 * v4238)
   t59 = (v4260 - v4256)
   t60 = (v4270 + v4262)
   t61 = (v4280 + v4256)
   t62 = (v4296 ^ v4294)
   t63 = (v4298 * v4294)
   t64 = (v4309 >> 0x3c)
   t65 = (v4318 >> 0x20)
   t66 = (v4320 >> (zext<64>(extract<7:0>(v4311)) & 0x3f))
   t67 = (v4327 ^ v4305)
   t68 = (v4343 ^ v4341)
   t69 = (v4345 * v4341)
   t70 = (v4356 >> 0x3c)
   t71 = (v4365 >> 0x20)
   t72 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
   t73 = (v4334 * v4294)
   t74 = (v4374 ^ v4352)
   t75 = (v4385 * v4341)
   t76 = (v4418 - v4284)
   t77 = (v4392 ^ v4381)
   t78 = concat(0xe144ed97f5899, ((v4458 == 1) ? 0x1 : 0x0))
   t79 = (v4468 ^ v4466)
   t80 = (v4470 * v4466)
   t81 = (v4481 >> 0x3c)
   t82 = (v4490 >> 0x20)
   t83 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t84 = concat(extract<63:8>(v3302), 0x0)
   t85 = (v4499 ^ v4477)
   t86 = (v4531 * v4466)
   t87 = (v4538 ^ v4381)
   t88 = concat(0x7fff001fee, ((v4557 == 1) ? 0x1 : 0x0))
   t89 = (v4567 ^ v4565)
   t90 = (v4569 * v4565)
   t91 = (v4580 >> 0x3c)
   t92 = (v4589 >> 0x20)
   t93 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
   t94 = (v4598 ^ v4576)
   t95 = (v4605 * v4565)
   t96 = zext<?>(v4616)
   t97 = concat(extract<63:8>(v4617), (((v4458 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0)))
   t98 = concat(extract<63:8>(v4617), 0x0)
   t99 = (v4612 ^ v4381)
  t100 = concat(0x0, ((v4657 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v4661)
  t102 = (v4292 ^ v4671)
  t103 = (v4673 * v4671)
  t104 = (v4684 >> 0x3c)
  t105 = (v4693 >> 0x20)
  t106 = (v4695 >> (zext<64>(extract<7:0>(v4686)) & 0x3f))
  t107 = (v4702 ^ v4680)
  t108 = (v4709 * v4671)
  t109 = (v4716 ^ v4381)
  t110 = (v4738 - v4284)
  t111 = (v4758 + v4750)
  t112 = (v4833 - v4825)
  t113 = (v4870 ^ v4868)
  t114 = (v4872 * v4868)
  t115 = (v4883 >> 0x3c)
  t116 = (v4892 >> 0x20)
  t117 = (v4894 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
  t118 = (v4908 - v4860)
  t119 = (v4901 ^ v4879)
  t120 = (v4920 * v4868)
  t121 = (v4933 ^ v4931)
  t122 = (v4935 * v4931)
  t123 = (v4946 >> 0x3c)
  t124 = (v4955 >> 0x20)
  t125 = (v4957 >> (zext<64>(extract<7:0>(v4948)) & 0x3f))
  t126 = (v4964 ^ v4942)
  t127 = (v4971 * v4931)
  t128 = (v4927 ^ v4978)
  t129 = (v4991 ^ v4989)
  t130 = (v4993 * v4989)
  t131 = (v5004 >> 0x3c)
  t132 = (v5013 >> 0x20)
  t133 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
  t134 = (v5029 ^ v4982)
  t135 = (v5022 ^ v5000)
  t136 = (v5038 * v4989)
  t137 = (v5045 ^ v4978)
  t138 = (v5056 ^ v5049)
  t139 = (v5058 | v5031)
  t140 = concat(0x0, ((v5111 == 1) ? 0x1 : 0x0))
  t141 = (v5117 ^ v5115)
  t142 = (v5119 * v5115)
  t143 = (v5130 >> 0x3c)
  t144 = (v5139 >> 0x20)
  t145 = (v5141 >> (zext<64>(extract<7:0>(v5132)) & 0x3f))
  t146 = (v5148 ^ v5126)
  t147 = (v5175 * v5115)
  t148 = (v5182 ^ v4978)
  t149 = concat(0x0, ((v5208 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5212)
  t151 = (v3715 ^ v5222)
  t152 = (v5224 * v5222)
  t153 = (v5235 >> 0x3c)
  t154 = (v5244 >> 0x20)
  t155 = (v5246 >> (zext<64>(extract<7:0>(v5237)) & 0x3f))
  t156 = (v5253 ^ v5231)
  t157 = (v5277 * v5222)
  t158 = (v5284 ^ v4978)
  t159 = (v5308 + v5288)
  t160 = (v5288 - v4284)
  t161 = (v5377 + v5369)
  t162 = (v4284 + v4506)
  t163 = (v5419 + v5411)
  t164 = (v5483 - v5476)
  t165 = (v5493 + v5485)
  t166 = concat(extract<63:8>(v5213), 0x1)
  t167 = (v5574 - v5570)
  t168 = (v5590 + v5582)
  t169 = (v5495 - v5570)
  t170 = (v5570 + v5476)
  t171 = (v5638 + v5630)
  t172 = (v5697 * v4238)
  t173 = (v5703 + v5699)
  t174 = (v5699 - v5713)
  t175 = (v5736 + v5728)
  t176 = (v5787 + v5779)
  t177 = (v5820 + v5812)
  t178 = (v5842 + v5834)
  t179 = (v5934 + v2807)
  t180 = (v5936 + v5514)
  t181 = (v5956 + v3919)
  t182 = zext<?>(v6006)
  t183 = concat(extract<63:8>(v6007), (extract<7:0>(v5964) - extract<7:0>(v5944)))
  t184 = zext<?>(v6017)
  t185 = concat(extract<63:8>(v6020), (v4226 & ((v4143 == 1) ? 0x1 : 0x0)))
  t186 = concat(extract<63:16>(v6007), (zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0)))))
  t187 = zext<?>(v6033)
  t188 = concat(extract<63:8>(v6034), (extract<7:0>((zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5944)))
  t189 = concat(0x40337b, (0x80 - (extract<7:0>((zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5944))))
  t190 = concat(0x0, zext<16>((0x80 - (extract<7:0>((zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5944)))))
  t191 = zext<?>(v6060)
  t192 = zext<?>(v6063)
  t193 = concat(extract<63:8>(v6064), (((v4657 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0)))
  t194 = (v6093 + v4720)
  t195 = concat(extract<63:8>(v6061), ((0x80 - (extract<7:0>((zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5944))) + (extract<7:0>((zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5944))))
  t196 = zext<?>(v6117)
  t197 = concat(extract<63:8>(v6118), (extract<7:0>(v6101) - ((0x80 - (extract<7:0>((zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5944))) + (extract<7:0>((zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5944)))))
  t198 = concat(extract<63:16>(v6118), 0x0)
  t199 = zext<?>(v6132)
  t200 = concat(extract<63:8>(v6061), -(((0x80 - (extract<7:0>((zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5944))) + (extract<7:0>((zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5944)))))
  t201 = zext<?>(v6151)
  t202 = concat(extract<63:8>(v6152), 0x0)
  t203 = zext<?>(v6178)
  t204 = concat(extract<63:16>(v6179), 0x0)
  t205 = concat(extract<63:8>(v6133), extract<7:0>((v6109 + v6128)))
  t206 = concat(extract<63:8>(v6061), (-(((0x80 - (extract<7:0>((zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5944))) + (extract<7:0>((zext<16>((extract<7:0>(v5964) - extract<7:0>(v5944))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5944)))) + 0xaf))
  t207 = zext<?>(v6211)
  t208 = concat(extract<63:16>(v6212), 0x0)
  t209 = concat(extract<63:8>(v6214), extract<7:0>((v6109 + v6128)))
  t210 = concat(extract<63:8>(v6061), ((v3962 == 1) ? 0x1 : 0x0))
  t211 = concat(extract<63:8>(v6061), (((v3962 == 1) ? 0x1 : 0x0) & ((v4143 == 1) ? 0x1 : 0x0)))
  t212 = zext<?>(v6236)
  t213 = zext<?>(v6241)
  t214 = (v5944 >> 0x8)
  t215 = (v5964 >> 0x8)
  t216 = (v6256 - v6249)
  t217 = (v6242 * v6263)
  t218 = (v6271 + v6249)
  t219 = (v6283 - v6275)
  t220 = (v6300 + v6275)
  t221 = (v6101 >> 0x8)
  t222 = (v6312 - v6304)
  t223 = -(v6304)
  t224 = (v6349 + v6341)
  t225 = (v6384 + v6376)
  t226 = (v6414 >> 0x30)
  t227 = (v6400 >> 0x20)
  t228 = (v6643 * v4238)
  t229 = (v6657 + v6649)
  t230 = (v6645 + v6446)
  t231 = (v6671 + v5713)
  t232 = (v6727 + v6719)
  t233 = (v6729 + v5451)
  t234 = concat(v6424, v6442, v6443, v6428, v6429, v6430, v6431, v6411)
  t235 = (v6809 + v6807)
  t236 = (v6830 + v6807)
  t237 = (v6811 + v2390)
  t238 = (v6859 + v6851)
  t239 = (v6901 ^ v6899)
  t240 = (v6914 - v6903)
  t241 = (v6930 + v6922)
  t242 = concat(0x0, (((~(v7276) & ~(v7280)) == 1) ? 0x1 : 0x0))
  t243 = (v7308 - v6895)
  t244 = (v7329 ^ v6899)
  t245 = (v7321 - v6903)
  t246 = (v7331 + v7338)
  t247 = (v7362 + v7354)
  t248 = (v7364 * v7284)
  t249 = concat(0x0, (((~(v7401) & ~(v7405)) == 1) ? 0x1 : 0x0))
  t250 = (v7420 ^ v6899)
  t251 = (v7422 + v7209)
  t252 = -(v7429)
  t253 = (v7431 + v6883)
  t254 = (v7439 + 0xffffffffffffff18)
  t255 = (v7455 + v7447)
  t256 = (v7422 + v7338)
  t257 = (v7509 - v7372)
  t258 = (v7525 + v7517)
  t259 = (v7535 + v6895)
  t260 = (v7545 + v7372)
  t261 = (v7527 * v7561)
  t262 = (v7553 + v7563)
  t263 = (v7586 ^ v6899)
  t264 = (v7605 - v7588)
  t265 = (v7615 + v7607)
  t266 = (v7629 ^ v6899)
  t267 = (v7631 - v7638)
  t268 = (v7648 + v7640)
  t269 = (v7658 ^ v6899)
  t270 = (v7597 - v7660)
  t271 = (v7675 + v7667)
  t272 = (v7660 - v7638)
  t273 = (v7650 * v7705)
  t274 = (v7697 - v7707)
  t275 = (v7719 + v7711)
  t276 = (v7588 + v7595)
  t277 = (v7737 + v7707)
  t278 = (v7721 * v7561)
  t279 = (v7745 + v7753)
  t280 = (v7889 ^ v6899)
  t281 = (v8092 + v7902)
  t282 = (v8079 - v8094)
  t283 = (v8110 + v8102)
  t284 = (v8120 ^ v6899)
  t285 = (v8122 - v7902)
  t286 = (v8112 * v7705)
  t287 = (v8129 - v8137)
  t288 = (v8149 + v8141)
  t289 = (v8137 + v8094)
  t290 = (v8167 + v8159)
  t291 = (v8151 * v7561)
  t292 = (v8169 + v8177)
  t293 = (v8193 ^ v8191)
  t294 = (v8195 * v8191)
  t295 = (v8206 >> 0x3c)
  t296 = (v8215 >> 0x20)
  t297 = (v8217 >> (zext<64>(extract<7:0>(v8208)) & 0x3f))
  t298 = (v8224 ^ v8202)
  t299 = (v8240 ^ v8238)
  t300 = (v8242 * v8238)
  t301 = (v8253 >> 0x3c)
  t302 = (v8262 >> 0x20)
  t303 = (v8264 >> (zext<64>(extract<7:0>(v8255)) & 0x3f))
  t304 = (v8231 * v8191)
  t305 = (v8271 ^ v8249)
  t306 = (v8282 * v8238)
  t307 = (v8295 ^ v8293)
  t308 = (v8297 * v8293)
  t309 = (v8308 >> 0x3c)
  t310 = (v8317 >> 0x20)
  t311 = (v8319 >> (zext<64>(extract<7:0>(v8310)) & 0x3f))
  t312 = (v8326 ^ v8304)
  t313 = (v8333 * v8293)
  t314 = (v8340 ^ v8278)
  t315 = (v8351 ^ v8344)
  t316 = (v8362 ^ v8360)
  t317 = (v8364 * v8360)
  t318 = (v8375 >> 0x3c)
  t319 = (v8384 >> 0x20)
  t320 = (v8386 >> (zext<64>(extract<7:0>(v8377)) & 0x3f))
  t321 = (v8393 ^ v8371)
  t322 = (v8400 * v8360)
  t323 = (v8407 ^ v8278)
  t324 = (v8418 ^ v8411)
  t325 = (v8289 ^ v8278)
  t326 = (v8445 + v8427)
  t327 = (v8420 | v8353)
  t328 = concat(0x0, ((v8467 == 1) ? 0x1 : 0x0))
  t329 = (v8583 ^ v8581)
  t330 = (v8585 * v8581)
  t331 = (v8596 >> 0x3c)
  t332 = (v8605 >> 0x20)
  t333 = (v8607 >> (zext<64>(extract<7:0>(v8598)) & 0x3f))
  t334 = (v8614 ^ v8592)
  t335 = (v8634 * v8581)
  t336 = (v8641 ^ v8278)
  t337 = concat(0x0, ((v8667 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v8711)
  t339 = (v8447 * v8712)
  t340 = (v8763 - v8759)
  t341 = (v8773 + v8765)
  t342 = (v8797 ^ v8795)
  t343 = (v8799 * v8795)
  t344 = (v8810 >> 0x3c)
  t345 = (v8819 >> 0x20)
  t346 = (v8821 >> (zext<64>(extract<7:0>(v8812)) & 0x3f))
  t347 = (v8828 ^ v8806)
  t348 = (v8844 ^ v8842)
  t349 = (v8846 * v8842)
  t350 = (v8857 >> 0x3c)
  t351 = (v8866 >> 0x20)
  t352 = (v8868 >> (zext<64>(extract<7:0>(v8859)) & 0x3f))
  t353 = (v8835 * v8795)
  t354 = (v8875 ^ v8853)
  t355 = (v8886 * v8842)
  t356 = (v8893 ^ v8882)
  t357 = (v8906 ^ v8904)
  t358 = (v8908 * v8904)
  t359 = (v8919 >> 0x3c)
  t360 = (v8928 >> 0x20)
  t361 = (v8930 >> (zext<64>(extract<7:0>(v8921)) & 0x3f))
  t362 = (v8944 ^ v8897)
  t363 = (v8937 ^ v8915)
  t364 = (v8953 * v8904)
  t365 = (v8960 ^ v8882)
  t366 = (v8971 ^ v8964)
  t367 = (v8973 | v8946)
  t368 = (v8989 ^ v8987)
  t369 = (v8991 * v8987)
  t370 = (v9002 >> 0x3c)
  t371 = (v9011 >> 0x20)
  t372 = (v9013 >> (zext<64>(extract<7:0>(v9004)) & 0x3f))
  t373 = (v9020 ^ v8998)
  t374 = (v9027 * v8987)
  t375 = (v9034 ^ v8882)
  t376 = (v9045 ^ v9038)
  t377 = zext<?>(v9056)
  t378 = zext<?>(v9061)
  t379 = (v9080 - v8787)
  t380 = (v9082 * v9062)
  t381 = (v9047 | v8980)
  t382 = concat(0x0, ((v9106 == 1) ? 0x1 : 0x0))
  t383 = (v8189 ^ v9110)
  t384 = (v9112 * v9110)
  t385 = (v9123 >> 0x3c)
  t386 = (v9132 >> 0x20)
  t387 = (v9134 >> (zext<64>(extract<7:0>(v9125)) & 0x3f))
  t388 = zext<?>(v9148)
  t389 = (v9141 ^ v9119)
  t390 = (v9167 * v9110)
  t391 = (v9174 ^ v8882)
  t392 = (v9196 - v8787)
  t393 = (v9198 - v9090)
  t394 = (v9214 + v9206)
  t395 = (v9216 * v9149)
  t396 = zext<?>(v9228)
  t397 = concat(extract<63:8>(v9229), (extract<7:0>(v9054) & (((~(v7401) & ~(v7405)) == 1) ? 0x1 : 0x0)))
  t398 = (v9090 + v9224)
  t399 = (v9240 + v8787)
  t400 = (v9261 - v9253)
  t401 = zext<?>(v9272)
  t402 = (v9263 * v9273)
  t403 = (v9253 + v9286)
  t404 = (v9300 ^ v9298)
  t405 = (v9302 * v9298)
  t406 = (v9313 >> 0x3c)
  t407 = (v9322 >> 0x20)
  t408 = (v9324 >> (zext<64>(extract<7:0>(v9315)) & 0x3f))
  t409 = (v9338 - v9290)
  t410 = (v9331 ^ v9309)
  t411 = (v9348 * v9298)
  t412 = (v9361 ^ v9359)
  t413 = (v9363 * v9359)
  t414 = (v9374 >> 0x3c)
  t415 = (v9383 >> 0x20)
  t416 = (v9385 >> (zext<64>(extract<7:0>(v9376)) & 0x3f))
  t417 = (v9392 ^ v9370)
  t418 = (v9399 * v9359)
  t419 = (v9355 ^ v9406)
  t420 = (v9417 ^ v9410)
  t421 = (v9428 ^ v9426)
  t422 = (v9430 * v9426)
  t423 = (v9441 >> 0x3c)
  t424 = (v9450 >> 0x20)
  t425 = (v9452 >> (zext<64>(extract<7:0>(v9443)) & 0x3f))
  t426 = (v9459 ^ v9437)
  t427 = (v9466 * v9426)
  t428 = (v9473 ^ v9406)
  t429 = (v9484 ^ v9477)
  t430 = zext<?>(v9495)
  t431 = concat(extract<63:8>(v9496), 0x0)
  t432 = (v9486 | v9419)
  t433 = concat(extract<63:8>(v9419), ((v9527 == 1) ? 0x1 : 0x0))
  t434 = concat(extract<63:8>(v9419), (((v9527 == 1) ? 0x1 : 0x0) & (((~(v7401) & ~(v7405)) == 1) ? 0x1 : 0x0)))
  t435 = (v9540 ^ v9538)
  t436 = (v9542 * v9538)
  t437 = (v9553 >> 0x3c)
  t438 = (v9562 >> 0x20)
  t439 = (v9564 >> (zext<64>(extract<7:0>(v9555)) & 0x3f))
  t440 = (v9571 ^ v9549)
  t441 = (v9578 * v9538)
  t442 = (v9585 ^ v9406)
  t443 = concat(0x0, ((v9604 == 1) ? 0x1 : 0x0))
  t444 = zext<?>(v9611)
  t445 = zext<?>(v9614)
  t446 = (v8534 ^ v9622)
  t447 = (v9624 * v9622)
  t448 = (v9635 >> 0x3c)
  t449 = (v9644 >> 0x20)
  t450 = (v9646 >> (zext<64>(extract<7:0>(v9637)) & 0x3f))
  t451 = (v9653 ^ v9631)
  t452 = (v9660 * v9622)
  t453 = (v9667 ^ v9406)
  t454 = (v9671 - v8787)
  t455 = (v9678 - v9090)
  t456 = (v9686 - v9224)
  t457 = (v9694 - v9286)
  t458 = (v9718 + v9710)
  t459 = (v8787 + v8469)
  t460 = (v9728 + v9240)
  t461 = (v9736 + v9286)
  t462 = (v9760 + v9752)
  t463 = zext<?>(v9772)
  t464 = concat(extract<63:8>(v9773), (extract<7:0>(v9770) ^ 0x2f))
  t465 = concat(extract<63:8>(v9773), ((extract<7:0>(v9770) ^ 0x2f) + 0xbe))
  t466 = (v9720 * v9615)
  t467 = (v9762 + v9801)
  t468 = (v9847 * v9826)
  t469 = (v9853 | v9062)
  t470 = (v9855 | v9873)
  t471 = -(v9849)
  t472 = (v9892 * v9875)
  t473 = (v9912 - v9849)
  t474 = (v9904 + v9900)
  t475 = (v9914 - v9900)
  t476 = (v9930 * v9942)
  t477 = (v9960 + v9922)
  t478 = (v9996 ^ v9770)
  t479 = (v10007 - v9998)
  t480 = (v10017 + v10009)
  t481 = (v10029 | v9873)
  t482 = (v10036 | v10045)
  t483 = (v10056 | v10047)
  t484 = (v10070 + v9998)
  t485 = (v10019 * v10063)
  t486 = (v10072 + v10080)
  t487 = (v10206 * v10063)
  t488 = (v10237 ^ v10005)
  t489 = (v10248 - v10241)
  t490 = (v10274 + v10250)
  t491 = (v10292 * v10266)
  t492 = (v10276 - v10294)
  t493 = (v10298 * v10045)
  t494 = (v10284 - v10294)
  t495 = (v10294 + v10306)
  t496 = (v10310 - v10306)
  t497 = (v10266 - v10318)
  t498 = (v10241 + v10318)
  t499 = (v10350 * v10043)
  t500 = (v10326 - v10352)
  t501 = (v10334 - v10352)
  t502 = (v10342 + v10352)
  t503 = (v10400 + v10392)
  t504 = (v10384 * v9615)
  t505 = (v10402 + v10410)
  t506 = concat(0x0, (0x1 | ((v7380 == 1) ? 0x1 : 0x0)))
  t507 = zext<?>(v10456)
  t508 = (v10457 | v9615)
  t509 = (v10459 * v7870)
  t510 = (v10491 ^ v10239)
  t511 = (v10502 + v10495)
  t512 = (v9840 * v10516)
  t513 = (v10536 - v10528)
  t514 = (v10504 + v10538)
  t515 = (v10546 * v10045)
  t516 = (v10558 ^ v10493)
  t517 = (v10560 - v10528)
  t518 = (v10567 - v10554)
  t519 = (v10583 + v10575)
  t520 = (v10524 + v10554)
  t521 = (v10601 - v10593)
  t522 = (v10585 * v10043)
  t523 = (v10603 - v10611)
  t524 = (v10617 * v9942)
  t525 = (v10554 + v10528)
  t526 = (v10629 + v10611)
  t527 = (v10637 + v10625)
  t528 = (v10664 + v10666)
  t529 = (v10686 + v10678)
  t530 = (v10688 + v8741)
  t531 = (v10706 + v10678)
  t532 = (v10708 + v10704)
  t533 = (v10738 + v10730)
  t534 = (v10740 * v10764)
  t535 = (v10756 - v10766)
  t536 = (v10786 + v10778)
  t537 = (v10668 + v8427)
  t538 = (v10840 * v10842)
  t539 = (v10848 * v10842)
  t540 = (v10854 + v10850)
  t541 = (v10876 + v10868)
  t542 = (v10878 * v9062)
  t543 = (v10868 - v10886)
  t544 = (v10898 + v10890)
  t545 = (v10900 * v10764)
  t546 = (v10890 - v10908)
  t547 = (v10912 + v10920)
  t548 = (v10922 * v10615)
  t549 = (v10912 - v10924)
  t550 = (v10936 + v10928)
  t551 = (v10950 + v10920)
  t552 = (v10958 * v10466)
  t553 = (v10844 + v10704)
  t554 = (v10978 + v10886)
  t555 = (v10986 + v10908)
  t556 = (v10994 + v10924)
  t557 = (v11010 + v10966)
  t558 = (v11026 + v11018)
  t559 = (v11028 + v9805)
  t560 = (v11212 * v11210)
  t561 = (v11218 >> 0x20)
  t562 = (v11227 >> 0x3c)
  t563 = (v11220 >> (zext<64>(extract<7:0>(v11229)) & 0x3f))
  t564 = (v11236 ^ v11214)
  t565 = (v11245 * v11210)
  t566 = (v11252 ^ v11206)
  t567 = (v11208 << 0x30)
  t568 = (v11263 | v11102)
  t569 = (v11277 * v11256)
  t570 = -(v11279)
  t571 = (v11295 * v11256)
  t572 = (v11301 ^ v11206)
  t573 = (v11303 ^ v11297)
  t574 = (v11317 * v11256)
  t575 = (v11323 - v11319)
  t576 = (v11389 * v11387)
  t577 = (v11395 >> 0x20)
  t578 = (v11404 >> 0x3c)
  t579 = (v11397 >> (zext<64>(extract<7:0>(v11406)) & 0x3f))
  t580 = (v11413 ^ v11391)
  t581 = (v11420 * v11387)
  t582 = (v11427 ^ v11385)
  t583 = (v11438 * v11431)
  t584 = (v11444 ^ v11440)
  t585 = (v11453 * v11431)
  t586 = (v11459 ^ v11455)
  t587 = (v11468 * v11431)
  t588 = (v11474 ^ v11470)
  t589 = (v11493 * v11383)
  t590 = extract<127:64>((zext<?>(v11493) * zext<?>(v11383)))
  t591 = extract<63:0>(bvudiv(concat(v11496, v11495), 0x0))
  t592 = extract<63:0>(bvurem(concat(v11496, v11495), 0x0))
  t593 = extract<63:56>(v2048)
  t594 = extract<55:48>(v2048)
  t595 = extract<47:40>(v2048)
  t596 = extract<39:32>(v2048)
  t597 = extract<31:24>(v2048)
  t598 = extract<23:16>(v2048)
  t599 = extract<15:8>(v2048)
  t600 = extract<63:56>(v2050)
  t601 = extract<55:48>(v2050)
  t602 = extract<47:40>(v2050)
  t603 = extract<39:32>(v2050)
  t604 = extract<31:24>(v2050)
  t605 = extract<23:16>(v2050)
  t606 = extract<15:8>(v2050)
  t607 = extract<63:56>(v2054)
  t608 = extract<55:48>(v2054)
  t609 = extract<47:40>(v2054)
  t610 = extract<39:32>(v2054)
  t611 = extract<31:24>(v2054)
  t612 = extract<23:16>(v2054)
  t613 = extract<15:8>(v2054)
  t614 = extract<63:56>(v2058)
  t615 = extract<55:48>(v2058)
  t616 = extract<47:40>(v2058)
  t617 = extract<39:32>(v2058)
  t618 = extract<31:24>(v2058)
  t619 = extract<23:16>(v2058)
  t620 = extract<15:8>(v2058)
  t621 = extract<63:56>(v2056)
  t622 = extract<55:48>(v2056)
  t623 = extract<47:40>(v2056)
  t624 = extract<39:32>(v2056)
  t625 = extract<31:24>(v2056)
  t626 = extract<23:16>(v2056)
  t627 = extract<15:8>(v2056)
  t628 = extract<63:56>(v2051)
  t629 = extract<55:48>(v2051)
  t630 = extract<47:40>(v2051)
  t631 = extract<39:32>(v2051)
  t632 = extract<31:24>(v2051)
  t633 = extract<23:16>(v2051)
  t634 = extract<15:8>(v2051)
  t635 = extract<63:56>(v2053)
  t636 = extract<55:48>(v2053)
  t637 = extract<47:40>(v2053)
  t638 = extract<39:32>(v2053)
  t639 = extract<31:24>(v2053)
  t640 = extract<23:16>(v2053)
  t641 = extract<15:8>(v2053)
  t642 = extract<63:56>(v2055)
  t643 = extract<55:48>(v2055)
  t644 = extract<47:40>(v2055)
  t645 = extract<39:32>(v2055)
  t646 = extract<31:24>(v2055)
  t647 = extract<23:16>(v2055)
  t648 = extract<15:8>(v2055)
  t649 = extract<63:56>(v2057)
  t650 = extract<55:48>(v2057)
  t651 = extract<47:40>(v2057)
  t652 = extract<39:32>(v2057)
  t653 = extract<31:24>(v2057)
  t654 = extract<23:16>(v2057)
  t655 = extract<15:8>(v2057)
  t656 = extract<63:56>(v2403)
  t657 = extract<55:48>(v2403)
  t658 = extract<47:40>(v2403)
  t659 = extract<39:32>(v2403)
  t660 = extract<31:24>(v2403)
  t661 = extract<23:16>(v2403)
  t662 = extract<15:8>(v2403)
  t663 = extract<63:56>(v2059)
  t664 = extract<55:48>(v2059)
  t665 = extract<47:40>(v2059)
  t666 = extract<39:32>(v2059)
  t667 = extract<31:24>(v2059)
  t668 = extract<23:16>(v2059)
  t669 = extract<15:8>(v2059)
  t670 = extract<63:56>(v2049)
  t671 = extract<55:48>(v2049)
  t672 = extract<47:40>(v2049)
  t673 = extract<39:32>(v2049)
  t674 = extract<31:24>(v2049)
  t675 = extract<23:16>(v2049)
  t676 = extract<15:8>(v2049)
  t677 = extract<63:56>(v2807)
  t678 = extract<55:48>(v2807)
  t679 = extract<47:40>(v2807)
  t680 = extract<39:32>(v2807)
  t681 = extract<31:24>(v2807)
  t682 = extract<23:16>(v2807)
  t683 = extract<15:8>(v2807)
  t684 = extract<63:56>(v3260)
  t685 = extract<55:48>(v3260)
  t686 = extract<47:40>(v3260)
  t687 = extract<39:32>(v3260)
  t688 = extract<31:24>(v3260)
  t689 = extract<23:16>(v3260)
  t690 = extract<15:8>(v3260)
  t691 = extract<63:56>(v3283)
  t692 = extract<55:48>(v3283)
  t693 = extract<47:40>(v3283)
  t694 = extract<39:32>(v3283)
  t695 = extract<31:24>(v3283)
  t696 = extract<23:16>(v3283)
  t697 = extract<15:8>(v3283)
  t698 = extract<63:56>(v3498)
  t699 = extract<55:48>(v3498)
  t700 = extract<47:40>(v3498)
  t701 = extract<39:32>(v3498)
  t702 = extract<31:24>(v3498)
  t703 = extract<23:16>(v3498)
  t704 = extract<15:8>(v3498)
  t705 = extract<63:56>(v3919)
  t706 = extract<55:48>(v3919)
  t707 = extract<47:40>(v3919)
  t708 = extract<39:32>(v3919)
  t709 = extract<31:24>(v3919)
  t710 = extract<23:16>(v3919)
  t711 = extract<15:8>(v3919)
  t712 = (v3947 - v3954)
  t713 = ((v3962 == 1) ? 0x1 : 0x0)
  t714 = (v4021 - v4028)
  t715 = extract<31:0>(v4047)
  t716 = (v4111 - v4128)
  t717 = extract<31:0>(v4145)
  t718 = ((v4143 == 1) ? 0x1 : 0x0)
  t719 = (((v4043 == 1) ? 0x1 : 0x0) & ((v3962 == 1) ? 0x1 : 0x0))
  t720 = zext<?>(v4226)
  t721 = extract<31:24>(v4227)
  t722 = extract<23:16>(v4227)
  t723 = extract<15:8>(v4227)
  t724 = (v4227 & v4147)
  t725 = extract<63:56>(v4238)
  t726 = extract<55:48>(v4238)
  t727 = extract<47:40>(v4238)
  t728 = extract<39:32>(v4238)
  t729 = extract<31:24>(v4237)
  t730 = extract<23:16>(v4237)
  t731 = extract<15:8>(v4237)
  t732 = (v4443 - v4450)
  t733 = ((v4458 == 1) ? 0x1 : 0x0)
  t734 = extract<63:56>(v4508)
  t735 = extract<55:48>(v4508)
  t736 = extract<47:40>(v4508)
  t737 = extract<39:32>(v4508)
  t738 = extract<31:24>(v4508)
  t739 = extract<23:16>(v4508)
  t740 = extract<15:8>(v4508)
  t741 = (v4542 - v4549)
  t742 = ((v4557 == 1) ? 0x1 : 0x0)
  t743 = extract<31:0>(v4460)
  t744 = (v4635 - v4642)
  t745 = extract<31:0>(v4659)
  t746 = extract<63:56>(v4720)
  t747 = extract<55:48>(v4720)
  t748 = extract<47:40>(v4720)
  t749 = extract<39:32>(v4720)
  t750 = extract<31:24>(v4720)
  t751 = extract<23:16>(v4720)
  t752 = extract<15:8>(v4720)
  t753 = (v5186 - v5193)
  t754 = extract<31:0>(v5210)
  t755 = extract<63:56>(v5316)
  t756 = extract<55:48>(v5316)
  t757 = extract<47:40>(v5316)
  t758 = extract<39:32>(v5316)
  t759 = extract<31:24>(v5316)
  t760 = extract<23:16>(v5316)
  t761 = extract<15:8>(v5316)
  t762 = extract<63:56>(v5451)
  t763 = extract<55:48>(v5451)
  t764 = extract<47:40>(v5451)
  t765 = extract<39:32>(v5451)
  t766 = extract<31:24>(v5451)
  t767 = extract<23:16>(v5451)
  t768 = extract<15:8>(v5451)
  t769 = extract<63:56>(v5459)
  t770 = extract<55:48>(v5459)
  t771 = extract<47:40>(v5459)
  t772 = extract<39:32>(v5459)
  t773 = extract<31:24>(v5459)
  t774 = extract<23:16>(v5459)
  t775 = extract<15:8>(v5459)
  t776 = extract<63:56>(v5665)
  t777 = extract<55:48>(v5665)
  t778 = extract<47:40>(v5665)
  t779 = extract<39:32>(v5665)
  t780 = extract<31:24>(v5665)
  t781 = extract<23:16>(v5665)
  t782 = extract<15:8>(v5665)
  t783 = extract<63:56>(v5713)
  t784 = extract<55:48>(v5713)
  t785 = extract<47:40>(v5713)
  t786 = extract<39:32>(v5713)
  t787 = extract<31:24>(v5713)
  t788 = extract<23:16>(v5713)
  t789 = extract<15:8>(v5713)
  t790 = extract<63:56>(v5915)
  t791 = extract<55:48>(v5915)
  t792 = extract<47:40>(v5915)
  t793 = extract<39:32>(v5915)
  t794 = extract<31:24>(v5915)
  t795 = extract<23:16>(v5915)
  t796 = extract<15:8>(v5915)
  t797 = extract<31:0>(v5964)
  t798 = extract<31:0>(v6029)
  t799 = extract<31:0>(v6056)
  t800 = extract<31:0>(v6101)
  t801 = extract<31:0>((v6109 + v6128))
  t802 = extract<31:0>(v6154)
  t803 = extract<31:0>((v6143 + v6170))
  t804 = extract<31:0>(v6203)
  t805 = (((v3962 == 1) ? 0x1 : 0x0) & ((v4143 == 1) ? 0x1 : 0x0))
  t806 = zext<?>(v6235)
  t807 = (extract<31:0>(v6239) & v6236)
  t808 = extract<7:0>(v6416)
  t809 = extract<31:24>(v6400)
  t810 = extract<23:16>(v6400)
  t811 = extract<15:8>(v6400)
  t812 = extract<7:0>(v6400)
  t813 = extract<31:0>(v6400)
  t814 = extract<15:8>(v6434)
  t815 = extract<7:0>(v6434)
  t816 = extract<15:0>(v6434)
  t817 = extract<55:48>(v6630)
  t818 = extract<47:40>(v6630)
  t819 = extract<39:32>(v6630)
  t820 = extract<31:24>(v6630)
  t821 = extract<23:16>(v6630)
  t822 = extract<15:8>(v6630)
  t823 = extract<63:56>(v6811)
  t824 = extract<55:48>(v6811)
  t825 = extract<47:40>(v6811)
  t826 = extract<39:32>(v6811)
  t827 = extract<31:24>(v6811)
  t828 = extract<23:16>(v6811)
  t829 = extract<15:8>(v6811)
  t830 = extract<63:56>(v6832)
  t831 = extract<55:48>(v6832)
  t832 = extract<47:40>(v6832)
  t833 = extract<39:32>(v6832)
  t834 = extract<31:24>(v6832)
  t835 = extract<23:16>(v6832)
  t836 = extract<15:8>(v6832)
  t837 = (v6899 - v7265)
  t838 = extract<63:56>(v7209)
  t839 = extract<55:48>(v7209)
  t840 = extract<47:40>(v7209)
  t841 = extract<39:32>(v7209)
  t842 = extract<31:24>(v7209)
  t843 = extract<23:16>(v7209)
  t844 = extract<15:8>(v7209)
  t845 = (v6899 - v7376)
  t846 = ((v7380 == 1) ? 0x1 : 0x0)
  t847 = (v6899 - v7390)
  t848 = extract<63:56>(v7567)
  t849 = extract<55:48>(v7567)
  t850 = extract<47:40>(v7567)
  t851 = extract<39:32>(v7567)
  t852 = extract<31:24>(v7567)
  t853 = extract<23:16>(v7567)
  t854 = extract<15:8>(v7567)
  t855 = extract<63:56>(v7870)
  t856 = extract<55:48>(v7870)
  t857 = extract<47:40>(v7870)
  t858 = extract<39:32>(v7870)
  t859 = extract<31:24>(v7870)
  t860 = extract<23:16>(v7870)
  t861 = extract<15:8>(v7870)
  t862 = extract<63:56>(v6899)
  t863 = extract<55:48>(v6899)
  t864 = extract<47:40>(v6899)
  t865 = extract<39:32>(v6899)
  t866 = extract<31:24>(v6899)
  t867 = extract<23:16>(v6899)
  t868 = extract<15:8>(v6899)
  t869 = extract<63:56>(v8427)
  t870 = extract<55:48>(v8427)
  t871 = extract<47:40>(v8427)
  t872 = extract<39:32>(v8427)
  t873 = extract<31:24>(v8427)
  t874 = extract<23:16>(v8427)
  t875 = extract<15:8>(v8427)
  t876 = extract<63:56>(v8469)
  t877 = extract<55:48>(v8469)
  t878 = extract<47:40>(v8469)
  t879 = extract<39:32>(v8469)
  t880 = extract<31:24>(v8469)
  t881 = extract<23:16>(v8469)
  t882 = extract<15:8>(v8469)
  t883 = extract<63:56>(v8482)
  t884 = extract<55:48>(v8482)
  t885 = extract<47:40>(v8482)
  t886 = extract<39:32>(v8482)
  t887 = extract<31:24>(v8482)
  t888 = extract<23:16>(v8482)
  t889 = extract<15:8>(v8482)
  t890 = extract<63:56>(v8495)
  t891 = extract<55:48>(v8495)
  t892 = extract<47:40>(v8495)
  t893 = extract<39:32>(v8495)
  t894 = extract<31:24>(v8495)
  t895 = extract<23:16>(v8495)
  t896 = extract<15:8>(v8495)
  t897 = extract<63:56>(v8508)
  t898 = extract<55:48>(v8508)
  t899 = extract<47:40>(v8508)
  t900 = extract<39:32>(v8508)
  t901 = extract<31:24>(v8508)
  t902 = extract<23:16>(v8508)
  t903 = extract<15:8>(v8508)
  t904 = extract<63:56>(v8536)
  t905 = extract<55:48>(v8536)
  t906 = extract<47:40>(v8536)
  t907 = extract<39:32>(v8536)
  t908 = extract<31:24>(v8536)
  t909 = extract<23:16>(v8536)
  t910 = extract<15:8>(v8536)
  t911 = extract<63:56>(v8181)
  t912 = extract<55:48>(v8181)
  t913 = extract<47:40>(v8181)
  t914 = extract<39:32>(v8181)
  t915 = extract<31:24>(v8181)
  t916 = extract<23:16>(v8181)
  t917 = extract<15:8>(v8181)
  t918 = (v8645 - v8652)
  t919 = (extract<31:0>(v8669) & extract<31:0>(v8579))
  t920 = extract<63:56>(v8712)
  t921 = extract<55:48>(v8712)
  t922 = extract<47:40>(v8712)
  t923 = extract<39:32>(v8712)
  t924 = extract<31:24>(v8711)
  t925 = extract<23:16>(v8711)
  t926 = extract<15:8>(v8711)
  t927 = extract<31:0>(v9054)
  t928 = (v9056 & extract<31:0>(v9059))
  t929 = extract<63:56>(v9062)
  t930 = extract<55:48>(v9062)
  t931 = extract<47:40>(v9062)
  t932 = extract<39:32>(v9062)
  t933 = extract<31:24>(v9061)
  t934 = extract<23:16>(v9061)
  t935 = extract<15:8>(v9061)
  t936 = (extract<31:0>(v9108) & extract<31:0>(v9059))
  t937 = extract<63:56>(v9149)
  t938 = extract<55:48>(v9149)
  t939 = extract<47:40>(v9149)
  t940 = extract<39:32>(v9149)
  t941 = extract<31:24>(v9148)
  t942 = extract<23:16>(v9148)
  t943 = extract<15:8>(v9148)
  t944 = extract<63:56>(v9178)
  t945 = extract<55:48>(v9178)
  t946 = extract<47:40>(v9178)
  t947 = extract<39:32>(v9178)
  t948 = extract<31:24>(v9178)
  t949 = extract<23:16>(v9178)
  t950 = extract<15:8>(v9178)
  t951 = extract<63:56>(v9240)
  t952 = extract<55:48>(v9240)
  t953 = extract<47:40>(v9240)
  t954 = extract<39:32>(v9240)
  t955 = extract<31:24>(v9240)
  t956 = extract<23:16>(v9240)
  t957 = extract<15:8>(v9240)
  t958 = (extract<7:0>(v9054) & (((~(v7401) & ~(v7405)) == 1) ? 0x1 : 0x0))
  t959 = zext<?>(v9271)
  t960 = extract<63:56>(v9273)
  t961 = extract<55:48>(v9273)
  t962 = extract<47:40>(v9273)
  t963 = extract<39:32>(v9273)
  t964 = extract<31:24>(v9272)
  t965 = extract<23:16>(v9272)
  t966 = extract<15:8>(v9272)
  t967 = extract<31:0>(v9493)
  t968 = (v9589 - v9596)
  t969 = (((v9527 == 1) ? 0x1 : 0x0) & (((~(v7401) & ~(v7405)) == 1) ? 0x1 : 0x0))
  t970 = zext<?>(v9610)
  t971 = (extract<31:0>(v9608) & v9611)
  t972 = extract<31:0>(v9770)
  t973 = extract<63:56>(v9805)
  t974 = extract<55:48>(v9805)
  t975 = extract<47:40>(v9805)
  t976 = extract<39:32>(v9805)
  t977 = extract<31:24>(v9805)
  t978 = extract<23:16>(v9805)
  t979 = extract<15:8>(v9805)
  t980 = extract<63:56>(v9855)
  t981 = extract<55:48>(v9855)
  t982 = extract<47:40>(v9855)
  t983 = extract<39:32>(v9855)
  t984 = extract<31:24>(v9855)
  t985 = extract<23:16>(v9855)
  t986 = extract<15:8>(v9855)
  t987 = extract<63:56>(v9942)
  t988 = extract<55:48>(v9942)
  t989 = extract<47:40>(v9942)
  t990 = extract<39:32>(v9942)
  t991 = extract<31:24>(v9614)
  t992 = extract<23:16>(v9614)
  t993 = extract<15:8>(v9614)
  t994 = extract<63:56>(v9964)
  t995 = extract<55:48>(v9964)
  t996 = extract<47:40>(v9964)
  t997 = extract<39:32>(v9964)
  t998 = extract<31:24>(v9964)
  t999 = extract<23:16>(v9964)
  t1000 = extract<15:8>(v9964)
  t1001 = extract<63:56>(v10084)
  t1002 = extract<55:48>(v10084)
  t1003 = extract<47:40>(v10084)
  t1004 = extract<39:32>(v10084)
  t1005 = extract<31:24>(v10084)
  t1006 = extract<23:16>(v10084)
  t1007 = extract<15:8>(v10084)
  t1008 = extract<63:56>(v10218)
  t1009 = extract<55:48>(v10218)
  t1010 = extract<47:40>(v10218)
  t1011 = extract<39:32>(v10218)
  t1012 = extract<31:24>(v10218)
  t1013 = extract<23:16>(v10218)
  t1014 = extract<15:8>(v10218)
  t1015 = extract<63:56>(v10414)
  t1016 = extract<55:48>(v10414)
  t1017 = extract<47:40>(v10414)
  t1018 = extract<39:32>(v10414)
  t1019 = extract<31:24>(v10414)
  t1020 = extract<23:16>(v10414)
  t1021 = extract<15:8>(v10414)
  t1022 = (0x1 | ((v7380 == 1) ? 0x1 : 0x0))
  t1023 = zext<?>(v10455)
  t1024 = extract<63:56>(v10472)
  t1025 = extract<55:48>(v10472)
  t1026 = extract<47:40>(v10472)
  t1027 = extract<39:32>(v10472)
  t1028 = extract<31:24>(v10472)
  t1029 = extract<23:16>(v10472)
  t1030 = extract<15:8>(v10472)
  t1031 = extract<63:56>(v10645)
  t1032 = extract<55:48>(v10645)
  t1033 = extract<47:40>(v10645)
  t1034 = extract<39:32>(v10645)
  t1035 = extract<31:24>(v10645)
  t1036 = extract<23:16>(v10645)
  t1037 = extract<15:8>(v10645)
  t1038 = extract<63:56>(v10802)
  t1039 = extract<55:48>(v10802)
  t1040 = extract<47:40>(v10802)
  t1041 = extract<39:32>(v10802)
  t1042 = extract<31:24>(v10802)
  t1043 = extract<23:16>(v10802)
  t1044 = extract<15:8>(v10802)
  t1045 = extract<63:56>(v10821)
  t1046 = extract<55:48>(v10821)
  t1047 = extract<47:40>(v10821)
  t1048 = extract<39:32>(v10821)
  t1049 = extract<31:24>(v10821)
  t1050 = extract<23:16>(v10821)
  t1051 = extract<15:8>(v10821)
  t1052 = extract<63:56>(v11084)
  t1053 = extract<55:48>(v11084)
  t1054 = extract<47:40>(v11084)
  t1055 = extract<39:32>(v11084)
  t1056 = extract<31:24>(v11084)
  t1057 = extract<23:16>(v11084)
  t1058 = extract<15:8>(v11084)
  t1059 = extract<63:56>(v11092)
  t1060 = extract<55:48>(v11092)
  t1061 = extract<47:40>(v11092)
  t1062 = extract<39:32>(v11092)
  t1063 = extract<31:24>(v11092)
  t1064 = extract<23:16>(v11092)
  t1065 = extract<63:56>(v11124)
  t1066 = extract<55:48>(v11124)
  t1067 = extract<47:40>(v11124)
  t1068 = extract<39:32>(v11124)
  t1069 = extract<31:24>(v11124)
  t1070 = extract<23:16>(v11124)
  t1071 = extract<15:8>(v11124)
  t1072 = extract<63:56>(v11122)
  t1073 = extract<55:48>(v11122)
  t1074 = extract<47:40>(v11122)
  t1075 = extract<39:32>(v11122)
  t1076 = extract<31:24>(v11122)
  t1077 = extract<23:16>(v11122)
  t1078 = extract<15:8>(v11122)
  t1079 = extract<63:56>(v11206)
  t1080 = extract<55:48>(v11206)
  t1081 = extract<47:40>(v11206)
  t1082 = extract<39:32>(v11206)
  t1083 = extract<31:24>(v11206)
  t1084 = extract<23:16>(v11206)
  t1085 = extract<15:8>(v11206)
  t1086 = extract<63:56>(v11243)
  t1087 = extract<55:48>(v11243)
  t1088 = extract<47:40>(v11243)
  t1089 = extract<39:32>(v11243)
  t1090 = extract<31:24>(v11243)
  t1091 = extract<23:16>(v11243)
  t1092 = extract<15:8>(v11243)
  t1093 = extract<63:56>(v11256)
  t1094 = extract<55:48>(v11256)
  t1095 = extract<47:40>(v11256)
  t1096 = extract<39:32>(v11256)
  t1097 = extract<31:24>(v11256)
  t1098 = extract<23:16>(v11256)
  t1099 = extract<15:8>(v11256)
  t1100 = (v11461 & v11446)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b274fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140700c24: mov rbp, rsp
    rbp = v2770;

    // 0x140700c2e: mov rax, r12
    rax = v2673;

    // 0x140700c35: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x140700c3d: mov r14, qword ptr [rax + 0x120]
    r14 = v2057;

    // 0x140700c4b: mov r15, qword ptr [rax + 0x198]
    r15 = v2731;

    // 0x140700c66: sub r14, r13
    r14 = t1;

    // 0x140700c69: add rdx, r14
    rdx = t2;

    // 0x140700c80: mov r9, r12
    r9 = v2805;

    // 0x140700c83: xor r9, r8
    r9 = v2851;

    // 0x140700c8a: mov rcx, r9
    rcx = v2862;

    // 0x140700c91: mov rdi, r9
    rdi = v2862;

    // 0x140700c98: shr rdi, cl
    rdi = v2877;

    // 0x140700c9b: add rax, rdx
    rax = t3;

    // 0x140700caf: mov r9, r12
    r9 = v2805;

    // 0x140700cb2: xor r9, r8
    r9 = v2910;

    // 0x140700cb9: mov rcx, r9
    rcx = v2921;

    // 0x140700cc0: mov r11, r9
    r11 = v2921;

    // 0x140700ceb: mov r9, r12
    r9 = v2805;

    // 0x140700cee: xor r9, rdi
    r9 = v2977;

    // 0x140700cf5: mov rcx, r9
    rcx = v2988;

    // 0x140700cfc: mov r10, r9
    r10 = v2988;

    // 0x140700d1f: or rcx, r8
    rcx = v2970;

    // 0x140700d35: mov r8, r12
    r8 = v2805;

    // 0x140700d38: xor r8, rdi
    r8 = v3069;

    // 0x140700d3f: mov rcx, r8
    rcx = v3080;

    // 0x140700d46: mov r9, r8
    r9 = v3080;

    // 0x140700d77: imul rax, rcx
    rax = v2891;

    // 0x140700d7b: mov r8, rcx
    r8 = v3150;

    // 0x140700db2: add rcx, r14
    rcx = t4;

    // 0x140700dbf: add r9, rcx
    r9 = t5;

    // 0x140700dc9: mov rdi, rcx
    rdi = v3234;

    // 0x140700dcc: mov rdx, rcx
    rdx = v3234;

    // 0x140700dd2: mov rcx, rdi
    rcx = v3240;

    // 0x140700dd5: sub rcx, rax
    rcx = t6;

    // 0x140700dd8: mov rsi, rcx
    rsi = v3250;

    // 0x140700ddb: add rax, r13
    rax = t7;

    // 0x140700de2: imul r9, r8
    r9 = v3226;

    // 0x140700de6: add r13, r9
    r13 = t8;

    // 0x140700ded: sub rdi, r9
    rdi = t9;

    // 0x140700df0: mov r13, rdi
    r13 = v3302;

    // 0x140700e00: mov r8, qword ptr [rbp - 0x60]
    r8 = v2673;

    // 0x140700e04: mov rax, qword ptr [r8 + 0xa8]
    rax = v2315;

    // 0x140700e29: mov r14, rdx
    r14 = v3238;

    // 0x140700e54: add rcx, r10
    rcx = v3381;

    // 0x140700e8a: add r9, qword ptr [r8 + 0x150]
    r9 = v2403;

    // 0x140700eb6: add r14, rcx
    r14 = v3361;

    // 0x140700ee0: sub r9, rcx
    r9 = v3607;

    // 0x140700ef0: mov r13, rax
    r13 = v3625;

    // 0x140700f21: mov rcx, qword ptr [r8 + 0xc0]
    rcx = v2390;

    // 0x140700f3f: mov rax, rcx
    rax = v3705;

    // 0x140700f42: mov rbx, qword ptr [r8 + 0x50]
    rbx = v2054;

    // 0x140700f50: mov r15, rbx
    r15 = v3715;

    // 0x140700f53: xor r15, r14
    r15 = t10;

    // 0x140700f56: imul r15, r14
    r15 = t11;

    // 0x140700f5a: mov rcx, r15
    rcx = v3728;

    // 0x140700f5d: shr rcx, 0x3c
    rcx = t12;

    // 0x140700f61: mov r10, r15
    r10 = v3728;

    // 0x140700f64: shr r10, 0x20
    r10 = t13;

    // 0x140700f68: shr r10, cl
    r10 = t14;

    // 0x140700f76: add rax, r9
    rax = v3713;

    // 0x140700f80: xor r10, r15
    r10 = t15;

    // 0x140700f83: imul r10, r14
    r10 = t16;

    // 0x140700f91: mov r14, rbx
    r14 = v3715;

    // 0x140700f94: xor r14, r9
    r14 = t17;

    // 0x140700f97: imul r14, r9
    r14 = t18;

    // 0x140700f9b: mov rcx, r14
    rcx = v3813;

    // 0x140700f9e: shr rcx, 0x3c
    rcx = t19;

    // 0x140700fa2: mov rdx, r14
    rdx = v3813;

    // 0x140700fa5: shr rdx, 0x20
    rdx = t20;

    // 0x140700fa9: shr rdx, cl
    rdx = t21;

    // 0x140700fb6: mov rax, rbx
    rax = v3715;

    // 0x140700fb9: xor rax, r15
    rax = t22;

    // 0x140700fbc: imul rax, r15
    rax = t23;

    // 0x140700fc0: mov rcx, rax
    rcx = v3853;

    // 0x140700fc3: shr rcx, 0x3c
    rcx = t24;

    // 0x140700fc7: mov r12, rax
    r12 = v3853;

    // 0x140700fca: shr r12, 0x20
    r12 = t25;

    // 0x140700fce: shr r12, cl
    r12 = t26;

    // 0x140700fd1: xor rdx, r14
    rdx = t27;

    // 0x140700fd4: imul rdx, r9
    rdx = t28;

    // 0x140700fd8: xor r12, rax
    r12 = t29;

    // 0x140700fdb: imul r12, r15
    r12 = t30;

    // 0x140700fea: xor rdx, r10
    rdx = t31;

    // 0x140700ffe: add r14, rdx
    r14 = t32;

    // 0x140701001: xor r12, r10
    r12 = t33;

    // 0x140701011: sete r12b
    r12 = t34;

    // 0x140701023: mov r9, rbx
    r9 = v3715;

    // 0x140701026: xor r9, rax
    r9 = t35;

    // 0x140701029: imul r9, rax
    r9 = t36;

    // 0x14070102d: mov rcx, r9
    rcx = v3981;

    // 0x140701030: shr rcx, 0x3c
    rcx = t37;

    // 0x140701034: mov r15, r9
    r15 = v3981;

    // 0x140701037: shr r15, 0x20
    r15 = t38;

    // 0x14070103b: shr r15, cl
    r15 = t39;

    // 0x14070103e: xor r15, r9
    r15 = t40;

    // 0x140701041: imul r15, rax
    r15 = t41;

    // 0x140701045: xor r15, r10
    r15 = t42;

    // 0x140701057: sete cl
    rcx = t43;

    // 0x14070105a: mov rdx, rcx
    rdx = v4045;

    // 0x14070106e: mov r9, rbx
    r9 = v3715;

    // 0x140701071: xor r9, rax
    r9 = t44;

    // 0x140701074: imul r9, rax
    r9 = t45;

    // 0x140701078: mov rcx, r9
    rcx = v4071;

    // 0x14070107b: shr rcx, 0x3c
    rcx = t46;

    // 0x14070107f: mov r15, r9
    r15 = v4071;

    // 0x140701082: shr r15, 0x20
    r15 = t47;

    // 0x140701086: shr r15, cl
    r15 = t48;

    // 0x140701089: xor r15, r9
    r15 = t49;

    // 0x14070108c: imul r15, rax
    r15 = t50;

    // 0x140701090: xor r15, r10
    r15 = t51;

    // 0x140701093: mov r9d, edx
    r9 = t52;

    // 0x140701096: and r9b, r12b
    r9 = t53;

    // 0x1407010a8: sete cl
    rcx = t54;

    // 0x1407010ab: mov r15d, ecx
    r15 = t55;

    // 0x1407010bb: mov r10, qword ptr [rbp - 0x98]
    r10 = v2805;

    // 0x1407010c2: xor r10, rax
    r10 = v4157;

    // 0x1407010c9: mov rcx, r10
    rcx = v4168;

    // 0x1407010d0: mov rdx, r10
    rdx = v4168;

    // 0x1407010eb: movzx eax, r9b
    rax = t56;

    // 0x1407010f2: and eax, r15d
    rax = t57;

    // 0x1407010fc: imul r14, rax
    r14 = t58;

    // 0x140701100: mov rax, rdx
    rax = v4208;

    // 0x140701103: sub rax, r14
    rax = t59;

    // 0x140701110: add r13, rax
    r13 = t60;

    // 0x140701113: imul r13, qword ptr [rbp - 0x68]
    r13 = v4272;

    // 0x140701118: add r13, r14
    r13 = t61;

    // 0x14070111b: mov r10, qword ptr [r8 + 0x88]
    r10 = v2058;

    // 0x14070112c: mov rax, r10
    rax = v4292;

    // 0x14070112f: xor rax, r9
    rax = t62;

    // 0x140701132: imul rax, r9
    rax = t63;

    // 0x140701136: mov rcx, rax
    rcx = v4305;

    // 0x140701139: shr rcx, 0x3c
    rcx = t64;

    // 0x14070113d: mov r14, rax
    r14 = v4305;

    // 0x140701140: shr r14, 0x20
    r14 = t65;

    // 0x140701144: shr r14, cl
    r14 = t66;

    // 0x140701147: xor r14, rax
    r14 = t67;

    // 0x140701154: mov r15, r10
    r15 = v4292;

    // 0x140701157: xor r15, rax
    r15 = t68;

    // 0x14070115a: imul r15, rax
    r15 = t69;

    // 0x14070115e: mov rcx, r15
    rcx = v4352;

    // 0x140701161: shr rcx, 0x3c
    rcx = t70;

    // 0x140701165: mov r12, r15
    r12 = v4352;

    // 0x140701168: shr r12, 0x20
    r12 = t71;

    // 0x14070116c: shr r12, cl
    r12 = t72;

    // 0x14070116f: imul r14, r9
    r14 = t73;

    // 0x140701173: xor r12, r15
    r12 = t74;

    // 0x140701176: imul r12, rax
    r12 = t75;

    // 0x14070117a: mov rax, qword ptr [rbp - 0x18]
    rax = v2820;

    // 0x14070117e: mov r11, qword ptr [rbp - 0x90]
    r11 = v3205;

    // 0x140701196: sub rcx, r13
    rcx = t76;

    // 0x1407011a1: xor r12, r14
    r12 = t77;

    // 0x1407011b1: sete dl
    rdx = t78;

    // 0x1407011c1: mov r9, r10
    r9 = v4292;

    // 0x1407011c4: xor r9, rax
    r9 = t79;

    // 0x1407011c7: imul r9, rax
    r9 = t80;

    // 0x1407011cb: mov rcx, r9
    rcx = v4477;

    // 0x1407011ce: shr rcx, 0x3c
    rcx = t81;

    // 0x1407011d2: mov r15, r9
    r15 = v4477;

    // 0x1407011d5: shr r15, 0x20
    r15 = t82;

    // 0x1407011d9: shr r15, cl
    r15 = t83;

    // 0x1407011dc: mov r12, qword ptr [r8]
    r12 = v2710;

    // 0x1407011df: mov rcx, qword ptr [r8 + 8]
    rcx = v2048;

    // 0x1407011ea: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3260;

    // 0x1407011ee: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3443;

    // 0x1407011f2: mov dil, byte ptr [rbp - 1]
    rdi = t84;

    // 0x1407011fa: xor r15, r9
    r15 = t85;

    // 0x1407011fd: imul r15, rax
    r15 = t86;

    // 0x140701201: xor r15, r14
    r15 = t87;

    // 0x140701211: sete r8b
    r8 = t88;

    // 0x140701223: mov rsi, r10
    rsi = v4292;

    // 0x140701226: xor rsi, rax
    rsi = t89;

    // 0x140701229: imul rsi, rax
    rsi = t90;

    // 0x14070122d: mov rcx, rsi
    rcx = v4576;

    // 0x140701230: shr rcx, 0x3c
    rcx = t91;

    // 0x140701234: mov rdi, rsi
    rdi = v4576;

    // 0x140701237: shr rdi, 0x20
    rdi = t92;

    // 0x14070123b: shr rdi, cl
    rdi = t93;

    // 0x14070123e: xor rdi, rsi
    rdi = t94;

    // 0x140701241: imul rdi, rax
    rdi = t95;

    // 0x140701245: mov esi, edx
    rsi = t96;

    // 0x140701247: and sil, r8b
    rsi = t97;

    // 0x14070124a: mov r8, r11
    r8 = v4398;

    // 0x14070124d: and sil, r8b
    rsi = t98;

    // 0x140701250: xor rdi, r14
    rdi = t99;

    // 0x140701262: sete cl
    rcx = t100;

    // 0x140701265: mov edx, ecx
    rdx = t101;

    // 0x140701274: xor r10, rax
    r10 = t102;

    // 0x140701277: imul r10, rax
    r10 = t103;

    // 0x14070127b: mov rcx, r10
    rcx = v4680;

    // 0x14070127e: shr rcx, 0x3c
    rcx = t104;

    // 0x140701282: mov rdi, r10
    rdi = v4680;

    // 0x140701285: shr rdi, 0x20
    rdi = t105;

    // 0x140701289: shr rdi, cl
    rdi = t106;

    // 0x14070128c: xor rdi, r10
    rdi = t107;

    // 0x14070128f: imul rdi, rax
    rdi = t108;

    // 0x140701293: xor rdi, r14
    rdi = t109;

    // 0x14070129d: mov rax, rdi
    rax = v4720;

    // 0x1407012a0: sub rax, r13
    rax = t110;

    // 0x1407012a3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4428;

    // 0x1407012a7: sub rax, rcx
    rax = v4740;

    // 0x1407012b4: add rdi, rax
    rdi = t111;

    // 0x1407012da: add rsi, r13
    rsi = v4284;

    // 0x1407012e7: sub r11, rsi
    r11 = t112;

    // 0x1407012f5: add rsi, r11
    rsi = v4825;

    // 0x140701302: mov r14, rbx
    r14 = v3715;

    // 0x140701305: xor r14, rax
    r14 = t113;

    // 0x140701308: imul r14, rax
    r14 = t114;

    // 0x14070130c: mov rcx, r14
    rcx = v4879;

    // 0x14070130f: shr rcx, 0x3c
    rcx = t115;

    // 0x140701313: mov r10, r14
    r10 = v4879;

    // 0x140701316: shr r10, 0x20
    r10 = t116;

    // 0x14070131a: shr r10, cl
    r10 = t117;

    // 0x140701327: sub rcx, rsi
    rcx = t118;

    // 0x14070132a: mov rdi, rcx
    rdi = v4910;

    // 0x14070132d: xor r10, r14
    r10 = t119;

    // 0x140701330: imul r10, rax
    r10 = t120;

    // 0x14070133e: mov r14, rbx
    r14 = v3715;

    // 0x140701341: xor r14, rax
    r14 = t121;

    // 0x140701344: imul r14, rax
    r14 = t122;

    // 0x140701348: mov rcx, r14
    rcx = v4942;

    // 0x14070134b: shr rcx, 0x3c
    rcx = t123;

    // 0x14070134f: mov rsi, r14
    rsi = v4942;

    // 0x140701352: shr rsi, 0x20
    rsi = t124;

    // 0x140701356: shr rsi, cl
    rsi = t125;

    // 0x140701359: xor rsi, r14
    rsi = t126;

    // 0x14070135c: imul rsi, rax
    rsi = t127;

    // 0x140701360: xor r10, rsi
    r10 = t128;

    // 0x14070136d: mov r14, rbx
    r14 = v3715;

    // 0x140701370: xor r14, rax
    r14 = t129;

    // 0x140701373: imul r14, rax
    r14 = t130;

    // 0x140701377: mov rcx, r14
    rcx = v5000;

    // 0x14070137a: shr rcx, 0x3c
    rcx = t131;

    // 0x14070137e: mov r15, r14
    r15 = v5000;

    // 0x140701381: shr r15, 0x20
    r15 = t132;

    // 0x140701385: shr r15, cl
    r15 = t133;

    // 0x140701392: xor rcx, r10
    rcx = t134;

    // 0x140701395: xor r15, r14
    r15 = t135;

    // 0x140701398: imul r15, rax
    r15 = t136;

    // 0x14070139c: xor r15, rsi
    r15 = t137;

    // 0x1407013a9: xor rax, r15
    rax = t138;

    // 0x1407013ac: mov r15, qword ptr [rbp - 0x18]
    r15 = v2820;

    // 0x1407013b3: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3596;

    // 0x1407013d3: or rax, rcx
    rax = t139;

    // 0x1407013d6: sete dil
    rdi = t140;

    // 0x1407013e4: mov r10, rbx
    r10 = v3715;

    // 0x1407013e7: xor r10, rax
    r10 = t141;

    // 0x1407013ea: imul r10, rax
    r10 = t142;

    // 0x1407013ee: mov rcx, r10
    rcx = v5126;

    // 0x1407013f1: shr rcx, 0x3c
    rcx = t143;

    // 0x1407013f5: mov r14, r10
    r14 = v5126;

    // 0x1407013f8: shr r14, 0x20
    r14 = t144;

    // 0x1407013fc: shr r14, cl
    r14 = t145;

    // 0x1407013ff: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3283;

    // 0x140701403: mov r8, qword ptr [rbp - 0x40]
    r8 = v3517;

    // 0x140701411: xor r14, r10
    r14 = t146;

    // 0x140701414: imul r14, rax
    r14 = t147;

    // 0x140701418: xor r14, rsi
    r14 = t148;

    // 0x14070142a: sete cl
    rcx = t149;

    // 0x14070142d: mov r10d, ecx
    r10 = t150;

    // 0x14070143d: xor rbx, r8
    rbx = t151;

    // 0x140701440: imul rbx, r8
    rbx = t152;

    // 0x140701444: mov rcx, rbx
    rcx = v5231;

    // 0x140701447: shr rcx, 0x3c
    rcx = t153;

    // 0x14070144b: mov rax, rbx
    rax = v5231;

    // 0x14070144e: shr rax, 0x20
    rax = t154;

    // 0x140701452: shr rax, cl
    rax = t155;

    // 0x140701455: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3560;

    // 0x140701459: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3772;

    // 0x140701460: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3904;

    // 0x14070146b: xor rax, rbx
    rax = t156;

    // 0x14070146e: imul rax, r8
    rax = t157;

    // 0x140701472: xor rax, rsi
    rax = t158;

    // 0x140701489: add rcx, rax
    rcx = t159;

    // 0x140701490: sub rax, r13
    rax = t160;

    // 0x140701493: sub rax, qword ptr [rbp - 0x20]
    rax = v5335;

    // 0x140701497: sub rax, qword ptr [rbp - 0xd8]
    rax = v5343;

    // 0x14070149e: sub rax, r11
    rax = v5351;

    // 0x1407014a1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5091;

    // 0x1407014a8: sub rax, rdx
    rax = v5359;

    // 0x1407014b5: add rcx, rax
    rcx = t161;

    // 0x1407014b8: add r13, r12
    r13 = t162;

    // 0x1407014bb: add r13, qword ptr [rbp - 0x50]
    r13 = v5387;

    // 0x1407014bf: add r13, r11
    r13 = v5395;

    // 0x1407014c2: add r13, rdx
    r13 = v5403;

    // 0x1407014cf: add rax, r13
    rax = t163;

    // 0x1407014e0: mov r12, rdx
    r12 = v5438;

    // 0x1407014e3: add rax, rcx
    rax = v5421;

    // 0x1407014e6: mov r11, rax
    r11 = v5451;

    // 0x1407014f7: mov r8, r15
    r8 = v5065;

    // 0x1407014fd: mov rax, qword ptr [rbp - 0xe0]
    rax = v4508;

    // 0x140701504: sub rax, rdx
    rax = t164;

    // 0x140701511: add rsi, rax
    rsi = t165;

    // 0x140701540: mov r10b, byte ptr [rbp - 4]
    r10 = t166;

    // 0x140701547: mov r14, qword ptr [rbp - 0x28]
    r14 = v4843;

    // 0x140701556: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4770;

    // 0x14070155a: or r8, rbx
    r8 = v5554;

    // 0x14070155d: imul r8, rsi
    r8 = v5495;

    // 0x140701564: sub rdi, r8
    rdi = t167;

    // 0x140701571: add r9, rdi
    r9 = t168;

    // 0x140701574: sub rsi, r8
    rsi = t169;

    // 0x140701577: add r8, rdx
    r8 = t170;

    // 0x14070157a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5078;

    // 0x140701585: sub rsi, r9
    rsi = v5600;

    // 0x140701588: add r8, r9
    r8 = v5608;

    // 0x140701595: add rdx, r8
    rdx = t171;

    // 0x14070159c: mov r15, r12
    r15 = v5449;

    // 0x1407015a3: add rdx, rsi
    rdx = v5640;

    // 0x1407015a6: mov r9, qword ptr [rbp - 0x60]
    r9 = v2673;

    // 0x1407015bb: imul r11, qword ptr [rbp - 0xa0]
    r11 = t172;

    // 0x1407015cd: add rdx, r11
    rdx = t173;

    // 0x1407015d0: imul rdx, qword ptr [rbp - 0x68]
    rdx = v5705;

    // 0x1407015d9: sub r11, rdx
    r11 = t174;

    // 0x1407015e6: add r8, r11
    r8 = t175;

    // 0x1407015f2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3402;

    // 0x1407015fc: mov rsi, rdx
    rsi = v5770;

    // 0x1407015ff: sub r11, r8
    r11 = v5728;

    // 0x14070160c: add rdx, r11
    rdx = t176;

    // 0x140701617: sub r11, rdx
    r11 = v5779;

    // 0x140701624: add r13, r11
    r13 = t177;

    // 0x14070162b: sub r11, r13
    r11 = v5812;

    // 0x140701638: add r12, r11
    r12 = t178;

    // 0x14070163b: mov rdx, rdi
    rdx = v5616;

    // 0x140701648: or rdx, r15
    rdx = v5865;

    // 0x140701655: imul rsi, rdx
    rsi = v5874;

    // 0x140701687: imul rdx, qword ptr [rbp - 0x108]
    rdx = v3498;

    // 0x14070168f: add rdx, rsi
    rdx = v5911;

    // 0x1407016a3: add r10, qword ptr [rbp - 0x118]
    r10 = t179;

    // 0x1407016aa: add r10, rcx
    r10 = t180;

    // 0x1407016b7: mov r14, qword ptr [rbp - 0x88]
    r14 = v4506;

    // 0x1407016c1: add r8, qword ptr [rbp - 0xf0]
    r8 = t181;

    // 0x1407016e5: mov eax, r8d
    rax = t182;

    // 0x1407016e8: sub al, r10b
    rax = t183;

    // 0x1407016eb: mov r15d, dword ptr [rbp - 0x74]
    r15 = t184;

    // 0x1407016ef: mov ecx, dword ptr [rbp - 0x78]
    rcx = t56;

    // 0x1407016f2: and cl, r15b
    rcx = t185;

    // 0x1407016f5: mul cl
    rax = t186;

    // 0x1407016f7: mov edi, eax
    rdi = t187;

    // 0x1407016f9: add dil, r10b
    rdi = t188;

    // 0x1407016fe: sub cl, dil
    rcx = t189;

    // 0x140701703: mul cl
    rax = t190;

    // 0x140701705: mov ecx, eax
    rcx = t191;

    // 0x140701707: mov ebx, dword ptr [rbp - 0x70]
    rbx = t192;

    // 0x14070170a: and bl, byte ptr [rbp - 1]
    rbx = t193;

    // 0x14070170d: mov rax, qword ptr [rbp - 0x90]
    rax = v3205;

    // 0x140701719: mov r9, rax
    r9 = v6082;

    // 0x140701729: add rbx, qword ptr [rbp - 0xe8]
    rbx = t194;

    // 0x140701730: add cl, dil
    rcx = t195;

    // 0x140701733: mov eax, ebx
    rax = t196;

    // 0x140701735: sub al, cl
    rax = t197;

    // 0x140701737: mul r9b
    rax = t198;

    // 0x14070173a: lea r9d, [rcx + rax]
    r9 = t199;

    // 0x14070173e: neg cl
    rcx = t200;

    // 0x140701740: sub cl, al
    rcx = t200;

    // 0x140701742: mov esi, dword ptr [rbp - 0x10]
    rsi = t201;

    // 0x140701745: and sil, byte ptr [rbp - 0x50]
    rsi = t202;

    // 0x140701759: lea eax, [rcx + rdi]
    rax = t203;

    // 0x14070175c: mov r14, qword ptr [rbp - 0x28]
    r14 = v4843;

    // 0x140701760: mul r14b
    rax = t204;

    // 0x140701763: add r9b, al
    r9 = t205;

    // 0x140701766: sub cl, al
    rcx = t200;

    // 0x140701768: add cl, 0xaf
    rcx = t206;

    // 0x14070176b: mov eax, ecx
    rax = t207;

    // 0x14070176d: mul sil
    rax = t208;

    // 0x140701770: add al, r9b
    rax = t209;

    // 0x140701773: mov cl, byte ptr [rbp - 3]
    rcx = t210;

    // 0x140701776: and cl, r15b
    rcx = t211;

    // 0x140701779: movzx ecx, cl
    rcx = t212;

    // 0x14070177c: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4045;

    // 0x140701783: and r9d, ecx
    r9 = t213;

    // 0x140701786: shr r10, 8
    r10 = t214;

    // 0x14070178a: shr r8, 8
    r8 = t215;

    // 0x14070178e: sub r8, r10
    r8 = t216;

    // 0x140701791: imul r9, r8
    r9 = t217;

    // 0x140701795: add r9, r10
    r9 = t218;

    // 0x14070179c: sub rdx, r9
    rdx = t219;

    // 0x14070179f: mov r8, qword ptr [rbp - 0x68]
    r8 = v3150;

    // 0x1407017a3: imul rdx, r8
    rdx = v6290;

    // 0x1407017a7: add rdx, r9
    rdx = t220;

    // 0x1407017aa: shr rbx, 8
    rbx = t221;

    // 0x1407017ae: sub rbx, rdx
    rbx = t222;

    // 0x1407017b6: lea rcx, [rdx + rbx]
    rcx = v6304;

    // 0x1407017ba: neg rdx
    rdx = t223;

    // 0x1407017bd: sub rdx, rbx
    rdx = v6333;

    // 0x1407017c4: add rdi, rdx
    rdi = t224;

    // 0x1407017cb: add rcx, rdi
    rcx = v6331;

    // 0x1407017ce: sub rdx, rdi
    rdx = v6341;

    // 0x1407017db: add rsi, rdx
    rsi = t225;

    // 0x1407017de: mov r10, qword ptr [rbp - 0x40]
    r10 = v5449;

    // 0x1407017e6: add rsi, rcx
    rsi = v6368;

    // 0x1407017e9: mov r9, qword ptr [rbp - 0x60]
    r9 = v2673;

    // 0x1407017f4: mov rax, rsi
    rax = v6400;

    // 0x1407017f7: shr rax, 0x30
    rax = t226;

    // 0x140701809: shr rsi, 0x20
    rsi = t227;

    // 0x140701815: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3682;

    // 0x14070181c: mov rax, qword ptr [rbp - 0x88]
    rax = v4506;

    // 0x14070185f: imul rsi, r8
    rsi = v6526;

    // 0x140701877: add rdx, rsi
    rdx = v6538;

    // 0x14070188a: mov rax, rdx
    rax = v6560;

    // 0x1407018b3: mov rax, qword ptr [rbp - 0x48]
    rax = v5316;

    // 0x1407018c8: imul rax, qword ptr [rbp - 0xa0]
    rax = t228;

    // 0x1407018d0: sub r11, r12
    r11 = v5834;

    // 0x1407018dd: add rcx, r11
    rcx = t229;

    // 0x1407018e4: add rax, rdi
    rax = t230;

    // 0x1407018e7: add rax, qword ptr [rbp - 0x18]
    rax = t231;

    // 0x1407018eb: add rax, qword ptr [rbp - 0x58]
    rax = v6679;

    // 0x1407018ef: add rax, qword ptr [rbp - 0x38]
    rax = v6687;

    // 0x1407018f3: add rax, r13
    rax = v6695;

    // 0x1407018f6: add rax, r12
    rax = v6703;

    // 0x1407018f9: add rax, rcx
    rax = v6711;

    // 0x140701906: add rcx, rax
    rcx = t232;

    // 0x140701909: add rcx, qword ptr [rbp - 0x20]
    rcx = t233;

    // 0x14070190d: mov r12, r9
    r12 = v6408;

    // 0x140701917: pop rbp
    rbp = v2057;

    // 0x14043c983: mov rax, qword ptr [r12 + 0x198]
    rax = t234;

    // 0x14043c996: xor rbx, rbx
    rbx = v6327;

    // 0x1400520e8: mov rax, qword ptr [r12]
    rax = v5459;

    // 0x1400520f6: add rcx, rax
    rcx = t235;

    // 0x140052107: add rdx, rax
    rdx = t236;

    // 0x140052112: add rcx, qword ptr [r12 + 0xc0]
    rcx = t237;

    // 0x140052124: add rax, rcx
    rax = t238;

    // 0x142a07045: mov rbp, rsp
    rbp = v6871;

    // 0x142a0704f: mov r15, r12
    r15 = v6745;

    // 0x142a07052: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x142a0705a: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v6776;

    // 0x142a07062: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v6832;

    // 0x142a07074: xor rbx, r14
    rbx = t239;

    // 0x142a0707e: mov rdi, r12
    rdi = v6910;

    // 0x142a07084: sub rdi, rbx
    rdi = t240;

    // 0x142a0709b: mov r9, rsi
    r9 = v6897;

    // 0x142a0709e: mov r10, rsi
    r10 = v6897;

    // 0x142a070a1: xor r9, r8
    r9 = v6932;

    // 0x142a070a8: mov rcx, r9
    rcx = v6945;

    // 0x142a070af: mov rsi, r9
    rsi = v6945;

    // 0x142a070b9: add rdx, rdi
    rdx = t241;

    // 0x142a070cd: mov r9, r10
    r9 = v6936;

    // 0x142a070d0: xor r9, rdi
    r9 = v6993;

    // 0x142a070d7: mov rcx, r9
    rcx = v7004;

    // 0x142a070de: mov r8, r9
    r8 = v7004;

    // 0x142a07109: mov r9, r10
    r9 = v6936;

    // 0x142a0710c: mov r13, r10
    r13 = v6936;

    // 0x142a07113: xor r9, rsi
    r9 = v7060;

    // 0x142a0711a: mov rcx, r9
    rcx = v7084;

    // 0x142a07121: mov r10, r9
    r10 = v7084;

    // 0x142a07135: mov rax, r8
    rax = v7040;

    // 0x142a0715c: mov r9, r13
    r9 = v7064;

    // 0x142a0715f: xor r9, rdi
    r9 = v7169;

    // 0x142a07166: mov rcx, r9
    rcx = v7180;

    // 0x142a0716d: mov r10, r9
    r10 = v7180;

    // 0x142a07177: mov r8, qword ptr [r15 + 0x120]
    r8 = v2057;

    // 0x142a071b6: seta sil
    rsi = t242;

    // 0x142a071ba: mov rax, rsi
    rax = v7282;

    // 0x142a071c8: mov rsi, r8
    rsi = v7209;

    // 0x142a071cf: sub rsi, r11
    rsi = t243;

    // 0x142a071dc: xor rdi, r14
    rdi = t244;

    // 0x142a071df: sub rsi, rbx
    rsi = t245;

    // 0x142a071e2: add rdi, rsi
    rdi = t246;

    // 0x142a071e5: sub rdi, rdx
    rdi = v7346;

    // 0x142a071f2: add rcx, rdi
    rcx = t247;

    // 0x142a071f5: imul rcx, rax
    rcx = t248;

    // 0x142a07219: seta al
    rax = t249;

    // 0x142a0722a: xor rdi, r14
    rdi = t250;

    // 0x142a0722d: lea r9, [rdi + r8]
    r9 = t251;

    // 0x142a07231: neg r9
    r9 = t252;

    // 0x142a07234: add r9, rbp
    r9 = t253;

    // 0x142a07237: add r9, -0xe8
    r9 = t254;

    // 0x142a07248: add r10, r9
    r10 = t255;

    // 0x142a0724b: add rdi, rsi
    rdi = t256;

    // 0x142a0724e: mov r9, r15
    r9 = v6893;

    // 0x142a07251: mov r13, qword ptr [r15 + 0xf0]
    r13 = v5890;

    // 0x142a07266: add rdi, r10
    rdi = v7465;

    // 0x142a07269: sub rdi, rdx
    rdi = v7501;

    // 0x142a0726c: sub rdi, rcx
    rdi = t257;

    // 0x142a07279: add rsi, rdi
    rsi = t258;

    // 0x142a0727c: mov rdi, rbx
    rdi = v6903;

    // 0x142a0727f: add rdi, r11
    rdi = t259;

    // 0x142a07282: add rdi, rdx
    rdi = v7537;

    // 0x142a07285: add rdi, rcx
    rdi = t260;

    // 0x142a07288: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7407;

    // 0x142a0728c: imul rsi, rbx
    rsi = t261;

    // 0x142a07290: add rdi, rsi
    rdi = t262;

    // 0x142a072a1: xor r8, r14
    r8 = t263;

    // 0x142a072a4: mov rcx, qword ptr [r15 + 0xa8]
    rcx = v2315;

    // 0x142a072ae: mov rsi, r12
    rsi = v7597;

    // 0x142a072b1: sub rsi, r8
    rsi = t264;

    // 0x142a072be: add rdx, rsi
    rdx = t265;

    // 0x142a072d0: xor rdi, r14
    rdi = t266;

    // 0x142a072d3: lea r10, [r8 + rdx]
    r10 = v7588;

    // 0x142a072d7: sub rdi, r10
    rdi = t267;

    // 0x142a072e4: add rsi, rdi
    rsi = t268;

    // 0x142a072f1: xor rdi, r14
    rdi = t269;

    // 0x142a072f4: sub r12, rdi
    r12 = t270;

    // 0x142a07301: add r11, r12
    r11 = t271;

    // 0x142a07304: sub rdi, r10
    rdi = t272;

    // 0x142a0730b: add rdi, r11
    rdi = v7685;

    // 0x142a0730e: mov r15, qword ptr [rbp - 0x20]
    r15 = v7282;

    // 0x142a07312: imul rsi, r15
    rsi = t273;

    // 0x142a07316: sub rdi, rsi
    rdi = t274;

    // 0x142a07323: add rax, rdi
    rax = t275;

    // 0x142a07326: add r8, rcx
    r8 = t276;

    // 0x142a07329: add r8, rdx
    r8 = v7729;

    // 0x142a0732c: add r8, rsi
    r8 = t277;

    // 0x142a0732f: imul rax, rbx
    rax = t278;

    // 0x142a07333: add r8, rax
    r8 = t279;

    // 0x142a07336: mov rsi, r13
    rsi = v7475;

    // 0x142a07347: mov rax, rsi
    rax = v7767;

    // 0x142a0734d: mov rcx, rax
    rcx = v7778;

    // 0x142a0739c: mov r12, r9
    r12 = v7473;

    // 0x142a0739f: add rsi, qword ptr [r9 + 0x150]
    rsi = v5915;

    // 0x142a073bb: xor rsi, r14
    rsi = t280;

    // 0x142a073be: add rax, rcx
    rax = v7783;

    // 0x142a073cd: mov r11, rax
    r11 = v7909;

    // 0x142a073d3: add r11, r11
    r11 = v7929;

    // 0x142a073d6: lea rcx, [rax + rdi]
    rcx = v7925;

    // 0x142a073da: mov r10, rcx
    r10 = v7944;

    // 0x142a073dd: sub rcx, r11
    rcx = v7944;

    // 0x142a073e3: mov r9, rax
    r9 = v7909;

    // 0x142a07428: mov rcx, r9
    rcx = v8072;

    // 0x142a0742f: mov rax, qword ptr [rbp - 0x70]
    rax = v6895;

    // 0x142a07433: add rax, rsi
    rax = t281;

    // 0x142a07436: sub rcx, rax
    rcx = t282;

    // 0x142a07443: add rdx, rcx
    rdx = t283;

    // 0x142a07450: xor rcx, r14
    rcx = t284;

    // 0x142a07453: sub rcx, rsi
    rcx = t285;

    // 0x142a07456: imul rdx, r15
    rdx = t286;

    // 0x142a0745a: sub rcx, rdx
    rcx = t287;

    // 0x142a07467: add rsi, rcx
    rsi = t288;

    // 0x142a0746a: add rdx, rax
    rdx = t289;

    // 0x142a07477: add rax, rdx
    rax = t290;

    // 0x142a0747a: imul rsi, rbx
    rsi = t291;

    // 0x142a0747e: add rax, rsi
    rax = t292;

    // 0x142a07481: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x142a07490: mov r10, r9
    r10 = v8189;

    // 0x142a07493: xor r10, rsi
    r10 = t293;

    // 0x142a07496: imul r10, rsi
    r10 = t294;

    // 0x142a0749a: mov rcx, r10
    rcx = v8202;

    // 0x142a0749d: shr rcx, 0x3c
    rcx = t295;

    // 0x142a074a1: mov rdx, r10
    rdx = v8202;

    // 0x142a074a4: shr rdx, 0x20
    rdx = t296;

    // 0x142a074a8: shr rdx, cl
    rdx = t297;

    // 0x142a074ab: xor rdx, r10
    rdx = t298;

    // 0x142a074b8: mov r11, r9
    r11 = v8189;

    // 0x142a074bb: xor r11, r10
    r11 = t299;

    // 0x142a074be: imul r11, r10
    r11 = t300;

    // 0x142a074c2: mov rcx, r11
    rcx = v8249;

    // 0x142a074c5: shr rcx, 0x3c
    rcx = t301;

    // 0x142a074c9: mov rdi, r11
    rdi = v8249;

    // 0x142a074cc: shr rdi, 0x20
    rdi = t302;

    // 0x142a074d0: shr rdi, cl
    rdi = t303;

    // 0x142a074d3: imul rdx, rsi
    rdx = t304;

    // 0x142a074d7: xor rdi, r11
    rdi = t305;

    // 0x142a074da: imul rdi, r10
    rdi = t306;

    // 0x142a074e8: mov r10, r9
    r10 = v8189;

    // 0x142a074eb: xor r10, rsi
    r10 = t307;

    // 0x142a074ee: imul r10, rsi
    r10 = t308;

    // 0x142a074f2: mov rcx, r10
    rcx = v8304;

    // 0x142a074f5: shr rcx, 0x3c
    rcx = t309;

    // 0x142a074f9: mov r11, r10
    r11 = v8304;

    // 0x142a074fc: shr r11, 0x20
    r11 = t310;

    // 0x142a07500: shr r11, cl
    r11 = t311;

    // 0x142a07503: xor r11, r10
    r11 = t312;

    // 0x142a07506: imul r11, rsi
    r11 = t313;

    // 0x142a0750a: xor r11, rdx
    r11 = t314;

    // 0x142a07517: xor r10, r11
    r10 = t315;

    // 0x142a07524: mov r11, r9
    r11 = v8189;

    // 0x142a07527: xor r11, rsi
    r11 = t316;

    // 0x142a0752a: imul r11, rsi
    r11 = t317;

    // 0x142a0752e: mov rcx, r11
    rcx = v8371;

    // 0x142a07531: shr rcx, 0x3c
    rcx = t318;

    // 0x142a07535: mov r14, r11
    r14 = v8371;

    // 0x142a07538: shr r14, 0x20
    r14 = t319;

    // 0x142a0753c: shr r14, cl
    r14 = t320;

    // 0x142a0753f: xor r14, r11
    r14 = t321;

    // 0x142a07542: imul r14, rsi
    r14 = t322;

    // 0x142a07546: xor r14, rdx
    r14 = t323;

    // 0x142a07553: xor rcx, r14
    rcx = t324;

    // 0x142a07556: xor rdi, rdx
    rdi = t325;

    // 0x142a0756a: add r14, rdi
    r14 = t326;

    // 0x142a0756f: or rcx, r10
    rcx = t327;

    // 0x142a07572: mov rcx, qword ptr [r12]
    rcx = v6811;

    // 0x142a0757a: mov rcx, qword ptr [r12 + 8]
    rcx = v5665;

    // 0x142a07583: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142a0758f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142a0759e: mov rcx, r12
    rcx = v7868;

    // 0x142a075a8: mov r12, qword ptr [r12 + 0x158]
    r12 = v2059;

    // 0x142a075b0: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x142a075be: mov rcx, qword ptr [rcx + 0x198]
    rcx = v6763;

    // 0x142a075d3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7567;

    // 0x142a075df: sete sil
    rsi = t328;

    // 0x142a075ed: mov rdi, r9
    rdi = v8189;

    // 0x142a075f0: xor rdi, r10
    rdi = t329;

    // 0x142a075f3: imul rdi, r10
    rdi = t330;

    // 0x142a075f7: mov rcx, rdi
    rcx = v8592;

    // 0x142a075fa: shr rcx, 0x3c
    rcx = t331;

    // 0x142a075fe: mov rbx, rdi
    rbx = v8592;

    // 0x142a07601: shr rbx, 0x20
    rbx = t332;

    // 0x142a07605: shr rbx, cl
    rbx = t333;

    // 0x142a07616: xor rbx, rdi
    rbx = t334;

    // 0x142a07619: imul rbx, r10
    rbx = t335;

    // 0x142a0761d: xor rbx, rdx
    rbx = t336;

    // 0x142a0762f: sete dl
    rdx = t337;

    // 0x142a0763c: mov r8, qword ptr [rbp - 0x10]
    r8 = v6936;

    // 0x142a07640: xor r8, rax
    r8 = v8671;

    // 0x142a07647: mov rcx, r8
    rcx = v8682;

    // 0x142a0764e: mov rdi, r8
    rdi = v8682;

    // 0x142a07658: and edx, esi
    rdx = t338;

    // 0x142a07670: imul r14, rdx
    r14 = t339;

    // 0x142a07674: mov rax, rdi
    rax = v8741;

    // 0x142a07677: sub rax, r14
    rax = t340;

    // 0x142a07684: add rsi, rax
    rsi = t341;

    // 0x142a0768c: add rsi, r14
    rsi = v8759;

    // 0x142a07699: mov rdi, r9
    rdi = v8189;

    // 0x142a0769c: xor rdi, rax
    rdi = t342;

    // 0x142a0769f: imul rdi, rax
    rdi = t343;

    // 0x142a076a3: mov rcx, rdi
    rcx = v8806;

    // 0x142a076a6: shr rcx, 0x3c
    rcx = t344;

    // 0x142a076aa: mov rdx, rdi
    rdx = v8806;

    // 0x142a076ad: shr rdx, 0x20
    rdx = t345;

    // 0x142a076b1: shr rdx, cl
    rdx = t346;

    // 0x142a076b4: xor rdx, rdi
    rdx = t347;

    // 0x142a076c1: mov r10, r9
    r10 = v8189;

    // 0x142a076c4: xor r10, rdi
    r10 = t348;

    // 0x142a076c7: imul r10, rdi
    r10 = t349;

    // 0x142a076cb: mov rcx, r10
    rcx = v8853;

    // 0x142a076ce: shr rcx, 0x3c
    rcx = t350;

    // 0x142a076d2: mov r8, r10
    r8 = v8853;

    // 0x142a076d5: shr r8, 0x20
    r8 = t351;

    // 0x142a076d9: shr r8, cl
    r8 = t352;

    // 0x142a076dc: imul rdx, rax
    rdx = t353;

    // 0x142a076e0: xor r8, r10
    r8 = t354;

    // 0x142a076e3: imul r8, rdi
    r8 = t355;

    // 0x142a076e7: xor r8, rdx
    r8 = t356;

    // 0x142a076f4: mov rdi, r9
    rdi = v8189;

    // 0x142a076f7: xor rdi, rax
    rdi = t357;

    // 0x142a076fa: imul rdi, rax
    rdi = t358;

    // 0x142a076fe: mov rcx, rdi
    rcx = v8915;

    // 0x142a07701: shr rcx, 0x3c
    rcx = t359;

    // 0x142a07705: mov r10, rdi
    r10 = v8915;

    // 0x142a07708: shr r10, 0x20
    r10 = t360;

    // 0x142a0770c: shr r10, cl
    r10 = t361;

    // 0x142a07719: xor rcx, r8
    rcx = t362;

    // 0x142a0771c: xor r10, rdi
    r10 = t363;

    // 0x142a0771f: imul r10, rax
    r10 = t364;

    // 0x142a07723: xor r10, rdx
    r10 = t365;

    // 0x142a07730: xor rax, r10
    rax = t366;

    // 0x142a07733: or rax, rcx
    rax = t367;

    // 0x142a07740: mov r8, r9
    r8 = v8189;

    // 0x142a07743: xor r8, rdi
    r8 = t368;

    // 0x142a07746: imul r8, rdi
    r8 = t369;

    // 0x142a0774a: mov rcx, r8
    rcx = v8998;

    // 0x142a0774d: shr rcx, 0x3c
    rcx = t370;

    // 0x142a07751: mov r10, r8
    r10 = v8998;

    // 0x142a07754: shr r10, 0x20
    r10 = t371;

    // 0x142a07758: shr r10, cl
    r10 = t372;

    // 0x142a0775b: xor r10, r8
    r10 = t373;

    // 0x142a0775e: imul r10, rdi
    r10 = t374;

    // 0x142a07762: xor r10, rdx
    r10 = t375;

    // 0x142a0776f: xor rcx, r10
    rcx = t376;

    // 0x142a07772: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6899;

    // 0x142a07776: mov r8d, edi
    r8 = t377;

    // 0x142a07779: mov r11, r15
    r11 = v7705;

    // 0x142a0777c: and r8d, r11d
    r8 = t378;

    // 0x142a0778d: sub rbx, rsi
    rbx = t379;

    // 0x142a07790: imul rbx, r8
    rbx = t380;

    // 0x142a07797: or rcx, rax
    rcx = t381;

    // 0x142a0779a: sete r8b
    r8 = t382;

    // 0x142a077a8: xor r9, rax
    r9 = t383;

    // 0x142a077ab: imul r9, rax
    r9 = t384;

    // 0x142a077af: mov rcx, r9
    rcx = v9119;

    // 0x142a077b2: shr rcx, 0x3c
    rcx = t385;

    // 0x142a077b6: mov r10, r9
    r10 = v9119;

    // 0x142a077b9: shr r10, 0x20
    r10 = t386;

    // 0x142a077bd: shr r10, cl
    r10 = t387;

    // 0x142a077c0: and r8d, r11d
    r8 = t388;

    // 0x142a077c7: xor r10, r9
    r10 = t389;

    // 0x142a077ca: imul r10, rax
    r10 = t390;

    // 0x142a077ce: xor r10, rdx
    r10 = t391;

    // 0x142a077d8: mov rax, r10
    rax = v9178;

    // 0x142a077db: sub rax, rsi
    rax = t392;

    // 0x142a077de: sub rax, rbx
    rax = t393;

    // 0x142a077eb: add r9, rax
    r9 = t394;

    // 0x142a077ee: imul r9, r8
    r9 = t395;

    // 0x142a077f2: mov ecx, edi
    rcx = t396;

    // 0x142a077f4: mov r10, qword ptr [rbp - 0x18]
    r10 = v7407;

    // 0x142a077f8: and cl, r10b
    rcx = t397;

    // 0x142a077fb: lea rax, [rbx + r9]
    rax = t398;

    // 0x142a07803: add rax, rsi
    rax = t399;

    // 0x142a07810: sub r8, rax
    r8 = t400;

    // 0x142a07813: movzx ecx, cl
    rcx = t401;

    // 0x142a0781d: imul r8, rcx
    r8 = t402;

    // 0x142a07821: add rax, r8
    rax = t403;

    // 0x142a0782e: mov r11, r12
    r11 = v8534;

    // 0x142a07831: xor r11, rdx
    r11 = t404;

    // 0x142a07834: imul r11, rdx
    r11 = t405;

    // 0x142a07838: mov rcx, r11
    rcx = v9309;

    // 0x142a0783b: shr rcx, 0x3c
    rcx = t406;

    // 0x142a0783f: mov r14, r11
    r14 = v9309;

    // 0x142a07842: shr r14, 0x20
    r14 = t407;

    // 0x142a07846: shr r14, cl
    r14 = t408;

    // 0x142a07853: sub rdi, rax
    rdi = t409;

    // 0x142a07856: xor r14, r11
    r14 = t410;

    // 0x142a07859: imul r14, rdx
    r14 = t411;

    // 0x142a07867: mov r11, r12
    r11 = v8534;

    // 0x142a0786a: xor r11, rdx
    r11 = t412;

    // 0x142a0786d: imul r11, rdx
    r11 = t413;

    // 0x142a07871: mov rcx, r11
    rcx = v9370;

    // 0x142a07874: shr rcx, 0x3c
    rcx = t414;

    // 0x142a07878: mov rax, r11
    rax = v9370;

    // 0x142a0787b: shr rax, 0x20
    rax = t415;

    // 0x142a0787f: shr rax, cl
    rax = t416;

    // 0x142a07882: xor rax, r11
    rax = t417;

    // 0x142a07885: imul rax, rdx
    rax = t418;

    // 0x142a07889: xor r14, rax
    r14 = t419;

    // 0x142a07896: xor rdx, r14
    rdx = t420;

    // 0x142a078a3: mov r15, r12
    r15 = v8534;

    // 0x142a078a6: xor r15, r11
    r15 = t421;

    // 0x142a078a9: imul r15, r11
    r15 = t422;

    // 0x142a078ad: mov rcx, r15
    rcx = v9437;

    // 0x142a078b0: shr rcx, 0x3c
    rcx = t423;

    // 0x142a078b4: mov r14, r15
    r14 = v9437;

    // 0x142a078b7: shr r14, 0x20
    r14 = t424;

    // 0x142a078bb: shr r14, cl
    r14 = t425;

    // 0x142a078be: xor r14, r15
    r14 = t426;

    // 0x142a078c1: imul r14, r11
    r14 = t427;

    // 0x142a078c5: xor r14, rax
    r14 = t428;

    // 0x142a078d2: xor rcx, r14
    rcx = t429;

    // 0x142a078d5: mov r14, r10
    r14 = v9231;

    // 0x142a078d8: mov r11d, r14d
    r11 = t430;

    // 0x142a078db: and r11b, byte ptr [rbp - 0x78]
    r11 = t431;

    // 0x142a078eb: or rcx, rdx
    rcx = t432;

    // 0x142a078ee: sete dl
    rdx = t433;

    // 0x142a078f1: and dl, r14b
    rdx = t434;

    // 0x142a078fe: mov r14, r12
    r14 = v8534;

    // 0x142a07901: xor r14, r11
    r14 = t435;

    // 0x142a07904: imul r14, r11
    r14 = t436;

    // 0x142a07908: mov rcx, r14
    rcx = v9549;

    // 0x142a0790b: shr rcx, 0x3c
    rcx = t437;

    // 0x142a0790f: mov r15, r14
    r15 = v9549;

    // 0x142a07912: shr r15, 0x20
    r15 = t438;

    // 0x142a07916: shr r15, cl
    r15 = t439;

    // 0x142a07919: xor r15, r14
    r15 = t440;

    // 0x142a0791c: imul r15, r11
    r15 = t441;

    // 0x142a07920: xor r15, rax
    r15 = t442;

    // 0x142a07936: sete r10b
    r10 = t443;

    // 0x142a0793a: movzx ecx, dl
    rcx = t444;

    // 0x142a0793d: and r10d, ecx
    r10 = t445;

    // 0x142a0794a: xor r12, rdx
    r12 = t446;

    // 0x142a0794d: imul r12, rdx
    r12 = t447;

    // 0x142a07951: mov rcx, r12
    rcx = v9631;

    // 0x142a07954: shr rcx, 0x3c
    rcx = t448;

    // 0x142a07958: mov r11, r12
    r11 = v9631;

    // 0x142a0795b: shr r11, 0x20
    r11 = t449;

    // 0x142a0795f: shr r11, cl
    r11 = t450;

    // 0x142a07962: xor r11, r12
    r11 = t451;

    // 0x142a07965: imul r11, rdx
    r11 = t452;

    // 0x142a07969: xor r11, rax
    r11 = t453;

    // 0x142a0796c: sub r11, rsi
    r11 = t454;

    // 0x142a0796f: sub r11, rbx
    r11 = t455;

    // 0x142a07972: sub r11, r9
    r11 = t456;

    // 0x142a07975: sub r11, r8
    r11 = t457;

    // 0x142a07978: sub r11, rdi
    r11 = v9702;

    // 0x142a07985: add rax, r11
    rax = t458;

    // 0x142a07988: add rsi, qword ptr [rbp - 0x68]
    rsi = t459;

    // 0x142a0798c: add rsi, qword ptr [rbp - 0x40]
    rsi = t460;

    // 0x142a07990: add rsi, r8
    rsi = t461;

    // 0x142a07993: add rsi, rdi
    rsi = v9744;

    // 0x142a079a0: add rbx, rsi
    rbx = t462;

    // 0x142a079a3: mov r9, qword ptr [rbp - 0x50]
    r9 = v6899;

    // 0x142a079a7: mov ecx, r9d
    rcx = t463;

    // 0x142a079aa: xor cl, 0x2f
    rcx = t464;

    // 0x142a079ad: add cl, 0xbe
    rcx = t465;

    // 0x142a079b0: mov r14, qword ptr [rbp - 0x60]
    r14 = v8549;

    // 0x142a079b4: mov rdx, r14
    rdx = v9790;

    // 0x142a079ba: imul rax, r10
    rax = t466;

    // 0x142a079be: add rbx, rax
    rbx = t467;

    // 0x142a079c5: mov rax, qword ptr [rbp - 0x48]
    rax = v8482;

    // 0x142a079c9: sub rax, rdx
    rax = v9824;

    // 0x142a079cc: mov r11, qword ptr [rbp - 0x38]
    r11 = v7243;

    // 0x142a079d0: mov r13, r11
    r13 = v9834;

    // 0x142a079d3: mov r15, qword ptr [rbp - 0x58]
    r15 = v8712;

    // 0x142a079d7: or r13, r15
    r13 = v9838;

    // 0x142a079da: mov rcx, r13
    rcx = v9840;

    // 0x142a079dd: imul rcx, rax
    rcx = t468;

    // 0x142a079e1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9149;

    // 0x142a079e5: or rsi, qword ptr [rbp - 0x28]
    rsi = t469;

    // 0x142a079ed: mov r12, qword ptr [rbp - 0x88]
    r12 = v9273;

    // 0x142a079f4: or rsi, r12
    rsi = t470;

    // 0x142a079f7: mov r8, qword ptr [rbp - 0x30]
    r8 = v8566;

    // 0x142a079fb: sub r8, rdx
    r8 = v9882;

    // 0x142a079fe: sub r8, rcx
    r8 = t471;

    // 0x142a07a01: imul r8, rsi
    r8 = t472;

    // 0x142a07a05: add rdx, rcx
    rdx = v9849;

    // 0x142a07a08: mov rsi, rax
    rsi = v9826;

    // 0x142a07a0b: sub rsi, rcx
    rsi = t473;

    // 0x142a07a0e: add rdx, r8
    rdx = t474;

    // 0x142a07a11: sub rsi, r8
    rsi = t475;

    // 0x142a07a14: mov rcx, r10
    rcx = v9615;

    // 0x142a07a17: mov rax, qword ptr [rbp - 0x10]
    rax = v9505;

    // 0x142a07a1b: or rcx, rax
    rcx = v9938;

    // 0x142a07a22: imul rsi, rcx
    rsi = t476;

    // 0x142a07a26: add rsi, rdx
    rsi = t477;

    // 0x142a07a29: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7868;

    // 0x142a07a41: xor rsi, r9
    rsi = t478;

    // 0x142a07a44: mov rcx, r9
    rcx = v9770;

    // 0x142a07a47: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8495;

    // 0x142a07a4e: sub rdx, rsi
    rdx = t479;

    // 0x142a07a5b: add r8, rdx
    r8 = t480;

    // 0x142a07a5e: mov r9, r15
    r9 = v9838;

    // 0x142a07a61: or r9, rax
    r9 = v10027;

    // 0x142a07a64: or r9, r12
    r9 = t481;

    // 0x142a07a67: mov rax, r12
    rax = v9873;

    // 0x142a07a6a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9855;

    // 0x142a07a6e: or r9, rbx
    r9 = t482;

    // 0x142a07a71: mov rdx, r10
    rdx = v9615;

    // 0x142a07a74: or rdx, r11
    rdx = v10054;

    // 0x142a07a77: or rdx, r9
    rdx = t483;

    // 0x142a07a84: add r9, rsi
    r9 = t484;

    // 0x142a07a87: imul r8, rdx
    r8 = t485;

    // 0x142a07a8b: add r9, r8
    r9 = t486;

    // 0x142a07a92: mov rsi, r14
    rsi = v9790;

    // 0x142a07ab3: and r11, r15
    r11 = v10125;

    // 0x142a07ad3: or r12, r15
    r12 = v10159;

    // 0x142a07ad6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8508;

    // 0x142a07add: sub rsi, r12
    rsi = v10204;

    // 0x142a07ae0: imul rsi, rdx
    rsi = t487;

    // 0x142a07ae4: add rsi, r12
    rsi = v10214;

    // 0x142a07af8: mov r11, rcx
    r11 = v10005;

    // 0x142a07afb: xor rdx, rcx
    rdx = t488;

    // 0x142a07b08: sub r9, rdx
    r9 = t489;

    // 0x142a07b15: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7475;

    // 0x142a07b20: add rsi, r9
    rsi = v10250;

    // 0x142a07b23: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8072;

    // 0x142a07b27: add rcx, r9
    rcx = t490;

    // 0x142a07b2a: add r8, r9
    r8 = v10250;

    // 0x142a07b2d: mov r9, r13
    r9 = v9840;

    // 0x142a07b30: imul r9, rsi
    r9 = t491;

    // 0x142a07b34: sub rcx, r9
    rcx = t492;

    // 0x142a07b37: imul rcx, rbx
    rcx = t493;

    // 0x142a07b3b: sub r8, r9
    r8 = t494;

    // 0x142a07b3e: add r9, rcx
    r9 = t495;

    // 0x142a07b41: sub r8, rcx
    r8 = t496;

    // 0x142a07b44: sub rsi, r9
    rsi = t497;

    // 0x142a07b47: add rdx, r9
    rdx = t498;

    // 0x142a07b4a: mov r9, rsi
    r9 = v10334;

    // 0x142a07b4d: imul r9, rax
    r9 = t499;

    // 0x142a07b51: sub r8, r9
    r8 = t500;

    // 0x142a07b54: sub rsi, r9
    rsi = t501;

    // 0x142a07b57: add rdx, r9
    rdx = t502;

    // 0x142a07b5f: sub rsi, r8
    rsi = v10364;

    // 0x142a07b62: add rdx, r8
    rdx = v10372;

    // 0x142a07b6f: add r8, rdx
    r8 = t503;

    // 0x142a07b72: imul rsi, r10
    rsi = t504;

    // 0x142a07b76: add r8, rsi
    r8 = t505;

    // 0x142a07b92: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7479;

    // 0x142a07b9a: or sil, byte ptr [rbp - 1]
    rsi = t506;

    // 0x142a07b9e: movzx esi, sil
    rsi = t507;

    // 0x142a07ba2: or rsi, r10
    rsi = t508;

    // 0x142a07ba5: mov r15, r10
    r15 = v9615;

    // 0x142a07ba8: imul rsi, qword ptr [rbp - 0xd8]
    rsi = t509;

    // 0x142a07bb0: add rsi, rdx
    rsi = v10468;

    // 0x142a07bc4: mov r8, r11
    r8 = v10239;

    // 0x142a07bc7: xor rsi, r11
    rsi = t510;

    // 0x142a07bd4: add rdx, rsi
    rdx = t511;

    // 0x142a07bd7: mov r9, qword ptr [rbp - 0x30]
    r9 = v8566;

    // 0x142a07bdb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8536;

    // 0x142a07be2: sub r11, r9
    r11 = v10514;

    // 0x142a07be5: imul r13, r11
    r13 = t512;

    // 0x142a07be9: add r9, r13
    r9 = v10524;

    // 0x142a07bec: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7209;

    // 0x142a07bf3: sub rsi, r9
    rsi = t513;

    // 0x142a07bf6: add rdx, rsi
    rdx = t514;

    // 0x142a07bf9: imul rdx, rbx
    rdx = t515;

    // 0x142a07c07: xor rsi, r8
    rsi = t516;

    // 0x142a07c0a: sub rsi, r9
    rsi = t517;

    // 0x142a07c0d: sub rsi, rdx
    rsi = t518;

    // 0x142a07c1a: add r8, rsi
    r8 = t519;

    // 0x142a07c1d: add r13, rdx
    r13 = t520;

    // 0x142a07c20: mov rsi, r11
    rsi = v10516;

    // 0x142a07c23: sub rsi, r13
    rsi = t521;

    // 0x142a07c26: imul r8, rax
    r8 = t522;

    // 0x142a07c2a: mov r11, rax
    r11 = v10043;

    // 0x142a07c2d: sub rsi, r8
    rsi = t523;

    // 0x142a07c30: imul rsi, qword ptr [rbp - 0x48]
    rsi = t524;

    // 0x142a07c35: add rdx, r9
    rdx = t525;

    // 0x142a07c38: add rdx, r8
    rdx = t526;

    // 0x142a07c3b: add rdx, rsi
    rdx = t527;

    // 0x142a07c4f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8469;

    // 0x142a07c53: add rax, rcx
    rax = t528;

    // 0x142a07c56: mov r9, qword ptr [rbp - 0x60]
    r9 = v8549;

    // 0x142a07c5a: sub rcx, r9
    rcx = v10666;

    // 0x142a07c67: add rdx, rcx
    rdx = t529;

    // 0x142a07c6a: add rdx, qword ptr [rbp - 0xb8]
    rdx = t530;

    // 0x142a07c71: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6895;

    // 0x142a07c75: mov r10, qword ptr [rbp - 0x90]
    r10 = v9178;

    // 0x142a07c7c: add r10, rcx
    r10 = t531;

    // 0x142a07c7f: add r10, rbx
    r10 = t532;

    // 0x142a07c82: mov r8, qword ptr [rbp - 0x38]
    r8 = v7243;

    // 0x142a07c8a: sub r10, rdx
    r10 = v10716;

    // 0x142a07c97: add rsi, r10
    rsi = t533;

    // 0x142a07c9a: add r9, rdx
    r9 = v10726;

    // 0x142a07c9d: sub rcx, rdx
    rcx = v10678;

    // 0x142a07ca0: mov r10, qword ptr [rbp - 0x20]
    r10 = v9149;

    // 0x142a07ca4: imul rsi, r10
    rsi = t534;

    // 0x142a07ca8: add r9, rsi
    r9 = v10766;

    // 0x142a07cab: sub rcx, rsi
    rcx = t535;

    // 0x142a07cb8: add rdx, rcx
    rdx = t536;

    // 0x142a07cbb: mov r14, qword ptr [rbp - 0x10]
    r14 = v9505;

    // 0x142a07cc3: add rdx, r9
    rdx = v10770;

    // 0x142a07ccd: add rax, qword ptr [rbp - 0xc0]
    rax = t537;

    // 0x142a07ce5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8712;

    // 0x142a07ce9: imul rax, rdx
    rax = t538;

    // 0x142a07cf7: imul rcx, rdx
    rcx = t539;

    // 0x142a07d05: add rdx, rcx
    rdx = t540;

    // 0x142a07d0c: sub rcx, rdx
    rcx = v10850;

    // 0x142a07d19: add rsi, rcx
    rsi = t541;

    // 0x142a07d1c: imul rsi, qword ptr [rbp - 0x28]
    rsi = t542;

    // 0x142a07d21: sub rcx, rsi
    rcx = t543;

    // 0x142a07d2e: add r8, rcx
    r8 = t544;

    // 0x142a07d31: imul r8, r10
    r8 = t545;

    // 0x142a07d35: sub rcx, r8
    rcx = t546;

    // 0x142a07d42: lea r10, [rcx + r9]
    r10 = t547;

    // 0x142a07d46: imul r10, r11
    r10 = t548;

    // 0x142a07d4a: sub rcx, r10
    rcx = t549;

    // 0x142a07d57: add r11, rcx
    r11 = t550;

    // 0x142a07d5e: sub rcx, r11
    rcx = v10928;

    // 0x142a07d61: add rcx, r9
    rcx = t551;

    // 0x142a07d64: imul rcx, r15
    rcx = t552;

    // 0x142a07d68: add rax, rbx
    rax = t553;

    // 0x142a07d6b: add rax, rdx
    rax = v10970;

    // 0x142a07d6e: add rax, rsi
    rax = t554;

    // 0x142a07d71: add rax, r8
    rax = t555;

    // 0x142a07d74: add rax, r10
    rax = t556;

    // 0x142a07d77: add rax, r11
    rax = v11002;

    // 0x142a07d7a: add rax, rcx
    rax = t557;

    // 0x142a07d87: add rcx, rax
    rcx = t558;

    // 0x142a07d8a: add rcx, qword ptr [rbp - 0x18]
    rcx = t559;

    // 0x142a07d8e: mov r12, rdi
    r12 = v9972;

    // 0x142a07d98: pop rbp
    rbp = v6759;

    // 0x1403d1f8d: mov rsp, r12
    rsp = v11044;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9964;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10084;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v10218;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10414;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10472;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10645;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11078;

    // 0x14014ff7b: mov rax, rcx
    rax = v11072;

    // 0x14014ff88: mov r10, rsi
    r10 = v11206;

    // 0x14014ff8b: imul r10, r8
    r10 = t560;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11214;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t561;

    // 0x14014ff96: mov rcx, r10
    rcx = v11214;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t562;

    // 0x14014ff9d: shr rbx, cl
    rbx = t563;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11128;

    // 0x14014ffa3: xor rbx, r10
    rbx = t564;

    // 0x14014ffa6: imul rbx, r8
    rbx = t565;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t566;

    // 0x14014ffad: shl rax, 0x30
    rax = t567;

    // 0x14014ffb1: or rax, r9
    rax = t568;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t569;

    // 0x14014ffc9: neg rcx
    rcx = t570;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t571;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t572;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t573;

    // 0x14014fff8: imul rdx, rbx
    rdx = t574;

    // 0x140150003: sub r9, rdx
    r9 = t575;

    // 0x140150006: mov rdx, rax
    rdx = v11270;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v11333;

    // 0x140097d94: mov rax, rcx
    rax = v11310;

    // 0x140097da1: mov r10, rcx
    r10 = v11310;

    // 0x140097da4: imul r10, rdx
    r10 = t576;

    // 0x140097da8: mov rsi, r10
    rsi = v11391;

    // 0x140097dab: shr rsi, 0x20
    rsi = t577;

    // 0x140097daf: mov rcx, r10
    rcx = v11391;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t578;

    // 0x140097db6: shr rsi, cl
    rsi = t579;

    // 0x140097db9: xor rsi, r10
    rsi = t580;

    // 0x140097dbc: imul rsi, rdx
    rsi = t581;

    // 0x140097dc0: xor rsi, rax
    rsi = t582;

    // 0x140097dcd: imul rax, rsi
    rax = t583;

    // 0x140097ddb: xor rcx, rax
    rcx = t584;

    // 0x140097de8: imul rax, rsi
    rax = t585;

    // 0x140097df6: xor r11, rax
    r11 = t586;

    // 0x140097e03: imul rax, rsi
    rax = t587;

    // 0x140097e11: xor rsi, rax
    rsi = t588;

    // 0x140097e14: mov r10, rcx
    r10 = v11446;

    // 0x140097e1c: mov rax, r10
    rax = v11483;

    // 0x140097e1f: mul r9
    rax = t589;
    rdx = t590;

    // 0x140097e22: div r8
    rax = t591;
    rdx = t592;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t593;
    *(uint8_t*)0x7fff001fee4e = t594;
    *(uint8_t*)0x7fff001fee4d = t595;
    *(uint8_t*)0x7fff001fee4c = t596;
    *(uint8_t*)0x7fff001fee4b = t597;
    *(uint8_t*)0x7fff001fee4a = t598;
    *(uint8_t*)0x7fff001fee49 = t599;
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
    *(uint8_t*)0x7fff001fee77 = t600;
    *(uint8_t*)0x7fff001fee76 = t601;
    *(uint8_t*)0x7fff001fee75 = t602;
    *(uint8_t*)0x7fff001fee74 = t603;
    *(uint8_t*)0x7fff001fee73 = t604;
    *(uint8_t*)0x7fff001fee72 = t605;
    *(uint8_t*)0x7fff001fee71 = t606;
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
    *(uint8_t*)0x7fff001fee97 = t607;
    *(uint8_t*)0x7fff001fee96 = t608;
    *(uint8_t*)0x7fff001fee95 = t609;
    *(uint8_t*)0x7fff001fee94 = t610;
    *(uint8_t*)0x7fff001fee93 = t611;
    *(uint8_t*)0x7fff001fee92 = t612;
    *(uint8_t*)0x7fff001fee91 = t613;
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
    *(uint8_t*)0x7fff001feecf = t614;
    *(uint8_t*)0x7fff001feece = t615;
    *(uint8_t*)0x7fff001feecd = t616;
    *(uint8_t*)0x7fff001feecc = t617;
    *(uint8_t*)0x7fff001feecb = t618;
    *(uint8_t*)0x7fff001feeca = t619;
    *(uint8_t*)0x7fff001feec9 = t620;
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
    *(uint8_t*)0x7fff001fee27 = t621;
    *(uint8_t*)0x7fff001fee26 = t622;
    *(uint8_t*)0x7fff001fee25 = t623;
    *(uint8_t*)0x7fff001fee24 = t624;
    *(uint8_t*)0x7fff001fee23 = t625;
    *(uint8_t*)0x7fff001fee22 = t626;
    *(uint8_t*)0x7fff001fee21 = t627;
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
    *(uint8_t*)0x7fff001fef2f = t628;
    *(uint8_t*)0x7fff001fef2e = t629;
    *(uint8_t*)0x7fff001fef2d = t630;
    *(uint8_t*)0x7fff001fef2c = t631;
    *(uint8_t*)0x7fff001fef2b = t632;
    *(uint8_t*)0x7fff001fef2a = t633;
    *(uint8_t*)0x7fff001fef29 = t634;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t635;
    *(uint8_t*)0x7fff001fef3e = t636;
    *(uint8_t*)0x7fff001fef3d = t637;
    *(uint8_t*)0x7fff001fef3c = t638;
    *(uint8_t*)0x7fff001fef3b = t639;
    *(uint8_t*)0x7fff001fef3a = t640;
    *(uint8_t*)0x7fff001fef39 = t641;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t642;
    *(uint8_t*)0x7fff001fef46 = t643;
    *(uint8_t*)0x7fff001fef45 = t644;
    *(uint8_t*)0x7fff001fef44 = t645;
    *(uint8_t*)0x7fff001fef43 = t646;
    *(uint8_t*)0x7fff001fef42 = t647;
    *(uint8_t*)0x7fff001fef41 = t648;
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
    *(uint8_t*)0x7fff001fef67 = t649;
    *(uint8_t*)0x7fff001fef66 = t650;
    *(uint8_t*)0x7fff001fef65 = t651;
    *(uint8_t*)0x7fff001fef64 = t652;
    *(uint8_t*)0x7fff001fef63 = t653;
    *(uint8_t*)0x7fff001fef62 = t654;
    *(uint8_t*)0x7fff001fef61 = t655;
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
    *(uint8_t*)0x7fff001fef97 = t656;
    *(uint8_t*)0x7fff001fef96 = t657;
    *(uint8_t*)0x7fff001fef95 = t658;
    *(uint8_t*)0x7fff001fef94 = t659;
    *(uint8_t*)0x7fff001fef93 = t660;
    *(uint8_t*)0x7fff001fef92 = t661;
    *(uint8_t*)0x7fff001fef91 = t662;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t663;
    *(uint8_t*)0x7fff001fef9e = t664;
    *(uint8_t*)0x7fff001fef9d = t665;
    *(uint8_t*)0x7fff001fef9c = t666;
    *(uint8_t*)0x7fff001fef9b = t667;
    *(uint8_t*)0x7fff001fef9a = t668;
    *(uint8_t*)0x7fff001fef99 = t669;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t670;
    *(uint8_t*)0x7fff001fefb6 = t671;
    *(uint8_t*)0x7fff001fefb5 = t672;
    *(uint8_t*)0x7fff001fefb4 = t673;
    *(uint8_t*)0x7fff001fefb3 = t674;
    *(uint8_t*)0x7fff001fefb2 = t675;
    *(uint8_t*)0x7fff001fefb1 = t676;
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

    // 0x14048d02d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b2750c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b2751d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140700c23: push rbp
    *(uint8_t*)0x7fff001fee37 = t649;
    *(uint8_t*)0x7fff001fee36 = t650;
    *(uint8_t*)0x7fff001fee35 = t651;
    *(uint8_t*)0x7fff001fee34 = t652;
    *(uint8_t*)0x7fff001fee33 = t653;
    *(uint8_t*)0x7fff001fee32 = t654;
    *(uint8_t*)0x7fff001fee31 = t655;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140700c31: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140700c44: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t677;
    *(uint8_t*)0x7fff001fed1e = t678;
    *(uint8_t*)0x7fff001fed1d = t679;
    *(uint8_t*)0x7fff001fed1c = t680;
    *(uint8_t*)0x7fff001fed1b = t681;
    *(uint8_t*)0x7fff001fed1a = t682;
    *(uint8_t*)0x7fff001fed19 = t683;
    *(uint64_t*)0x7fff001fed18 = v2807;

    // 0x140700d28: mov dword ptr [rbp - 0x7c], edi
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x140700d64: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140700d7e: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3150;

    // 0x140700d8c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe0d94513b4c2ac51;

    // 0x140700d8f: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140700d9f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe0d94513b4c2ac52;

    // 0x140700dde: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t684;
    *(uint8_t*)0x7fff001fee06 = t685;
    *(uint8_t*)0x7fff001fee05 = t686;
    *(uint8_t*)0x7fff001fee04 = t687;
    *(uint8_t*)0x7fff001fee03 = t688;
    *(uint8_t*)0x7fff001fee02 = t689;
    *(uint8_t*)0x7fff001fee01 = t690;
    *(uint64_t*)0x7fff001fee00 = v3260;

    // 0x140700de9: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t691;
    *(uint8_t*)0x7fff001fee26 = t692;
    *(uint8_t*)0x7fff001fee25 = t693;
    *(uint8_t*)0x7fff001fee24 = t694;
    *(uint8_t*)0x7fff001fee23 = t695;
    *(uint8_t*)0x7fff001fee22 = t696;
    *(uint8_t*)0x7fff001fee21 = t697;
    *(uint64_t*)0x7fff001fee20 = v3283;

    // 0x140700e3f: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x140700e4c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3402;

    // 0x140700e57: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3205;

    // 0x140700e62: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3443;

    // 0x140700e75: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3479;

    // 0x140700e91: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t698;
    *(uint8_t*)0x7fff001fed2e = t699;
    *(uint8_t*)0x7fff001fed2d = t700;
    *(uint8_t*)0x7fff001fed2c = t701;
    *(uint8_t*)0x7fff001fed2b = t702;
    *(uint8_t*)0x7fff001fed2a = t703;
    *(uint8_t*)0x7fff001fed29 = t704;
    *(uint64_t*)0x7fff001fed28 = v3498;

    // 0x140700e9c: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3517;

    // 0x140700eaf: mov dword ptr [rbp - 0x6c], edx
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x140700eb9: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3560;

    // 0x140700ec9: cmp r15, r9
    *(bytes<0>*)<sym> = 0x5785eb199a143006;

    // 0x140700efd: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x140700f28: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3682;

    // 0x140700f6f: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3596;

    // 0x140700f79: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3772;

    // 0x140700fe3: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v3904;

    // 0x140700fed: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t705;
    *(uint8_t*)0x7fff001fed46 = t706;
    *(uint8_t*)0x7fff001fed45 = t707;
    *(uint8_t*)0x7fff001fed44 = t708;
    *(uint8_t*)0x7fff001fed43 = t709;
    *(uint8_t*)0x7fff001fed42 = t710;
    *(uint8_t*)0x7fff001fed41 = t711;
    *(uint64_t*)0x7fff001fed40 = v3919;

    // 0x14070100e: cmp r12, rax
    *(bytes<0>*)<sym> = t712;

    // 0x140701015: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t713;
    *(uint8_t*)0x7fff001fee2d = t713;

    // 0x140701054: cmp r15, rax
    *(bytes<0>*)<sym> = t714;

    // 0x14070105d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4045;

    // 0x140701093: mov r9d, edx
    *(bytes<0>*)<sym> = t715;

    // 0x1407010a5: cmp r15, rax
    *(bytes<0>*)<sym> = t716;

    // 0x1407010ab: mov r15d, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x1407010ae: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbc = t718;
    *(uint32_t*)0x7fff001fedbc = t717;

    // 0x1407010e4: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xe;
    *(uint8_t*)0x7fff001fed36 = 0x14;
    *(uint8_t*)0x7fff001fed35 = 0x4e;
    *(uint8_t*)0x7fff001fed34 = 0xd9;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0x58;
    *(uint8_t*)0x7fff001fed31 = 0x99;
    *(uint64_t*)0x7fff001fed30 = v4208;

    // 0x1407010eb: movzx eax, r9b
    *(bytes<0>*)<sym> = t719;
    *(bytes<0>*)<sym> = t720;

    // 0x1407010ef: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t721;
    *(uint8_t*)0x7fff001fedba = t722;
    *(uint8_t*)0x7fff001fedb9 = t723;
    *(uint32_t*)0x7fff001fedb8 = v4227;

    // 0x1407010f2: and eax, r15d
    *(bytes<0>*)<sym> = t724;

    // 0x1407010f5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t725;
    *(uint8_t*)0x7fff001fed96 = t726;
    *(uint8_t*)0x7fff001fed95 = t727;
    *(uint8_t*)0x7fff001fed94 = t728;
    *(uint8_t*)0x7fff001fed93 = t729;
    *(uint8_t*)0x7fff001fed92 = t730;
    *(uint8_t*)0x7fff001fed91 = t731;
    *(uint64_t*)0x7fff001fed90 = v4238;

    // 0x140701188: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4400;

    // 0x14070119d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4428;

    // 0x1407011ae: cmp r12, rax
    *(bytes<0>*)<sym> = t732;

    // 0x1407011b4: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t733;
    *(uint8_t*)0x7fff001fee2e = t733;

    // 0x1407011e3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t734;
    *(uint8_t*)0x7fff001fed56 = t735;
    *(uint8_t*)0x7fff001fed55 = t736;
    *(uint8_t*)0x7fff001fed54 = t737;
    *(uint8_t*)0x7fff001fed53 = t738;
    *(uint8_t*)0x7fff001fed52 = t739;
    *(uint8_t*)0x7fff001fed51 = t740;
    *(uint64_t*)0x7fff001fed50 = v4508;

    // 0x1407011f6: mov byte ptr [rsi + rcx], dil
    *(uint8_t*)0x1af = 0x0;

    // 0x14070120e: cmp r15, rax
    *(bytes<0>*)<sym> = t741;

    // 0x140701215: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t742;
    *(uint8_t*)0x7fff001fee2f = t742;

    // 0x140701245: mov esi, edx
    *(bytes<0>*)<sym> = t743;

    // 0x14070125f: cmp rdi, rax
    *(bytes<0>*)<sym> = t744;

    // 0x140701265: mov edx, ecx
    *(bytes<0>*)<sym> = t745;

    // 0x140701267: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = t745;

    // 0x140701296: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t746;
    *(uint8_t*)0x7fff001fed4e = t747;
    *(uint8_t*)0x7fff001fed4d = t748;
    *(uint8_t*)0x7fff001fed4c = t749;
    *(uint8_t*)0x7fff001fed4b = t750;
    *(uint8_t*)0x7fff001fed4a = t751;
    *(uint8_t*)0x7fff001fed49 = t752;
    *(uint64_t*)0x7fff001fed48 = v4720;

    // 0x1407012bd: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4770;

    // 0x1407012c5: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v4788;

    // 0x1407012d6: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4812;

    // 0x1407012ed: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4843;

    // 0x1407013c1: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v5078;

    // 0x1407013cc: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5091;

    // 0x14070140a: mov dword ptr [r8 + rcx], edx
    *(uint8_t*)0x1ab = 0x0;
    *(uint8_t*)0x1aa = 0x0;
    *(uint8_t*)0x1a9 = 0x0;
    *(uint8_t*)0x1a8 = 0x1;
    *(uint32_t*)0x1a8 = 0x1;

    // 0x140701427: cmp r14, rax
    *(bytes<0>*)<sym> = t753;

    // 0x14070142d: mov r10d, ecx
    *(bytes<0>*)<sym> = t754;

    // 0x140701430: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = t754;

    // 0x140701467: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x7fff001fed0f = 0x24;
    *(uint8_t*)0x7fff001fed0e = 0x1b;
    *(uint8_t*)0x7fff001fed0d = 0x81;
    *(uint8_t*)0x7fff001fed0c = 0xb4;
    *(uint8_t*)0x7fff001fed0b = 0xf0;
    *(uint8_t*)0x7fff001fed0a = 0x44;
    *(uint8_t*)0x7fff001fed09 = 0x66;
    *(uint64_t*)0x7fff001fed08 = v5262;

    // 0x14070147f: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v4506;

    // 0x14070148c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t755;
    *(uint8_t*)0x7fff001fedee = t756;
    *(uint8_t*)0x7fff001feded = t757;
    *(uint8_t*)0x7fff001fedec = t758;
    *(uint8_t*)0x7fff001fedeb = t759;
    *(uint8_t*)0x7fff001fedea = t760;
    *(uint8_t*)0x7fff001fede9 = t761;
    *(uint64_t*)0x7fff001fede8 = v5316;

    // 0x1407014d6: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1407014e9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t762;
    *(uint8_t*)0x7fff001fee16 = t763;
    *(uint8_t*)0x7fff001fee15 = t764;
    *(uint8_t*)0x7fff001fee14 = t765;
    *(uint8_t*)0x7fff001fee13 = t766;
    *(uint8_t*)0x7fff001fee12 = t767;
    *(uint8_t*)0x7fff001fee11 = t768;
    *(uint64_t*)0x7fff001fee10 = v5451;

    // 0x14070159f: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v5449;

    // 0x1407015aa: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = t769;
    *(uint8_t*)0x7fff001fee46 = t770;
    *(uint8_t*)0x7fff001fee45 = t771;
    *(uint8_t*)0x7fff001fee44 = t772;
    *(uint8_t*)0x7fff001fee43 = t773;
    *(uint8_t*)0x7fff001fee42 = t774;
    *(uint8_t*)0x7fff001fee41 = t775;
    *(uint64_t*)0x7fff001fee40 = v5459;

    // 0x1407015ad: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t776;
    *(uint8_t*)0x7fff001fee4e = t777;
    *(uint8_t*)0x7fff001fee4d = t778;
    *(uint8_t*)0x7fff001fee4c = t779;
    *(uint8_t*)0x7fff001fee4b = t780;
    *(uint8_t*)0x7fff001fee4a = t781;
    *(uint8_t*)0x7fff001fee49 = t782;
    *(uint64_t*)0x7fff001fee48 = v5665;

    // 0x1407015d5: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t783;
    *(uint8_t*)0x7fff001fee1e = t784;
    *(uint8_t*)0x7fff001fee1d = t785;
    *(uint8_t*)0x7fff001fee1c = t786;
    *(uint8_t*)0x7fff001fee1b = t787;
    *(uint8_t*)0x7fff001fee1a = t788;
    *(uint8_t*)0x7fff001fee19 = t789;
    *(uint64_t*)0x7fff001fee18 = v5713;

    // 0x1407015ee: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5746;

    // 0x140701613: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5797;

    // 0x14070166e: mov qword ptr [r9 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v5890;

    // 0x140701692: mov qword ptr [r9 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t790;
    *(uint8_t*)0x7fff001fef96 = t791;
    *(uint8_t*)0x7fff001fef95 = t792;
    *(uint8_t*)0x7fff001fef94 = t793;
    *(uint8_t*)0x7fff001fef93 = t794;
    *(uint8_t*)0x7fff001fef92 = t795;
    *(uint8_t*)0x7fff001fef91 = t796;
    *(uint64_t*)0x7fff001fef90 = v5915;

    // 0x1407016ce: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x1407016e5: mov eax, r8d
    *(bytes<0>*)<sym> = t797;

    // 0x1407016eb: mov r15d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t717;

    // 0x1407016f7: mov edi, eax
    *(bytes<0>*)<sym> = t798;

    // 0x140701705: mov ecx, eax
    *(bytes<0>*)<sym> = t799;

    // 0x140701707: mov ebx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t745;

    // 0x140701733: mov eax, ebx
    *(bytes<0>*)<sym> = t800;

    // 0x14070173a: lea r9d, [rcx + rax]
    *(bytes<0>*)<sym> = t801;

    // 0x140701742: mov esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t754;

    // 0x140701749: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = t802;

    // 0x140701759: lea eax, [rcx + rdi]
    *(bytes<0>*)<sym> = t803;

    // 0x14070176b: mov eax, ecx
    *(bytes<0>*)<sym> = t804;

    // 0x140701779: movzx ecx, cl
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x140701783: and r9d, ecx
    *(bytes<0>*)<sym> = t807;

    // 0x1407017fb: mov byte ptr [r9 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t808;
    *(uint8_t*)0x7fff001fefdf = t808;

    // 0x140701802: mov dword ptr [r9 + 0x199], esi
    *(uint8_t*)0x7fff001fefdc = t809;
    *(uint8_t*)0x7fff001fefdb = t810;
    *(uint8_t*)0x7fff001fefda = t811;
    *(uint8_t*)0x7fff001fefd9 = t812;
    *(uint32_t*)0x7fff001fefd9 = t813;

    // 0x14070180d: mov word ptr [r9 + 0x19d], si
    *(uint8_t*)0x7fff001fefde = t814;
    *(uint8_t*)0x7fff001fefdd = t815;
    *(uint16_t*)0x7fff001fefdd = t816;

    // 0x140701898: mov dword ptr [r9 + 0x1a1], edx
    *(uint32_t*)0x7fff001fefe1 = 0x1403964;

    // 0x1407018a3: mov word ptr [r9 + 0x1a5], dx
    *(uint16_t*)0x7fff001fefe5 = 0x0;

    // 0x1407018b7: mov qword ptr [r9 + 0x1a9], rax
    *(uint8_t*)0x7fff001fefef = t817;
    *(uint8_t*)0x7fff001fefee = t818;
    *(uint8_t*)0x7fff001fefed = t819;
    *(uint8_t*)0x7fff001fefec = t820;
    *(uint8_t*)0x7fff001fefeb = t821;
    *(uint8_t*)0x7fff001fefea = t822;
    *(uint64_t*)0x7fff001fefe9 = v6630;

    // 0x14043c98e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6763;

    // 0x14043c999: mov qword ptr [r12 + 0x1a8], rbx
    *(uint64_t*)0x7fff001fefe8 = v6776;

    // 0x14043c9a1: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6763;

    // 0x1400520f9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t823;
    *(uint8_t*)0x7fff001fee46 = t824;
    *(uint8_t*)0x7fff001fee45 = t825;
    *(uint8_t*)0x7fff001fee44 = t826;
    *(uint8_t*)0x7fff001fee43 = t827;
    *(uint8_t*)0x7fff001fee42 = t828;
    *(uint8_t*)0x7fff001fee41 = t829;
    *(uint64_t*)0x7fff001fee40 = v6811;

    // 0x14005210a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = t830;
    *(uint8_t*)0x7fff001feff6 = t831;
    *(uint8_t*)0x7fff001feff5 = t832;
    *(uint8_t*)0x7fff001feff4 = t833;
    *(uint8_t*)0x7fff001feff3 = t834;
    *(uint8_t*)0x7fff001feff2 = t835;
    *(uint8_t*)0x7fff001feff1 = t836;
    *(uint64_t*)0x7fff001feff0 = v6832;

    // 0x142a07044: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x39;
    *(uint8_t*)0x7fff001fee31 = 0x64;
    *(uint64_t*)0x7fff001fee30 = v6759;

    // 0x142a0710f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6936;

    // 0x142a07138: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7040;

    // 0x142a07192: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9c0bf184c7c05d5e;

    // 0x142a0719f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7243;

    // 0x142a071b3: cmp r14, rcx
    *(bytes<0>*)<sym> = t837;

    // 0x142a071bd: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7282;

    // 0x142a071c1: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t838;
    *(uint8_t*)0x7fff001fed56 = t839;
    *(uint8_t*)0x7fff001fed55 = t840;
    *(uint8_t*)0x7fff001fed54 = t841;
    *(uint8_t*)0x7fff001fed53 = t842;
    *(uint8_t*)0x7fff001fed52 = t843;
    *(uint8_t*)0x7fff001fed51 = t844;
    *(uint64_t*)0x7fff001fed50 = v7209;

    // 0x142a071cb: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v6895;

    // 0x142a07203: cmp r14, rdi
    *(bytes<0>*)<sym> = t845;

    // 0x142a07206: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t846;
    *(uint8_t*)0x7fff001fee2f = t846;

    // 0x142a07216: cmp r14, rdi
    *(bytes<0>*)<sym> = t847;

    // 0x142a0721c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7407;

    // 0x142a07262: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7479;

    // 0x142a07293: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t848;
    *(uint8_t*)0x7fff001fee06 = t849;
    *(uint8_t*)0x7fff001fee05 = t850;
    *(uint8_t*)0x7fff001fee04 = t851;
    *(uint8_t*)0x7fff001fee03 = t852;
    *(uint8_t*)0x7fff001fee02 = t853;
    *(uint8_t*)0x7fff001fee01 = t854;
    *(uint64_t*)0x7fff001fee00 = v7567;

    // 0x142a0736e: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7475;

    // 0x142a07387: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7849;

    // 0x142a073a6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t855;
    *(uint8_t*)0x7fff001fed5e = t856;
    *(uint8_t*)0x7fff001fed5d = t857;
    *(uint8_t*)0x7fff001fed5c = t858;
    *(uint8_t*)0x7fff001fed5b = t859;
    *(uint8_t*)0x7fff001fed5a = t860;
    *(uint8_t*)0x7fff001fed59 = t861;
    *(uint64_t*)0x7fff001fed58 = v7870;

    // 0x142a073b7: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t862;
    *(uint8_t*)0x7fff001fede6 = t863;
    *(uint8_t*)0x7fff001fede5 = t864;
    *(uint8_t*)0x7fff001fede4 = t865;
    *(uint8_t*)0x7fff001fede3 = t866;
    *(uint8_t*)0x7fff001fede2 = t867;
    *(uint8_t*)0x7fff001fede1 = t868;
    *(uint64_t*)0x7fff001fede0 = v6899;

    // 0x142a07408: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a07410: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a0742b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xb7;
    *(uint8_t*)0x7fff001fedb6 = 0x50;
    *(uint8_t*)0x7fff001fedb5 = 0x25;
    *(uint8_t*)0x7fff001fedb4 = 0xaa;
    *(uint8_t*)0x7fff001fedb3 = 0x16;
    *(uint8_t*)0x7fff001fedb2 = 0xb4;
    *(uint8_t*)0x7fff001fedb1 = 0x1e;
    *(uint64_t*)0x7fff001fedb0 = v8072;

    // 0x142a07559: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t869;
    *(uint8_t*)0x7fff001fed76 = t870;
    *(uint8_t*)0x7fff001fed75 = t871;
    *(uint8_t*)0x7fff001fed74 = t872;
    *(uint8_t*)0x7fff001fed73 = t873;
    *(uint8_t*)0x7fff001fed72 = t874;
    *(uint8_t*)0x7fff001fed71 = t875;
    *(uint64_t*)0x7fff001fed70 = v8427;

    // 0x142a07576: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t876;
    *(uint8_t*)0x7fff001fedce = t877;
    *(uint8_t*)0x7fff001fedcd = t878;
    *(uint8_t*)0x7fff001fedcc = t879;
    *(uint8_t*)0x7fff001fedcb = t880;
    *(uint8_t*)0x7fff001fedca = t881;
    *(uint8_t*)0x7fff001fedc9 = t882;
    *(uint64_t*)0x7fff001fedc8 = v8469;

    // 0x142a0757f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t883;
    *(uint8_t*)0x7fff001fedee = t884;
    *(uint8_t*)0x7fff001feded = t885;
    *(uint8_t*)0x7fff001fedec = t886;
    *(uint8_t*)0x7fff001fedeb = t887;
    *(uint8_t*)0x7fff001fedea = t888;
    *(uint8_t*)0x7fff001fede9 = t889;
    *(uint64_t*)0x7fff001fede8 = v8482;

    // 0x142a07588: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t890;
    *(uint8_t*)0x7fff001fed96 = t891;
    *(uint8_t*)0x7fff001fed95 = t892;
    *(uint8_t*)0x7fff001fed94 = t893;
    *(uint8_t*)0x7fff001fed93 = t894;
    *(uint8_t*)0x7fff001fed92 = t895;
    *(uint8_t*)0x7fff001fed91 = t896;
    *(uint64_t*)0x7fff001fed90 = v8495;

    // 0x142a07597: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t897;
    *(uint8_t*)0x7fff001fed8e = t898;
    *(uint8_t*)0x7fff001fed8d = t899;
    *(uint8_t*)0x7fff001fed8c = t900;
    *(uint8_t*)0x7fff001fed8b = t901;
    *(uint8_t*)0x7fff001fed8a = t902;
    *(uint8_t*)0x7fff001fed89 = t903;
    *(uint64_t*)0x7fff001fed88 = v8508;

    // 0x142a075a1: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v7868;

    // 0x142a075b7: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t904;
    *(uint8_t*)0x7fff001fed86 = t905;
    *(uint8_t*)0x7fff001fed85 = t906;
    *(uint8_t*)0x7fff001fed84 = t907;
    *(uint8_t*)0x7fff001fed83 = t908;
    *(uint8_t*)0x7fff001fed82 = t909;
    *(uint8_t*)0x7fff001fed81 = t910;
    *(uint64_t*)0x7fff001fed80 = v8536;

    // 0x142a075c5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8549;

    // 0x142a075db: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8566;

    // 0x142a07612: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = t911;
    *(uint8_t*)0x7fff001ff00e = t912;
    *(uint8_t*)0x7fff001ff00d = t913;
    *(uint8_t*)0x7fff001ff00c = t914;
    *(uint8_t*)0x7fff001ff00b = t915;
    *(uint8_t*)0x7fff001ff00a = t916;
    *(uint8_t*)0x7fff001ff009 = t917;
    *(uint64_t*)0x7fff001ff008 = v8181;

    // 0x142a0762c: cmp rbx, rax
    *(bytes<0>*)<sym> = t918;

    // 0x142a07658: and edx, esi
    *(bytes<0>*)<sym> = t919;

    // 0x142a0765a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t920;
    *(uint8_t*)0x7fff001fedde = t921;
    *(uint8_t*)0x7fff001feddd = t922;
    *(uint8_t*)0x7fff001feddc = t923;
    *(uint8_t*)0x7fff001feddb = t924;
    *(uint8_t*)0x7fff001fedda = t925;
    *(uint8_t*)0x7fff001fedd9 = t926;
    *(uint64_t*)0x7fff001fedd8 = v8712;

    // 0x142a07669: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xbf;
    *(uint8_t*)0x7fff001fed7e = 0xf8;
    *(uint8_t*)0x7fff001fed7d = 0xbc;
    *(uint8_t*)0x7fff001fed7c = 0xcc;
    *(uint8_t*)0x7fff001fed7b = 0x9d;
    *(uint8_t*)0x7fff001fed7a = 0x73;
    *(uint8_t*)0x7fff001fed79 = 0x1e;
    *(uint64_t*)0x7fff001fed78 = v8741;

    // 0x142a07776: mov r8d, edi
    *(bytes<0>*)<sym> = t927;

    // 0x142a0777c: and r8d, r11d
    *(bytes<0>*)<sym> = t928;

    // 0x142a0777f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t929;
    *(uint8_t*)0x7fff001fee0e = t930;
    *(uint8_t*)0x7fff001fee0d = t931;
    *(uint8_t*)0x7fff001fee0c = t932;
    *(uint8_t*)0x7fff001fee0b = t933;
    *(uint8_t*)0x7fff001fee0a = t934;
    *(uint8_t*)0x7fff001fee09 = t935;
    *(uint64_t*)0x7fff001fee08 = v9062;

    // 0x142a077c0: and r8d, r11d
    *(bytes<0>*)<sym> = t936;

    // 0x142a077c3: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t937;
    *(uint8_t*)0x7fff001fee16 = t938;
    *(uint8_t*)0x7fff001fee15 = t939;
    *(uint8_t*)0x7fff001fee14 = t940;
    *(uint8_t*)0x7fff001fee13 = t941;
    *(uint8_t*)0x7fff001fee12 = t942;
    *(uint8_t*)0x7fff001fee11 = t943;
    *(uint64_t*)0x7fff001fee10 = v9149;

    // 0x142a077d1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t944;
    *(uint8_t*)0x7fff001feda6 = t945;
    *(uint8_t*)0x7fff001feda5 = t946;
    *(uint8_t*)0x7fff001feda4 = t947;
    *(uint8_t*)0x7fff001feda3 = t948;
    *(uint8_t*)0x7fff001feda2 = t949;
    *(uint8_t*)0x7fff001feda1 = t950;
    *(uint64_t*)0x7fff001feda0 = v9178;

    // 0x142a077f2: mov ecx, edi
    *(bytes<0>*)<sym> = t927;

    // 0x142a077ff: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t951;
    *(uint8_t*)0x7fff001fedf6 = t952;
    *(uint8_t*)0x7fff001fedf5 = t953;
    *(uint8_t*)0x7fff001fedf4 = t954;
    *(uint8_t*)0x7fff001fedf3 = t955;
    *(uint8_t*)0x7fff001fedf2 = t956;
    *(uint8_t*)0x7fff001fedf1 = t957;
    *(uint64_t*)0x7fff001fedf0 = v9240;

    // 0x142a07813: movzx ecx, cl
    *(bytes<0>*)<sym> = t958;
    *(bytes<0>*)<sym> = t959;

    // 0x142a07816: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t960;
    *(uint8_t*)0x7fff001fedae = t961;
    *(uint8_t*)0x7fff001fedad = t962;
    *(uint8_t*)0x7fff001fedac = t963;
    *(uint8_t*)0x7fff001fedab = t964;
    *(uint8_t*)0x7fff001fedaa = t965;
    *(uint8_t*)0x7fff001feda9 = t966;
    *(uint64_t*)0x7fff001feda8 = v9273;

    // 0x142a078d8: mov r11d, r14d
    *(bytes<0>*)<sym> = t967;

    // 0x142a078e3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9505;

    // 0x142a0792d: cmp r15, rcx
    *(bytes<0>*)<sym> = t968;

    // 0x142a0793a: movzx ecx, dl
    *(bytes<0>*)<sym> = t969;
    *(bytes<0>*)<sym> = t970;

    // 0x142a0793d: and r10d, ecx
    *(bytes<0>*)<sym> = t971;

    // 0x142a079a7: mov ecx, r9d
    *(bytes<0>*)<sym> = t972;

    // 0x142a079c1: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t973;
    *(uint8_t*)0x7fff001fee1e = t974;
    *(uint8_t*)0x7fff001fee1d = t975;
    *(uint8_t*)0x7fff001fee1c = t976;
    *(uint8_t*)0x7fff001fee1b = t977;
    *(uint8_t*)0x7fff001fee1a = t978;
    *(uint8_t*)0x7fff001fee19 = t979;
    *(uint64_t*)0x7fff001fee18 = v9805;

    // 0x142a079e9: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t980;
    *(uint8_t*)0x7fff001fedf6 = t981;
    *(uint8_t*)0x7fff001fedf5 = t982;
    *(uint8_t*)0x7fff001fedf4 = t983;
    *(uint8_t*)0x7fff001fedf3 = t984;
    *(uint8_t*)0x7fff001fedf2 = t985;
    *(uint8_t*)0x7fff001fedf1 = t986;
    *(uint64_t*)0x7fff001fedf0 = v9855;

    // 0x142a07a1e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t987;
    *(uint8_t*)0x7fff001fedee = t988;
    *(uint8_t*)0x7fff001feded = t989;
    *(uint8_t*)0x7fff001fedec = t990;
    *(uint8_t*)0x7fff001fedeb = t991;
    *(uint8_t*)0x7fff001fedea = t992;
    *(uint8_t*)0x7fff001fede9 = t993;
    *(uint64_t*)0x7fff001fede8 = v9942;

    // 0x142a07a30: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t973;
    *(uint8_t*)0x7fff001fee46 = t974;
    *(uint8_t*)0x7fff001fee45 = t975;
    *(uint8_t*)0x7fff001fee44 = t976;
    *(uint8_t*)0x7fff001fee43 = t977;
    *(uint8_t*)0x7fff001fee42 = t978;
    *(uint8_t*)0x7fff001fee41 = t979;
    *(uint64_t*)0x7fff001fee40 = v9805;

    // 0x142a07a33: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t994;
    *(uint8_t*)0x7fff001fee4e = t995;
    *(uint8_t*)0x7fff001fee4d = t996;
    *(uint8_t*)0x7fff001fee4c = t997;
    *(uint8_t*)0x7fff001fee4b = t998;
    *(uint8_t*)0x7fff001fee4a = t999;
    *(uint8_t*)0x7fff001fee49 = t1000;
    *(uint64_t*)0x7fff001fee48 = v9964;

    // 0x142a07a8e: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t1001;
    *(uint8_t*)0x7fff001fee76 = t1002;
    *(uint8_t*)0x7fff001fee75 = t1003;
    *(uint8_t*)0x7fff001fee74 = t1004;
    *(uint8_t*)0x7fff001fee73 = t1005;
    *(uint8_t*)0x7fff001fee72 = t1006;
    *(uint8_t*)0x7fff001fee71 = t1007;
    *(uint64_t*)0x7fff001fee70 = v10084;

    // 0x142a07ab9: cmp r11, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a07ac6: cmp r11, r15
    *(bytes<0>*)<sym> = v10127;

    // 0x142a07ae7: mov qword ptr [rdi + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t1008;
    *(uint8_t*)0x7fff001fef2e = t1009;
    *(uint8_t*)0x7fff001fef2d = t1010;
    *(uint8_t*)0x7fff001fef2c = t1011;
    *(uint8_t*)0x7fff001fef2b = t1012;
    *(uint8_t*)0x7fff001fef2a = t1013;
    *(uint8_t*)0x7fff001fef29 = t1014;
    *(uint64_t*)0x7fff001fef28 = v10218;

    // 0x142a07b79: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1015;
    *(uint8_t*)0x7fff001fef36 = t1016;
    *(uint8_t*)0x7fff001fef35 = t1017;
    *(uint8_t*)0x7fff001fef34 = t1018;
    *(uint8_t*)0x7fff001fef33 = t1019;
    *(uint8_t*)0x7fff001fef32 = t1020;
    *(uint8_t*)0x7fff001fef31 = t1021;
    *(uint64_t*)0x7fff001fef30 = v10414;

    // 0x142a07b9e: movzx esi, sil
    *(bytes<0>*)<sym> = t1022;
    *(bytes<0>*)<sym> = t1023;

    // 0x142a07bb3: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t1024;
    *(uint8_t*)0x7fff001fef96 = t1025;
    *(uint8_t*)0x7fff001fef95 = t1026;
    *(uint8_t*)0x7fff001fef94 = t1027;
    *(uint8_t*)0x7fff001fef93 = t1028;
    *(uint8_t*)0x7fff001fef92 = t1029;
    *(uint8_t*)0x7fff001fef91 = t1030;
    *(uint64_t*)0x7fff001fef90 = v10472;

    // 0x142a07c3e: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1031;
    *(uint8_t*)0x7fff001fefb6 = t1032;
    *(uint8_t*)0x7fff001fefb5 = t1033;
    *(uint8_t*)0x7fff001fefb4 = t1034;
    *(uint8_t*)0x7fff001fefb3 = t1035;
    *(uint8_t*)0x7fff001fefb2 = t1036;
    *(uint8_t*)0x7fff001fefb1 = t1037;
    *(uint64_t*)0x7fff001fefb0 = v10645;

    // 0x142a07cc6: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1038;
    *(uint8_t*)0x7fff001fefde = t1039;
    *(uint8_t*)0x7fff001fefdd = t1040;
    *(uint8_t*)0x7fff001fefdc = t1041;
    *(uint8_t*)0x7fff001fefdb = t1042;
    *(uint8_t*)0x7fff001fefda = t1043;
    *(uint8_t*)0x7fff001fefd9 = t1044;
    *(uint64_t*)0x7fff001fefd8 = v10802;

    // 0x142a07cd4: mov qword ptr [rdi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t1045;
    *(uint8_t*)0x7fff001feff6 = t1046;
    *(uint8_t*)0x7fff001feff5 = t1047;
    *(uint8_t*)0x7fff001feff4 = t1048;
    *(uint8_t*)0x7fff001feff3 = t1049;
    *(uint8_t*)0x7fff001feff2 = t1050;
    *(uint8_t*)0x7fff001feff1 = t1051;
    *(uint64_t*)0x7fff001feff0 = v10821;

    // 0x1403d1f90: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x1f;
    *(uint64_t*)0x7fff001fee38 = 0x1403d1f95;

    // 0x1403d1f9d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x1f;
    *(uint64_t*)0x7fff001feff8 = 0x1403d1fa1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1052;
    *(uint8_t*)0x7fff001feff6 = t1053;
    *(uint8_t*)0x7fff001feff5 = t1054;
    *(uint8_t*)0x7fff001feff4 = t1055;
    *(uint8_t*)0x7fff001feff3 = t1056;
    *(uint8_t*)0x7fff001feff2 = t1057;
    *(uint8_t*)0x7fff001feff1 = t1058;
    *(uint64_t*)0x7fff001feff0 = v11084;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1059;
    *(uint8_t*)0x7fff001fefee = t1060;
    *(uint8_t*)0x7fff001fefed = t1061;
    *(uint8_t*)0x7fff001fefec = t1062;
    *(uint8_t*)0x7fff001fefeb = t1063;
    *(uint8_t*)0x7fff001fefea = t1064;
    *(uint64_t*)0x7fff001fefe8 = v11092;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1065;
    *(uint8_t*)0x7fff001fefe6 = t1066;
    *(uint8_t*)0x7fff001fefe5 = t1067;
    *(uint8_t*)0x7fff001fefe4 = t1068;
    *(uint8_t*)0x7fff001fefe3 = t1069;
    *(uint8_t*)0x7fff001fefe2 = t1070;
    *(uint8_t*)0x7fff001fefe1 = t1071;
    *(uint64_t*)0x7fff001fefe0 = v11124;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1072;
    *(uint8_t*)0x7fff001fefde = t1073;
    *(uint8_t*)0x7fff001fefdd = t1074;
    *(uint8_t*)0x7fff001fefdc = t1075;
    *(uint8_t*)0x7fff001fefdb = t1076;
    *(uint8_t*)0x7fff001fefda = t1077;
    *(uint8_t*)0x7fff001fefd9 = t1078;
    *(uint64_t*)0x7fff001fefd8 = v11122;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t1079;
    *(uint8_t*)0x7fff001fefa6 = t1080;
    *(uint8_t*)0x7fff001fefa5 = t1081;
    *(uint8_t*)0x7fff001fefa4 = t1082;
    *(uint8_t*)0x7fff001fefa3 = t1083;
    *(uint8_t*)0x7fff001fefa2 = t1084;
    *(uint8_t*)0x7fff001fefa1 = t1085;
    *(uint64_t*)0x7fff001fefa0 = v11206;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t1086;
    *(uint8_t*)0x7fff001fef9e = t1087;
    *(uint8_t*)0x7fff001fef9d = t1088;
    *(uint8_t*)0x7fff001fef9c = t1089;
    *(uint8_t*)0x7fff001fef9b = t1090;
    *(uint8_t*)0x7fff001fef9a = t1091;
    *(uint8_t*)0x7fff001fef99 = t1092;
    *(uint64_t*)0x7fff001fef98 = v11243;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t1093;
    *(uint8_t*)0x7fff001fef96 = t1094;
    *(uint8_t*)0x7fff001fef95 = t1095;
    *(uint8_t*)0x7fff001fef94 = t1096;
    *(uint8_t*)0x7fff001fef93 = t1097;
    *(uint8_t*)0x7fff001fef92 = t1098;
    *(uint8_t*)0x7fff001fef91 = t1099;
    *(uint64_t*)0x7fff001fef90 = v11256;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1100;
```
