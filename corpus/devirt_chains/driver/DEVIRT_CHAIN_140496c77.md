# Devirtualized pseudocode — chain driver_140496c77

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140496c77` |
| seed | `0xcacb7cb09f4ad6dc` |
| insns_emulated | `1522` |
| expected_insns | `1461` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14047186a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1315 |
| raw mem_writes | 1835 |
| stmts after lifting | 3150 |
| constant-only writes before fold | 1427 |
| constant-only writes after fold  | 1427 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 926 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff070
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2801)
    t3 = (v2809 >> 0x18)
    t4 = concat(0x0, ((v2840 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2848)
    t6 = (v2857 << 0x18)
    t7 = (v2802 | v2859)
    t8 = (v2873 >> 0x30)
    t9 = concat(0x0, ((v2894 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2898)
   t11 = zext<?>(v2906)
   t12 = (v2907 << 0x30)
   t13 = (v2866 & v2922)
   t14 = (v2924 | v2915)
   t15 = concat(extract<63:8>(v2055), 0x0)
   t16 = (v3048 - v2931)
   t17 = zext<?>(v3437)
   t18 = concat(extract<63:8>(v3438), 0x0)
   t19 = (v3645 ^ v3643)
   t20 = (v3647 * v3643)
   t21 = (v3658 >> 0x3c)
   t22 = (v3667 >> 0x20)
   t23 = (v3669 >> (zext<64>(extract<7:0>(v3660)) & 0x3f))
   t24 = (v3676 ^ v3654)
   t25 = (v3702 * v3643)
   t26 = (v3715 ^ v3713)
   t27 = (v3717 * v3713)
   t28 = (v3728 >> 0x3c)
   t29 = (v3737 >> 0x20)
   t30 = (v3739 >> (zext<64>(extract<7:0>(v3730)) & 0x3f))
   t31 = (v3746 ^ v3724)
   t32 = (v3764 ^ v3762)
   t33 = (v3766 * v3762)
   t34 = (v3777 >> 0x3c)
   t35 = (v3786 >> 0x20)
   t36 = (v3788 >> (zext<64>(extract<7:0>(v3779)) & 0x3f))
   t37 = (v3760 * v3713)
   t38 = (v3795 ^ v3773)
   t39 = (v3806 * v3762)
   t40 = (v3813 ^ v3709)
   t41 = (v3826 ^ v3824)
   t42 = (v3828 * v3824)
   t43 = (v3839 >> 0x3c)
   t44 = (v3848 >> 0x20)
   t45 = (v3850 >> (zext<64>(extract<7:0>(v3841)) & 0x3f))
   t46 = (v3864 ^ v3817)
   t47 = (v3857 ^ v3835)
   t48 = (v3873 * v3824)
   t49 = (v3880 ^ v3709)
   t50 = (v3891 ^ v3884)
   t51 = (v3802 ^ v3709)
   t52 = (v3918 + v3900)
   t53 = (v3893 | v3866)
   t54 = concat(0x0, ((v3940 == 1) ? 0x1 : 0x0))
   t55 = (v3641 ^ v3944)
   t56 = (v3946 * v3944)
   t57 = (v3957 >> 0x3c)
   t58 = (v3966 >> 0x20)
   t59 = (v3968 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
   t60 = (v3975 ^ v3953)
   t61 = (v3982 * v3944)
   t62 = (v3989 ^ v3709)
   t63 = concat(0x0, ((v4015 == 1) ? 0x1 : 0x0))
   t64 = (v4025 ^ v4023)
   t65 = (v4029 * v4023)
   t66 = (v4040 >> 0x3c)
   t67 = (v4049 >> 0x20)
   t68 = (v4051 >> (zext<64>(extract<7:0>(v4042)) & 0x3f))
   t69 = zext<?>(v4065)
   t70 = (v4058 ^ v4036)
   t71 = (v4086 * v4023)
   t72 = (v4099 ^ v4097)
   t73 = (v4101 * v4097)
   t74 = (v4112 >> 0x3c)
   t75 = (v4121 >> 0x20)
   t76 = (v4123 >> (zext<64>(extract<7:0>(v4114)) & 0x3f))
   t77 = (v4130 ^ v4108)
   t78 = (v4137 * v4097)
   t79 = (v4093 ^ v4144)
   t80 = (v4157 ^ v4155)
   t81 = (v4159 * v4155)
   t82 = (v4170 >> 0x3c)
   t83 = (v4179 >> 0x20)
   t84 = (v4181 >> (zext<64>(extract<7:0>(v4172)) & 0x3f))
   t85 = (v4195 ^ v4148)
   t86 = (v4188 ^ v4166)
   t87 = (v4204 * v4155)
   t88 = (v4211 ^ v4144)
   t89 = (v4222 ^ v4215)
   t90 = (v3920 * v4073)
   t91 = (v4270 - v4231)
   t92 = (v4224 | v4197)
   t93 = concat(0x91f490, ((v4289 == 1) ? 0x1 : 0x0))
   t94 = (v4295 ^ v4293)
   t95 = (v4308 * v4293)
   t96 = (v4319 >> 0x3c)
   t97 = (v4328 >> 0x20)
   t98 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t99 = (v4337 ^ v4315)
  t100 = (v4344 * v4293)
  t101 = concat(0x0, (0x1 & ((v4289 == 1) ? 0x1 : 0x0)))
  t102 = (v4351 ^ v4144)
  t103 = concat(0x0, ((v4384 == 1) ? 0x1 : 0x0))
  t104 = (v4392 ^ v4390)
  t105 = (v4394 * v4390)
  t106 = (v4405 >> 0x3c)
  t107 = (v4414 >> 0x20)
  t108 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
  t109 = zext<?>(v4431)
  t110 = zext<?>(v4434)
  t111 = (v4423 ^ v4401)
  t112 = (v4453 * v4390)
  t113 = (v4460 ^ v4144)
  t114 = (v4280 + v4231)
  t115 = (v4490 - v4482)
  t116 = (v4500 + v4492)
  t117 = (v4502 * v4435)
  t118 = (v4531 ^ v4529)
  t119 = (v4533 * v4529)
  t120 = (v4544 >> 0x3c)
  t121 = (v4553 >> 0x20)
  t122 = (v4555 >> (zext<64>(extract<7:0>(v4546)) & 0x3f))
  t123 = (v4510 + v4482)
  t124 = (v4562 ^ v4540)
  t125 = (v4577 * v4529)
  t126 = (v4590 ^ v4588)
  t127 = (v4592 * v4588)
  t128 = (v4603 >> 0x3c)
  t129 = (v4612 >> 0x20)
  t130 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
  t131 = (v4621 ^ v4599)
  t132 = (v4628 * v4588)
  t133 = (v4635 ^ v4584)
  t134 = (v4646 ^ v4639)
  t135 = (v4670 ^ v4668)
  t136 = (v4672 * v4668)
  t137 = (v4683 >> 0x3c)
  t138 = (v4692 >> 0x20)
  t139 = (v4694 >> (zext<64>(extract<7:0>(v4685)) & 0x3f))
  t140 = (v4701 ^ v4679)
  t141 = (v4708 * v4668)
  t142 = (v4715 ^ v4584)
  t143 = (v4726 ^ v4719)
  t144 = (v4768 - v4569)
  t145 = (v4795 | v4728)
  t146 = concat(extract<63:8>(v4728), ((v4802 == 1) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v4728), (((v4802 == 1) ? 0x1 : 0x0) & 0x1))
  t148 = (v4815 ^ v4813)
  t149 = (v4817 * v4813)
  t150 = (v4828 >> 0x3c)
  t151 = (v4837 >> 0x20)
  t152 = (v4839 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
  t153 = (v4846 ^ v4824)
  t154 = (v4853 * v4813)
  t155 = (v4860 ^ v4584)
  t156 = (v4871 ^ v4864)
  t157 = concat(0x0, ((v4878 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v4896)
  t159 = zext<?>(v4899)
  t160 = (v4920 ^ v4918)
  t161 = (v4922 * v4918)
  t162 = (v4933 >> 0x3c)
  t163 = (v4942 >> 0x20)
  t164 = (v4944 >> (zext<64>(extract<7:0>(v4935)) & 0x3f))
  t165 = (v4951 ^ v4929)
  t166 = (v4958 * v4918)
  t167 = (v4965 ^ v4584)
  t168 = (v4987 - v4569)
  t169 = (v4989 - v4791)
  t170 = (v5020 ^ v5018)
  t171 = (v5022 * v5018)
  t172 = (v5033 >> 0x3c)
  t173 = (v5042 >> 0x20)
  t174 = (v5044 >> (zext<64>(extract<7:0>(v5035)) & 0x3f))
  t175 = (v5058 + v5008)
  t176 = (v5051 ^ v5029)
  t177 = (v5068 * v5018)
  t178 = (v5081 ^ v5079)
  t179 = (v5083 * v5079)
  t180 = (v5094 >> 0x3c)
  t181 = (v5103 >> 0x20)
  t182 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
  t183 = (v5112 ^ v5090)
  t184 = (v5119 * v5079)
  t185 = (v5075 ^ v5126)
  t186 = (v5137 ^ v5130)
  t187 = (v5148 ^ v5146)
  t188 = (v5150 * v5146)
  t189 = (v5161 >> 0x3c)
  t190 = (v5170 >> 0x20)
  t191 = (v5172 >> (zext<64>(extract<7:0>(v5163)) & 0x3f))
  t192 = (v5179 ^ v5157)
  t193 = (v5186 * v5146)
  t194 = (v5193 ^ v5126)
  t195 = (v5204 ^ v5197)
  t196 = (v5060 * v4900)
  t197 = (v4791 + v5213)
  t198 = (v5228 + v4569)
  t199 = (v5238 - v5230)
  t200 = (v5206 | v5139)
  t201 = concat(extract<63:8>(v5139), ((v5270 == 1) ? 0x1 : 0x0))
  t202 = (v5276 ^ v5274)
  t203 = (v5278 * v5274)
  t204 = (v5289 >> 0x3c)
  t205 = (v5300 >> 0x20)
  t206 = (v5302 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
  t207 = concat(extract<63:8>(v5139), 0x0)
  t208 = (v5309 ^ v5285)
  t209 = (v5323 * v5274)
  t210 = (v5330 ^ v5126)
  t211 = concat(0x0, ((v5356 == 1) ? 0x1 : 0x0))
  t212 = (v5016 ^ v5362)
  t213 = (v5364 * v5362)
  t214 = (v5375 >> 0x3c)
  t215 = (v5384 >> 0x20)
  t216 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
  t217 = (v5393 ^ v5371)
  t218 = (v5420 * v5362)
  t219 = (v5427 ^ v5126)
  t220 = (v5449 - v4569)
  t221 = (v5451 - v4791)
  t222 = (v5459 - v5213)
  t223 = (v5483 + v5475)
  t224 = (v5230 + v5493)
  t225 = zext<?>(v5547)
  t226 = zext<?>(v5550)
  t227 = zext<?>(v5558)
  t228 = zext<?>(v5561)
  t229 = zext<?>(v5569)
  t230 = zext<?>(v5578)
  t231 = zext<?>(v5581)
  t232 = zext<?>(v5589)
  t233 = zext<?>(v5598)
  t234 = zext<?>(v5607)
  t235 = zext<?>(v5616)
  t236 = (v5624 >> 0x1d)
  t237 = zext<?>(v5633)
  t238 = zext<?>(v5636)
  t239 = (v5644 >> 0x1c)
  t240 = zext<?>(v5653)
  t241 = concat(0x0, (((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v5686)
  t243 = zext<?>(v5697)
  t244 = zext<?>(v5706)
  t245 = (v5707 << 0x1d)
  t246 = (v5617 | v5717)
  t247 = zext<?>(v5731)
  t248 = zext<?>(v5739)
  t249 = (v5747 >> 0x3a)
  t250 = (v5756 >> 0x39)
  t251 = concat(extract<63:8>(v5758), (extract<7:0>(v5758) & 0x3e))
  t252 = concat(extract<63:8>(v5717), (((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v5782)
  t254 = zext<?>(v5791)
  t255 = concat(extract<63:8>(v5792), ((v5805 == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, ((((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0) & ((v5805 == 1) ? 0x1 : 0x0)))
  t257 = concat(0x0, (((((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0) & ((v5805 == 1) ? 0x1 : 0x0)) | (((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0)))
  t258 = concat(0x0, ((((((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0) & ((v5805 == 1) ? 0x1 : 0x0)) | (((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5758) & 0x3e)))
  t259 = concat(extract<63:8>(v5749), (extract<7:0>(v5749) + zext<?>(v5832)))
  t260 = concat(extract<63:8>(v5749), ((extract<7:0>(v5749) + zext<?>(v5832)) - ((((((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0) & ((v5805 == 1) ? 0x1 : 0x0)) | (((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5758) & 0x3e))))
  t261 = (v5901 & v5724)
  t262 = concat(extract<63:8>(v5749), (((extract<7:0>(v5749) + zext<?>(v5832)) - ((((((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0) & ((v5805 == 1) ? 0x1 : 0x0)) | (((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5758) & 0x3e))) + 0x1f))
  t263 = zext<?>(v5919)
  t264 = (v5920 << 0x3a)
  t265 = (v5903 | v5922)
  t266 = (v5846 - v5929)
  t267 = (v5944 * v4066)
  t268 = -(v5929)
  t269 = (v5946 + v5929)
  t270 = (v6191 - v5946)
  t271 = (v5936 - v5946)
  t272 = (v6199 + v6217)
  t273 = (v6209 - v6217)
  t274 = (v6257 | v4900)
  t275 = (v6279 | v4435)
  t276 = (v6229 * v6286)
  t277 = (v6304 + v6221)
  t278 = zext<?>(v6318)
  t279 = zext<?>(v6321)
  t280 = zext<?>(v6329)
  t281 = zext<?>(v6338)
  t282 = zext<?>(v6341)
  t283 = zext<?>(v6349)
  t284 = zext<?>(v6358)
  t285 = zext<?>(v6361)
  t286 = zext<?>(v6370)
  t287 = (v6378 >> 0x18)
  t288 = (v6387 >> 0x17)
  t289 = zext<?>(v6396)
  t290 = concat(0x0, ((v6413 == 1) ? 0x1 : 0x0))
  t291 = concat(0x0, (((~(v6430) & ~(v6434)) == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v6455)
  t293 = zext<?>(v6458)
  t294 = zext<?>(v6469)
  t295 = zext<?>(v6477)
  t296 = zext<?>(v6486)
  t297 = zext<?>(v6495)
  t298 = (v6487 << 0x18)
  t299 = (v6371 | v6503)
  t300 = zext<?>(v6517)
  t301 = (v6526 >> 0x30)
  t302 = (v6535 >> 0x2f)
  t303 = zext<?>(v6544)
  t304 = concat(0x0, ((v6564 == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v6568)
  t306 = concat(0x0, ((v6585 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v6593)
  t308 = zext<?>(v6601)
  t309 = zext<?>(v6609)
  t310 = concat(0x0, ((v6630 == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v6634)
  t312 = concat(0x0, (((~(v6651) & ~(v6655)) == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v6699)
  t314 = zext<?>(v6707)
  t315 = zext<?>(v6716)
  t316 = zext<?>(v6725)
  t317 = (v6510 & v6734)
  t318 = zext<?>(v6743)
  t319 = (v6744 << 0x30)
  t320 = (v6736 | v6752)
  t321 = (v6784 | v4900)
  t322 = (v6800 | v6807)
  t323 = (v6816 - v6759)
  t324 = (v6818 * v6809)
  t325 = (v6826 + v6759)
  t326 = (v6838 | v4648)
  t327 = concat(extract<63:8>(v6528), 0x0)
  t328 = (v6840 | v4728)
  t329 = (0xa4407 + (v6881 + v6883))
  t330 = concat(extract<63:8>(v6885), ((v6873 == 0) ? 0x1 : 0x0))
  t331 = concat(extract<63:8>(v6885), 0x0)
  t332 = zext<?>(v6983)
  t333 = -(v6984)
  t334 = (v7085 - v6847)
  t335 = (v7097 * v7087)
  t336 = (v6847 + v7099)
  t337 = (v7087 - v7099)
  t338 = -(v7103)
  t339 = (v7103 + v7144)
  t340 = (v7124 - v7144)
  t341 = (v7156 * v6286)
  t342 = (v7164 + v7148)
  t343 = (v7189 - v7187)
  t344 = (v7199 + v7191)
  t345 = (v7201 * v6807)
  t346 = (v7187 + v7215)
  t347 = -(v7217)
  t348 = (v7225 - v7209)
  t349 = (v7241 + v7233)
  t350 = (v7243 * v7251)
  t351 = (v7259 - v7217)
  t352 = (v7266 - v7209)
  t353 = (v7274 - v7253)
  t354 = (v7290 + v7282)
  t355 = (v7217 + v7209)
  t356 = (v7300 + v7253)
  t357 = (v7316 + v7308)
  t358 = (v7382 + v5431)
  t359 = (v7420 + v7412)
  t360 = (v7471 + v4969)
  t361 = (v7473 * v4900)
  t362 = (v7374 + v7481)
  t363 = (v7493 * v7095)
  t364 = (v7512 + v7497)
  t365 = (v7495 * v6881)
  t366 = (v7497 - v7522)
  t367 = (v6881 + v7530)
  t368 = (v7538 * v7213)
  t369 = (v7530 - v7546)
  t370 = (v7558 + v7550)
  t371 = (v7560 * v7251)
  t372 = (v7550 - v7568)
  t373 = (v7580 + v7572)
  t374 = (v7526 + v7360)
  t375 = (v7594 + v7522)
  t376 = (v7602 + v7546)
  t377 = (v7610 + v7568)
  t378 = (v7634 + v7626)
  t379 = (v7636 + v6885)
  t380 = zext<?>(v7690)
  t381 = zext<?>(v7751)
  t382 = zext<?>(v7902)
  t383 = zext<?>(v7963)
  t384 = zext<?>(v7994)
  t385 = zext<?>(v8025)
  t386 = zext<?>(v8296)
  t387 = zext<?>(v8357)
  t388 = zext<?>(v8448)
  t389 = (v8501 + v8499)
  t390 = (v8522 + v8499)
  t391 = (v8503 + 0x140003dc3)
  t392 = (v8551 + v8543)
  t393 = concat(0x0, (((~(v8628) & ~(v8632)) == 1) ? 0x1 : 0x0))
  t394 = (v8601 * v8634)
  t395 = (v8653 ^ v8651)
  t396 = (v8655 * v8651)
  t397 = (v8666 >> 0x3c)
  t398 = (v8675 >> 0x20)
  t399 = (v8677 >> (zext<64>(extract<7:0>(v8668)) & 0x3f))
  t400 = (v8693 ^ v8691)
  t401 = (v8695 * v8691)
  t402 = (v8706 >> 0x3c)
  t403 = (v8715 >> 0x20)
  t404 = (v8717 >> (zext<64>(extract<7:0>(v8708)) & 0x3f))
  t405 = (v8684 ^ v8662)
  t406 = (v8731 * v8651)
  t407 = (v8724 ^ v8702)
  t408 = (v8742 * v8691)
  t409 = (v8749 ^ v8738)
  t410 = (v8760 ^ v8753)
  t411 = (v8782 ^ v8769)
  t412 = (v8784 * v8769)
  t413 = (v8795 >> 0x3c)
  t414 = (v8804 >> 0x20)
  t415 = (v8806 >> (zext<64>(extract<7:0>(v8797)) & 0x3f))
  t416 = (v8813 ^ v8791)
  t417 = (v8820 * v8769)
  t418 = (v8827 ^ v8738)
  t419 = (v8838 ^ v8831)
  t420 = (v8840 | v8762)
  t421 = concat(0x0, ((v8859 == 1) ? 0x1 : 0x0))
  t422 = (v8865 ^ v8863)
  t423 = (v8867 * v8863)
  t424 = (v8878 >> 0x3c)
  t425 = (v8887 >> 0x20)
  t426 = (v8889 >> (zext<64>(extract<7:0>(v8880)) & 0x3f))
  t427 = (v8896 ^ v8874)
  t428 = (v8903 * v8863)
  t429 = (v8910 ^ v8738)
  t430 = concat(0x0, ((v8929 == 1) ? 0x1 : 0x0))
  t431 = zext<?>(v8935)
  t432 = zext<?>(v9163)
  t433 = zext<?>(v9166)
  t434 = concat(0xee366e3abbf1d6, (((~(v9309) & ~(v9313)) == 1) ? 0x1 : 0x0))
  t435 = (v9332 ^ v9330)
  t436 = (v9336 * v9330)
  t437 = (v9347 >> 0x3c)
  t438 = (v9356 >> 0x20)
  t439 = (v9358 >> (zext<64>(extract<7:0>(v9349)) & 0x3f))
  t440 = (v9374 ^ v9372)
  t441 = (v9376 * v9372)
  t442 = (v9387 >> 0x3c)
  t443 = (v9396 >> 0x20)
  t444 = (v9398 >> (zext<64>(extract<7:0>(v9389)) & 0x3f))
  t445 = (v9365 ^ v9343)
  t446 = (v9412 * v9330)
  t447 = (v9405 ^ v9383)
  t448 = (v9423 * v9372)
  t449 = (v9430 ^ v9419)
  t450 = (v9441 ^ v9434)
  t451 = (v9452 ^ v9450)
  t452 = (v9467 * v9450)
  t453 = (v9478 >> 0x3c)
  t454 = (v9487 >> 0x20)
  t455 = (v9489 >> (zext<64>(extract<7:0>(v9480)) & 0x3f))
  t456 = (v9496 ^ v9474)
  t457 = (v9503 * v9450)
  t458 = (v9510 ^ v9419)
  t459 = (v9521 ^ v9514)
  t460 = zext<?>(v9530)
  t461 = concat(extract<63:8>(v9531), (extract<7:0>(v8589) & (((~(v9309) & ~(v9313)) == 1) ? 0x1 : 0x0)))
  t462 = (v9523 | v9443)
  t463 = concat(extract<63:8>(v9443), ((v9545 == 1) ? 0x1 : 0x0))
  t464 = (v9454 ^ v9549)
  t465 = (v9551 * v9549)
  t466 = (v9562 >> 0x3c)
  t467 = (v9571 >> 0x20)
  t468 = (v9573 >> (zext<64>(extract<7:0>(v9564)) & 0x3f))
  t469 = (v9580 ^ v9558)
  t470 = (v9587 * v9549)
  t471 = concat(extract<63:8>(v9443), (((v9545 == 1) ? 0x1 : 0x0) & (((~(v9309) & ~(v9313)) == 1) ? 0x1 : 0x0)))
  t472 = (v9594 ^ v9419)
  t473 = concat(0x0, ((v9620 == 1) ? 0x1 : 0x0))
  t474 = zext<?>(v9627)
  t475 = zext<?>(v9630)
  t476 = zext<?>(v9650)
  t477 = (v9664 | v9651)
  t478 = (v9686 | v9688)
  t479 = (v9697 | v9666)
  t480 = (v9711 * v9704)
  t481 = (v9717 + v9713)
  t482 = (v9729 ^ v9727)
  t483 = (v9731 * v9727)
  t484 = (v9742 >> 0x3c)
  t485 = (v9751 >> 0x20)
  t486 = (v9753 >> (zext<64>(extract<7:0>(v9744)) & 0x3f))
  t487 = (v9760 ^ v9738)
  t488 = (v9719 * 0x7fff001ff000)
  t489 = (v9780 * v9778)
  t490 = (v9784 + 0x140003dc3)
  t491 = (v9767 * v9727)
  t492 = concat(v8006, v8007, v8008, v8009, v8010, v8011, v8012, v8013)
  t493 = (v9807 ^ v8738)
  t494 = (v9928 + v9903)
  t495 = (v9930 * v9782)
  t496 = (v9942 - v9938)
  t497 = (v9944 * v9684)
  t498 = (v9952 + v9938)
  t499 = (v9921 - v9956)
  t500 = (v9972 + v9964)
  t501 = (v9990 ^ v9986)
  t502 = (v9992 * v9986)
  t503 = (v10003 >> 0x3c)
  t504 = (v10012 >> 0x20)
  t505 = (v10014 >> (zext<64>(extract<7:0>(v10005)) & 0x3f))
  t506 = (v10028 - v9956)
  t507 = (v10021 ^ v9999)
  t508 = (v10046 * v9986)
  t509 = (v10053 ^ v9419)
  t510 = (v10038 * v10064)
  t511 = (v10057 - v9956)
  t512 = (v10078 - v10066)
  t513 = (v10094 + v10086)
  t514 = (v9956 + v10104)
  t515 = (v10114 + v10066)
  t516 = (v10096 * v10130)
  t517 = (v10122 + v10132)
  t518 = concat(extract<63:8>(v10153), ~(extract<7:0>(v10153)))
  t519 = (v10157 - v10159)
  t520 = concat(extract<63:8>(v9999), ((v8607 == 1) ? 0x1 : 0x0))
  t521 = concat(extract<63:8>(v10153), (~(extract<7:0>(v10153)) | ((v8607 == 1) ? 0x1 : 0x0)))
  t522 = (0x3a42e + (v10187 + v10136))
  t523 = concat(0xffeffffeff67ef, (0x1 | ((v8607 == 1) ? 0x1 : 0x0)))
  t524 = concat(0xffeffffeff67ef, ((0x1 | ((v8607 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v10153)) | ((v8607 == 1) ? 0x1 : 0x0))))
  t525 = zext<?>(v10208)
  t526 = (v10209 | v9666)
  t527 = (v10211 * v10161)
  t528 = (v10218 + v10159)
  t529 = (v10277 * v9704)
  t530 = (v10308 - v10104)
  t531 = (v10310 * v10318)
  t532 = (v10324 - v10320)
  t533 = (v10320 + v10104)
  t534 = (v10342 + v10334)
  t535 = (v10326 * v10064)
  t536 = (v10344 + v10352)
  t537 = (v10375 + v10104)
  t538 = (v10377 + v9903)
  t539 = (v10413 * v10318)
  t540 = (v10419 + v10415)
  t541 = (v10421 * v10406)
  t542 = (v10415 - v10429)
  t543 = (v10441 + v10433)
  t544 = (v10443 * v10064)
  t545 = (v10433 - v10451)
  t546 = (v10463 + v10455)
  t547 = (v10465 * v10130)
  t548 = (v10429 + v9788)
  t549 = (v10477 + v10451)
  t550 = (v10485 + v10473)
  t551 = (v10501 + v10493)
  t552 = (v10503 + v10189)
  t553 = extract<63:56>(v2048)
  t554 = extract<55:48>(v2048)
  t555 = extract<47:40>(v2048)
  t556 = extract<39:32>(v2048)
  t557 = extract<31:24>(v2048)
  t558 = extract<23:16>(v2048)
  t559 = extract<15:8>(v2048)
  t560 = extract<63:56>(v2050)
  t561 = extract<55:48>(v2050)
  t562 = extract<47:40>(v2050)
  t563 = extract<39:32>(v2050)
  t564 = extract<31:24>(v2050)
  t565 = extract<23:16>(v2050)
  t566 = extract<15:8>(v2050)
  t567 = extract<63:56>(v2054)
  t568 = extract<55:48>(v2054)
  t569 = extract<47:40>(v2054)
  t570 = extract<39:32>(v2054)
  t571 = extract<31:24>(v2054)
  t572 = extract<23:16>(v2054)
  t573 = extract<15:8>(v2054)
  t574 = extract<63:56>(v2058)
  t575 = extract<55:48>(v2058)
  t576 = extract<47:40>(v2058)
  t577 = extract<39:32>(v2058)
  t578 = extract<31:24>(v2058)
  t579 = extract<23:16>(v2058)
  t580 = extract<15:8>(v2058)
  t581 = extract<63:56>(v2056)
  t582 = extract<55:48>(v2056)
  t583 = extract<47:40>(v2056)
  t584 = extract<39:32>(v2056)
  t585 = extract<31:24>(v2056)
  t586 = extract<23:16>(v2056)
  t587 = extract<15:8>(v2056)
  t588 = extract<63:56>(v2051)
  t589 = extract<55:48>(v2051)
  t590 = extract<47:40>(v2051)
  t591 = extract<39:32>(v2051)
  t592 = extract<31:24>(v2051)
  t593 = extract<23:16>(v2051)
  t594 = extract<15:8>(v2051)
  t595 = extract<63:56>(v2053)
  t596 = extract<55:48>(v2053)
  t597 = extract<47:40>(v2053)
  t598 = extract<39:32>(v2053)
  t599 = extract<31:24>(v2053)
  t600 = extract<23:16>(v2053)
  t601 = extract<15:8>(v2053)
  t602 = extract<63:56>(v2055)
  t603 = extract<55:48>(v2055)
  t604 = extract<47:40>(v2055)
  t605 = extract<39:32>(v2055)
  t606 = extract<31:24>(v2055)
  t607 = extract<23:16>(v2055)
  t608 = extract<15:8>(v2055)
  t609 = extract<63:56>(v2057)
  t610 = extract<55:48>(v2057)
  t611 = extract<47:40>(v2057)
  t612 = extract<39:32>(v2057)
  t613 = extract<31:24>(v2057)
  t614 = extract<23:16>(v2057)
  t615 = extract<15:8>(v2057)
  t616 = extract<63:56>(v2403)
  t617 = extract<55:48>(v2403)
  t618 = extract<47:40>(v2403)
  t619 = extract<39:32>(v2403)
  t620 = extract<31:24>(v2403)
  t621 = extract<23:16>(v2403)
  t622 = extract<15:8>(v2403)
  t623 = extract<63:56>(v2059)
  t624 = extract<55:48>(v2059)
  t625 = extract<47:40>(v2059)
  t626 = extract<39:32>(v2059)
  t627 = extract<31:24>(v2059)
  t628 = extract<23:16>(v2059)
  t629 = extract<15:8>(v2059)
  t630 = extract<63:56>(v2049)
  t631 = extract<55:48>(v2049)
  t632 = extract<47:40>(v2049)
  t633 = extract<39:32>(v2049)
  t634 = extract<31:24>(v2049)
  t635 = extract<23:16>(v2049)
  t636 = extract<15:8>(v2049)
  t637 = extract<31:0>((0x8 + v2792))
  t638 = (v2796 & 0xffffff)
  t639 = extract<63:56>(v2792)
  t640 = extract<55:48>(v2792)
  t641 = extract<47:40>(v2792)
  t642 = extract<39:32>(v2792)
  t643 = extract<31:24>(v2792)
  t644 = extract<23:16>(v2792)
  t645 = extract<15:8>(v2792)
  t646 = (v2801 - 0x8)
  t647 = (extract<31:0>(v2824) + extract<31:0>(v2846))
  t648 = (v2848 & 0xffffff)
  t649 = (extract<31:0>(v2896) & extract<31:0>(v2846))
  t650 = (v2898 + extract<31:0>(v2875))
  t651 = extract<63:56>(v2931)
  t652 = extract<55:48>(v2931)
  t653 = extract<47:40>(v2931)
  t654 = extract<39:32>(v2931)
  t655 = extract<31:24>(v2931)
  t656 = extract<23:16>(v2931)
  t657 = extract<15:8>(v2931)
  t658 = extract<63:56>(v3058)
  t659 = extract<55:48>(v3058)
  t660 = extract<47:40>(v3058)
  t661 = extract<39:32>(v3058)
  t662 = extract<31:24>(v3058)
  t663 = extract<23:16>(v3058)
  t664 = extract<15:8>(v3058)
  t665 = extract<31:0>(v2961)
  t666 = extract<63:56>(v3900)
  t667 = extract<55:48>(v3900)
  t668 = extract<47:40>(v3900)
  t669 = extract<39:32>(v3900)
  t670 = extract<31:24>(v3900)
  t671 = extract<23:16>(v3900)
  t672 = extract<15:8>(v3900)
  t673 = (v3993 - v4000)
  t674 = (extract<31:0>(v4019) & extract<31:0>(v3942))
  t675 = extract<63:56>(v4066)
  t676 = extract<55:48>(v4066)
  t677 = extract<47:40>(v4066)
  t678 = extract<39:32>(v4066)
  t679 = extract<31:24>(v4065)
  t680 = extract<23:16>(v4065)
  t681 = extract<15:8>(v4065)
  t682 = extract<63:56>(v4027)
  t683 = extract<55:48>(v4027)
  t684 = extract<47:40>(v4027)
  t685 = extract<39:32>(v4027)
  t686 = extract<31:24>(v4027)
  t687 = extract<23:16>(v4027)
  t688 = extract<15:8>(v4027)
  t689 = (v4362 - v4369)
  t690 = (0x1 & ((v4289 == 1) ? 0x1 : 0x0))
  t691 = zext<?>(v4430)
  t692 = (extract<31:0>(v4388) & v4431)
  t693 = extract<63:56>(v4435)
  t694 = extract<55:48>(v4435)
  t695 = extract<47:40>(v4435)
  t696 = extract<39:32>(v4435)
  t697 = extract<31:24>(v4434)
  t698 = extract<23:16>(v4434)
  t699 = extract<15:8>(v4434)
  t700 = extract<63:56>(v4464)
  t701 = extract<55:48>(v4464)
  t702 = extract<47:40>(v4464)
  t703 = extract<39:32>(v4464)
  t704 = extract<31:24>(v4464)
  t705 = extract<23:16>(v4464)
  t706 = extract<15:8>(v4464)
  t707 = extract<63:56>(v4648)
  t708 = extract<55:48>(v4648)
  t709 = extract<47:40>(v4648)
  t710 = extract<39:32>(v4648)
  t711 = extract<31:24>(v4648)
  t712 = extract<23:16>(v4648)
  t713 = extract<15:8>(v4648)
  t714 = extract<63:56>(v4728)
  t715 = extract<55:48>(v4728)
  t716 = extract<47:40>(v4728)
  t717 = extract<39:32>(v4728)
  t718 = extract<31:24>(v4728)
  t719 = extract<23:16>(v4728)
  t720 = extract<15:8>(v4728)
  t721 = extract<63:56>(v4873)
  t722 = extract<55:48>(v4873)
  t723 = extract<47:40>(v4873)
  t724 = extract<39:32>(v4873)
  t725 = extract<31:24>(v4873)
  t726 = extract<23:16>(v4873)
  t727 = extract<15:8>(v4873)
  t728 = (((v4802 == 1) ? 0x1 : 0x0) & 0x1)
  t729 = zext<?>(v4895)
  t730 = (extract<31:0>(v4893) & v4896)
  t731 = extract<63:56>(v4900)
  t732 = extract<55:48>(v4900)
  t733 = extract<47:40>(v4900)
  t734 = extract<39:32>(v4900)
  t735 = extract<31:24>(v4899)
  t736 = extract<23:16>(v4899)
  t737 = extract<15:8>(v4899)
  t738 = extract<63:56>(v4969)
  t739 = extract<55:48>(v4969)
  t740 = extract<47:40>(v4969)
  t741 = extract<39:32>(v4969)
  t742 = extract<31:24>(v4969)
  t743 = extract<23:16>(v4969)
  t744 = extract<15:8>(v4969)
  t745 = extract<63:56>(v4569)
  t746 = extract<55:48>(v4569)
  t747 = extract<47:40>(v4569)
  t748 = extract<39:32>(v4569)
  t749 = extract<31:24>(v4569)
  t750 = extract<23:16>(v4569)
  t751 = extract<15:8>(v4569)
  t752 = (v5334 - v5341)
  t753 = extract<63:56>(v5431)
  t754 = extract<55:48>(v5431)
  t755 = extract<47:40>(v5431)
  t756 = extract<39:32>(v5431)
  t757 = extract<31:24>(v5431)
  t758 = extract<23:16>(v5431)
  t759 = extract<15:8>(v5431)
  t760 = extract<63:56>(v5526)
  t761 = extract<55:48>(v5526)
  t762 = extract<47:40>(v5526)
  t763 = extract<39:32>(v5526)
  t764 = extract<31:24>(v5526)
  t765 = extract<23:16>(v5526)
  t766 = extract<15:8>(v5526)
  t767 = extract<31:0>(v4527)
  t768 = (v5547 & 0x1fffffff)
  t769 = (v5558 & 0x4535f28)
  t770 = (v5561 + v5561)
  t771 = extract<31:0>((0x14535f28 + v4527))
  t772 = (v5578 & 0x1fffffff)
  t773 = -(v5569)
  t774 = (v5589 + extract<31:0>(v4527))
  t775 = (v5598 + 0x14535f28)
  t776 = (v5607 & 0x1fffffff)
  t777 = extract<31:0>(v5626)
  t778 = (v5633 & 0x1fffffff)
  t779 = (extract<31:0>(v5646) & 0x17b6ae91)
  t780 = (v5616 - v5581)
  t781 = (v5581 - v5550)
  t782 = ((extract<31:0>(v5626) + 0xbdb5748) + zext<?>(v5680))
  t783 = (v5686 - v5653)
  t784 = (v5697 - extract<31:0>(v5676))
  t785 = (v5706 & 0x1fffffff)
  t786 = (v5686 & 0x1fffffff)
  t787 = (v5731 - v5739)
  t788 = (v5653 + extract<31:0>(v5676))
  t789 = -(v5782)
  t790 = (v5791 & 0x1fffffff)
  t791 = (v5739 - v5636)
  t792 = extract<63:56>(v5848)
  t793 = extract<55:48>(v5848)
  t794 = extract<47:40>(v5848)
  t795 = extract<39:32>(v5848)
  t796 = extract<31:24>(v5848)
  t797 = extract<23:16>(v5848)
  t798 = extract<15:8>(v5848)
  t799 = extract<63:56>(v5874)
  t800 = extract<55:48>(v5874)
  t801 = extract<47:40>(v5874)
  t802 = extract<39:32>(v5874)
  t803 = extract<31:24>(v5874)
  t804 = extract<23:16>(v5874)
  t805 = extract<15:8>(v5874)
  t806 = (((extract<7:0>(v5749) + zext<?>(v5832)) - ((((((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0) & ((v5805 == 1) ? 0x1 : 0x0)) | (((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5758) & 0x3e))) + 0x1f)
  t807 = zext<?>(v5918)
  t808 = extract<63:56>(v6259)
  t809 = extract<55:48>(v6259)
  t810 = extract<47:40>(v6259)
  t811 = extract<39:32>(v6259)
  t812 = extract<31:24>(v6259)
  t813 = extract<23:16>(v6259)
  t814 = extract<15:8>(v6259)
  t815 = extract<63:56>(v6286)
  t816 = extract<55:48>(v6286)
  t817 = extract<47:40>(v6286)
  t818 = extract<39:32>(v6286)
  t819 = extract<31:24>(v6286)
  t820 = extract<23:16>(v6286)
  t821 = extract<15:8>(v6286)
  t822 = (v6318 & 0x21a4a2)
  t823 = (v6321 + v6321)
  t824 = extract<31:0>((v4527 + v6316))
  t825 = (v6338 & 0xffffff)
  t826 = -(v6329)
  t827 = extract<31:0>((v4527 + v6350))
  t828 = (v6358 + 0x21a4a2)
  t829 = (v6361 & 0xffffff)
  t830 = (extract<31:0>(v6389) & 0xffb3b0ca)
  t831 = (v6341 - 0x21a4a2)
  t832 = (v6370 - v6341)
  t833 = extract<31:0>((v6419 + v6380))
  t834 = (v6455 + 0xffd9d865)
  t835 = (v6458 & 0xffffff)
  t836 = (v6458 - v6396)
  t837 = (v6477 - extract<31:0>(v6436))
  t838 = (0xffffff & v6486)
  t839 = (extract<31:0>(v6380) + extract<31:0>(v6419))
  t840 = (extract<31:0>(v6537) & 0x1a47b)
  t841 = (v6517 & 0xffffff)
  t842 = (extract<31:0>(v6566) & extract<31:0>(v6419))
  t843 = (v6469 - 0xd9d865)
  t844 = (extract<31:0>(v6591) | v6568)
  t845 = (v6396 | extract<31:0>(v6436))
  t846 = -(v6601)
  t847 = (v6609 & 0xffffff)
  t848 = (extract<31:0>(v6632) & extract<31:0>(v6436))
  t849 = (v6495 - v6469)
  t850 = (extract<31:0>(v6697) | v6634)
  t851 = (v6699 + v6544)
  t852 = (v6593 + extract<31:0>(v6528))
  t853 = (v6716 - v6707)
  t854 = (v6725 + 0xffffd23d)
  t855 = extract<63:56>(v6885)
  t856 = extract<55:48>(v6885)
  t857 = extract<47:40>(v6885)
  t858 = extract<39:32>(v6885)
  t859 = extract<31:24>(v6885)
  t860 = extract<23:16>(v6885)
  t861 = extract<15:8>(v6885)
  t862 = extract<63:56>(v6308)
  t863 = extract<55:48>(v6308)
  t864 = extract<47:40>(v6308)
  t865 = extract<39:32>(v6308)
  t866 = extract<31:24>(v6308)
  t867 = extract<23:16>(v6308)
  t868 = extract<15:8>(v6308)
  t869 = extract<63:56>(v6830)
  t870 = extract<55:48>(v6830)
  t871 = extract<47:40>(v6830)
  t872 = extract<39:32>(v6830)
  t873 = extract<31:24>(v6830)
  t874 = extract<23:16>(v6830)
  t875 = extract<15:8>(v6830)
  t876 = extract<31:0>(v6981)
  t877 = extract<63:56>(v7000)
  t878 = extract<55:48>(v7000)
  t879 = extract<47:40>(v7000)
  t880 = extract<39:32>(v7000)
  t881 = extract<31:24>(v6981)
  t882 = extract<23:16>(v6981)
  t883 = extract<15:8>(v6981)
  t884 = extract<63:56>(v7168)
  t885 = extract<55:48>(v7168)
  t886 = extract<47:40>(v7168)
  t887 = extract<39:32>(v7168)
  t888 = extract<31:24>(v7168)
  t889 = extract<23:16>(v7168)
  t890 = extract<15:8>(v7168)
  t891 = extract<63:56>(v7332)
  t892 = extract<55:48>(v7332)
  t893 = extract<47:40>(v7332)
  t894 = extract<39:32>(v7332)
  t895 = extract<31:24>(v7332)
  t896 = extract<23:16>(v7332)
  t897 = extract<15:8>(v7332)
  t898 = extract<63:56>(v7485)
  t899 = extract<55:48>(v7485)
  t900 = extract<47:40>(v7485)
  t901 = extract<39:32>(v7485)
  t902 = extract<31:24>(v7485)
  t903 = extract<23:16>(v7485)
  t904 = extract<15:8>(v7485)
  t905 = concat(v7341, v7342, v7343, v7344, v7345, v7346, v7347, v7348, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t906 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7177, v7178, v7179, v7180, v7181, v7182, v7183, v7184)
  t907 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t908 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t909 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v7009, v7010, v7011, v7012, v7013, v7014, v7015, v7016)
  t910 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t911 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t912 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v6923, v6924, v6925, v6926, v6927, v6928, v6929, v6930)
  t913 = concat(v6912, v6913, v6914, v6915, v6916, v6917, v6918, v6919, v6901, v6902, v6903, v6904, v6905, v6906, v6907, v6908)
  t914 = extract<63:56>(v8503)
  t915 = extract<55:48>(v8503)
  t916 = extract<47:40>(v8503)
  t917 = extract<39:32>(v8503)
  t918 = extract<31:24>(v8503)
  t919 = extract<23:16>(v8503)
  t920 = extract<15:8>(v8503)
  t921 = extract<63:56>(v8524)
  t922 = extract<55:48>(v8524)
  t923 = extract<47:40>(v8524)
  t924 = extract<39:32>(v8524)
  t925 = extract<31:24>(v8524)
  t926 = extract<23:16>(v8524)
  t927 = extract<15:8>(v8524)
  t928 = extract<63:56>(v7660)
  t929 = extract<55:48>(v7660)
  t930 = extract<47:40>(v7660)
  t931 = extract<39:32>(v7660)
  t932 = extract<31:24>(v7660)
  t933 = extract<23:16>(v7660)
  t934 = extract<15:8>(v7660)
  t935 = (v8589 - v8603)
  t936 = ((v8607 == 1) ? 0x1 : 0x0)
  t937 = (v8589 - v8617)
  t938 = extract<63:56>(v8636)
  t939 = extract<55:48>(v8636)
  t940 = extract<47:40>(v8636)
  t941 = extract<39:32>(v8636)
  t942 = extract<31:24>(v8636)
  t943 = extract<23:16>(v8636)
  t944 = extract<15:8>(v8636)
  t945 = extract<63:56>(v8585)
  t946 = extract<55:48>(v8585)
  t947 = extract<47:40>(v8585)
  t948 = extract<39:32>(v8585)
  t949 = extract<31:24>(v8585)
  t950 = extract<23:16>(v8585)
  t951 = extract<15:8>(v8585)
  t952 = (v8914 - v8921)
  t953 = (extract<31:0>(v8933) & extract<31:0>(v8861))
  t954 = extract<63:56>(v8936)
  t955 = extract<55:48>(v8936)
  t956 = extract<47:40>(v8936)
  t957 = extract<39:32>(v8936)
  t958 = extract<31:24>(v8935)
  t959 = extract<23:16>(v8935)
  t960 = extract<15:8>(v8935)
  t961 = extract<31:0>(v8589)
  t962 = (v9163 & extract<31:0>(v8634))
  t963 = extract<63:56>(v9167)
  t964 = extract<55:48>(v9167)
  t965 = extract<47:40>(v9167)
  t966 = extract<39:32>(v9167)
  t967 = extract<31:24>(v9166)
  t968 = extract<23:16>(v9166)
  t969 = extract<15:8>(v9166)
  t970 = (v8589 - v9305)
  t971 = extract<63:56>(v8589)
  t972 = extract<55:48>(v8589)
  t973 = extract<47:40>(v8589)
  t974 = extract<39:32>(v8589)
  t975 = extract<31:24>(v8589)
  t976 = extract<23:16>(v8589)
  t977 = extract<15:8>(v8589)
  t978 = extract<63:56>(v9334)
  t979 = extract<55:48>(v9334)
  t980 = extract<47:40>(v9334)
  t981 = extract<39:32>(v9334)
  t982 = extract<31:24>(v9334)
  t983 = extract<23:16>(v9334)
  t984 = extract<15:8>(v9334)
  t985 = (v9605 - v9612)
  t986 = (((v9545 == 1) ? 0x1 : 0x0) & (((~(v9309) & ~(v9313)) == 1) ? 0x1 : 0x0))
  t987 = zext<?>(v9626)
  t988 = (extract<31:0>(v9624) & v9627)
  t989 = extract<63:56>(v9631)
  t990 = extract<55:48>(v9631)
  t991 = extract<47:40>(v9631)
  t992 = extract<39:32>(v9631)
  t993 = extract<31:24>(v9630)
  t994 = extract<23:16>(v9630)
  t995 = extract<15:8>(v9630)
  t996 = (extract<7:0>(v8589) & (((~(v9309) & ~(v9313)) == 1) ? 0x1 : 0x0))
  t997 = zext<?>(v9649)
  t998 = extract<63:56>(v9651)
  t999 = extract<55:48>(v9651)
  t1000 = extract<47:40>(v9651)
  t1001 = extract<39:32>(v9651)
  t1002 = extract<31:24>(v9650)
  t1003 = extract<23:16>(v9650)
  t1004 = extract<15:8>(v9650)
  t1005 = extract<63:56>(v9666)
  t1006 = extract<55:48>(v9666)
  t1007 = extract<47:40>(v9666)
  t1008 = extract<39:32>(v9666)
  t1009 = extract<31:24>(v9666)
  t1010 = extract<23:16>(v9666)
  t1011 = extract<15:8>(v9666)
  t1012 = extract<63:56>(v9788)
  t1013 = extract<55:48>(v9788)
  t1014 = extract<47:40>(v9788)
  t1015 = extract<39:32>(v9788)
  t1016 = extract<31:24>(v9788)
  t1017 = extract<23:16>(v9788)
  t1018 = extract<15:8>(v9788)
  t1019 = extract<63:56>(v9811)
  t1020 = extract<55:48>(v9811)
  t1021 = extract<47:40>(v9811)
  t1022 = extract<39:32>(v9811)
  t1023 = extract<31:24>(v9811)
  t1024 = extract<23:16>(v9811)
  t1025 = extract<15:8>(v9811)
  t1026 = extract<63:56>(v9837)
  t1027 = extract<55:48>(v9837)
  t1028 = extract<47:40>(v9837)
  t1029 = extract<39:32>(v9837)
  t1030 = extract<31:24>(v9837)
  t1031 = extract<23:16>(v9837)
  t1032 = extract<15:8>(v9837)
  t1033 = ((0x1 | ((v8607 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v10153)) | ((v8607 == 1) ? 0x1 : 0x0)))
  t1034 = zext<?>(v10207)
  t1035 = extract<63:56>(v10189)
  t1036 = extract<55:48>(v10189)
  t1037 = extract<47:40>(v10189)
  t1038 = extract<39:32>(v10189)
  t1039 = extract<31:24>(v10189)
  t1040 = extract<23:16>(v10189)
  t1041 = extract<15:8>(v10189)
  t1042 = extract<63:56>(v10222)
  t1043 = extract<55:48>(v10222)
  t1044 = extract<47:40>(v10222)
  t1045 = extract<39:32>(v10222)
  t1046 = extract<31:24>(v10222)
  t1047 = extract<23:16>(v10222)
  t1048 = extract<15:8>(v10222)
  t1049 = extract<63:56>(v9774)
  t1050 = extract<55:48>(v9774)
  t1051 = extract<47:40>(v9774)
  t1052 = extract<39:32>(v9774)
  t1053 = extract<31:24>(v9774)
  t1054 = extract<23:16>(v9774)
  t1055 = extract<15:8>(v9774)
  t1056 = extract<63:56>(v10289)
  t1057 = extract<55:48>(v10289)
  t1058 = extract<47:40>(v10289)
  t1059 = extract<39:32>(v10289)
  t1060 = extract<31:24>(v10289)
  t1061 = extract<23:16>(v10289)
  t1062 = extract<15:8>(v10289)
  t1063 = extract<63:56>(v10356)
  t1064 = extract<55:48>(v10356)
  t1065 = extract<47:40>(v10356)
  t1066 = extract<39:32>(v10356)
  t1067 = extract<31:24>(v10356)
  t1068 = extract<23:16>(v10356)
  t1069 = extract<15:8>(v10356)
  t1070 = extract<63:56>(v10385)
  t1071 = extract<55:48>(v10385)
  t1072 = extract<47:40>(v10385)
  t1073 = extract<39:32>(v10385)
  t1074 = extract<31:24>(v10385)
  t1075 = extract<23:16>(v10385)
  t1076 = extract<15:8>(v10385)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402247c9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411f5fd5: mov rbp, rsp
    rbp = v2770;

    // 0x1411f5fdf: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1411f5fe7: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1411f5fef: lea r8d, [rcx + 8]
    r8 = t1;

    // 0x1411f5ff8: and r8d, eax
    r8 = t2;

    // 0x1411f5ffb: mov rax, rcx
    rax = v2792;

    // 0x1411f5ffe: mov rsi, rcx
    rsi = v2792;

    // 0x1411f6008: shr rax, 0x18
    rax = t3;

    // 0x1411f6012: setb cl
    rcx = t4;

    // 0x1411f6015: add eax, ecx
    rax = t5;

    // 0x1411f6017: mov rdx, rax
    rdx = v2849;

    // 0x1411f601a: shl rdx, 0x18
    rdx = t6;

    // 0x1411f601e: or r8, rdx
    r8 = t7;

    // 0x1411f6021: mov rdx, rsi
    rdx = v2811;

    // 0x1411f6024: shr rdx, 0x30
    rdx = t8;

    // 0x1411f602f: sete sil
    rsi = t9;

    // 0x1411f6033: and esi, ecx
    rsi = t10;

    // 0x1411f6035: add esi, edx
    rsi = t11;

    // 0x1411f6037: shl rsi, 0x30
    rsi = t12;

    // 0x1411f6045: and r8, rax
    r8 = t13;

    // 0x1411f6048: or r8, rsi
    r8 = t14;

    // 0x1411f6059: mov rdx, rdi
    rdx = v2794;

    // 0x1411f605f: setb r15b
    r15 = t15;

    // 0x1411f609b: mov r14, rdx
    r14 = v2951;

    // 0x1411f60a9: mov rdx, rsi
    rdx = v3024;

    // 0x1411f60ac: or rdx, rdi
    rdx = v2984;

    // 0x1411f60b6: mov rsi, rcx
    rsi = v3046;

    // 0x1411f60b9: sub rsi, r8
    rsi = t16;

    // 0x1411f60bc: imul rsi, rdx
    rsi = v3050;

    // 0x1411f60ee: imul r8, rax
    r8 = v3101;

    // 0x1411f6105: mov r10, r8
    r10 = v3113;

    // 0x1411f6115: imul rsi, rdi
    rsi = v3142;

    // 0x1411f612d: mov r11, r8
    r11 = v3171;

    // 0x1411f6130: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1411f613b: mov r8, rcx
    r8 = v3177;

    // 0x1411f615f: add r10, r9
    r10 = v3221;

    // 0x1411f6190: imul r9, rax
    r9 = v3291;

    // 0x1411f61a4: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1411f61d9: imul r10, rdi
    r10 = v3351;

    // 0x1411f61f4: mov rsi, rcx
    rsi = v3177;

    // 0x1411f6207: mov ebx, r15d
    rbx = t17;

    // 0x1411f620a: or bl, r11b
    rbx = t18;

    // 0x1411f6217: add r9, r8
    r9 = v3453;

    // 0x1411f622b: mov r8, rcx
    r8 = v3177;

    // 0x1411f6245: add r10, r9
    r10 = v3513;

    // 0x1411f625c: mov r8, rcx
    r8 = v3177;

    // 0x1411f6276: add r10, r9
    r10 = v3573;

    // 0x1411f62a4: mov rbx, r8
    rbx = v3631;

    // 0x1411f62a7: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1411f62b6: mov r10, rsi
    r10 = v3641;

    // 0x1411f62b9: xor r10, rdx
    r10 = t19;

    // 0x1411f62bc: imul r10, rdx
    r10 = t20;

    // 0x1411f62c0: mov rcx, r10
    rcx = v3654;

    // 0x1411f62c3: shr rcx, 0x3c
    rcx = t21;

    // 0x1411f62c7: mov r8, r10
    r8 = v3654;

    // 0x1411f62ca: shr r8, 0x20
    r8 = t22;

    // 0x1411f62ce: shr r8, cl
    r8 = t23;

    // 0x1411f62d1: add rbx, r9
    rbx = v3639;

    // 0x1411f62db: xor r8, r10
    r8 = t24;

    // 0x1411f62de: imul r8, rdx
    r8 = t25;

    // 0x1411f62ec: mov r9, rsi
    r9 = v3641;

    // 0x1411f62ef: xor r9, rdx
    r9 = t26;

    // 0x1411f62f2: imul r9, rdx
    r9 = t27;

    // 0x1411f62f6: mov rcx, r9
    rcx = v3724;

    // 0x1411f62f9: shr rcx, 0x3c
    rcx = t28;

    // 0x1411f62fd: mov r10, r9
    r10 = v3724;

    // 0x1411f6300: shr r10, 0x20
    r10 = t29;

    // 0x1411f6304: shr r10, cl
    r10 = t30;

    // 0x1411f6307: xor r10, r9
    r10 = t31;

    // 0x1411f630a: mov r15, r10
    r15 = v3753;

    // 0x1411f6317: mov rbx, rsi
    rbx = v3641;

    // 0x1411f631a: xor rbx, r10
    rbx = t32;

    // 0x1411f631d: imul rbx, r10
    rbx = t33;

    // 0x1411f6321: mov rcx, rbx
    rcx = v3773;

    // 0x1411f6324: shr rcx, 0x3c
    rcx = t34;

    // 0x1411f6328: mov r9, rbx
    r9 = v3773;

    // 0x1411f632b: shr r9, 0x20
    r9 = t35;

    // 0x1411f632f: shr r9, cl
    r9 = t36;

    // 0x1411f6332: imul r15, rdx
    r15 = t37;

    // 0x1411f6336: xor r9, rbx
    r9 = t38;

    // 0x1411f6339: imul r9, r10
    r9 = t39;

    // 0x1411f633d: xor r9, r8
    r9 = t40;

    // 0x1411f634a: mov r10, rsi
    r10 = v3641;

    // 0x1411f634d: xor r10, rdx
    r10 = t41;

    // 0x1411f6350: imul r10, rdx
    r10 = t42;

    // 0x1411f6354: mov rcx, r10
    rcx = v3835;

    // 0x1411f6357: shr rcx, 0x3c
    rcx = t43;

    // 0x1411f635b: mov rbx, r10
    rbx = v3835;

    // 0x1411f635e: shr rbx, 0x20
    rbx = t44;

    // 0x1411f6362: shr rbx, cl
    rbx = t45;

    // 0x1411f636f: xor rcx, r9
    rcx = t46;

    // 0x1411f6372: xor rbx, r10
    rbx = t47;

    // 0x1411f6375: imul rbx, rdx
    rbx = t48;

    // 0x1411f6379: xor rbx, r8
    rbx = t49;

    // 0x1411f6386: xor r10, rbx
    r10 = t50;

    // 0x1411f6389: xor r15, r8
    r15 = t51;

    // 0x1411f639d: add rdx, r15
    rdx = t52;

    // 0x1411f63a3: or r10, rcx
    r10 = t53;

    // 0x1411f63a6: sete r9b
    r9 = t54;

    // 0x1411f63b4: xor rsi, r10
    rsi = t55;

    // 0x1411f63b7: imul rsi, r10
    rsi = t56;

    // 0x1411f63bb: mov rcx, rsi
    rcx = v3953;

    // 0x1411f63be: shr rcx, 0x3c
    rcx = t57;

    // 0x1411f63c2: mov rbx, rsi
    rbx = v3953;

    // 0x1411f63c5: shr rbx, 0x20
    rbx = t58;

    // 0x1411f63c9: shr rbx, cl
    rbx = t59;

    // 0x1411f63cc: xor rbx, rsi
    rbx = t60;

    // 0x1411f63cf: imul rbx, r10
    rbx = t61;

    // 0x1411f63d3: xor rbx, r8
    rbx = t62;

    // 0x1411f63e5: sete sil
    rsi = t63;

    // 0x1411f63e9: mov rbx, rsi
    rbx = v4017;

    // 0x1411f63ec: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1411f63fe: mov r10, rcx
    r10 = v4021;

    // 0x1411f6401: mov r13, rcx
    r13 = v4021;

    // 0x1411f6404: xor r10, rsi
    r10 = t64;

    // 0x1411f6407: imul r10, rsi
    r10 = t65;

    // 0x1411f640b: mov rcx, r10
    rcx = v4036;

    // 0x1411f640e: shr rcx, 0x3c
    rcx = t66;

    // 0x1411f6412: mov r8, r10
    r8 = v4036;

    // 0x1411f6415: shr r8, 0x20
    r8 = t67;

    // 0x1411f6419: shr r8, cl
    r8 = t68;

    // 0x1411f641c: and ebx, r9d
    rbx = t69;

    // 0x1411f641f: mov r15, rbx
    r15 = v4066;

    // 0x1411f6426: xor r8, r10
    r8 = t70;

    // 0x1411f6429: imul r8, rsi
    r8 = t71;

    // 0x1411f6437: mov r10, r13
    r10 = v4027;

    // 0x1411f643a: xor r10, r9
    r10 = t72;

    // 0x1411f643d: imul r10, r9
    r10 = t73;

    // 0x1411f6441: mov rcx, r10
    rcx = v4108;

    // 0x1411f6444: shr rcx, 0x3c
    rcx = t74;

    // 0x1411f6448: mov rsi, r10
    rsi = v4108;

    // 0x1411f644b: shr rsi, 0x20
    rsi = t75;

    // 0x1411f644f: shr rsi, cl
    rsi = t76;

    // 0x1411f6452: xor rsi, r10
    rsi = t77;

    // 0x1411f6455: imul rsi, r9
    rsi = t78;

    // 0x1411f6459: xor r8, rsi
    r8 = t79;

    // 0x1411f6466: mov r10, r13
    r10 = v4027;

    // 0x1411f6469: xor r10, r9
    r10 = t80;

    // 0x1411f646c: imul r10, r9
    r10 = t81;

    // 0x1411f6470: mov rcx, r10
    rcx = v4166;

    // 0x1411f6473: shr rcx, 0x3c
    rcx = t82;

    // 0x1411f6477: mov rbx, r10
    rbx = v4166;

    // 0x1411f647a: shr rbx, 0x20
    rbx = t83;

    // 0x1411f647e: shr rbx, cl
    rbx = t84;

    // 0x1411f648b: xor rcx, r8
    rcx = t85;

    // 0x1411f648e: xor rbx, r10
    rbx = t86;

    // 0x1411f6491: imul rbx, r9
    rbx = t87;

    // 0x1411f6495: xor rbx, rsi
    rbx = t88;

    // 0x1411f64a2: xor r8, rbx
    r8 = t89;

    // 0x1411f64a5: imul rdx, r15
    rdx = t90;

    // 0x1411f64b5: mov r15, r14
    r15 = v3022;

    // 0x1411f64c9: sub r9, rdx
    r9 = t91;

    // 0x1411f64cc: imul r9, r10
    r9 = v4272;

    // 0x1411f64d0: or r8, rcx
    r8 = t92;

    // 0x1411f64d3: sete bl
    rbx = t93;

    // 0x1411f64e0: mov r10, r13
    r10 = v4027;

    // 0x1411f64ea: xor r10, r8
    r10 = t94;

    // 0x1411f64ed: imul r10, r8
    r10 = t95;

    // 0x1411f64f1: mov rcx, r10
    rcx = v4315;

    // 0x1411f64f4: shr rcx, 0x3c
    rcx = t96;

    // 0x1411f64f8: mov r14, r10
    r14 = v4315;

    // 0x1411f64fb: shr r14, 0x20
    r14 = t97;

    // 0x1411f64ff: shr r14, cl
    r14 = t98;

    // 0x1411f6502: xor r14, r10
    r14 = t99;

    // 0x1411f6505: imul r14, r8
    r14 = t100;

    // 0x1411f6509: and al, bl
    rax = t101;

    // 0x1411f650b: xor r14, rsi
    r14 = t102;

    // 0x1411f651e: sete r8b
    r8 = t103;

    // 0x1411f6522: mov rbx, r8
    rbx = v4386;

    // 0x1411f652f: mov r10, r13
    r10 = v4027;

    // 0x1411f6532: xor r10, r8
    r10 = t104;

    // 0x1411f6535: imul r10, r8
    r10 = t105;

    // 0x1411f6539: mov rcx, r10
    rcx = v4401;

    // 0x1411f653c: shr rcx, 0x3c
    rcx = t106;

    // 0x1411f6540: mov r14, r10
    r14 = v4401;

    // 0x1411f6543: shr r14, 0x20
    r14 = t107;

    // 0x1411f6547: shr r14, cl
    r14 = t108;

    // 0x1411f654a: movzx eax, al
    rax = t109;

    // 0x1411f654d: and ebx, eax
    rbx = t110;

    // 0x1411f6553: xor r14, r10
    r14 = t111;

    // 0x1411f6556: imul r14, r8
    r14 = t112;

    // 0x1411f655a: xor r14, rsi
    r14 = t113;

    // 0x1411f6564: add r9, rdx
    r9 = t114;

    // 0x1411f6567: mov rax, r14
    rax = v4464;

    // 0x1411f656a: sub rax, r9
    rax = t115;

    // 0x1411f6577: add r11, rax
    r11 = t116;

    // 0x1411f657a: imul r11, rbx
    r11 = t117;

    // 0x1411f657e: mov rbx, r12
    rbx = v2673;

    // 0x1411f6585: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x1411f6597: mov rdx, r14
    rdx = v4527;

    // 0x1411f659a: xor rdx, rax
    rdx = t118;

    // 0x1411f659d: imul rdx, rax
    rdx = t119;

    // 0x1411f65a1: mov rcx, rdx
    rcx = v4540;

    // 0x1411f65a4: shr rcx, 0x3c
    rcx = t120;

    // 0x1411f65a8: mov r8, rdx
    r8 = v4540;

    // 0x1411f65ab: shr r8, 0x20
    r8 = t121;

    // 0x1411f65af: shr r8, cl
    r8 = t122;

    // 0x1411f65b2: add r11, r9
    r11 = t123;

    // 0x1411f65b5: xor r8, rdx
    r8 = t124;

    // 0x1411f65b8: imul r8, rax
    r8 = t125;

    // 0x1411f65c6: mov rdx, r14
    rdx = v4527;

    // 0x1411f65c9: xor rdx, rax
    rdx = t126;

    // 0x1411f65cc: imul rdx, rax
    rdx = t127;

    // 0x1411f65d0: mov rcx, rdx
    rcx = v4599;

    // 0x1411f65d3: shr rcx, 0x3c
    rcx = t128;

    // 0x1411f65d7: mov r9, rdx
    r9 = v4599;

    // 0x1411f65da: shr r9, 0x20
    r9 = t129;

    // 0x1411f65de: shr r9, cl
    r9 = t130;

    // 0x1411f65e1: xor r9, rdx
    r9 = t131;

    // 0x1411f65e4: imul r9, rax
    r9 = t132;

    // 0x1411f65e8: xor r9, r8
    r9 = t133;

    // 0x1411f65f5: xor rax, r9
    rax = t134;

    // 0x1411f65f8: mov r10, rax
    r10 = v4648;

    // 0x1411f660c: mov rdx, r14
    rdx = v4527;

    // 0x1411f660f: xor rdx, rax
    rdx = t135;

    // 0x1411f6612: imul rdx, rax
    rdx = t136;

    // 0x1411f6616: mov rcx, rdx
    rcx = v4679;

    // 0x1411f6619: shr rcx, 0x3c
    rcx = t137;

    // 0x1411f661d: mov r9, rdx
    r9 = v4679;

    // 0x1411f6620: shr r9, 0x20
    r9 = t138;

    // 0x1411f6624: shr r9, cl
    r9 = t139;

    // 0x1411f6627: xor r9, rdx
    r9 = t140;

    // 0x1411f662a: imul r9, rax
    r9 = t141;

    // 0x1411f662e: xor r9, r8
    r9 = t142;

    // 0x1411f663b: xor rdx, r9
    rdx = t143;

    // 0x1411f6647: mov r13, r15
    r13 = v4250;

    // 0x1411f665e: sub rax, r11
    rax = t144;

    // 0x1411f6668: imul rax, rcx
    rax = v4770;

    // 0x1411f666c: mov rcx, r10
    rcx = v4655;

    // 0x1411f666f: or rcx, rdx
    rcx = t145;

    // 0x1411f6672: sete dl
    rdx = t146;

    // 0x1411f6675: and dl, dil
    rdx = t147;

    // 0x1411f6682: mov r9, r14
    r9 = v4527;

    // 0x1411f6685: xor r9, rdi
    r9 = t148;

    // 0x1411f6688: imul r9, rdi
    r9 = t149;

    // 0x1411f668c: mov rcx, r9
    rcx = v4824;

    // 0x1411f668f: shr rcx, 0x3c
    rcx = t150;

    // 0x1411f6693: mov r10, r9
    r10 = v4824;

    // 0x1411f6696: shr r10, 0x20
    r10 = t151;

    // 0x1411f669a: shr r10, cl
    r10 = t152;

    // 0x1411f669d: xor r10, r9
    r10 = t153;

    // 0x1411f66a0: imul r10, rdi
    r10 = t154;

    // 0x1411f66a4: xor r10, r8
    r10 = t155;

    // 0x1411f66b1: xor rcx, r10
    rcx = t156;

    // 0x1411f66c1: sete r12b
    r12 = t157;

    // 0x1411f66c5: movzx ecx, dl
    rcx = t158;

    // 0x1411f66c8: and r12d, ecx
    r12 = t159;

    // 0x1411f66d9: mov rdi, r14
    rdi = v4527;

    // 0x1411f66dc: xor rdi, rdx
    rdi = t160;

    // 0x1411f66df: imul rdi, rdx
    rdi = t161;

    // 0x1411f66e3: mov rcx, rdi
    rcx = v4929;

    // 0x1411f66e6: shr rcx, 0x3c
    rcx = t162;

    // 0x1411f66ea: mov r9, rdi
    r9 = v4929;

    // 0x1411f66ed: shr r9, 0x20
    r9 = t163;

    // 0x1411f66f1: shr r9, cl
    r9 = t164;

    // 0x1411f66f4: xor r9, rdi
    r9 = t165;

    // 0x1411f66f7: imul r9, rdx
    r9 = t166;

    // 0x1411f66fb: xor r9, r8
    r9 = t167;

    // 0x1411f6705: mov rdx, r9
    rdx = v4969;

    // 0x1411f6708: sub rdx, r11
    rdx = t168;

    // 0x1411f670f: sub rdx, rax
    rdx = t169;

    // 0x1411f6712: mov rdi, qword ptr [rbx + 0xe8]
    rdi = v2051;

    // 0x1411f6723: mov rbx, rdi
    rbx = v5016;

    // 0x1411f6726: xor rbx, r9
    rbx = t170;

    // 0x1411f6729: imul rbx, r9
    rbx = t171;

    // 0x1411f672d: mov rcx, rbx
    rcx = v5029;

    // 0x1411f6730: shr rcx, 0x3c
    rcx = t172;

    // 0x1411f6734: mov r10, rbx
    r10 = v5029;

    // 0x1411f6737: shr r10, 0x20
    r10 = t173;

    // 0x1411f673b: shr r10, cl
    r10 = t174;

    // 0x1411f6748: add r8, rdx
    r8 = t175;

    // 0x1411f674b: xor r10, rbx
    r10 = t176;

    // 0x1411f674e: imul r10, r9
    r10 = t177;

    // 0x1411f675c: mov rbx, rdi
    rbx = v5016;

    // 0x1411f675f: xor rbx, rdx
    rbx = t178;

    // 0x1411f6762: imul rbx, rdx
    rbx = t179;

    // 0x1411f6766: mov rcx, rbx
    rcx = v5090;

    // 0x1411f6769: shr rcx, 0x3c
    rcx = t180;

    // 0x1411f676d: mov r9, rbx
    r9 = v5090;

    // 0x1411f6770: shr r9, 0x20
    r9 = t181;

    // 0x1411f6774: shr r9, cl
    r9 = t182;

    // 0x1411f6777: xor r9, rbx
    r9 = t183;

    // 0x1411f677a: imul r9, rdx
    r9 = t184;

    // 0x1411f677e: xor r10, r9
    r10 = t185;

    // 0x1411f678b: xor rdx, r10
    rdx = t186;

    // 0x1411f6798: mov rbx, rdi
    rbx = v5016;

    // 0x1411f679b: xor rbx, r10
    rbx = t187;

    // 0x1411f679e: imul rbx, r10
    rbx = t188;

    // 0x1411f67a2: mov rcx, rbx
    rcx = v5157;

    // 0x1411f67a5: shr rcx, 0x3c
    rcx = t189;

    // 0x1411f67a9: mov r15, rbx
    r15 = v5157;

    // 0x1411f67ac: shr r15, 0x20
    r15 = t190;

    // 0x1411f67b0: shr r15, cl
    r15 = t191;

    // 0x1411f67b3: xor r15, rbx
    r15 = t192;

    // 0x1411f67b6: imul r15, r10
    r15 = t193;

    // 0x1411f67ba: xor r15, r9
    r15 = t194;

    // 0x1411f67c7: xor rcx, r15
    rcx = t195;

    // 0x1411f67ca: imul r8, r12
    r8 = t196;

    // 0x1411f67d1: mov r13, qword ptr [rbp - 0x18]
    r13 = v3173;

    // 0x1411f67d8: lea rsi, [rax + r8]
    rsi = t197;

    // 0x1411f67dc: add rsi, r11
    rsi = t198;

    // 0x1411f67e9: sub r10, rsi
    r10 = t199;

    // 0x1411f67f8: or rcx, rdx
    rcx = t200;

    // 0x1411f67fb: sete dl
    rdx = t201;

    // 0x1411f6808: mov r15, rdi
    r15 = v5016;

    // 0x1411f680b: xor r15, rbx
    r15 = t202;

    // 0x1411f680e: imul r15, rbx
    r15 = t203;

    // 0x1411f6812: mov rcx, r15
    rcx = v5285;

    // 0x1411f6815: shr rcx, 0x3c
    rcx = t204;

    // 0x1411f6819: mov r11, qword ptr [rbp - 0x50]
    r11 = v2673;

    // 0x1411f681d: mov r12, r15
    r12 = v5285;

    // 0x1411f6820: shr r12, 0x20
    r12 = t205;

    // 0x1411f6824: shr r12, cl
    r12 = t206;

    // 0x1411f6827: and dl, r13b
    rdx = t207;

    // 0x1411f682a: xor r12, r15
    r12 = t208;

    // 0x1411f682d: imul r12, rbx
    r12 = t209;

    // 0x1411f6831: xor r12, r9
    r12 = t210;

    // 0x1411f6843: sete bl
    rbx = t211;

    // 0x1411f6846: mov r15, rbx
    r15 = v5358;

    // 0x1411f6853: xor rdi, rbx
    rdi = t212;

    // 0x1411f6856: imul rdi, rbx
    rdi = t213;

    // 0x1411f685a: mov rcx, rdi
    rcx = v5371;

    // 0x1411f685d: shr rcx, 0x3c
    rcx = t214;

    // 0x1411f6861: mov r12, rdi
    r12 = v5371;

    // 0x1411f6864: shr r12, 0x20
    r12 = t215;

    // 0x1411f6868: shr r12, cl
    r12 = t216;

    // 0x1411f6875: xor r12, rdi
    r12 = t217;

    // 0x1411f6878: imul r12, rbx
    r12 = t218;

    // 0x1411f687c: xor r12, r9
    r12 = t219;

    // 0x1411f6886: mov rcx, r12
    rcx = v5431;

    // 0x1411f6889: sub rcx, qword ptr [rbp - 0x28]
    rcx = t220;

    // 0x1411f688d: sub rcx, rax
    rcx = t221;

    // 0x1411f6890: sub rcx, r8
    rcx = t222;

    // 0x1411f6893: sub rcx, r10
    rcx = v5467;

    // 0x1411f68a0: add rax, rcx
    rax = t223;

    // 0x1411f68a3: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x1411f68aa: add rsi, rcx
    rsi = t224;

    // 0x1411f68ad: add rsi, r10
    rsi = v5506;

    // 0x1411f68b4: add rsi, rax
    rsi = v5514;

    // 0x1411f68c3: mov ebx, r14d
    rbx = t225;

    // 0x1411f68c6: and ebx, esi
    rbx = t226;

    // 0x1411f68c8: mov eax, r14d
    rax = t227;

    // 0x1411f68cb: and eax, 0x4535f28
    rax = t228;

    // 0x1411f68d0: add eax, eax
    rax = t229;

    // 0x1411f68d2: lea r9d, [r14 + 0x14535f28]
    r9 = t230;

    // 0x1411f68d9: and r9d, esi
    r9 = t231;

    // 0x1411f68dc: neg eax
    rax = t232;

    // 0x1411f68de: add eax, r14d
    rax = t233;

    // 0x1411f68e1: add eax, 0x14535f28
    rax = t234;

    // 0x1411f68e6: and eax, esi
    rax = t235;

    // 0x1411f68e8: mov rcx, r14
    rcx = v4527;

    // 0x1411f68eb: shr rcx, 0x1d
    rcx = t236;

    // 0x1411f68ef: mov r8d, ecx
    r8 = t237;

    // 0x1411f68f2: and r8d, esi
    r8 = t238;

    // 0x1411f68f5: mov rdx, r14
    rdx = v4527;

    // 0x1411f68f8: shr rdx, 0x1c
    rdx = t239;

    // 0x1411f68fc: and edx, 0x17b6ae91
    rdx = t240;

    // 0x1411f6907: seta dil
    rdi = t241;

    // 0x1411f690e: adc ecx, 0xbdb5748
    rcx = t242;

    // 0x1411f6914: mov r9d, ecx
    r9 = t242;

    // 0x1411f6917: sub r9d, edx
    r9 = t243;

    // 0x1411f691a: sub r9d, edi
    r9 = t244;

    // 0x1411f691d: mov r10d, r9d
    r10 = t244;

    // 0x1411f6920: shl r9, 0x1d
    r9 = t245;

    // 0x1411f6924: or rax, r9
    rax = t246;

    // 0x1411f6927: and r10d, esi
    r10 = t247;

    // 0x1411f692a: and ecx, esi
    rcx = t248;

    // 0x1411f692c: mov rbx, r14
    rbx = v4527;

    // 0x1411f692f: shr rbx, 0x3a
    rbx = t249;

    // 0x1411f6933: mov rsi, r14
    rsi = v4527;

    // 0x1411f6936: shr rsi, 0x39
    rsi = t250;

    // 0x1411f693a: and sil, 0x3e
    rsi = t251;

    // 0x1411f6941: seta r9b
    r9 = t252;

    // 0x1411f6945: add edx, edi
    rdx = t253;

    // 0x1411f6947: neg edx
    rdx = t254;

    // 0x1411f694f: sete dl
    rdx = t255;

    // 0x1411f6952: and dil, dl
    rdi = t256;

    // 0x1411f6955: or dil, r9b
    rdi = t257;

    // 0x1411f6958: or dil, sil
    rdi = t258;

    // 0x1411f695e: adc bl, 0
    rbx = t259;

    // 0x1411f6961: mov r10, qword ptr [r11 + 8]
    r10 = v2048;

    // 0x1411f6965: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x1411f6970: mov rcx, qword ptr [r11 + 0xf0]
    rcx = v2406;

    // 0x1411f697e: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x1411f698c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3058;

    // 0x1411f6990: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2931;

    // 0x1411f6998: sub bl, dil
    rbx = t260;

    // 0x1411f69a5: and r9, rax
    r9 = t261;

    // 0x1411f69a8: add bl, 0x1f
    rbx = t262;

    // 0x1411f69ab: movzx eax, bl
    rax = t263;

    // 0x1411f69ae: shl rax, 0x3a
    rax = t264;

    // 0x1411f69b2: or r9, rax
    r9 = t265;

    // 0x1411f69b5: sub r10, r9
    r10 = t266;

    // 0x1411f69b8: mov rax, r10
    rax = v5936;

    // 0x1411f69bb: imul rax, qword ptr [rbp - 0x68]
    rax = t267;

    // 0x1411f69ff: mov r11, r8
    r11 = v6053;

    // 0x1411f6a06: or rdi, r11
    rdi = v6063;

    // 0x1411f6a4c: or rdi, r8
    rdi = v6168;

    // 0x1411f6a4f: sub rdi, r9
    rdi = t268;

    // 0x1411f6a52: lea rdx, [rax + r9]
    rdx = t269;

    // 0x1411f6a56: sub rdi, rax
    rdi = t270;

    // 0x1411f6a59: sub r10, rax
    r10 = t271;

    // 0x1411f6a5c: imul rdi, qword ptr [rbp - 0x70]
    rdi = v6201;

    // 0x1411f6a61: add rdx, rdi
    rdx = t272;

    // 0x1411f6a64: sub r10, rdi
    r10 = t273;

    // 0x1411f6a67: mov rax, qword ptr [rbp - 0x18]
    rax = v5402;

    // 0x1411f6a6b: or rax, qword ptr [rbp - 0x58]
    rax = v5248;

    // 0x1411f6a73: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4778;

    // 0x1411f6a77: or rcx, qword ptr [rbp - 0x48]
    rcx = t274;

    // 0x1411f6a7f: mov rsi, rax
    rsi = v6239;

    // 0x1411f6a82: or rsi, rcx
    rsi = v6259;

    // 0x1411f6a85: or rsi, qword ptr [rbp - 0x60]
    rsi = t275;

    // 0x1411f6a8d: imul r10, rsi
    r10 = t276;

    // 0x1411f6a91: add r10, rdx
    r10 = t277;

    // 0x1411f6a99: mov eax, r14d
    rax = t278;

    // 0x1411f6a9c: and eax, edx
    rax = t279;

    // 0x1411f6a9e: add eax, eax
    rax = t280;

    // 0x1411f6aa0: lea ebx, [r14 + rdx]
    rbx = t281;

    // 0x1411f6aa4: and ebx, r12d
    rbx = t282;

    // 0x1411f6aa7: neg eax
    rax = t283;

    // 0x1411f6aa9: lea r13d, [r14 + rax]
    r13 = t284;

    // 0x1411f6aad: add r13d, 0x21a4a2
    r13 = t285;

    // 0x1411f6ab4: and r13d, r12d
    r13 = t286;

    // 0x1411f6ab7: mov rax, r14
    rax = v4527;

    // 0x1411f6aba: shr rax, 0x18
    rax = t287;

    // 0x1411f6abe: mov r11, r14
    r11 = v4527;

    // 0x1411f6ac1: shr r11, 0x17
    r11 = t288;

    // 0x1411f6ac5: and r11d, 0xffb3b0ca
    r11 = t289;

    // 0x1411f6ad1: setb r15b
    r15 = t290;

    // 0x1411f6ada: seta dil
    rdi = t291;

    // 0x1411f6ae8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3244;

    // 0x1411f6aec: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3389;

    // 0x1411f6af7: lea edx, [r15 + rax]
    rdx = t292;

    // 0x1411f6afb: add edx, 0xffd9d865
    rdx = t293;

    // 0x1411f6b01: mov r9d, edx
    r9 = t293;

    // 0x1411f6b04: and r9d, r12d
    r9 = t294;

    // 0x1411f6b07: sub edx, r11d
    rdx = t295;

    // 0x1411f6b0a: sub edx, edi
    rdx = t296;

    // 0x1411f6b0c: and r12d, edx
    r12 = t297;

    // 0x1411f6b0f: shl rdx, 0x18
    rdx = t298;

    // 0x1411f6b13: or r13, rdx
    r13 = t299;

    // 0x1411f6b16: add eax, r15d
    rax = t300;

    // 0x1411f6b19: mov rdx, r14
    rdx = v4527;

    // 0x1411f6b1c: shr rdx, 0x30
    rdx = t301;

    // 0x1411f6b20: mov rbx, r14
    rbx = v4527;

    // 0x1411f6b23: shr rbx, 0x2f
    rbx = t302;

    // 0x1411f6b27: and ebx, 0x1a47b
    rbx = t303;

    // 0x1411f6b34: sete cl
    rcx = t304;

    // 0x1411f6b37: and ecx, r15d
    rcx = t305;

    // 0x1411f6b43: setb al
    rax = t306;

    // 0x1411f6b46: or eax, ecx
    rax = t307;

    // 0x1411f6b48: or r11d, edi
    r11 = t308;

    // 0x1411f6b4b: neg r11d
    r11 = t309;

    // 0x1411f6b57: sete cl
    rcx = t310;

    // 0x1411f6b5a: and ecx, edi
    rcx = t311;

    // 0x1411f6b6c: mov r8, qword ptr [rbp - 0x40]
    r8 = v3461;

    // 0x1411f6b82: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3521;

    // 0x1411f6b9b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3581;

    // 0x1411f6ba6: seta r11b
    r11 = t312;

    // 0x1411f6baa: or r11d, ecx
    r11 = t313;

    // 0x1411f6bad: add r11d, ebx
    r11 = t314;

    // 0x1411f6bb0: add eax, edx
    rax = t315;

    // 0x1411f6bb2: sub eax, r11d
    rax = t316;

    // 0x1411f6bbf: and r13, rcx
    r13 = t317;

    // 0x1411f6bc2: add eax, 0xffffd23d
    rax = t318;

    // 0x1411f6bc7: shl rax, 0x30
    rax = t319;

    // 0x1411f6bcb: or r13, rax
    r13 = t320;

    // 0x1411f6bd9: or rax, qword ptr [rbp - 0x110]
    rax = v3024;

    // 0x1411f6be0: or rax, qword ptr [rbp - 0x20]
    rax = v4778;

    // 0x1411f6be4: or rax, qword ptr [rbp - 0x48]
    rax = t321;

    // 0x1411f6be8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6239;

    // 0x1411f6bec: or rax, rsi
    rax = v6791;

    // 0x1411f6bef: mov r15, qword ptr [rbp - 0x60]
    r15 = v4435;

    // 0x1411f6bf3: or rax, r15
    rax = t322;

    // 0x1411f6bf6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5848;

    // 0x1411f6bfd: sub rdi, r13
    rdi = t323;

    // 0x1411f6c00: imul rdi, rax
    rdi = t324;

    // 0x1411f6c04: add rdi, r13
    rdi = t325;

    // 0x1411f6c07: mov rax, qword ptr [rbp - 0xb8]
    rax = v4873;

    // 0x1411f6c0e: or rax, qword ptr [rbp - 0xc0]
    rax = t326;

    // 0x1411f6c15: mov r9, qword ptr [rbp - 0x120]
    r9 = v2792;

    // 0x1411f6c1c: mov rbx, r9
    rbx = v6847;

    // 0x1411f6c1f: sub rbx, r8
    rbx = v6849;

    // 0x1411f6c22: mov dl, byte ptr [rbp - 2]
    rdx = t327;

    // 0x1411f6c28: or rax, qword ptr [rbp - 0xc8]
    rax = t328;

    // 0x1411f6c39: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3683;

    // 0x1411f6c4e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5526;

    // 0x1411f6c55: lea rcx, [r13 + rcx + 0xa4407]
    rcx = t329;

    // 0x1411f6c61: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1411f6c73: setne cl
    rcx = t330;

    // 0x1411f6c76: or cl, dl
    rcx = t330;

    // 0x1411f6c78: and cl, r11b
    rcx = t331;

    // 0x1411f6c7e: or rcx, rsi
    rcx = v6798;

    // 0x1411f6c85: add rbx, r8
    rbx = v6695;

    // 0x1411f6c90: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5874;

    // 0x1411f6c97: mov esi, edx
    rsi = t332;

    // 0x1411f6c99: mov r8, qword ptr [rbp - 0x98]
    r8 = v5861;

    // 0x1411f6ca0: sub r8, rsi
    r8 = t333;

    // 0x1411f6ca7: add r8, rsi
    r8 = v6984;

    // 0x1411f6cb2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6661;

    // 0x1411f6cb6: sub rdx, rsi
    rdx = v6981;

    // 0x1411f6cbd: add rdx, rsi
    rdx = v7019;

    // 0x1411f6cc8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6678;

    // 0x1411f6ccc: sub r14, rdx
    r14 = v4527;

    // 0x1411f6cd3: add r14, rdx
    r14 = v7052;

    // 0x1411f6cde: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4027;

    // 0x1411f6ce5: sub rdx, r9
    rdx = t334;

    // 0x1411f6ce8: mov r11, qword ptr [rbp - 0x68]
    r11 = v4066;

    // 0x1411f6cec: mov rsi, r11
    rsi = v7095;

    // 0x1411f6cef: imul rsi, rdx
    rsi = t335;

    // 0x1411f6cf3: add r9, rsi
    r9 = t336;

    // 0x1411f6cf6: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4250;

    // 0x1411f6d01: mov r10, qword ptr [rbp - 0x30]
    r10 = v5891;

    // 0x1411f6d08: sub rdx, rsi
    rdx = t337;

    // 0x1411f6d0b: mov rsi, r10
    rsi = v7117;

    // 0x1411f6d0e: sub rsi, r9
    rsi = t338;

    // 0x1411f6d11: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4252;

    // 0x1411f6d15: imul rsi, rbx
    rsi = v7134;

    // 0x1411f6d19: add r9, rsi
    r9 = t339;

    // 0x1411f6d1c: sub rdx, rsi
    rdx = t340;

    // 0x1411f6d1f: imul rdx, qword ptr [rbp - 0x78]
    rdx = t341;

    // 0x1411f6d24: add rdx, r9
    rdx = t342;

    // 0x1411f6d2f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3900;

    // 0x1411f6d36: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4464;

    // 0x1411f6d3d: sub rsi, rdx
    rsi = t343;

    // 0x1411f6d4a: add rcx, rsi
    rcx = t344;

    // 0x1411f6d4d: imul rcx, r15
    rcx = t345;

    // 0x1411f6d51: mov r10, r15
    r10 = v6807;

    // 0x1411f6d54: mov r14, qword ptr [rbp - 0x28]
    r14 = v5493;

    // 0x1411f6d58: add rdx, r14
    rdx = t346;

    // 0x1411f6d5b: sub rax, rdx
    rax = t347;

    // 0x1411f6d5e: sub rax, rcx
    rax = t348;

    // 0x1411f6d6b: add rsi, rax
    rsi = t349;

    // 0x1411f6d6e: mov r15, qword ptr [rbp - 0x80]
    r15 = v6259;

    // 0x1411f6d72: imul rsi, r15
    rsi = t350;

    // 0x1411f6d83: sub rax, rdx
    rax = t351;

    // 0x1411f6d86: sub rax, rcx
    rax = t352;

    // 0x1411f6d89: sub rax, rsi
    rax = t353;

    // 0x1411f6d96: add rdi, rax
    rdi = t354;

    // 0x1411f6d99: add rdx, rcx
    rdx = t355;

    // 0x1411f6d9c: add rdx, rsi
    rdx = t356;

    // 0x1411f6da9: add rax, rdx
    rax = t357;

    // 0x1411f6dac: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6239;

    // 0x1411f6db4: add rax, rdi
    rax = v7318;

    // 0x1411f6dcc: mov r9, qword ptr [rbp - 0x118]
    r9 = v3320;

    // 0x1411f6dd3: mov rsi, r14
    rsi = v7215;

    // 0x1411f6dfb: add rsi, qword ptr [rbp - 0xb0]
    rsi = t358;

    // 0x1411f6e02: sub rsi, rdi
    rsi = v7404;

    // 0x1411f6e0f: add r8, rsi
    r8 = t359;

    // 0x1411f6e17: add rdi, rax
    rdi = v7353;

    // 0x1411f6e27: add rax, r8
    rax = v7444;

    // 0x1411f6e3c: add rax, qword ptr [rbp - 0xd0]
    rax = t360;

    // 0x1411f6e43: imul rax, qword ptr [rbp - 0x48]
    rax = t361;

    // 0x1411f6e48: add rcx, rax
    rcx = t362;

    // 0x1411f6e55: mov rax, r11
    rax = v7095;

    // 0x1411f6e58: imul rsi, r11
    rsi = t363;

    // 0x1411f6e6e: add rcx, rsi
    rcx = t364;

    // 0x1411f6e71: imul rcx, rbx
    rcx = v7514;

    // 0x1411f6e75: imul rax, r13
    rax = t365;

    // 0x1411f6e79: sub rsi, rcx
    rsi = t366;

    // 0x1411f6e7c: add r13, rsi
    r13 = t367;

    // 0x1411f6e7f: imul r13, r10
    r13 = t368;

    // 0x1411f6e83: sub rsi, r13
    rsi = t369;

    // 0x1411f6e90: add rdi, rsi
    rdi = t370;

    // 0x1411f6e93: imul rdi, r15
    rdi = t371;

    // 0x1411f6e97: sub rsi, rdi
    rsi = t372;

    // 0x1411f6ea4: add r8, rsi
    r8 = t373;

    // 0x1411f6eab: add rax, r9
    rax = t374;

    // 0x1411f6eae: add rax, rcx
    rax = t375;

    // 0x1411f6eb1: add rax, r13
    rax = t376;

    // 0x1411f6eb4: add rax, rdi
    rax = t377;

    // 0x1411f6eb7: add rax, r8
    rax = v7618;

    // 0x1411f6ec4: add rcx, rax
    rcx = t378;

    // 0x1411f6ec7: add rcx, qword ptr [rbp - 0x20]
    rcx = t379;

    // 0x1411f6ed2: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7452;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7485;

    // 0x14038d65a: mov rsp, r12
    rsp = v6898;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t380;
    zmm0 = t381;
    zmm0 = t382;
    zmm0 = t383;
    zmm0 = t384;
    zmm0 = t385;
    zmm0 = t386;
    zmm0 = t387;
    zmm0 = t388;

    // 0x14038d691: mov r12, rsp
    r12 = v8471;

    // 0x1417101ba: mov rax, qword ptr [r12]
    rax = v6885;

    // 0x1417101c8: add rcx, rax
    rcx = t389;

    // 0x1417101d9: add rdx, rax
    rdx = t390;

    // 0x1417101e4: add rcx, qword ptr [r12 + 0xc0]
    rcx = t391;

    // 0x1417101f6: add rax, rcx
    rax = t392;

    // 0x1415033cd: mov rbp, rsp
    rbp = v8563;

    // 0x1415033d7: mov r8, qword ptr [r12 + 0x30]
    r8 = v6830;

    // 0x1415033e4: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v8524;

    // 0x1415033f3: sub rax, rbx
    rax = v8591;

    // 0x1415033f6: mov rsi, rax
    rsi = v8593;

    // 0x141503419: seta al
    rax = t393;

    // 0x14150341c: imul rsi, rax
    rsi = t394;

    // 0x14150342e: mov rsi, r8
    rsi = v8585;

    // 0x141503431: xor rsi, rdx
    rsi = t395;

    // 0x141503434: imul rsi, rdx
    rsi = t396;

    // 0x141503438: mov rcx, rsi
    rcx = v8662;

    // 0x14150343b: shr rcx, 0x3c
    rcx = t397;

    // 0x14150343f: mov r14, rsi
    r14 = v8662;

    // 0x141503442: shr r14, 0x20
    r14 = t398;

    // 0x141503446: shr r14, cl
    r14 = t399;

    // 0x141503453: mov r10, r8
    r10 = v8585;

    // 0x141503456: xor r10, r9
    r10 = t400;

    // 0x141503459: imul r10, r9
    r10 = t401;

    // 0x14150345d: mov rcx, r10
    rcx = v8702;

    // 0x141503460: shr rcx, 0x3c
    rcx = t402;

    // 0x141503464: mov r11, r10
    r11 = v8702;

    // 0x141503467: shr r11, 0x20
    r11 = t403;

    // 0x14150346b: shr r11, cl
    r11 = t404;

    // 0x14150346e: xor r14, rsi
    r14 = t405;

    // 0x141503471: imul r14, rdx
    r14 = t406;

    // 0x141503475: xor r11, r10
    r11 = t407;

    // 0x141503478: imul r11, r9
    r11 = t408;

    // 0x14150347c: xor r11, r14
    r11 = t409;

    // 0x141503489: xor rsi, r11
    rsi = t410;

    // 0x14150349a: mov r9, r8
    r9 = v8585;

    // 0x14150349d: xor r9, rdx
    r9 = t411;

    // 0x1415034a0: imul r9, rdx
    r9 = t412;

    // 0x1415034a4: mov rcx, r9
    rcx = v8791;

    // 0x1415034a7: shr rcx, 0x3c
    rcx = t413;

    // 0x1415034ab: mov r10, r9
    r10 = v8791;

    // 0x1415034ae: shr r10, 0x20
    r10 = t414;

    // 0x1415034b2: shr r10, cl
    r10 = t415;

    // 0x1415034b5: xor r10, r9
    r10 = t416;

    // 0x1415034b8: imul r10, rdx
    r10 = t417;

    // 0x1415034bc: xor r10, r14
    r10 = t418;

    // 0x1415034c9: xor rcx, r10
    rcx = t419;

    // 0x1415034ce: or rcx, rsi
    rcx = t420;

    // 0x1415034d1: sete dl
    rdx = t421;

    // 0x1415034de: mov r9, r8
    r9 = v8585;

    // 0x1415034e1: xor r9, rsi
    r9 = t422;

    // 0x1415034e4: imul r9, rsi
    r9 = t423;

    // 0x1415034e8: mov rcx, r9
    rcx = v8874;

    // 0x1415034eb: shr rcx, 0x3c
    rcx = t424;

    // 0x1415034ef: mov r10, r9
    r10 = v8874;

    // 0x1415034f2: shr r10, 0x20
    r10 = t425;

    // 0x1415034f6: shr r10, cl
    r10 = t426;

    // 0x1415034f9: xor r10, r9
    r10 = t427;

    // 0x1415034fc: imul r10, rsi
    r10 = t428;

    // 0x141503500: xor r10, r14
    r10 = t429;

    // 0x141503515: sete cl
    rcx = t430;

    // 0x141503518: and ecx, edx
    rcx = t431;

    // 0x141503528: mov rsi, rbx
    rsi = v8587;

    // 0x14150352b: xor rsi, rdx
    rsi = v8954;

    // 0x141503532: mov rcx, rsi
    rcx = v8965;

    // 0x141503539: mov r13, rsi
    r13 = v8965;

    // 0x141503550: mov r10, rbx
    r10 = v8587;

    // 0x141503553: xor r10, r9
    r10 = v9001;

    // 0x14150355a: mov rcx, r10
    rcx = v9012;

    // 0x141503561: mov rsi, r10
    rsi = v9012;

    // 0x141503583: mov r9, rbx
    r9 = v8587;

    // 0x141503586: xor r9, rdx
    r9 = v9063;

    // 0x14150358d: mov rcx, r9
    rcx = v9074;

    // 0x141503594: mov r10, r9
    r10 = v9074;

    // 0x1415035ab: mov rsi, rcx
    rsi = v9105;

    // 0x1415035d0: mov ecx, edi
    rcx = t432;

    // 0x1415035d2: and ecx, eax
    rcx = t433;

    // 0x1415035d8: mov rcx, rsi
    rcx = v9112;

    // 0x1415035eb: mov r9, rbx
    r9 = v8587;

    // 0x1415035ee: xor r9, rsi
    r9 = v9196;

    // 0x1415035f5: mov rcx, r9
    rcx = v9207;

    // 0x1415035fc: mov r10, r9
    r10 = v9207;

    // 0x141503645: seta al
    rax = t434;

    // 0x141503648: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141503657: mov r10, rcx
    r10 = v9328;

    // 0x14150365a: mov r8, rcx
    r8 = v9328;

    // 0x14150365d: xor r10, rsi
    r10 = t435;

    // 0x141503660: imul r10, rsi
    r10 = t436;

    // 0x141503664: mov rcx, r10
    rcx = v9343;

    // 0x141503667: shr rcx, 0x3c
    rcx = t437;

    // 0x14150366b: mov rdx, r10
    rdx = v9343;

    // 0x14150366e: shr rdx, 0x20
    rdx = t438;

    // 0x141503672: shr rdx, cl
    rdx = t439;

    // 0x14150367f: mov r9, r8
    r9 = v9334;

    // 0x141503682: xor r9, r11
    r9 = t440;

    // 0x141503685: imul r9, r11
    r9 = t441;

    // 0x141503689: mov rcx, r9
    rcx = v9383;

    // 0x14150368c: shr rcx, 0x3c
    rcx = t442;

    // 0x141503690: mov r15, r9
    r15 = v9383;

    // 0x141503693: shr r15, 0x20
    r15 = t443;

    // 0x141503697: shr r15, cl
    r15 = t444;

    // 0x14150369a: xor rdx, r10
    rdx = t445;

    // 0x14150369d: imul rdx, rsi
    rdx = t446;

    // 0x1415036a1: xor r15, r9
    r15 = t447;

    // 0x1415036a4: imul r15, r11
    r15 = t448;

    // 0x1415036a8: xor r15, rdx
    r15 = t449;

    // 0x1415036b5: xor r9, r15
    r9 = t450;

    // 0x1415036c2: mov r10, r8
    r10 = v9334;

    // 0x1415036c5: mov r15, r8
    r15 = v9334;

    // 0x1415036cc: xor r10, rsi
    r10 = t451;

    // 0x1415036cf: imul r10, rsi
    r10 = t452;

    // 0x1415036d3: mov rcx, r10
    rcx = v9474;

    // 0x1415036d6: shr rcx, 0x3c
    rcx = t453;

    // 0x1415036da: mov r11, r10
    r11 = v9474;

    // 0x1415036dd: shr r11, 0x20
    r11 = t454;

    // 0x1415036e1: shr r11, cl
    r11 = t455;

    // 0x1415036e4: xor r11, r10
    r11 = t456;

    // 0x1415036e7: imul r11, rsi
    r11 = t457;

    // 0x1415036eb: xor r11, rdx
    r11 = t458;

    // 0x1415036f8: xor rcx, r11
    rcx = t459;

    // 0x1415036fb: mov esi, edi
    rsi = t460;

    // 0x1415036fd: and sil, al
    rsi = t461;

    // 0x141503700: or rcx, r9
    rcx = t462;

    // 0x141503703: sete r9b
    r9 = t463;

    // 0x141503711: xor r15, r10
    r15 = t464;

    // 0x141503714: imul r15, r10
    r15 = t465;

    // 0x141503718: mov rcx, r15
    rcx = v9558;

    // 0x14150371b: shr rcx, 0x3c
    rcx = t466;

    // 0x14150371f: mov r11, r15
    r11 = v9558;

    // 0x141503722: shr r11, 0x20
    r11 = t467;

    // 0x141503726: shr r11, cl
    r11 = t468;

    // 0x141503729: xor r11, r15
    r11 = t469;

    // 0x14150372c: imul r11, r10
    r11 = t470;

    // 0x141503730: and r9b, al
    r9 = t471;

    // 0x141503733: xor r11, rdx
    r11 = t472;

    // 0x141503748: sete dil
    rdi = t473;

    // 0x14150374c: movzx ecx, r9b
    rcx = t474;

    // 0x141503750: and edi, ecx
    rdi = t475;

    // 0x141503756: movzx eax, sil
    rax = t476;

    // 0x14150375e: mov rcx, rdi
    rcx = v9631;

    // 0x141503761: or rcx, rax
    rcx = t477;

    // 0x141503768: mov r8, qword ptr [rbp - 0x28]
    r8 = v9167;

    // 0x14150376c: mov rsi, r8
    rsi = v9684;

    // 0x14150376f: mov rax, qword ptr [rbp - 0x30]
    rax = v8936;

    // 0x141503773: or rsi, rax
    rsi = t478;

    // 0x141503776: or rsi, qword ptr [rbp - 0x20]
    rsi = v9690;

    // 0x14150377a: or rsi, rcx
    rsi = t479;

    // 0x141503787: imul rcx, rsi
    rcx = t480;

    // 0x141503795: add r15, rcx
    r15 = t481;

    // 0x1415037a2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8585;

    // 0x1415037a6: xor rdi, r9
    rdi = t482;

    // 0x1415037a9: imul rdi, r9
    rdi = t483;

    // 0x1415037ad: mov rcx, rdi
    rcx = v9738;

    // 0x1415037b0: shr rcx, 0x3c
    rcx = t484;

    // 0x1415037b4: mov r10, rdi
    r10 = v9738;

    // 0x1415037b7: shr r10, 0x20
    r10 = t485;

    // 0x1415037bb: shr r10, cl
    r10 = t486;

    // 0x1415037be: xor r10, rdi
    r10 = t487;

    // 0x1415037c1: imul r15, qword ptr [r12 + 0xa8]
    r15 = t488;

    // 0x1415037d4: mov rcx, rax
    rcx = v9688;

    // 0x1415037d7: mov r11, rax
    r11 = v9688;

    // 0x1415037da: imul rcx, rdi
    rcx = t489;

    // 0x1415037de: add rcx, qword ptr [r12 + 0xc0]
    rcx = t490;

    // 0x1415037ea: imul r10, r9
    r10 = t491;

    // 0x1415037ee: mov rax, qword ptr [r12]
    rax = v8503;

    // 0x1415037f6: mov rax, qword ptr [r12 + 0xf0]
    rax = t492;

    // 0x141503802: mov rax, qword ptr [r12 + 0x198]
    rax = v7332;

    // 0x14150380e: mov rax, qword ptr [rbp - 0x18]
    rax = v8636;

    // 0x141503823: xor rbx, r9
    rbx = v9865;

    // 0x14150382a: mov rcx, rbx
    rcx = v9874;

    // 0x141503831: mov rdi, rbx
    rdi = v9874;

    // 0x14150383b: xor r10, r14
    r10 = t493;

    // 0x141503852: add rcx, r10
    rcx = t494;

    // 0x141503855: imul rcx, r11
    rcx = t495;

    // 0x141503863: sub r9, rcx
    r9 = t496;

    // 0x141503866: imul r9, r8
    r9 = t497;

    // 0x14150386a: add r9, rcx
    r9 = t498;

    // 0x14150386d: sub rdi, r9
    rdi = t499;

    // 0x14150387a: add r8, rdi
    r8 = t500;

    // 0x14150388c: mov r11, qword ptr [rbp - 0x50]
    r11 = v9334;

    // 0x141503890: mov rbx, r11
    rbx = v9988;

    // 0x141503893: xor rbx, rdi
    rbx = t501;

    // 0x141503896: imul rbx, rdi
    rbx = t502;

    // 0x14150389a: mov rcx, rbx
    rcx = v9999;

    // 0x14150389d: shr rcx, 0x3c
    rcx = t503;

    // 0x1415038a1: mov r13, rbx
    r13 = v9999;

    // 0x1415038a4: shr r13, 0x20
    r13 = t504;

    // 0x1415038a8: shr r13, cl
    r13 = t505;

    // 0x1415038b5: sub rax, r9
    rax = t506;

    // 0x1415038b8: sub rax, r8
    rax = v10030;

    // 0x1415038bb: xor r13, rbx
    r13 = t507;

    // 0x1415038be: imul r13, rdi
    r13 = t508;

    // 0x1415038c2: xor r13, rdx
    r13 = t509;

    // 0x1415038c5: mov r14, qword ptr [rbp - 0x48]
    r14 = v9651;

    // 0x1415038c9: imul rax, r14
    rax = t510;

    // 0x1415038cd: sub r13, r9
    r13 = t511;

    // 0x1415038d0: sub r13, r8
    r13 = v10070;

    // 0x1415038d3: sub r13, rax
    r13 = t512;

    // 0x1415038e0: add rcx, r13
    rcx = t513;

    // 0x1415038e3: mov r13, qword ptr [rbp - 0x38]
    r13 = v9811;

    // 0x1415038e7: add r9, r13
    r9 = t514;

    // 0x1415038ea: add r9, r8
    r9 = v10106;

    // 0x1415038ed: add r9, rax
    r9 = t515;

    // 0x1415038f0: mov r8, qword ptr [rbp - 0x60]
    r8 = v9631;

    // 0x1415038f4: imul rcx, r8
    rcx = t516;

    // 0x1415038f8: add r9, rcx
    r9 = t517;

    // 0x1415038fb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9263;

    // 0x141503903: mov rax, qword ptr [rbp - 0x70]
    rax = v8589;

    // 0x141503907: not al
    rax = t518;

    // 0x141503909: mov rdi, r11
    rdi = v9988;

    // 0x14150390c: mov r11, qword ptr [rbp - 0x40]
    r11 = v9837;

    // 0x141503910: sub rdi, r11
    rdi = t519;

    // 0x141503913: mov bl, byte ptr [rbp - 1]
    rbx = t520;

    // 0x141503916: or al, bl
    rax = t521;

    // 0x141503918: mov rdx, rax
    rdx = v10171;

    // 0x14150392c: lea rax, [rax + r9 + 0x3a42e]
    rax = t522;

    // 0x141503937: or cl, bl
    rcx = t523;

    // 0x141503939: and cl, dl
    rcx = t524;

    // 0x14150393b: movzx ecx, cl
    rcx = t525;

    // 0x14150393e: or rcx, qword ptr [rbp - 0x68]
    rcx = t526;

    // 0x141503942: imul rcx, rdi
    rcx = t527;

    // 0x141503946: add rcx, r11
    rcx = t528;

    // 0x141503964: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9852;

    // 0x14150397a: add rdx, qword ptr [rbp - 0x58]
    rdx = v9824;

    // 0x14150397e: imul rdx, rsi
    rdx = t529;

    // 0x141503982: add rdx, rcx
    rdx = v10285;

    // 0x141503997: sub rcx, r13
    rcx = t530;

    // 0x14150399a: mov r9, qword ptr [rbp - 0x30]
    r9 = v8936;

    // 0x14150399e: imul rcx, r9
    rcx = t531;

    // 0x1415039ac: sub rdx, rcx
    rdx = t532;

    // 0x1415039af: add rcx, r13
    rcx = t533;

    // 0x1415039bc: add rsi, rcx
    rsi = t534;

    // 0x1415039bf: imul rdx, r14
    rdx = t535;

    // 0x1415039c3: add rsi, rdx
    rsi = t536;

    // 0x1415039d8: add rcx, r13
    rcx = t537;

    // 0x1415039db: add rcx, r10
    rcx = t538;

    // 0x1415039e6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9287;

    // 0x1415039ea: or rsi, qword ptr [rbp - 0x28]
    rsi = v9167;

    // 0x1415039f8: imul rcx, r9
    rcx = t539;

    // 0x141503a06: add rdx, rcx
    rdx = t540;

    // 0x141503a09: imul rdx, rsi
    rdx = t541;

    // 0x141503a0d: sub rcx, rdx
    rcx = t542;

    // 0x141503a1a: add rsi, rcx
    rsi = t543;

    // 0x141503a1d: imul rsi, r14
    rsi = t544;

    // 0x141503a21: sub rcx, rsi
    rcx = t545;

    // 0x141503a2e: add rdi, rcx
    rdi = t546;

    // 0x141503a31: imul rdi, r8
    rdi = t547;

    // 0x141503a35: add rdx, qword ptr [rbp - 0x10]
    rdx = t548;

    // 0x141503a39: add rdx, rsi
    rdx = t549;

    // 0x141503a3c: add rdx, rdi
    rdx = t550;

    // 0x141503a49: add rcx, rdx
    rcx = t551;

    // 0x141503a4c: add rcx, rax
    rcx = t552;

    // 0x141503a56: pop rbp
    rbp = v7660;

    // 0x14047185a: mov rsp, r12
    rsp = v8480;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6308;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6830;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10222;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10289;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7168;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047186a: ret
    rsp = 0x7fff001ff070;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t553;
    *(uint8_t*)0x7fff001fee4e = t554;
    *(uint8_t*)0x7fff001fee4d = t555;
    *(uint8_t*)0x7fff001fee4c = t556;
    *(uint8_t*)0x7fff001fee4b = t557;
    *(uint8_t*)0x7fff001fee4a = t558;
    *(uint8_t*)0x7fff001fee49 = t559;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t560;
    *(uint8_t*)0x7fff001fee76 = t561;
    *(uint8_t*)0x7fff001fee75 = t562;
    *(uint8_t*)0x7fff001fee74 = t563;
    *(uint8_t*)0x7fff001fee73 = t564;
    *(uint8_t*)0x7fff001fee72 = t565;
    *(uint8_t*)0x7fff001fee71 = t566;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t567;
    *(uint8_t*)0x7fff001fee96 = t568;
    *(uint8_t*)0x7fff001fee95 = t569;
    *(uint8_t*)0x7fff001fee94 = t570;
    *(uint8_t*)0x7fff001fee93 = t571;
    *(uint8_t*)0x7fff001fee92 = t572;
    *(uint8_t*)0x7fff001fee91 = t573;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t574;
    *(uint8_t*)0x7fff001feece = t575;
    *(uint8_t*)0x7fff001feecd = t576;
    *(uint8_t*)0x7fff001feecc = t577;
    *(uint8_t*)0x7fff001feecb = t578;
    *(uint8_t*)0x7fff001feeca = t579;
    *(uint8_t*)0x7fff001feec9 = t580;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t581;
    *(uint8_t*)0x7fff001fee26 = t582;
    *(uint8_t*)0x7fff001fee25 = t583;
    *(uint8_t*)0x7fff001fee24 = t584;
    *(uint8_t*)0x7fff001fee23 = t585;
    *(uint8_t*)0x7fff001fee22 = t586;
    *(uint8_t*)0x7fff001fee21 = t587;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t588;
    *(uint8_t*)0x7fff001fef2e = t589;
    *(uint8_t*)0x7fff001fef2d = t590;
    *(uint8_t*)0x7fff001fef2c = t591;
    *(uint8_t*)0x7fff001fef2b = t592;
    *(uint8_t*)0x7fff001fef2a = t593;
    *(uint8_t*)0x7fff001fef29 = t594;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t595;
    *(uint8_t*)0x7fff001fef3e = t596;
    *(uint8_t*)0x7fff001fef3d = t597;
    *(uint8_t*)0x7fff001fef3c = t598;
    *(uint8_t*)0x7fff001fef3b = t599;
    *(uint8_t*)0x7fff001fef3a = t600;
    *(uint8_t*)0x7fff001fef39 = t601;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t602;
    *(uint8_t*)0x7fff001fef46 = t603;
    *(uint8_t*)0x7fff001fef45 = t604;
    *(uint8_t*)0x7fff001fef44 = t605;
    *(uint8_t*)0x7fff001fef43 = t606;
    *(uint8_t*)0x7fff001fef42 = t607;
    *(uint8_t*)0x7fff001fef41 = t608;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t609;
    *(uint8_t*)0x7fff001fef66 = t610;
    *(uint8_t*)0x7fff001fef65 = t611;
    *(uint8_t*)0x7fff001fef64 = t612;
    *(uint8_t*)0x7fff001fef63 = t613;
    *(uint8_t*)0x7fff001fef62 = t614;
    *(uint8_t*)0x7fff001fef61 = t615;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t616;
    *(uint8_t*)0x7fff001fef96 = t617;
    *(uint8_t*)0x7fff001fef95 = t618;
    *(uint8_t*)0x7fff001fef94 = t619;
    *(uint8_t*)0x7fff001fef93 = t620;
    *(uint8_t*)0x7fff001fef92 = t621;
    *(uint8_t*)0x7fff001fef91 = t622;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t623;
    *(uint8_t*)0x7fff001fef9e = t624;
    *(uint8_t*)0x7fff001fef9d = t625;
    *(uint8_t*)0x7fff001fef9c = t626;
    *(uint8_t*)0x7fff001fef9b = t627;
    *(uint8_t*)0x7fff001fef9a = t628;
    *(uint8_t*)0x7fff001fef99 = t629;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t630;
    *(uint8_t*)0x7fff001fefb6 = t631;
    *(uint8_t*)0x7fff001fefb5 = t632;
    *(uint8_t*)0x7fff001fefb4 = t633;
    *(uint8_t*)0x7fff001fefb3 = t634;
    *(uint8_t*)0x7fff001fefb2 = t635;
    *(uint8_t*)0x7fff001fefb1 = t636;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140496c8e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402247da: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402247eb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411f5fd4: push rbp
    *(uint8_t*)0x7fff001fee37 = t609;
    *(uint8_t*)0x7fff001fee36 = t610;
    *(uint8_t*)0x7fff001fee35 = t611;
    *(uint8_t*)0x7fff001fee34 = t612;
    *(uint8_t*)0x7fff001fee33 = t613;
    *(uint8_t*)0x7fff001fee32 = t614;
    *(uint8_t*)0x7fff001fee31 = t615;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411f5fef: lea r8d, [rcx + 8]
    *(bytes<0>*)<sym> = t637;

    // 0x1411f5ff8: and r8d, eax
    *(bytes<0>*)<sym> = t638;

    // 0x1411f6001: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t639;
    *(uint8_t*)0x7fff001fed16 = t640;
    *(uint8_t*)0x7fff001fed15 = t641;
    *(uint8_t*)0x7fff001fed14 = t642;
    *(uint8_t*)0x7fff001fed13 = t643;
    *(uint8_t*)0x7fff001fed12 = t644;
    *(uint8_t*)0x7fff001fed11 = t645;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x1411f600e: cmp r8d, 8
    *(bytes<0>*)<sym> = t646;

    // 0x1411f6015: add eax, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x1411f602a: test eax, 0xffffff
    *(bytes<0>*)<sym> = t648;

    // 0x1411f6033: and esi, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x1411f6035: add esi, edx
    *(bytes<0>*)<sym> = t650;

    // 0x1411f604b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t651;
    *(uint8_t*)0x7fff001fee06 = t652;
    *(uint8_t*)0x7fff001fee05 = t653;
    *(uint8_t*)0x7fff001fee04 = t654;
    *(uint8_t*)0x7fff001fee03 = t655;
    *(uint8_t*)0x7fff001fee02 = t656;
    *(uint8_t*)0x7fff001fee01 = t657;
    *(uint64_t*)0x7fff001fee00 = v2931;

    // 0x1411f605c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x15b7d67fe505a2a1;

    // 0x1411f6073: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x15b7d67fe505a2a2;

    // 0x1411f6086: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x47d0ff93bda76f8e;

    // 0x1411f6098: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x47d0ff93bda76f8d;

    // 0x1411f60a2: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3024;

    // 0x1411f60c0: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t658;
    *(uint8_t*)0x7fff001fee26 = t659;
    *(uint8_t*)0x7fff001fee25 = t660;
    *(uint8_t*)0x7fff001fee24 = t661;
    *(uint8_t*)0x7fff001fee23 = t662;
    *(uint8_t*)0x7fff001fee22 = t663;
    *(uint8_t*)0x7fff001fee21 = t664;
    *(uint64_t*)0x7fff001fee20 = v3058;

    // 0x1411f6126: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd7e4cd8577a4639c;

    // 0x1411f615b: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3173;

    // 0x1411f6162: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3244;

    // 0x1411f61ac: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3320;

    // 0x1411f61e0: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3389;

    // 0x1411f6207: mov ebx, r15d
    *(bytes<0>*)<sym> = t665;

    // 0x1411f621a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3461;

    // 0x1411f6248: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x25;
    *(uint8_t*)0x7fff001fed3e = 0x1c;
    *(uint8_t*)0x7fff001fed3d = 0x4;
    *(uint8_t*)0x7fff001fed3c = 0x2e;
    *(uint8_t*)0x7fff001fed3b = 0xb8;
    *(uint8_t*)0x7fff001fed3a = 0xc3;
    *(uint8_t*)0x7fff001fed39 = 0x4b;
    *(uint64_t*)0x7fff001fed38 = v3521;

    // 0x1411f6279: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x2f;
    *(uint8_t*)0x7fff001fed46 = 0x22;
    *(uint8_t*)0x7fff001fed45 = 0x1a;
    *(uint8_t*)0x7fff001fed44 = 0x75;
    *(uint8_t*)0x7fff001fed43 = 0x4e;
    *(uint8_t*)0x7fff001fed42 = 0x21;
    *(uint8_t*)0x7fff001fed41 = 0xe;
    *(uint64_t*)0x7fff001fed40 = v3581;

    // 0x1411f62d4: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x24;
    *(uint8_t*)0x7fff001fed2e = 0x5d;
    *(uint8_t*)0x7fff001fed2d = 0xdd;
    *(uint8_t*)0x7fff001fed2c = 0x73;
    *(uint8_t*)0x7fff001fed2b = 0xfd;
    *(uint8_t*)0x7fff001fed2a = 0xc;
    *(uint8_t*)0x7fff001fed29 = 0xef;
    *(uint64_t*)0x7fff001fed28 = v3683;

    // 0x1411f638c: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t666;
    *(uint8_t*)0x7fff001fed36 = t667;
    *(uint8_t*)0x7fff001fed35 = t668;
    *(uint8_t*)0x7fff001fed34 = t669;
    *(uint8_t*)0x7fff001fed33 = t670;
    *(uint8_t*)0x7fff001fed32 = t671;
    *(uint8_t*)0x7fff001fed31 = t672;
    *(uint64_t*)0x7fff001fed30 = v3900;

    // 0x1411f63e2: cmp rbx, rcx
    *(bytes<0>*)<sym> = t673;

    // 0x1411f641c: and ebx, r9d
    *(bytes<0>*)<sym> = t674;

    // 0x1411f6422: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t675;
    *(uint8_t*)0x7fff001fedce = t676;
    *(uint8_t*)0x7fff001fedcd = t677;
    *(uint8_t*)0x7fff001fedcc = t678;
    *(uint8_t*)0x7fff001fedcb = t679;
    *(uint8_t*)0x7fff001fedca = t680;
    *(uint8_t*)0x7fff001fedc9 = t681;
    *(uint64_t*)0x7fff001fedc8 = v4066;

    // 0x1411f64bb: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4252;

    // 0x1411f64e3: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t682;
    *(uint8_t*)0x7fff001fed5e = t683;
    *(uint8_t*)0x7fff001fed5d = t684;
    *(uint8_t*)0x7fff001fed5c = t685;
    *(uint8_t*)0x7fff001fed5b = t686;
    *(uint8_t*)0x7fff001fed5a = t687;
    *(uint8_t*)0x7fff001fed59 = t688;
    *(uint64_t*)0x7fff001fed58 = v4027;

    // 0x1411f651b: cmp r14, rcx
    *(bytes<0>*)<sym> = t689;

    // 0x1411f654a: movzx eax, al
    *(bytes<0>*)<sym> = t690;
    *(bytes<0>*)<sym> = t691;

    // 0x1411f654d: and ebx, eax
    *(bytes<0>*)<sym> = t692;

    // 0x1411f654f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t693;
    *(uint8_t*)0x7fff001fedd6 = t694;
    *(uint8_t*)0x7fff001fedd5 = t695;
    *(uint8_t*)0x7fff001fedd4 = t696;
    *(uint8_t*)0x7fff001fedd3 = t697;
    *(uint8_t*)0x7fff001fedd2 = t698;
    *(uint8_t*)0x7fff001fedd1 = t699;
    *(uint64_t*)0x7fff001fedd0 = v4435;

    // 0x1411f655d: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t700;
    *(uint8_t*)0x7fff001fed56 = t701;
    *(uint8_t*)0x7fff001fed55 = t702;
    *(uint8_t*)0x7fff001fed54 = t703;
    *(uint8_t*)0x7fff001fed53 = t704;
    *(uint8_t*)0x7fff001fed52 = t705;
    *(uint8_t*)0x7fff001fed51 = t706;
    *(uint64_t*)0x7fff001fed50 = v4464;

    // 0x1411f6581: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1411f65fb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t707;
    *(uint8_t*)0x7fff001fed76 = t708;
    *(uint8_t*)0x7fff001fed75 = t709;
    *(uint8_t*)0x7fff001fed74 = t710;
    *(uint8_t*)0x7fff001fed73 = t711;
    *(uint8_t*)0x7fff001fed72 = t712;
    *(uint8_t*)0x7fff001fed71 = t713;
    *(uint64_t*)0x7fff001fed70 = v4648;

    // 0x1411f663e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t714;
    *(uint8_t*)0x7fff001fed6e = t715;
    *(uint8_t*)0x7fff001fed6d = t716;
    *(uint8_t*)0x7fff001fed6c = t717;
    *(uint8_t*)0x7fff001fed6b = t718;
    *(uint8_t*)0x7fff001fed6a = t719;
    *(uint8_t*)0x7fff001fed69 = t720;
    *(uint64_t*)0x7fff001fed68 = v4728;

    // 0x1411f664a: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xad;
    *(uint8_t*)0x7fff001fed8e = 0x69;
    *(uint8_t*)0x7fff001fed8d = 0x33;
    *(uint8_t*)0x7fff001fed8c = 0x8b;
    *(uint8_t*)0x7fff001fed8b = 0x91;
    *(uint8_t*)0x7fff001fed8a = 0xf4;
    *(uint8_t*)0x7fff001fed89 = 0x90;
    *(uint64_t*)0x7fff001fed88 = v4250;

    // 0x1411f6664: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4778;

    // 0x1411f66b4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t721;
    *(uint8_t*)0x7fff001fed7e = t722;
    *(uint8_t*)0x7fff001fed7d = t723;
    *(uint8_t*)0x7fff001fed7c = t724;
    *(uint8_t*)0x7fff001fed7b = t725;
    *(uint8_t*)0x7fff001fed7a = t726;
    *(uint8_t*)0x7fff001fed79 = t727;
    *(uint64_t*)0x7fff001fed78 = v4873;

    // 0x1411f66c5: movzx ecx, dl
    *(bytes<0>*)<sym> = t728;
    *(bytes<0>*)<sym> = t729;

    // 0x1411f66c8: and r12d, ecx
    *(bytes<0>*)<sym> = t730;

    // 0x1411f66cb: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t731;
    *(uint8_t*)0x7fff001fedee = t732;
    *(uint8_t*)0x7fff001feded = t733;
    *(uint8_t*)0x7fff001fedec = t734;
    *(uint8_t*)0x7fff001fedeb = t735;
    *(uint8_t*)0x7fff001fedea = t736;
    *(uint8_t*)0x7fff001fede9 = t737;
    *(uint64_t*)0x7fff001fede8 = v4900;

    // 0x1411f66fe: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t738;
    *(uint8_t*)0x7fff001fed66 = t739;
    *(uint8_t*)0x7fff001fed65 = t740;
    *(uint8_t*)0x7fff001fed64 = t741;
    *(uint8_t*)0x7fff001fed63 = t742;
    *(uint8_t*)0x7fff001fed62 = t743;
    *(uint8_t*)0x7fff001fed61 = t744;
    *(uint64_t*)0x7fff001fed60 = v4969;

    // 0x1411f670b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t745;
    *(uint8_t*)0x7fff001fee0e = t746;
    *(uint8_t*)0x7fff001fee0d = t747;
    *(uint8_t*)0x7fff001fee0c = t748;
    *(uint8_t*)0x7fff001fee0b = t749;
    *(uint8_t*)0x7fff001fee0a = t750;
    *(uint8_t*)0x7fff001fee09 = t751;
    *(uint64_t*)0x7fff001fee08 = v4569;

    // 0x1411f67f0: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5248;

    // 0x1411f6840: cmp r12, rcx
    *(bytes<0>*)<sym> = t752;

    // 0x1411f6871: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5402;

    // 0x1411f687f: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t753;
    *(uint8_t*)0x7fff001fed86 = t754;
    *(uint8_t*)0x7fff001fed85 = t755;
    *(uint8_t*)0x7fff001fed84 = t756;
    *(uint8_t*)0x7fff001fed83 = t757;
    *(uint8_t*)0x7fff001fed82 = t758;
    *(uint8_t*)0x7fff001fed81 = t759;
    *(uint64_t*)0x7fff001fed80 = v5431;

    // 0x1411f68a6: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5493;

    // 0x1411f68b7: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t760;
    *(uint8_t*)0x7fff001fed96 = t761;
    *(uint8_t*)0x7fff001fed95 = t762;
    *(uint8_t*)0x7fff001fed94 = t763;
    *(uint8_t*)0x7fff001fed93 = t764;
    *(uint8_t*)0x7fff001fed92 = t765;
    *(uint8_t*)0x7fff001fed91 = t766;
    *(uint64_t*)0x7fff001fed90 = v5526;

    // 0x1411f68c3: mov ebx, r14d
    *(bytes<0>*)<sym> = t767;

    // 0x1411f68c6: and ebx, esi
    *(bytes<0>*)<sym> = t768;

    // 0x1411f68c8: mov eax, r14d
    *(bytes<0>*)<sym> = t767;

    // 0x1411f68cb: and eax, 0x4535f28
    *(bytes<0>*)<sym> = t769;

    // 0x1411f68d0: add eax, eax
    *(bytes<0>*)<sym> = t770;

    // 0x1411f68d2: lea r9d, [r14 + 0x14535f28]
    *(bytes<0>*)<sym> = t771;

    // 0x1411f68d9: and r9d, esi
    *(bytes<0>*)<sym> = t772;

    // 0x1411f68dc: neg eax
    *(bytes<0>*)<sym> = t773;

    // 0x1411f68de: add eax, r14d
    *(bytes<0>*)<sym> = t774;

    // 0x1411f68e1: add eax, 0x14535f28
    *(bytes<0>*)<sym> = t775;

    // 0x1411f68e6: and eax, esi
    *(bytes<0>*)<sym> = t776;

    // 0x1411f68ef: mov r8d, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x1411f68f2: and r8d, esi
    *(bytes<0>*)<sym> = t778;

    // 0x1411f68fc: and edx, 0x17b6ae91
    *(bytes<0>*)<sym> = t779;

    // 0x1411f6904: cmp eax, r9d
    *(bytes<0>*)<sym> = t780;

    // 0x1411f690b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t781;

    // 0x1411f690e: adc ecx, 0xbdb5748
    *(bytes<0>*)<sym> = t782;

    // 0x1411f6917: sub r9d, edx
    *(bytes<0>*)<sym> = t783;

    // 0x1411f691a: sub r9d, edi
    *(bytes<0>*)<sym> = t784;

    // 0x1411f6927: and r10d, esi
    *(bytes<0>*)<sym> = t785;

    // 0x1411f692a: and ecx, esi
    *(bytes<0>*)<sym> = t786;

    // 0x1411f693e: cmp r10d, ecx
    *(bytes<0>*)<sym> = t787;

    // 0x1411f6945: add edx, edi
    *(bytes<0>*)<sym> = t788;

    // 0x1411f6947: neg edx
    *(bytes<0>*)<sym> = t789;

    // 0x1411f6949: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t790;

    // 0x1411f695b: cmp ecx, r8d
    *(bytes<0>*)<sym> = t791;

    // 0x1411f6969: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t792;
    *(uint8_t*)0x7fff001fedae = t793;
    *(uint8_t*)0x7fff001fedad = t794;
    *(uint8_t*)0x7fff001fedac = t795;
    *(uint8_t*)0x7fff001fedab = t796;
    *(uint8_t*)0x7fff001fedaa = t797;
    *(uint8_t*)0x7fff001feda9 = t798;
    *(uint64_t*)0x7fff001feda8 = v5848;

    // 0x1411f6977: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5861;

    // 0x1411f6985: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t799;
    *(uint8_t*)0x7fff001feda6 = t800;
    *(uint8_t*)0x7fff001feda5 = t801;
    *(uint8_t*)0x7fff001feda4 = t802;
    *(uint8_t*)0x7fff001feda3 = t803;
    *(uint8_t*)0x7fff001feda2 = t804;
    *(uint8_t*)0x7fff001feda1 = t805;
    *(uint64_t*)0x7fff001feda0 = v5874;

    // 0x1411f69ab: movzx eax, bl
    *(bytes<0>*)<sym> = t806;
    *(bytes<0>*)<sym> = t807;

    // 0x1411f69dd: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5891;

    // 0x1411f69eb: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffffffe1;

    // 0x1411f69f3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xffffffe1;

    // 0x1411f6a16: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f6a30: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f6a6f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6239;

    // 0x1411f6a7b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t808;
    *(uint8_t*)0x7fff001fedb6 = t809;
    *(uint8_t*)0x7fff001fedb5 = t810;
    *(uint8_t*)0x7fff001fedb4 = t811;
    *(uint8_t*)0x7fff001fedb3 = t812;
    *(uint8_t*)0x7fff001fedb2 = t813;
    *(uint8_t*)0x7fff001fedb1 = t814;
    *(uint64_t*)0x7fff001fedb0 = v6259;

    // 0x1411f6a89: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t815;
    *(uint8_t*)0x7fff001fedbe = t816;
    *(uint8_t*)0x7fff001fedbd = t817;
    *(uint8_t*)0x7fff001fedbc = t818;
    *(uint8_t*)0x7fff001fedbb = t819;
    *(uint8_t*)0x7fff001fedba = t820;
    *(uint8_t*)0x7fff001fedb9 = t821;
    *(uint64_t*)0x7fff001fedb8 = v6286;

    // 0x1411f6a99: mov eax, r14d
    *(bytes<0>*)<sym> = t767;

    // 0x1411f6a9c: and eax, edx
    *(bytes<0>*)<sym> = t822;

    // 0x1411f6a9e: add eax, eax
    *(bytes<0>*)<sym> = t823;

    // 0x1411f6aa0: lea ebx, [r14 + rdx]
    *(bytes<0>*)<sym> = t824;

    // 0x1411f6aa4: and ebx, r12d
    *(bytes<0>*)<sym> = t825;

    // 0x1411f6aa7: neg eax
    *(bytes<0>*)<sym> = t826;

    // 0x1411f6aa9: lea r13d, [r14 + rax]
    *(bytes<0>*)<sym> = t827;

    // 0x1411f6aad: add r13d, 0x21a4a2
    *(bytes<0>*)<sym> = t828;

    // 0x1411f6ab4: and r13d, r12d
    *(bytes<0>*)<sym> = t829;

    // 0x1411f6ac5: and r11d, 0xffb3b0ca
    *(bytes<0>*)<sym> = t830;

    // 0x1411f6acf: cmp ebx, edx
    *(bytes<0>*)<sym> = t831;

    // 0x1411f6ad7: cmp r13d, ebx
    *(bytes<0>*)<sym> = t832;

    // 0x1411f6af3: mov qword ptr [rdx + rcx], r8
    *(uint64_t*)0x7fff001ff040 = v6442;

    // 0x1411f6af7: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t833;

    // 0x1411f6afb: add edx, 0xffd9d865
    *(bytes<0>*)<sym> = t834;

    // 0x1411f6b04: and r9d, r12d
    *(bytes<0>*)<sym> = t835;

    // 0x1411f6b07: sub edx, r11d
    *(bytes<0>*)<sym> = t836;

    // 0x1411f6b0a: sub edx, edi
    *(bytes<0>*)<sym> = t837;

    // 0x1411f6b0c: and r12d, edx
    *(bytes<0>*)<sym> = t838;

    // 0x1411f6b16: add eax, r15d
    *(bytes<0>*)<sym> = t839;

    // 0x1411f6b27: and ebx, 0x1a47b
    *(bytes<0>*)<sym> = t840;

    // 0x1411f6b2f: test eax, 0xffffff
    *(bytes<0>*)<sym> = t841;

    // 0x1411f6b37: and ecx, r15d
    *(bytes<0>*)<sym> = t842;

    // 0x1411f6b3c: cmp r9d, 0xd9d865
    *(bytes<0>*)<sym> = t843;

    // 0x1411f6b46: or eax, ecx
    *(bytes<0>*)<sym> = t844;

    // 0x1411f6b48: or r11d, edi
    *(bytes<0>*)<sym> = t845;

    // 0x1411f6b4b: neg r11d
    *(bytes<0>*)<sym> = t846;

    // 0x1411f6b50: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t847;

    // 0x1411f6b5a: and ecx, edi
    *(bytes<0>*)<sym> = t848;

    // 0x1411f6b5f: cmp r12d, r9d
    *(bytes<0>*)<sym> = t849;

    // 0x1411f6b74: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6661;

    // 0x1411f6b8d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6678;

    // 0x1411f6baa: or r11d, ecx
    *(bytes<0>*)<sym> = t850;

    // 0x1411f6bad: add r11d, ebx
    *(bytes<0>*)<sym> = t851;

    // 0x1411f6bb0: add eax, edx
    *(bytes<0>*)<sym> = t852;

    // 0x1411f6bb2: sub eax, r11d
    *(bytes<0>*)<sym> = t853;

    // 0x1411f6bc2: add eax, 0xffffd23d
    *(bytes<0>*)<sym> = t854;

    // 0x1411f6c5d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t855;
    *(uint8_t*)0x7fff001fee16 = t856;
    *(uint8_t*)0x7fff001fee15 = t857;
    *(uint8_t*)0x7fff001fee14 = t858;
    *(uint8_t*)0x7fff001fee13 = t859;
    *(uint8_t*)0x7fff001fee12 = t860;
    *(uint8_t*)0x7fff001fee11 = t861;
    *(uint64_t*)0x7fff001fee10 = v6885;

    // 0x1411f6c65: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t855;
    *(uint8_t*)0x7fff001fee46 = t856;
    *(uint8_t*)0x7fff001fee45 = t857;
    *(uint8_t*)0x7fff001fee44 = t858;
    *(uint8_t*)0x7fff001fee43 = t859;
    *(uint8_t*)0x7fff001fee42 = t860;
    *(uint8_t*)0x7fff001fee41 = t861;
    *(uint64_t*)0x7fff001fee40 = v6885;

    // 0x1411f6c69: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t862;
    *(uint8_t*)0x7fff001fee4e = t863;
    *(uint8_t*)0x7fff001fee4d = t864;
    *(uint8_t*)0x7fff001fee4c = t865;
    *(uint8_t*)0x7fff001fee4b = t866;
    *(uint8_t*)0x7fff001fee4a = t867;
    *(uint8_t*)0x7fff001fee49 = t868;
    *(uint64_t*)0x7fff001fee48 = v6308;

    // 0x1411f6c6e: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t869;
    *(uint8_t*)0x7fff001fee76 = t870;
    *(uint8_t*)0x7fff001fee75 = t871;
    *(uint8_t*)0x7fff001fee74 = t872;
    *(uint8_t*)0x7fff001fee73 = t873;
    *(uint8_t*)0x7fff001fee72 = t874;
    *(uint8_t*)0x7fff001fee71 = t875;
    *(uint64_t*)0x7fff001fee70 = v6830;

    // 0x1411f6c88: mov qword ptr [r12 + 0x88], rbx
    *(uint64_t*)0x7fff001feec8 = v6962;

    // 0x1411f6c97: mov esi, edx
    *(bytes<0>*)<sym> = t876;

    // 0x1411f6caa: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t877;
    *(uint8_t*)0x7fff001fef36 = t878;
    *(uint8_t*)0x7fff001fef35 = t879;
    *(uint8_t*)0x7fff001fef34 = t880;
    *(uint8_t*)0x7fff001fef33 = t881;
    *(uint8_t*)0x7fff001fef32 = t882;
    *(uint8_t*)0x7fff001fef31 = t883;
    *(uint64_t*)0x7fff001fef30 = v7000;

    // 0x1411f6cc0: mov qword ptr [r12 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v7033;

    // 0x1411f6cd6: mov qword ptr [r12 + 0x158], r14
    *(uint64_t*)0x7fff001fef98 = v7066;

    // 0x1411f6d27: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t884;
    *(uint8_t*)0x7fff001fefb6 = t885;
    *(uint8_t*)0x7fff001fefb5 = t886;
    *(uint8_t*)0x7fff001fefb4 = t887;
    *(uint8_t*)0x7fff001fefb3 = t888;
    *(uint8_t*)0x7fff001fefb2 = t889;
    *(uint8_t*)0x7fff001fefb1 = t890;
    *(uint64_t*)0x7fff001fefb0 = v7168;

    // 0x1411f6db7: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t891;
    *(uint8_t*)0x7fff001fefde = t892;
    *(uint8_t*)0x7fff001fefdd = t893;
    *(uint8_t*)0x7fff001fefdc = t894;
    *(uint8_t*)0x7fff001fefdb = t895;
    *(uint8_t*)0x7fff001fefda = t896;
    *(uint8_t*)0x7fff001fefd9 = t897;
    *(uint64_t*)0x7fff001fefd8 = v7332;

    // 0x1411f6e2a: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7452;

    // 0x1411f6e5c: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t898;
    *(uint8_t*)0x7fff001fefee = t899;
    *(uint8_t*)0x7fff001fefed = t900;
    *(uint8_t*)0x7fff001fefec = t901;
    *(uint8_t*)0x7fff001fefeb = t902;
    *(uint8_t*)0x7fff001fefea = t903;
    *(uint8_t*)0x7fff001fefe9 = t904;
    *(uint64_t*)0x7fff001fefe8 = v7485;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v7664;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t905;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v7341;
    *(uint8_t*)0x7fff001ff046 = v7342;
    *(uint8_t*)0x7fff001ff045 = v7343;
    *(uint8_t*)0x7fff001ff044 = v7344;
    *(uint8_t*)0x7fff001ff043 = v7345;
    *(uint8_t*)0x7fff001ff042 = v7346;
    *(uint8_t*)0x7fff001ff041 = v7347;
    *(uint8_t*)0x7fff001ff03f = v2655;
    *(uint8_t*)0x7fff001ff03e = v2656;
    *(uint8_t*)0x7fff001ff03d = v2657;
    *(uint8_t*)0x7fff001ff03c = v2658;
    *(uint8_t*)0x7fff001ff03b = v2659;
    *(uint8_t*)0x7fff001ff03a = v2660;
    *(uint8_t*)0x7fff001ff039 = v2661;
    *(uint128_t*)0x7fff001ff038 = v7690;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t906;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2644;
    *(uint8_t*)0x7fff001ff026 = v2645;
    *(uint8_t*)0x7fff001ff025 = v2646;
    *(uint8_t*)0x7fff001ff024 = v2647;
    *(uint8_t*)0x7fff001ff023 = v2648;
    *(uint8_t*)0x7fff001ff022 = v2649;
    *(uint8_t*)0x7fff001ff021 = v2650;
    *(uint8_t*)0x7fff001ff020 = v2651;
    *(uint8_t*)0x7fff001ff01f = v7177;
    *(uint8_t*)0x7fff001ff01e = v7178;
    *(uint8_t*)0x7fff001ff01d = v7179;
    *(uint8_t*)0x7fff001ff01c = v7180;
    *(uint8_t*)0x7fff001ff01b = v7181;
    *(uint8_t*)0x7fff001ff01a = v7182;
    *(uint8_t*)0x7fff001ff019 = v7183;
    *(uint128_t*)0x7fff001ff018 = v7751;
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
    *(uint128_t*)0x7fff001ff008 = 0x0;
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
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t907;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2535;
    *(uint8_t*)0x7fff001fefd6 = v2536;
    *(uint8_t*)0x7fff001fefd5 = v2537;
    *(uint8_t*)0x7fff001fefd4 = v2538;
    *(uint8_t*)0x7fff001fefd3 = v2539;
    *(uint8_t*)0x7fff001fefd2 = v2540;
    *(uint8_t*)0x7fff001fefd1 = v2541;
    *(uint8_t*)0x7fff001fefd0 = v2542;
    *(uint8_t*)0x7fff001fefcf = v2524;
    *(uint8_t*)0x7fff001fefce = v2525;
    *(uint8_t*)0x7fff001fefcd = v2526;
    *(uint8_t*)0x7fff001fefcc = v2527;
    *(uint8_t*)0x7fff001fefcb = v2528;
    *(uint8_t*)0x7fff001fefca = v2529;
    *(uint8_t*)0x7fff001fefc9 = v2530;
    *(uint128_t*)0x7fff001fefc8 = v7902;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t908;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2494;
    *(uint8_t*)0x7fff001fefb6 = v2495;
    *(uint8_t*)0x7fff001fefb5 = v2496;
    *(uint8_t*)0x7fff001fefb4 = v2497;
    *(uint8_t*)0x7fff001fefb3 = v2498;
    *(uint8_t*)0x7fff001fefb2 = v2499;
    *(uint8_t*)0x7fff001fefb1 = v2500;
    *(uint8_t*)0x7fff001fefaf = v2483;
    *(uint8_t*)0x7fff001fefae = v2484;
    *(uint8_t*)0x7fff001fefad = v2485;
    *(uint8_t*)0x7fff001fefac = v2486;
    *(uint8_t*)0x7fff001fefab = v2487;
    *(uint8_t*)0x7fff001fefaa = v2488;
    *(uint8_t*)0x7fff001fefa9 = v2489;
    *(uint128_t*)0x7fff001fefa8 = v7963;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t909;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2472;
    *(uint8_t*)0x7fff001fefa6 = v2473;
    *(uint8_t*)0x7fff001fefa5 = v2474;
    *(uint8_t*)0x7fff001fefa4 = v2475;
    *(uint8_t*)0x7fff001fefa3 = v2476;
    *(uint8_t*)0x7fff001fefa2 = v2477;
    *(uint8_t*)0x7fff001fefa1 = v2478;
    *(uint8_t*)0x7fff001fef9f = v7009;
    *(uint8_t*)0x7fff001fef9e = v7010;
    *(uint8_t*)0x7fff001fef9d = v7011;
    *(uint8_t*)0x7fff001fef9c = v7012;
    *(uint8_t*)0x7fff001fef9b = v7013;
    *(uint8_t*)0x7fff001fef9a = v7014;
    *(uint8_t*)0x7fff001fef99 = v7015;
    *(uint128_t*)0x7fff001fef98 = v7994;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t910;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2450;
    *(uint8_t*)0x7fff001fef96 = v2451;
    *(uint8_t*)0x7fff001fef95 = v2452;
    *(uint8_t*)0x7fff001fef94 = v2453;
    *(uint8_t*)0x7fff001fef93 = v2454;
    *(uint8_t*)0x7fff001fef92 = v2455;
    *(uint8_t*)0x7fff001fef91 = v2456;
    *(uint8_t*)0x7fff001fef8f = v2431;
    *(uint8_t*)0x7fff001fef8e = v2432;
    *(uint8_t*)0x7fff001fef8d = v2433;
    *(uint8_t*)0x7fff001fef8c = v2434;
    *(uint8_t*)0x7fff001fef8b = v2435;
    *(uint8_t*)0x7fff001fef8a = v2436;
    *(uint8_t*)0x7fff001fef89 = v2437;
    *(uint128_t*)0x7fff001fef88 = v8025;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x3d;
    *(uint128_t*)0x7fff001fef68 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x2;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t911;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2184;
    *(uint8_t*)0x7fff001fef06 = v2185;
    *(uint8_t*)0x7fff001fef05 = v2186;
    *(uint8_t*)0x7fff001fef04 = v2187;
    *(uint8_t*)0x7fff001fef03 = v2188;
    *(uint8_t*)0x7fff001fef02 = v2189;
    *(uint8_t*)0x7fff001fef01 = v2190;
    *(uint8_t*)0x7fff001feeff = v2165;
    *(uint8_t*)0x7fff001feefe = v2166;
    *(uint8_t*)0x7fff001feefd = v2167;
    *(uint8_t*)0x7fff001feefc = v2168;
    *(uint8_t*)0x7fff001feefb = v2169;
    *(uint8_t*)0x7fff001feefa = v2170;
    *(uint8_t*)0x7fff001feef9 = v2171;
    *(uint128_t*)0x7fff001feef8 = v8296;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x60;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x4;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t912;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2143;
    *(uint8_t*)0x7fff001feee6 = v2144;
    *(uint8_t*)0x7fff001feee5 = v2145;
    *(uint8_t*)0x7fff001feee4 = v2146;
    *(uint8_t*)0x7fff001feee3 = v2147;
    *(uint8_t*)0x7fff001feee2 = v2148;
    *(uint8_t*)0x7fff001feee1 = v2149;
    *(uint8_t*)0x7fff001feee0 = v2150;
    *(uint8_t*)0x7fff001feedf = v6923;
    *(uint8_t*)0x7fff001feede = v6924;
    *(uint8_t*)0x7fff001feedd = v6925;
    *(uint8_t*)0x7fff001feedc = v6926;
    *(uint8_t*)0x7fff001feedb = v6927;
    *(uint8_t*)0x7fff001feeda = v6928;
    *(uint8_t*)0x7fff001feed9 = v6929;
    *(uint128_t*)0x7fff001feed8 = v8357;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t913;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v6912;
    *(uint8_t*)0x7fff001feeb6 = v6913;
    *(uint8_t*)0x7fff001feeb5 = v6914;
    *(uint8_t*)0x7fff001feeb4 = v6915;
    *(uint8_t*)0x7fff001feeb3 = v6916;
    *(uint8_t*)0x7fff001feeb2 = v6917;
    *(uint8_t*)0x7fff001feeb1 = v6918;
    *(uint8_t*)0x7fff001feeb0 = v6919;
    *(uint8_t*)0x7fff001feeaf = v6901;
    *(uint8_t*)0x7fff001feeae = v6902;
    *(uint8_t*)0x7fff001feead = v6903;
    *(uint8_t*)0x7fff001feeac = v6904;
    *(uint8_t*)0x7fff001feeab = v6905;
    *(uint8_t*)0x7fff001feeaa = v6906;
    *(uint8_t*)0x7fff001feea9 = v6907;
    *(uint128_t*)0x7fff001feea8 = v8448;

    // 0x1417101cb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeaf = t914;
    *(uint8_t*)0x7fff001feeae = t915;
    *(uint8_t*)0x7fff001feead = t916;
    *(uint8_t*)0x7fff001feeac = t917;
    *(uint8_t*)0x7fff001feeab = t918;
    *(uint8_t*)0x7fff001feeaa = t919;
    *(uint8_t*)0x7fff001feea9 = t920;
    *(uint64_t*)0x7fff001feea8 = v8503;

    // 0x1417101dc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff04f = t921;
    *(uint8_t*)0x7fff001ff04e = t922;
    *(uint8_t*)0x7fff001ff04d = t923;
    *(uint8_t*)0x7fff001ff04c = t924;
    *(uint8_t*)0x7fff001ff04b = t925;
    *(uint8_t*)0x7fff001ff04a = t926;
    *(uint8_t*)0x7fff001ff049 = t927;
    *(uint64_t*)0x7fff001ff048 = v8524;

    // 0x1415033cc: push rbp
    *(uint8_t*)0x7fff001fee97 = t928;
    *(uint8_t*)0x7fff001fee96 = t929;
    *(uint8_t*)0x7fff001fee95 = t930;
    *(uint8_t*)0x7fff001fee94 = t931;
    *(uint8_t*)0x7fff001fee93 = t932;
    *(uint8_t*)0x7fff001fee92 = t933;
    *(uint8_t*)0x7fff001fee91 = t934;
    *(uint64_t*)0x7fff001fee90 = v7660;

    // 0x141503403: cmp rdi, rax
    *(bytes<0>*)<sym> = t935;

    // 0x141503406: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee8f = t936;
    *(uint8_t*)0x7fff001fee8f = t936;

    // 0x141503416: cmp rdi, rcx
    *(bytes<0>*)<sym> = t937;

    // 0x141503420: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee7f = t938;
    *(uint8_t*)0x7fff001fee7e = t939;
    *(uint8_t*)0x7fff001fee7d = t940;
    *(uint8_t*)0x7fff001fee7c = t941;
    *(uint8_t*)0x7fff001fee7b = t942;
    *(uint8_t*)0x7fff001fee7a = t943;
    *(uint8_t*)0x7fff001fee79 = t944;
    *(uint64_t*)0x7fff001fee78 = v8636;

    // 0x141503496: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee87 = t945;
    *(uint8_t*)0x7fff001fee86 = t946;
    *(uint8_t*)0x7fff001fee85 = t947;
    *(uint8_t*)0x7fff001fee84 = t948;
    *(uint8_t*)0x7fff001fee83 = t949;
    *(uint8_t*)0x7fff001fee82 = t950;
    *(uint8_t*)0x7fff001fee81 = t951;
    *(uint64_t*)0x7fff001fee80 = v8585;

    // 0x14150350d: cmp r10, rcx
    *(bytes<0>*)<sym> = t952;

    // 0x141503518: and ecx, edx
    *(bytes<0>*)<sym> = t953;

    // 0x14150351a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee67 = t954;
    *(uint8_t*)0x7fff001fee66 = t955;
    *(uint8_t*)0x7fff001fee65 = t956;
    *(uint8_t*)0x7fff001fee64 = t957;
    *(uint8_t*)0x7fff001fee63 = t958;
    *(uint8_t*)0x7fff001fee62 = t959;
    *(uint8_t*)0x7fff001fee61 = t960;
    *(uint64_t*)0x7fff001fee60 = v8936;

    // 0x1415035ae: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fee17 = 0x36;
    *(uint8_t*)0x7fff001fee16 = 0x23;
    *(uint8_t*)0x7fff001fee15 = 0x9c;
    *(uint8_t*)0x7fff001fee14 = 0xde;
    *(uint8_t*)0x7fff001fee13 = 0x74;
    *(uint8_t*)0x7fff001fee12 = 0x25;
    *(uint8_t*)0x7fff001fee11 = 0x2b;
    *(uint64_t*)0x7fff001fee10 = v9105;

    // 0x1415035c9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fee0f = 0xdf;
    *(uint8_t*)0x7fff001fee0e = 0x66;
    *(uint8_t*)0x7fff001fee0d = 0x4b;
    *(uint8_t*)0x7fff001fee0c = 0xaa;
    *(uint8_t*)0x7fff001fee0b = 0xdf;
    *(uint8_t*)0x7fff001fee0a = 0x7;
    *(uint8_t*)0x7fff001fee09 = 0x6a;
    *(uint64_t*)0x7fff001fee08 = v9145;

    // 0x1415035d0: mov ecx, edi
    *(bytes<0>*)<sym> = t961;

    // 0x1415035d2: and ecx, eax
    *(bytes<0>*)<sym> = t962;

    // 0x1415035d4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee6f = t963;
    *(uint8_t*)0x7fff001fee6e = t964;
    *(uint8_t*)0x7fff001fee6d = t965;
    *(uint8_t*)0x7fff001fee6c = t966;
    *(uint8_t*)0x7fff001fee6b = t967;
    *(uint8_t*)0x7fff001fee6a = t968;
    *(uint8_t*)0x7fff001fee69 = t969;
    *(uint64_t*)0x7fff001fee68 = v9167;

    // 0x14150361f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fee1f = 0x3b;
    *(uint8_t*)0x7fff001fee1e = 0xc9;
    *(uint8_t*)0x7fff001fee1d = 0x36;
    *(uint8_t*)0x7fff001fee1c = 0xa8;
    *(uint8_t*)0x7fff001fee1b = 0xa;
    *(uint8_t*)0x7fff001fee1a = 0x64;
    *(uint8_t*)0x7fff001fee19 = 0xe6;
    *(uint64_t*)0x7fff001fee18 = v9263;

    // 0x141503630: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9287;

    // 0x14150363e: cmp rdi, rax
    *(bytes<0>*)<sym> = t970;

    // 0x141503641: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fee27 = t971;
    *(uint8_t*)0x7fff001fee26 = t972;
    *(uint8_t*)0x7fff001fee25 = t973;
    *(uint8_t*)0x7fff001fee24 = t974;
    *(uint8_t*)0x7fff001fee23 = t975;
    *(uint8_t*)0x7fff001fee22 = t976;
    *(uint8_t*)0x7fff001fee21 = t977;
    *(uint64_t*)0x7fff001fee20 = v8589;

    // 0x1415036c8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fee47 = t978;
    *(uint8_t*)0x7fff001fee46 = t979;
    *(uint8_t*)0x7fff001fee45 = t980;
    *(uint8_t*)0x7fff001fee44 = t981;
    *(uint8_t*)0x7fff001fee43 = t982;
    *(uint8_t*)0x7fff001fee42 = t983;
    *(uint8_t*)0x7fff001fee41 = t984;
    *(uint64_t*)0x7fff001fee40 = v9334;

    // 0x1415036fb: mov esi, edi
    *(bytes<0>*)<sym> = t961;

    // 0x141503740: cmp r11, rcx
    *(bytes<0>*)<sym> = t985;

    // 0x14150374c: movzx ecx, r9b
    *(bytes<0>*)<sym> = t986;
    *(bytes<0>*)<sym> = t987;

    // 0x141503750: and edi, ecx
    *(bytes<0>*)<sym> = t988;

    // 0x141503752: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fee37 = t989;
    *(uint8_t*)0x7fff001fee36 = t990;
    *(uint8_t*)0x7fff001fee35 = t991;
    *(uint8_t*)0x7fff001fee34 = t992;
    *(uint8_t*)0x7fff001fee33 = t993;
    *(uint8_t*)0x7fff001fee32 = t994;
    *(uint8_t*)0x7fff001fee31 = t995;
    *(uint64_t*)0x7fff001fee30 = v9631;

    // 0x141503756: movzx eax, sil
    *(bytes<0>*)<sym> = t996;
    *(bytes<0>*)<sym> = t997;

    // 0x14150375a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee4f = t998;
    *(uint8_t*)0x7fff001fee4e = t999;
    *(uint8_t*)0x7fff001fee4d = t1000;
    *(uint8_t*)0x7fff001fee4c = t1001;
    *(uint8_t*)0x7fff001fee4b = t1002;
    *(uint8_t*)0x7fff001fee4a = t1003;
    *(uint8_t*)0x7fff001fee49 = t1004;
    *(uint64_t*)0x7fff001fee48 = v9651;

    // 0x141503764: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee2f = t1005;
    *(uint8_t*)0x7fff001fee2e = t1006;
    *(uint8_t*)0x7fff001fee2d = t1007;
    *(uint8_t*)0x7fff001fee2c = t1008;
    *(uint8_t*)0x7fff001fee2b = t1009;
    *(uint8_t*)0x7fff001fee2a = t1010;
    *(uint8_t*)0x7fff001fee29 = t1011;
    *(uint64_t*)0x7fff001fee28 = v9666;

    // 0x1415037e6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee87 = t1012;
    *(uint8_t*)0x7fff001fee86 = t1013;
    *(uint8_t*)0x7fff001fee85 = t1014;
    *(uint8_t*)0x7fff001fee84 = t1015;
    *(uint8_t*)0x7fff001fee83 = t1016;
    *(uint8_t*)0x7fff001fee82 = t1017;
    *(uint8_t*)0x7fff001fee81 = t1018;
    *(uint64_t*)0x7fff001fee80 = v9788;

    // 0x1415037f2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee5f = t1019;
    *(uint8_t*)0x7fff001fee5e = t1020;
    *(uint8_t*)0x7fff001fee5d = t1021;
    *(uint8_t*)0x7fff001fee5c = t1022;
    *(uint8_t*)0x7fff001fee5b = t1023;
    *(uint8_t*)0x7fff001fee5a = t1024;
    *(uint8_t*)0x7fff001fee59 = t1025;
    *(uint64_t*)0x7fff001fee58 = v9811;

    // 0x1415037fe: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fee3f = v8006;
    *(uint8_t*)0x7fff001fee3e = v8007;
    *(uint8_t*)0x7fff001fee3d = v8008;
    *(uint8_t*)0x7fff001fee3c = v8009;
    *(uint8_t*)0x7fff001fee3b = v8010;
    *(uint8_t*)0x7fff001fee3a = v8011;
    *(uint8_t*)0x7fff001fee39 = v8012;
    *(uint64_t*)0x7fff001fee38 = v9824;

    // 0x14150380a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee57 = t1026;
    *(uint8_t*)0x7fff001fee56 = t1027;
    *(uint8_t*)0x7fff001fee55 = t1028;
    *(uint8_t*)0x7fff001fee54 = t1029;
    *(uint8_t*)0x7fff001fee53 = t1030;
    *(uint8_t*)0x7fff001fee52 = t1031;
    *(uint8_t*)0x7fff001fee51 = t1032;
    *(uint64_t*)0x7fff001fee50 = v9837;

    // 0x141503815: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9852;

    // 0x14150393b: movzx ecx, cl
    *(bytes<0>*)<sym> = t1033;
    *(bytes<0>*)<sym> = t1034;

    // 0x141503949: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001feeaf = t1035;
    *(uint8_t*)0x7fff001feeae = t1036;
    *(uint8_t*)0x7fff001feead = t1037;
    *(uint8_t*)0x7fff001feeac = t1038;
    *(uint8_t*)0x7fff001feeab = t1039;
    *(uint8_t*)0x7fff001feeaa = t1040;
    *(uint8_t*)0x7fff001feea9 = t1041;
    *(uint64_t*)0x7fff001feea8 = v10189;

    // 0x14150394d: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001feeff = t1042;
    *(uint8_t*)0x7fff001feefe = t1043;
    *(uint8_t*)0x7fff001feefd = t1044;
    *(uint8_t*)0x7fff001feefc = t1045;
    *(uint8_t*)0x7fff001feefb = t1046;
    *(uint8_t*)0x7fff001feefa = t1047;
    *(uint8_t*)0x7fff001feef9 = t1048;
    *(uint64_t*)0x7fff001feef8 = v10222;

    // 0x141503952: mov qword ptr [r12 + 0xa8], r15
    *(uint8_t*)0x7fff001fef57 = t1049;
    *(uint8_t*)0x7fff001fef56 = t1050;
    *(uint8_t*)0x7fff001fef55 = t1051;
    *(uint8_t*)0x7fff001fef54 = t1052;
    *(uint8_t*)0x7fff001fef53 = t1053;
    *(uint8_t*)0x7fff001fef52 = t1054;
    *(uint8_t*)0x7fff001fef51 = t1055;
    *(uint64_t*)0x7fff001fef50 = v9774;

    // 0x141503985: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef9f = t1056;
    *(uint8_t*)0x7fff001fef9e = t1057;
    *(uint8_t*)0x7fff001fef9d = t1058;
    *(uint8_t*)0x7fff001fef9c = t1059;
    *(uint8_t*)0x7fff001fef9b = t1060;
    *(uint8_t*)0x7fff001fef9a = t1061;
    *(uint8_t*)0x7fff001fef99 = t1062;
    *(uint64_t*)0x7fff001fef98 = v10289;

    // 0x1415039c6: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff047 = t1063;
    *(uint8_t*)0x7fff001ff046 = t1064;
    *(uint8_t*)0x7fff001ff045 = t1065;
    *(uint8_t*)0x7fff001ff044 = t1066;
    *(uint8_t*)0x7fff001ff043 = t1067;
    *(uint8_t*)0x7fff001ff042 = t1068;
    *(uint8_t*)0x7fff001ff041 = t1069;
    *(uint64_t*)0x7fff001ff040 = v10356;

    // 0x1415039de: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff04f = t1070;
    *(uint8_t*)0x7fff001ff04e = t1071;
    *(uint8_t*)0x7fff001ff04d = t1072;
    *(uint8_t*)0x7fff001ff04c = t1073;
    *(uint8_t*)0x7fff001ff04b = t1074;
    *(uint8_t*)0x7fff001ff04a = t1075;
    *(uint8_t*)0x7fff001ff049 = t1076;
    *(uint64_t*)0x7fff001ff048 = v10385;

    // 0x14047185d: call 0x14038d18e
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x1;
    *(uint8_t*)0x7fff001feea3 = 0x40;
    *(uint8_t*)0x7fff001feea2 = 0x47;
    *(uint8_t*)0x7fff001feea1 = 0x18;
    *(uint64_t*)0x7fff001feea0 = 0x140471862;
```
