# Devirtualized pseudocode — chain driver_14041c825

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041c825` |
| seed | `0xd3ca35874b763efe` |
| insns_emulated | `2535` |
| expected_insns | `2397` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2274 |
| raw mem_writes | 2318 |
| stmts after lifting | 4591 |
| constant-only writes before fold | 2634 |
| constant-only writes after fold  | 2634 |
| byte-stores coalesced | 234 |
| stmts killed by DCE | 1918 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4153)
    t2 = zext<?>(v4156)
    t3 = zext<?>(v4166)
    t4 = zext<?>(v4171)
    t5 = zext<?>(v4198)
    t6 = (v4208 >> 0x15)
    t7 = zext<?>(v4217)
    t8 = zext<?>(v4222)
    t9 = zext<?>(v4241)
   t10 = zext<?>(v4246)
   t11 = zext<?>(v4292)
   t12 = zext<?>(v4301)
   t13 = zext<?>(v4319)
   t14 = (v4320 << 0x15)
   t15 = (v4206 | v4330)
   t16 = zext<?>(v4344)
   t17 = (v4352 >> 0x2a)
   t18 = zext<?>(v4372)
   t19 = zext<?>(v4375)
   t20 = zext<?>(v4390)
   t21 = concat(0x0, (((~(v4410) & ~(v4414)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v4443)
   t23 = zext<?>(v4451)
   t24 = zext<?>(v4454)
   t25 = zext<?>(v4470)
   t26 = (v4471 << 0x2a)
   t27 = (v4337 & v4488)
   t28 = (v4490 | v4481)
   t29 = zext<?>(v4504)
   t30 = (v4244 >> 0x3f)
   t31 = zext<?>(v4530)
   t32 = concat(extract<63:8>(v4531), extract<7:0>(v4512))
   t33 = concat(extract<63:8>(v4505), (((~(v4542) & ~(v4546)) == 1) ? 0x1 : 0x0))
   t34 = concat(extract<63:8>(v4505), ((((~(v4542) & ~(v4546)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4512)))
   t35 = concat(extract<63:8>(v4376), (((~(v4559) & ~(v4563)) == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v4587 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, (((v4587 == 1) ? 0x1 : 0x0) & (((~(v4410) & ~(v4414)) == 1) ? 0x1 : 0x0)))
   t38 = concat(0x0, ((((v4587 == 1) ? 0x1 : 0x0) & (((~(v4410) & ~(v4414)) == 1) ? 0x1 : 0x0)) | (((~(v4559) & ~(v4563)) == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, (((((v4587 == 1) ? 0x1 : 0x0) & (((~(v4410) & ~(v4414)) == 1) ? 0x1 : 0x0)) | (((~(v4559) & ~(v4563)) == 1) ? 0x1 : 0x0)) ^ ((((~(v4542) & ~(v4546)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4512))))
   t40 = zext<?>(v4613)
   t41 = (v4614 << 0x3f)
   t42 = ((extract<0:0>((v4497 >> 0x3f)) == 0) ? v4497 : (v4497 & (v4497 - 0x8000000000000000)))
   t43 = (v4624 | v4616)
   t44 = (v4656 ^ v4654)
   t45 = (v4658 * v4654)
   t46 = (v4669 >> 0x3c)
   t47 = (v4678 >> 0x20)
   t48 = (v4680 >> (zext<64>(extract<7:0>(v4671)) & 0x3f))
   t49 = (v4687 ^ v4665)
   t50 = (v4704 * v4654)
   t51 = (v4717 ^ v4715)
   t52 = (v4719 * v4715)
   t53 = (v4730 >> 0x3c)
   t54 = (v4739 >> 0x20)
   t55 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t56 = (v4748 ^ v4726)
   t57 = (v4755 * v4715)
   t58 = (v4711 ^ v4762)
   t59 = (v4773 ^ v4766)
   t60 = (v4784 ^ v4782)
   t61 = (v4797 * v4782)
   t62 = (v4808 >> 0x3c)
   t63 = (v4817 >> 0x20)
   t64 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
   t65 = (v4826 ^ v4804)
   t66 = (v4833 * v4782)
   t67 = (v4840 ^ v4762)
   t68 = (v4862 ^ v4844)
   t69 = (v4864 | v4775)
   t70 = concat(0x0, ((v4883 == 1) ? 0x1 : 0x0))
   t71 = (v4626 ^ v4887)
   t72 = (v4889 * v4887)
   t73 = (v4900 >> 0x3c)
   t74 = (v4909 >> 0x20)
   t75 = (v4911 >> (zext<64>(extract<7:0>(v4902)) & 0x3f))
   t76 = (v4918 ^ v4896)
   t77 = (v4925 * v4887)
   t78 = (v4932 ^ v4762)
   t79 = concat(0x0, ((v4951 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4957)
   t81 = (v4000 | v4958)
   t82 = (v4976 * v4696)
   t83 = (v4997 + v4983)
   t84 = (v7495 ^ v7493)
   t85 = (v7497 * v7493)
   t86 = (v7508 >> 0x3c)
   t87 = (v7517 >> 0x20)
   t88 = (v7519 >> (zext<64>(extract<7:0>(v7510)) & 0x3f))
   t89 = (v7526 ^ v7504)
   t90 = (v7569 * v7493)
   t91 = (v7576 ^ v4762)
   t92 = (v7587 + v7626)
   t93 = (v7657 + v7649)
   t94 = zext<?>(v7786)
   t95 = zext<?>(v7789)
   t96 = zext<?>(v7797)
   t97 = zext<?>(v7806)
   t98 = zext<?>(v7811)
   t99 = zext<?>(v7819)
  t100 = zext<?>(v7828)
  t101 = zext<?>(v7831)
  t102 = zext<?>(v7840)
  t103 = (v7848 >> 0x15)
  t104 = (v7870 >> 0x14)
  t105 = zext<?>(v7879)
  t106 = concat(0x0, ((v7896 == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, (((~(v7913) & ~(v7917)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v7921)
  t109 = zext<?>(v7939)
  t110 = zext<?>(v7944)
  t111 = zext<?>(v7953)
  t112 = (v7954 << 0x15)
  t113 = (v7841 | v7964)
  t114 = zext<?>(v7980)
  t115 = zext<?>(v7988)
  t116 = (v7996 >> 0x2a)
  t117 = (v7784 >> 0x29)
  t118 = zext<?>(v8012)
  t119 = concat(0x0, ((v8029 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, ((v8049 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v8053)
  t122 = zext<?>(v8056)
  t123 = zext<?>(v8064)
  t124 = concat(0x0, (((~(v8081) & ~(v8085)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v8089)
  t126 = zext<?>(v8097)
  t127 = concat(0x0, ((v8118 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v8122)
  t129 = zext<?>(v8131)
  t130 = zext<?>(v8134)
  t131 = zext<?>(v8142)
  t132 = zext<?>(v8152)
  t133 = zext<?>(v8165)
  t134 = zext<?>(v8173)
  t135 = zext<?>(v8182)
  t136 = zext<?>(v8191)
  t137 = (v8183 << 0x2a)
  t138 = (v7971 & v8206)
  t139 = (v8208 | v8199)
  t140 = (v8224 >> 0x3e)
  t141 = (v8222 >> 0x3f)
  t142 = zext<?>(v8240)
  t143 = concat(0x0, (((v8049 == 1) ? 0x1 : 0x0) & v7934))
  t144 = concat(0x0, (((v8029 == 1) ? 0x1 : 0x0) | (((v8049 == 1) ? 0x1 : 0x0) & v7934)))
  t145 = concat(extract<63:8>(v8241), (extract<7:0>(v8240) ^ 0xae))
  t146 = concat(0x3ffffffff, ((v8274 == 1) ? 0x1 : 0x0))
  t147 = concat(0x3ffffffff, (((v8274 == 1) ? 0x1 : 0x0) & (((v8029 == 1) ? 0x1 : 0x0) | (((v8049 == 1) ? 0x1 : 0x0) & v7934))))
  t148 = concat(0x0, ((v8289 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((v8289 == 1) ? 0x1 : 0x0) | (((v8274 == 1) ? 0x1 : 0x0) & (((v8029 == 1) ? 0x1 : 0x0) | (((v8049 == 1) ? 0x1 : 0x0) & v7934)))))
  t150 = concat(0x0, ((((v8289 == 1) ? 0x1 : 0x0) | (((v8274 == 1) ? 0x1 : 0x0) & (((v8029 == 1) ? 0x1 : 0x0) | (((v8049 == 1) ? 0x1 : 0x0) & v7934)))) ^ (extract<7:0>(v8240) ^ 0xae)))
  t151 = concat(0x0, (((v8118 == 1) ? 0x1 : 0x0) & (((~(v7913) & ~(v7917)) == 1) ? 0x1 : 0x0)))
  t152 = concat(0x0, ((((~(v8081) & ~(v8085)) == 1) ? 0x1 : 0x0) | (((v8118 == 1) ? 0x1 : 0x0) & (((~(v7913) & ~(v7917)) == 1) ? 0x1 : 0x0))))
  t153 = zext<?>(v8325)
  t154 = zext<?>(v8333)
  t155 = concat(extract<63:8>(v8241), ((v8347 == 1) ? 0x1 : 0x0))
  t156 = concat(extract<63:8>(v8241), (((v8347 == 1) ? 0x1 : 0x0) & ((((~(v8081) & ~(v8085)) == 1) ? 0x1 : 0x0) | (((v8118 == 1) ? 0x1 : 0x0) & (((~(v7913) & ~(v7917)) == 1) ? 0x1 : 0x0)))))
  t157 = concat(extract<63:8>(v8366), (((~(v8360) & ~(v8364)) == 1) ? 0x1 : 0x0))
  t158 = concat(extract<63:8>(v8366), ((((~(v8360) & ~(v8364)) == 1) ? 0x1 : 0x0) | (((v8347 == 1) ? 0x1 : 0x0) & ((((~(v8081) & ~(v8085)) == 1) ? 0x1 : 0x0) | (((v8118 == 1) ? 0x1 : 0x0) & (((~(v7913) & ~(v7917)) == 1) ? 0x1 : 0x0))))))
  t159 = concat(extract<63:8>(v8366), (((((~(v8360) & ~(v8364)) == 1) ? 0x1 : 0x0) | (((v8347 == 1) ? 0x1 : 0x0) & ((((~(v8081) & ~(v8085)) == 1) ? 0x1 : 0x0) | (((v8118 == 1) ? 0x1 : 0x0) & (((~(v7913) & ~(v7917)) == 1) ? 0x1 : 0x0))))) ^ ((((v8289 == 1) ? 0x1 : 0x0) | (((v8274 == 1) ? 0x1 : 0x0) & (((v8029 == 1) ? 0x1 : 0x0) | (((v8049 == 1) ? 0x1 : 0x0) & v7934)))) ^ (extract<7:0>(v8240) ^ 0xae))))
  t160 = concat(extract<63:8>(v8366), ~((((((~(v8360) & ~(v8364)) == 1) ? 0x1 : 0x0) | (((v8347 == 1) ? 0x1 : 0x0) & ((((~(v8081) & ~(v8085)) == 1) ? 0x1 : 0x0) | (((v8118 == 1) ? 0x1 : 0x0) & (((~(v7913) & ~(v7917)) == 1) ? 0x1 : 0x0))))) ^ ((((v8289 == 1) ? 0x1 : 0x0) | (((v8274 == 1) ? 0x1 : 0x0) & (((v8029 == 1) ? 0x1 : 0x0) | (((v8049 == 1) ? 0x1 : 0x0) & v7934)))) ^ (extract<7:0>(v8240) ^ 0xae)))))
  t161 = zext<?>(v8417)
  t162 = (v8418 << 0x3f)
  t163 = ((extract<0:0>((v8215 >> 0x3f)) == 0) ? v8215 : (v8215 & (v8215 - 0x8000000000000000)))
  t164 = (v8428 | v8420)
  t165 = (v8437 - v8430)
  t166 = (v8545 + v8430)
  t167 = (v8623 + v8621)
  t168 = (v8623 * v8615)
  t169 = (v8625 + v8637)
  t170 = (v8627 + v8637)
  t171 = (v8667 + v8621)
  t172 = (v8902 & v9233)
  t173 = (v9242 | v9235)
  t174 = (v9253 * v9244)
  t175 = (v9244 * v9267)
  t176 = (v9299 + v9291)
  t177 = (v9209 + v9291)
  t178 = (v9333 + v9323)
  t179 = zext<?>(v9417)
  t180 = zext<?>(v9422)
  t181 = zext<?>(v9432)
  t182 = zext<?>(v9435)
  t183 = zext<?>(v9443)
  t184 = zext<?>(v9452)
  t185 = zext<?>(v9461)
  t186 = zext<?>(v9469)
  t187 = zext<?>(v9478)
  t188 = zext<?>(v9481)
  t189 = zext<?>(v9490)
  t190 = (v9498 >> 0x16)
  t191 = zext<?>(v9507)
  t192 = zext<?>(v9510)
  t193 = zext<?>(v9522)
  t194 = concat(0x0, (((~(v9539) & ~(v9543)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v9555)
  t196 = zext<?>(v9566)
  t197 = zext<?>(v9575)
  t198 = (v9576 << 0x16)
  t199 = (v9491 | v9586)
  t200 = zext<?>(v9600)
  t201 = zext<?>(v9608)
  t202 = (v9616 >> 0x2c)
  t203 = (v9415 >> 0x2b)
  t204 = zext<?>(v9632)
  t205 = concat(0x0, (((~(v9649) & ~(v9653)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v9659)
  t207 = zext<?>(v9667)
  t208 = concat(0x0, ((v9688 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v9692)
  t210 = zext<?>(v9700)
  t211 = zext<?>(v9708)
  t212 = zext<?>(v9725)
  t213 = zext<?>(v9734)
  t214 = zext<?>(v9743)
  t215 = (v9744 << 0x2c)
  t216 = (v9593 & v9759)
  t217 = (v9761 | v9752)
  t218 = (v9777 * v9775)
  t219 = (v9768 * v9789)
  t220 = (v9815 + v9823)
  t221 = (v9823 * v9775)
  t222 = (v9827 + v9815)
  t223 = (v10012 + v10004)
  t224 = concat(0x0, (((~(v10041) & ~(v10045)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v10051)
  t226 = (v10060 << 0x15)
  t227 = (v10037 | v10062)
  t228 = concat(0x0, ((v10088 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v10092)
  t230 = zext<?>(v10100)
  t231 = (v10069 & v10109)
  t232 = zext<?>(v10118)
  t233 = (v10101 << 0x2a)
  t234 = (v10111 | v10126)
  t235 = concat(extract<63:8>(v10126), ((v10145 == 1) ? 0x1 : 0x0))
  t236 = concat(0x0, ((((~(v10041) & ~(v10045)) == 1) ? 0x1 : 0x0) & ((v10145 == 1) ? 0x1 : 0x0)))
  t237 = concat(0x0, (((((~(v10041) & ~(v10045)) == 1) ? 0x1 : 0x0) & ((v10145 == 1) ? 0x1 : 0x0)) ^ v4527))
  t238 = zext<?>(v10164)
  t239 = (v10165 << 0x3f)
  t240 = ((extract<0:0>((v10133 >> 0x3f)) == 0) ? v10133 : (v10133 & (v10133 - 0x8000000000000000)))
  t241 = (v10175 | v10167)
  t242 = (v10177 * v9960)
  t243 = (v10184 + v10004)
  t244 = (v10004 + v10210)
  t245 = (v10298 - v10210)
  t246 = (v10308 + v10210)
  t247 = (v10518 + v7626)
  t248 = (v11030 + v11238)
  t249 = (v11731 * v11729)
  t250 = (v11733 + v11215)
  t251 = (v11825 * v11827)
  t252 = (v11835 ^ v11833)
  t253 = (v11837 * v11833)
  t254 = (v11848 >> 0x3c)
  t255 = (v11857 >> 0x20)
  t256 = (v11859 >> (zext<64>(extract<7:0>(v11850)) & 0x3f))
  t257 = (v11886 ^ v11873)
  t258 = (v11888 * v11873)
  t259 = (v11899 >> 0x3c)
  t260 = (v11908 >> 0x20)
  t261 = (v11910 >> (zext<64>(extract<7:0>(v11901)) & 0x3f))
  t262 = (v11866 ^ v11844)
  t263 = (v11924 * v11833)
  t264 = (v11917 ^ v11895)
  t265 = (v11935 * v11873)
  t266 = (v11948 ^ v11946)
  t267 = (v11950 * v11946)
  t268 = (v11961 >> 0x3c)
  t269 = (v11970 >> 0x20)
  t270 = (v11972 >> (zext<64>(extract<7:0>(v11963)) & 0x3f))
  t271 = (v11979 ^ v11957)
  t272 = (v11986 * v11946)
  t273 = (v11993 ^ v11942)
  t274 = (v12006 ^ v12004)
  t275 = (v12019 * v12004)
  t276 = (v12030 >> 0x3c)
  t277 = (v12039 >> 0x20)
  t278 = (v12041 >> (zext<64>(extract<7:0>(v12032)) & 0x3f))
  t279 = (v12055 ^ v11997)
  t280 = (v12048 ^ v12026)
  t281 = (v12064 * v12004)
  t282 = (v12071 ^ v11942)
  t283 = (v12082 ^ v12075)
  t284 = (v11827 * v12120)
  t285 = (v11737 + v12122)
  t286 = (v11931 ^ v11942)
  t287 = (v12250 + v12232)
  t288 = (v12084 | v12057)
  t289 = concat(0x0, ((v12272 == 1) ? 0x1 : 0x0))
  t290 = (v11829 ^ v12276)
  t291 = (v12278 * v12276)
  t292 = (v12289 >> 0x3c)
  t293 = (v12298 >> 0x20)
  t294 = (v12300 >> (zext<64>(extract<7:0>(v12291)) & 0x3f))
  t295 = (v12307 ^ v12285)
  t296 = (v12314 * v12276)
  t297 = (v12321 ^ v11942)
  t298 = concat(0x0, ((v12340 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v12346)
  t300 = (v12369 ^ v12365)
  t301 = (v12371 * v12365)
  t302 = (v12382 >> 0x3c)
  t303 = (v12391 >> 0x20)
  t304 = (v12393 >> (zext<64>(extract<7:0>(v12384)) & 0x3f))
  t305 = (v12409 ^ v12407)
  t306 = (v12411 * v12407)
  t307 = (v12422 >> 0x3c)
  t308 = (v12431 >> 0x20)
  t309 = (v12433 >> (zext<64>(extract<7:0>(v12424)) & 0x3f))
  t310 = (v12400 ^ v12378)
  t311 = (v12447 * v12365)
  t312 = (v12440 ^ v12418)
  t313 = (v12458 * v12407)
  t314 = (v12454 ^ v12465)
  t315 = (v12476 ^ v12469)
  t316 = (v12487 ^ v12485)
  t317 = (v12489 * v12485)
  t318 = (v12500 >> 0x3c)
  t319 = (v12509 >> 0x20)
  t320 = (v12511 >> (zext<64>(extract<7:0>(v12502)) & 0x3f))
  t321 = (v12518 ^ v12496)
  t322 = (v12525 * v12485)
  t323 = (v12532 ^ v12465)
  t324 = (v12543 ^ v12536)
  t325 = (v12554 ^ v12552)
  t326 = (v12556 * v12552)
  t327 = (v12567 >> 0x3c)
  t328 = (v12576 >> 0x20)
  t329 = (v12578 >> (zext<64>(extract<7:0>(v12569)) & 0x3f))
  t330 = (v12545 | v12478)
  t331 = (v12585 ^ v12563)
  t332 = (v12599 * v12552)
  t333 = (v12606 ^ v12465)
  t334 = (v12617 ^ v12610)
  t335 = (v12252 * v12347)
  t336 = (v12654 - v12626)
  t337 = (v12619 | v12592)
  t338 = concat(0x0, ((v12673 == 1) ? 0x1 : 0x0))
  t339 = (v12701 ^ v12699)
  t340 = (v12703 * v12699)
  t341 = (v12714 >> 0x3c)
  t342 = (v12723 >> 0x20)
  t343 = (v12725 >> (zext<64>(extract<7:0>(v12716)) & 0x3f))
  t344 = (v12732 ^ v12710)
  t345 = (v12739 * v12699)
  t346 = (v12746 ^ v12465)
  t347 = (v12776 - v12768)
  t348 = (v12786 + v12778)
  t349 = (v13008 - v12842)
  t350 = (v13196 - v12842)
  t351 = (v13219 + v13211)
  t352 = (v13519 - v13511)
  t353 = (v13623 - v12842)
  t354 = (v13683 + v13675)
  t355 = (v13511 + v10764)
  t356 = (v13709 + v13701)
  t357 = (v12367 + v13755)
  t358 = (v13774 * v13776)
  t359 = (v13793 * v13776)
  t360 = (v13819 * v13757)
  t361 = (v13755 - v13821)
  t362 = (v13833 + v13825)
  t363 = (v13849 + v13843)
  t364 = (v13884 + v13876)
  t365 = (v13757 - v13868)
  t366 = (v13868 + v13898)
  t367 = (v14139 + v14141)
  t368 = (v14139 & 0xffffffffffffff00)
  t369 = (v14152 | v14145)
  t370 = (v13810 * v14143)
  t371 = (v14167 * v14154)
  t372 = (v14141 - v14163)
  t373 = (v14169 + v14173)
  t374 = (v14173 + v14154)
  t375 = (v14161 * v14207)
  t376 = (v14005 - v14209)
  t377 = (v14207 - v14209)
  t378 = (v14209 + v14203)
  t379 = (v14328 + v14330)
  t380 = (v14365 + v14357)
  t381 = (v14411 + v14392)
  t382 = (v14563 - v14561)
  t383 = (v14681 * v14683)
  t384 = (v14143 - v14163)
  t385 = (v14163 + v14782)
  t386 = (v14950 + v14952)
  t387 = (v14956 - v14954)
  t388 = (v14966 + v14958)
  t389 = (v14990 - v14988)
  t390 = (v15012 - v15004)
  t391 = (v15032 + v15030)
  t392 = (v15050 + v15042)
  t393 = (v15083 + v12750)
  t394 = (v15241 + v15233)
  t395 = (v15255 + v15137)
  t396 = (v15297 + v15289)
  t397 = (v15299 + v13734)
  t398 = (v15527 * v15525)
  t399 = (v15533 >> 0x20)
  t400 = (v15542 >> 0x3c)
  t401 = (v15535 >> (zext<64>(extract<7:0>(v15544)) & 0x3f))
  t402 = (v15551 ^ v15529)
  t403 = (v15560 * v15525)
  t404 = (v15567 ^ v15397)
  t405 = (v15578 * v15571)
  t406 = (v15584 ^ v15580)
  t407 = concat(extract<63:8>(v15586), 0x0)
  t408 = concat(extract<63:8>(v15586), 0x8)
  t409 = extract<63:56>(v2048)
  t410 = extract<55:48>(v2048)
  t411 = extract<47:40>(v2048)
  t412 = extract<39:32>(v2048)
  t413 = extract<31:24>(v2048)
  t414 = extract<23:16>(v2048)
  t415 = extract<15:8>(v2048)
  t416 = extract<63:56>(v2050)
  t417 = extract<55:48>(v2050)
  t418 = extract<47:40>(v2050)
  t419 = extract<39:32>(v2050)
  t420 = extract<31:24>(v2050)
  t421 = extract<23:16>(v2050)
  t422 = extract<15:8>(v2050)
  t423 = extract<63:56>(v2054)
  t424 = extract<55:48>(v2054)
  t425 = extract<47:40>(v2054)
  t426 = extract<39:32>(v2054)
  t427 = extract<31:24>(v2054)
  t428 = extract<23:16>(v2054)
  t429 = extract<15:8>(v2054)
  t430 = extract<63:56>(v2058)
  t431 = extract<55:48>(v2058)
  t432 = extract<47:40>(v2058)
  t433 = extract<39:32>(v2058)
  t434 = extract<31:24>(v2058)
  t435 = extract<23:16>(v2058)
  t436 = extract<15:8>(v2058)
  t437 = extract<63:56>(v2056)
  t438 = extract<55:48>(v2056)
  t439 = extract<47:40>(v2056)
  t440 = extract<39:32>(v2056)
  t441 = extract<31:24>(v2056)
  t442 = extract<23:16>(v2056)
  t443 = extract<15:8>(v2056)
  t444 = extract<63:56>(v2051)
  t445 = extract<55:48>(v2051)
  t446 = extract<47:40>(v2051)
  t447 = extract<39:32>(v2051)
  t448 = extract<31:24>(v2051)
  t449 = extract<23:16>(v2051)
  t450 = extract<15:8>(v2051)
  t451 = extract<63:56>(v2053)
  t452 = extract<55:48>(v2053)
  t453 = extract<47:40>(v2053)
  t454 = extract<39:32>(v2053)
  t455 = extract<31:24>(v2053)
  t456 = extract<23:16>(v2053)
  t457 = extract<15:8>(v2053)
  t458 = extract<63:56>(v2055)
  t459 = extract<55:48>(v2055)
  t460 = extract<47:40>(v2055)
  t461 = extract<39:32>(v2055)
  t462 = extract<31:24>(v2055)
  t463 = extract<23:16>(v2055)
  t464 = extract<15:8>(v2055)
  t465 = extract<63:56>(v2057)
  t466 = extract<55:48>(v2057)
  t467 = extract<47:40>(v2057)
  t468 = extract<39:32>(v2057)
  t469 = extract<31:24>(v2057)
  t470 = extract<23:16>(v2057)
  t471 = extract<15:8>(v2057)
  t472 = extract<63:56>(v2403)
  t473 = extract<55:48>(v2403)
  t474 = extract<47:40>(v2403)
  t475 = extract<39:32>(v2403)
  t476 = extract<31:24>(v2403)
  t477 = extract<23:16>(v2403)
  t478 = extract<15:8>(v2403)
  t479 = extract<63:56>(v2059)
  t480 = extract<55:48>(v2059)
  t481 = extract<47:40>(v2059)
  t482 = extract<39:32>(v2059)
  t483 = extract<31:24>(v2059)
  t484 = extract<23:16>(v2059)
  t485 = extract<15:8>(v2059)
  t486 = extract<63:56>(v2049)
  t487 = extract<55:48>(v2049)
  t488 = extract<47:40>(v2049)
  t489 = extract<39:32>(v2049)
  t490 = extract<31:24>(v2049)
  t491 = extract<23:16>(v2049)
  t492 = extract<15:8>(v2049)
  t493 = extract<63:56>(v2986)
  t494 = extract<55:48>(v2986)
  t495 = extract<47:40>(v2986)
  t496 = extract<39:32>(v2986)
  t497 = extract<31:24>(v2986)
  t498 = extract<23:16>(v2986)
  t499 = extract<15:8>(v2986)
  t500 = extract<63:56>(v3003)
  t501 = extract<55:48>(v3003)
  t502 = extract<47:40>(v3003)
  t503 = extract<39:32>(v3003)
  t504 = extract<31:24>(v3003)
  t505 = extract<23:16>(v3003)
  t506 = extract<15:8>(v3003)
  t507 = extract<63:56>(v3016)
  t508 = extract<55:48>(v3016)
  t509 = extract<47:40>(v3016)
  t510 = extract<39:32>(v3016)
  t511 = extract<31:24>(v3016)
  t512 = extract<23:16>(v3016)
  t513 = extract<15:8>(v3016)
  t514 = extract<63:56>(v3066)
  t515 = extract<55:48>(v3066)
  t516 = extract<47:40>(v3066)
  t517 = extract<39:32>(v3066)
  t518 = extract<31:24>(v3066)
  t519 = extract<23:16>(v3066)
  t520 = extract<15:8>(v3066)
  t521 = extract<63:56>(v3079)
  t522 = extract<55:48>(v3079)
  t523 = extract<47:40>(v3079)
  t524 = extract<39:32>(v3079)
  t525 = extract<31:24>(v3079)
  t526 = extract<23:16>(v3079)
  t527 = extract<15:8>(v3079)
  t528 = extract<63:56>(v3092)
  t529 = extract<55:48>(v3092)
  t530 = extract<47:40>(v3092)
  t531 = extract<39:32>(v3092)
  t532 = extract<31:24>(v3092)
  t533 = extract<23:16>(v3092)
  t534 = extract<15:8>(v3092)
  t535 = extract<63:56>(v3105)
  t536 = extract<55:48>(v3105)
  t537 = extract<47:40>(v3105)
  t538 = extract<39:32>(v3105)
  t539 = extract<31:24>(v3105)
  t540 = extract<23:16>(v3105)
  t541 = extract<15:8>(v3105)
  t542 = extract<31:0>(v4151)
  t543 = (v4153 & 0x1fffff)
  t544 = (v4166 & 0x1fffff)
  t545 = extract<63:56>(v4172)
  t546 = extract<55:48>(v4172)
  t547 = extract<47:40>(v4172)
  t548 = extract<39:32>(v4172)
  t549 = extract<31:24>(v4171)
  t550 = extract<23:16>(v4171)
  t551 = extract<15:8>(v4171)
  t552 = extract<31:0>(v4210)
  t553 = (v4217 & 0x1fffff)
  t554 = (v4241 & 0x1fffff)
  t555 = extract<63:56>(v4220)
  t556 = extract<55:48>(v4220)
  t557 = extract<47:40>(v4220)
  t558 = extract<39:32>(v4220)
  t559 = extract<31:24>(v4220)
  t560 = extract<23:16>(v4220)
  t561 = extract<15:8>(v4220)
  t562 = extract<31:0>(v4220)
  t563 = (v4292 & 0x1fffff)
  t564 = extract<31:0>(v4279)
  t565 = (v4319 & 0x1fffff)
  t566 = extract<63:56>(v4354)
  t567 = extract<55:48>(v4354)
  t568 = extract<47:40>(v4354)
  t569 = extract<39:32>(v4354)
  t570 = extract<31:24>(v4354)
  t571 = extract<23:16>(v4354)
  t572 = extract<15:8>(v4354)
  t573 = extract<31:0>(v4354)
  t574 = (v4372 & 0x1fffff)
  t575 = (v4222 - v4301)
  t576 = extract<31:0>(v4416)
  t577 = extract<31:0>((v4444 + v4393))
  t578 = (v4451 & 0x1fffff)
  t579 = (v4344 - v4301)
  t580 = ((v4390 + v4443) + zext<?>(v4464))
  t581 = (v4470 & 0x1fffff)
  t582 = extract<63:56>(v4512)
  t583 = extract<55:48>(v4512)
  t584 = extract<47:40>(v4512)
  t585 = extract<39:32>(v4512)
  t586 = extract<31:24>(v4512)
  t587 = extract<23:16>(v4512)
  t588 = extract<15:8>(v4512)
  t589 = extract<31:0>(v4512)
  t590 = (v4454 - v4504)
  t591 = (v4375 - v4454)
  t592 = (((((v4587 == 1) ? 0x1 : 0x0) & (((~(v4410) & ~(v4414)) == 1) ? 0x1 : 0x0)) | (((~(v4559) & ~(v4563)) == 1) ? 0x1 : 0x0)) ^ ((((~(v4542) & ~(v4546)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4512)))
  t593 = zext<?>(v4612)
  t594 = extract<63:56>(v4626)
  t595 = extract<55:48>(v4626)
  t596 = extract<47:40>(v4626)
  t597 = extract<39:32>(v4626)
  t598 = extract<31:24>(v4626)
  t599 = extract<23:16>(v4626)
  t600 = extract<15:8>(v4626)
  t601 = extract<63:56>(v4762)
  t602 = extract<55:48>(v4762)
  t603 = extract<47:40>(v4762)
  t604 = extract<39:32>(v4762)
  t605 = extract<31:24>(v4762)
  t606 = extract<23:16>(v4762)
  t607 = extract<15:8>(v4762)
  t608 = (v4936 - v4943)
  t609 = (extract<31:0>(v4955) & extract<31:0>(v4885))
  t610 = extract<63:56>(v4958)
  t611 = extract<55:48>(v4958)
  t612 = extract<47:40>(v4958)
  t613 = extract<39:32>(v4958)
  t614 = extract<31:24>(v4957)
  t615 = extract<23:16>(v4957)
  t616 = extract<15:8>(v4957)
  t617 = extract<63:56>(v7626)
  t618 = extract<55:48>(v7626)
  t619 = extract<47:40>(v7626)
  t620 = extract<39:32>(v7626)
  t621 = extract<31:24>(v7626)
  t622 = extract<23:16>(v7626)
  t623 = extract<15:8>(v7626)
  t624 = extract<31:0>(v7784)
  t625 = (v7786 & 0x52a1e)
  t626 = (v7789 + v7789)
  t627 = extract<31:0>((v7784 + v7782))
  t628 = (v7806 & 0x1fffff)
  t629 = -(v7797)
  t630 = extract<31:0>((v7784 + v7820))
  t631 = (v7828 + 0x52a1e)
  t632 = (v7831 & 0x1fffff)
  t633 = extract<63:56>(v7850)
  t634 = extract<55:48>(v7850)
  t635 = extract<47:40>(v7850)
  t636 = extract<39:32>(v7850)
  t637 = extract<31:24>(v7850)
  t638 = extract<23:16>(v7850)
  t639 = extract<15:8>(v7850)
  t640 = (extract<31:0>(v7872) & 0xa25e4)
  t641 = (v7811 - 0x52a1e)
  t642 = (v7840 - v7811)
  t643 = extract<31:0>((v7902 + v7857))
  t644 = extract<31:0>((v7922 + v7937))
  t645 = (v7939 - v7879)
  t646 = (v7944 - extract<31:0>(v7919))
  t647 = (v7939 & 0x1fffff)
  t648 = (v7953 & 0x1fffff)
  t649 = (extract<31:0>(v8005) & 0x199f32)
  t650 = (v7980 - 0x512f2)
  t651 = (v7921 & 0x1fffff)
  t652 = extract<31:0>(v8051)
  t653 = (v8053 & extract<31:0>(v7924))
  t654 = (v8056 | extract<31:0>(v8035))
  t655 = (v7988 - v7980)
  t656 = (v7879 | extract<31:0>(v7919))
  t657 = -(v8089)
  t658 = (v8097 & 0x1fffff)
  t659 = (v8064 + extract<31:0>(v7998))
  t660 = extract<31:0>(v8120)
  t661 = (v8131 & extract<31:0>(v7919))
  t662 = (v8134 | extract<31:0>(v8087))
  t663 = (0x1ccf99 + v8122)
  t664 = (v8152 & 0x1fffff)
  t665 = (v8152 - v8012)
  t666 = (v8173 - v8142)
  t667 = (0x1fffff & v8182)
  t668 = (extract<31:0>(v8233) ^ extract<31:0>(v8226))
  t669 = (v8122 & 0x1fffff)
  t670 = (v8165 - 0x1ccf99)
  t671 = (v8142 | v8012)
  t672 = -(v8325)
  t673 = (v8333 & 0x1fffff)
  t674 = (v8191 - v8165)
  t675 = extract<63:56>(v8366)
  t676 = extract<55:48>(v8366)
  t677 = extract<47:40>(v8366)
  t678 = extract<39:32>(v8366)
  t679 = extract<31:24>(v8366)
  t680 = extract<23:16>(v8366)
  t681 = extract<15:8>(v8366)
  t682 = ~((((((~(v8360) & ~(v8364)) == 1) ? 0x1 : 0x0) | (((v8347 == 1) ? 0x1 : 0x0) & ((((~(v8081) & ~(v8085)) == 1) ? 0x1 : 0x0) | (((v8118 == 1) ? 0x1 : 0x0) & (((~(v7913) & ~(v7917)) == 1) ? 0x1 : 0x0))))) ^ ((((v8289 == 1) ? 0x1 : 0x0) | (((v8274 == 1) ? 0x1 : 0x0) & (((v8029 == 1) ? 0x1 : 0x0) | (((v8049 == 1) ? 0x1 : 0x0) & v7934)))) ^ (extract<7:0>(v8240) ^ 0xae))))
  t683 = zext<?>(v8416)
  t684 = extract<63:56>(v8549)
  t685 = extract<55:48>(v8549)
  t686 = extract<47:40>(v8549)
  t687 = extract<39:32>(v8549)
  t688 = extract<31:24>(v8549)
  t689 = extract<23:16>(v8549)
  t690 = extract<15:8>(v8549)
  t691 = extract<63:56>(v9396)
  t692 = extract<55:48>(v9396)
  t693 = extract<47:40>(v9396)
  t694 = extract<39:32>(v9396)
  t695 = extract<31:24>(v9396)
  t696 = extract<23:16>(v9396)
  t697 = extract<15:8>(v9396)
  t698 = extract<31:0>(v9415)
  t699 = (v9417 & 0x3fffff)
  t700 = (v9432 & 0x1483e6)
  t701 = (v9435 + v9435)
  t702 = (0x1483e6 + extract<31:0>(v9415))
  t703 = (v9452 & 0x3fffff)
  t704 = -(v9443)
  t705 = extract<31:0>((v9415 + v9470))
  t706 = (v9478 + 0x1483e6)
  t707 = (v9481 & 0x3fffff)
  t708 = extract<31:0>(v9500)
  t709 = (v9507 & 0x3fffff)
  t710 = (extract<31:0>(v9520) & 0x2d5a36)
  t711 = (v9490 - v9461)
  t712 = (v9461 - v9422)
  t713 = ((extract<31:0>(v9500) + 0x36ad1b) + zext<?>(v9549))
  t714 = (v9555 - v9522)
  t715 = (v9566 - extract<31:0>(v9545))
  t716 = (v9575 & 0x3fffff)
  t717 = (v9555 & 0x3fffff)
  t718 = (extract<31:0>(v9625) & 0x48cf3)
  t719 = (v9600 - v9608)
  t720 = (v9522 | extract<31:0>(v9545))
  t721 = -(v9659)
  t722 = (v9667 & 0x3fffff)
  t723 = (extract<31:0>(v9690) & extract<31:0>(v9545))
  t724 = (v9692 | extract<31:0>(v9655))
  t725 = (v9700 + v9632)
  t726 = (v9608 - v9510)
  t727 = (extract<31:0>(v9618) + zext<?>(v9719))
  t728 = (v9725 - v9708)
  t729 = (v9734 + 0xa4679)
  t730 = -(v4171)
  t731 = (extract<31:0>(v10049) + extract<31:0>(v10047))
  t732 = (v10051 & 0x1fffff)
  t733 = (extract<31:0>(v10090) & extract<31:0>(v10047))
  t734 = (v10092 + extract<31:0>(v4354))
  t735 = (v10051 | v10100)
  t736 = (v10118 & 0x1fffff)
  t737 = (((((~(v10041) & ~(v10045)) == 1) ? 0x1 : 0x0) & ((v10145 == 1) ? 0x1 : 0x0)) ^ v4527)
  t738 = zext<?>(v10163)
  t739 = extract<63:56>(v10387)
  t740 = extract<55:48>(v10387)
  t741 = extract<47:40>(v10387)
  t742 = extract<39:32>(v10387)
  t743 = extract<31:24>(v10387)
  t744 = extract<23:16>(v10387)
  t745 = extract<15:8>(v10387)
  t746 = extract<63:56>(v10426)
  t747 = extract<55:48>(v10426)
  t748 = extract<47:40>(v10426)
  t749 = extract<39:32>(v10426)
  t750 = extract<31:24>(v10426)
  t751 = extract<23:16>(v10426)
  t752 = extract<15:8>(v10426)
  t753 = extract<63:56>(v9895)
  t754 = extract<55:48>(v9895)
  t755 = extract<47:40>(v9895)
  t756 = extract<39:32>(v9895)
  t757 = extract<31:24>(v9895)
  t758 = extract<23:16>(v9895)
  t759 = extract<15:8>(v9895)
  t760 = extract<63:56>(v10320)
  t761 = extract<55:48>(v10320)
  t762 = extract<47:40>(v10320)
  t763 = extract<39:32>(v10320)
  t764 = extract<31:24>(v10320)
  t765 = extract<23:16>(v10320)
  t766 = extract<15:8>(v10320)
  t767 = extract<63:56>(v10737)
  t768 = extract<55:48>(v10737)
  t769 = extract<47:40>(v10737)
  t770 = extract<39:32>(v10737)
  t771 = extract<31:24>(v10737)
  t772 = extract<23:16>(v10737)
  t773 = extract<15:8>(v10737)
  t774 = extract<63:56>(v10777)
  t775 = extract<55:48>(v10777)
  t776 = extract<47:40>(v10777)
  t777 = extract<39:32>(v10777)
  t778 = extract<31:24>(v10777)
  t779 = extract<23:16>(v10777)
  t780 = extract<15:8>(v10777)
  t781 = extract<63:56>(v10950)
  t782 = extract<55:48>(v10950)
  t783 = extract<47:40>(v10950)
  t784 = extract<39:32>(v10950)
  t785 = extract<31:24>(v10950)
  t786 = extract<23:16>(v10950)
  t787 = extract<15:8>(v10950)
  t788 = extract<63:56>(v10978)
  t789 = extract<55:48>(v10978)
  t790 = extract<47:40>(v10978)
  t791 = extract<39:32>(v10978)
  t792 = extract<31:24>(v10978)
  t793 = extract<23:16>(v10978)
  t794 = extract<15:8>(v10978)
  t795 = extract<63:56>(v10991)
  t796 = extract<55:48>(v10991)
  t797 = extract<47:40>(v10991)
  t798 = extract<39:32>(v10991)
  t799 = extract<31:24>(v10991)
  t800 = extract<23:16>(v10991)
  t801 = extract<15:8>(v10991)
  t802 = extract<63:56>(v11017)
  t803 = extract<55:48>(v11017)
  t804 = extract<47:40>(v11017)
  t805 = extract<39:32>(v11017)
  t806 = extract<31:24>(v11017)
  t807 = extract<23:16>(v11017)
  t808 = extract<15:8>(v11017)
  t809 = extract<63:56>(v11253)
  t810 = extract<55:48>(v11253)
  t811 = extract<47:40>(v11253)
  t812 = extract<39:32>(v11253)
  t813 = extract<31:24>(v11253)
  t814 = extract<23:16>(v11253)
  t815 = extract<15:8>(v11253)
  t816 = extract<63:56>(v11739)
  t817 = extract<55:48>(v11739)
  t818 = extract<47:40>(v11739)
  t819 = extract<39:32>(v11739)
  t820 = extract<31:24>(v11739)
  t821 = extract<23:16>(v11739)
  t822 = extract<15:8>(v11739)
  t823 = extract<63:56>(v11829)
  t824 = extract<55:48>(v11829)
  t825 = extract<47:40>(v11829)
  t826 = extract<39:32>(v11829)
  t827 = extract<31:24>(v11829)
  t828 = extract<23:16>(v11829)
  t829 = extract<15:8>(v11829)
  t830 = extract<63:56>(v12122)
  t831 = extract<55:48>(v12122)
  t832 = extract<47:40>(v12122)
  t833 = extract<39:32>(v12122)
  t834 = extract<31:24>(v12122)
  t835 = extract<23:16>(v12122)
  t836 = extract<15:8>(v12122)
  t837 = extract<63:56>(v12137)
  t838 = extract<55:48>(v12137)
  t839 = extract<47:40>(v12137)
  t840 = extract<39:32>(v12137)
  t841 = extract<31:24>(v12137)
  t842 = extract<23:16>(v12137)
  t843 = extract<15:8>(v12137)
  t844 = extract<63:56>(v12232)
  t845 = extract<55:48>(v12232)
  t846 = extract<47:40>(v12232)
  t847 = extract<39:32>(v12232)
  t848 = extract<31:24>(v12232)
  t849 = extract<23:16>(v12232)
  t850 = extract<15:8>(v12232)
  t851 = (v12325 - v12332)
  t852 = (extract<31:0>(v12344) & extract<31:0>(v12274))
  t853 = extract<63:56>(v12347)
  t854 = extract<55:48>(v12347)
  t855 = extract<47:40>(v12347)
  t856 = extract<39:32>(v12347)
  t857 = extract<31:24>(v12346)
  t858 = extract<23:16>(v12346)
  t859 = extract<15:8>(v12346)
  t860 = extract<63:56>(v12750)
  t861 = extract<55:48>(v12750)
  t862 = extract<47:40>(v12750)
  t863 = extract<39:32>(v12750)
  t864 = extract<31:24>(v12750)
  t865 = extract<23:16>(v12750)
  t866 = extract<15:8>(v12750)
  t867 = extract<63:56>(v13734)
  t868 = extract<55:48>(v13734)
  t869 = extract<47:40>(v13734)
  t870 = extract<39:32>(v13734)
  t871 = extract<31:24>(v13734)
  t872 = extract<23:16>(v13734)
  t873 = extract<15:8>(v13734)
  t874 = extract<63:56>(v13778)
  t875 = extract<55:48>(v13778)
  t876 = extract<47:40>(v13778)
  t877 = extract<39:32>(v13778)
  t878 = extract<31:24>(v13778)
  t879 = extract<23:16>(v13778)
  t880 = extract<15:8>(v13778)
  t881 = extract<63:56>(v13795)
  t882 = extract<55:48>(v13795)
  t883 = extract<47:40>(v13795)
  t884 = extract<39:32>(v13795)
  t885 = extract<31:24>(v13795)
  t886 = extract<23:16>(v13795)
  t887 = extract<15:8>(v13795)
  t888 = extract<63:56>(v13742)
  t889 = extract<55:48>(v13742)
  t890 = extract<47:40>(v13742)
  t891 = extract<39:32>(v13742)
  t892 = extract<31:24>(v13742)
  t893 = extract<23:16>(v13742)
  t894 = extract<15:8>(v13742)
  t895 = extract<63:56>(v13971)
  t896 = extract<55:48>(v13971)
  t897 = extract<47:40>(v13971)
  t898 = extract<39:32>(v13971)
  t899 = extract<31:24>(v13971)
  t900 = extract<23:16>(v13971)
  t901 = extract<15:8>(v13971)
  t902 = extract<63:56>(v14213)
  t903 = extract<55:48>(v14213)
  t904 = extract<47:40>(v14213)
  t905 = extract<39:32>(v14213)
  t906 = extract<31:24>(v14213)
  t907 = extract<23:16>(v14213)
  t908 = extract<15:8>(v14213)
  t909 = extract<63:56>(v14392)
  t910 = extract<55:48>(v14392)
  t911 = extract<47:40>(v14392)
  t912 = extract<39:32>(v14392)
  t913 = extract<31:24>(v14392)
  t914 = extract<23:16>(v14392)
  t915 = extract<15:8>(v14392)
  t916 = extract<63:56>(v14471)
  t917 = extract<55:48>(v14471)
  t918 = extract<47:40>(v14471)
  t919 = extract<39:32>(v14471)
  t920 = extract<31:24>(v14471)
  t921 = extract<23:16>(v14471)
  t922 = extract<15:8>(v14471)
  t923 = extract<63:56>(v14579)
  t924 = extract<55:48>(v14579)
  t925 = extract<47:40>(v14579)
  t926 = extract<39:32>(v14579)
  t927 = extract<31:24>(v14579)
  t928 = extract<23:16>(v14579)
  t929 = extract<15:8>(v14579)
  t930 = extract<63:56>(v14730)
  t931 = extract<55:48>(v14730)
  t932 = extract<47:40>(v14730)
  t933 = extract<39:32>(v14730)
  t934 = extract<31:24>(v14730)
  t935 = extract<23:16>(v14730)
  t936 = extract<15:8>(v14730)
  t937 = extract<63:56>(v14796)
  t938 = extract<55:48>(v14796)
  t939 = extract<47:40>(v14796)
  t940 = extract<39:32>(v14796)
  t941 = extract<31:24>(v14796)
  t942 = extract<23:16>(v14796)
  t943 = extract<15:8>(v14796)
  t944 = extract<63:56>(v14931)
  t945 = extract<55:48>(v14931)
  t946 = extract<47:40>(v14931)
  t947 = extract<39:32>(v14931)
  t948 = extract<31:24>(v14931)
  t949 = extract<23:16>(v14931)
  t950 = extract<15:8>(v14931)
  t951 = extract<63:56>(v15064)
  t952 = extract<55:48>(v15064)
  t953 = extract<47:40>(v15064)
  t954 = extract<39:32>(v15064)
  t955 = extract<31:24>(v15064)
  t956 = extract<23:16>(v15064)
  t957 = extract<15:8>(v15064)
  t958 = extract<63:56>(v15377)
  t959 = extract<55:48>(v15377)
  t960 = extract<47:40>(v15377)
  t961 = extract<39:32>(v15377)
  t962 = extract<31:24>(v15377)
  t963 = extract<23:16>(v15377)
  t964 = extract<15:8>(v15377)
  t965 = extract<63:56>(v15375)
  t966 = extract<55:48>(v15375)
  t967 = extract<47:40>(v15375)
  t968 = extract<39:32>(v15375)
  t969 = extract<31:24>(v15375)
  t970 = extract<23:16>(v15375)
  t971 = extract<15:8>(v15375)
  t972 = extract<63:56>(v15361)
  t973 = extract<55:48>(v15361)
  t974 = extract<47:40>(v15361)
  t975 = extract<39:32>(v15361)
  t976 = extract<31:24>(v15361)
  t977 = extract<23:16>(v15361)
  t978 = extract<15:8>(v15361)
  t979 = extract<63:56>(v15383)
  t980 = extract<55:48>(v15383)
  t981 = extract<47:40>(v15383)
  t982 = extract<39:32>(v15383)
  t983 = extract<31:24>(v15383)
  t984 = extract<23:16>(v15383)
  t985 = extract<15:8>(v15383)
  t986 = extract<63:56>(v15391)
  t987 = extract<55:48>(v15391)
  t988 = extract<47:40>(v15391)
  t989 = extract<39:32>(v15391)
  t990 = extract<31:24>(v15391)
  t991 = extract<23:16>(v15391)
  t992 = extract<15:8>(v15391)
  t993 = (v15586 - 0x40)
  t994 = (v15586 - 0x320)
  t995 = extract<63:56>(v15586)
  t996 = extract<55:48>(v15586)
  t997 = extract<47:40>(v15586)
  t998 = extract<39:32>(v15586)
  t999 = extract<31:24>(v15586)
  t1000 = extract<23:16>(v15586)
  t1001 = extract<15:8>(v15586)
  t1002 = extract<63:56>(v15600)
  t1003 = extract<55:48>(v15600)
  t1004 = extract<47:40>(v15600)
  t1005 = extract<39:32>(v15600)
  t1006 = extract<31:24>(v15600)
  t1007 = extract<23:16>(v15600)
  t1008 = extract<15:8>(v15600)
  t1009 = extract<63:56>(v15621)
  t1010 = extract<55:48>(v15621)
  t1011 = extract<47:40>(v15621)
  t1012 = extract<39:32>(v15621)
  t1013 = extract<31:24>(v15621)
  t1014 = extract<23:16>(v15621)
  t1015 = extract<15:8>(v15621)
  t1016 = extract<63:56>(v15571)
  t1017 = extract<55:48>(v15571)
  t1018 = extract<47:40>(v15571)
  t1019 = extract<39:32>(v15571)
  t1020 = extract<31:24>(v15571)
  t1021 = extract<23:16>(v15571)
  t1022 = extract<15:8>(v15571)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418aba9c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ee879b: mov rbp, rsp
    rbp = v2770;

    // 0x141ee87a5: mov rbx, r12
    rbx = v2673;

    // 0x141ee87a8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ee87b3: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141ee87e6: mov rsi, rcx
    rsi = v2856;

    // 0x141ee87e9: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141ee8805: mov r8, rax
    r8 = v2860;

    // 0x141ee8815: mov r9, r8
    r9 = v2886;

    // 0x141ee8840: mov rdi, r8
    rdi = v2936;

    // 0x141ee8843: mov r11, r8
    r11 = v2936;

    // 0x141ee8859: mov r12, r9
    r12 = v2902;

    // 0x141ee8869: mov rax, qword ptr [rbx + 8]
    rax = v2048;

    // 0x141ee8878: mov rax, qword ptr [rbx + 0x50]
    rax = v2054;

    // 0x141ee8883: mov rax, qword ptr [rbx + 0x88]
    rax = v2058;

    // 0x141ee8891: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x141ee889c: mov rax, qword ptr [rbx + 0xf0]
    rax = v2406;

    // 0x141ee88ae: mov rdx, qword ptr [rbx + 0x120]
    rdx = v2057;

    // 0x141ee88b9: mov rdx, qword ptr [rbx + 0x150]
    rdx = v2403;

    // 0x141ee88c7: mov rax, qword ptr [rbx + 0x158]
    rax = v2059;

    // 0x141ee88d5: mov rdx, qword ptr [rbx + 0x170]
    rdx = v2049;

    // 0x141ee88f6: add rdi, r8
    rdi = v2978;

    // 0x141ee8906: mov rcx, r11
    rcx = v2946;

    // 0x141ee8909: mov rdx, r11
    rdx = v2946;

    // 0x141ee8937: mov r11, rax
    r11 = v3205;

    // 0x141ee893a: xor r11, r10
    r11 = v3207;

    // 0x141ee8941: mov rcx, r11
    rcx = v3218;

    // 0x141ee8948: mov rdi, r11
    rdi = v3218;

    // 0x141ee895c: mov r14, rax
    r14 = v3205;

    // 0x141ee895f: xor r14, rbx
    r14 = v3247;

    // 0x141ee8966: mov rcx, r14
    rcx = v3258;

    // 0x141ee896d: mov r15, r14
    r15 = v3258;

    // 0x141ee89a6: mov rbx, rax
    rbx = v3205;

    // 0x141ee89a9: xor rbx, r11
    rbx = v3325;

    // 0x141ee89b0: mov rcx, rbx
    rcx = v3347;

    // 0x141ee89b7: mov r14, rbx
    r14 = v3347;

    // 0x141ee89da: or rcx, r10
    rcx = v3318;

    // 0x141ee89ea: mov r11, rax
    r11 = v3205;

    // 0x141ee89ed: xor r11, r10
    r11 = v3419;

    // 0x141ee89f4: mov rcx, r11
    rcx = v3430;

    // 0x141ee89fb: mov r14, r11
    r14 = v3430;

    // 0x141ee8a27: mov r15, r12
    r15 = v2974;

    // 0x141ee8a3b: mov rax, rdi
    rax = v3496;

    // 0x141ee8a3e: or rax, r13
    rax = v3534;

    // 0x141ee8a45: imul r8, rax
    r8 = v3182;

    // 0x141ee8a66: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2807;

    // 0x141ee8a6d: mov r11, rdx
    r11 = v3159;

    // 0x141ee8a7d: mov r14, r12
    r14 = v3572;

    // 0x141ee8a80: xor r14, rbx
    r14 = v3595;

    // 0x141ee8a87: mov rcx, r14
    rcx = v3606;

    // 0x141ee8a8e: mov r10, r14
    r10 = v3606;

    // 0x141ee8ab6: mov rbx, r12
    rbx = v3572;

    // 0x141ee8ab9: xor rbx, r11
    rbx = v3656;

    // 0x141ee8ac0: mov rcx, rbx
    rcx = v3667;

    // 0x141ee8ac7: mov rax, rbx
    rax = v3667;

    // 0x141ee8adb: mov r14, rax
    r14 = v3703;

    // 0x141ee8b05: mov r11, r12
    r11 = v3572;

    // 0x141ee8b0c: xor r11, r10
    r11 = v3756;

    // 0x141ee8b13: mov rcx, r11
    rcx = v3778;

    // 0x141ee8b1a: mov rbx, r11
    rbx = v3778;

    // 0x141ee8b60: xor r12, r10
    r12 = v3886;

    // 0x141ee8b67: mov rcx, r12
    rcx = v3895;

    // 0x141ee8b6e: mov rbx, r12
    rbx = v3895;

    // 0x141ee8b75: shr rbx, cl
    rbx = v3910;

    // 0x141ee8ba4: mov rcx, rdx
    rcx = v3873;

    // 0x141ee8baa: or r13, r10
    r13 = v3964;

    // 0x141ee8bb0: or r13, rdi
    r13 = v3993;

    // 0x141ee8bc3: imul r9, r13
    r9 = v3637;

    // 0x141ee8bd7: mov rax, qword ptr [rbp - 0x50]
    rax = v3029;

    // 0x141ee8bf9: mov r8, rax
    r8 = v4046;

    // 0x141ee8c16: imul r9, r13
    r9 = v4076;

    // 0x141ee8c1d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2858;

    // 0x141ee8c38: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3092;

    // 0x141ee8c3f: mov ebx, edi
    rbx = t1;

    // 0x141ee8c41: and ebx, edx
    rbx = t2;

    // 0x141ee8c43: mov rax, qword ptr [rbp - 0xa0]
    rax = v3205;

    // 0x141ee8c4a: lea r8d, [rax + rdi]
    r8 = t3;

    // 0x141ee8c4e: mov eax, r8d
    rax = t3;

    // 0x141ee8c51: and eax, edx
    rax = t4;

    // 0x141ee8c5a: add r8d, ecx
    r8 = t3;

    // 0x141ee8c5d: and r8d, edx
    r8 = t5;

    // 0x141ee8c60: mov rax, r8
    rax = v4199;

    // 0x141ee8c63: mov r8, rdi
    r8 = v4151;

    // 0x141ee8c66: shr r8, 0x15
    r8 = t6;

    // 0x141ee8c6a: mov r10d, r8d
    r10 = t7;

    // 0x141ee8c6d: mov r11, r8
    r11 = v4210;

    // 0x141ee8c70: and r10d, edx
    r10 = t8;

    // 0x141ee8c7f: lea r8d, [rcx + rdi]
    r8 = t9;

    // 0x141ee8c83: mov rdx, rdi
    rdx = v4151;

    // 0x141ee8c86: and r8d, esi
    r8 = t10;

    // 0x141ee8c95: mov rbx, r11
    rbx = v4220;

    // 0x141ee8c9f: add r11d, r9d
    r11 = t11;

    // 0x141ee8ca2: and r11d, esi
    r11 = t12;

    // 0x141ee8cab: adc r8d, ebx
    r8 = t13;

    // 0x141ee8cae: mov r14d, r8d
    r14 = t13;

    // 0x141ee8cb1: shl r8, 0x15
    r8 = t14;

    // 0x141ee8cb5: or rax, r8
    rax = t15;

    // 0x141ee8cb8: and r14d, esi
    r14 = t16;

    // 0x141ee8cbb: mov rbx, rdx
    rbx = v4244;

    // 0x141ee8cbe: shr rbx, 0x2a
    rbx = t17;

    // 0x141ee8cc9: mov r8d, ebx
    r8 = t18;

    // 0x141ee8ccc: and r8d, esi
    r8 = t19;

    // 0x141ee8cd2: mov r15d, ebx
    r15 = t20;

    // 0x141ee8cd5: sub r15d, ecx
    r15 = t20;

    // 0x141ee8cdd: seta bl
    rbx = t21;

    // 0x141ee8cf0: or r9d, ebx
    r9 = t22;

    // 0x141ee8cf3: lea r12d, [r9 + r15]
    r12 = t23;

    // 0x141ee8cf7: and r12d, esi
    r12 = t24;

    // 0x141ee8cfd: adc r15d, r9d
    r15 = t25;

    // 0x141ee8d00: mov r11d, r15d
    r11 = t25;

    // 0x141ee8d03: shl r15, 0x2a
    r15 = t26;

    // 0x141ee8d11: and rax, r14
    rax = t27;

    // 0x141ee8d14: or rax, r15
    rax = t28;

    // 0x141ee8d17: and r11d, esi
    r11 = t29;

    // 0x141ee8d1a: shr rdx, 0x3f
    rdx = t30;

    // 0x141ee8d25: mov r14d, edx
    r14 = t31;

    // 0x141ee8d28: xor r14b, cl
    r14 = t32;

    // 0x141ee8d2e: seta r11b
    r11 = t33;

    // 0x141ee8d32: xor r11b, r14b
    r11 = t34;

    // 0x141ee8d38: seta r8b
    r8 = t35;

    // 0x141ee8d3f: or bl, r10b
    rbx = t21;

    // 0x141ee8d45: sete cl
    rcx = t36;

    // 0x141ee8d48: and cl, bl
    rcx = t37;

    // 0x141ee8d4a: or cl, r8b
    rcx = t38;

    // 0x141ee8d4d: xor cl, r11b
    rcx = t39;

    // 0x141ee8d50: movzx ecx, cl
    rcx = t40;

    // 0x141ee8d53: shl rcx, 0x3f
    rcx = t41;

    // 0x141ee8d57: btr rax, 0x3f
    rax = t42;

    // 0x141ee8d5c: or rax, rcx
    rax = t43;

    // 0x141ee8d69: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2807;

    // 0x141ee8d70: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2946;

    // 0x141ee8d81: mov r11, rax
    r11 = v4626;

    // 0x141ee8d84: xor r11, r10
    r11 = t44;

    // 0x141ee8d87: imul r11, r10
    r11 = t45;

    // 0x141ee8d8b: mov rcx, r11
    rcx = v4665;

    // 0x141ee8d8e: shr rcx, 0x3c
    rcx = t46;

    // 0x141ee8d92: mov r9, r11
    r9 = v4665;

    // 0x141ee8d95: shr r9, 0x20
    r9 = t47;

    // 0x141ee8d99: shr r9, cl
    r9 = t48;

    // 0x141ee8da9: xor r9, r11
    r9 = t49;

    // 0x141ee8dac: imul r9, r10
    r9 = t50;

    // 0x141ee8dba: mov r10, rax
    r10 = v4626;

    // 0x141ee8dbd: xor r10, rsi
    r10 = t51;

    // 0x141ee8dc0: imul r10, rsi
    r10 = t52;

    // 0x141ee8dc4: mov rcx, r10
    rcx = v4726;

    // 0x141ee8dc7: shr rcx, 0x3c
    rcx = t53;

    // 0x141ee8dcb: mov rdx, r10
    rdx = v4726;

    // 0x141ee8dce: shr rdx, 0x20
    rdx = t54;

    // 0x141ee8dd2: shr rdx, cl
    rdx = t55;

    // 0x141ee8dd5: xor rdx, r10
    rdx = t56;

    // 0x141ee8dd8: imul rdx, rsi
    rdx = t57;

    // 0x141ee8ddc: xor r9, rdx
    r9 = t58;

    // 0x141ee8de9: xor r10, r9
    r10 = t59;

    // 0x141ee8df6: mov r9, rax
    r9 = v4626;

    // 0x141ee8e00: xor r9, rsi
    r9 = t60;

    // 0x141ee8e03: imul r9, rsi
    r9 = t61;

    // 0x141ee8e07: mov rcx, r9
    rcx = v4804;

    // 0x141ee8e0a: shr rcx, 0x3c
    rcx = t62;

    // 0x141ee8e0e: mov r11, r9
    r11 = v4804;

    // 0x141ee8e11: shr r11, 0x20
    r11 = t63;

    // 0x141ee8e15: shr r11, cl
    r11 = t64;

    // 0x141ee8e18: xor r11, r9
    r11 = t65;

    // 0x141ee8e1b: imul r11, rsi
    r11 = t66;

    // 0x141ee8e1f: xor r11, rdx
    r11 = t67;

    // 0x141ee8e30: xor rcx, r11
    rcx = t68;

    // 0x141ee8e35: or rcx, r10
    rcx = t69;

    // 0x141ee8e38: sete sil
    rsi = t70;

    // 0x141ee8e46: xor rax, r9
    rax = t71;

    // 0x141ee8e49: imul rax, r9
    rax = t72;

    // 0x141ee8e4d: mov rcx, rax
    rcx = v4896;

    // 0x141ee8e50: shr rcx, 0x3c
    rcx = t73;

    // 0x141ee8e54: mov r11, rax
    r11 = v4896;

    // 0x141ee8e57: shr r11, 0x20
    r11 = t74;

    // 0x141ee8e5b: shr r11, cl
    r11 = t75;

    // 0x141ee8e5e: xor r11, rax
    r11 = t76;

    // 0x141ee8e61: imul r11, r9
    r11 = t77;

    // 0x141ee8e65: xor r11, rdx
    r11 = t78;

    // 0x141ee8e7a: sete al
    rax = t79;

    // 0x141ee8e7d: and eax, esi
    rax = t80;

    // 0x141ee8e86: or r13, rax
    r13 = t81;

    // 0x141ee8e89: imul r13, r8
    r13 = t82;

    // 0x141ee8e9e: add rax, r13
    rax = t83;

    // 0x141ee8ea1: mov r9, rax
    r9 = v5005;

    // 0x141ee8eb1: mov r13, rbx
    r13 = v4635;

    // 0x141ee8ebe: mov r12, qword ptr [rbp - 0x50]
    r12 = v3029;

    // 0x141ee8ed9: mov r11, qword ptr [rbp - 0x48]
    r11 = v3042;

    // 0x141ee8edd: mov rsi, r11
    rsi = v5059;

    // 0x141ee8ee0: xor rsi, rdx
    rsi = v5057;

    // 0x141ee8ee7: mov rcx, rsi
    rcx = v5070;

    // 0x141ee8eee: mov rax, rsi
    rax = v5070;

    // 0x141ee8f05: mov r8, r11
    r8 = v5059;

    // 0x141ee8f08: xor r8, rdi
    r8 = v5106;

    // 0x141ee8f0f: mov rcx, r8
    rcx = v5117;

    // 0x141ee8f16: mov rsi, r8
    rsi = v5117;

    // 0x141ee8f38: mov rdi, r11
    rdi = v5059;

    // 0x141ee8f3b: xor rdi, rdx
    rdi = v5168;

    // 0x141ee8f42: mov rcx, rdi
    rcx = v5179;

    // 0x141ee8f49: mov r8, rdi
    r8 = v5179;

    // 0x141ee8f81: mov rdi, r11
    rdi = v5059;

    // 0x141ee8f84: xor rdi, rdx
    rdi = v5245;

    // 0x141ee8f8b: mov rcx, rdi
    rcx = v5256;

    // 0x141ee8f92: mov r8, rdi
    r8 = v5256;

    // 0x141ee8fb3: mov r10, qword ptr [rbp - 0x18]
    r10 = v2858;

    // 0x141ee8fd4: mov rdi, r11
    rdi = v5059;

    // 0x141ee8fd7: xor rdi, rsi
    rdi = v5345;

    // 0x141ee8fde: mov rcx, rdi
    rcx = v5356;

    // 0x141ee8fe5: mov r8, rdi
    r8 = v5356;

    // 0x141ee9010: mov r8, rax
    r8 = v5417;

    // 0x141ee901f: mov rax, r11
    rax = v5059;

    // 0x141ee9025: mov rdx, r11
    rdx = v5059;

    // 0x141ee902f: mov rcx, r11
    rcx = v5059;

    // 0x141ee9044: add rcx, rsi
    rcx = v5477;

    // 0x141ee904e: add rcx, rsi
    rcx = v5489;

    // 0x141ee9058: mov rdx, rsi
    rdx = v5501;

    // 0x141ee905f: add rsi, rcx
    rsi = v5493;

    // 0x141ee9069: mov rdi, rcx
    rdi = v5522;

    // 0x141ee9070: add rcx, rsi
    rcx = v5514;

    // 0x141ee9088: sub rsi, rbx
    rsi = v5558;

    // 0x141ee90b0: add rdi, rax
    rdi = v5612;

    // 0x141ee90b7: add rdx, rdi
    rdx = v5623;

    // 0x141ee90da: mov rax, r15
    rax = v5687;

    // 0x141ee90e1: or rax, r10
    rax = v5655;

    // 0x141ee90ee: mov r9, rax
    r9 = v5704;

    // 0x141ee90f1: xor r9, rdi
    r9 = v5711;

    // 0x141ee90f8: mov rcx, r9
    rcx = v5722;

    // 0x141ee90ff: mov rsi, r9
    rsi = v5722;

    // 0x141ee9113: mov rbx, rax
    rbx = v5704;

    // 0x141ee9116: xor rbx, r11
    rbx = v5751;

    // 0x141ee911d: mov rcx, rbx
    rcx = v5762;

    // 0x141ee9124: mov r14, rbx
    r14 = v5762;

    // 0x141ee9163: mov r9, rax
    r9 = v5704;

    // 0x141ee9166: xor r9, rdi
    r9 = v5846;

    // 0x141ee916d: mov rcx, r9
    rcx = v5857;

    // 0x141ee9174: mov r11, r9
    r11 = v5857;

    // 0x141ee91ae: xor rax, rdi
    rax = v5930;

    // 0x141ee91b5: mov rcx, rax
    rcx = v5939;

    // 0x141ee91bc: mov r9, rax
    r9 = v5939;

    // 0x141ee9240: mov r9, r8
    r9 = v6070;

    // 0x141ee9247: mov r14, r10
    r14 = v5655;

    // 0x141ee92ce: mov r12, r10
    r12 = v5655;

    // 0x141ee9381: mov rsi, rdi
    rsi = v6644;

    // 0x141ee938b: mov rcx, rsi
    rcx = v6662;

    // 0x141ee9392: mov rdx, rsi
    rdx = v6662;

    // 0x141ee93ad: mov r8, rdi
    r8 = v6644;

    // 0x141ee93b7: mov rcx, r8
    rcx = v6713;

    // 0x141ee93be: mov rsi, r8
    rsi = v6713;

    // 0x141ee93c5: shr rsi, cl
    rsi = v6728;

    // 0x141ee93dc: mov r8, rdi
    r8 = v6644;

    // 0x141ee93e6: mov rcx, r8
    rcx = v6771;

    // 0x141ee93ed: mov r9, r8
    r9 = v6771;

    // 0x141ee9444: mov rcx, rdi
    rcx = v6881;

    // 0x141ee944b: mov rsi, rdi
    rsi = v6881;

    // 0x141ee9490: or rax, qword ptr [rbp - 0xe8]
    rax = v5594;

    // 0x141ee949b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5560;

    // 0x141ee94a7: mov r15, qword ptr [rbp - 0x18]
    r15 = v2858;

    // 0x141ee94b1: mov r13, qword ptr [rbp - 0x110]
    r13 = v5543;

    // 0x141ee94bc: mov r8, r14
    r8 = v7038;

    // 0x141ee94cc: mov r12, r8
    r12 = v7042;

    // 0x141ee94d3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3944;

    // 0x141ee94eb: mov rax, qword ptr [rbp - 0xa0]
    rax = v3205;

    // 0x141ee94f2: mov r9, rax
    r9 = v7089;

    // 0x141ee94f5: xor r9, rdi
    r9 = v7087;

    // 0x141ee94fc: mov rcx, r9
    rcx = v7100;

    // 0x141ee9503: mov rsi, r9
    rsi = v7100;

    // 0x141ee9510: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3860;

    // 0x141ee9527: mov r10, rax
    r10 = v7089;

    // 0x141ee952a: xor r10, rdi
    r10 = v7151;

    // 0x141ee9531: mov rcx, r10
    rcx = v7162;

    // 0x141ee9538: mov r9, r10
    r9 = v7162;

    // 0x141ee9556: mov r11, rax
    r11 = v7089;

    // 0x141ee9559: xor r11, r10
    r11 = v7209;

    // 0x141ee9560: mov rcx, r11
    rcx = v7220;

    // 0x141ee9567: mov rbx, r11
    rbx = v7220;

    // 0x141ee95a8: xor rax, r10
    rax = v7305;

    // 0x141ee95af: mov rcx, rax
    rcx = v7314;

    // 0x141ee95b6: mov rbx, rax
    rbx = v7314;

    // 0x141ee95e9: mov r10, rcx
    r10 = v7402;

    // 0x141ee95f6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3572;

    // 0x141ee95fa: xor rdi, rsi
    rdi = v7406;

    // 0x141ee9601: mov rcx, rdi
    rcx = v7417;

    // 0x141ee9608: mov r9, rdi
    r9 = v7417;

    // 0x141ee9621: mov rsi, r9
    rsi = v7457;

    // 0x141ee9624: sub rsi, r13
    rsi = v7475;

    // 0x141ee9627: sub rsi, qword ptr [rbp - 0x10]
    rsi = v7477;

    // 0x141ee9635: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4626;

    // 0x141ee963c: xor r9, rdi
    r9 = t84;

    // 0x141ee963f: imul r9, rdi
    r9 = t85;

    // 0x141ee9643: mov rcx, r9
    rcx = v7504;

    // 0x141ee9646: shr rcx, 0x3c
    rcx = t86;

    // 0x141ee964a: mov r11, r9
    r11 = v7504;

    // 0x141ee964d: shr r11, 0x20
    r11 = t87;

    // 0x141ee9651: shr r11, cl
    r11 = t88;

    // 0x141ee9665: xor r11, r9
    r11 = t89;

    // 0x141ee9668: imul r11, rdi
    r11 = t90;

    // 0x141ee966c: xor r11, qword ptr [rbp - 0x60]
    r11 = t91;

    // 0x141ee9670: sub rsi, r12
    rsi = v7485;

    // 0x141ee9684: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2807;

    // 0x141ee9698: add rsi, r11
    rsi = t92;

    // 0x141ee969b: sub rsi, rdi
    rsi = v7641;

    // 0x141ee96a8: add rcx, rsi
    rcx = t93;

    // 0x141ee96ab: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3536;

    // 0x141ee96b6: add rdi, r12
    rdi = v7065;

    // 0x141ee96bd: sub r8, rdi
    r8 = v7042;

    // 0x141ee96c0: sub r8, rcx
    r8 = v7699;

    // 0x141ee96cd: add r8, rdx
    r8 = v7715;

    // 0x141ee96d0: add r14, qword ptr [rbp - 0x100]
    r14 = v2794;

    // 0x141ee96d7: add r14, rdi
    r14 = v7725;

    // 0x141ee96da: add r14, rcx
    r14 = v7733;

    // 0x141ee96ee: add rcx, r8
    rcx = v7751;

    // 0x141ee96fa: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3016;

    // 0x141ee9701: mov eax, r15d
    rax = t94;

    // 0x141ee9704: and eax, ecx
    rax = t95;

    // 0x141ee9706: add eax, eax
    rax = t96;

    // 0x141ee9708: lea edx, [r15 + rcx]
    rdx = t97;

    // 0x141ee9711: and edx, edi
    rdx = t98;

    // 0x141ee9713: neg eax
    rax = t99;

    // 0x141ee9715: lea r9d, [r15 + rax]
    r9 = t100;

    // 0x141ee9719: add r9d, 0x52a1e
    r9 = t101;

    // 0x141ee9720: and r9d, edi
    r9 = t102;

    // 0x141ee9723: mov rax, r15
    rax = v7784;

    // 0x141ee9726: shr rax, 0x15
    rax = t103;

    // 0x141ee972a: mov rdi, rax
    rdi = v7850;

    // 0x141ee9731: mov rax, r15
    rax = v7784;

    // 0x141ee9734: shr rax, 0x14
    rax = t104;

    // 0x141ee9738: and eax, 0xa25e4
    rax = t105;

    // 0x141ee9741: setb sil
    rsi = t106;

    // 0x141ee974b: seta r12b
    r12 = t107;

    // 0x141ee974f: lea ecx, [rsi + rdi]
    rcx = t108;

    // 0x141ee9752: mov r13, rsi
    r13 = v7902;

    // 0x141ee975e: lea r8d, [rcx + rsi]
    r8 = t109;

    // 0x141ee9762: mov edx, r8d
    rdx = t109;

    // 0x141ee9765: sub r8d, eax
    r8 = t110;

    // 0x141ee9768: sub r8d, r12d
    r8 = t111;

    // 0x141ee976b: mov r14d, r8d
    r14 = t111;

    // 0x141ee976e: shl r8, 0x15
    r8 = t112;

    // 0x141ee9772: or r9, r8
    r9 = t113;

    // 0x141ee977a: and edx, edi
    rdx = t114;

    // 0x141ee977c: and r14d, edi
    r14 = t115;

    // 0x141ee977f: mov r11, r15
    r11 = v7784;

    // 0x141ee9782: shr r11, 0x2a
    r11 = t116;

    // 0x141ee9786: shr r15, 0x29
    r15 = t117;

    // 0x141ee978a: and r15d, 0x199f32
    r15 = t118;

    // 0x141ee9796: setb r10b
    r10 = t119;

    // 0x141ee97a2: sete bl
    rbx = t120;

    // 0x141ee97a5: mov edi, ebx
    rdi = t121;

    // 0x141ee97a7: and edi, r13d
    rdi = t122;

    // 0x141ee97aa: or edi, r10d
    rdi = t123;

    // 0x141ee97b3: seta r13b
    r13 = t124;

    // 0x141ee97b7: or eax, r12d
    rax = t125;

    // 0x141ee97ba: neg eax
    rax = t126;

    // 0x141ee97c4: sete r8b
    r8 = t127;

    // 0x141ee97c8: add edi, r11d
    rdi = t128;

    // 0x141ee97cb: mov edx, r8d
    rdx = t129;

    // 0x141ee97ce: and edx, r12d
    rdx = t130;

    // 0x141ee97d1: or edx, r13d
    rdx = t131;

    // 0x141ee97d9: add eax, edi
    rax = t132;

    // 0x141ee97db: mov r11d, eax
    r11 = t132;

    // 0x141ee97e4: and r11d, r14d
    r11 = t133;

    // 0x141ee97e7: sub eax, r15d
    rax = t134;

    // 0x141ee97ea: sub eax, edx
    rax = t135;

    // 0x141ee97ec: and r14d, eax
    r14 = t136;

    // 0x141ee97ef: shl rax, 0x2a
    rax = t137;

    // 0x141ee97fd: and r9, rcx
    r9 = t138;

    // 0x141ee9800: or r9, rax
    r9 = t139;

    // 0x141ee9803: mov rax, qword ptr [rbp - 0xb0]
    rax = v3016;

    // 0x141ee980a: mov rsi, rax
    rsi = v8222;

    // 0x141ee980d: shr rsi, 0x3e
    rsi = t140;

    // 0x141ee9811: shr rax, 0x3f
    rax = t141;

    // 0x141ee9815: xor eax, esi
    rax = t142;

    // 0x141ee9817: and bl, byte ptr [rbp - 0x60]
    rbx = t143;

    // 0x141ee981a: or r10b, bl
    r10 = t144;

    // 0x141ee981d: xor al, byte ptr [rbp - 0x38]
    rax = t145;

    // 0x141ee9826: sete cl
    rcx = t146;

    // 0x141ee9829: and cl, r10b
    rcx = t147;

    // 0x141ee9834: setb bl
    rbx = t148;

    // 0x141ee9837: or bl, cl
    rbx = t149;

    // 0x141ee9839: xor bl, al
    rbx = t150;

    // 0x141ee983b: and r8b, r12b
    r8 = t151;

    // 0x141ee983e: or r13b, r8b
    r13 = t152;

    // 0x141ee9841: or edx, r15d
    rdx = t153;

    // 0x141ee9844: neg edx
    rdx = t154;

    // 0x141ee984c: sete al
    rax = t155;

    // 0x141ee984f: and al, r13b
    rax = t156;

    // 0x141ee9855: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4626;

    // 0x141ee9863: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4134;

    // 0x141ee986e: seta cl
    rcx = t157;

    // 0x141ee9871: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5038;

    // 0x141ee9878: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5314;

    // 0x141ee9883: or cl, al
    rcx = t158;

    // 0x141ee9885: xor cl, bl
    rcx = t159;

    // 0x141ee9887: not cl
    rcx = t160;

    // 0x141ee9889: movzx eax, cl
    rax = t161;

    // 0x141ee988c: shl rax, 0x3f
    rax = t162;

    // 0x141ee9890: btr r9, 0x3f
    r9 = t163;

    // 0x141ee9895: or r9, rax
    r9 = t164;

    // 0x141ee9898: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2986;

    // 0x141ee989f: sub r15, r9
    r15 = t165;

    // 0x141ee98af: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7292;

    // 0x141ee98b5: mov rax, qword ptr [rbp - 0xa8]
    rax = v3743;

    // 0x141ee98c3: or rax, qword ptr [rbp - 0x88]
    rax = v8475;

    // 0x141ee98d1: or rax, rcx
    rax = v8489;

    // 0x141ee98d4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7551;

    // 0x141ee98d8: or rcx, qword ptr [rbp - 0x28]
    rcx = v7669;

    // 0x141ee98dc: or rax, rcx
    rax = v8496;

    // 0x141ee98e6: mov r11, rcx
    r11 = v8505;

    // 0x141ee98f0: mov rcx, r15
    rcx = v8439;

    // 0x141ee98f3: imul rcx, rax
    rcx = v8543;

    // 0x141ee98f7: add rcx, r9
    rcx = t166;

    // 0x141ee990b: mov r10, qword ptr [rbp - 0x40]
    r10 = v2807;

    // 0x141ee992d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2860;

    // 0x141ee993b: mov rdx, rsi
    rdx = v8593;

    // 0x141ee9942: mov r8, rsi
    r8 = v8609;

    // 0x141ee995d: mov r9, qword ptr [rbp - 0x90]
    r9 = v3003;

    // 0x141ee9964: lea rcx, [r9 + rdi]
    rcx = t167;

    // 0x141ee9968: imul r9, rsi
    r9 = t168;

    // 0x141ee996c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5417;

    // 0x141ee9977: sub r8, rax
    r8 = v8613;

    // 0x141ee997a: add rcx, r8
    rcx = t169;

    // 0x141ee997d: add r9, r8
    r9 = t170;

    // 0x141ee9980: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6990;

    // 0x141ee9988: sub r9, rsi
    r9 = v8653;

    // 0x141ee998b: add r9, rdi
    r9 = t171;

    // 0x141ee998e: add rax, rdx
    rax = v8617;

    // 0x141ee9991: sub rcx, rsi
    rcx = v8645;

    // 0x141ee9994: add rax, rsi
    rax = v8683;

    // 0x141ee9997: mov r8, qword ptr [rbp - 0x118]
    r8 = v7050;

    // 0x141ee99a2: sub rcx, r9
    rcx = v8691;

    // 0x141ee99a5: add rax, r9
    rax = v8699;

    // 0x141ee99b5: mov r15, qword ptr [rbp - 0x10]
    r15 = v7533;

    // 0x141ee99b9: or r11, r15
    r11 = v8739;

    // 0x141ee99c7: add rdx, rcx
    rdx = v8731;

    // 0x141ee99d1: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6950;

    // 0x141ee99de: mov rax, qword ptr [rbp - 0x130]
    rax = v6022;

    // 0x141ee9a0b: mov rax, r10
    rax = v8570;

    // 0x141ee9a35: or r9, rsi
    r9 = v8904;

    // 0x141ee9a42: mov rcx, r9
    rcx = v8913;

    // 0x141ee9a49: mov r10, r9
    r10 = v8913;

    // 0x141ee9a62: add rsi, rcx
    rsi = v8924;

    // 0x141ee9a71: add rcx, r9
    rcx = v8950;

    // 0x141ee9a7e: mov r12, qword ptr [rbp - 0x48]
    r12 = v3042;

    // 0x141ee9a86: add r12, rcx
    r12 = v8960;

    // 0x141ee9a89: mov r10, r12
    r10 = v8976;

    // 0x141ee9a94: add rsi, r10
    rsi = v8942;

    // 0x141ee9a97: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3205;

    // 0x141ee9aa2: add r9, rcx
    r9 = v8960;

    // 0x141ee9aa5: sub r9, r10
    r9 = v9004;

    // 0x141ee9aa8: mov r11, r9
    r11 = v9012;

    // 0x141ee9aab: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5594;

    // 0x141ee9aba: add rdi, rcx
    rdi = v8960;

    // 0x141ee9abd: sub rdi, r10
    rdi = v9032;

    // 0x141ee9ac0: sub rdi, r11
    rdi = v9040;

    // 0x141ee9acb: add rsi, rbx
    rsi = v8990;

    // 0x141ee9ace: sub r9, rbx
    r9 = v9012;

    // 0x141ee9ad1: add rcx, r14
    rcx = v8960;

    // 0x141ee9ad4: sub rcx, r10
    rcx = v9078;

    // 0x141ee9ad7: sub rcx, r11
    rcx = v9086;

    // 0x141ee9ada: add r11, r10
    r11 = v8986;

    // 0x141ee9add: mov r10, r12
    r10 = v8976;

    // 0x141ee9ae0: sub r10, r11
    r10 = v9110;

    // 0x141ee9ae3: sub rcx, rdi
    rcx = v9094;

    // 0x141ee9ae6: sub r10, rdi
    r10 = v9112;

    // 0x141ee9aed: add rsi, rcx
    rsi = v9062;

    // 0x141ee9af0: sub r9, rcx
    r9 = v9070;

    // 0x141ee9af3: sub r10, rcx
    r10 = v9128;

    // 0x141ee9afb: add rsi, r9
    rsi = v9140;

    // 0x141ee9afe: sub r10, r9
    r10 = v9156;

    // 0x141ee9b06: add r10, rsi
    r10 = v9168;

    // 0x141ee9b22: mov rax, qword ptr [rbp - 0x58]
    rax = v3066;

    // 0x141ee9b26: and rdx, rax
    rdx = t172;

    // 0x141ee9b2c: or rdi, rdx
    rdi = t173;

    // 0x141ee9b3d: imul r9, rdi
    r9 = t174;

    // 0x141ee9b41: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5417;

    // 0x141ee9b48: mov r10, r15
    r10 = v9259;

    // 0x141ee9b61: add rcx, r9
    rcx = v9255;

    // 0x141ee9b64: imul rdi, r11
    rdi = t175;

    // 0x141ee9b6c: add r10, rdi
    r10 = v9283;

    // 0x141ee9b6f: mov r11, rax
    r11 = v9233;

    // 0x141ee9b72: add r11, r10
    r11 = t176;

    // 0x141ee9b75: add rsi, r10
    rsi = t177;

    // 0x141ee9b78: mov rax, qword ptr [rbp - 0xd8]
    rax = v6972;

    // 0x141ee9b83: sub rsi, rax
    rsi = v9309;

    // 0x141ee9b86: mov rdi, rax
    rdi = v9319;

    // 0x141ee9b93: add rdx, rsi
    rdx = t178;

    // 0x141ee9b96: or r13, r8
    r13 = v8707;

    // 0x141ee9b99: mov r12, r8
    r12 = v8707;

    // 0x141ee9ba0: add rcx, rax
    rcx = v9275;

    // 0x141ee9ba3: mov rax, r11
    rax = v9301;

    // 0x141ee9ba6: sub rax, rdi
    rax = v9364;

    // 0x141ee9ba9: add rcx, rdx
    rcx = v9356;

    // 0x141ee9bac: sub rax, rdx
    rax = v9366;

    // 0x141ee9baf: mov r13, qword ptr [rbp - 0x90]
    r13 = v8741;

    // 0x141ee9bba: add rax, rcx
    rax = v9374;

    // 0x141ee9bc1: mov rax, qword ptr [rbp - 0xb0]
    rax = v3016;

    // 0x141ee9bc8: mov ebx, eax
    rbx = t179;

    // 0x141ee9bcf: and ebx, edi
    rbx = t180;

    // 0x141ee9bd7: mov ecx, eax
    rcx = t181;

    // 0x141ee9bd9: and ecx, r9d
    rcx = t182;

    // 0x141ee9bdc: add ecx, ecx
    rcx = t183;

    // 0x141ee9bde: add r9d, eax
    r9 = t184;

    // 0x141ee9be1: and r9d, edi
    r9 = t185;

    // 0x141ee9be4: neg ecx
    rcx = t186;

    // 0x141ee9be6: lea edx, [rax + rcx]
    rdx = t187;

    // 0x141ee9be9: add edx, 0x1483e6
    rdx = t188;

    // 0x141ee9bef: and edx, edi
    rdx = t189;

    // 0x141ee9bf1: mov rcx, rax
    rcx = v9415;

    // 0x141ee9bf4: shr rcx, 0x16
    rcx = t190;

    // 0x141ee9bf8: mov esi, ecx
    rsi = t191;

    // 0x141ee9bfa: and esi, edi
    rsi = t192;

    // 0x141ee9c02: mov r11, qword ptr [rbp - 0x70]
    r11 = v7850;

    // 0x141ee9c06: and r11d, 0x2d5a36
    r11 = t193;

    // 0x141ee9c12: seta dil
    rdi = t194;

    // 0x141ee9c19: adc ecx, 0x36ad1b
    rcx = t195;

    // 0x141ee9c1f: mov r9d, ecx
    r9 = t195;

    // 0x141ee9c22: sub r9d, r11d
    r9 = t196;

    // 0x141ee9c25: sub r9d, edi
    r9 = t197;

    // 0x141ee9c28: mov ebx, r9d
    rbx = t197;

    // 0x141ee9c2b: shl r9, 0x16
    r9 = t198;

    // 0x141ee9c2f: or rdx, r9
    rdx = t199;

    // 0x141ee9c32: and ebx, r8d
    rbx = t200;

    // 0x141ee9c35: and ecx, r8d
    rcx = t201;

    // 0x141ee9c38: mov r9, rax
    r9 = v9415;

    // 0x141ee9c3b: shr r9, 0x2c
    r9 = t202;

    // 0x141ee9c3f: shr rax, 0x2b
    rax = t203;

    // 0x141ee9c43: and eax, 0x48cf3
    rax = t204;

    // 0x141ee9c4d: seta r10b
    r10 = t205;

    // 0x141ee9c51: mov r8, r11
    r8 = v9523;

    // 0x141ee9c54: or r8d, edi
    r8 = t206;

    // 0x141ee9c57: neg r8d
    r8 = t207;

    // 0x141ee9c63: sete bl
    rbx = t208;

    // 0x141ee9c66: and ebx, edi
    rbx = t209;

    // 0x141ee9c68: or ebx, r10d
    rbx = t210;

    // 0x141ee9c6b: add ebx, eax
    rbx = t211;

    // 0x141ee9c6f: adc r9d, 0
    r9 = t212;

    // 0x141ee9c73: sub r9d, ebx
    r9 = t213;

    // 0x141ee9c76: add r9d, 0xa4679
    r9 = t214;

    // 0x141ee9c7d: shl r9, 0x2c
    r9 = t215;

    // 0x141ee9c8b: and rdx, r8
    rdx = t216;

    // 0x141ee9c8e: or rdx, r9
    rdx = t217;

    // 0x141ee9c9b: mov rdi, rdx
    rdi = v9768;

    // 0x141ee9c9e: imul rdi, rsi
    rdi = t218;

    // 0x141ee9ca2: mov r9, rdx
    r9 = v9768;

    // 0x141ee9cbb: add rcx, rdi
    rcx = v9779;

    // 0x141ee9cbe: imul rdx, r10
    rdx = t219;

    // 0x141ee9cca: add rdi, rdx
    rdi = v9805;

    // 0x141ee9ccd: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v3079;

    // 0x141ee9cd4: lea rdx, [rdi + r9]
    rdx = t220;

    // 0x141ee9cd8: imul r9, rsi
    r9 = t221;

    // 0x141ee9cdc: add r9, rdi
    r9 = t222;

    // 0x141ee9cdf: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6990;

    // 0x141ee9ce3: mov rsi, rbx
    rsi = v9839;

    // 0x141ee9cea: add rcx, rsi
    rcx = v9797;

    // 0x141ee9ced: sub r9, rsi
    r9 = v9831;

    // 0x141ee9cf0: sub rdx, rsi
    rdx = v9825;

    // 0x141ee9cf7: add rcx, r9
    rcx = v9847;

    // 0x141ee9cfa: sub rdx, r9
    rdx = v9863;

    // 0x141ee9d01: add rdx, rcx
    rdx = v9875;

    // 0x141ee9d04: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6419;

    // 0x141ee9d0f: mov rax, qword ptr [rbp - 0x168]
    rax = v6186;

    // 0x141ee9d19: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6583;

    // 0x141ee9d40: mov rcx, rax
    rcx = v9953;

    // 0x141ee9d47: mov r9, rax
    r9 = v9953;

    // 0x141ee9d4a: mov r8, rax
    r8 = v9953;

    // 0x141ee9d51: mov r11, r15
    r11 = v9259;

    // 0x141ee9d66: add rax, rcx
    rax = v9964;

    // 0x141ee9d75: add rsi, r8
    rsi = v9994;

    // 0x141ee9d78: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3092;

    // 0x141ee9d7f: add r10, rsi
    r10 = t223;

    // 0x141ee9d82: mov rcx, r10
    rcx = v10014;

    // 0x141ee9d89: mov r15, rbx
    r15 = v9839;

    // 0x141ee9d8e: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v4172;

    // 0x141ee9d98: seta bl
    rbx = t224;

    // 0x141ee9d9b: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v4220;

    // 0x141ee9da2: add r14d, ebx
    r14 = t225;

    // 0x141ee9da5: mov r9, r14
    r9 = v10052;

    // 0x141ee9da8: shl r9, 0x15
    r9 = t226;

    // 0x141ee9dac: or r8, r9
    r8 = t227;

    // 0x141ee9db9: sete r9b
    r9 = t228;

    // 0x141ee9dbd: and r9d, ebx
    r9 = t229;

    // 0x141ee9dc0: add r9d, dword ptr [rbp - 0x1a0]
    r9 = t230;

    // 0x141ee9dd1: and r8, r13
    r8 = t231;

    // 0x141ee9dd4: or r14d, r9d
    r14 = t232;

    // 0x141ee9dd7: shl r9, 0x2a
    r9 = t233;

    // 0x141ee9ddb: or r8, r9
    r8 = t234;

    // 0x141ee9de5: sete r9b
    r9 = t235;

    // 0x141ee9de9: and bl, r9b
    rbx = t236;

    // 0x141ee9dec: xor bl, byte ptr [rbp - 0x198]
    rbx = t237;

    // 0x141ee9df2: movzx r9d, bl
    r9 = t238;

    // 0x141ee9df6: shl r9, 0x3f
    r9 = t239;

    // 0x141ee9dfa: btr r8, 0x3f
    r8 = t240;

    // 0x141ee9dff: or r8, r9
    r8 = t241;

    // 0x141ee9e02: imul r8, rdi
    r8 = t242;

    // 0x141ee9e06: add r8, rsi
    r8 = t243;

    // 0x141ee9e09: sub r8, rcx
    r8 = v10188;

    // 0x141ee9e0c: mov rbx, r12
    rbx = v9350;

    // 0x141ee9e13: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4626;

    // 0x141ee9e1a: add rsi, r9
    rsi = t244;

    // 0x141ee9e1d: sub rsi, rcx
    rsi = v10212;

    // 0x141ee9e20: add rcx, r8
    rcx = v10206;

    // 0x141ee9e23: sub rsi, r8
    rsi = v10220;

    // 0x141ee9e26: add rax, rcx
    rax = v9986;

    // 0x141ee9e29: mov rdi, r10
    rdi = v10014;

    // 0x141ee9e2c: sub rdi, rcx
    rdi = v10252;

    // 0x141ee9e2f: mov r10, qword ptr [rbp - 0x10]
    r10 = v7533;

    // 0x141ee9e37: add rax, rsi
    rax = v10244;

    // 0x141ee9e3a: sub rdi, rsi
    rdi = v10254;

    // 0x141ee9e3d: mov r14, qword ptr [rbp - 0x88]
    r14 = v8505;

    // 0x141ee9e48: add rdi, rax
    rdi = v10268;

    // 0x141ee9e4b: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3105;

    // 0x141ee9e52: sub rax, r9
    rax = t245;

    // 0x141ee9e55: imul rax, qword ptr [rbp - 0xa8]
    rax = v10300;

    // 0x141ee9e5d: add rax, r9
    rax = t246;

    // 0x141ee9e60: mov rsi, rax
    rsi = v10312;

    // 0x141ee9e63: mov rax, qword ptr [rbp - 0x188]
    rax = v5906;

    // 0x141ee9e71: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2826;

    // 0x141ee9e89: mov r8, qword ptr [rbp - 0x150]
    r8 = v6930;

    // 0x141ee9e97: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v2792;

    // 0x141ee9e9e: mov r9, qword ptr [rbp - 0x18]
    r9 = v7763;

    // 0x141ee9ea5: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8549;

    // 0x141ee9eb0: mov r12, qword ptr [rbp - 0x98]
    r12 = v8763;

    // 0x141ee9ebb: mov r12, qword ptr [rbp - 0x48]
    r12 = v9188;

    // 0x141ee9ec6: mov r12, qword ptr [rbp - 0x58]
    r12 = v9396;

    // 0x141ee9ee6: mov r12, r8
    r12 = v10372;

    // 0x141ee9ef1: or rax, rbx
    rax = v10478;

    // 0x141ee9ef4: mov rdi, rbx
    rdi = v10204;

    // 0x141ee9f01: imul rcx, rax
    rcx = v10494;

    // 0x141ee9f0f: imul rdx, rax
    rdx = v10500;

    // 0x141ee9f13: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7457;

    // 0x141ee9f27: add rax, qword ptr [rbp - 0x78]
    rax = t247;

    // 0x141ee9f30: sub rdx, rax
    rdx = v10502;

    // 0x141ee9f3f: add rcx, rax
    rcx = v10550;

    // 0x141ee9f4f: add rax, rdx
    rax = v10568;

    // 0x141ee9f7f: lea rsi, [rcx + rdx]
    rsi = v10607;

    // 0x141ee9f87: sub rcx, rsi
    rcx = v10603;

    // 0x141ee9f8e: sub rcx, rdi
    rcx = v10615;

    // 0x141ee9f91: mov r8, rdi
    r8 = v10623;

    // 0x141ee9f9e: add rdi, rcx
    rdi = v10637;

    // 0x141ee9fa5: sub rcx, rdi
    rcx = v10627;

    // 0x141ee9fa8: add rcx, rdx
    rcx = v10607;

    // 0x141ee9faf: add rax, qword ptr [rbp - 0x50]
    rax = v3029;

    // 0x141ee9fb3: add rax, rsi
    rax = v10671;

    // 0x141ee9fb6: add rax, r8
    rax = v10679;

    // 0x141ee9fb9: add rax, rdi
    rax = v10687;

    // 0x141ee9fbc: add rax, rcx
    rax = v10695;

    // 0x141ee9fd6: pop rbp
    rbp = v2057;

    // 0x141a1ad44: mov rbp, rsp
    rbp = v10742;

    // 0x141a1ad4e: mov rax, qword ptr [r12]
    rax = v10374;

    // 0x141a1ad59: mov rax, qword ptr [r12 + 8]
    rax = v10387;

    // 0x141a1ad62: mov r14, qword ptr [r12 + 0x50]
    r14 = v10400;

    // 0x141a1ad6b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141a1ad73: mov r15, qword ptr [r12 + 0x198]
    r15 = v10576;

    // 0x141a1ad88: mov rax, rcx
    rax = v10803;

    // 0x141a1ad9c: mov rax, rsi
    rax = v10837;

    // 0x141a1ad9f: mov rdi, rsi
    rdi = v10837;

    // 0x141a1ada5: mov r11, rcx
    r11 = v10803;

    // 0x141a1adf3: imul rcx, rax
    rcx = v10863;

    // 0x141a1adfd: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141a1ae0c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141a1ae14: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v10413;

    // 0x141a1ae20: mov rsi, qword ptr [r12 + 0x120]
    rsi = v10426;

    // 0x141a1ae2f: mov rsi, qword ptr [r12 + 0x150]
    rsi = v9895;

    // 0x141a1ae3e: mov rsi, qword ptr [r12 + 0x158]
    rsi = v10290;

    // 0x141a1ae4a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v10320;

    // 0x141a1ae56: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141a1ae7f: mov rsi, rdi
    rsi = v11056;

    // 0x141a1aeb6: imul r9, rax
    r9 = v11076;

    // 0x141a1aed8: mov r9, rdi
    r9 = v11056;

    // 0x141a1aeeb: imul r10, rax
    r10 = v11168;

    // 0x141a1af32: add r8, r14
    r8 = t248;

    // 0x141a1af70: add rsi, r9
    rsi = v11274;

    // 0x141a1afa8: sub rdi, r9
    rdi = v11392;

    // 0x141a1afbb: add rsi, r9
    rsi = v11418;

    // 0x141a1afc2: add rsi, r10
    rsi = v11426;

    // 0x141a1aff9: mov r10, qword ptr [rbp - 0xb8]
    r10 = v10818;

    // 0x141a1b00a: sub r10, r9
    r10 = v11511;

    // 0x141a1b01d: add rdi, r9
    rdi = v11541;

    // 0x141a1b031: add r9, rdx
    r9 = v11559;

    // 0x141a1b0d6: mov r14, qword ptr [rbp - 0xb0]
    r14 = v10978;

    // 0x141a1b0dd: imul r14, r8
    r14 = t249;

    // 0x141a1b0e1: mov r8, qword ptr [rdi + rax]
    r8 = v11215;

    // 0x141a1b0e5: add r14, qword ptr [r9 + rax]
    r14 = t250;

    // 0x141a1b13c: mov r13, qword ptr [rbp - 0xa8]
    r13 = v10991;

    // 0x141a1b143: imul r15, r13
    r15 = t251;

    // 0x141a1b151: mov r11, r15
    r11 = v11829;

    // 0x141a1b154: xor r11, r10
    r11 = t252;

    // 0x141a1b157: imul r11, r10
    r11 = t253;

    // 0x141a1b15b: mov rcx, r11
    rcx = v11844;

    // 0x141a1b15e: shr rcx, 0x3c
    rcx = t254;

    // 0x141a1b162: mov r14, r11
    r14 = v11844;

    // 0x141a1b165: shr r14, 0x20
    r14 = t255;

    // 0x141a1b169: shr r14, cl
    r14 = t256;

    // 0x141a1b17d: mov r12, r15
    r12 = v11829;

    // 0x141a1b180: xor r12, rbx
    r12 = t257;

    // 0x141a1b183: imul r12, rbx
    r12 = t258;

    // 0x141a1b187: mov rcx, r12
    rcx = v11895;

    // 0x141a1b18a: shr rcx, 0x3c
    rcx = t259;

    // 0x141a1b18e: mov r9, r12
    r9 = v11895;

    // 0x141a1b191: shr r9, 0x20
    r9 = t260;

    // 0x141a1b195: shr r9, cl
    r9 = t261;

    // 0x141a1b198: xor r14, r11
    r14 = t262;

    // 0x141a1b19b: imul r14, r10
    r14 = t263;

    // 0x141a1b19f: xor r9, r12
    r9 = t264;

    // 0x141a1b1a2: imul r9, rbx
    r9 = t265;

    // 0x141a1b1b0: mov rbx, r15
    rbx = v11829;

    // 0x141a1b1b3: xor rbx, r11
    rbx = t266;

    // 0x141a1b1b6: imul rbx, r11
    rbx = t267;

    // 0x141a1b1ba: mov rcx, rbx
    rcx = v11957;

    // 0x141a1b1bd: shr rcx, 0x3c
    rcx = t268;

    // 0x141a1b1c1: mov r10, rbx
    r10 = v11957;

    // 0x141a1b1c4: shr r10, 0x20
    r10 = t269;

    // 0x141a1b1c8: shr r10, cl
    r10 = t270;

    // 0x141a1b1cb: xor r10, rbx
    r10 = t271;

    // 0x141a1b1ce: imul r10, r11
    r10 = t272;

    // 0x141a1b1d2: xor r10, r9
    r10 = t273;

    // 0x141a1b1df: mov rbx, r15
    rbx = v11829;

    // 0x141a1b1e9: xor rbx, r11
    rbx = t274;

    // 0x141a1b1ec: imul rbx, r11
    rbx = t275;

    // 0x141a1b1f0: mov rcx, rbx
    rcx = v12026;

    // 0x141a1b1f3: shr rcx, 0x3c
    rcx = t276;

    // 0x141a1b1f7: mov r12, rbx
    r12 = v12026;

    // 0x141a1b1fa: shr r12, 0x20
    r12 = t277;

    // 0x141a1b1fe: shr r12, cl
    r12 = t278;

    // 0x141a1b20b: xor rcx, r10
    rcx = t279;

    // 0x141a1b20e: xor r12, rbx
    r12 = t280;

    // 0x141a1b211: imul r12, r11
    r12 = t281;

    // 0x141a1b215: xor r12, r9
    r12 = t282;

    // 0x141a1b222: xor r10, r12
    r10 = t283;

    // 0x141a1b225: mov r12, qword ptr [rbp - 8]
    r12 = v10888;

    // 0x141a1b23b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v11004;

    // 0x141a1b251: imul r13, r11
    r13 = t284;

    // 0x141a1b259: add r8, r13
    r8 = t285;

    // 0x141a1b26a: mov rdx, qword ptr [rdx + r8]
    rdx = v11215;

    // 0x141a1b278: mov rdx, qword ptr [rsi + r8]
    rdx = v11215;

    // 0x141a1b28f: mov rdx, qword ptr [rdi + r8]
    rdx = v11215;

    // 0x141a1b29e: xor r14, r9
    r14 = t286;

    // 0x141a1b2b2: add rdx, r14
    rdx = t287;

    // 0x141a1b2b7: or r10, rcx
    r10 = t288;

    // 0x141a1b2ba: sete sil
    rsi = t289;

    // 0x141a1b2c8: xor r15, rdi
    r15 = t290;

    // 0x141a1b2cb: imul r15, rdi
    r15 = t291;

    // 0x141a1b2cf: mov rcx, r15
    rcx = v12285;

    // 0x141a1b2d2: shr rcx, 0x3c
    rcx = t292;

    // 0x141a1b2d6: mov r11, r15
    r11 = v12285;

    // 0x141a1b2d9: shr r11, 0x20
    r11 = t293;

    // 0x141a1b2dd: shr r11, cl
    r11 = t294;

    // 0x141a1b2e0: xor r11, r15
    r11 = t295;

    // 0x141a1b2e3: imul r11, rdi
    r11 = t296;

    // 0x141a1b2e7: xor r11, r9
    r11 = t297;

    // 0x141a1b2fc: sete al
    rax = t298;

    // 0x141a1b2ff: and eax, esi
    rax = t299;

    // 0x141a1b30f: mov r13, qword ptr [rbp - 0x38]
    r13 = v10777;

    // 0x141a1b313: mov r10, r13
    r10 = v12367;

    // 0x141a1b316: xor r10, rdi
    r10 = t300;

    // 0x141a1b319: imul r10, rdi
    r10 = t301;

    // 0x141a1b31d: mov rcx, r10
    rcx = v12378;

    // 0x141a1b320: shr rcx, 0x3c
    rcx = t302;

    // 0x141a1b324: mov r9, r10
    r9 = v12378;

    // 0x141a1b327: shr r9, 0x20
    r9 = t303;

    // 0x141a1b32b: shr r9, cl
    r9 = t304;

    // 0x141a1b338: mov rbx, r13
    rbx = v12367;

    // 0x141a1b33b: xor rbx, r11
    rbx = t305;

    // 0x141a1b33e: imul rbx, r11
    rbx = t306;

    // 0x141a1b342: mov rcx, rbx
    rcx = v12418;

    // 0x141a1b345: shr rcx, 0x3c
    rcx = t307;

    // 0x141a1b349: mov rsi, rbx
    rsi = v12418;

    // 0x141a1b34c: shr rsi, 0x20
    rsi = t308;

    // 0x141a1b350: shr rsi, cl
    rsi = t309;

    // 0x141a1b353: xor r9, r10
    r9 = t310;

    // 0x141a1b356: imul r9, rdi
    r9 = t311;

    // 0x141a1b35a: xor rsi, rbx
    rsi = t312;

    // 0x141a1b35d: imul rsi, r11
    rsi = t313;

    // 0x141a1b361: xor r9, rsi
    r9 = t314;

    // 0x141a1b36e: xor rdi, r9
    rdi = t315;

    // 0x141a1b37b: mov r10, r13
    r10 = v12367;

    // 0x141a1b37e: xor r10, r9
    r10 = t316;

    // 0x141a1b381: imul r10, r9
    r10 = t317;

    // 0x141a1b385: mov rcx, r10
    rcx = v12496;

    // 0x141a1b388: shr rcx, 0x3c
    rcx = t318;

    // 0x141a1b38c: mov r11, r10
    r11 = v12496;

    // 0x141a1b38f: shr r11, 0x20
    r11 = t319;

    // 0x141a1b393: shr r11, cl
    r11 = t320;

    // 0x141a1b396: xor r11, r10
    r11 = t321;

    // 0x141a1b399: imul r11, r9
    r11 = t322;

    // 0x141a1b39d: xor r11, rsi
    r11 = t323;

    // 0x141a1b3aa: xor r9, r11
    r9 = t324;

    // 0x141a1b3b7: mov r11, r13
    r11 = v12367;

    // 0x141a1b3ba: xor r11, r10
    r11 = t325;

    // 0x141a1b3bd: imul r11, r10
    r11 = t326;

    // 0x141a1b3c1: mov rcx, r11
    rcx = v12563;

    // 0x141a1b3c4: shr rcx, 0x3c
    rcx = t327;

    // 0x141a1b3c8: mov rbx, r11
    rbx = v12563;

    // 0x141a1b3cb: shr rbx, 0x20
    rbx = t328;

    // 0x141a1b3cf: shr rbx, cl
    rbx = t329;

    // 0x141a1b3d2: or r9, rdi
    r9 = t330;

    // 0x141a1b3d5: xor rbx, r11
    rbx = t331;

    // 0x141a1b3d8: imul rbx, r10
    rbx = t332;

    // 0x141a1b3dc: xor rbx, rsi
    rbx = t333;

    // 0x141a1b3e9: xor rcx, rbx
    rcx = t334;

    // 0x141a1b3ec: imul rdx, rax
    rdx = t335;

    // 0x141a1b3f0: mov r15, qword ptr [rbp - 0x18]
    r15 = v10805;

    // 0x141a1b3f7: mov rax, qword ptr [rbp - 0x10]
    rax = v11298;

    // 0x141a1b40c: sub rdi, rdx
    rdi = t336;

    // 0x141a1b413: or rcx, r9
    rcx = t337;

    // 0x141a1b41b: sete cl
    rcx = t338;

    // 0x141a1b420: mov r8, rcx
    r8 = v12679;

    // 0x141a1b434: mov r9, r13
    r9 = v12367;

    // 0x141a1b437: xor r9, rax
    r9 = t339;

    // 0x141a1b43a: imul r9, rax
    r9 = t340;

    // 0x141a1b43e: mov rcx, r9
    rcx = v12710;

    // 0x141a1b441: shr rcx, 0x3c
    rcx = t341;

    // 0x141a1b445: mov r10, r9
    r10 = v12710;

    // 0x141a1b448: shr r10, 0x20
    r10 = t342;

    // 0x141a1b44c: shr r10, cl
    r10 = t343;

    // 0x141a1b44f: xor r10, r9
    r10 = t344;

    // 0x141a1b452: imul r10, rax
    r10 = t345;

    // 0x141a1b456: xor r10, rsi
    r10 = t346;

    // 0x141a1b460: add rdi, rdx
    rdi = v12626;

    // 0x141a1b463: mov rcx, r10
    rcx = v12750;

    // 0x141a1b466: sub rcx, rdi
    rcx = t347;

    // 0x141a1b473: add r12, rcx
    r12 = t348;

    // 0x141a1b480: mov r10, qword ptr [rbp - 0x30]
    r10 = v11004;

    // 0x141a1b484: mov r9, r10
    r9 = v12798;

    // 0x141a1b48e: mov rcx, r9
    rcx = v12809;

    // 0x141a1b495: mov rdx, r9
    rdx = v12809;

    // 0x141a1b4a3: add r12, rdi
    r12 = v12768;

    // 0x141a1b4b7: mov r9, r10
    r9 = v12798;

    // 0x141a1b4ba: mov r8, r10
    r8 = v12798;

    // 0x141a1b4c4: mov rcx, r9
    rcx = v12874;

    // 0x141a1b4cb: mov rsi, r9
    rsi = v12874;

    // 0x141a1b4e9: mov r9, r10
    r9 = v12798;

    // 0x141a1b4f3: mov rcx, r9
    rcx = v12932;

    // 0x141a1b4fa: mov r10, r9
    r10 = v12932;

    // 0x141a1b52b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10907;

    // 0x141a1b53c: sub r14, r12
    r14 = t349;

    // 0x141a1b55e: mov rdi, r8
    rdi = v12865;

    // 0x141a1b568: mov rcx, rdi
    rcx = v13062;

    // 0x141a1b56f: mov r9, rdi
    r9 = v13062;

    // 0x141a1b59e: mov rbx, rsi
    rbx = v13125;

    // 0x141a1b5af: mov rdi, r8
    rdi = v12865;

    // 0x141a1b5b9: mov rcx, rdi
    rcx = v13156;

    // 0x141a1b5c0: mov r9, rdi
    r9 = v13156;

    // 0x141a1b5d4: sub r9, r12
    r9 = t350;

    // 0x141a1b5d7: sub r9, r14
    r9 = v13203;

    // 0x141a1b5e4: add rax, r9
    rax = t351;

    // 0x141a1b5f1: mov r11, qword ptr [rbp - 0x78]
    r11 = v10790;

    // 0x141a1b5f5: mov rdx, r11
    rdx = v13231;

    // 0x141a1b5ff: mov rcx, rdx
    rcx = v13242;

    // 0x141a1b606: mov rsi, rdx
    rsi = v13242;

    // 0x141a1b61d: mov r10, r11
    r10 = v13231;

    // 0x141a1b627: mov rcx, r10
    rcx = v13289;

    // 0x141a1b62e: mov rdx, r10
    rdx = v13289;

    // 0x141a1b650: mov r9, r11
    r9 = v13231;

    // 0x141a1b65a: mov rcx, r9
    rcx = v13351;

    // 0x141a1b661: mov r10, r9
    r10 = v13351;

    // 0x141a1b69c: mov rdi, r11
    rdi = v13231;

    // 0x141a1b69f: mov r8, r11
    r8 = v13231;

    // 0x141a1b6a9: mov rcx, rdi
    rcx = v13436;

    // 0x141a1b6b0: mov r10, rdi
    r10 = v13436;

    // 0x141a1b6d5: mov r10, qword ptr [rbp - 8]
    r10 = v10888;

    // 0x141a1b6e3: mov r15, rax
    r15 = v13492;

    // 0x141a1b6e6: add rsi, r12
    rsi = v12842;

    // 0x141a1b6f3: sub rdi, rsi
    rdi = t352;

    // 0x141a1b701: mov rax, qword ptr [rbp - 0x48]
    rax = v12196;

    // 0x141a1b70c: mov rcx, qword ptr [rax + rcx]
    rcx = v11215;

    // 0x141a1b71f: mov rbx, rcx
    rbx = v13563;

    // 0x141a1b72c: mov r10, r8
    r10 = v13427;

    // 0x141a1b736: mov rcx, r10
    rcx = v13583;

    // 0x141a1b73d: mov r8, r10
    r8 = v13583;

    // 0x141a1b765: sub r8, r12
    r8 = t353;

    // 0x141a1b768: sub r8, r14
    r8 = v13651;

    // 0x141a1b76b: sub r8, r15
    r8 = v13659;

    // 0x141a1b76e: sub r8, rdi
    r8 = v13667;

    // 0x141a1b77b: add rax, r8
    rax = t354;

    // 0x141a1b77e: add rsi, qword ptr [rbp - 0xc0]
    rsi = t355;

    // 0x141a1b785: add rsi, rdi
    rsi = v13693;

    // 0x141a1b792: add rcx, rsi
    rcx = t356;

    // 0x141a1b7a0: add rcx, rax
    rcx = v13711;

    // 0x141a1b7a3: mov r8, rcx
    r8 = v13734;

    // 0x141a1b7ad: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12105;

    // 0x141a1b7b1: add r13, rdx
    r13 = t357;

    // 0x141a1b7b4: mov rax, qword ptr [rbp - 0x50]
    rax = v12636;

    // 0x141a1b7b8: or rax, qword ptr [rbp - 0xa0]
    rax = v12679;

    // 0x141a1b7c9: mov r10, qword ptr [rbp - 0x40]
    r10 = v12347;

    // 0x141a1b7cd: imul rcx, r10
    rcx = t358;

    // 0x141a1b7df: imul rcx, r10
    rcx = t359;

    // 0x141a1b7e7: or r10, rax
    r10 = v13776;

    // 0x141a1b7ea: mov r14, rax
    r14 = v13767;

    // 0x141a1b7ed: mov rax, r10
    rax = v13810;

    // 0x141a1b7f0: imul rax, r13
    rax = t360;

    // 0x141a1b7f4: sub rdx, rax
    rdx = t361;

    // 0x141a1b801: add rcx, rdx
    rcx = t362;

    // 0x141a1b804: mov rsi, rdx
    rsi = v13825;

    // 0x141a1b811: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10805;

    // 0x141a1b818: add rdx, rsi
    rdx = t363;

    // 0x141a1b820: add rax, rcx
    rax = v13821;

    // 0x141a1b823: sub rdx, rcx
    rdx = v13856;

    // 0x141a1b830: add rcx, rdx
    rcx = t364;

    // 0x141a1b84a: sub r13, rax
    r13 = t365;

    // 0x141a1b84d: add rax, rsi
    rax = t366;

    // 0x141a1b855: add rax, rcx
    rax = v13921;

    // 0x141a1b858: sub r13, rcx
    r13 = v13913;

    // 0x141a1b85b: or r11, rbx
    r11 = v13570;

    // 0x141a1b869: add r13, rax
    r13 = v13933;

    // 0x141a1b86c: mov r12, qword ptr [rbp - 0xf8]
    r12 = v10472;

    // 0x141a1b87c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v11095;

    // 0x141a1b895: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10965;

    // 0x141a1b8a1: mov r9, r14
    r9 = v13817;

    // 0x141a1b8a4: mov r8, r14
    r8 = v13817;

    // 0x141a1b8c8: add r9, rdx
    r9 = v14044;

    // 0x141a1b8d5: mov rax, rdi
    rax = v13847;

    // 0x141a1b8f4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11017;

    // 0x141a1b8f8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v12122;

    // 0x141a1b8fc: lea r15, [rcx + rdx]
    r15 = t367;

    // 0x141a1b900: and rcx, 0xffffffffffffff00
    rcx = t368;

    // 0x141a1b90a: or rax, rcx
    rax = t369;

    // 0x141a1b90d: mov rcx, r10
    rcx = v13810;

    // 0x141a1b910: imul r10, r15
    r10 = t370;

    // 0x141a1b91e: imul r13, rax
    r13 = t371;

    // 0x141a1b922: sub rdx, r10
    rdx = t372;

    // 0x141a1b925: add r13, rdx
    r13 = t373;

    // 0x141a1b928: add rdx, rax
    rdx = t374;

    // 0x141a1b92b: mov r11, rdx
    r11 = v14189;

    // 0x141a1b941: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11253;

    // 0x141a1b945: imul rcx, rdx
    rcx = t375;

    // 0x141a1b949: sub rsi, rcx
    rsi = t376;

    // 0x141a1b953: sub rdx, rcx
    rdx = t377;

    // 0x141a1b956: mov rsi, rdx
    rsi = v14232;

    // 0x141a1b959: lea r14, [rcx + rbx]
    r14 = t378;

    // 0x141a1b967: mov rax, qword ptr [rbp - 0x90]
    rax = v11034;

    // 0x141a1b975: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13018;

    // 0x141a1b980: sub rax, rcx
    rax = v14266;

    // 0x141a1b983: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13125;

    // 0x141a1b996: sub r11, r13
    r11 = v14197;

    // 0x141a1b999: mov rax, rdi
    rax = v14282;

    // 0x141a1b9ae: mov rdx, qword ptr [rbp - 8]
    rdx = v13795;

    // 0x141a1b9b2: add rdi, rdx
    rdi = t379;

    // 0x141a1b9b5: mov r11, r8
    r11 = v14036;

    // 0x141a1b9c0: sub rdx, rdi
    rdx = v14330;

    // 0x141a1b9cd: add rdi, rdx
    rdi = t380;

    // 0x141a1b9d0: mov r8, qword ptr [rbp - 0x10]
    r8 = v13018;

    // 0x141a1b9dc: sub rdx, rdi
    rdx = v14357;

    // 0x141a1b9ed: add rdi, rdx
    rdi = t381;

    // 0x141a1b9f8: or rax, r8
    rax = v14375;

    // 0x141a1b9fb: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14213;

    // 0x141a1ba06: add r14, rdx
    r14 = v14242;

    // 0x141a1ba09: sub rsi, rdx
    rsi = v14240;

    // 0x141a1ba0c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v13949;

    // 0x141a1ba17: add rsi, r14
    rsi = v14449;

    // 0x141a1ba1f: or rax, r11
    rax = v14340;

    // 0x141a1ba22: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10790;

    // 0x141a1ba3b: add rdx, rbx
    rdx = v14203;

    // 0x141a1ba4c: add rdi, qword ptr [rbp - 0xf0]
    rdi = v12213;

    // 0x141a1ba57: add rdi, rdx
    rdi = v14516;

    // 0x141a1ba5f: mov rsi, qword ptr [rbp - 0x138]
    rsi = v10950;

    // 0x141a1ba66: mov rdx, qword ptr [rbp - 0x100]
    rdx = v12179;

    // 0x141a1ba6d: sub rdx, rsi
    rdx = t382;

    // 0x141a1ba74: mov rbx, r8
    rbx = v14465;

    // 0x141a1ba77: add rdx, rsi
    rdx = v14561;

    // 0x141a1ba82: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14055;

    // 0x141a1ba86: add rdx, qword ptr [rbp - 0x40]
    rdx = v14019;

    // 0x141a1ba8a: mov r8, qword ptr [rbp - 0x30]
    r8 = v11004;

    // 0x141a1ba98: sub rsi, rcx
    rsi = v14614;

    // 0x141a1ba9b: add rcx, rdx
    rcx = v14600;

    // 0x141a1ba9e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14284;

    // 0x141a1baa5: sub rsi, rdx
    rsi = v14622;

    // 0x141a1baa8: add rcx, rdx
    rcx = v14630;

    // 0x141a1baaf: add rcx, rsi
    rcx = v14648;

    // 0x141a1bac8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10978;

    // 0x141a1bacf: imul rdx, rsi
    rdx = t383;

    // 0x141a1bae8: add rdi, rdx
    rdi = v14685;

    // 0x141a1baef: add rsi, qword ptr [rbp - 0x128]
    rsi = v11739;

    // 0x141a1bafa: add rsi, rdi
    rsi = v14706;

    // 0x141a1bb05: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10991;

    // 0x141a1bb2f: add rcx, qword ptr [rbp - 0x110]
    rcx = v12137;

    // 0x141a1bb36: mov rdx, qword ptr [rbp - 0x108]
    rdx = v11829;

    // 0x141a1bb3d: add rsi, rdx
    rsi = v14782;

    // 0x141a1bb44: add rcx, rsi
    rcx = v14784;

    // 0x141a1bb64: add rcx, qword ptr [rbp - 0x58]
    rcx = v13898;

    // 0x141a1bb76: add rax, qword ptr [rbp - 0x118]
    rax = v12160;

    // 0x141a1bb81: add rax, rcx
    rax = v14832;

    // 0x141a1bb8c: sub r15, r10
    r15 = t384;

    // 0x141a1bb8f: sub r15, r13
    r15 = v14877;

    // 0x141a1bb92: add r10, rdx
    r10 = t385;

    // 0x141a1bb95: add r10, r13
    r10 = v14893;

    // 0x141a1bb98: mov rax, qword ptr [rbp - 0x80]
    rax = v14313;

    // 0x141a1bb9c: sub r15, rax
    r15 = v14885;

    // 0x141a1bb9f: add r10, rax
    r10 = v14901;

    // 0x141a1bba6: add r10, r15
    r10 = v14919;

    // 0x141a1bbb1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10764;

    // 0x141a1bbb8: mov rdx, qword ptr [rbp - 0x120]
    rdx = v12232;

    // 0x141a1bbbf: lea rax, [rsi + rdx]
    rax = t386;

    // 0x141a1bbc3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v14086;

    // 0x141a1bbc7: sub rdi, rax
    rdi = t387;

    // 0x141a1bbd4: add rcx, rdi
    rcx = t388;

    // 0x141a1bbdb: add rdx, rcx
    rdx = v14952;

    // 0x141a1bbde: mov rdi, rdx
    rdi = v14980;

    // 0x141a1bbeb: sub rdx, rdi
    rdx = t389;

    // 0x141a1bbf3: add rcx, rax
    rcx = v14954;

    // 0x141a1bbf6: mov rax, qword ptr [rbp - 0x48]
    rax = v13546;

    // 0x141a1bbfa: sub rax, rcx
    rax = t390;

    // 0x141a1bbfd: sub rax, rdx
    rax = v15014;

    // 0x141a1bc00: mov rdi, rax
    rdi = v15022;

    // 0x141a1bc0d: add rax, rdi
    rax = t391;

    // 0x141a1bc10: add rcx, rdx
    rcx = v15004;

    // 0x141a1bc1d: add rdx, rcx
    rdx = t392;

    // 0x141a1bc24: add rdx, rax
    rdx = v15052;

    // 0x141a1bc39: add rax, qword ptr [rbp - 0xe8]
    rax = t393;

    // 0x141a1bc48: mov rdx, rsi
    rdx = v14950;

    // 0x141a1bc4b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10818;

    // 0x141a1bc59: sub rcx, rax
    rcx = v15109;

    // 0x141a1bc5c: mov rsi, rcx
    rsi = v15117;

    // 0x141a1bc6c: mov rsi, qword ptr [rbp - 0x130]
    rsi = v10851;

    // 0x141a1bc7a: add rax, rdx
    rax = v15139;

    // 0x141a1bc7d: add rax, rcx
    rax = v15151;

    // 0x141a1bc9b: mov rax, qword ptr [rbp - 0xe0]
    rax = v13632;

    // 0x141a1bcad: add rdx, rax
    rdx = v15202;

    // 0x141a1bcb8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v14421;

    // 0x141a1bcbc: mov rcx, qword ptr [rbp - 8]
    rcx = v14392;

    // 0x141a1bcc0: sub rcx, rdx
    rcx = v15231;

    // 0x141a1bccd: add rax, rcx
    rax = t394;

    // 0x141a1bcd4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13778;

    // 0x141a1bcd8: add rcx, rsi
    rcx = t395;

    // 0x141a1bcdb: add rcx, qword ptr [rbp - 0x18]
    rcx = v15257;

    // 0x141a1bcdf: add rcx, qword ptr [rbp - 0x70]
    rcx = v15265;

    // 0x141a1bce3: add rcx, rdx
    rcx = v15273;

    // 0x141a1bce6: add rcx, rax
    rcx = v15281;

    // 0x141a1bcf3: add rax, rcx
    rax = t396;

    // 0x141a1bcf6: add rax, qword ptr [rbp - 0xd8]
    rax = t397;

    // 0x141a1bd04: pop rbp
    rbp = v10737;

    // 0x1403aa56a: mov rsp, r12
    rsp = v13979;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13971;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14471;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14542;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14579;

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
    rax = v14660;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14730;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14796;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14858;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14931;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401a3690: mov r15, rcx
    r15 = v15341;

    // 0x1401a369d: mov r9, rdx
    r9 = v15397;

    // 0x1401a36a0: imul r9, rax
    r9 = t398;

    // 0x1401a36a4: mov rbx, r9
    rbx = v15529;

    // 0x1401a36a7: shr rbx, 0x20
    rbx = t399;

    // 0x1401a36ab: mov rcx, r9
    rcx = v15529;

    // 0x1401a36ae: shr rcx, 0x3c
    rcx = t400;

    // 0x1401a36b2: shr rbx, cl
    rbx = t401;

    // 0x1401a36b5: mov rsi, r8
    rsi = v15347;

    // 0x1401a36b8: xor rbx, r9
    rbx = t402;

    // 0x1401a36bb: imul rbx, rax
    rbx = t403;

    // 0x1401a36bf: xor rbx, rdx
    rbx = t404;

    // 0x1401a36cc: imul rax, rbx
    rax = t405;

    // 0x1401a36da: xor r8, rax
    r8 = t406;

    // 0x1401a36dd: xor ebp, ebp
    rbp = 0x0;

    // 0x1401a36df: mov rcx, rsi
    rcx = v15558;

    // 0x14027c200: mov rax, rcx
    rax = v15600;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001feea0;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t407;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t408;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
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
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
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
    *(uint8_t*)0x7fff001fee97 = t423;
    *(uint8_t*)0x7fff001fee96 = t424;
    *(uint8_t*)0x7fff001fee95 = t425;
    *(uint8_t*)0x7fff001fee94 = t426;
    *(uint8_t*)0x7fff001fee93 = t427;
    *(uint8_t*)0x7fff001fee92 = t428;
    *(uint8_t*)0x7fff001fee91 = t429;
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

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t430;
    *(uint8_t*)0x7fff001feece = t431;
    *(uint8_t*)0x7fff001feecd = t432;
    *(uint8_t*)0x7fff001feecc = t433;
    *(uint8_t*)0x7fff001feecb = t434;
    *(uint8_t*)0x7fff001feeca = t435;
    *(uint8_t*)0x7fff001feec9 = t436;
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
    *(uint8_t*)0x7fff001fee27 = t437;
    *(uint8_t*)0x7fff001fee26 = t438;
    *(uint8_t*)0x7fff001fee25 = t439;
    *(uint8_t*)0x7fff001fee24 = t440;
    *(uint8_t*)0x7fff001fee23 = t441;
    *(uint8_t*)0x7fff001fee22 = t442;
    *(uint8_t*)0x7fff001fee21 = t443;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t444;
    *(uint8_t*)0x7fff001fef2e = t445;
    *(uint8_t*)0x7fff001fef2d = t446;
    *(uint8_t*)0x7fff001fef2c = t447;
    *(uint8_t*)0x7fff001fef2b = t448;
    *(uint8_t*)0x7fff001fef2a = t449;
    *(uint8_t*)0x7fff001fef29 = t450;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t451;
    *(uint8_t*)0x7fff001fef3e = t452;
    *(uint8_t*)0x7fff001fef3d = t453;
    *(uint8_t*)0x7fff001fef3c = t454;
    *(uint8_t*)0x7fff001fef3b = t455;
    *(uint8_t*)0x7fff001fef3a = t456;
    *(uint8_t*)0x7fff001fef39 = t457;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t458;
    *(uint8_t*)0x7fff001fef46 = t459;
    *(uint8_t*)0x7fff001fef45 = t460;
    *(uint8_t*)0x7fff001fef44 = t461;
    *(uint8_t*)0x7fff001fef43 = t462;
    *(uint8_t*)0x7fff001fef42 = t463;
    *(uint8_t*)0x7fff001fef41 = t464;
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
    *(uint8_t*)0x7fff001fef67 = t465;
    *(uint8_t*)0x7fff001fef66 = t466;
    *(uint8_t*)0x7fff001fef65 = t467;
    *(uint8_t*)0x7fff001fef64 = t468;
    *(uint8_t*)0x7fff001fef63 = t469;
    *(uint8_t*)0x7fff001fef62 = t470;
    *(uint8_t*)0x7fff001fef61 = t471;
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
    *(uint8_t*)0x7fff001fef97 = t472;
    *(uint8_t*)0x7fff001fef96 = t473;
    *(uint8_t*)0x7fff001fef95 = t474;
    *(uint8_t*)0x7fff001fef94 = t475;
    *(uint8_t*)0x7fff001fef93 = t476;
    *(uint8_t*)0x7fff001fef92 = t477;
    *(uint8_t*)0x7fff001fef91 = t478;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t479;
    *(uint8_t*)0x7fff001fef9e = t480;
    *(uint8_t*)0x7fff001fef9d = t481;
    *(uint8_t*)0x7fff001fef9c = t482;
    *(uint8_t*)0x7fff001fef9b = t483;
    *(uint8_t*)0x7fff001fef9a = t484;
    *(uint8_t*)0x7fff001fef99 = t485;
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
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041c83c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418abaad: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418ababe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ee879a: push rbp
    *(uint8_t*)0x7fff001fee37 = t465;
    *(uint8_t*)0x7fff001fee36 = t466;
    *(uint8_t*)0x7fff001fee35 = t467;
    *(uint8_t*)0x7fff001fee34 = t468;
    *(uint8_t*)0x7fff001fee33 = t469;
    *(uint8_t*)0x7fff001fee32 = t470;
    *(uint8_t*)0x7fff001fee31 = t471;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ee87ac: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v2794;

    // 0x141ee87c7: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb99a43cb01c1fc1b;

    // 0x141ee87cd: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v2826;

    // 0x141ee87e0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb99a43cb01c1fc1c;

    // 0x141ee8808: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2860;

    // 0x141ee8832: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x141ee886d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t493;
    *(uint8_t*)0x7fff001fed7e = t494;
    *(uint8_t*)0x7fff001fed7d = t495;
    *(uint8_t*)0x7fff001fed7c = t496;
    *(uint8_t*)0x7fff001fed7b = t497;
    *(uint8_t*)0x7fff001fed7a = t498;
    *(uint8_t*)0x7fff001fed79 = t499;
    *(uint64_t*)0x7fff001fed78 = v2986;

    // 0x141ee887c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t500;
    *(uint8_t*)0x7fff001feda6 = t501;
    *(uint8_t*)0x7fff001feda5 = t502;
    *(uint8_t*)0x7fff001feda4 = t503;
    *(uint8_t*)0x7fff001feda3 = t504;
    *(uint8_t*)0x7fff001feda2 = t505;
    *(uint8_t*)0x7fff001feda1 = t506;
    *(uint64_t*)0x7fff001feda0 = v3003;

    // 0x141ee888a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t507;
    *(uint8_t*)0x7fff001fed86 = t508;
    *(uint8_t*)0x7fff001fed85 = t509;
    *(uint8_t*)0x7fff001fed84 = t510;
    *(uint8_t*)0x7fff001fed83 = t511;
    *(uint8_t*)0x7fff001fed82 = t512;
    *(uint8_t*)0x7fff001fed81 = t513;
    *(uint64_t*)0x7fff001fed80 = v3016;

    // 0x141ee8898: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3029;

    // 0x141ee88a3: mov qword ptr [rbp - 0x1b8], rbx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v2792;

    // 0x141ee88aa: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3042;

    // 0x141ee88b5: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t514;
    *(uint8_t*)0x7fff001fedde = t515;
    *(uint8_t*)0x7fff001feddd = t516;
    *(uint8_t*)0x7fff001feddc = t517;
    *(uint8_t*)0x7fff001feddb = t518;
    *(uint8_t*)0x7fff001fedda = t519;
    *(uint8_t*)0x7fff001fedd9 = t520;
    *(uint64_t*)0x7fff001fedd8 = v3066;

    // 0x141ee88c0: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t521;
    *(uint8_t*)0x7fff001fec76 = t522;
    *(uint8_t*)0x7fff001fec75 = t523;
    *(uint8_t*)0x7fff001fec74 = t524;
    *(uint8_t*)0x7fff001fec73 = t525;
    *(uint8_t*)0x7fff001fec72 = t526;
    *(uint8_t*)0x7fff001fec71 = t527;
    *(uint64_t*)0x7fff001fec70 = v3079;

    // 0x141ee88ce: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t528;
    *(uint8_t*)0x7fff001fed46 = t529;
    *(uint8_t*)0x7fff001fed45 = t530;
    *(uint8_t*)0x7fff001fed44 = t531;
    *(uint8_t*)0x7fff001fed43 = t532;
    *(uint8_t*)0x7fff001fed42 = t533;
    *(uint8_t*)0x7fff001fed41 = t534;
    *(uint64_t*)0x7fff001fed40 = v3092;

    // 0x141ee88dc: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t535;
    *(uint8_t*)0x7fff001fec6e = t536;
    *(uint8_t*)0x7fff001fec6d = t537;
    *(uint8_t*)0x7fff001fec6c = t538;
    *(uint8_t*)0x7fff001fec6b = t539;
    *(uint8_t*)0x7fff001fec6a = t540;
    *(uint8_t*)0x7fff001fec69 = t541;
    *(uint64_t*)0x7fff001fec68 = v3105;

    // 0x141ee890c: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2946;

    // 0x141ee8924: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2858;

    // 0x141ee899f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3205;

    // 0x141ee8a1b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee8a2a: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v2974;

    // 0x141ee8a41: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3536;

    // 0x141ee8aed: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3725;

    // 0x141ee8af4: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3743;

    // 0x141ee8b08: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v3572;

    // 0x141ee8b2e: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3714;

    // 0x141ee8b41: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2823e4060f835a75;

    // 0x141ee8b48: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3860;

    // 0x141ee8b4f: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3873;

    // 0x141ee8b8f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3944;

    // 0x141ee8b9d: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3964;

    // 0x141ee8c2c: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4134;

    // 0x141ee8c3f: mov ebx, edi
    *(bytes<0>*)<sym> = t542;

    // 0x141ee8c41: and ebx, edx
    *(bytes<0>*)<sym> = t543;

    // 0x141ee8c4a: lea r8d, [rax + rdi]
    *(bytes<0>*)<sym> = t542;

    // 0x141ee8c51: and eax, edx
    *(bytes<0>*)<sym> = t544;

    // 0x141ee8c53: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t545;
    *(uint8_t*)0x7fff001fec86 = t546;
    *(uint8_t*)0x7fff001fec85 = t547;
    *(uint8_t*)0x7fff001fec84 = t548;
    *(uint8_t*)0x7fff001fec83 = t549;
    *(uint8_t*)0x7fff001fec82 = t550;
    *(uint8_t*)0x7fff001fec81 = t551;
    *(uint64_t*)0x7fff001fec80 = v4172;

    // 0x141ee8c5d: and r8d, edx
    *(bytes<0>*)<sym> = t544;

    // 0x141ee8c6a: mov r10d, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x141ee8c70: and r10d, edx
    *(bytes<0>*)<sym> = t553;

    // 0x141ee8c7f: lea r8d, [rcx + rdi]
    *(bytes<0>*)<sym> = t542;

    // 0x141ee8c86: and r8d, esi
    *(bytes<0>*)<sym> = t554;

    // 0x141ee8c8b: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee8c98: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = t555;
    *(uint8_t*)0x7fff001fec8e = t556;
    *(uint8_t*)0x7fff001fec8d = t557;
    *(uint8_t*)0x7fff001fec8c = t558;
    *(uint8_t*)0x7fff001fec8b = t559;
    *(uint8_t*)0x7fff001fec8a = t560;
    *(uint8_t*)0x7fff001fec89 = t561;
    *(uint64_t*)0x7fff001fec88 = v4220;

    // 0x141ee8c9f: add r11d, r9d
    *(bytes<0>*)<sym> = t562;

    // 0x141ee8ca2: and r11d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x141ee8ca5: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee8cab: adc r8d, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x141ee8cb8: and r14d, esi
    *(bytes<0>*)<sym> = t565;

    // 0x141ee8cc2: mov qword ptr [rbp - 0x1a0], rbx
    *(uint8_t*)0x7fff001fec97 = t566;
    *(uint8_t*)0x7fff001fec96 = t567;
    *(uint8_t*)0x7fff001fec95 = t568;
    *(uint8_t*)0x7fff001fec94 = t569;
    *(uint8_t*)0x7fff001fec93 = t570;
    *(uint8_t*)0x7fff001fec92 = t571;
    *(uint8_t*)0x7fff001fec91 = t572;
    *(uint64_t*)0x7fff001fec90 = v4354;

    // 0x141ee8cc9: mov r8d, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x141ee8ccc: and r8d, esi
    *(bytes<0>*)<sym> = t574;

    // 0x141ee8cd2: mov r15d, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x141ee8cda: cmp r10d, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x141ee8ce3: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee8cf0: or r9d, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x141ee8cf3: lea r12d, [r9 + r15]
    *(bytes<0>*)<sym> = t577;

    // 0x141ee8cf7: and r12d, esi
    *(bytes<0>*)<sym> = t578;

    // 0x141ee8cfa: cmp r14d, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x141ee8cfd: adc r15d, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x141ee8d17: and r11d, esi
    *(bytes<0>*)<sym> = t581;

    // 0x141ee8d1e: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t582;
    *(uint8_t*)0x7fff001fec9e = t583;
    *(uint8_t*)0x7fff001fec9d = t584;
    *(uint8_t*)0x7fff001fec9c = t585;
    *(uint8_t*)0x7fff001fec9b = t586;
    *(uint8_t*)0x7fff001fec9a = t587;
    *(uint8_t*)0x7fff001fec99 = t588;
    *(uint64_t*)0x7fff001fec98 = v4512;

    // 0x141ee8d25: mov r14d, edx
    *(bytes<0>*)<sym> = t589;

    // 0x141ee8d2b: cmp r12d, r11d
    *(bytes<0>*)<sym> = t590;

    // 0x141ee8d35: cmp r8d, r12d
    *(bytes<0>*)<sym> = t591;

    // 0x141ee8d42: cmp r9d, ecx
    *(bytes<0>*)<sym> = v4443;

    // 0x141ee8d50: movzx ecx, cl
    *(bytes<0>*)<sym> = t592;
    *(bytes<0>*)<sym> = t593;

    // 0x141ee8df9: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t594;
    *(uint8_t*)0x7fff001fed76 = t595;
    *(uint8_t*)0x7fff001fed75 = t596;
    *(uint8_t*)0x7fff001fed74 = t597;
    *(uint8_t*)0x7fff001fed73 = t598;
    *(uint8_t*)0x7fff001fed72 = t599;
    *(uint8_t*)0x7fff001fed71 = t600;
    *(uint64_t*)0x7fff001fed70 = v4626;

    // 0x141ee8e22: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t601;
    *(uint8_t*)0x7fff001fedd6 = t602;
    *(uint8_t*)0x7fff001fedd5 = t603;
    *(uint8_t*)0x7fff001fedd4 = t604;
    *(uint8_t*)0x7fff001fedd3 = t605;
    *(uint8_t*)0x7fff001fedd2 = t606;
    *(uint8_t*)0x7fff001fedd1 = t607;
    *(uint64_t*)0x7fff001fedd0 = v4762;

    // 0x141ee8e72: cmp r11, rcx
    *(bytes<0>*)<sym> = t608;

    // 0x141ee8e7d: and eax, esi
    *(bytes<0>*)<sym> = t609;

    // 0x141ee8e7f: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t610;
    *(uint8_t*)0x7fff001fed0e = t611;
    *(uint8_t*)0x7fff001fed0d = t612;
    *(uint8_t*)0x7fff001fed0c = t613;
    *(uint8_t*)0x7fff001fed0b = t614;
    *(uint8_t*)0x7fff001fed0a = t615;
    *(uint8_t*)0x7fff001fed09 = t616;
    *(uint64_t*)0x7fff001fed08 = v4958;

    // 0x141ee8ec8: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x53;
    *(uint8_t*)0x7fff001fecf6 = 0x5e;
    *(uint8_t*)0x7fff001fecf5 = 0x5e;
    *(uint8_t*)0x7fff001fecf4 = 0x44;
    *(uint8_t*)0x7fff001fecf3 = 0x15;
    *(uint8_t*)0x7fff001fecf2 = 0x3e;
    *(uint8_t*)0x7fff001fecf1 = 0x2e;
    *(uint64_t*)0x7fff001fecf0 = v5038;

    // 0x141ee8fbb: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v5314;

    // 0x141ee9003: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdf5148ef41c7aa74;

    // 0x141ee9013: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5417;

    // 0x141ee9077: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v5543;

    // 0x141ee908b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5560;

    // 0x141ee909e: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v5594;

    // 0x141ee90cd: cmp rax, rdi
    *(bytes<0>*)<sym> = v5612;

    // 0x141ee90d4: cmp r10, rdi
    *(bytes<0>*)<sym> = v5655;

    // 0x141ee914c: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x48;
    *(uint8_t*)0x7fff001feca6 = 0xac;
    *(uint8_t*)0x7fff001feca5 = 0xa3;
    *(uint8_t*)0x7fff001feca4 = 0x38;
    *(uint8_t*)0x7fff001feca3 = 0x99;
    *(uint8_t*)0x7fff001feca2 = 0xc1;
    *(uint8_t*)0x7fff001feca1 = 0x8a;
    *(uint64_t*)0x7fff001feca0 = v5822;

    // 0x141ee9195: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xa9;
    *(uint8_t*)0x7fff001fecae = 0xcb;
    *(uint8_t*)0x7fff001fecad = 0xf3;
    *(uint8_t*)0x7fff001fecac = 0x6e;
    *(uint8_t*)0x7fff001fecab = 0x8;
    *(uint8_t*)0x7fff001fecaa = 0x35;
    *(uint8_t*)0x7fff001feca9 = 0xd;
    *(uint64_t*)0x7fff001feca8 = v5906;

    // 0x141ee91e4: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x99;
    *(uint8_t*)0x7fff001fecbe = 0x2d;
    *(uint8_t*)0x7fff001fecbd = 0x46;
    *(uint8_t*)0x7fff001fecbc = 0xd6;
    *(uint8_t*)0x7fff001fecbb = 0xcf;
    *(uint8_t*)0x7fff001fecba = 0x22;
    *(uint8_t*)0x7fff001fecb9 = 0x2b;
    *(uint64_t*)0x7fff001fecb8 = v6004;

    // 0x141ee91ef: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v6022;

    // 0x141ee9215: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141ee925b: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee9263: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x10;
    *(uint8_t*)0x7fff001fecc9 = 0x16;
    *(uint64_t*)0x7fff001fecc8 = v6186;

    // 0x141ee926d: cmp eax, edi
    *(bytes<0>*)<sym> = 0x3dc3;

    // 0x141ee9275: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee92ae: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee92c4: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee92f3: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x2b;
    *(uint8_t*)0x7fff001fecd9 = 0x64;
    *(uint64_t*)0x7fff001fecd8 = v6419;

    // 0x141ee9309: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x500;

    // 0x141ee9314: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffb00;

    // 0x141ee9327: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee9333: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee9343: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141ee934f: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6583;

    // 0x141ee9420: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xfe;
    *(uint8_t*)0x7fff001fecd6 = 0xef;
    *(uint8_t*)0x7fff001fecd5 = 0xf3;
    *(uint8_t*)0x7fff001fecd4 = 0x56;
    *(uint8_t*)0x7fff001fecd3 = 0xe2;
    *(uint8_t*)0x7fff001fecd2 = 0xf7;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v6843;

    // 0x141ee942d: mov dword ptr [rbp - 0xcc], esi
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141ee946c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x39;
    *(uint8_t*)0x7fff001fece6 = 0xc7;
    *(uint8_t*)0x7fff001fece5 = 0x2a;
    *(uint8_t*)0x7fff001fece4 = 0xe4;
    *(uint8_t*)0x7fff001fece3 = 0x32;
    *(uint8_t*)0x7fff001fece2 = 0x76;
    *(uint8_t*)0x7fff001fece1 = 0x78;
    *(uint64_t*)0x7fff001fece0 = v6930;

    // 0x141ee947b: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v6950;

    // 0x141ee9489: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v6972;

    // 0x141ee9497: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6990;

    // 0x141ee94a3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7010;

    // 0x141ee94c5: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v7050;

    // 0x141ee959a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7292;

    // 0x141ee95da: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v7370;

    // 0x141ee961d: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v7457;

    // 0x141ee9657: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v7533;

    // 0x141ee9661: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7551;

    // 0x141ee9694: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t617;
    *(uint8_t*)0x7fff001fedbe = t618;
    *(uint8_t*)0x7fff001fedbd = t619;
    *(uint8_t*)0x7fff001fedbc = t620;
    *(uint8_t*)0x7fff001fedbb = t621;
    *(uint8_t*)0x7fff001fedba = t622;
    *(uint8_t*)0x7fff001fedb9 = t623;
    *(uint64_t*)0x7fff001fedb8 = v7626;

    // 0x141ee96b2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7669;

    // 0x141ee96f1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7763;

    // 0x141ee9701: mov eax, r15d
    *(bytes<0>*)<sym> = t624;

    // 0x141ee9704: and eax, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x141ee9706: add eax, eax
    *(bytes<0>*)<sym> = t626;

    // 0x141ee9708: lea edx, [r15 + rcx]
    *(bytes<0>*)<sym> = t627;

    // 0x141ee9711: and edx, edi
    *(bytes<0>*)<sym> = t628;

    // 0x141ee9713: neg eax
    *(bytes<0>*)<sym> = t629;

    // 0x141ee9715: lea r9d, [r15 + rax]
    *(bytes<0>*)<sym> = t630;

    // 0x141ee9719: add r9d, 0x52a1e
    *(bytes<0>*)<sym> = t631;

    // 0x141ee9720: and r9d, edi
    *(bytes<0>*)<sym> = t632;

    // 0x141ee972d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t633;
    *(uint8_t*)0x7fff001fedc6 = t634;
    *(uint8_t*)0x7fff001fedc5 = t635;
    *(uint8_t*)0x7fff001fedc4 = t636;
    *(uint8_t*)0x7fff001fedc3 = t637;
    *(uint8_t*)0x7fff001fedc2 = t638;
    *(uint8_t*)0x7fff001fedc1 = t639;
    *(uint64_t*)0x7fff001fedc0 = v7850;

    // 0x141ee9738: and eax, 0xa25e4
    *(bytes<0>*)<sym> = t640;

    // 0x141ee973f: cmp edx, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x141ee9748: cmp r9d, edx
    *(bytes<0>*)<sym> = t642;

    // 0x141ee974f: lea ecx, [rsi + rdi]
    *(bytes<0>*)<sym> = t643;

    // 0x141ee9755: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v7902;

    // 0x141ee975e: lea r8d, [rcx + rsi]
    *(bytes<0>*)<sym> = t644;

    // 0x141ee9765: sub r8d, eax
    *(bytes<0>*)<sym> = t645;

    // 0x141ee9768: sub r8d, r12d
    *(bytes<0>*)<sym> = t646;

    // 0x141ee977a: and edx, edi
    *(bytes<0>*)<sym> = t647;

    // 0x141ee977c: and r14d, edi
    *(bytes<0>*)<sym> = t648;

    // 0x141ee978a: and r15d, 0x199f32
    *(bytes<0>*)<sym> = t649;

    // 0x141ee9794: cmp edx, esi
    *(bytes<0>*)<sym> = t650;

    // 0x141ee979c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t651;

    // 0x141ee97a5: mov edi, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x141ee97a7: and edi, r13d
    *(bytes<0>*)<sym> = t653;

    // 0x141ee97aa: or edi, r10d
    *(bytes<0>*)<sym> = t654;

    // 0x141ee97b0: cmp r14d, edx
    *(bytes<0>*)<sym> = t655;

    // 0x141ee97b7: or eax, r12d
    *(bytes<0>*)<sym> = t656;

    // 0x141ee97ba: neg eax
    *(bytes<0>*)<sym> = t657;

    // 0x141ee97bf: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t658;

    // 0x141ee97c8: add edi, r11d
    *(bytes<0>*)<sym> = t659;

    // 0x141ee97cb: mov edx, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x141ee97ce: and edx, r12d
    *(bytes<0>*)<sym> = t661;

    // 0x141ee97d1: or edx, r13d
    *(bytes<0>*)<sym> = t662;

    // 0x141ee97d9: add eax, edi
    *(bytes<0>*)<sym> = t663;

    // 0x141ee97e4: and r11d, r14d
    *(bytes<0>*)<sym> = t664;

    // 0x141ee97e7: sub eax, r15d
    *(bytes<0>*)<sym> = t665;

    // 0x141ee97ea: sub eax, edx
    *(bytes<0>*)<sym> = t666;

    // 0x141ee97ec: and r14d, eax
    *(bytes<0>*)<sym> = t667;

    // 0x141ee9815: xor eax, esi
    *(bytes<0>*)<sym> = t668;

    // 0x141ee9820: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t669;

    // 0x141ee9831: cmp r11d, esi
    *(bytes<0>*)<sym> = t670;

    // 0x141ee9841: or edx, r15d
    *(bytes<0>*)<sym> = t671;

    // 0x141ee9844: neg edx
    *(bytes<0>*)<sym> = t672;

    // 0x141ee9846: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t673;

    // 0x141ee9852: cmp r14d, r11d
    *(bytes<0>*)<sym> = t674;

    // 0x141ee986a: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed6f = t675;
    *(uint8_t*)0x7fff001fed6e = t676;
    *(uint8_t*)0x7fff001fed6d = t677;
    *(uint8_t*)0x7fff001fed6c = t678;
    *(uint8_t*)0x7fff001fed6b = t679;
    *(uint8_t*)0x7fff001fed6a = t680;
    *(uint8_t*)0x7fff001fed69 = t681;
    *(uint64_t*)0x7fff001fed68 = v8366;

    // 0x141ee987f: mov qword ptr [rdi + rdx], rsi
    *(uint64_t*)0x7fff001fed68 = v8385;

    // 0x141ee9889: movzx eax, cl
    *(bytes<0>*)<sym> = t682;
    *(bytes<0>*)<sym> = t683;

    // 0x141ee98a4: cmp qword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = v7370;

    // 0x141ee98df: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8512;

    // 0x141ee98e9: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8505;

    // 0x141ee98fa: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t684;
    *(uint8_t*)0x7fff001fed7e = t685;
    *(uint8_t*)0x7fff001fed7d = t686;
    *(uint8_t*)0x7fff001fed7c = t687;
    *(uint8_t*)0x7fff001fed7b = t688;
    *(uint8_t*)0x7fff001fed7a = t689;
    *(uint8_t*)0x7fff001fed79 = t690;
    *(uint64_t*)0x7fff001fed78 = v8549;

    // 0x141ee99bc: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v8741;

    // 0x141ee99ca: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v8763;

    // 0x141ee99f4: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee99f9: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee9b09: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v9188;

    // 0x141ee9bbd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t691;
    *(uint8_t*)0x7fff001fedde = t692;
    *(uint8_t*)0x7fff001feddd = t693;
    *(uint8_t*)0x7fff001feddc = t694;
    *(uint8_t*)0x7fff001feddb = t695;
    *(uint8_t*)0x7fff001fedda = t696;
    *(uint8_t*)0x7fff001fedd9 = t697;
    *(uint64_t*)0x7fff001fedd8 = v9396;

    // 0x141ee9bc8: mov ebx, eax
    *(bytes<0>*)<sym> = t698;

    // 0x141ee9bcf: and ebx, edi
    *(bytes<0>*)<sym> = t699;

    // 0x141ee9bd7: mov ecx, eax
    *(bytes<0>*)<sym> = t698;

    // 0x141ee9bd9: and ecx, r9d
    *(bytes<0>*)<sym> = t700;

    // 0x141ee9bdc: add ecx, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x141ee9bde: add r9d, eax
    *(bytes<0>*)<sym> = t702;

    // 0x141ee9be1: and r9d, edi
    *(bytes<0>*)<sym> = t703;

    // 0x141ee9be4: neg ecx
    *(bytes<0>*)<sym> = t704;

    // 0x141ee9be6: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t705;

    // 0x141ee9be9: add edx, 0x1483e6
    *(bytes<0>*)<sym> = t706;

    // 0x141ee9bef: and edx, edi
    *(bytes<0>*)<sym> = t707;

    // 0x141ee9bf8: mov esi, ecx
    *(bytes<0>*)<sym> = t708;

    // 0x141ee9bfa: and esi, edi
    *(bytes<0>*)<sym> = t709;

    // 0x141ee9c06: and r11d, 0x2d5a36
    *(bytes<0>*)<sym> = t710;

    // 0x141ee9c0f: cmp edx, r9d
    *(bytes<0>*)<sym> = t711;

    // 0x141ee9c16: cmp r9d, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x141ee9c19: adc ecx, 0x36ad1b
    *(bytes<0>*)<sym> = t713;

    // 0x141ee9c22: sub r9d, r11d
    *(bytes<0>*)<sym> = t714;

    // 0x141ee9c25: sub r9d, edi
    *(bytes<0>*)<sym> = t715;

    // 0x141ee9c32: and ebx, r8d
    *(bytes<0>*)<sym> = t716;

    // 0x141ee9c35: and ecx, r8d
    *(bytes<0>*)<sym> = t717;

    // 0x141ee9c43: and eax, 0x48cf3
    *(bytes<0>*)<sym> = t718;

    // 0x141ee9c4b: cmp ebx, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x141ee9c54: or r8d, edi
    *(bytes<0>*)<sym> = t720;

    // 0x141ee9c57: neg r8d
    *(bytes<0>*)<sym> = t721;

    // 0x141ee9c5c: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t722;

    // 0x141ee9c66: and ebx, edi
    *(bytes<0>*)<sym> = t723;

    // 0x141ee9c68: or ebx, r10d
    *(bytes<0>*)<sym> = t724;

    // 0x141ee9c6b: add ebx, eax
    *(bytes<0>*)<sym> = t725;

    // 0x141ee9c6d: cmp ecx, esi
    *(bytes<0>*)<sym> = t726;

    // 0x141ee9c6f: adc r9d, 0
    *(bytes<0>*)<sym> = t727;

    // 0x141ee9c73: sub r9d, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x141ee9c76: add r9d, 0xa4679
    *(bytes<0>*)<sym> = t729;

    // 0x141ee9d95: cmp r14d, r8d
    *(bytes<0>*)<sym> = t730;

    // 0x141ee9da2: add r14d, ebx
    *(bytes<0>*)<sym> = t731;

    // 0x141ee9db2: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t732;

    // 0x141ee9dbd: and r9d, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x141ee9dc0: add r9d, dword ptr [rbp - 0x1a0]
    *(bytes<0>*)<sym> = t734;

    // 0x141ee9dd4: or r14d, r9d
    *(bytes<0>*)<sym> = t735;

    // 0x141ee9dde: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t736;

    // 0x141ee9df2: movzx r9d, bl
    *(bytes<0>*)<sym> = t737;
    *(bytes<0>*)<sym> = t738;

    // 0x141ee9ea2: mov qword ptr [r8], r9
    *(uint64_t*)0x7fff001fee40 = v10374;

    // 0x141ee9eac: mov qword ptr [r8 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t739;
    *(uint8_t*)0x7fff001fee4e = t740;
    *(uint8_t*)0x7fff001fee4d = t741;
    *(uint8_t*)0x7fff001fee4c = t742;
    *(uint8_t*)0x7fff001fee4b = t743;
    *(uint8_t*)0x7fff001fee4a = t744;
    *(uint8_t*)0x7fff001fee49 = t745;
    *(uint64_t*)0x7fff001fee48 = v10387;

    // 0x141ee9eb7: mov qword ptr [r8 + 0x50], r12
    *(uint64_t*)0x7fff001fee90 = v10400;

    // 0x141ee9ebf: mov qword ptr [r8 + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v10413;

    // 0x141ee9eca: mov qword ptr [r8 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t746;
    *(uint8_t*)0x7fff001fef66 = t747;
    *(uint8_t*)0x7fff001fef65 = t748;
    *(uint8_t*)0x7fff001fef64 = t749;
    *(uint8_t*)0x7fff001fef63 = t750;
    *(uint8_t*)0x7fff001fef62 = t751;
    *(uint8_t*)0x7fff001fef61 = t752;
    *(uint64_t*)0x7fff001fef60 = v10426;

    // 0x141ee9ed1: mov qword ptr [r8 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t753;
    *(uint8_t*)0x7fff001fef96 = t754;
    *(uint8_t*)0x7fff001fef95 = t755;
    *(uint8_t*)0x7fff001fef94 = t756;
    *(uint8_t*)0x7fff001fef93 = t757;
    *(uint8_t*)0x7fff001fef92 = t758;
    *(uint8_t*)0x7fff001fef91 = t759;
    *(uint64_t*)0x7fff001fef90 = v9895;

    // 0x141ee9ed8: mov qword ptr [r8 + 0x158], rdi
    *(uint64_t*)0x7fff001fef98 = v10290;

    // 0x141ee9edf: mov qword ptr [r8 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t760;
    *(uint8_t*)0x7fff001fefb6 = t761;
    *(uint8_t*)0x7fff001fefb5 = t762;
    *(uint8_t*)0x7fff001fefb4 = t763;
    *(uint8_t*)0x7fff001fefb3 = t764;
    *(uint8_t*)0x7fff001fefb2 = t765;
    *(uint8_t*)0x7fff001fefb1 = t766;
    *(uint64_t*)0x7fff001fefb0 = v10320;

    // 0x141ee9f52: mov qword ptr [r8 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10576;

    // 0x141a1ad43: push rbp
    *(uint8_t*)0x7fff001fee37 = t767;
    *(uint8_t*)0x7fff001fee36 = t768;
    *(uint8_t*)0x7fff001fee35 = t769;
    *(uint8_t*)0x7fff001fee34 = t770;
    *(uint8_t*)0x7fff001fee33 = t771;
    *(uint8_t*)0x7fff001fee32 = t772;
    *(uint8_t*)0x7fff001fee31 = t773;
    *(uint64_t*)0x7fff001fee30 = v10737;

    // 0x141a1ad52: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x98;
    *(uint8_t*)0x7fff001fed76 = 0xe9;
    *(uint8_t*)0x7fff001fed75 = 0x41;
    *(uint8_t*)0x7fff001fed74 = 0x78;
    *(uint8_t*)0x7fff001fed73 = 0xe8;
    *(uint8_t*)0x7fff001fed72 = 0x20;
    *(uint8_t*)0x7fff001fed71 = 0xc5;
    *(uint64_t*)0x7fff001fed70 = v10764;

    // 0x141a1ad5e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t774;
    *(uint8_t*)0x7fff001fedfe = t775;
    *(uint8_t*)0x7fff001fedfd = t776;
    *(uint8_t*)0x7fff001fedfc = t777;
    *(uint8_t*)0x7fff001fedfb = t778;
    *(uint8_t*)0x7fff001fedfa = t779;
    *(uint8_t*)0x7fff001fedf9 = t780;
    *(uint64_t*)0x7fff001fedf8 = v10777;

    // 0x141a1ad67: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x4c;
    *(uint8_t*)0x7fff001fedbe = 0xf7;
    *(uint8_t*)0x7fff001fedbd = 0x88;
    *(uint8_t*)0x7fff001fedbc = 0x7b;
    *(uint8_t*)0x7fff001fedbb = 0xa9;
    *(uint8_t*)0x7fff001fedba = 0x37;
    *(uint8_t*)0x7fff001fedb9 = 0x53;
    *(uint64_t*)0x7fff001fedb8 = v10790;

    // 0x141a1ad8e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xfe;
    *(uint8_t*)0x7fff001fed7b = 0xbf;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xc2;
    *(uint64_t*)0x7fff001fed78 = v10818;

    // 0x141a1adc4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x755f577a1c938c84;

    // 0x141a1add7: cmp r15, rax
    *(bytes<0>*)<sym> = 0xaa301680d2987874;

    // 0x141a1ade8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xaa301680d2987873;

    // 0x141a1ae05: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t781;
    *(uint8_t*)0x7fff001fecfe = t782;
    *(uint8_t*)0x7fff001fecfd = t783;
    *(uint8_t*)0x7fff001fecfc = t784;
    *(uint8_t*)0x7fff001fecfb = t785;
    *(uint8_t*)0x7fff001fecfa = t786;
    *(uint8_t*)0x7fff001fecf9 = t787;
    *(uint64_t*)0x7fff001fecf8 = v10950;

    // 0x141a1ae1c: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v10965;

    // 0x141a1ae28: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t788;
    *(uint8_t*)0x7fff001fed86 = t789;
    *(uint8_t*)0x7fff001fed85 = t790;
    *(uint8_t*)0x7fff001fed84 = t791;
    *(uint8_t*)0x7fff001fed83 = t792;
    *(uint8_t*)0x7fff001fed82 = t793;
    *(uint8_t*)0x7fff001fed81 = t794;
    *(uint64_t*)0x7fff001fed80 = v10978;

    // 0x141a1ae37: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t795;
    *(uint8_t*)0x7fff001fed8e = t796;
    *(uint8_t*)0x7fff001fed8d = t797;
    *(uint8_t*)0x7fff001fed8c = t798;
    *(uint8_t*)0x7fff001fed8b = t799;
    *(uint8_t*)0x7fff001fed8a = t800;
    *(uint8_t*)0x7fff001fed89 = t801;
    *(uint64_t*)0x7fff001fed88 = v10991;

    // 0x141a1ae46: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xce;
    *(uint8_t*)0x7fff001fee06 = 0xcb;
    *(uint8_t*)0x7fff001fee05 = 0x27;
    *(uint8_t*)0x7fff001fee04 = 0xfd;
    *(uint8_t*)0x7fff001fee03 = 0xb7;
    *(uint8_t*)0x7fff001fee02 = 0x6c;
    *(uint8_t*)0x7fff001fee01 = 0x55;
    *(uint64_t*)0x7fff001fee00 = v11004;

    // 0x141a1ae52: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t802;
    *(uint8_t*)0x7fff001fedc6 = t803;
    *(uint8_t*)0x7fff001fedc5 = t804;
    *(uint8_t*)0x7fff001fedc4 = t805;
    *(uint8_t*)0x7fff001fedc3 = t806;
    *(uint8_t*)0x7fff001fedc2 = t807;
    *(uint8_t*)0x7fff001fedc1 = t808;
    *(uint64_t*)0x7fff001fedc0 = v11017;

    // 0x141a1ae68: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v11034;

    // 0x141a1aeac: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v11095;

    // 0x141a1aec7: mov qword ptr [rsi + r9], r10
    *(uint64_t*)0x7fff001fed98 = v11095;

    // 0x141a1af1c: mov qword ptr [rax + rsi], r9
    *(uint8_t*)0x7fff001fed9f = 0xa7;
    *(uint8_t*)0x7fff001fed9e = 0xec;
    *(uint8_t*)0x7fff001fed9d = 0xbf;
    *(uint8_t*)0x7fff001fed9c = 0x80;
    *(uint8_t*)0x7fff001fed9b = 0xe3;
    *(uint8_t*)0x7fff001fed9a = 0x57;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11215;

    // 0x141a1af2e: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v11238;

    // 0x141a1af35: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t809;
    *(uint8_t*)0x7fff001fedd6 = t810;
    *(uint8_t*)0x7fff001fedd5 = t811;
    *(uint8_t*)0x7fff001fedd4 = t812;
    *(uint8_t*)0x7fff001fedd3 = t813;
    *(uint8_t*)0x7fff001fedd2 = t814;
    *(uint8_t*)0x7fff001fedd1 = t815;
    *(uint64_t*)0x7fff001fedd0 = v11253;

    // 0x141a1af52: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xeaf0c1f5955b877e;

    // 0x141a1af58: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11298;

    // 0x141a1af90: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v10907;

    // 0x141a1afd2: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v10851;

    // 0x141a1b03e: mov qword ptr [rdx + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1a;
    *(uint8_t*)0x7fff001ff009 = 0x36;
    *(uint64_t*)0x7fff001ff008 = v11571;

    // 0x141a1b0c0: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v10888;

    // 0x141a1b0e9: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t816;
    *(uint8_t*)0x7fff001fed0e = t817;
    *(uint8_t*)0x7fff001fed0d = t818;
    *(uint8_t*)0x7fff001fed0c = t819;
    *(uint8_t*)0x7fff001fed0b = t820;
    *(uint8_t*)0x7fff001fed0a = t821;
    *(uint8_t*)0x7fff001fed09 = t822;
    *(uint64_t*)0x7fff001fed08 = v11739;

    // 0x141a1b0fa: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v10805;

    // 0x141a1b176: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v10472;

    // 0x141a1b1e2: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t823;
    *(uint8_t*)0x7fff001fed2e = t824;
    *(uint8_t*)0x7fff001fed2d = t825;
    *(uint8_t*)0x7fff001fed2c = t826;
    *(uint8_t*)0x7fff001fed2b = t827;
    *(uint8_t*)0x7fff001fed2a = t828;
    *(uint8_t*)0x7fff001fed29 = t829;
    *(uint64_t*)0x7fff001fed28 = v11829;

    // 0x141a1b243: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v12105;

    // 0x141a1b255: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t830;
    *(uint8_t*)0x7fff001fedb6 = t831;
    *(uint8_t*)0x7fff001fedb5 = t832;
    *(uint8_t*)0x7fff001fedb4 = t833;
    *(uint8_t*)0x7fff001fedb3 = t834;
    *(uint8_t*)0x7fff001fedb2 = t835;
    *(uint8_t*)0x7fff001fedb1 = t836;
    *(uint64_t*)0x7fff001fedb0 = v12122;

    // 0x141a1b25c: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t837;
    *(uint8_t*)0x7fff001fed26 = t838;
    *(uint8_t*)0x7fff001fed25 = t839;
    *(uint8_t*)0x7fff001fed24 = t840;
    *(uint8_t*)0x7fff001fed23 = t841;
    *(uint8_t*)0x7fff001fed22 = t842;
    *(uint8_t*)0x7fff001fed21 = t843;
    *(uint64_t*)0x7fff001fed20 = v12137;

    // 0x141a1b271: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x49;
    *(uint8_t*)0x7fff001fed1e = 0x18;
    *(uint8_t*)0x7fff001fed1d = 0x4;
    *(uint8_t*)0x7fff001fed1c = 0xa7;
    *(uint8_t*)0x7fff001fed1b = 0xa4;
    *(uint8_t*)0x7fff001fed1a = 0x86;
    *(uint8_t*)0x7fff001fed19 = 0xea;
    *(uint64_t*)0x7fff001fed18 = v12160;

    // 0x141a1b27c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xa7;
    *(uint8_t*)0x7fff001fed36 = 0xec;
    *(uint8_t*)0x7fff001fed35 = 0xbf;
    *(uint8_t*)0x7fff001fed34 = 0x80;
    *(uint8_t*)0x7fff001fed33 = 0xe3;
    *(uint8_t*)0x7fff001fed32 = 0x57;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12179;

    // 0x141a1b28b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12196;

    // 0x141a1b297: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xa7;
    *(uint8_t*)0x7fff001fed46 = 0xec;
    *(uint8_t*)0x7fff001fed45 = 0x3f;
    *(uint8_t*)0x7fff001fed44 = 0x81;
    *(uint8_t*)0x7fff001fed43 = 0xe3;
    *(uint8_t*)0x7fff001fed42 = 0x37;
    *(uint8_t*)0x7fff001fed41 = 0x10;
    *(uint64_t*)0x7fff001fed40 = v12213;

    // 0x141a1b2a1: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t844;
    *(uint8_t*)0x7fff001fed16 = t845;
    *(uint8_t*)0x7fff001fed15 = t846;
    *(uint8_t*)0x7fff001fed14 = t847;
    *(uint8_t*)0x7fff001fed13 = t848;
    *(uint8_t*)0x7fff001fed12 = t849;
    *(uint8_t*)0x7fff001fed11 = t850;
    *(uint64_t*)0x7fff001fed10 = v12232;

    // 0x141a1b2f4: cmp r11, rcx
    *(bytes<0>*)<sym> = t851;

    // 0x141a1b2ff: and eax, esi
    *(bytes<0>*)<sym> = t852;

    // 0x141a1b301: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t853;
    *(uint8_t*)0x7fff001fedf6 = t854;
    *(uint8_t*)0x7fff001fedf5 = t855;
    *(uint8_t*)0x7fff001fedf4 = t856;
    *(uint8_t*)0x7fff001fedf3 = t857;
    *(uint8_t*)0x7fff001fedf2 = t858;
    *(uint8_t*)0x7fff001fedf1 = t859;
    *(uint64_t*)0x7fff001fedf0 = v12347;

    // 0x141a1b3fe: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v12636;

    // 0x141a1b423: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12679;

    // 0x141a1b459: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t860;
    *(uint8_t*)0x7fff001fed4e = t861;
    *(uint8_t*)0x7fff001fed4d = t862;
    *(uint8_t*)0x7fff001fed4c = t863;
    *(uint8_t*)0x7fff001fed4b = t864;
    *(uint8_t*)0x7fff001fed4a = t865;
    *(uint8_t*)0x7fff001fed49 = t866;
    *(uint64_t*)0x7fff001fed48 = v12750;

    // 0x141a1b543: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13018;

    // 0x141a1b58d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x53a8e9a4397ac039;

    // 0x141a1b5a1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13125;

    // 0x141a1b710: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xa7;
    *(uint8_t*)0x7fff001fedee = 0xec;
    *(uint8_t*)0x7fff001feded = 0xbf;
    *(uint8_t*)0x7fff001fedec = 0x80;
    *(uint8_t*)0x7fff001fedeb = 0xe3;
    *(uint8_t*)0x7fff001fedea = 0x57;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13546;

    // 0x141a1b75e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xb7;
    *(uint8_t*)0x7fff001fed56 = 0x5e;
    *(uint8_t*)0x7fff001fed55 = 0xfc;
    *(uint8_t*)0x7fff001fed54 = 0x63;
    *(uint8_t*)0x7fff001fed53 = 0x76;
    *(uint8_t*)0x7fff001fed52 = 0x93;
    *(uint8_t*)0x7fff001fed51 = 0x1a;
    *(uint64_t*)0x7fff001fed50 = v13632;

    // 0x141a1b795: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13570;

    // 0x141a1b7a6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t867;
    *(uint8_t*)0x7fff001fed5e = t868;
    *(uint8_t*)0x7fff001fed5d = t869;
    *(uint8_t*)0x7fff001fed5c = t870;
    *(uint8_t*)0x7fff001fed5b = t871;
    *(uint8_t*)0x7fff001fed5a = t872;
    *(uint8_t*)0x7fff001fed59 = t873;
    *(uint64_t*)0x7fff001fed58 = v13734;

    // 0x141a1b7d1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t874;
    *(uint8_t*)0x7fff001fede6 = t875;
    *(uint8_t*)0x7fff001fede5 = t876;
    *(uint8_t*)0x7fff001fede4 = t877;
    *(uint8_t*)0x7fff001fede3 = t878;
    *(uint8_t*)0x7fff001fede2 = t879;
    *(uint8_t*)0x7fff001fede1 = t880;
    *(uint64_t*)0x7fff001fede0 = v13778;

    // 0x141a1b7e3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t881;
    *(uint8_t*)0x7fff001fee2e = t882;
    *(uint8_t*)0x7fff001fee2d = t883;
    *(uint8_t*)0x7fff001fee2c = t884;
    *(uint8_t*)0x7fff001fee2b = t885;
    *(uint8_t*)0x7fff001fee2a = t886;
    *(uint8_t*)0x7fff001fee29 = t887;
    *(uint64_t*)0x7fff001fee28 = v13795;

    // 0x141a1b846: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x5e;
    *(uint8_t*)0x7fff001fedde = 0xd4;
    *(uint8_t*)0x7fff001feddd = 0xba;
    *(uint8_t*)0x7fff001feddc = 0xd9;
    *(uint8_t*)0x7fff001feddb = 0x3e;
    *(uint8_t*)0x7fff001fedda = 0xd0;
    *(uint8_t*)0x7fff001fedd9 = 0x16;
    *(uint64_t*)0x7fff001fedd8 = v13898;

    // 0x141a1b85e: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13949;

    // 0x141a1b873: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t888;
    *(uint8_t*)0x7fff001fee46 = t889;
    *(uint8_t*)0x7fff001fee45 = t890;
    *(uint8_t*)0x7fff001fee44 = t891;
    *(uint8_t*)0x7fff001fee43 = t892;
    *(uint8_t*)0x7fff001fee42 = t893;
    *(uint8_t*)0x7fff001fee41 = t894;
    *(uint64_t*)0x7fff001fee40 = v13742;

    // 0x141a1b877: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t895;
    *(uint8_t*)0x7fff001fee4e = t896;
    *(uint8_t*)0x7fff001fee4d = t897;
    *(uint8_t*)0x7fff001fee4c = t898;
    *(uint8_t*)0x7fff001fee4b = t899;
    *(uint8_t*)0x7fff001fee4a = t900;
    *(uint8_t*)0x7fff001fee49 = t901;
    *(uint64_t*)0x7fff001fee48 = v13971;

    // 0x141a1b89d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x15;
    *(uint8_t*)0x7fff001fedf1 = 0x1;
    *(uint64_t*)0x7fff001fedf0 = v14019;

    // 0x141a1b8c0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14055;

    // 0x141a1b8db: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x97;
    *(uint8_t*)0x7fff001fedce = 0xb3;
    *(uint8_t*)0x7fff001fedcd = 0xb0;
    *(uint8_t*)0x7fff001fedcc = 0x4f;
    *(uint8_t*)0x7fff001fedcb = 0x6c;
    *(uint8_t*)0x7fff001fedca = 0xe2;
    *(uint8_t*)0x7fff001fedc9 = 0xf9;
    *(uint64_t*)0x7fff001fedc8 = v14086;

    // 0x141a1b8ec: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x63;
    *(uint8_t*)0x7fff001fee0e = 0xe7;
    *(uint8_t*)0x7fff001fee0d = 0xf3;
    *(uint8_t*)0x7fff001fee0c = 0xd1;
    *(uint8_t*)0x7fff001fee0b = 0xab;
    *(uint8_t*)0x7fff001fee0a = 0x6c;
    *(uint8_t*)0x7fff001fee09 = 0x76;
    *(uint64_t*)0x7fff001fee08 = v14106;

    // 0x141a1b94c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t902;
    *(uint8_t*)0x7fff001fedae = t903;
    *(uint8_t*)0x7fff001fedad = t904;
    *(uint8_t*)0x7fff001fedac = t905;
    *(uint8_t*)0x7fff001fedab = t906;
    *(uint8_t*)0x7fff001fedaa = t907;
    *(uint8_t*)0x7fff001feda9 = t908;
    *(uint64_t*)0x7fff001feda8 = v14213;

    // 0x141a1b98b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14284;

    // 0x141a1b9a0: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14313;

    // 0x141a1b9bc: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14342;

    // 0x141a1b9d8: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14377;

    // 0x141a1b9df: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t909;
    *(uint8_t*)0x7fff001fee2e = t910;
    *(uint8_t*)0x7fff001fee2d = t911;
    *(uint8_t*)0x7fff001fee2c = t912;
    *(uint8_t*)0x7fff001fee2b = t913;
    *(uint8_t*)0x7fff001fee2a = t914;
    *(uint8_t*)0x7fff001fee29 = t915;
    *(uint64_t*)0x7fff001fee28 = v14392;

    // 0x141a1b9f4: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14421;

    // 0x141a1ba1a: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t916;
    *(uint8_t*)0x7fff001fee76 = t917;
    *(uint8_t*)0x7fff001fee75 = t918;
    *(uint8_t*)0x7fff001fee74 = t919;
    *(uint8_t*)0x7fff001fee73 = t920;
    *(uint8_t*)0x7fff001fee72 = t921;
    *(uint8_t*)0x7fff001fee71 = t922;
    *(uint64_t*)0x7fff001fee70 = v14471;

    // 0x141a1ba5a: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v14542;

    // 0x141a1ba7a: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t923;
    *(uint8_t*)0x7fff001feece = t924;
    *(uint8_t*)0x7fff001feecd = t925;
    *(uint8_t*)0x7fff001feecc = t926;
    *(uint8_t*)0x7fff001feecb = t927;
    *(uint8_t*)0x7fff001feeca = t928;
    *(uint8_t*)0x7fff001feec9 = t929;
    *(uint64_t*)0x7fff001feec8 = v14579;

    // 0x141a1bab2: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1;
    *(uint8_t*)0x7fff001fef33 = 0x40;
    *(uint8_t*)0x7fff001fef32 = 0x15;
    *(uint8_t*)0x7fff001fef31 = 0x1;
    *(uint64_t*)0x7fff001fef30 = v14660;

    // 0x141a1bafd: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t930;
    *(uint8_t*)0x7fff001fef66 = t931;
    *(uint8_t*)0x7fff001fef65 = t932;
    *(uint8_t*)0x7fff001fef64 = t933;
    *(uint8_t*)0x7fff001fef63 = t934;
    *(uint8_t*)0x7fff001fef62 = t935;
    *(uint8_t*)0x7fff001fef61 = t936;
    *(uint64_t*)0x7fff001fef60 = v14730;

    // 0x141a1bb47: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t937;
    *(uint8_t*)0x7fff001fef96 = t938;
    *(uint8_t*)0x7fff001fef95 = t939;
    *(uint8_t*)0x7fff001fef94 = t940;
    *(uint8_t*)0x7fff001fef93 = t941;
    *(uint8_t*)0x7fff001fef92 = t942;
    *(uint8_t*)0x7fff001fef91 = t943;
    *(uint64_t*)0x7fff001fef90 = v14796;

    // 0x141a1bb84: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x5e;
    *(uint8_t*)0x7fff001fef9e = 0xd4;
    *(uint8_t*)0x7fff001fef9d = 0xba;
    *(uint8_t*)0x7fff001fef9c = 0xd9;
    *(uint8_t*)0x7fff001fef9b = 0x3e;
    *(uint8_t*)0x7fff001fef9a = 0xd0;
    *(uint8_t*)0x7fff001fef99 = 0x16;
    *(uint64_t*)0x7fff001fef98 = v14858;

    // 0x141a1bba9: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t944;
    *(uint8_t*)0x7fff001fefb6 = t945;
    *(uint8_t*)0x7fff001fefb5 = t946;
    *(uint8_t*)0x7fff001fefb4 = t947;
    *(uint8_t*)0x7fff001fefb3 = t948;
    *(uint8_t*)0x7fff001fefb2 = t949;
    *(uint8_t*)0x7fff001fefb1 = t950;
    *(uint64_t*)0x7fff001fefb0 = v14931;

    // 0x141a1bc27: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t951;
    *(uint8_t*)0x7fff001fefde = t952;
    *(uint8_t*)0x7fff001fefdd = t953;
    *(uint8_t*)0x7fff001fefdc = t954;
    *(uint8_t*)0x7fff001fefdb = t955;
    *(uint8_t*)0x7fff001fefda = t956;
    *(uint8_t*)0x7fff001fefd9 = t957;
    *(uint64_t*)0x7fff001fefd8 = v15064;

    // 0x141a1bc93: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v15177;

    // 0x141a1bcb0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v15210;

    // 0x1403aa56d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x1403aa572;

    // 0x1403aa57a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x1403aa57e;

    // 0x1401a367d: push r15
    *(uint8_t*)0x7fff001feff7 = t958;
    *(uint8_t*)0x7fff001feff6 = t959;
    *(uint8_t*)0x7fff001feff5 = t960;
    *(uint8_t*)0x7fff001feff4 = t961;
    *(uint8_t*)0x7fff001feff3 = t962;
    *(uint8_t*)0x7fff001feff2 = t963;
    *(uint8_t*)0x7fff001feff1 = t964;
    *(uint64_t*)0x7fff001feff0 = v15377;

    // 0x1401a367f: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x7f;
    *(uint8_t*)0x7fff001fefec = 0xff;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x1f;
    *(uint8_t*)0x7fff001fefe9 = 0xf0;
    *(uint64_t*)0x7fff001fefe8 = v15353;

    // 0x1401a3681: push r13
    *(uint8_t*)0x7fff001fefe7 = t965;
    *(uint8_t*)0x7fff001fefe6 = t966;
    *(uint8_t*)0x7fff001fefe5 = t967;
    *(uint8_t*)0x7fff001fefe4 = t968;
    *(uint8_t*)0x7fff001fefe3 = t969;
    *(uint8_t*)0x7fff001fefe2 = t970;
    *(uint8_t*)0x7fff001fefe1 = t971;
    *(uint64_t*)0x7fff001fefe0 = v15375;

    // 0x1401a3683: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v15351;

    // 0x1401a3685: push rsi
    *(uint8_t*)0x7fff001fefd7 = t972;
    *(uint8_t*)0x7fff001fefd6 = t973;
    *(uint8_t*)0x7fff001fefd5 = t974;
    *(uint8_t*)0x7fff001fefd4 = t975;
    *(uint8_t*)0x7fff001fefd3 = t976;
    *(uint8_t*)0x7fff001fefd2 = t977;
    *(uint8_t*)0x7fff001fefd1 = t978;
    *(uint64_t*)0x7fff001fefd0 = v15361;

    // 0x1401a3686: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x5e;
    *(uint8_t*)0x7fff001fefce = 0xd4;
    *(uint8_t*)0x7fff001fefcd = 0xba;
    *(uint8_t*)0x7fff001fefcc = 0xd9;
    *(uint8_t*)0x7fff001fefcb = 0x3e;
    *(uint8_t*)0x7fff001fefca = 0xd0;
    *(uint8_t*)0x7fff001fefc9 = 0x16;
    *(uint64_t*)0x7fff001fefc8 = v15393;

    // 0x1401a3687: push rbp
    *(uint8_t*)0x7fff001fefc7 = t979;
    *(uint8_t*)0x7fff001fefc6 = t980;
    *(uint8_t*)0x7fff001fefc5 = t981;
    *(uint8_t*)0x7fff001fefc4 = t982;
    *(uint8_t*)0x7fff001fefc3 = t983;
    *(uint8_t*)0x7fff001fefc2 = t984;
    *(uint8_t*)0x7fff001fefc1 = t985;
    *(uint64_t*)0x7fff001fefc0 = v15383;

    // 0x1401a3688: push rbx
    *(uint8_t*)0x7fff001fefbf = t986;
    *(uint8_t*)0x7fff001fefbe = t987;
    *(uint8_t*)0x7fff001fefbd = t988;
    *(uint8_t*)0x7fff001fefbc = t989;
    *(uint8_t*)0x7fff001fefbb = t990;
    *(uint8_t*)0x7fff001fefba = t991;
    *(uint8_t*)0x7fff001fefb9 = t992;
    *(uint64_t*)0x7fff001fefb8 = v15391;

    // 0x1401a36e4: call 0x14027c200
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x40;
    *(uint8_t*)0x7fff001fef2a = 0x1a;
    *(uint8_t*)0x7fff001fef29 = 0x36;
    *(uint64_t*)0x7fff001fef28 = 0x1401a36e9;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t993;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t994;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fef27 = 0x5e;
    *(uint8_t*)0x7fff001fef26 = 0xd4;
    *(uint8_t*)0x7fff001fef25 = 0xba;
    *(uint8_t*)0x7fff001fef24 = 0xd9;
    *(uint8_t*)0x7fff001fef23 = 0x3e;
    *(uint8_t*)0x7fff001fef22 = 0xd0;
    *(uint8_t*)0x7fff001fef21 = 0x16;
    *(uint64_t*)0x7fff001fef20 = v15393;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x27;
    *(uint8_t*)0x7fff001fef19 = 0xc3;
    *(uint64_t*)0x7fff001fef18 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef17 = 0x1;
    *(uint8_t*)0x7fff001fef16 = 0x1;
    *(uint8_t*)0x7fff001fef15 = 0x1;
    *(uint8_t*)0x7fff001fef14 = 0x1;
    *(uint8_t*)0x7fff001fef13 = 0x1;
    *(uint8_t*)0x7fff001fef12 = 0x1;
    *(uint8_t*)0x7fff001fef11 = 0x1;
    *(uint64_t*)0x7fff001fef10 = v15625;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef0f = t995;
    *(uint8_t*)0x7fff001fef0e = t996;
    *(uint8_t*)0x7fff001fef0d = t997;
    *(uint8_t*)0x7fff001fef0c = t998;
    *(uint8_t*)0x7fff001fef0b = t999;
    *(uint8_t*)0x7fff001fef0a = t1000;
    *(uint8_t*)0x7fff001fef09 = t1001;
    *(uint64_t*)0x7fff001fef08 = v15586;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v15627;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001feeff = t1002;
    *(uint8_t*)0x7fff001feefe = t1003;
    *(uint8_t*)0x7fff001feefd = t1004;
    *(uint8_t*)0x7fff001feefc = t1005;
    *(uint8_t*)0x7fff001feefb = t1006;
    *(uint8_t*)0x7fff001feefa = t1007;
    *(uint8_t*)0x7fff001feef9 = t1008;
    *(uint64_t*)0x7fff001feef8 = v15600;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001feef7 = t1009;
    *(uint8_t*)0x7fff001feef6 = t1010;
    *(uint8_t*)0x7fff001feef5 = t1011;
    *(uint8_t*)0x7fff001feef4 = t1012;
    *(uint8_t*)0x7fff001feef3 = t1013;
    *(uint8_t*)0x7fff001feef2 = t1014;
    *(uint8_t*)0x7fff001feef1 = t1015;
    *(uint64_t*)0x7fff001feef0 = v15621;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x27;
    *(uint8_t*)0x7fff001feeb9 = 0xc3;
    *(uint64_t*)0x7fff001feeb8 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001feeb7 = t1016;
    *(uint8_t*)0x7fff001feeb6 = t1017;
    *(uint8_t*)0x7fff001feeb5 = t1018;
    *(uint8_t*)0x7fff001feeb4 = t1019;
    *(uint8_t*)0x7fff001feeb3 = t1020;
    *(uint8_t*)0x7fff001feeb2 = t1021;
    *(uint8_t*)0x7fff001feeb1 = t1022;
    *(uint64_t*)0x7fff001feeb0 = v15571;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x3;
    *(uint8_t*)0x7fff001feea1 = 0x6;
    *(uint8_t*)0x7fff001feea0 = 0xa9;
    *(uint32_t*)0x7fff001feea0 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001feea7 = 0x2;
    *(uint8_t*)0x7fff001feea6 = 0x10;
    *(uint8_t*)0x7fff001feea5 = 0x8;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint32_t*)0x7fff001feea4 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001feeab = 0x7f;
    *(uint8_t*)0x7fff001feeaa = 0xba;
    *(uint8_t*)0x7fff001feea9 = 0xe3;
    *(uint32_t*)0x7fff001feea8 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001feeaf = 0xbf;
    *(uint8_t*)0x7fff001feeae = 0xeb;
    *(uint8_t*)0x7fff001feead = 0xfb;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint32_t*)0x7fff001feeac = 0xbfebfbff;
```
