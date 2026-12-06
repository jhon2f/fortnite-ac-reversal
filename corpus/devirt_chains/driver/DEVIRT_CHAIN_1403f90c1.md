# Devirtualized pseudocode — chain driver_1403f90c1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f90c1` |
| seed | `0xac8686f9b0f0590f` |
| insns_emulated | `1001` |
| expected_insns | `803` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 880 |
| raw mem_writes | 1228 |
| stmts after lifting | 2107 |
| constant-only writes before fold | 1022 |
| constant-only writes after fold  | 1022 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 506 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef50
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
   t84 = concat(extract<63:8>(v3302), 0x9a)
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
   t98 = concat(extract<63:8>(v4617), ((((v4458 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0)) & 0x1))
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
  t111 = (v4740 - v4748)
  t112 = (v4758 + v4750)
  t113 = zext<?>(v4769)
  t114 = zext<?>(v4772)
  t115 = (v4760 * v4773)
  t116 = (v4748 + v4791)
  t117 = (v4815 + v4284)
  t118 = (v4836 - v4828)
  t119 = (v4873 ^ v4871)
  t120 = (v4875 * v4871)
  t121 = (v4886 >> 0x3c)
  t122 = (v4895 >> 0x20)
  t123 = (v4897 >> (zext<64>(extract<7:0>(v4888)) & 0x3f))
  t124 = (v4911 - v4863)
  t125 = (v4904 ^ v4882)
  t126 = (v4923 * v4871)
  t127 = (v4936 ^ v4934)
  t128 = (v4938 * v4934)
  t129 = (v4949 >> 0x3c)
  t130 = (v4958 >> 0x20)
  t131 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
  t132 = (v4967 ^ v4945)
  t133 = (v4974 * v4934)
  t134 = (v4930 ^ v4981)
  t135 = (v4994 ^ v4992)
  t136 = (v4996 * v4992)
  t137 = (v5007 >> 0x3c)
  t138 = (v5016 >> 0x20)
  t139 = (v5018 >> (zext<64>(extract<7:0>(v5009)) & 0x3f))
  t140 = (v5032 ^ v4985)
  t141 = (v5025 ^ v5003)
  t142 = (v5041 * v4992)
  t143 = (v5048 ^ v4981)
  t144 = (v5059 ^ v5052)
  t145 = (v5061 | v5034)
  t146 = concat(extract<63:8>(v5094), ((v5114 == 1) ? 0x1 : 0x0))
  t147 = (v5120 ^ v5118)
  t148 = (v5122 * v5118)
  t149 = (v5133 >> 0x3c)
  t150 = (v5142 >> 0x20)
  t151 = (v5144 >> (zext<64>(extract<7:0>(v5135)) & 0x3f))
  t152 = concat(extract<63:8>(v5094), (((v5114 == 1) ? 0x1 : 0x0) & 0x1))
  t153 = (v5151 ^ v5129)
  t154 = (v5178 * v5118)
  t155 = (v5185 ^ v4981)
  t156 = concat(0x0, ((v5211 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5215)
  t158 = (v3715 ^ v5225)
  t159 = (v5227 * v5225)
  t160 = (v5238 >> 0x3c)
  t161 = (v5247 >> 0x20)
  t162 = (v5249 >> (zext<64>(extract<7:0>(v5240)) & 0x3f))
  t163 = (v5256 ^ v5234)
  t164 = (v5280 * v5225)
  t165 = (v5287 ^ v4981)
  t166 = (v5311 + v5291)
  t167 = (v5291 - v4284)
  t168 = (v5338 - v4428)
  t169 = (v5346 - v4791)
  t170 = (v5362 - v5370)
  t171 = (v5380 + v5372)
  t172 = (v4284 + v4506)
  t173 = (v5390 + v4815)
  t174 = (v5406 + v5370)
  t175 = (v5422 + v5414)
  t176 = zext<?>(v5433)
  t177 = zext<?>(v5443)
  t178 = (v5382 * v5444)
  t179 = (v5424 + v5451)
  t180 = (v5489 - v5482)
  t181 = (v5499 + v5491)
  t182 = concat(extract<63:8>(v5216), 0x0)
  t183 = (v5569 * v5501)
  t184 = (v5580 - v5576)
  t185 = (v5596 + v5588)
  t186 = (v5501 - v5576)
  t187 = (v5576 + v5482)
  t188 = (v5606 - v5624)
  t189 = (v5614 + v5624)
  t190 = (v5644 + v5636)
  t191 = (v5628 * v5455)
  t192 = (v5646 + v5654)
  t193 = (v5703 * v4238)
  t194 = (v5709 + v5705)
  t195 = (v5705 - v5719)
  t196 = (v5742 + v5734)
  t197 = (v5734 - v5752)
  t198 = (v5793 + v5785)
  t199 = (v5795 * v5567)
  t200 = (v5785 - v5803)
  t201 = (v5826 + v5818)
  t202 = (v5848 + v5840)
  t203 = (v5871 | v5658)
  t204 = (v5880 * v5873)
  t205 = (v5886 + v5882)
  t206 = (v5873 * v3498)
  t207 = (v5940 + v2807)
  t208 = (v5942 + v5520)
  t209 = (v5962 + v3919)
  t210 = zext<?>(v6012)
  t211 = concat(extract<63:8>(v6013), (extract<7:0>(v5970) - extract<7:0>(v5950)))
  t212 = zext<?>(v6023)
  t213 = concat(extract<63:8>(v6026), (v4226 & ((v4143 == 1) ? 0x1 : 0x0)))
  t214 = concat(extract<63:16>(v6013), (zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0)))))
  t215 = zext<?>(v6039)
  t216 = concat(extract<63:8>(v6040), (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950)))
  t217 = concat(0x72af88, (0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))))
  t218 = concat(0x0, zext<16>((0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950)))))
  t219 = zext<?>(v6066)
  t220 = zext<?>(v6069)
  t221 = concat(extract<63:8>(v6070), (((v4657 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0)))
  t222 = concat(0x0, (0x1 & ((v4458 == 1) ? 0x1 : 0x0)))
  t223 = concat(0x0, ((0x1 & ((v4458 == 1) ? 0x1 : 0x0)) & (((v4657 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0))))
  t224 = (v6099 + v4720)
  t225 = concat(extract<63:8>(v6067), ((0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))) + (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))))
  t226 = zext<?>(v6123)
  t227 = concat(extract<63:8>(v6124), (extract<7:0>(v6107) - ((0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))) + (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950)))))
  t228 = concat(extract<63:16>(v6124), (zext<16>((extract<7:0>(v6107) - ((0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))) + (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))))) * zext<16>(((0x1 & ((v4458 == 1) ? 0x1 : 0x0)) & (((v4657 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0))))))
  t229 = zext<?>(v6138)
  t230 = concat(extract<63:8>(v6067), -(((0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))) + (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950)))))
  t231 = concat(extract<63:8>(v6067), (-(((0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))) + (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950)))) - extract<7:0>((zext<16>((extract<7:0>(v6107) - ((0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))) + (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))))) * zext<16>(((0x1 & ((v4458 == 1) ? 0x1 : 0x0)) & (((v4657 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0))))))))
  t232 = zext<?>(v6157)
  t233 = concat(extract<63:8>(v6158), (((v5211 == 1) ? 0x1 : 0x0) & v5440))
  t234 = zext<?>(v6184)
  t235 = concat(extract<63:16>(v6185), 0x0)
  t236 = concat(extract<63:8>(v6139), extract<7:0>((v6115 + v6134)))
  t237 = concat(extract<63:8>(v6067), ((-(((0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))) + (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950)))) - extract<7:0>((zext<16>((extract<7:0>(v6107) - ((0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))) + (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))))) * zext<16>(((0x1 & ((v4458 == 1) ? 0x1 : 0x0)) & (((v4657 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0))))))) + 0xaf))
  t238 = zext<?>(v6217)
  t239 = concat(extract<63:16>(v6218), (zext<16>(((-(((0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))) + (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950)))) - extract<7:0>((zext<16>((extract<7:0>(v6107) - ((0xe2 - (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))) + (extract<7:0>((zext<16>((extract<7:0>(v5970) - extract<7:0>(v5950))) * zext<?>((v4226 & ((v4143 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v5950))))) * zext<16>(((0x1 & ((v4458 == 1) ? 0x1 : 0x0)) & (((v4657 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0))))))) + 0xaf)) * zext<16>((((v5211 == 1) ? 0x1 : 0x0) & v5440))))
  t240 = concat(extract<63:8>(v6067), ((v3962 == 1) ? 0x1 : 0x0))
  t241 = concat(extract<63:8>(v6067), (((v3962 == 1) ? 0x1 : 0x0) & ((v4143 == 1) ? 0x1 : 0x0)))
  t242 = zext<?>(v6242)
  t243 = zext<?>(v6247)
  t244 = (v5950 >> 0x8)
  t245 = (v5970 >> 0x8)
  t246 = (v6262 - v6255)
  t247 = (v6248 * v6269)
  t248 = (v6277 + v6255)
  t249 = (v6289 - v6281)
  t250 = (v6306 + v6281)
  t251 = (v6107 >> 0x8)
  t252 = (v6318 - v6310)
  t253 = (v6325 * v4773)
  t254 = (v6310 + v6333)
  t255 = -(v6310)
  t256 = (v6339 - v6333)
  t257 = (v6355 + v6347)
  t258 = (v6390 + v6382)
  t259 = (v6392 * v6400)
  t260 = (v6402 + v6374)
  t261 = (v6420 >> 0x30)
  t262 = (v6406 >> 0x20)
  t263 = (v6554 * v6400)
  t264 = (v6562 + v6544)
  t265 = concat(0x0, (0xb8 * zext<?>(v6171)))
  t266 = concat(extract<63:8>(v6584), (extract<7:0>((0xb8 * zext<?>(v6171))) + 0x1e))
  t267 = (v6600 >> 0x30)
  t268 = (v6566 >> 0x20)
  t269 = (v6649 * v4238)
  t270 = (v5840 - v5860)
  t271 = (v6663 + v6655)
  t272 = (v6665 * v6400)
  t273 = (v6651 + v6452)
  t274 = (v6677 + v5719)
  t275 = (v6685 + v5752)
  t276 = (v6693 + v5803)
  t277 = (v6709 + v5860)
  t278 = (v6717 + v6673)
  t279 = (v6733 + v6725)
  t280 = (v6735 + v5457)
  t281 = (v6905 * v6903)
  t282 = (v6911 >> 0x20)
  t283 = (v6920 >> 0x3c)
  t284 = (v6913 >> (zext<64>(extract<7:0>(v6922)) & 0x3f))
  t285 = (v6929 ^ v6907)
  t286 = (v6936 * v6903)
  t287 = (v6943 ^ v6901)
  t288 = zext<?>(v6954)
  t289 = zext<?>(v6963)
  t290 = (v6971 * v6947)
  t291 = -(v6973)
  t292 = (v7029 * v6947)
  t293 = -(v7031)
  t294 = (v7052 * v6947)
  t295 = -(v7054)
  t296 = (v7079 * v6947)
  t297 = -(v7081)
  t298 = (v7102 * v6947)
  t299 = -(v7104)
  t300 = (v7120 * v6947)
  t301 = -(v7122)
  t302 = (v7138 * v6947)
  t303 = (v7144 ^ v6901)
  t304 = (v7146 ^ v7140)
  t305 = (v7176 * v6947)
  t306 = (v7182 - v7178)
  t307 = (v7266 * v7264)
  t308 = (v7272 >> 0x20)
  t309 = (v7281 >> 0x3c)
  t310 = (v7274 >> (zext<64>(extract<7:0>(v7283)) & 0x3f))
  t311 = (v7290 ^ v7268)
  t312 = (v7299 * v7264)
  t313 = (v7306 ^ v7260)
  t314 = (v7331 * v7310)
  t315 = -(v7333)
  t316 = (v7349 * v7310)
  t317 = (v7355 ^ v7260)
  t318 = (v7357 ^ v7351)
  t319 = (v7371 * v7310)
  t320 = (v7377 - v7373)
  t321 = (v7443 * v7441)
  t322 = (v7449 >> 0x20)
  t323 = (v7458 >> 0x3c)
  t324 = (v7451 >> (zext<64>(extract<7:0>(v7460)) & 0x3f))
  t325 = (v7467 ^ v7445)
  t326 = (v7474 * v7441)
  t327 = (v7481 ^ v7439)
  t328 = (v7492 * v7485)
  t329 = (v7498 ^ v7494)
  t330 = (v7507 * v7485)
  t331 = (v7513 ^ v7509)
  t332 = (v7522 * v7485)
  t333 = (v7528 ^ v7524)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2050)
  t342 = extract<55:48>(v2050)
  t343 = extract<47:40>(v2050)
  t344 = extract<39:32>(v2050)
  t345 = extract<31:24>(v2050)
  t346 = extract<23:16>(v2050)
  t347 = extract<15:8>(v2050)
  t348 = extract<63:56>(v2054)
  t349 = extract<55:48>(v2054)
  t350 = extract<47:40>(v2054)
  t351 = extract<39:32>(v2054)
  t352 = extract<31:24>(v2054)
  t353 = extract<23:16>(v2054)
  t354 = extract<15:8>(v2054)
  t355 = extract<63:56>(v2058)
  t356 = extract<55:48>(v2058)
  t357 = extract<47:40>(v2058)
  t358 = extract<39:32>(v2058)
  t359 = extract<31:24>(v2058)
  t360 = extract<23:16>(v2058)
  t361 = extract<15:8>(v2058)
  t362 = extract<63:56>(v2056)
  t363 = extract<55:48>(v2056)
  t364 = extract<47:40>(v2056)
  t365 = extract<39:32>(v2056)
  t366 = extract<31:24>(v2056)
  t367 = extract<23:16>(v2056)
  t368 = extract<15:8>(v2056)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2053)
  t377 = extract<55:48>(v2053)
  t378 = extract<47:40>(v2053)
  t379 = extract<39:32>(v2053)
  t380 = extract<31:24>(v2053)
  t381 = extract<23:16>(v2053)
  t382 = extract<15:8>(v2053)
  t383 = extract<63:56>(v2055)
  t384 = extract<55:48>(v2055)
  t385 = extract<47:40>(v2055)
  t386 = extract<39:32>(v2055)
  t387 = extract<31:24>(v2055)
  t388 = extract<23:16>(v2055)
  t389 = extract<15:8>(v2055)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2403)
  t398 = extract<55:48>(v2403)
  t399 = extract<47:40>(v2403)
  t400 = extract<39:32>(v2403)
  t401 = extract<31:24>(v2403)
  t402 = extract<23:16>(v2403)
  t403 = extract<15:8>(v2403)
  t404 = extract<63:56>(v2059)
  t405 = extract<55:48>(v2059)
  t406 = extract<47:40>(v2059)
  t407 = extract<39:32>(v2059)
  t408 = extract<31:24>(v2059)
  t409 = extract<23:16>(v2059)
  t410 = extract<15:8>(v2059)
  t411 = extract<63:56>(v2049)
  t412 = extract<55:48>(v2049)
  t413 = extract<47:40>(v2049)
  t414 = extract<39:32>(v2049)
  t415 = extract<31:24>(v2049)
  t416 = extract<23:16>(v2049)
  t417 = extract<15:8>(v2049)
  t418 = extract<63:56>(v2807)
  t419 = extract<55:48>(v2807)
  t420 = extract<47:40>(v2807)
  t421 = extract<39:32>(v2807)
  t422 = extract<31:24>(v2807)
  t423 = extract<23:16>(v2807)
  t424 = extract<15:8>(v2807)
  t425 = extract<63:56>(v3260)
  t426 = extract<55:48>(v3260)
  t427 = extract<47:40>(v3260)
  t428 = extract<39:32>(v3260)
  t429 = extract<31:24>(v3260)
  t430 = extract<23:16>(v3260)
  t431 = extract<15:8>(v3260)
  t432 = extract<63:56>(v3283)
  t433 = extract<55:48>(v3283)
  t434 = extract<47:40>(v3283)
  t435 = extract<39:32>(v3283)
  t436 = extract<31:24>(v3283)
  t437 = extract<23:16>(v3283)
  t438 = extract<15:8>(v3283)
  t439 = extract<63:56>(v3443)
  t440 = extract<55:48>(v3443)
  t441 = extract<47:40>(v3443)
  t442 = extract<39:32>(v3443)
  t443 = extract<31:24>(v3443)
  t444 = extract<23:16>(v3443)
  t445 = extract<15:8>(v3443)
  t446 = extract<63:56>(v3498)
  t447 = extract<55:48>(v3498)
  t448 = extract<47:40>(v3498)
  t449 = extract<39:32>(v3498)
  t450 = extract<31:24>(v3498)
  t451 = extract<23:16>(v3498)
  t452 = extract<15:8>(v3498)
  t453 = extract<63:56>(v3517)
  t454 = extract<55:48>(v3517)
  t455 = extract<47:40>(v3517)
  t456 = extract<39:32>(v3517)
  t457 = extract<31:24>(v3517)
  t458 = extract<23:16>(v3517)
  t459 = extract<15:8>(v3517)
  t460 = extract<63:56>(v3919)
  t461 = extract<55:48>(v3919)
  t462 = extract<47:40>(v3919)
  t463 = extract<39:32>(v3919)
  t464 = extract<31:24>(v3919)
  t465 = extract<23:16>(v3919)
  t466 = extract<15:8>(v3919)
  t467 = (v3947 - v3954)
  t468 = ((v3962 == 1) ? 0x1 : 0x0)
  t469 = (v4021 - v4028)
  t470 = extract<31:0>(v4047)
  t471 = (v4111 - v4128)
  t472 = extract<31:0>(v4145)
  t473 = ((v4143 == 1) ? 0x1 : 0x0)
  t474 = (((v4043 == 1) ? 0x1 : 0x0) & ((v3962 == 1) ? 0x1 : 0x0))
  t475 = zext<?>(v4226)
  t476 = extract<31:24>(v4227)
  t477 = extract<23:16>(v4227)
  t478 = extract<15:8>(v4227)
  t479 = (v4227 & v4147)
  t480 = extract<63:56>(v4238)
  t481 = extract<55:48>(v4238)
  t482 = extract<47:40>(v4238)
  t483 = extract<39:32>(v4238)
  t484 = extract<31:24>(v4237)
  t485 = extract<23:16>(v4237)
  t486 = extract<15:8>(v4237)
  t487 = extract<63:56>(v4428)
  t488 = extract<55:48>(v4428)
  t489 = extract<47:40>(v4428)
  t490 = extract<39:32>(v4428)
  t491 = extract<31:24>(v4428)
  t492 = extract<23:16>(v4428)
  t493 = extract<15:8>(v4428)
  t494 = (v4443 - v4450)
  t495 = ((v4458 == 1) ? 0x1 : 0x0)
  t496 = extract<63:56>(v4508)
  t497 = extract<55:48>(v4508)
  t498 = extract<47:40>(v4508)
  t499 = extract<39:32>(v4508)
  t500 = extract<31:24>(v4508)
  t501 = extract<23:16>(v4508)
  t502 = extract<15:8>(v4508)
  t503 = (v4542 - v4549)
  t504 = ((v4557 == 1) ? 0x1 : 0x0)
  t505 = extract<31:0>(v4460)
  t506 = (v4635 - v4642)
  t507 = extract<31:0>(v4659)
  t508 = ((v4657 == 1) ? 0x1 : 0x0)
  t509 = extract<63:56>(v4720)
  t510 = extract<55:48>(v4720)
  t511 = extract<47:40>(v4720)
  t512 = extract<39:32>(v4720)
  t513 = extract<31:24>(v4720)
  t514 = extract<23:16>(v4720)
  t515 = extract<15:8>(v4720)
  t516 = ((((v4458 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0)) & 0x1)
  t517 = zext<?>(v4768)
  t518 = (v4769 & v4661)
  t519 = extract<63:56>(v4773)
  t520 = extract<55:48>(v4773)
  t521 = extract<47:40>(v4773)
  t522 = extract<39:32>(v4773)
  t523 = extract<31:24>(v4772)
  t524 = extract<23:16>(v4772)
  t525 = extract<15:8>(v4772)
  t526 = extract<63:56>(v4791)
  t527 = extract<55:48>(v4791)
  t528 = extract<47:40>(v4791)
  t529 = extract<39:32>(v4791)
  t530 = extract<31:24>(v4791)
  t531 = extract<23:16>(v4791)
  t532 = extract<15:8>(v4791)
  t533 = extract<63:56>(v4815)
  t534 = extract<55:48>(v4815)
  t535 = extract<47:40>(v4815)
  t536 = extract<39:32>(v4815)
  t537 = extract<31:24>(v4815)
  t538 = extract<23:16>(v4815)
  t539 = extract<15:8>(v4815)
  t540 = extract<63:56>(v5094)
  t541 = extract<55:48>(v5094)
  t542 = extract<47:40>(v5094)
  t543 = extract<39:32>(v5094)
  t544 = extract<31:24>(v5094)
  t545 = extract<23:16>(v5094)
  t546 = extract<15:8>(v5094)
  t547 = (v5189 - v5196)
  t548 = extract<31:0>(v5213)
  t549 = extract<63:56>(v5319)
  t550 = extract<55:48>(v5319)
  t551 = extract<47:40>(v5319)
  t552 = extract<39:32>(v5319)
  t553 = extract<31:24>(v5319)
  t554 = extract<23:16>(v5319)
  t555 = extract<15:8>(v5319)
  t556 = (((v5114 == 1) ? 0x1 : 0x0) & 0x1)
  t557 = zext<?>(v5432)
  t558 = extract<31:24>(v5433)
  t559 = extract<23:16>(v5433)
  t560 = extract<15:8>(v5433)
  t561 = (v5433 & v5215)
  t562 = extract<63:56>(v5457)
  t563 = extract<55:48>(v5457)
  t564 = extract<47:40>(v5457)
  t565 = extract<39:32>(v5457)
  t566 = extract<31:24>(v5457)
  t567 = extract<23:16>(v5457)
  t568 = extract<15:8>(v5457)
  t569 = extract<63:56>(v5455)
  t570 = extract<55:48>(v5455)
  t571 = extract<47:40>(v5455)
  t572 = extract<39:32>(v5455)
  t573 = extract<31:24>(v5443)
  t574 = extract<23:16>(v5443)
  t575 = extract<15:8>(v5443)
  t576 = extract<63:56>(v5465)
  t577 = extract<55:48>(v5465)
  t578 = extract<47:40>(v5465)
  t579 = extract<39:32>(v5465)
  t580 = extract<31:24>(v5465)
  t581 = extract<23:16>(v5465)
  t582 = extract<15:8>(v5465)
  t583 = extract<63:56>(v5671)
  t584 = extract<55:48>(v5671)
  t585 = extract<47:40>(v5671)
  t586 = extract<39:32>(v5671)
  t587 = extract<31:24>(v5671)
  t588 = extract<23:16>(v5671)
  t589 = extract<15:8>(v5671)
  t590 = extract<63:56>(v5719)
  t591 = extract<55:48>(v5719)
  t592 = extract<47:40>(v5719)
  t593 = extract<39:32>(v5719)
  t594 = extract<31:24>(v5719)
  t595 = extract<23:16>(v5719)
  t596 = extract<15:8>(v5719)
  t597 = extract<63:56>(v5752)
  t598 = extract<55:48>(v5752)
  t599 = extract<47:40>(v5752)
  t600 = extract<39:32>(v5752)
  t601 = extract<31:24>(v5752)
  t602 = extract<23:16>(v5752)
  t603 = extract<15:8>(v5752)
  t604 = extract<63:56>(v5803)
  t605 = extract<55:48>(v5803)
  t606 = extract<47:40>(v5803)
  t607 = extract<39:32>(v5803)
  t608 = extract<31:24>(v5803)
  t609 = extract<23:16>(v5803)
  t610 = extract<15:8>(v5803)
  t611 = extract<63:56>(v5921)
  t612 = extract<55:48>(v5921)
  t613 = extract<47:40>(v5921)
  t614 = extract<39:32>(v5921)
  t615 = extract<31:24>(v5921)
  t616 = extract<23:16>(v5921)
  t617 = extract<15:8>(v5921)
  t618 = extract<31:0>(v5970)
  t619 = extract<31:0>(v6035)
  t620 = extract<31:0>(v6062)
  t621 = extract<31:0>(v6107)
  t622 = extract<31:0>((v6115 + v6134))
  t623 = extract<31:0>(v6160)
  t624 = extract<31:0>((v6149 + v6176))
  t625 = extract<31:0>(v6209)
  t626 = (((v3962 == 1) ? 0x1 : 0x0) & ((v4143 == 1) ? 0x1 : 0x0))
  t627 = zext<?>(v6241)
  t628 = (extract<31:0>(v6245) & v6242)
  t629 = extract<7:0>(v6422)
  t630 = extract<31:24>(v6406)
  t631 = extract<23:16>(v6406)
  t632 = extract<15:8>(v6406)
  t633 = extract<7:0>(v6406)
  t634 = extract<31:0>(v6406)
  t635 = extract<15:8>(v6440)
  t636 = extract<7:0>(v6440)
  t637 = extract<15:0>(v6440)
  t638 = extract<7:0>(v6602)
  t639 = extract<31:24>(v6566)
  t640 = extract<23:16>(v6566)
  t641 = extract<15:8>(v6566)
  t642 = extract<7:0>(v6566)
  t643 = extract<31:0>(v6566)
  t644 = extract<15:8>(v6620)
  t645 = extract<7:0>(v6620)
  t646 = extract<15:0>(v6620)
  t647 = extract<55:48>(v6636)
  t648 = extract<47:40>(v6636)
  t649 = extract<39:32>(v6636)
  t650 = extract<31:24>(v6636)
  t651 = extract<23:16>(v6636)
  t652 = extract<15:8>(v6636)
  t653 = extract<63:56>(v6799)
  t654 = extract<55:48>(v6799)
  t655 = extract<47:40>(v6799)
  t656 = extract<39:32>(v6799)
  t657 = extract<31:24>(v6799)
  t658 = extract<23:16>(v6799)
  t659 = extract<15:8>(v6799)
  t660 = extract<63:56>(v6831)
  t661 = extract<55:48>(v6831)
  t662 = extract<47:40>(v6831)
  t663 = extract<39:32>(v6831)
  t664 = extract<31:24>(v6831)
  t665 = extract<23:16>(v6831)
  t666 = extract<63:56>(v6829)
  t667 = extract<55:48>(v6829)
  t668 = extract<47:40>(v6829)
  t669 = extract<39:32>(v6829)
  t670 = extract<31:24>(v6829)
  t671 = extract<23:16>(v6829)
  t672 = extract<15:8>(v6829)
  t673 = (extract<31:0>(v6947) * 0x11f2457e)
  t674 = (v6954 ^ 0x5af47b21)
  t675 = extract<31:24>(v6963)
  t676 = extract<23:16>(v6963)
  t677 = extract<15:8>(v6963)
  t678 = extract<7:0>(v6963)
  t679 = (v6954 - 0x5af47b21)
  t680 = extract<63:56>(v6791)
  t681 = extract<55:48>(v6791)
  t682 = extract<47:40>(v6791)
  t683 = extract<39:32>(v6791)
  t684 = extract<31:24>(v6791)
  t685 = extract<23:16>(v6791)
  t686 = extract<15:8>(v6791)
  t687 = extract<63:56>(v6901)
  t688 = extract<55:48>(v6901)
  t689 = extract<47:40>(v6901)
  t690 = extract<39:32>(v6901)
  t691 = extract<31:24>(v6901)
  t692 = extract<23:16>(v6901)
  t693 = extract<15:8>(v6901)
  t694 = extract<63:56>(v6964)
  t695 = extract<55:48>(v6964)
  t696 = extract<47:40>(v6964)
  t697 = extract<39:32>(v6964)
  t698 = extract<63:56>(v6947)
  t699 = extract<55:48>(v6947)
  t700 = extract<47:40>(v6947)
  t701 = extract<39:32>(v6947)
  t702 = extract<31:24>(v6947)
  t703 = extract<23:16>(v6947)
  t704 = extract<15:8>(v6947)
  t705 = extract<63:56>(v7260)
  t706 = extract<55:48>(v7260)
  t707 = extract<47:40>(v7260)
  t708 = extract<39:32>(v7260)
  t709 = extract<31:24>(v7260)
  t710 = extract<23:16>(v7260)
  t711 = extract<15:8>(v7260)
  t712 = extract<63:56>(v7310)
  t713 = extract<55:48>(v7310)
  t714 = extract<47:40>(v7310)
  t715 = extract<39:32>(v7310)
  t716 = extract<31:24>(v7310)
  t717 = extract<23:16>(v7310)
  t718 = extract<15:8>(v7310)
  t719 = (v7515 & v7500)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420f33f3: mov rax, qword ptr [r12]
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

    // 0x140700e5e: imul rsi, rbx
    rsi = v3258;

    // 0x140700e8a: add r9, qword ptr [r8 + 0x150]
    r9 = v2403;

    // 0x140700e98: imul r13, rbx
    r13 = v3310;

    // 0x140700eb2: imul rcx, rbx
    rcx = v3424;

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

    // 0x140700f6b: imul r9, rsi
    r9 = v3674;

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

    // 0x140700fdf: imul r13, rsi
    r13 = v3633;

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

    // 0x140701199: imul rcx, rax
    rcx = v4420;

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
    rax = t111;

    // 0x1407012b4: add rdi, rax
    rdi = t112;

    // 0x1407012b7: movzx eax, sil
    rax = t113;

    // 0x1407012bb: and eax, edx
    rax = t114;

    // 0x1407012c1: imul rdi, rax
    rdi = t115;

    // 0x1407012d2: lea rsi, [rcx + rdi]
    rsi = t116;

    // 0x1407012da: add rsi, r13
    rsi = t117;

    // 0x1407012e7: sub r11, rsi
    r11 = t118;

    // 0x1407012f5: add rsi, r11
    rsi = v4828;

    // 0x140701302: mov r14, rbx
    r14 = v3715;

    // 0x140701305: xor r14, rax
    r14 = t119;

    // 0x140701308: imul r14, rax
    r14 = t120;

    // 0x14070130c: mov rcx, r14
    rcx = v4882;

    // 0x14070130f: shr rcx, 0x3c
    rcx = t121;

    // 0x140701313: mov r10, r14
    r10 = v4882;

    // 0x140701316: shr r10, 0x20
    r10 = t122;

    // 0x14070131a: shr r10, cl
    r10 = t123;

    // 0x140701327: sub rcx, rsi
    rcx = t124;

    // 0x14070132a: mov rdi, rcx
    rdi = v4913;

    // 0x14070132d: xor r10, r14
    r10 = t125;

    // 0x140701330: imul r10, rax
    r10 = t126;

    // 0x14070133e: mov r14, rbx
    r14 = v3715;

    // 0x140701341: xor r14, rax
    r14 = t127;

    // 0x140701344: imul r14, rax
    r14 = t128;

    // 0x140701348: mov rcx, r14
    rcx = v4945;

    // 0x14070134b: shr rcx, 0x3c
    rcx = t129;

    // 0x14070134f: mov rsi, r14
    rsi = v4945;

    // 0x140701352: shr rsi, 0x20
    rsi = t130;

    // 0x140701356: shr rsi, cl
    rsi = t131;

    // 0x140701359: xor rsi, r14
    rsi = t132;

    // 0x14070135c: imul rsi, rax
    rsi = t133;

    // 0x140701360: xor r10, rsi
    r10 = t134;

    // 0x14070136d: mov r14, rbx
    r14 = v3715;

    // 0x140701370: xor r14, rax
    r14 = t135;

    // 0x140701373: imul r14, rax
    r14 = t136;

    // 0x140701377: mov rcx, r14
    rcx = v5003;

    // 0x14070137a: shr rcx, 0x3c
    rcx = t137;

    // 0x14070137e: mov r15, r14
    r15 = v5003;

    // 0x140701381: shr r15, 0x20
    r15 = t138;

    // 0x140701385: shr r15, cl
    r15 = t139;

    // 0x140701392: xor rcx, r10
    rcx = t140;

    // 0x140701395: xor r15, r14
    r15 = t141;

    // 0x140701398: imul r15, rax
    r15 = t142;

    // 0x14070139c: xor r15, rsi
    r15 = t143;

    // 0x1407013a9: xor rax, r15
    rax = t144;

    // 0x1407013ac: mov r15, qword ptr [rbp - 0x18]
    r15 = v2820;

    // 0x1407013b3: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3596;

    // 0x1407013c8: imul rdi, rdx
    rdi = v4921;

    // 0x1407013d3: or rax, rcx
    rax = t145;

    // 0x1407013d6: sete dil
    rdi = t146;

    // 0x1407013e4: mov r10, rbx
    r10 = v3715;

    // 0x1407013e7: xor r10, rax
    r10 = t147;

    // 0x1407013ea: imul r10, rax
    r10 = t148;

    // 0x1407013ee: mov rcx, r10
    rcx = v5129;

    // 0x1407013f1: shr rcx, 0x3c
    rcx = t149;

    // 0x1407013f5: mov r14, r10
    r14 = v5129;

    // 0x1407013f8: shr r14, 0x20
    r14 = t150;

    // 0x1407013fc: shr r14, cl
    r14 = t151;

    // 0x1407013ff: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3283;

    // 0x140701403: mov r8, qword ptr [rbp - 0x40]
    r8 = v3517;

    // 0x14070140e: and dil, r9b
    rdi = t152;

    // 0x140701411: xor r14, r10
    r14 = t153;

    // 0x140701414: imul r14, rax
    r14 = t154;

    // 0x140701418: xor r14, rsi
    r14 = t155;

    // 0x14070142a: sete cl
    rcx = t156;

    // 0x14070142d: mov r10d, ecx
    r10 = t157;

    // 0x14070143d: xor rbx, r8
    rbx = t158;

    // 0x140701440: imul rbx, r8
    rbx = t159;

    // 0x140701444: mov rcx, rbx
    rcx = v5234;

    // 0x140701447: shr rcx, 0x3c
    rcx = t160;

    // 0x14070144b: mov rax, rbx
    rax = v5234;

    // 0x14070144e: shr rax, 0x20
    rax = t161;

    // 0x140701452: shr rax, cl
    rax = t162;

    // 0x140701455: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3560;

    // 0x140701459: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3772;

    // 0x140701460: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3904;

    // 0x14070146b: xor rax, rbx
    rax = t163;

    // 0x14070146e: imul rax, r8
    rax = t164;

    // 0x140701472: xor rax, rsi
    rax = t165;

    // 0x140701489: add rcx, rax
    rcx = t166;

    // 0x140701490: sub rax, r13
    rax = t167;

    // 0x140701493: sub rax, qword ptr [rbp - 0x20]
    rax = t168;

    // 0x140701497: sub rax, qword ptr [rbp - 0xd8]
    rax = t169;

    // 0x14070149e: sub rax, r11
    rax = v5354;

    // 0x1407014a1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5094;

    // 0x1407014a8: sub rax, rdx
    rax = t170;

    // 0x1407014b5: add rcx, rax
    rcx = t171;

    // 0x1407014b8: add r13, r12
    r13 = t172;

    // 0x1407014bb: add r13, qword ptr [rbp - 0x50]
    r13 = t173;

    // 0x1407014bf: add r13, r11
    r13 = v5398;

    // 0x1407014c2: add r13, rdx
    r13 = t174;

    // 0x1407014cf: add rax, r13
    rax = t175;

    // 0x1407014d2: movzx edx, dil
    rdx = t176;

    // 0x1407014d9: and edx, r10d
    rdx = t177;

    // 0x1407014dc: imul rcx, rdx
    rcx = t178;

    // 0x1407014e0: mov r12, rdx
    r12 = v5444;

    // 0x1407014e3: add rax, rcx
    rax = t179;

    // 0x1407014e6: mov r11, rax
    r11 = v5457;

    // 0x1407014f7: mov r8, r15
    r8 = v5068;

    // 0x1407014fd: mov rax, qword ptr [rbp - 0xe0]
    rax = v4508;

    // 0x140701504: sub rax, rdx
    rax = t180;

    // 0x140701511: add rsi, rax
    rsi = t181;

    // 0x140701540: mov r10b, byte ptr [rbp - 4]
    r10 = t182;

    // 0x140701547: mov r14, qword ptr [rbp - 0x28]
    r14 = v4846;

    // 0x140701556: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4773;

    // 0x14070155a: or r8, rbx
    r8 = v5567;

    // 0x14070155d: imul r8, rsi
    r8 = t183;

    // 0x140701564: sub rdi, r8
    rdi = t184;

    // 0x140701571: add r9, rdi
    r9 = t185;

    // 0x140701574: sub rsi, r8
    rsi = t186;

    // 0x140701577: add r8, rdx
    r8 = t187;

    // 0x14070157a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5081;

    // 0x140701581: imul r9, rdi
    r9 = v5598;

    // 0x140701585: sub rsi, r9
    rsi = t188;

    // 0x140701588: add r8, r9
    r8 = t189;

    // 0x140701595: add rdx, r8
    rdx = t190;

    // 0x140701598: imul rsi, r12
    rsi = t191;

    // 0x14070159c: mov r15, r12
    r15 = v5455;

    // 0x1407015a3: add rdx, rsi
    rdx = t192;

    // 0x1407015a6: mov r9, qword ptr [rbp - 0x60]
    r9 = v2673;

    // 0x1407015bb: imul r11, qword ptr [rbp - 0xa0]
    r11 = t193;

    // 0x1407015cd: add rdx, r11
    rdx = t194;

    // 0x1407015d0: imul rdx, qword ptr [rbp - 0x68]
    rdx = v5711;

    // 0x1407015d9: sub r11, rdx
    r11 = t195;

    // 0x1407015e6: add r8, r11
    r8 = t196;

    // 0x1407015e9: imul r8, qword ptr [rbp - 0x58]
    r8 = v5744;

    // 0x1407015f2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3402;

    // 0x1407015fc: mov rsi, rdx
    rsi = v5776;

    // 0x1407015ff: sub r11, r8
    r11 = t197;

    // 0x14070160c: add rdx, r11
    rdx = t198;

    // 0x14070160f: imul rdx, rbx
    rdx = t199;

    // 0x140701617: sub r11, rdx
    r11 = t200;

    // 0x140701624: add r13, r11
    r13 = t201;

    // 0x14070162b: sub r11, r13
    r11 = v5818;

    // 0x140701638: add r12, r11
    r12 = t202;

    // 0x14070163b: mov rdx, rdi
    rdx = v5622;

    // 0x14070163e: imul r12, rdi
    r12 = v5850;

    // 0x140701648: or rdx, r15
    rdx = t203;

    // 0x140701655: imul rsi, rdx
    rsi = t204;

    // 0x140701663: add rdi, rsi
    rdi = t205;

    // 0x140701687: imul rdx, qword ptr [rbp - 0x108]
    rdx = t206;

    // 0x14070168f: add rdx, rsi
    rdx = v5917;

    // 0x1407016a3: add r10, qword ptr [rbp - 0x118]
    r10 = t207;

    // 0x1407016aa: add r10, rcx
    r10 = t208;

    // 0x1407016b7: mov r14, qword ptr [rbp - 0x88]
    r14 = v4506;

    // 0x1407016c1: add r8, qword ptr [rbp - 0xf0]
    r8 = t209;

    // 0x1407016e5: mov eax, r8d
    rax = t210;

    // 0x1407016e8: sub al, r10b
    rax = t211;

    // 0x1407016eb: mov r15d, dword ptr [rbp - 0x74]
    r15 = t212;

    // 0x1407016ef: mov ecx, dword ptr [rbp - 0x78]
    rcx = t56;

    // 0x1407016f2: and cl, r15b
    rcx = t213;

    // 0x1407016f5: mul cl
    rax = t214;

    // 0x1407016f7: mov edi, eax
    rdi = t215;

    // 0x1407016f9: add dil, r10b
    rdi = t216;

    // 0x1407016fe: sub cl, dil
    rcx = t217;

    // 0x140701703: mul cl
    rax = t218;

    // 0x140701705: mov ecx, eax
    rcx = t219;

    // 0x140701707: mov ebx, dword ptr [rbp - 0x70]
    rbx = t220;

    // 0x14070170a: and bl, byte ptr [rbp - 1]
    rbx = t221;

    // 0x14070170d: mov rax, qword ptr [rbp - 0x90]
    rax = v3205;

    // 0x140701714: and al, byte ptr [rbp - 2]
    rax = t222;

    // 0x140701717: and al, bl
    rax = t223;

    // 0x140701719: mov r9, rax
    r9 = v6088;

    // 0x140701729: add rbx, qword ptr [rbp - 0xe8]
    rbx = t224;

    // 0x140701730: add cl, dil
    rcx = t225;

    // 0x140701733: mov eax, ebx
    rax = t226;

    // 0x140701735: sub al, cl
    rax = t227;

    // 0x140701737: mul r9b
    rax = t228;

    // 0x14070173a: lea r9d, [rcx + rax]
    r9 = t229;

    // 0x14070173e: neg cl
    rcx = t230;

    // 0x140701740: sub cl, al
    rcx = t231;

    // 0x140701742: mov esi, dword ptr [rbp - 0x10]
    rsi = t232;

    // 0x140701745: and sil, byte ptr [rbp - 0x50]
    rsi = t233;

    // 0x140701759: lea eax, [rcx + rdi]
    rax = t234;

    // 0x14070175c: mov r14, qword ptr [rbp - 0x28]
    r14 = v4846;

    // 0x140701760: mul r14b
    rax = t235;

    // 0x140701763: add r9b, al
    r9 = t236;

    // 0x140701766: sub cl, al
    rcx = t231;

    // 0x140701768: add cl, 0xaf
    rcx = t237;

    // 0x14070176b: mov eax, ecx
    rax = t238;

    // 0x14070176d: mul sil
    rax = t239;

    // 0x140701773: mov cl, byte ptr [rbp - 3]
    rcx = t240;

    // 0x140701776: and cl, r15b
    rcx = t241;

    // 0x140701779: movzx ecx, cl
    rcx = t242;

    // 0x14070177c: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4045;

    // 0x140701783: and r9d, ecx
    r9 = t243;

    // 0x140701786: shr r10, 8
    r10 = t244;

    // 0x14070178a: shr r8, 8
    r8 = t245;

    // 0x14070178e: sub r8, r10
    r8 = t246;

    // 0x140701791: imul r9, r8
    r9 = t247;

    // 0x140701795: add r9, r10
    r9 = t248;

    // 0x14070179c: sub rdx, r9
    rdx = t249;

    // 0x14070179f: mov r8, qword ptr [rbp - 0x68]
    r8 = v3150;

    // 0x1407017a3: imul rdx, r8
    rdx = v6296;

    // 0x1407017a7: add rdx, r9
    rdx = t250;

    // 0x1407017aa: shr rbx, 8
    rbx = t251;

    // 0x1407017ae: sub rbx, rdx
    rbx = t252;

    // 0x1407017b1: imul rbx, qword ptr [rbp - 0x30]
    rbx = t253;

    // 0x1407017b6: lea rcx, [rdx + rbx]
    rcx = t254;

    // 0x1407017ba: neg rdx
    rdx = t255;

    // 0x1407017bd: sub rdx, rbx
    rdx = t256;

    // 0x1407017c4: add rdi, rdx
    rdi = t257;

    // 0x1407017cb: add rcx, rdi
    rcx = v6337;

    // 0x1407017ce: sub rdx, rdi
    rdx = v6347;

    // 0x1407017db: add rsi, rdx
    rsi = t258;

    // 0x1407017de: mov r10, qword ptr [rbp - 0x40]
    r10 = v5455;

    // 0x1407017e2: imul rsi, r10
    rsi = t259;

    // 0x1407017e6: add rsi, rcx
    rsi = t260;

    // 0x1407017e9: mov r9, qword ptr [rbp - 0x60]
    r9 = v2673;

    // 0x1407017f4: mov rax, rsi
    rax = v6406;

    // 0x1407017f7: shr rax, 0x30
    rax = t261;

    // 0x140701809: shr rsi, 0x20
    rsi = t262;

    // 0x140701815: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3682;

    // 0x14070181c: mov rax, qword ptr [rbp - 0x88]
    rax = v4506;

    // 0x14070185f: imul rsi, r8
    rsi = v6532;

    // 0x140701873: imul rdx, r10
    rdx = t263;

    // 0x140701877: add rdx, rsi
    rdx = t264;

    // 0x14070187e: mul byte ptr [rbp - 0x10]
    rax = t265;

    // 0x140701881: add al, cl
    rax = t266;

    // 0x14070188a: mov rax, rdx
    rax = v6566;

    // 0x14070188d: shr rax, 0x30
    rax = t267;

    // 0x14070189f: shr rdx, 0x20
    rdx = t268;

    // 0x1407018b3: mov rax, qword ptr [rbp - 0x48]
    rax = v5319;

    // 0x1407018c8: imul rax, qword ptr [rbp - 0xa0]
    rax = t269;

    // 0x1407018d0: sub r11, r12
    r11 = t270;

    // 0x1407018dd: add rcx, r11
    rcx = t271;

    // 0x1407018e0: imul rcx, r10
    rcx = t272;

    // 0x1407018e4: add rax, rdi
    rax = t273;

    // 0x1407018e7: add rax, qword ptr [rbp - 0x18]
    rax = t274;

    // 0x1407018eb: add rax, qword ptr [rbp - 0x58]
    rax = t275;

    // 0x1407018ef: add rax, qword ptr [rbp - 0x38]
    rax = t276;

    // 0x1407018f3: add rax, r13
    rax = v6701;

    // 0x1407018f6: add rax, r12
    rax = t277;

    // 0x1407018f9: add rax, rcx
    rax = t278;

    // 0x140701906: add rcx, rax
    rcx = t279;

    // 0x140701909: add rcx, qword ptr [rbp - 0x20]
    rcx = t280;

    // 0x14070190d: mov r12, r9
    r12 = v6414;

    // 0x140701917: pop rbp
    rbp = v2057;

    // 0x14040249d: mov rsp, r12
    rsp = v6751;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5671;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5896;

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
    rbx = v5921;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400b61e5: mov rsi, rcx
    rsi = v6779;

    // 0x1400b61f2: mov rdx, rcx
    rdx = v6779;

    // 0x1400b61f5: imul rdx, rax
    rdx = t281;

    // 0x1400b61f9: mov rbx, rdx
    rbx = v6907;

    // 0x1400b61fc: shr rbx, 0x20
    rbx = t282;

    // 0x1400b6200: mov rcx, rdx
    rcx = v6907;

    // 0x1400b6203: shr rcx, 0x3c
    rcx = t283;

    // 0x1400b6207: shr rbx, cl
    rbx = t284;

    // 0x1400b620a: xor rbx, rdx
    rbx = t285;

    // 0x1400b620d: imul rbx, rax
    rbx = t286;

    // 0x1400b6211: xor rbx, rsi
    rbx = t287;

    // 0x1400b6214: imul ecx, ebx, 0x11f2457e
    rcx = t288;

    // 0x1400b621f: mov edi, ecx
    rdi = t288;

    // 0x1400b6221: xor edi, edx
    rdi = t289;

    // 0x1400b622d: imul r8, rbx
    r8 = t290;

    // 0x1400b6238: neg r8
    r8 = t291;

    // 0x1400b623d: lock cmpxchg dword ptr [r9 + r8], edi
    rax = v6987;

    // 0x1400b6243: xor eax, ecx
    rax = t288;

    // 0x1400b6257: imul rax, rbx
    rax = t292;

    // 0x1400b6262: neg rax
    rax = t293;

    // 0x1400b6272: imul rax, rbx
    rax = t294;

    // 0x1400b627d: neg rax
    rax = t295;

    // 0x1400b6292: imul rax, rbx
    rax = t296;

    // 0x1400b629d: neg rax
    rax = t297;

    // 0x1400b62b1: imul rax, rbx
    rax = t298;

    // 0x1400b62bc: neg rax
    rax = t299;

    // 0x1400b62cd: imul rax, rbx
    rax = t300;

    // 0x1400b62d8: neg rax
    rax = t301;

    // 0x1400b62e9: imul rax, rbx
    rax = t302;

    // 0x1400b62f7: xor r8, rsi
    r8 = t303;

    // 0x1400b62fa: xor r8, rax
    r8 = t304;

    // 0x1400b6318: imul rax, rbx
    rax = t305;

    // 0x1400b6323: sub r10, rax
    r10 = t306;

    // 0x14014ff78: mov rsi, r8
    rsi = v7153;

    // 0x14014ff7b: mov rax, rcx
    rax = v7169;

    // 0x14014ff88: mov r10, rsi
    r10 = v7260;

    // 0x14014ff8b: imul r10, r8
    r10 = t307;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7268;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t308;

    // 0x14014ff96: mov rcx, r10
    rcx = v7268;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t309;

    // 0x14014ff9d: shr rbx, cl
    rbx = t310;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7136;

    // 0x14014ffa3: xor rbx, r10
    rbx = t311;

    // 0x14014ffa6: imul rbx, r8
    rbx = t312;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t313;

    // 0x14014ffb1: or rax, r9
    rax = v7162;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t314;

    // 0x14014ffc9: neg rcx
    rcx = t315;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t316;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t317;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t318;

    // 0x14014fff8: imul rdx, rbx
    rdx = t319;

    // 0x140150003: sub r9, rdx
    r9 = t320;

    // 0x140150006: mov rdx, rax
    rdx = v7324;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef50;

    // 0x140097d91: mov r9, rdx
    r9 = v7387;

    // 0x140097d94: mov rax, rcx
    rax = v7364;

    // 0x140097da1: mov r10, rcx
    r10 = v7364;

    // 0x140097da4: imul r10, rdx
    r10 = t321;

    // 0x140097da8: mov rsi, r10
    rsi = v7445;

    // 0x140097dab: shr rsi, 0x20
    rsi = t322;

    // 0x140097daf: mov rcx, r10
    rcx = v7445;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t323;

    // 0x140097db6: shr rsi, cl
    rsi = t324;

    // 0x140097db9: xor rsi, r10
    rsi = t325;

    // 0x140097dbc: imul rsi, rdx
    rsi = t326;

    // 0x140097dc0: xor rsi, rax
    rsi = t327;

    // 0x140097dcd: imul rax, rsi
    rax = t328;

    // 0x140097ddb: xor rcx, rax
    rcx = t329;

    // 0x140097de8: imul rax, rsi
    rax = t330;

    // 0x140097df6: xor r11, rax
    r11 = t331;

    // 0x140097e03: imul rax, rsi
    rax = t332;

    // 0x140097e11: xor rsi, rax
    rsi = t333;

    // 0x140097e14: mov r10, rcx
    r10 = v7500;

    // 0x140097e1c: mov rax, r10
    rax = v7537;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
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
    *(uint8_t*)0x7fff001fee77 = t341;
    *(uint8_t*)0x7fff001fee76 = t342;
    *(uint8_t*)0x7fff001fee75 = t343;
    *(uint8_t*)0x7fff001fee74 = t344;
    *(uint8_t*)0x7fff001fee73 = t345;
    *(uint8_t*)0x7fff001fee72 = t346;
    *(uint8_t*)0x7fff001fee71 = t347;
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
    *(uint8_t*)0x7fff001fee97 = t348;
    *(uint8_t*)0x7fff001fee96 = t349;
    *(uint8_t*)0x7fff001fee95 = t350;
    *(uint8_t*)0x7fff001fee94 = t351;
    *(uint8_t*)0x7fff001fee93 = t352;
    *(uint8_t*)0x7fff001fee92 = t353;
    *(uint8_t*)0x7fff001fee91 = t354;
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
    *(uint8_t*)0x7fff001feecf = t355;
    *(uint8_t*)0x7fff001feece = t356;
    *(uint8_t*)0x7fff001feecd = t357;
    *(uint8_t*)0x7fff001feecc = t358;
    *(uint8_t*)0x7fff001feecb = t359;
    *(uint8_t*)0x7fff001feeca = t360;
    *(uint8_t*)0x7fff001feec9 = t361;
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
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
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
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t376;
    *(uint8_t*)0x7fff001fef3e = t377;
    *(uint8_t*)0x7fff001fef3d = t378;
    *(uint8_t*)0x7fff001fef3c = t379;
    *(uint8_t*)0x7fff001fef3b = t380;
    *(uint8_t*)0x7fff001fef3a = t381;
    *(uint8_t*)0x7fff001fef39 = t382;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t383;
    *(uint8_t*)0x7fff001fef46 = t384;
    *(uint8_t*)0x7fff001fef45 = t385;
    *(uint8_t*)0x7fff001fef44 = t386;
    *(uint8_t*)0x7fff001fef43 = t387;
    *(uint8_t*)0x7fff001fef42 = t388;
    *(uint8_t*)0x7fff001fef41 = t389;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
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
    *(uint8_t*)0x7fff001fef97 = t397;
    *(uint8_t*)0x7fff001fef96 = t398;
    *(uint8_t*)0x7fff001fef95 = t399;
    *(uint8_t*)0x7fff001fef94 = t400;
    *(uint8_t*)0x7fff001fef93 = t401;
    *(uint8_t*)0x7fff001fef92 = t402;
    *(uint8_t*)0x7fff001fef91 = t403;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t404;
    *(uint8_t*)0x7fff001fef9e = t405;
    *(uint8_t*)0x7fff001fef9d = t406;
    *(uint8_t*)0x7fff001fef9c = t407;
    *(uint8_t*)0x7fff001fef9b = t408;
    *(uint8_t*)0x7fff001fef9a = t409;
    *(uint8_t*)0x7fff001fef99 = t410;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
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

    // 0x1403f90d8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420f3404: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420f3415: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140700c23: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140700c31: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140700c44: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t418;
    *(uint8_t*)0x7fff001fed1e = t419;
    *(uint8_t*)0x7fff001fed1d = t420;
    *(uint8_t*)0x7fff001fed1c = t421;
    *(uint8_t*)0x7fff001fed1b = t422;
    *(uint8_t*)0x7fff001fed1a = t423;
    *(uint8_t*)0x7fff001fed19 = t424;
    *(uint64_t*)0x7fff001fed18 = v2807;

    // 0x140700d28: mov dword ptr [rbp - 0x7c], edi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x140700d64: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140700d7e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3150;

    // 0x140700d8c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9e5a227da73ea9b7;

    // 0x140700d8f: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140700d9f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9e5a227da73ea9b8;

    // 0x140700dde: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t425;
    *(uint8_t*)0x7fff001fee06 = t426;
    *(uint8_t*)0x7fff001fee05 = t427;
    *(uint8_t*)0x7fff001fee04 = t428;
    *(uint8_t*)0x7fff001fee03 = t429;
    *(uint8_t*)0x7fff001fee02 = t430;
    *(uint8_t*)0x7fff001fee01 = t431;
    *(uint64_t*)0x7fff001fee00 = v3260;

    // 0x140700de9: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t432;
    *(uint8_t*)0x7fff001fee26 = t433;
    *(uint8_t*)0x7fff001fee25 = t434;
    *(uint8_t*)0x7fff001fee24 = t435;
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
    *(uint64_t*)0x7fff001fee20 = v3283;

    // 0x140700e3f: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x140700e4c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3402;

    // 0x140700e57: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3205;

    // 0x140700e62: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t439;
    *(uint8_t*)0x7fff001fee0e = t440;
    *(uint8_t*)0x7fff001fee0d = t441;
    *(uint8_t*)0x7fff001fee0c = t442;
    *(uint8_t*)0x7fff001fee0b = t443;
    *(uint8_t*)0x7fff001fee0a = t444;
    *(uint8_t*)0x7fff001fee09 = t445;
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
    *(uint8_t*)0x7fff001fed2f = t446;
    *(uint8_t*)0x7fff001fed2e = t447;
    *(uint8_t*)0x7fff001fed2d = t448;
    *(uint8_t*)0x7fff001fed2c = t449;
    *(uint8_t*)0x7fff001fed2b = t450;
    *(uint8_t*)0x7fff001fed2a = t451;
    *(uint8_t*)0x7fff001fed29 = t452;
    *(uint64_t*)0x7fff001fed28 = v3498;

    // 0x140700e9c: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t453;
    *(uint8_t*)0x7fff001fedf6 = t454;
    *(uint8_t*)0x7fff001fedf5 = t455;
    *(uint8_t*)0x7fff001fedf4 = t456;
    *(uint8_t*)0x7fff001fedf3 = t457;
    *(uint8_t*)0x7fff001fedf2 = t458;
    *(uint8_t*)0x7fff001fedf1 = t459;
    *(uint64_t*)0x7fff001fedf0 = v3517;

    // 0x140700eaf: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x32;
    *(uint8_t*)0x7fff001fedc6 = 0x74;
    *(uint8_t*)0x7fff001fedc5 = 0x2;
    *(uint8_t*)0x7fff001fedc4 = 0xa7;
    *(uint32_t*)0x7fff001fedc4 = 0x327402a7;

    // 0x140700eb9: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3560;

    // 0x140700ec9: cmp r15, r9
    *(bytes<0>*)<sym> = 0x1506c8838c902d6c;

    // 0x140700efd: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x140700f28: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3682;

    // 0x140700f6f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3596;

    // 0x140700f79: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0xb;
    *(uint8_t*)0x7fff001fed69 = 0x61;
    *(uint64_t*)0x7fff001fed68 = v3772;

    // 0x140700fe3: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x58;
    *(uint8_t*)0x7fff001fed7e = 0x94;
    *(uint8_t*)0x7fff001fed7d = 0x61;
    *(uint8_t*)0x7fff001fed7c = 0x99;
    *(uint8_t*)0x7fff001fed7b = 0xc2;
    *(uint8_t*)0x7fff001fed7a = 0xa3;
    *(uint8_t*)0x7fff001fed79 = 0x2;
    *(uint64_t*)0x7fff001fed78 = v3904;

    // 0x140700fed: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t460;
    *(uint8_t*)0x7fff001fed46 = t461;
    *(uint8_t*)0x7fff001fed45 = t462;
    *(uint8_t*)0x7fff001fed44 = t463;
    *(uint8_t*)0x7fff001fed43 = t464;
    *(uint8_t*)0x7fff001fed42 = t465;
    *(uint8_t*)0x7fff001fed41 = t466;
    *(uint64_t*)0x7fff001fed40 = v3919;

    // 0x14070100e: cmp r12, rax
    *(bytes<0>*)<sym> = t467;

    // 0x140701015: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t468;
    *(uint8_t*)0x7fff001fee2d = t468;

    // 0x140701054: cmp r15, rax
    *(bytes<0>*)<sym> = t469;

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
    *(bytes<0>*)<sym> = t470;

    // 0x1407010a5: cmp r15, rax
    *(bytes<0>*)<sym> = t471;

    // 0x1407010ab: mov r15d, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x1407010ae: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t473;
    *(uint32_t*)0x7fff001fedbc = t472;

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
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x1407010ef: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t476;
    *(uint8_t*)0x7fff001fedba = t477;
    *(uint8_t*)0x7fff001fedb9 = t478;
    *(uint8_t*)0x7fff001fedb8 = v4226;
    *(uint32_t*)0x7fff001fedb8 = v4227;

    // 0x1407010f2: and eax, r15d
    *(bytes<0>*)<sym> = t479;

    // 0x1407010f5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t480;
    *(uint8_t*)0x7fff001fed96 = t481;
    *(uint8_t*)0x7fff001fed95 = t482;
    *(uint8_t*)0x7fff001fed94 = t483;
    *(uint8_t*)0x7fff001fed93 = t484;
    *(uint8_t*)0x7fff001fed92 = t485;
    *(uint8_t*)0x7fff001fed91 = t486;
    *(uint64_t*)0x7fff001fed90 = v4238;

    // 0x140701188: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4400;

    // 0x14070119d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t487;
    *(uint8_t*)0x7fff001fee16 = t488;
    *(uint8_t*)0x7fff001fee15 = t489;
    *(uint8_t*)0x7fff001fee14 = t490;
    *(uint8_t*)0x7fff001fee13 = t491;
    *(uint8_t*)0x7fff001fee12 = t492;
    *(uint8_t*)0x7fff001fee11 = t493;
    *(uint64_t*)0x7fff001fee10 = v4428;

    // 0x1407011ae: cmp r12, rax
    *(bytes<0>*)<sym> = t494;

    // 0x1407011b4: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t495;
    *(uint8_t*)0x7fff001fee2e = t495;

    // 0x1407011e3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t496;
    *(uint8_t*)0x7fff001fed56 = t497;
    *(uint8_t*)0x7fff001fed55 = t498;
    *(uint8_t*)0x7fff001fed54 = t499;
    *(uint8_t*)0x7fff001fed53 = t500;
    *(uint8_t*)0x7fff001fed52 = t501;
    *(uint8_t*)0x7fff001fed51 = t502;
    *(uint64_t*)0x7fff001fed50 = v4508;

    // 0x14070120e: cmp r15, rax
    *(bytes<0>*)<sym> = t503;

    // 0x140701215: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t504;
    *(uint8_t*)0x7fff001fee2f = t504;

    // 0x140701245: mov esi, edx
    *(bytes<0>*)<sym> = t505;

    // 0x14070125f: cmp rdi, rax
    *(bytes<0>*)<sym> = t506;

    // 0x140701265: mov edx, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x140701267: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = t508;
    *(uint32_t*)0x7fff001fedc0 = t507;

    // 0x140701296: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t509;
    *(uint8_t*)0x7fff001fed4e = t510;
    *(uint8_t*)0x7fff001fed4d = t511;
    *(uint8_t*)0x7fff001fed4c = t512;
    *(uint8_t*)0x7fff001fed4b = t513;
    *(uint8_t*)0x7fff001fed4a = t514;
    *(uint8_t*)0x7fff001fed49 = t515;
    *(uint64_t*)0x7fff001fed48 = v4720;

    // 0x1407012b7: movzx eax, sil
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x1407012bb: and eax, edx
    *(bytes<0>*)<sym> = t518;

    // 0x1407012bd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t519;
    *(uint8_t*)0x7fff001fee06 = t520;
    *(uint8_t*)0x7fff001fee05 = t521;
    *(uint8_t*)0x7fff001fee04 = t522;
    *(uint8_t*)0x7fff001fee03 = t523;
    *(uint8_t*)0x7fff001fee02 = t524;
    *(uint8_t*)0x7fff001fee01 = t525;
    *(uint64_t*)0x7fff001fee00 = v4773;

    // 0x1407012c5: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t526;
    *(uint8_t*)0x7fff001fed5e = t527;
    *(uint8_t*)0x7fff001fed5d = t528;
    *(uint8_t*)0x7fff001fed5c = t529;
    *(uint8_t*)0x7fff001fed5b = t530;
    *(uint8_t*)0x7fff001fed5a = t531;
    *(uint8_t*)0x7fff001fed59 = t532;
    *(uint64_t*)0x7fff001fed58 = v4791;

    // 0x1407012d6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t533;
    *(uint8_t*)0x7fff001fede6 = t534;
    *(uint8_t*)0x7fff001fede5 = t535;
    *(uint8_t*)0x7fff001fede4 = t536;
    *(uint8_t*)0x7fff001fede3 = t537;
    *(uint8_t*)0x7fff001fede2 = t538;
    *(uint8_t*)0x7fff001fede1 = t539;
    *(uint64_t*)0x7fff001fede0 = v4815;

    // 0x1407012ed: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4846;

    // 0x1407013c1: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5081;

    // 0x1407013cc: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t540;
    *(uint8_t*)0x7fff001fed76 = t541;
    *(uint8_t*)0x7fff001fed75 = t542;
    *(uint8_t*)0x7fff001fed74 = t543;
    *(uint8_t*)0x7fff001fed73 = t544;
    *(uint8_t*)0x7fff001fed72 = t545;
    *(uint8_t*)0x7fff001fed71 = t546;
    *(uint64_t*)0x7fff001fed70 = v5094;

    // 0x14070140a: mov dword ptr [r8 + rcx], edx
    *(uint8_t*)0x7fff001fed0b = 0x32;
    *(uint8_t*)0x7fff001fed0a = 0x74;
    *(uint8_t*)0x7fff001fed09 = 0x2;
    *(uint8_t*)0x7fff001fed08 = 0xa7;
    *(uint32_t*)0x7fff001fed08 = 0x327402a7;

    // 0x140701427: cmp r14, rax
    *(bytes<0>*)<sym> = t547;

    // 0x14070142d: mov r10d, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x140701430: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = t548;

    // 0x140701467: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xb;
    *(uint8_t*)0x7fff001ff009 = 0x61;
    *(uint64_t*)0x7fff001ff008 = v5265;

    // 0x14070147f: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xc0;
    *(uint8_t*)0x7fff001fedae = 0xaa;
    *(uint8_t*)0x7fff001fedad = 0x37;
    *(uint8_t*)0x7fff001fedac = 0x6d;
    *(uint8_t*)0x7fff001fedab = 0x88;
    *(uint8_t*)0x7fff001fedaa = 0x9c;
    *(uint8_t*)0x7fff001feda9 = 0xd9;
    *(uint64_t*)0x7fff001feda8 = v4506;

    // 0x14070148c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t549;
    *(uint8_t*)0x7fff001fedee = t550;
    *(uint8_t*)0x7fff001feded = t551;
    *(uint8_t*)0x7fff001fedec = t552;
    *(uint8_t*)0x7fff001fedeb = t553;
    *(uint8_t*)0x7fff001fedea = t554;
    *(uint8_t*)0x7fff001fede9 = t555;
    *(uint64_t*)0x7fff001fede8 = v5319;

    // 0x1407014d2: movzx edx, dil
    *(bytes<0>*)<sym> = t556;
    *(bytes<0>*)<sym> = t557;

    // 0x1407014d6: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = t558;
    *(uint8_t*)0x7fff001fede2 = t559;
    *(uint8_t*)0x7fff001fede1 = t560;
    *(uint32_t*)0x7fff001fede0 = v5433;

    // 0x1407014d9: and edx, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x1407014e9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t562;
    *(uint8_t*)0x7fff001fee16 = t563;
    *(uint8_t*)0x7fff001fee15 = t564;
    *(uint8_t*)0x7fff001fee14 = t565;
    *(uint8_t*)0x7fff001fee13 = t566;
    *(uint8_t*)0x7fff001fee12 = t567;
    *(uint8_t*)0x7fff001fee11 = t568;
    *(uint64_t*)0x7fff001fee10 = v5457;

    // 0x14070159f: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t569;
    *(uint8_t*)0x7fff001fedf6 = t570;
    *(uint8_t*)0x7fff001fedf5 = t571;
    *(uint8_t*)0x7fff001fedf4 = t572;
    *(uint8_t*)0x7fff001fedf3 = t573;
    *(uint8_t*)0x7fff001fedf2 = t574;
    *(uint8_t*)0x7fff001fedf1 = t575;
    *(uint64_t*)0x7fff001fedf0 = v5455;

    // 0x1407015aa: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = t576;
    *(uint8_t*)0x7fff001fee46 = t577;
    *(uint8_t*)0x7fff001fee45 = t578;
    *(uint8_t*)0x7fff001fee44 = t579;
    *(uint8_t*)0x7fff001fee43 = t580;
    *(uint8_t*)0x7fff001fee42 = t581;
    *(uint8_t*)0x7fff001fee41 = t582;
    *(uint64_t*)0x7fff001fee40 = v5465;

    // 0x1407015ad: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t583;
    *(uint8_t*)0x7fff001fee4e = t584;
    *(uint8_t*)0x7fff001fee4d = t585;
    *(uint8_t*)0x7fff001fee4c = t586;
    *(uint8_t*)0x7fff001fee4b = t587;
    *(uint8_t*)0x7fff001fee4a = t588;
    *(uint8_t*)0x7fff001fee49 = t589;
    *(uint64_t*)0x7fff001fee48 = v5671;

    // 0x1407015d5: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t590;
    *(uint8_t*)0x7fff001fee1e = t591;
    *(uint8_t*)0x7fff001fee1d = t592;
    *(uint8_t*)0x7fff001fee1c = t593;
    *(uint8_t*)0x7fff001fee1b = t594;
    *(uint8_t*)0x7fff001fee1a = t595;
    *(uint8_t*)0x7fff001fee19 = t596;
    *(uint64_t*)0x7fff001fee18 = v5719;

    // 0x1407015ee: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t597;
    *(uint8_t*)0x7fff001fedde = t598;
    *(uint8_t*)0x7fff001feddd = t599;
    *(uint8_t*)0x7fff001feddc = t600;
    *(uint8_t*)0x7fff001feddb = t601;
    *(uint8_t*)0x7fff001fedda = t602;
    *(uint8_t*)0x7fff001fedd9 = t603;
    *(uint64_t*)0x7fff001fedd8 = v5752;

    // 0x140701613: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t604;
    *(uint8_t*)0x7fff001fedfe = t605;
    *(uint8_t*)0x7fff001fedfd = t606;
    *(uint8_t*)0x7fff001fedfc = t607;
    *(uint8_t*)0x7fff001fedfb = t608;
    *(uint8_t*)0x7fff001fedfa = t609;
    *(uint8_t*)0x7fff001fedf9 = t610;
    *(uint64_t*)0x7fff001fedf8 = v5803;

    // 0x14070166e: mov qword ptr [r9 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5896;

    // 0x140701692: mov qword ptr [r9 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t611;
    *(uint8_t*)0x7fff001fef96 = t612;
    *(uint8_t*)0x7fff001fef95 = t613;
    *(uint8_t*)0x7fff001fef94 = t614;
    *(uint8_t*)0x7fff001fef93 = t615;
    *(uint8_t*)0x7fff001fef92 = t616;
    *(uint8_t*)0x7fff001fef91 = t617;
    *(uint64_t*)0x7fff001fef90 = v5921;

    // 0x1407016ce: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x1407016e5: mov eax, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x1407016eb: mov r15d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t472;

    // 0x1407016f7: mov edi, eax
    *(bytes<0>*)<sym> = t619;

    // 0x140701705: mov ecx, eax
    *(bytes<0>*)<sym> = t620;

    // 0x140701707: mov ebx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t507;

    // 0x140701733: mov eax, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x14070173a: lea r9d, [rcx + rax]
    *(bytes<0>*)<sym> = t622;

    // 0x140701742: mov esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t548;

    // 0x140701749: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t623;

    // 0x140701759: lea eax, [rcx + rdi]
    *(bytes<0>*)<sym> = t624;

    // 0x14070176b: mov eax, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x140701779: movzx ecx, cl
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x140701783: and r9d, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x1407017fb: mov byte ptr [r9 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t629;
    *(uint8_t*)0x7fff001fefdf = t629;

    // 0x140701802: mov dword ptr [r9 + 0x199], esi
    *(uint8_t*)0x7fff001fefdc = t630;
    *(uint8_t*)0x7fff001fefdb = t631;
    *(uint8_t*)0x7fff001fefda = t632;
    *(uint8_t*)0x7fff001fefd9 = t633;
    *(uint32_t*)0x7fff001fefd9 = t634;

    // 0x14070180d: mov word ptr [r9 + 0x19d], si
    *(uint8_t*)0x7fff001fefde = t635;
    *(uint8_t*)0x7fff001fefdd = t636;
    *(uint16_t*)0x7fff001fefdd = t637;

    // 0x140701891: mov byte ptr [r9 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = t638;
    *(uint8_t*)0x7fff001fefe7 = t638;

    // 0x140701898: mov dword ptr [r9 + 0x1a1], edx
    *(uint8_t*)0x7fff001fefe4 = t639;
    *(uint8_t*)0x7fff001fefe3 = t640;
    *(uint8_t*)0x7fff001fefe2 = t641;
    *(uint8_t*)0x7fff001fefe1 = t642;
    *(uint32_t*)0x7fff001fefe1 = t643;

    // 0x1407018a3: mov word ptr [r9 + 0x1a5], dx
    *(uint8_t*)0x7fff001fefe6 = t644;
    *(uint8_t*)0x7fff001fefe5 = t645;
    *(uint16_t*)0x7fff001fefe5 = t646;

    // 0x1407018b7: mov qword ptr [r9 + 0x1a9], rax
    *(uint8_t*)0x7fff001fefef = t647;
    *(uint8_t*)0x7fff001fefee = t648;
    *(uint8_t*)0x7fff001fefed = t649;
    *(uint8_t*)0x7fff001fefec = t650;
    *(uint8_t*)0x7fff001fefeb = t651;
    *(uint8_t*)0x7fff001fefea = t652;
    *(uint64_t*)0x7fff001fefe9 = v6636;

    // 0x1404024a0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1404024a5;

    // 0x1404024ad: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1404024b1;

    // 0x1400b61de: push rsi
    *(uint8_t*)0x7fff001feff7 = t653;
    *(uint8_t*)0x7fff001feff6 = t654;
    *(uint8_t*)0x7fff001feff5 = t655;
    *(uint8_t*)0x7fff001feff4 = t656;
    *(uint8_t*)0x7fff001feff3 = t657;
    *(uint8_t*)0x7fff001feff2 = t658;
    *(uint8_t*)0x7fff001feff1 = t659;
    *(uint64_t*)0x7fff001feff0 = v6799;

    // 0x1400b61df: push rdi
    *(uint8_t*)0x7fff001fefef = t660;
    *(uint8_t*)0x7fff001fefee = t661;
    *(uint8_t*)0x7fff001fefed = t662;
    *(uint8_t*)0x7fff001fefec = t663;
    *(uint8_t*)0x7fff001fefeb = t664;
    *(uint8_t*)0x7fff001fefea = t665;
    *(uint64_t*)0x7fff001fefe8 = v6831;

    // 0x1400b61e0: push rbx
    *(uint8_t*)0x7fff001fefe7 = t666;
    *(uint8_t*)0x7fff001fefe6 = t667;
    *(uint8_t*)0x7fff001fefe5 = t668;
    *(uint8_t*)0x7fff001fefe4 = t669;
    *(uint8_t*)0x7fff001fefe3 = t670;
    *(uint8_t*)0x7fff001fefe2 = t671;
    *(uint8_t*)0x7fff001fefe1 = t672;
    *(uint64_t*)0x7fff001fefe0 = v6829;

    // 0x1400b6214: imul ecx, ebx, 0x11f2457e
    *(bytes<0>*)<sym> = t673;

    // 0x1400b6221: xor edi, edx
    *(bytes<0>*)<sym> = t674;

    // 0x1400b623d: lock cmpxchg dword ptr [r9 + r8], edi
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = v6963;
    *(bytes<0>*)<sym> = v6987;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = v6987;
    *(uint8_t*)0x14032bb4f = t675;
    *(uint8_t*)0x14032bb4e = t676;
    *(uint8_t*)0x14032bb4d = t677;
    *(uint8_t*)0x14032bb4c = t678;
    *(uint32_t*)0x14032bb4c = v6963;

    // 0x1400b6245: cmp eax, edx
    *(bytes<0>*)<sym> = t679;

    // 0x1400b6265: mov dword ptr [rcx + rax], edi
    *(uint8_t*)0x14032bb53 = t675;
    *(uint8_t*)0x14032bb52 = t676;
    *(uint8_t*)0x14032bb51 = t677;
    *(uint8_t*)0x14032bb50 = t678;
    *(uint32_t*)0x14032bb50 = v6963;

    // 0x1400b6280: mov qword ptr [rcx + rax], 0
    *(uint8_t*)0x14032bb5f = 0x0;
    *(uint8_t*)0x14032bb5e = 0x0;
    *(uint8_t*)0x14032bb5d = 0x0;
    *(uint8_t*)0x14032bb5c = 0x0;
    *(uint8_t*)0x14032bb5b = 0x0;
    *(uint8_t*)0x14032bb5a = 0x0;
    *(uint8_t*)0x14032bb59 = 0x0;
    *(uint64_t*)0x14032bb58 = 0x0;

    // 0x1400b62a0: mov dword ptr [rcx + rax], 0
    *(uint8_t*)0x14032bb63 = 0x0;
    *(uint8_t*)0x14032bb62 = 0x0;
    *(uint8_t*)0x14032bb61 = 0x0;
    *(uint8_t*)0x14032bb60 = 0x0;
    *(uint32_t*)0x14032bb60 = 0x0;

    // 0x1400b6326: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0xb;
    *(uint8_t*)0x7fff001fefb9 = 0x63;
    *(uint64_t*)0x7fff001fefb8 = 0x1400b6329;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fefb7 = t680;
    *(uint8_t*)0x7fff001fefb6 = t681;
    *(uint8_t*)0x7fff001fefb5 = t682;
    *(uint8_t*)0x7fff001fefb4 = t683;
    *(uint8_t*)0x7fff001fefb3 = t684;
    *(uint8_t*)0x7fff001fefb2 = t685;
    *(uint8_t*)0x7fff001fefb1 = t686;
    *(uint64_t*)0x7fff001fefb0 = v6791;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefaf = t687;
    *(uint8_t*)0x7fff001fefae = t688;
    *(uint8_t*)0x7fff001fefad = t689;
    *(uint8_t*)0x7fff001fefac = t690;
    *(uint8_t*)0x7fff001fefab = t691;
    *(uint8_t*)0x7fff001fefaa = t692;
    *(uint8_t*)0x7fff001fefa9 = t693;
    *(uint64_t*)0x7fff001fefa8 = v6901;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefa7 = t694;
    *(uint8_t*)0x7fff001fefa6 = t695;
    *(uint8_t*)0x7fff001fefa5 = t696;
    *(uint8_t*)0x7fff001fefa4 = t697;
    *(uint8_t*)0x7fff001fefa3 = t675;
    *(uint8_t*)0x7fff001fefa2 = t676;
    *(uint8_t*)0x7fff001fefa1 = t677;
    *(uint64_t*)0x7fff001fefa0 = v6964;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef9f = t698;
    *(uint8_t*)0x7fff001fef9e = t699;
    *(uint8_t*)0x7fff001fef9d = t700;
    *(uint8_t*)0x7fff001fef9c = t701;
    *(uint8_t*)0x7fff001fef9b = t702;
    *(uint8_t*)0x7fff001fef9a = t703;
    *(uint8_t*)0x7fff001fef99 = t704;
    *(uint64_t*)0x7fff001fef98 = v6947;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x15;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef67 = t705;
    *(uint8_t*)0x7fff001fef66 = t706;
    *(uint8_t*)0x7fff001fef65 = t707;
    *(uint8_t*)0x7fff001fef64 = t708;
    *(uint8_t*)0x7fff001fef63 = t709;
    *(uint8_t*)0x7fff001fef62 = t710;
    *(uint8_t*)0x7fff001fef61 = t711;
    *(uint64_t*)0x7fff001fef60 = v7260;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v7297;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef57 = t712;
    *(uint8_t*)0x7fff001fef56 = t713;
    *(uint8_t*)0x7fff001fef55 = t714;
    *(uint8_t*)0x7fff001fef54 = t715;
    *(uint8_t*)0x7fff001fef53 = t716;
    *(uint8_t*)0x7fff001fef52 = t717;
    *(uint8_t*)0x7fff001fef51 = t718;
    *(uint64_t*)0x7fff001fef50 = v7310;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t719;
```
