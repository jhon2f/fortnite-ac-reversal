# Devirtualized pseudocode — chain driver_14049024e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049024e` |
| seed | `0xa59ad3f391a839fa` |
| insns_emulated | `4000` |
| expected_insns | `2236` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfd4223f9dedf6bb1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2115 |
| raw mem_writes | 5333 |
| stmts after lifting | 4242 |
| constant-only writes before fold | 2385 |
| constant-only writes after fold  | 2385 |
| byte-stores coalesced | 212 |
| stmts killed by DCE | 1753 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.76 |

## Final register state (meta.final_regs)

```
   rax = 0xfd4223f9dedf5edd
   rcx = 0x0
   rdx = 0x5399fed7cfcbab00
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0xfd4223f9dedf6bb3
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3807)
    t2 = zext<?>(v7832)
    t3 = zext<?>(v7839)
    t4 = zext<?>(v7849)
    t5 = zext<?>(v7867)
    t6 = zext<?>(v7879)
    t7 = concat(0x0, (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v7911)
    t9 = zext<?>(v7930)
   t10 = concat(0x0, (((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0))
   t11 = concat(0x0, ((v7967 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v7971)
   t13 = zext<?>(v7974)
   t14 = zext<?>(v7982)
   t15 = zext<?>(v7998)
   t16 = zext<?>(v8007)
   t17 = concat(0x0, (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))
   t19 = concat(0x0, ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0))))
   t20 = zext<?>(v8039)
   t21 = concat(extract<63:8>(v7912), ((v8053 == 1) ? 0x1 : 0x0))
   t22 = concat(extract<63:8>(v7912), (((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))))
   t23 = concat(0x0, extract<7:0>(v7839))
   t24 = zext<?>(v8072)
   t25 = zext<?>(v8080)
   t26 = zext<?>(v8091)
   t27 = zext<?>(v8099)
   t28 = zext<?>(v8107)
   t29 = zext<?>(v8117)
   t30 = concat(extract<63:8>(v7912), ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0)))
   t31 = concat(0x0, (extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))))
   t32 = zext<?>(v8141)
   t33 = zext<?>(v8144)
   t34 = zext<?>(v8147)
   t35 = zext<?>(v8155)
   t36 = (v8165 ^ v8163)
   t37 = (v8167 * v8163)
   t38 = (v8178 >> 0x3c)
   t39 = (v8187 >> 0x6)
   t40 = zext<?>(v8200)
   t41 = (v8193 >> (zext<64>(extract<7:0>(v8180)) & 0x3f))
   t42 = (v8203 ^ v8174)
   t43 = (v8219 ^ v8217)
   t44 = (v8221 * v8217)
   t45 = (v8232 >> 0x3c)
   t46 = (v8241 >> 0x6)
   t47 = zext<?>(v8252)
   t48 = (v8245 >> (zext<64>(extract<7:0>(v8234)) & 0x3f))
   t49 = (v8210 * v8163)
   t50 = (v8255 ^ v8228)
   t51 = (v8266 * v8217)
   t52 = (v8262 ^ v8273)
   t53 = (v8286 ^ v8284)
   t54 = (v8288 * v8284)
   t55 = (v8299 >> 0x3c)
   t56 = (v8308 >> 0x6)
   t57 = zext<?>(v8319)
   t58 = (v8312 >> (zext<64>(extract<7:0>(v8301)) & 0x3f))
   t59 = (v8329 ^ v8277)
   t60 = (v8322 ^ v8295)
   t61 = (v8338 * v8284)
   t62 = (v8345 ^ v8273)
   t63 = (v8356 ^ v8349)
   t64 = (v8156 ^ v8365)
   t65 = (v8367 * v8365)
   t66 = (v8378 >> 0x3c)
   t67 = (v8387 >> 0x6)
   t68 = zext<?>(v8398)
   t69 = (v8391 >> (zext<64>(extract<7:0>(v8380)) & 0x3f))
   t70 = (v8358 | v8331)
   t71 = (v8401 ^ v8374)
   t72 = (v8415 * v8365)
   t73 = (v8422 ^ v8273)
   t74 = (v8433 ^ v8426)
   t75 = concat(extract<63:8>(v8442), ((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2))
   t76 = concat(extract<63:8>(v8442), (((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1))
   t77 = zext<?>(v8460)
   t78 = concat(extract<63:8>(v8461), extract<7:0>(v8460))
   t79 = concat(0x0, (((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1))
   t80 = concat(0x0, ((((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1) & extract<7:0>(v8460)))
   t81 = concat(0x0, (((((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1) & extract<7:0>(v8460)) ^ (((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1)))
   t82 = (v8435 | v8408)
   t83 = concat(0x0, ~((((((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1) & extract<7:0>(v8460)) ^ (((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1))))
   t84 = concat(0x0, ((v8510 == 0) ? 0x1 : 0x0))
   t85 = concat(0x0, (((v8510 == 0) ? 0x1 : 0x0) & ~((((((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1) & extract<7:0>(v8460)) ^ (((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1)))))
   t86 = concat(0x0, ((((v8510 == 0) ? 0x1 : 0x0) & ~((((((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1) & extract<7:0>(v8460)) ^ (((extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1)))) & extract<7:0>(v8460)))
   t87 = zext<?>(v8599)
   t88 = zext<?>(v8602)
   t89 = (v8617 * v8607)
   t90 = (v8619 - v8623)
   t91 = (v9008 + v3817)
   t92 = (v9020 + v9002)
   t93 = (v9468 - v9415)
   t94 = (v9548 ^ v9546)
   t95 = (v9552 * v9546)
   t96 = (v9563 >> 0x3c)
   t97 = (v9589 >> 0x20)
   t98 = zext<?>(v9600)
   t99 = (v9593 >> (zext<64>(extract<7:0>(v9565)) & 0x3f))
  t100 = (v9623 ^ v9610)
  t101 = (v9625 * v9610)
  t102 = (v9636 >> 0x3c)
  t103 = (v9645 >> 0x20)
  t104 = zext<?>(v9656)
  t105 = (v9649 >> (zext<64>(extract<7:0>(v9638)) & 0x3f))
  t106 = (v9603 ^ v9559)
  t107 = (v9666 * v9546)
  t108 = (v9659 ^ v9632)
  t109 = (v9677 * v9610)
  t110 = (v9684 ^ v9673)
  t111 = (v9695 ^ v9688)
  t112 = concat(0x0, ((v9709 == 0) ? 0x1 : 0x0))
  t113 = (v9748 ^ v9735)
  t114 = (v9750 * v9735)
  t115 = (v9761 >> 0x3c)
  t116 = (v9770 >> 0x20)
  t117 = zext<?>(v9785)
  t118 = (v9778 >> (zext<64>(extract<7:0>(v9763)) & 0x3f))
  t119 = (v9788 ^ v9757)
  t120 = (v9795 * v9735)
  t121 = (v9802 ^ v9673)
  t122 = (v9824 ^ v9817)
  t123 = concat(0x0, ((v9838 == 0) ? 0x1 : 0x0))
  t124 = (v9866 ^ v9864)
  t125 = (v9868 * v9864)
  t126 = (v9879 >> 0x3c)
  t127 = (v9888 >> 0x20)
  t128 = zext<?>(v9899)
  t129 = (v9892 >> (zext<64>(extract<7:0>(v9881)) & 0x3f))
  t130 = (v9902 ^ v9875)
  t131 = (v9909 * v9864)
  t132 = (v9916 ^ v9673)
  t133 = concat(0x0, ((v9949 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, ((v9949 == 0) ? 0x1 : 0x0))
  t135 = (v9981 ^ v9977)
  t136 = (v9983 * v9977)
  t137 = (v9994 >> 0x3c)
  t138 = (v10020 >> 0x14)
  t139 = zext<?>(v10031)
  t140 = (v10024 >> (zext<64>(extract<7:0>(v9996)) & 0x3f))
  t141 = (v10034 ^ v9990)
  t142 = (v10041 * v9977)
  t143 = (v10054 ^ v10052)
  t144 = (v10056 * v10052)
  t145 = (v10067 >> 0x3c)
  t146 = (v10076 >> 0x14)
  t147 = zext<?>(v10087)
  t148 = (v10080 >> (zext<64>(extract<7:0>(v10069)) & 0x3f))
  t149 = (v10090 ^ v10063)
  t150 = (v10097 * v10052)
  t151 = (v10048 ^ v10104)
  t152 = (v10115 ^ v10108)
  t153 = (v10126 ^ v10124)
  t154 = (v10139 * v10124)
  t155 = (v10150 >> 0x3c)
  t156 = (v10159 >> 0x14)
  t157 = zext<?>(v10174)
  t158 = (v10167 >> (zext<64>(extract<7:0>(v10152)) & 0x3f))
  t159 = (v10177 ^ v10146)
  t160 = (v10184 * v10124)
  t161 = (v10191 ^ v10104)
  t162 = (v10213 ^ v10195)
  t163 = (v10215 | v10117)
  t164 = concat(0xc8aad5d2b1da95, ((v10247 == 1) ? 0x1 : 0x0))
  t165 = (v10253 ^ v10251)
  t166 = (v10255 * v10251)
  t167 = (v10266 >> 0x3c)
  t168 = (v10275 >> 0x14)
  t169 = zext<?>(v10286)
  t170 = (v10279 >> (zext<64>(extract<7:0>(v10268)) & 0x3f))
  t171 = (v10289 ^ v10262)
  t172 = (v10296 * v10251)
  t173 = (v10303 ^ v10104)
  t174 = concat(0x0, ((v10329 == 1) ? 0x1 : 0x0))
  t175 = (v10746 | v9964)
  t176 = (v10753 | v9851)
  t177 = (v10814 * v10807)
  t178 = (v10820 + v10816)
  t179 = (v10830 * v2057)
  t180 = (v11378 ^ v11376)
  t181 = (v11380 * v11376)
  t182 = (v11391 >> 0x3c)
  t183 = (v11430 >> 0x3c)
  t184 = zext<?>(v11441)
  t185 = (v11434 >> (zext<64>(extract<7:0>(v11393)) & 0x3f))
  t186 = (v11444 ^ v11387)
  t187 = (v11451 * v11376)
  t188 = (v11464 ^ v11462)
  t189 = (v11466 * v11462)
  t190 = (v11477 >> 0x3c)
  t191 = (v11486 >> 0x3c)
  t192 = zext<?>(v11497)
  t193 = (v11490 >> (zext<64>(extract<7:0>(v11479)) & 0x3f))
  t194 = (v11500 ^ v11473)
  t195 = (v11507 * v11462)
  t196 = (v11458 ^ v11514)
  t197 = (v11525 + v11518)
  t198 = (v11537 ^ v11535)
  t199 = (v11539 * v11535)
  t200 = (v11550 >> 0x3c)
  t201 = (v11559 >> 0x3c)
  t202 = zext<?>(v11570)
  t203 = (v11563 >> (zext<64>(extract<7:0>(v11552)) & 0x3f))
  t204 = (v11573 ^ v11546)
  t205 = (v11580 * v11535)
  t206 = (v11587 ^ v11514)
  t207 = (v11598 ^ v11591)
  t208 = (v11609 ^ v11607)
  t209 = (v11622 * v11607)
  t210 = (v11633 >> 0x3c)
  t211 = (v11642 >> 0x3c)
  t212 = zext<?>(v11653)
  t213 = (v11646 >> (zext<64>(extract<7:0>(v11635)) & 0x3f))
  t214 = (v11656 ^ v11629)
  t215 = (v11663 * v11607)
  t216 = (v11670 ^ v11514)
  t217 = (v11681 ^ v11674)
  t218 = (v11683 | v11600)
  t219 = concat(0x0, ((v11702 == 1) ? 0x1 : 0x0))
  t220 = (v11708 ^ v11706)
  t221 = (v11710 * v11706)
  t222 = (v11721 >> 0x3c)
  t223 = (v11730 >> 0x3c)
  t224 = zext<?>(v11741)
  t225 = (v11734 >> (zext<64>(extract<7:0>(v11723)) & 0x3f))
  t226 = (v11744 ^ v11717)
  t227 = (v11751 * v11706)
  t228 = (v11758 ^ v11514)
  t229 = concat(0x0, ((v11777 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v11783)
  t231 = (v11527 * v11784)
  t232 = (v11817 - v11802)
  t233 = (v11844 | v9704)
  t234 = concat(extract<63:8>(v11846), ((v11851 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (0x1 & ((v11851 == 1) ? 0x1 : 0x0)))
  t236 = zext<?>(v11863)
  t237 = zext<?>(v11868)
  t238 = (v11876 * v10968)
  t239 = (v10968 - v11882)
  t240 = (v11892 + v11882)
  t241 = (v11878 - v11896)
  t242 = (v11909 * v11869)
  t243 = (v11892 + v11917)
  t244 = (v11884 - v11921)
  t245 = -(v11921)
  t246 = (v11948 - v11882)
  t247 = (v11882 ^ v11975)
  t248 = (v11977 * v11975)
  t249 = (v11988 >> 0x3c)
  t250 = (v11997 >> 0x20)
  t251 = zext<?>(v12008)
  t252 = (v12001 >> (zext<64>(extract<7:0>(v11990)) & 0x3f))
  t253 = (v12011 ^ v11984)
  t254 = (v12018 * v11975)
  t255 = (v12025 ^ v9673)
  t256 = (v11827 + v11802)
  t257 = (v12048 + v12029)
  t258 = (v12029 - v12036)
  t259 = (v12083 + v12075)
  t260 = (v12085 * v11869)
  t261 = (v12093 + v12036)
  t262 = (v12107 ^ v12105)
  t263 = (v12109 * v12105)
  t264 = (v12120 >> 0x3c)
  t265 = concat(extract<63:8>(v12056), 0x14)
  t266 = (v12129 >> 0x14)
  t267 = zext<?>(v12140)
  t268 = (v12133 >> (zext<64>(extract<7:0>(v12122)) & 0x3f))
  t269 = (v12143 ^ v12116)
  t270 = (v12150 * v12105)
  t271 = (v12157 ^ v10104)
  t272 = (v12168 - v12097)
  t273 = (v12184 + v12161)
  t274 = (v12161 - v12097)
  t275 = (v12210 + v12202)
  t276 = concat(extract<63:8>(v12141), 0x84)
  t277 = (v12296 - v12288)
  t278 = (v12288 + v12046)
  t279 = (v12329 * v12316)
  t280 = (v12306 - v12331)
  t281 = (v12186 + v12367)
  t282 = (v12367 + v12275)
  t283 = (v12275 - v12097)
  t284 = (v12451 + v12443)
  t285 = (v11917 + v11896)
  t286 = (v11967 + v12494)
  t287 = (v12558 + v12582)
  t288 = (v12624 + v12475)
  t289 = (v12626 + 0x7452a)
  t290 = (v12681 - v12688)
  t291 = (v12698 + v12690)
  t292 = (v12708 | v12710)
  t293 = (v12700 * v12712)
  t294 = (v12688 + v12730)
  t295 = (v12736 - v12743)
  t296 = (v12753 + v12745)
  t297 = (v12767 * v12688)
  t298 = (v12769 - v12773)
  t299 = -(v12773)
  t300 = (v12797 - v12688)
  t301 = (v12799 + v10983)
  t302 = (v12921 | v12710)
  t303 = (v12911 ^ v10970)
  t304 = (v12939 * v12932)
  t305 = (v12932 - v10985)
  t306 = (v12968 * v12919)
  t307 = (v12974 + v12970)
  t308 = (v12999 | v12919)
  t309 = (v13036 | v13043)
  t310 = (v13045 * v13019)
  t311 = (v13052 + v13017)
  t312 = (v13075 * v13077)
  t313 = (v13077 - v13083)
  t314 = (v12925 * v13085)
  t315 = (v13093 + v13083)
  t316 = (v13079 - v13097)
  t317 = (v13099 * v13043)
  t318 = (v13085 - v13093)
  t319 = (v13111 - v13107)
  t320 = (v13127 - v13093)
  t321 = (v13097 + v13107)
  t322 = (v13135 - v13107)
  t323 = (v13167 + v13175)
  t324 = (v13269 * v12919)
  t325 = (v12919 * v13277)
  t326 = (v13265 - v13279)
  t327 = (v13297 * v12712)
  t328 = (v13279 + v13305)
  t329 = (v13315 - v13305)
  t330 = (v13356 ^ v13383)
  t331 = (v13375 ^ v13383)
  t332 = (v13428 + v13420)
  t333 = (v13449 + v12964)
  t334 = (v13459 - v13451)
  t335 = (v13461 * v13480)
  t336 = (v12970 - v12984)
  t337 = (v13494 + v13486)
  t338 = (v13496 * v13480)
  t339 = (v13385 - v13451)
  t340 = (v13519 - v13482)
  t341 = (v13486 - v13504)
  t342 = (v13549 + v13541)
  t343 = (v12964 + v13482)
  t344 = -(v13582)
  t345 = (v13612 + v13604)
  t346 = (v13645 + v13637)
  t347 = (v13669 + v13661)
  t348 = (v13392 - v13451)
  t349 = (v13679 - v13482)
  t350 = (v13765 + v13323)
  t351 = (v13277 - v13323)
  t352 = (v13837 + v13839)
  t353 = (v13902 + v13894)
  t354 = (v13271 + v10942)
  t355 = (v13944 + v12984)
  t356 = (v13952 + v13504)
  t357 = (v14000 + v13992)
  t358 = (v14002 + v12634)
  t359 = (v14162 * v14160)
  t360 = (v14168 >> 0x20)
  t361 = (v14177 >> 0x3c)
  t362 = (v14170 >> (zext<64>(extract<7:0>(v14179)) & 0x3f))
  t363 = (v14186 ^ v14164)
  t364 = (v14193 * v14160)
  t365 = (v14200 ^ v14156)
  t366 = (v14211 * v14204)
  t367 = (v14217 - v14213)
  t368 = (v14238 * v14204)
  t369 = (v14244 - v14240)
  t370 = (v14265 * v14204)
  t371 = (v14271 ^ v14267)
  t372 = (v14291 * v14204)
  t373 = (v14297 ^ v14293)
  t374 = zext<?>(v14317)
  t375 = zext<?>(v14322)
  t376 = (v14337 * v14204)
  t377 = (v14343 ^ v14339)
  t378 = (v14363 * v14204)
  t379 = (v14369 ^ v14365)
  t380 = concat(extract<63:8>(v14371), extract<7:0>(v14050))
  t381 = (v14413 ^ v14156)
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
  t466 = extract<63:56>(v3729)
  t467 = extract<55:48>(v3729)
  t468 = extract<47:40>(v3729)
  t469 = extract<39:32>(v3729)
  t470 = extract<31:24>(v3729)
  t471 = extract<23:16>(v3729)
  t472 = extract<15:8>(v3729)
  t473 = extract<31:0>(v2057)
  t474 = extract<7:0>(v2057)
  t475 = extract<63:56>(v3817)
  t476 = extract<55:48>(v3817)
  t477 = extract<47:40>(v3817)
  t478 = extract<39:32>(v3817)
  t479 = extract<31:24>(v3817)
  t480 = extract<23:16>(v3817)
  t481 = extract<15:8>(v3817)
  t482 = extract<63:56>(v7180)
  t483 = extract<55:48>(v7180)
  t484 = extract<47:40>(v7180)
  t485 = extract<39:32>(v7180)
  t486 = extract<31:24>(v7180)
  t487 = extract<23:16>(v7180)
  t488 = extract<15:8>(v7180)
  t489 = (0xdb012d65 * v3807)
  t490 = (v7832 >> 0x1e)
  t491 = (v7832 >> 0x14)
  t492 = (v7832 >> 0xa)
  t493 = (v7832 & 0x3ff)
  t494 = extract<31:24>(v7879)
  t495 = extract<23:16>(v7879)
  t496 = extract<15:8>(v7879)
  t497 = -(extract<15:0>(v7879))
  t498 = (v7867 + extract<31:0>(v7909))
  t499 = (v7911 & 0x3ff)
  t500 = -(extract<15:0>(v7930))
  t501 = extract<31:0>(v7969)
  t502 = (v7971 & extract<31:0>(v7909))
  t503 = (v7974 | extract<31:0>(v7953))
  t504 = (v7849 + v7982)
  t505 = (0x3ff & v7998)
  t506 = -(extract<15:0>(v8007))
  t507 = (v7982 + v7849)
  t508 = (v8039 & 0x3ff)
  t509 = (v7911 << 0xa)
  t510 = (v8072 + v7879)
  t511 = (v8080 & 0xfffff)
  t512 = (v7998 << 0x14)
  t513 = (v8091 | v8099)
  t514 = (v8107 & 0x3fffffff)
  t515 = (extract<7:0>(v7839) + ((((v8053 == 1) ? 0x1 : 0x0) & ((((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0) | (((v7967 == 1) ? 0x1 : 0x0) & (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0)))) | (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0)))
  t516 = zext<?>(v8140)
  t517 = extract<31:0>(v8132)
  t518 = (v8141 << 0x1e)
  t519 = (v8117 | v8147)
  t520 = extract<31:0>(v8180)
  t521 = extract<31:0>(v8234)
  t522 = extract<31:0>(v8301)
  t523 = extract<31:0>(v8380)
  t524 = (v3807 >> 0x1f)
  t525 = extract<63:56>(v8527)
  t526 = extract<55:48>(v8527)
  t527 = extract<47:40>(v8527)
  t528 = extract<39:32>(v8527)
  t529 = extract<31:24>(v8527)
  t530 = extract<23:16>(v8527)
  t531 = extract<15:8>(v8527)
  t532 = zext<?>(v8598)
  t533 = (v8599 * v3807)
  t534 = extract<63:56>(v9024)
  t535 = extract<55:48>(v9024)
  t536 = extract<47:40>(v9024)
  t537 = extract<39:32>(v9024)
  t538 = extract<31:24>(v9024)
  t539 = extract<23:16>(v9024)
  t540 = extract<15:8>(v9024)
  t541 = extract<63:56>(v9388)
  t542 = extract<55:48>(v9388)
  t543 = extract<47:40>(v9388)
  t544 = extract<39:32>(v9388)
  t545 = extract<31:24>(v9388)
  t546 = extract<23:16>(v9388)
  t547 = extract<15:8>(v9388)
  t548 = extract<63:56>(v9478)
  t549 = extract<55:48>(v9478)
  t550 = extract<47:40>(v9478)
  t551 = extract<39:32>(v9478)
  t552 = extract<31:24>(v9478)
  t553 = extract<23:16>(v9478)
  t554 = extract<15:8>(v9478)
  t555 = extract<31:0>(v9565)
  t556 = extract<31:0>(v9638)
  t557 = extract<63:56>(v9704)
  t558 = extract<55:48>(v9704)
  t559 = extract<47:40>(v9704)
  t560 = extract<39:32>(v9704)
  t561 = extract<31:24>(v9704)
  t562 = extract<23:16>(v9704)
  t563 = extract<15:8>(v9704)
  t564 = extract<63:56>(v9550)
  t565 = extract<55:48>(v9550)
  t566 = extract<47:40>(v9550)
  t567 = extract<39:32>(v9550)
  t568 = extract<31:24>(v9550)
  t569 = extract<23:16>(v9550)
  t570 = extract<15:8>(v9550)
  t571 = extract<31:0>(v9763)
  t572 = extract<63:56>(v9673)
  t573 = extract<55:48>(v9673)
  t574 = extract<47:40>(v9673)
  t575 = extract<39:32>(v9673)
  t576 = extract<31:24>(v9673)
  t577 = extract<23:16>(v9673)
  t578 = extract<15:8>(v9673)
  t579 = extract<63:56>(v9833)
  t580 = extract<55:48>(v9833)
  t581 = extract<47:40>(v9833)
  t582 = extract<39:32>(v9833)
  t583 = extract<31:24>(v9833)
  t584 = extract<23:16>(v9833)
  t585 = extract<15:8>(v9833)
  t586 = extract<31:0>(v9881)
  t587 = (v9920 - v9927)
  t588 = extract<31:0>(v9996)
  t589 = extract<31:0>(v10069)
  t590 = extract<63:56>(v9979)
  t591 = extract<55:48>(v9979)
  t592 = extract<47:40>(v9979)
  t593 = extract<39:32>(v9979)
  t594 = extract<31:24>(v9979)
  t595 = extract<23:16>(v9979)
  t596 = extract<15:8>(v9979)
  t597 = extract<31:0>(v10152)
  t598 = extract<63:56>(v10104)
  t599 = extract<55:48>(v10104)
  t600 = extract<47:40>(v10104)
  t601 = extract<39:32>(v10104)
  t602 = extract<31:24>(v10104)
  t603 = extract<23:16>(v10104)
  t604 = extract<15:8>(v10104)
  t605 = extract<31:0>(v10268)
  t606 = (v10314 - v10321)
  t607 = extract<63:56>(v10901)
  t608 = extract<55:48>(v10901)
  t609 = extract<47:40>(v10901)
  t610 = extract<39:32>(v10901)
  t611 = extract<31:24>(v10901)
  t612 = extract<23:16>(v10901)
  t613 = extract<15:8>(v10901)
  t614 = extract<63:56>(v10929)
  t615 = extract<55:48>(v10929)
  t616 = extract<47:40>(v10929)
  t617 = extract<39:32>(v10929)
  t618 = extract<31:24>(v10929)
  t619 = extract<23:16>(v10929)
  t620 = extract<15:8>(v10929)
  t621 = extract<63:56>(v10970)
  t622 = extract<55:48>(v10970)
  t623 = extract<47:40>(v10970)
  t624 = extract<39:32>(v10970)
  t625 = extract<31:24>(v10970)
  t626 = extract<23:16>(v10970)
  t627 = extract<15:8>(v10970)
  t628 = extract<63:56>(v10985)
  t629 = extract<55:48>(v10985)
  t630 = extract<47:40>(v10985)
  t631 = extract<39:32>(v10985)
  t632 = extract<31:24>(v10985)
  t633 = extract<23:16>(v10985)
  t634 = extract<15:8>(v10985)
  t635 = extract<31:0>(v11393)
  t636 = extract<31:0>(v11479)
  t637 = extract<31:0>(v11552)
  t638 = extract<63:56>(v10983)
  t639 = extract<55:48>(v10983)
  t640 = extract<47:40>(v10983)
  t641 = extract<39:32>(v10983)
  t642 = extract<31:24>(v10983)
  t643 = extract<23:16>(v10983)
  t644 = extract<15:8>(v10983)
  t645 = extract<31:0>(v11635)
  t646 = extract<31:0>(v11723)
  t647 = (v11762 - v11769)
  t648 = (extract<31:0>(v11781) & extract<31:0>(v11704))
  t649 = extract<63:56>(v11784)
  t650 = extract<55:48>(v11784)
  t651 = extract<47:40>(v11784)
  t652 = extract<39:32>(v11784)
  t653 = extract<31:24>(v11783)
  t654 = extract<23:16>(v11783)
  t655 = extract<15:8>(v11783)
  t656 = (0x1 & ((v11851 == 1) ? 0x1 : 0x0))
  t657 = zext<?>(v11862)
  t658 = (extract<31:0>(v11866) & v11863)
  t659 = extract<63:56>(v11896)
  t660 = extract<55:48>(v11896)
  t661 = extract<47:40>(v11896)
  t662 = extract<39:32>(v11896)
  t663 = extract<31:24>(v11896)
  t664 = extract<23:16>(v11896)
  t665 = extract<15:8>(v11896)
  t666 = extract<63:56>(v11929)
  t667 = extract<55:48>(v11929)
  t668 = extract<47:40>(v11929)
  t669 = extract<39:32>(v11929)
  t670 = extract<31:24>(v11929)
  t671 = extract<23:16>(v11929)
  t672 = extract<15:8>(v11929)
  t673 = extract<63:56>(v11948)
  t674 = extract<55:48>(v11948)
  t675 = extract<47:40>(v11948)
  t676 = extract<39:32>(v11948)
  t677 = extract<31:24>(v11948)
  t678 = extract<23:16>(v11948)
  t679 = extract<15:8>(v11948)
  t680 = extract<31:0>(v11990)
  t681 = extract<63:56>(v12056)
  t682 = extract<55:48>(v12056)
  t683 = extract<47:40>(v12056)
  t684 = extract<39:32>(v12056)
  t685 = extract<31:24>(v12056)
  t686 = extract<23:16>(v12056)
  t687 = extract<15:8>(v12056)
  t688 = extract<31:0>(v12122)
  t689 = extract<63:56>(v11869)
  t690 = extract<55:48>(v11869)
  t691 = extract<47:40>(v11869)
  t692 = extract<39:32>(v11869)
  t693 = extract<31:24>(v11868)
  t694 = extract<23:16>(v11868)
  t695 = extract<15:8>(v11868)
  t696 = extract<63:56>(v12331)
  t697 = extract<55:48>(v12331)
  t698 = extract<47:40>(v12331)
  t699 = extract<39:32>(v12331)
  t700 = extract<31:24>(v12331)
  t701 = extract<23:16>(v12331)
  t702 = extract<15:8>(v12331)
  t703 = extract<63:56>(v12375)
  t704 = extract<55:48>(v12375)
  t705 = extract<47:40>(v12375)
  t706 = extract<39:32>(v12375)
  t707 = extract<31:24>(v12375)
  t708 = extract<23:16>(v12375)
  t709 = extract<15:8>(v12375)
  t710 = extract<63:56>(v12394)
  t711 = extract<55:48>(v12394)
  t712 = extract<47:40>(v12394)
  t713 = extract<39:32>(v12394)
  t714 = extract<31:24>(v12394)
  t715 = extract<23:16>(v12394)
  t716 = extract<15:8>(v12394)
  t717 = extract<63:56>(v12634)
  t718 = extract<55:48>(v12634)
  t719 = extract<47:40>(v12634)
  t720 = extract<39:32>(v12634)
  t721 = extract<31:24>(v12634)
  t722 = extract<23:16>(v12634)
  t723 = extract<15:8>(v12634)
  t724 = extract<63:56>(v12616)
  t725 = extract<55:48>(v12616)
  t726 = extract<47:40>(v12616)
  t727 = extract<39:32>(v12616)
  t728 = extract<31:24>(v12616)
  t729 = extract<23:16>(v12616)
  t730 = extract<15:8>(v12616)
  t731 = extract<63:56>(v12712)
  t732 = extract<55:48>(v12712)
  t733 = extract<47:40>(v12712)
  t734 = extract<39:32>(v12712)
  t735 = extract<31:24>(v12712)
  t736 = extract<23:16>(v12712)
  t737 = extract<15:8>(v12712)
  t738 = extract<63:56>(v12879)
  t739 = extract<55:48>(v12879)
  t740 = extract<47:40>(v12879)
  t741 = extract<39:32>(v12879)
  t742 = extract<31:24>(v12879)
  t743 = extract<23:16>(v12879)
  t744 = extract<15:8>(v12879)
  t745 = extract<63:56>(v12941)
  t746 = extract<55:48>(v12941)
  t747 = extract<47:40>(v12941)
  t748 = extract<39:32>(v12941)
  t749 = extract<31:24>(v12941)
  t750 = extract<23:16>(v12941)
  t751 = extract<15:8>(v12941)
  t752 = extract<63:56>(v12984)
  t753 = extract<55:48>(v12984)
  t754 = extract<47:40>(v12984)
  t755 = extract<39:32>(v12984)
  t756 = extract<31:24>(v12984)
  t757 = extract<23:16>(v12984)
  t758 = extract<15:8>(v12984)
  t759 = extract<63:56>(v13056)
  t760 = extract<55:48>(v13056)
  t761 = extract<47:40>(v13056)
  t762 = extract<39:32>(v13056)
  t763 = extract<31:24>(v13056)
  t764 = extract<23:16>(v13056)
  t765 = extract<15:8>(v13056)
  t766 = extract<63:56>(v13225)
  t767 = extract<55:48>(v13225)
  t768 = extract<47:40>(v13225)
  t769 = extract<39:32>(v13225)
  t770 = extract<31:24>(v13225)
  t771 = extract<23:16>(v13225)
  t772 = extract<15:8>(v13225)
  t773 = extract<63:56>(v13430)
  t774 = extract<55:48>(v13430)
  t775 = extract<47:40>(v13430)
  t776 = extract<39:32>(v13430)
  t777 = extract<31:24>(v13430)
  t778 = extract<23:16>(v13430)
  t779 = extract<15:8>(v13430)
  t780 = extract<63:56>(v13451)
  t781 = extract<55:48>(v13451)
  t782 = extract<47:40>(v13451)
  t783 = extract<39:32>(v13451)
  t784 = extract<31:24>(v13451)
  t785 = extract<23:16>(v13451)
  t786 = extract<15:8>(v13451)
  t787 = extract<63:56>(v13504)
  t788 = extract<55:48>(v13504)
  t789 = extract<47:40>(v13504)
  t790 = extract<39:32>(v13504)
  t791 = extract<31:24>(v13504)
  t792 = extract<23:16>(v13504)
  t793 = extract<15:8>(v13504)
  t794 = extract<63:56>(v13482)
  t795 = extract<55:48>(v13482)
  t796 = extract<47:40>(v13482)
  t797 = extract<39:32>(v13482)
  t798 = extract<31:24>(v13482)
  t799 = extract<23:16>(v13482)
  t800 = extract<15:8>(v13482)
  t801 = extract<63:56>(v13803)
  t802 = extract<55:48>(v13803)
  t803 = extract<47:40>(v13803)
  t804 = extract<39:32>(v13803)
  t805 = extract<31:24>(v13803)
  t806 = extract<23:16>(v13803)
  t807 = extract<15:8>(v13803)
  t808 = extract<63:56>(v13824)
  t809 = extract<55:48>(v13824)
  t810 = extract<47:40>(v13824)
  t811 = extract<39:32>(v13824)
  t812 = extract<31:24>(v13824)
  t813 = extract<23:16>(v13824)
  t814 = extract<15:8>(v13824)
  t815 = extract<63:56>(v13873)
  t816 = extract<55:48>(v13873)
  t817 = extract<47:40>(v13873)
  t818 = extract<39:32>(v13873)
  t819 = extract<31:24>(v13873)
  t820 = extract<23:16>(v13873)
  t821 = extract<15:8>(v13873)
  t822 = extract<63:56>(v13912)
  t823 = extract<55:48>(v13912)
  t824 = extract<47:40>(v13912)
  t825 = extract<39:32>(v13912)
  t826 = extract<31:24>(v13912)
  t827 = extract<23:16>(v13912)
  t828 = extract<15:8>(v13912)
  t829 = extract<63:56>(v14086)
  t830 = extract<55:48>(v14086)
  t831 = extract<47:40>(v14086)
  t832 = extract<39:32>(v14086)
  t833 = extract<31:24>(v14086)
  t834 = extract<23:16>(v14086)
  t835 = extract<15:8>(v14086)
  t836 = extract<63:56>(v14064)
  t837 = extract<55:48>(v14064)
  t838 = extract<47:40>(v14064)
  t839 = extract<39:32>(v14064)
  t840 = extract<31:24>(v14064)
  t841 = extract<23:16>(v14064)
  t842 = extract<15:8>(v14064)
  t843 = extract<63:56>(v14219)
  t844 = extract<55:48>(v14219)
  t845 = extract<47:40>(v14219)
  t846 = extract<39:32>(v14219)
  t847 = extract<31:24>(v14219)
  t848 = extract<23:16>(v14219)
  t849 = extract<15:8>(v14219)
  t850 = extract<63:56>(v14246)
  t851 = extract<55:48>(v14246)
  t852 = extract<47:40>(v14246)
  t853 = extract<39:32>(v14246)
  t854 = extract<31:24>(v14246)
  t855 = extract<23:16>(v14246)
  t856 = extract<15:8>(v14246)
  t857 = extract<63:56>(v14273)
  t858 = extract<55:48>(v14273)
  t859 = extract<47:40>(v14273)
  t860 = extract<39:32>(v14273)
  t861 = extract<31:24>(v14273)
  t862 = extract<23:16>(v14273)
  t863 = extract<15:8>(v14273)
  t864 = extract<63:56>(v14299)
  t865 = extract<55:48>(v14299)
  t866 = extract<47:40>(v14299)
  t867 = extract<39:32>(v14299)
  t868 = extract<31:24>(v14299)
  t869 = extract<23:16>(v14299)
  t870 = extract<15:8>(v14299)
  t871 = (extract<31:0>(v14204) * 0x80677bf3)
  t872 = (v14317 ^ 0x49478de9)
  t873 = extract<31:24>(v14322)
  t874 = extract<23:16>(v14322)
  t875 = extract<15:8>(v14322)
  t876 = extract<7:0>(v14322)
  t877 = extract<63:56>(v14345)
  t878 = extract<55:48>(v14345)
  t879 = extract<47:40>(v14345)
  t880 = extract<39:32>(v14345)
  t881 = extract<31:24>(v14345)
  t882 = extract<23:16>(v14345)
  t883 = extract<15:8>(v14345)
  t884 = extract<63:56>(v14371)
  t885 = extract<55:48>(v14371)
  t886 = extract<47:40>(v14371)
  t887 = extract<39:32>(v14371)
  t888 = extract<31:24>(v14371)
  t889 = extract<23:16>(v14371)
  t890 = extract<15:8>(v14371)
  t891 = extract<7:0>(v14050)
  t892 = extract<63:56>(v14158)
  t893 = extract<55:48>(v14158)
  t894 = extract<47:40>(v14158)
  t895 = extract<39:32>(v14158)
  t896 = extract<31:24>(v14158)
  t897 = extract<23:16>(v14158)
  t898 = extract<15:8>(v14158)
  t899 = extract<7:0>(v14422)
  t900 = (0x2 * extract<7:0>(v14422))
  t901 = (0x3 * extract<7:0>(v14422))
  t902 = (0x4 * extract<7:0>(v14422))
  t903 = (0x5 * extract<7:0>(v14422))
  t904 = (0x6 * extract<7:0>(v14422))
  t905 = (0x7 * extract<7:0>(v14422))
  t906 = (0x8 * extract<7:0>(v14422))
  t907 = (0x9 * extract<7:0>(v14422))
  t908 = (0xa * extract<7:0>(v14422))
  t909 = (0xb * extract<7:0>(v14422))
  t910 = (0xc * extract<7:0>(v14422))
  t911 = (0xd * extract<7:0>(v14422))
  t912 = (0xe * extract<7:0>(v14422))
  t913 = (0xf * extract<7:0>(v14422))
  t914 = (0x10 * extract<7:0>(v14422))
  t915 = (0x11 * extract<7:0>(v14422))
  t916 = (0x12 * extract<7:0>(v14422))
  t917 = (0x13 * extract<7:0>(v14422))
  t918 = (0x14 * extract<7:0>(v14422))
  t919 = (0x15 * extract<7:0>(v14422))
  t920 = (0x16 * extract<7:0>(v14422))
  t921 = (0x17 * extract<7:0>(v14422))
  t922 = (0x18 * extract<7:0>(v14422))
  t923 = (0x19 * extract<7:0>(v14422))
  t924 = (0x1a * extract<7:0>(v14422))
  t925 = (0x1b * extract<7:0>(v14422))
  t926 = (0x1c * extract<7:0>(v14422))
  t927 = (0x1d * extract<7:0>(v14422))
  t928 = (0x1e * extract<7:0>(v14422))
  t929 = (0x1f * extract<7:0>(v14422))
  t930 = (0x20 * extract<7:0>(v14422))
  t931 = (0x21 * extract<7:0>(v14422))
  t932 = (0x22 * extract<7:0>(v14422))
  t933 = (0x23 * extract<7:0>(v14422))
  t934 = (0x24 * extract<7:0>(v14422))
  t935 = (0x25 * extract<7:0>(v14422))
  t936 = (0x26 * extract<7:0>(v14422))
  t937 = (0x27 * extract<7:0>(v14422))
  t938 = (0x28 * extract<7:0>(v14422))
  t939 = (0x29 * extract<7:0>(v14422))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429df6b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14134aa55: mov rbp, rsp
    rbp = v2770;

    // 0x14134aa5f: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14134aa67: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14134aa73: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14134aa95: mov r9, rax
    r9 = v2818;

    // 0x14134aa98: mov r11, rax
    r11 = v2818;

    // 0x14134aa9b: xor r9, r8
    r9 = v2820;

    // 0x14134aaa2: mov rdx, r9
    rdx = v2833;

    // 0x14134aab3: mov r13, rsi
    r13 = v2807;

    // 0x14134aac5: mov rax, r9
    rax = v2833;

    // 0x14134aae4: mov r9, r11
    r9 = v2824;

    // 0x14134aae7: mov rsi, r11
    rsi = v2824;

    // 0x14134aaea: xor r9, r8
    r9 = v2918;

    // 0x14134aaf1: mov rdx, r9
    rdx = v2931;

    // 0x14134aaf8: mov r11, r9
    r11 = v2931;

    // 0x14134ab03: shr r11, cl
    r11 = v2948;

    // 0x14134ab27: mov r11, rsi
    r11 = v2922;

    // 0x14134ab2e: xor r11, r9
    r11 = v2991;

    // 0x14134ab35: mov rdx, r11
    rdx = v3013;

    // 0x14134ab3c: mov rbx, r11
    rbx = v3013;

    // 0x14134ab82: or rcx, r10
    rcx = v2984;

    // 0x14134ab92: xor rsi, r10
    rsi = v3122;

    // 0x14134ab99: mov rdx, rsi
    rdx = v3131;

    // 0x14134aba0: mov r14, rsi
    r14 = v3131;

    // 0x14134abd3: imul r9, rax
    r9 = v3098;

    // 0x14134abe9: mov r13, rdx
    r13 = v3235;

    // 0x14134ac0a: add r15, r8
    r15 = v3288;

    // 0x14134ac17: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2794;

    // 0x14134ac1b: mov rdi, rsi
    rdi = v3306;

    // 0x14134ac1e: xor rdi, r8
    rdi = v3304;

    // 0x14134ac25: mov rdx, rdi
    rdx = v3317;

    // 0x14134ac2c: mov rax, rdi
    rax = v3317;

    // 0x14134ac47: mov r10, rsi
    r10 = v3306;

    // 0x14134ac4a: xor r10, r9
    r10 = v3357;

    // 0x14134ac51: mov rdx, r10
    rdx = v3368;

    // 0x14134ac58: mov rdi, r10
    rdi = v3368;

    // 0x14134ac74: mov rbx, rsi
    rbx = v3306;

    // 0x14134ac77: xor rbx, r11
    rbx = v3405;

    // 0x14134ac7e: mov rdx, rbx
    rdx = v3416;

    // 0x14134ac85: mov r8, rbx
    r8 = v3416;

    // 0x14134acab: mov r10, rsi
    r10 = v3306;

    // 0x14134acae: xor r10, r9
    r10 = v3471;

    // 0x14134acb5: mov rdx, r10
    rdx = v3482;

    // 0x14134acbc: mov r11, r10
    r11 = v3482;

    // 0x14134ad53: mov rax, qword ptr [rbp - 0x100]
    rax = v2673;

    // 0x14134ad5a: add rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x14134ad68: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14134ad72: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14134adb1: mov ecx, dword ptr [rax + 0x120]
    rcx = t1;

    // 0x14134adba: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14134ade0: mov r14, rdi
    r14 = v3832;

    // 0x14134ade6: mov rax, rdi
    rax = v3832;

    // 0x14134adf1: mov rsi, rdi
    rsi = v3832;

    // 0x14134ae04: mov r10, rax
    r10 = v3847;

    // 0x14134ae15: or rdx, rcx
    rdx = v3869;

    // 0x14134ae1f: mov rcx, rax
    rcx = v3921;

    // 0x14134ae25: imul rcx, qword ptr [rbp - 0x28]
    rcx = v3925;

    // 0x14134ae53: or r10, rcx
    r10 = v3971;

    // 0x14134ae60: mov r9, rdx
    r9 = v3967;

    // 0x14134ae63: mov r11, rdx
    r11 = v3967;

    // 0x14134ae66: xor r9, rdi
    r9 = v4008;

    // 0x14134ae6d: mov rdx, r9
    rdx = v4021;

    // 0x14134ae74: mov r8, r9
    r8 = v4021;

    // 0x14134ae82: shr r8, cl
    r8 = v4040;

    // 0x14134ae96: mov r9, r11
    r9 = v4012;

    // 0x14134ae99: xor r9, rdi
    r9 = v4067;

    // 0x14134aea0: mov rdx, r9
    rdx = v4078;

    // 0x14134aea7: mov r15, r9
    r15 = v4078;

    // 0x14134aebc: mov rdi, rax
    rdi = v3921;

    // 0x14134aec5: mov rax, r15
    rax = v4118;

    // 0x14134aeec: mov r9, r11
    r9 = v4012;

    // 0x14134aeef: mov r13, r11
    r13 = v4012;

    // 0x14134aef9: xor r9, r8
    r9 = v4171;

    // 0x14134af00: mov rdx, r9
    rdx = v4195;

    // 0x14134af07: mov r11, r9
    r11 = v4195;

    // 0x14134af42: mov r9, r13
    r9 = v4175;

    // 0x14134af45: xor r9, r8
    r9 = v4273;

    // 0x14134af4c: mov rdx, r9
    rdx = v4284;

    // 0x14134af53: mov r11, r9
    r11 = v4284;

    // 0x14134af5e: shr r11, cl
    r11 = v4301;

    // 0x14134af95: mov r11, qword ptr [rbp - 0x28]
    r11 = v3196;

    // 0x14134af9c: imul rcx, rdi
    rcx = v4124;

    // 0x14134afaa: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2794;

    // 0x14134afae: mov rdx, rsi
    rdx = v4400;

    // 0x14134afbb: mov rax, rsi
    rax = v4400;

    // 0x14134afd2: or rdx, rdi
    rdx = v4413;

    // 0x14134afe4: mov rax, qword ptr [rbp - 0xe8]
    rax = v3832;

    // 0x14134afff: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3847;

    // 0x14134b019: mov r9, r12
    r9 = v4525;

    // 0x14134b01c: xor r9, rsi
    r9 = v4527;

    // 0x14134b023: mov rdx, r9
    rdx = v4538;

    // 0x14134b02a: mov rax, r9
    rax = v4538;

    // 0x14134b03d: or r15, r8
    r15 = v4500;

    // 0x14134b051: mov r8, r12
    r8 = v4525;

    // 0x14134b054: xor r8, rsi
    r8 = v4598;

    // 0x14134b05b: mov rdx, r8
    rdx = v4609;

    // 0x14134b062: mov r9, r8
    r9 = v4609;

    // 0x14134b07d: mov r13, r14
    r13 = v4653;

    // 0x14134b086: mov r10, rax
    r10 = v4594;

    // 0x14134b0ac: mov r8, r12
    r8 = v4525;

    // 0x14134b0af: xor r8, rsi
    r8 = v4704;

    // 0x14134b0b6: mov rdx, r8
    rdx = v4715;

    // 0x14134b0bd: mov r9, r8
    r9 = v4715;

    // 0x14134b0f8: mov r8, r12
    r8 = v4525;

    // 0x14134b0fb: xor r8, rsi
    r8 = v4797;

    // 0x14134b102: mov rdx, r8
    rdx = v4808;

    // 0x14134b109: mov r9, r8
    r9 = v4808;

    // 0x14134b14b: or rax, qword ptr [rbp - 0x50]
    rax = v4891;

    // 0x14134b156: or rax, r11
    rax = v4909;

    // 0x14134b160: imul r13, rax
    r13 = v4657;

    // 0x14134b164: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x14134b17d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4422;

    // 0x14134b18e: mov rdx, r12
    rdx = v4525;

    // 0x14134b191: xor rdx, r8
    rdx = v4980;

    // 0x14134b198: mov rax, rdx
    rax = v4991;

    // 0x14134b19f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2807;

    // 0x14134b1b1: mov rdi, rdx
    rdi = v4991;

    // 0x14134b1c3: or rbx, rsi
    rbx = v4955;

    // 0x14134b1d7: mov r8, r12
    r8 = v4525;

    // 0x14134b1da: xor r8, rax
    r8 = v5068;

    // 0x14134b1e1: mov rdx, r8
    rdx = v5079;

    // 0x14134b1e8: mov rsi, r8
    rsi = v5079;

    // 0x14134b1fd: mov r8, r14
    r8 = v4653;

    // 0x14134b209: mov r9, rdi
    r9 = v5064;

    // 0x14134b22b: mov rdx, r12
    rdx = v4525;

    // 0x14134b22e: xor rdx, rdi
    rdx = v5171;

    // 0x14134b235: mov rax, rdx
    rax = v5182;

    // 0x14134b23c: mov rsi, rdx
    rsi = v5182;

    // 0x14134b279: mov rdx, r12
    rdx = v4525;

    // 0x14134b27c: xor rdx, r14
    rdx = v5267;

    // 0x14134b283: mov rax, rdx
    rax = v5278;

    // 0x14134b28a: mov rsi, rdx
    rsi = v5278;

    // 0x14134b2d1: mov r10, rcx
    r10 = v5370;

    // 0x14134b2d4: add r8, rbx
    r8 = v5133;

    // 0x14134b2de: mov r13, qword ptr [rbp - 0x18]
    r13 = v3235;

    // 0x14134b2eb: mov r9, qword ptr [rbp - 0x30]
    r9 = v2794;

    // 0x14134b2f3: mov r15, rax
    r15 = v5407;

    // 0x14134b2fd: mov rcx, rdx
    rcx = v5411;

    // 0x14134b38c: mov r8, rax
    r8 = v5639;

    // 0x14134b3b0: add rsi, rdx
    rsi = v5660;

    // 0x14134b3b3: mov r8, rbx
    r8 = v5691;

    // 0x14134b3ff: mov r11, r14
    r11 = v5816;

    // 0x14134b41a: add r11, rcx
    r11 = v5830;

    // 0x14134b439: mov r8, r14
    r8 = v5816;

    // 0x14134b442: mov r12, rdi
    r12 = v5828;

    // 0x14134b44f: mov rsi, r9
    rsi = v5409;

    // 0x14134b452: xor rsi, rax
    rsi = v5932;

    // 0x14134b459: mov rdx, rsi
    rdx = v5943;

    // 0x14134b460: mov rdi, rsi
    rdi = v5943;

    // 0x14134b472: mov rcx, r8
    rcx = v5914;

    // 0x14134b479: add rcx, rbx
    rcx = v5922;

    // 0x14134b49c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4525;

    // 0x14134b4a0: xor rsi, rax
    rsi = v6032;

    // 0x14134b4a7: mov rdx, rsi
    rdx = v6043;

    // 0x14134b4ae: mov r9, rsi
    r9 = v6043;

    // 0x14134b4e0: mov rax, r9
    rax = v6087;

    // 0x14134b4e3: sub rax, r8
    rax = v6119;

    // 0x14134b4f0: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4012;

    // 0x14134b4f7: xor r9, rdi
    r9 = v6129;

    // 0x14134b4fe: mov rdx, r9
    rdx = v6140;

    // 0x14134b505: mov r10, r9
    r10 = v6140;

    // 0x14134b52f: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v6175;

    // 0x14134b537: add rsi, r8
    rsi = v6212;

    // 0x14134b53a: mov rax, r10
    rax = v6194;

    // 0x14134b557: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2922;

    // 0x14134b55b: xor rcx, rax
    rcx = v6244;

    // 0x14134b562: mov rdx, rcx
    rdx = v6255;

    // 0x14134b569: mov r10, rcx
    r10 = v6255;

    // 0x14134b56c: mov rdi, rcx
    rdi = v6255;

    // 0x14134b58e: add r15, rsi
    r15 = v6216;

    // 0x14134b5a2: mov r8, r14
    r8 = v6331;

    // 0x14134b5a5: xor r8, rsi
    r8 = v6341;

    // 0x14134b5ac: mov rax, r8
    rax = v6352;

    // 0x14134b5b3: mov r12, r8
    r12 = v6352;

    // 0x14134b5da: mov r9, r14
    r9 = v6331;

    // 0x14134b5dd: xor r9, rdi
    r9 = v6397;

    // 0x14134b5e4: mov rax, r9
    rax = v6408;

    // 0x14134b5eb: mov r10, r9
    r10 = v6408;

    // 0x14134b5f5: shr r10, cl
    r10 = v6425;

    // 0x14134b606: mov rcx, r13
    rcx = v5401;

    // 0x14134b609: mov rax, qword ptr [rbp - 0x10]
    rax = v5984;

    // 0x14134b61a: mov rax, qword ptr [rbp - 0xb8]
    rax = v2807;

    // 0x14134b627: lea r11, [r15 + rdx]
    r11 = v6323;

    // 0x14134b65d: mov r13, r14
    r13 = v6331;

    // 0x14134b660: mov rdi, r14
    rdi = v6331;

    // 0x14134b663: xor rdi, rsi
    rdi = v6548;

    // 0x14134b66a: mov rax, rdi
    rax = v6561;

    // 0x14134b671: mov r9, rdi
    r9 = v6561;

    // 0x14134b6aa: mov r9, r13
    r9 = v6550;

    // 0x14134b6ad: xor r9, rdi
    r9 = v6633;

    // 0x14134b6b4: mov rax, r9
    rax = v6644;

    // 0x14134b6bb: mov r10, r9
    r10 = v6644;

    // 0x14134b6e4: mov rax, qword ptr [rbp - 0x10]
    rax = v6467;

    // 0x14134b711: mov rdi, r13
    rdi = v6550;

    // 0x14134b714: xor rdi, rsi
    rdi = v6758;

    // 0x14134b71b: mov rax, rdi
    rax = v6769;

    // 0x14134b722: mov r8, rdi
    r8 = v6769;

    // 0x14134b741: mov rax, r8
    rax = v6815;

    // 0x14134b747: sub rax, rdx
    rax = v6835;

    // 0x14134b74a: sub rax, rbx
    rax = v6843;

    // 0x14134b764: mov r14, qword ptr [rbp - 0x48]
    r14 = v4525;

    // 0x14134b784: xor r14, rsi
    r14 = v6883;

    // 0x14134b78b: mov rax, r14
    rax = v6892;

    // 0x14134b792: mov rdi, r14
    rdi = v6892;

    // 0x14134b7af: mov rax, rdi
    rax = v6936;

    // 0x14134b7b5: sub rax, rdx
    rax = v6956;

    // 0x14134b7b8: mov r9, qword ptr [rbp - 0x10]
    r9 = v6740;

    // 0x14134b7c0: sub rax, rbx
    rax = v6964;

    // 0x14134b7c3: sub rax, r8
    rax = v6978;

    // 0x14134b7da: add r11, rbx
    r11 = v7004;

    // 0x14134b7dd: add r11, r8
    r11 = v7012;

    // 0x14134b7ed: mov rax, qword ptr [rbp - 0xa0]
    rax = v5381;

    // 0x14134b7f4: mov r8, qword ptr [rbp - 0x18]
    r8 = v3235;

    // 0x14134b806: add rdx, rcx
    rdx = v7030;

    // 0x14134b810: add r12, qword ptr [rbp - 0x80]
    r12 = v3729;

    // 0x14134b814: mov rcx, r9
    rcx = v6972;

    // 0x14134b817: or rcx, rax
    rcx = v7042;

    // 0x14134b821: mov rax, rcx
    rax = v7093;

    // 0x14134b824: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6488;

    // 0x14134b828: or rax, rsi
    rax = v7113;

    // 0x14134b82f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3671;

    // 0x14134b836: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3196;

    // 0x14134b83a: or rdx, rcx
    rdx = v7135;

    // 0x14134b841: or rdx, qword ptr [rbp - 0xb0]
    rdx = v7144;

    // 0x14134b848: or rdx, rax
    rdx = v7151;

    // 0x14134b84f: imul r12, rdx
    r12 = v7083;

    // 0x14134b853: add r12, r10
    r12 = v7176;

    // 0x14134b85d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3582;

    // 0x14134b86b: mov rax, qword ptr [rbp - 0x150]
    rax = v3642;

    // 0x14134b872: or rax, rsi
    rax = v7208;

    // 0x14134b884: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4691;

    // 0x14134b899: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4158;

    // 0x14134b8a2: mov rax, qword ptr [rbp - 0x128]
    rax = v5355;

    // 0x14134b8b2: mov r8, rax
    r8 = v7273;

    // 0x14134b8b5: mov rax, rdx
    rax = v7217;

    // 0x14134b8b8: or rax, rcx
    rax = v7282;

    // 0x14134b8be: or rax, rdi
    rax = v7291;

    // 0x14134b8c1: or rax, r8
    rax = v7298;

    // 0x14134b8c4: or rax, r9
    rax = v7305;

    // 0x14134b8d1: imul rsi, rax
    rsi = v7319;

    // 0x14134b8e6: mul rcx
    rax = v7336;

    // 0x14134b8e9: mov rcx, rax
    rcx = v7338;

    // 0x14134b8ec: add rdx, rsi
    rdx = v7321;

    // 0x14134b909: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3755;

    // 0x14134b914: mov rax, rcx
    rax = v7355;

    // 0x14134b921: mov rax, qword ptr [rbp - 0x98]
    rax = v3742;

    // 0x14134b92c: add rdx, rax
    rdx = v7399;

    // 0x14134b92f: add rdx, rsi
    rdx = v7375;

    // 0x14134b943: mov rax, qword ptr [rbp - 0x20]
    rax = v6716;

    // 0x14134b955: mov r11, rax
    r11 = v7441;

    // 0x14134b95f: mov r10, r13
    r10 = v6550;

    // 0x14134b9d9: mov r8, qword ptr [rbp - 0x20]
    r8 = v6716;

    // 0x14134b9e4: mov r10, r8
    r10 = v7680;

    // 0x14134ba26: mov ecx, dword ptr [rbp - 0x34]
    rcx = t1;

    // 0x14134ba29: mov eax, ecx
    rax = t1;

    // 0x14134ba2b: sub eax, r13d
    rax = t1;

    // 0x14134ba31: mov rax, qword ptr [rbp - 0xb8]
    rax = v2807;

    // 0x14134ba42: imul eax, ecx
    rax = t2;

    // 0x14134ba45: mov r11d, eax
    r11 = t2;

    // 0x14134ba48: shr r11d, 0x1e
    r11 = t3;

    // 0x14134ba4c: mov edi, eax
    rdi = t2;

    // 0x14134ba4e: shr edi, 0x14
    rdi = t4;

    // 0x14134ba54: add esi, eax
    rsi = t2;

    // 0x14134ba56: shr eax, 0xa
    rax = t5;

    // 0x14134ba59: mov rcx, rax
    rcx = v7868;

    // 0x14134ba5c: mov eax, esi
    rax = t2;

    // 0x14134ba5e: and eax, r15d
    rax = t6;

    // 0x14134ba6a: seta sil
    rsi = t7;

    // 0x14134ba6e: add ecx, esi
    rcx = t8;

    // 0x14134ba70: add edx, ecx
    rdx = t8;

    // 0x14134ba72: mov eax, edx
    rax = t8;

    // 0x14134ba74: and eax, r15d
    rax = t9;

    // 0x14134ba81: seta r14b
    r14 = t10;

    // 0x14134ba8d: sete al
    rax = t11;

    // 0x14134ba90: mov r12d, eax
    r12 = t12;

    // 0x14134ba93: and r12d, esi
    r12 = t13;

    // 0x14134ba96: or r12d, r14d
    r12 = t14;

    // 0x14134ba99: add r9d, edi
    r9 = t4;

    // 0x14134ba9c: add r9d, r12d
    r9 = t15;

    // 0x14134ba9f: and r15d, r9d
    r15 = t16;

    // 0x14134baa6: seta r8b
    r8 = t17;

    // 0x14134baaa: and al, sil
    rax = t18;

    // 0x14134baad: or r14b, al
    r14 = t19;

    // 0x14134bab0: add r12d, edi
    r12 = t20;

    // 0x14134baba: sete cl
    rcx = t21;

    // 0x14134babd: and cl, r14b
    rcx = t22;

    // 0x14134bac0: add r10b, r11b
    r10 = t23;

    // 0x14134bac3: shl edx, 0xa
    rdx = t24;

    // 0x14134bac6: add edx, dword ptr [rbp - 0x18]
    rdx = t25;

    // 0x14134bace: and edx, eax
    rdx = t26;

    // 0x14134bad0: shl r9d, 0x14
    r9 = t27;

    // 0x14134bad4: or edx, r9d
    rdx = t28;

    // 0x14134badc: and edx, eax
    rdx = t29;

    // 0x14134bade: or cl, r8b
    rcx = t30;

    // 0x14134bae1: add r10b, cl
    r10 = t31;

    // 0x14134bae4: movzx eax, r10b
    rax = t32;

    // 0x14134bae8: mov r11d, r10d
    r11 = t33;

    // 0x14134baeb: shl eax, 0x1e
    rax = t34;

    // 0x14134baee: or edx, eax
    rdx = t35;

    // 0x14134bafa: mov rax, rdx
    rax = v8156;

    // 0x14134bafd: xor rax, r9
    rax = t36;

    // 0x14134bb00: imul rax, r9
    rax = t37;

    // 0x14134bb04: mov rdi, rax
    rdi = v8174;

    // 0x14134bb07: shr rdi, 0x3c
    rdi = t38;

    // 0x14134bb0b: mov rsi, rax
    rsi = v8174;

    // 0x14134bb15: shr rsi, cl
    rsi = t39;

    // 0x14134bb18: mov ecx, edi
    rcx = t40;

    // 0x14134bb1a: shr rsi, cl
    rsi = t41;

    // 0x14134bb1d: xor rsi, rax
    rsi = t42;

    // 0x14134bb2a: mov r14, rdx
    r14 = v8156;

    // 0x14134bb2d: xor r14, rax
    r14 = t43;

    // 0x14134bb30: imul r14, rax
    r14 = t44;

    // 0x14134bb34: mov rdi, r14
    rdi = v8228;

    // 0x14134bb37: shr rdi, 0x3c
    rdi = t45;

    // 0x14134bb3b: mov r8, r14
    r8 = v8228;

    // 0x14134bb41: shr r8, cl
    r8 = t46;

    // 0x14134bb44: mov ecx, edi
    rcx = t47;

    // 0x14134bb46: shr r8, cl
    r8 = t48;

    // 0x14134bb49: imul rsi, r9
    rsi = t49;

    // 0x14134bb4d: xor r8, r14
    r8 = t50;

    // 0x14134bb50: imul r8, rax
    r8 = t51;

    // 0x14134bb54: xor rsi, r8
    rsi = t52;

    // 0x14134bb61: mov r9, rdx
    r9 = v8156;

    // 0x14134bb64: xor r9, rax
    r9 = t53;

    // 0x14134bb67: imul r9, rax
    r9 = t54;

    // 0x14134bb6b: mov rdi, r9
    rdi = v8295;

    // 0x14134bb6e: shr rdi, 0x3c
    rdi = t55;

    // 0x14134bb72: mov r14, r9
    r14 = v8295;

    // 0x14134bb78: shr r14, cl
    r14 = t56;

    // 0x14134bb7b: mov ecx, edi
    rcx = t57;

    // 0x14134bb7d: shr r14, cl
    r14 = t58;

    // 0x14134bb8a: xor r15, rsi
    r15 = t59;

    // 0x14134bb8d: xor r14, r9
    r14 = t60;

    // 0x14134bb90: imul r14, rax
    r14 = t61;

    // 0x14134bb94: xor r14, r8
    r14 = t62;

    // 0x14134bba1: xor rsi, r14
    rsi = t63;

    // 0x14134bbae: xor rdx, rax
    rdx = t64;

    // 0x14134bbb1: imul rdx, rax
    rdx = t65;

    // 0x14134bbb5: mov rdi, rdx
    rdi = v8374;

    // 0x14134bbb8: shr rdi, 0x3c
    rdi = t66;

    // 0x14134bbbc: mov r9, rdx
    r9 = v8374;

    // 0x14134bbc2: shr r9, cl
    r9 = t67;

    // 0x14134bbc5: mov ecx, edi
    rcx = t68;

    // 0x14134bbc7: shr r9, cl
    r9 = t69;

    // 0x14134bbca: or rsi, r15
    rsi = t70;

    // 0x14134bbcd: xor r9, rdx
    r9 = t71;

    // 0x14134bbd0: imul r9, rax
    r9 = t72;

    // 0x14134bbd4: xor r9, r8
    r9 = t73;

    // 0x14134bbe1: xor rax, r9
    rax = t74;

    // 0x14134bbe4: mov ecx, r11d
    rcx = t33;

    // 0x14134bbe7: and cl, 2
    rcx = t75;

    // 0x14134bbea: shr cl, 1
    rcx = t76;

    // 0x14134bbec: mov edi, dword ptr [rbp - 0x34]
    rdi = t1;

    // 0x14134bbef: shr edi, 0x1f
    rdi = t77;

    // 0x14134bbf4: xor dil, bl
    rdi = t78;

    // 0x14134bbf9: xor dl, cl
    rdx = t79;

    // 0x14134bbfb: and dl, dil
    rdx = t80;

    // 0x14134bbfe: xor dl, cl
    rdx = t81;

    // 0x14134bc00: or rax, rsi
    rax = t82;

    // 0x14134bc03: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x14134bc0a: mov r10, qword ptr [rbp - 0x118]
    r10 = v7064;

    // 0x14134bc15: mov rax, qword ptr [rbp - 0x110]
    rax = v7180;

    // 0x14134bc21: mov rax, qword ptr [rbp - 0x90]
    rax = v7381;

    // 0x14134bc2d: mov rax, qword ptr [rbp - 0x98]
    rax = v7411;

    // 0x14134bc39: not dl
    rdx = t83;

    // 0x14134bc3b: setne al
    rax = t84;

    // 0x14134bc3e: and al, dl
    rax = t85;

    // 0x14134bc40: xor bl, al
    rbx = t85;

    // 0x14134bc42: and bl, dil
    rbx = t86;

    // 0x14134bc47: movzx eax, bl
    rax = t87;

    // 0x14134bc4a: imul eax, dword ptr [rbp - 0x20]
    rax = t88;

    // 0x14134bc4e: add eax, r13d
    rax = t88;

    // 0x14134bc5f: imul rdx, rax
    rdx = t89;

    // 0x14134bc63: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3768;

    // 0x14134bc6a: sub rdx, rsi
    rdx = t90;

    // 0x14134bc6d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6488;

    // 0x14134bc75: lea rax, [rdx + rsi]
    rax = v8623;

    // 0x14134bc7d: sub rsi, rdx
    rsi = v8641;

    // 0x14134bc88: add rsi, rax
    rsi = v8639;

    // 0x14134bc9a: mov rax, qword ptr [rbp - 0xa8]
    rax = v7312;

    // 0x14134bca1: imul rsi, rax
    rsi = v8676;

    // 0x14134bcaf: mul rcx
    rax = v8684;

    // 0x14134bcb2: mov rcx, rax
    rcx = v8686;

    // 0x14134bcb5: add rdx, rsi
    rdx = v8680;

    // 0x14134bcd2: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3794;

    // 0x14134bcdd: mov rax, rcx
    rax = v8703;

    // 0x14134bce3: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3781;

    // 0x14134bcee: add rdx, rdi
    rdx = v8736;

    // 0x14134bcf1: add rdx, rsi
    rdx = v8723;

    // 0x14134bd08: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4012;

    // 0x14134bd2f: mov r9, qword ptr [rbp - 0x30]
    r9 = v2794;

    // 0x14134bd37: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3671;

    // 0x14134bd3e: mov rdi, r8
    rdi = v8802;

    // 0x14134bd45: sub rsi, rdi
    rsi = v8794;

    // 0x14134bd50: add rsi, rdi
    rsi = v8806;

    // 0x14134bd61: sub rdi, rsi
    rdi = v8832;

    // 0x14134bd64: add rdi, rdx
    rdi = v8788;

    // 0x14134bd67: add rax, rsi
    rax = v8822;

    // 0x14134bd6a: sub rcx, rsi
    rcx = v8800;

    // 0x14134bd6d: mov r9, qword ptr [rbp - 0x28]
    r9 = v3196;

    // 0x14134bd75: add rax, rdi
    rax = v8870;

    // 0x14134bd78: sub rcx, rdi
    rcx = v8860;

    // 0x14134bd7b: mov r11, qword ptr [rbp - 0x58]
    r11 = v7115;

    // 0x14134bd83: add rcx, rax
    rcx = v8874;

    // 0x14134bd8e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3832;

    // 0x14134bd95: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5407;

    // 0x14134bdad: add rcx, rsi
    rcx = v8917;

    // 0x14134bdcc: or rdx, rcx
    rdx = v8946;

    // 0x14134bdeb: add rcx, qword ptr [rbp - 0x180]
    rcx = t91;

    // 0x14134bdf2: imul rcx, qword ptr [rbp - 0x80]
    rcx = v9012;

    // 0x14134bdf7: add rcx, rax
    rcx = t92;

    // 0x14134be17: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6087;

    // 0x14134be1b: sub rcx, rax
    rcx = v9057;

    // 0x14134be2b: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v9069;

    // 0x14134be33: add rdx, rax
    rdx = v9077;

    // 0x14134be36: mov rax, qword ptr [rbp - 0x70]
    rax = v6194;

    // 0x14134be4f: add rcx, rdx
    rcx = v9081;

    // 0x14134be52: mov rax, qword ptr [rbp - 0x68]
    rax = v6301;

    // 0x14134be6a: lea rax, [rcx + rsi]
    rax = v9113;

    // 0x14134be7f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6815;

    // 0x14134be86: sub rdi, rsi
    rdi = v9163;

    // 0x14134be89: sub rdi, rdx
    rdi = v9171;

    // 0x14134be8c: mov r9, rdi
    r9 = v9179;

    // 0x14134bea1: mov r9, qword ptr [rbp - 0x48]
    r9 = v6936;

    // 0x14134bea8: sub r9, rsi
    r9 = v9205;

    // 0x14134beab: sub r9, rdx
    r9 = v9213;

    // 0x14134beae: sub r9, rdi
    r9 = v9221;

    // 0x14134becd: add rax, rdx
    rax = v9251;

    // 0x14134bed0: add rax, rdi
    rax = v9259;

    // 0x14134bee0: add rdx, rcx
    rdx = v9277;

    // 0x14134bf03: add rcx, rax
    rcx = v9310;

    // 0x14134bf06: imul rcx, qword ptr [rbp - 0x160]
    rcx = v9312;

    // 0x14134bf29: add rcx, rdx
    rcx = v9346;

    // 0x14134bf43: pop rbp
    rbp = v2057;

    // 0x140d09048: mov rbp, rsp
    rbp = v9393;

    // 0x140d09052: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140d09057: mov r15, qword ptr [r12 + 0x198]
    r15 = v9285;

    // 0x140d09090: sub rdx, rdi
    rdx = t93;

    // 0x140d09093: imul rdx, rcx
    rdx = v9470;

    // 0x140d090b0: mov rbx, rcx
    rbx = v9510;

    // 0x140d090b3: mov rcx, qword ptr [r12 + 8]
    rcx = v8527;

    // 0x140d090db: mov rsi, rcx
    rsi = v9514;

    // 0x140d090de: mov r11, rcx
    r11 = v9514;

    // 0x140d090e1: xor rsi, rdx
    rsi = t94;

    // 0x140d090e4: imul rsi, rdx
    rsi = t95;

    // 0x140d090e8: mov rax, rsi
    rax = v9559;

    // 0x140d090eb: shr rax, 0x3c
    rax = t96;

    // 0x140d090fa: mov r9, rsi
    r9 = v9559;

    // 0x140d09100: shr r9, cl
    r9 = t97;

    // 0x140d09103: mov ecx, eax
    rcx = t98;

    // 0x140d09105: shr r9, cl
    r9 = t99;

    // 0x140d09116: mov r12, r11
    r12 = v9550;

    // 0x140d09119: xor r12, r8
    r12 = t100;

    // 0x140d0911c: imul r12, r8
    r12 = t101;

    // 0x140d09120: mov rax, r12
    rax = v9632;

    // 0x140d09123: shr rax, 0x3c
    rax = t102;

    // 0x140d09127: mov r13, r12
    r13 = v9632;

    // 0x140d0912d: shr r13, cl
    r13 = t103;

    // 0x140d09130: mov ecx, eax
    rcx = t104;

    // 0x140d09132: shr r13, cl
    r13 = t105;

    // 0x140d09135: xor r9, rsi
    r9 = t106;

    // 0x140d09138: imul r9, rdx
    r9 = t107;

    // 0x140d0913c: xor r13, r12
    r13 = t108;

    // 0x140d0913f: imul r13, r8
    r13 = t109;

    // 0x140d09143: xor r13, r9
    r13 = t110;

    // 0x140d09152: xor rax, r13
    rax = t111;

    // 0x140d09159: setne cl
    rcx = t112;

    // 0x140d09171: mov rsi, r11
    rsi = v9550;

    // 0x140d09174: xor rsi, rdx
    rsi = t113;

    // 0x140d09177: imul rsi, rdx
    rsi = t114;

    // 0x140d0917b: mov rax, rsi
    rax = v9757;

    // 0x140d0917e: shr rax, 0x3c
    rax = t115;

    // 0x140d09182: mov r8, rsi
    r8 = v9757;

    // 0x140d0918c: shr r8, cl
    r8 = t116;

    // 0x140d0918f: mov ecx, eax
    rcx = t117;

    // 0x140d09191: shr r8, cl
    r8 = t118;

    // 0x140d09194: xor r8, rsi
    r8 = t119;

    // 0x140d09197: imul r8, rdx
    r8 = t120;

    // 0x140d091a2: xor r8, r9
    r8 = t121;

    // 0x140d091b1: xor rax, r8
    rax = t122;

    // 0x140d091b8: setne cl
    rcx = t123;

    // 0x140d091c9: mov rsi, r11
    rsi = v9550;

    // 0x140d091cc: xor rsi, rdx
    rsi = t124;

    // 0x140d091cf: imul rsi, rdx
    rsi = t125;

    // 0x140d091d3: mov rax, rsi
    rax = v9875;

    // 0x140d091d6: shr rax, 0x3c
    rax = t126;

    // 0x140d091da: mov r8, rsi
    r8 = v9875;

    // 0x140d091e0: shr r8, cl
    r8 = t127;

    // 0x140d091e3: mov ecx, eax
    rcx = t128;

    // 0x140d091e5: shr r8, cl
    r8 = t129;

    // 0x140d091e8: xor r8, rsi
    r8 = t130;

    // 0x140d091eb: imul r8, rdx
    r8 = t131;

    // 0x140d091ef: xor r8, r9
    r8 = t132;

    // 0x140d09203: sete al
    rax = t133;

    // 0x140d0920a: setne dl
    rdx = t134;

    // 0x140d0921b: mov rax, rdi
    rax = v9415;

    // 0x140d0921e: mov r12, rdi
    r12 = v9415;

    // 0x140d09221: xor r12, r8
    r12 = t135;

    // 0x140d09224: imul r12, r8
    r12 = t136;

    // 0x140d09228: mov rdx, r12
    rdx = v9990;

    // 0x140d0922b: shr rdx, 0x3c
    rdx = t137;

    // 0x140d0923a: mov rsi, r12
    rsi = v9990;

    // 0x140d0923f: shr rsi, cl
    rsi = t138;

    // 0x140d09242: mov ecx, edx
    rcx = t139;

    // 0x140d09244: shr rsi, cl
    rsi = t140;

    // 0x140d09247: xor rsi, r12
    rsi = t141;

    // 0x140d0924a: imul rsi, r8
    rsi = t142;

    // 0x140d09258: mov r12, rax
    r12 = v9979;

    // 0x140d0925b: xor r12, r8
    r12 = t143;

    // 0x140d0925e: imul r12, r8
    r12 = t144;

    // 0x140d09262: mov rdx, r12
    rdx = v10063;

    // 0x140d09265: shr rdx, 0x3c
    rdx = t145;

    // 0x140d09269: mov r9, r12
    r9 = v10063;

    // 0x140d0926e: shr r9, cl
    r9 = t146;

    // 0x140d09271: mov ecx, edx
    rcx = t147;

    // 0x140d09273: shr r9, cl
    r9 = t148;

    // 0x140d09276: xor r9, r12
    r9 = t149;

    // 0x140d09279: imul r9, r8
    r9 = t150;

    // 0x140d0927d: xor rsi, r9
    rsi = t151;

    // 0x140d0928a: xor r8, rsi
    r8 = t152;

    // 0x140d09297: mov r12, rax
    r12 = v9979;

    // 0x140d0929e: xor r12, rsi
    r12 = t153;

    // 0x140d092a1: imul r12, rsi
    r12 = t154;

    // 0x140d092a5: mov rdx, r12
    rdx = v10146;

    // 0x140d092a8: shr rdx, 0x3c
    rdx = t155;

    // 0x140d092ac: mov r13, r12
    r13 = v10146;

    // 0x140d092b5: shr r13, cl
    r13 = t156;

    // 0x140d092b8: mov ecx, edx
    rcx = t157;

    // 0x140d092ba: shr r13, cl
    r13 = t158;

    // 0x140d092bd: xor r13, r12
    r13 = t159;

    // 0x140d092c0: imul r13, rsi
    r13 = t160;

    // 0x140d092c4: xor r13, r9
    r13 = t161;

    // 0x140d092d5: xor rcx, r13
    rcx = t162;

    // 0x140d092e2: or rcx, r8
    rcx = t163;

    // 0x140d092e5: sete sil
    rsi = t164;

    // 0x140d092f3: mov rdx, rax
    rdx = v9979;

    // 0x140d092f6: xor rdx, r8
    rdx = t165;

    // 0x140d092f9: imul rdx, r8
    rdx = t166;

    // 0x140d092fd: mov rax, rdx
    rax = v10262;

    // 0x140d09300: shr rax, 0x3c
    rax = t167;

    // 0x140d09304: mov r12, rdx
    r12 = v10262;

    // 0x140d09309: shr r12, cl
    r12 = t168;

    // 0x140d0930c: mov ecx, eax
    rcx = t169;

    // 0x140d0930e: shr r12, cl
    r12 = t170;

    // 0x140d09311: xor r12, rdx
    r12 = t171;

    // 0x140d09314: imul r12, r8
    r12 = t172;

    // 0x140d0931b: xor r12, r9
    r12 = t173;

    // 0x140d09330: sete cl
    rcx = t174;

    // 0x140d0933d: mov rax, qword ptr [rbp - 0x60]
    rax = v8512;

    // 0x140d09341: mov rdi, qword ptr [rax + 0x48]
    rdi = v8657;

    // 0x140d0934f: mov r8, rdi
    r8 = v10357;

    // 0x140d09359: mov rsi, r8
    rsi = v10370;

    // 0x140d0936b: mov rdx, r8
    rdx = v10370;

    // 0x140d0938a: mov r8, rdi
    r8 = v10357;

    // 0x140d09394: mov rsi, r8
    rsi = v10442;

    // 0x140d0939b: mov r12, r8
    r12 = v10442;

    // 0x140d093b3: mov rax, r12
    rax = v10482;

    // 0x140d093cd: mov rdx, rdi
    rdx = v10357;

    // 0x140d093db: mov rsi, rdx
    rsi = v10526;

    // 0x140d093e2: mov r12, rdx
    r12 = v10526;

    // 0x140d093f1: shr r12, cl
    r12 = v10547;

    // 0x140d093fe: mov r10, rax
    r10 = v10493;

    // 0x140d09418: mov r11, qword ptr [rbp - 0x88]
    r11 = v9533;

    // 0x140d0943a: mov rax, rdi
    rax = v10632;

    // 0x140d09441: mov r12, rdi
    r12 = v10632;

    // 0x140d09477: mov rsi, rcx
    rsi = v10706;

    // 0x140d0948b: or r14, rax
    r14 = v10726;

    // 0x140d0948e: or r14, qword ptr [rbp - 0x10]
    r14 = v9722;

    // 0x140d09492: or r14, qword ptr [rbp - 0x48]
    r14 = t175;

    // 0x140d09496: or r14, qword ptr [rbp - 0x50]
    r14 = t176;

    // 0x140d094a2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10337;

    // 0x140d094a6: or rcx, rax
    rcx = v10767;

    // 0x140d094b0: or r14, rsi
    r14 = v10760;

    // 0x140d094b3: or r14, rcx
    r14 = v10800;

    // 0x140d094c0: imul rax, r14
    rax = t177;

    // 0x140d094ce: add rcx, rax
    rcx = t178;

    // 0x140d094d1: mov rdi, rcx
    rdi = v10822;

    // 0x140d094e1: mov r10, qword ptr [rbp - 0x60]
    r10 = v8512;

    // 0x140d094e5: mov r9, qword ptr [r10 + 0xa8]
    r9 = v2315;

    // 0x140d094f3: mov rax, rbx
    rax = v10845;

    // 0x140d094f9: mov rdx, rax
    rdx = v10849;

    // 0x140d0950c: mov r12, qword ptr [rbp - 0x68]
    r12 = v9455;

    // 0x140d09510: imul rsi, r12
    rsi = v10869;

    // 0x140d0951a: mov rdx, r10
    rdx = v10841;

    // 0x140d0951d: imul rdi, qword ptr [r10 + 0x120]
    rdi = t179;

    // 0x140d0952c: mov rsi, qword ptr [r10]
    rsi = v8514;

    // 0x140d09536: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x140d09541: mov r8, qword ptr [r10 + 0xc0]
    r8 = v2390;

    // 0x140d0954f: mov rsi, qword ptr [r10 + 0xf0]
    rsi = v8896;

    // 0x140d0955d: mov r14, qword ptr [r10 + 0xf8]
    r14 = v2053;

    // 0x140d09564: mov rsi, qword ptr [r10 + 0x100]
    rsi = v2055;

    // 0x140d0956f: mov r10, qword ptr [r10 + 0x150]
    r10 = v2403;

    // 0x140d09576: mov rsi, qword ptr [rdx + 0x170]
    rsi = v9024;

    // 0x140d09581: mov rdx, qword ptr [rbp - 8]
    rdx = v9979;

    // 0x140d09585: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9478;

    // 0x140d0958c: mov rdx, qword ptr [rsi + rdx]
    rdx = v7064;

    // 0x140d095a1: mov rcx, qword ptr [rdx + rcx]
    rcx = v7064;

    // 0x140d095c9: imul rdx, r12
    rdx = v11049;

    // 0x140d095e4: mov rax, qword ptr [rax + rcx]
    rax = v7064;

    // 0x140d095fc: mov rax, r9
    rax = v10843;

    // 0x140d09612: imul rdx, r12
    rdx = v11132;

    // 0x140d09643: mov r9, r15
    r9 = v9417;

    // 0x140d09649: mov r15, rbx
    r15 = v10845;

    // 0x140d09652: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9512;

    // 0x140d0965a: add r15, rsi
    r15 = v11200;

    // 0x140d0965d: sub rcx, rsi
    rcx = v11208;

    // 0x140d096ab: sub rdx, rsi
    rdx = v11297;

    // 0x140d096c6: add rcx, rsi
    rcx = v11331;

    // 0x140d096d6: add rdx, rdi
    rdx = v11349;

    // 0x140d096e7: mov r8, r10
    r8 = v10983;

    // 0x140d096ea: xor r8, rax
    r8 = t180;

    // 0x140d096ed: imul r8, rax
    r8 = t181;

    // 0x140d096f1: mov rdi, r8
    rdi = v11387;

    // 0x140d096f4: shr rdi, 0x3c
    rdi = t182;

    // 0x140d096fb: mov r15, r9
    r15 = v11188;

    // 0x140d0970d: mov rdx, r8
    rdx = v11387;

    // 0x140d09712: shr rdx, cl
    rdx = t183;

    // 0x140d09715: mov ecx, edi
    rcx = t184;

    // 0x140d09717: shr rdx, cl
    rdx = t185;

    // 0x140d0971a: xor rdx, r8
    rdx = t186;

    // 0x140d0971d: imul rdx, rax
    rdx = t187;

    // 0x140d0972b: mov r9, r10
    r9 = v10983;

    // 0x140d0972e: xor r9, r8
    r9 = t188;

    // 0x140d09731: imul r9, r8
    r9 = t189;

    // 0x140d09735: mov rdi, r9
    rdi = v11473;

    // 0x140d09738: shr rdi, 0x3c
    rdi = t190;

    // 0x140d0973c: mov rax, r9
    rax = v11473;

    // 0x140d09741: shr rax, cl
    rax = t191;

    // 0x140d09744: mov ecx, edi
    rcx = t192;

    // 0x140d09746: shr rax, cl
    rax = t193;

    // 0x140d09749: xor rax, r9
    rax = t194;

    // 0x140d0974c: imul rax, r8
    rax = t195;

    // 0x140d09750: xor rdx, rax
    rdx = t196;

    // 0x140d0975d: add r13, rdx
    r13 = t197;

    // 0x140d0976a: mov r8, r10
    r8 = v10983;

    // 0x140d0976d: xor r8, rdx
    r8 = t198;

    // 0x140d09770: imul r8, rdx
    r8 = t199;

    // 0x140d09774: mov rdi, r8
    rdi = v11546;

    // 0x140d09777: shr rdi, 0x3c
    rdi = t200;

    // 0x140d0977b: mov r9, r8
    r9 = v11546;

    // 0x140d09780: shr r9, cl
    r9 = t201;

    // 0x140d09783: mov ecx, edi
    rcx = t202;

    // 0x140d09785: shr r9, cl
    r9 = t203;

    // 0x140d09788: xor r9, r8
    r9 = t204;

    // 0x140d0978b: imul r9, rdx
    r9 = t205;

    // 0x140d0978f: xor r9, rax
    r9 = t206;

    // 0x140d0979c: xor r8, r9
    r8 = t207;

    // 0x140d097a9: mov r9, r10
    r9 = v10983;

    // 0x140d097b3: xor r9, rdx
    r9 = t208;

    // 0x140d097b6: imul r9, rdx
    r9 = t209;

    // 0x140d097ba: mov rdi, r9
    rdi = v11629;

    // 0x140d097bd: shr rdi, 0x3c
    rdi = t210;

    // 0x140d097c1: mov rbx, r9
    rbx = v11629;

    // 0x140d097c6: shr rbx, cl
    rbx = t211;

    // 0x140d097c9: mov ecx, edi
    rcx = t212;

    // 0x140d097cb: shr rbx, cl
    rbx = t213;

    // 0x140d097ce: xor rbx, r9
    rbx = t214;

    // 0x140d097d1: imul rbx, rdx
    rbx = t215;

    // 0x140d097d5: xor rbx, rax
    rbx = t216;

    // 0x140d097e2: xor rcx, rbx
    rcx = t217;

    // 0x140d097e7: or rcx, r8
    rcx = t218;

    // 0x140d097ea: sete dl
    rdx = t219;

    // 0x140d097f7: mov r9, r10
    r9 = v10983;

    // 0x140d097fa: xor r9, r8
    r9 = t220;

    // 0x140d097fd: imul r9, r8
    r9 = t221;

    // 0x140d09801: mov rdi, r9
    rdi = v11717;

    // 0x140d09804: shr rdi, 0x3c
    rdi = t222;

    // 0x140d09808: mov rbx, r9
    rbx = v11717;

    // 0x140d0980d: shr rbx, cl
    rbx = t223;

    // 0x140d09810: mov ecx, edi
    rcx = t224;

    // 0x140d09812: shr rbx, cl
    rbx = t225;

    // 0x140d09815: xor rbx, r9
    rbx = t226;

    // 0x140d09818: imul rbx, r8
    rbx = t227;

    // 0x140d0981c: xor rbx, rax
    rbx = t228;

    // 0x140d09831: sete al
    rax = t229;

    // 0x140d09834: and eax, edx
    rax = t230;

    // 0x140d0983d: imul r13, rax
    r13 = t231;

    // 0x140d09844: mov rcx, r12
    rcx = v10877;

    // 0x140d09853: sub rbx, r13
    rbx = t232;

    // 0x140d09856: imul rbx, rax
    rbx = v11819;

    // 0x140d0985a: mov r15, rax
    r15 = v11810;

    // 0x140d09861: mov rax, qword ptr [rbp - 0x78]
    rax = v9833;

    // 0x140d09865: or rax, qword ptr [rbp - 0x80]
    rax = t233;

    // 0x140d09869: sete al
    rax = t234;

    // 0x140d0986c: and cl, al
    rcx = t235;

    // 0x140d0986e: movzx eax, cl
    rax = t236;

    // 0x140d09871: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9951;

    // 0x140d09875: and edx, eax
    rdx = t237;

    // 0x140d09881: imul r10, r14
    r10 = t238;

    // 0x140d09885: mov r9, qword ptr [rbp - 0x90]
    r9 = v9550;

    // 0x140d0988c: sub r14, r9
    r14 = t239;

    // 0x140d0988f: imul r15, r14
    r15 = v11884;

    // 0x140d09893: lea rax, [r15 + r9]
    rax = t240;

    // 0x140d0989b: sub r10, rax
    r10 = t241;

    // 0x140d0989e: imul r10, rdx
    r10 = t242;

    // 0x140d098a2: add r15, r10
    r15 = t243;

    // 0x140d098a5: sub r14, r15
    r14 = t244;

    // 0x140d098ac: neg r15
    r15 = t245;

    // 0x140d098b3: sub r15, r9
    r15 = t246;

    // 0x140d098c0: xor r9, r12
    r9 = t247;

    // 0x140d098c3: imul r9, r12
    r9 = t248;

    // 0x140d098c7: mov rsi, r9
    rsi = v11984;

    // 0x140d098ca: shr rsi, 0x3c
    rsi = t249;

    // 0x140d098ce: mov rax, r9
    rax = v11984;

    // 0x140d098d4: shr rax, cl
    rax = t250;

    // 0x140d098d7: mov ecx, esi
    rcx = t251;

    // 0x140d098d9: shr rax, cl
    rax = t252;

    // 0x140d098dc: xor rax, r9
    rax = t253;

    // 0x140d098df: imul rax, r12
    rax = t254;

    // 0x140d098e3: xor rax, qword ptr [rbp - 0x98]
    rax = t255;

    // 0x140d098ea: add rbx, r13
    rbx = t256;

    // 0x140d098f7: mov r8, qword ptr [rbp - 0xd0]
    r8 = v10916;

    // 0x140d09901: add rcx, rax
    rcx = t257;

    // 0x140d09908: sub rax, rbx
    rax = t258;

    // 0x140d09915: add r13, rax
    r13 = t259;

    // 0x140d09918: imul r13, rdx
    r13 = t260;

    // 0x140d0991c: add r13, rbx
    r13 = t261;

    // 0x140d09929: mov r9, qword ptr [rbp - 8]
    r9 = v9979;

    // 0x140d0992d: xor r9, rax
    r9 = t262;

    // 0x140d09930: imul r9, rax
    r9 = t263;

    // 0x140d09934: mov rsi, r9
    rsi = v12116;

    // 0x140d09937: shr rsi, 0x3c
    rsi = t264;

    // 0x140d0993b: mov r11, r9
    r11 = v12116;

    // 0x140d0993e: mov cl, byte ptr [rbp - 0x30]
    rcx = t265;

    // 0x140d09941: shr r11, cl
    r11 = t266;

    // 0x140d09944: mov ecx, esi
    rcx = t267;

    // 0x140d09946: shr r11, cl
    r11 = t268;

    // 0x140d09949: xor r11, r9
    r11 = t269;

    // 0x140d0994c: imul r11, rax
    r11 = t270;

    // 0x140d09950: xor r11, qword ptr [rbp - 0x28]
    r11 = t271;

    // 0x140d0995e: sub rsi, r13
    rsi = t272;

    // 0x140d09961: mov r14, qword ptr [rbp - 0x48]
    r14 = v10767;

    // 0x140d09973: add rdi, r11
    rdi = t273;

    // 0x140d09976: sub r11, r13
    r11 = t274;

    // 0x140d09979: sub r11, rsi
    r11 = v12194;

    // 0x140d09986: add r9, r11
    r9 = t275;

    // 0x140d09993: mov r12, qword ptr [rbp - 0x58]
    r12 = v10357;

    // 0x140d0999e: mov rax, r12
    rax = v12231;

    // 0x140d099a5: mov rbx, r12
    rbx = v12231;

    // 0x140d099a8: mov cl, byte ptr [rbp - 0x40]
    rcx = t276;

    // 0x140d099ca: add rcx, r13
    rcx = v12097;

    // 0x140d099d7: sub rax, rcx
    rax = t277;

    // 0x140d099da: mov r11, r8
    r11 = v12046;

    // 0x140d099dd: add rcx, r8
    rcx = t278;

    // 0x140d099e0: mov r12, rdx
    r12 = v11869;

    // 0x140d099e7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12056;

    // 0x140d099eb: imul rdx, r12
    rdx = t279;

    // 0x140d09a07: sub r11, rdx
    r11 = t280;

    // 0x140d09a0a: add rdi, r11
    rdi = t281;

    // 0x140d09a11: add r11, rbx
    r11 = t282;

    // 0x140d09a1b: sub rbx, r13
    rbx = t283;

    // 0x140d09a1e: sub rbx, rsi
    rbx = v12413;

    // 0x140d09a21: sub rbx, r9
    rbx = v12421;

    // 0x140d09a24: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v10726;

    // 0x140d09a2f: sub rbx, rax
    rbx = v12429;

    // 0x140d09a3c: add rsi, rbx
    rsi = t284;

    // 0x140d09a3f: add rcx, rax
    rcx = v12308;

    // 0x140d09a42: mov r9, qword ptr [rbp - 0xb8]
    r9 = v10706;

    // 0x140d09a4d: add rcx, rsi
    rcx = v12461;

    // 0x140d09a5a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v11188;

    // 0x140d09a6b: add r10, qword ptr [rbp - 0x80]
    r10 = t285;

    // 0x140d09a6f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11929;

    // 0x140d09a77: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11948;

    // 0x140d09a7b: sub rdx, rsi
    rdx = v12516;

    // 0x140d09a7e: add r15, rax
    r15 = t286;

    // 0x140d09a81: sub r15, rsi
    r15 = v12526;

    // 0x140d09a84: add r10, rsi
    r10 = v12502;

    // 0x140d09a87: mov rsi, rdx
    rsi = v12518;

    // 0x140d09a8a: mov r11, qword ptr [rbp - 0x20]
    r11 = v10337;

    // 0x140d09a92: sub r15, rsi
    r15 = v12534;

    // 0x140d09a95: sub rdx, rsi
    rdx = v12518;

    // 0x140d09a98: add r10, rsi
    r10 = v12542;

    // 0x140d09aa5: add r15, rsi
    r15 = t287;

    // 0x140d09aac: sub rdx, r15
    rdx = v12566;

    // 0x140d09aaf: add r10, r15
    r10 = v12574;

    // 0x140d09ab6: add r10, rdx
    r10 = v12604;

    // 0x140d09ac3: add rdx, rcx
    rdx = t288;

    // 0x140d09ac6: add rdx, 0x7452a
    rdx = t289;

    // 0x140d09ad4: mov r13, qword ptr [rbp - 0x60]
    r13 = v8512;

    // 0x140d09aea: mov r15, r8
    r15 = v12485;

    // 0x140d09af0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10929;

    // 0x140d09af7: sub rsi, rdx
    rsi = t290;

    // 0x140d09b04: add rcx, rsi
    rcx = t291;

    // 0x140d09b07: mov rsi, r12
    rsi = v12316;

    // 0x140d09b0a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11810;

    // 0x140d09b0e: or rsi, rdi
    rsi = t292;

    // 0x140d09b18: imul rcx, rsi
    rcx = t293;

    // 0x140d09b29: lea r9, [rdx + rcx]
    r9 = t294;

    // 0x140d09b2d: sub r8, r9
    r8 = t295;

    // 0x140d09b3a: add r10, r8
    r10 = t296;

    // 0x140d09b4b: imul r8, rdx
    r8 = t297;

    // 0x140d09b4f: add rcx, r10
    rcx = v12730;

    // 0x140d09b52: sub r8, rcx
    r8 = t298;

    // 0x140d09b55: neg rcx
    rcx = t299;

    // 0x140d09b58: mov rbx, rcx
    rbx = v12789;

    // 0x140d09b5b: sub rbx, rdx
    rbx = t300;

    // 0x140d09b5e: add rbx, qword ptr [rbp - 0xd8]
    rbx = t301;

    // 0x140d09b65: add r10, r9
    r10 = v12743;

    // 0x140d09b6c: sub rbx, r8
    rbx = v12807;

    // 0x140d09b6f: sub rcx, r8
    rcx = v12789;

    // 0x140d09b72: add r10, r8
    r10 = v12815;

    // 0x140d09b75: mov r14, qword ptr [rbp - 0xc0]
    r14 = v10726;

    // 0x140d09b80: sub rcx, rbx
    rcx = v12835;

    // 0x140d09b83: add r10, rbx
    r10 = v12843;

    // 0x140d09b86: mov r11, qword ptr [rbp - 0xb8]
    r11 = v10706;

    // 0x140d09b91: add r10, rcx
    r10 = v12865;

    // 0x140d09b98: mov r12, r13
    r12 = v12653;

    // 0x140d09bb5: mov r15, qword ptr [rbp - 0x88]
    r15 = v11784;

    // 0x140d09bbc: mov rcx, r15
    rcx = v12919;

    // 0x140d09bbf: mov rdx, rdi
    rdx = v12710;

    // 0x140d09bc2: or rcx, rdi
    rcx = t302;

    // 0x140d09bc5: xor r10, qword ptr [rbp - 0x50]
    r10 = t303;

    // 0x140d09bd3: imul rsi, r10
    rsi = t304;

    // 0x140d09bdb: sub r10, qword ptr [rbp - 0x10]
    r10 = t305;

    // 0x140d09bdf: imul r10, rdi
    r10 = v12956;

    // 0x140d09bed: imul r13, r15
    r13 = t306;

    // 0x140d09bfb: add rdi, r13
    rdi = t307;

    // 0x140d09bfe: imul rdi, rdx
    rdi = v12976;

    // 0x140d09c06: or rdx, r14
    rdx = v12923;

    // 0x140d09c09: mov rsi, r14
    rsi = v12851;

    // 0x140d09c0c: or rdx, r15
    rdx = t308;

    // 0x140d09c0f: mov r8, qword ptr [rbp - 0x58]
    r8 = v10357;

    // 0x140d09c13: mov r9, qword ptr [rbp - 0xe8]
    r9 = v11090;

    // 0x140d09c1d: or rdx, r11
    rdx = v13008;

    // 0x140d09c20: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v10782;

    // 0x140d09c27: or rdx, rdi
    rdx = v13027;

    // 0x140d09c2a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11869;

    // 0x140d09c2e: or rdx, rbx
    rdx = t309;

    // 0x140d09c31: imul rdx, r8
    rdx = t310;

    // 0x140d09c35: add rdx, r9
    rdx = t311;

    // 0x140d09c47: mov r8, qword ptr [rbp - 8]
    r8 = v9979;

    // 0x140d09c4b: imul rdx, r8
    rdx = t312;

    // 0x140d09c4f: mov r14, qword ptr [rbp - 0xf0]
    r14 = v11017;

    // 0x140d09c56: sub r8, r14
    r8 = t313;

    // 0x140d09c59: imul rcx, r8
    rcx = t314;

    // 0x140d09c5d: lea r9, [rcx + r14]
    r9 = t315;

    // 0x140d09c61: sub rdx, r9
    rdx = t316;

    // 0x140d09c64: imul rdx, rbx
    rdx = t317;

    // 0x140d09c68: sub r8, rcx
    r8 = t318;

    // 0x140d09c6b: sub r8, rdx
    r8 = t319;

    // 0x140d09c71: sub rax, rcx
    rax = t320;

    // 0x140d09c74: add r9, rdx
    r9 = t321;

    // 0x140d09c77: sub rax, rdx
    rax = t322;

    // 0x140d09c7a: mov rcx, r8
    rcx = v13119;

    // 0x140d09c81: mov rbx, rdi
    rbx = v13034;

    // 0x140d09c84: sub rax, rcx
    rax = v13151;

    // 0x140d09c91: add rax, rdx
    rax = t323;

    // 0x140d09c94: add r9, rcx
    r9 = v13143;

    // 0x140d09c97: sub r8, rcx
    r8 = v13119;

    // 0x140d09c9e: add r9, rax
    r9 = v13185;

    // 0x140d09ca1: sub r8, rax
    r8 = v13193;

    // 0x140d09ca8: add r8, r9
    r8 = v13205;

    // 0x140d09cba: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11002;

    // 0x140d09ce1: imul rdx, r15
    rdx = t324;

    // 0x140d09ce5: mov r8, qword ptr [rbp - 0x100]
    r8 = v10955;

    // 0x140d09cec: lea r9, [rax + r8]
    r9 = v13265;

    // 0x140d09cf0: imul r15, r9
    r15 = t325;

    // 0x140d09d02: sub rax, r15
    rax = t326;

    // 0x140d09d05: add rcx, rax
    rcx = v13289;

    // 0x140d09d08: imul rcx, qword ptr [rbp - 0x90]
    rcx = t327;

    // 0x140d09d1e: add rdi, rax
    rdi = v13289;

    // 0x140d09d21: add r15, rcx
    r15 = t328;

    // 0x140d09d24: sub rdi, rcx
    rdi = t329;

    // 0x140d09d35: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11188;

    // 0x140d09d66: mov r8, qword ptr [rbp - 0x50]
    r8 = v10970;

    // 0x140d09d6a: xor rcx, r8
    rcx = t330;

    // 0x140d09d6d: xor rax, r8
    rax = t331;

    // 0x140d09d70: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10337;

    // 0x140d09d74: mov r8, qword ptr [rbp - 0x30]
    r8 = v12375;

    // 0x140d09d80: mov r11, qword ptr [rbp - 0x98]
    r11 = v12394;

    // 0x140d09d87: sub r11, r8
    r11 = v13418;

    // 0x140d09d94: add r8, r11
    r8 = t332;

    // 0x140d09d9b: mov r8, qword ptr [rbp - 0x10]
    r8 = v10985;

    // 0x140d09d9f: add r8, r10
    r8 = t333;

    // 0x140d09da2: mov r12, qword ptr [rbp - 0x28]
    r12 = v12941;

    // 0x140d09da6: sub r12, r8
    r12 = t334;

    // 0x140d09dad: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11869;

    // 0x140d09db1: imul r12, rbx
    r12 = t335;

    // 0x140d09db5: sub r13, qword ptr [rbp - 0x40]
    r13 = t336;

    // 0x140d09dc3: add r11, r13
    r11 = t337;

    // 0x140d09dc6: imul r11, rbx
    r11 = t338;

    // 0x140d09dce: sub rcx, r8
    rcx = t339;

    // 0x140d09dd1: sub rcx, r12
    rcx = t340;

    // 0x140d09dd4: mov r8, qword ptr [rbp - 0x48]
    r8 = v10767;

    // 0x140d09ddc: sub r13, r11
    r13 = t341;

    // 0x140d09de9: add r14, r13
    r14 = t342;

    // 0x140d09df0: add r10, r12
    r10 = t343;

    // 0x140d09df7: add r10, rcx
    r10 = v13563;

    // 0x140d09dfa: neg r10
    r10 = t344;

    // 0x140d09dfd: mov r8, r10
    r8 = v13590;

    // 0x140d09e04: sub r13, r14
    r13 = v13541;

    // 0x140d09e11: add r11, r13
    r11 = t345;

    // 0x140d09e1c: sub r13, r11
    r13 = v13604;

    // 0x140d09e29: add r11, r13
    r11 = t346;

    // 0x140d09e2c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10726;

    // 0x140d09e37: sub r13, r11
    r13 = v13637;

    // 0x140d09e44: add rbx, r13
    rbx = t347;

    // 0x140d09e47: sub rax, qword ptr [rbp - 0x10]
    rax = t348;

    // 0x140d09e4b: sub rax, r12
    rax = t349;

    // 0x140d09e4e: sub rax, rcx
    rax = v13687;

    // 0x140d09e51: sub rax, r8
    rax = v13695;

    // 0x140d09e58: sub r10, r8
    r10 = v13590;

    // 0x140d09e5b: sub r10, rax
    r10 = v13715;

    // 0x140d09e5e: mov r13, qword ptr [rbp - 0xb8]
    r13 = v10706;

    // 0x140d09e69: mov r12, qword ptr [rbp - 8]
    r12 = v13430;

    // 0x140d09e79: or r13, rsi
    r13 = v13655;

    // 0x140d09e7c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v13248;

    // 0x140d09e80: add rsi, r15
    rsi = t350;

    // 0x140d09e83: sub r9, r15
    r9 = t351;

    // 0x140d09e86: add rsi, rdi
    rsi = v13767;

    // 0x140d09e89: sub r9, rdi
    r9 = v13775;

    // 0x140d09e90: add r9, rsi
    r9 = v13783;

    // 0x140d09e93: mov r12, qword ptr [rbp - 0x60]
    r12 = v8512;

    // 0x140d09e9f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10901;

    // 0x140d09eae: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13451;

    // 0x140d09eb2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13482;

    // 0x140d09eb6: add rsi, rdi
    rsi = t352;

    // 0x140d09eb9: add rsi, rcx
    rsi = v13841;

    // 0x140d09ebc: add rsi, r8
    rsi = v13849;

    // 0x140d09ebf: add rsi, rax
    rsi = v13857;

    // 0x140d09ec2: add r10, rsi
    r10 = v13865;

    // 0x140d09ecd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13403;

    // 0x140d09ed1: add rcx, qword ptr [rbp - 0x38]
    rcx = v12331;

    // 0x140d09edf: add rax, rcx
    rax = t353;

    // 0x140d09ee2: add rax, qword ptr [rbp - 8]
    rax = v13904;

    // 0x140d09eee: mov rax, qword ptr [rbp - 0xa8]
    rax = v12348;

    // 0x140d09efd: add rdx, qword ptr [rbp - 0x108]
    rdx = t354;

    // 0x140d09f04: add rdx, qword ptr [rbp - 0x40]
    rdx = t355;

    // 0x140d09f08: add rdx, qword ptr [rbp - 0x18]
    rdx = t356;

    // 0x140d09f0c: add rdx, r14
    rdx = v13960;

    // 0x140d09f0f: add rdx, qword ptr [rbp - 0x20]
    rdx = v13968;

    // 0x140d09f13: add rdx, r11
    rdx = v13976;

    // 0x140d09f16: add rdx, rbx
    rdx = v13984;

    // 0x140d09f23: add rax, rdx
    rax = t357;

    // 0x140d09f26: add rax, qword ptr [rbp - 0xa0]
    rax = t358;

    // 0x140d09f34: pop rbp
    rbp = v9388;

    // 0x14040a81e: mov rsp, r12
    rsp = v13811;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12616;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12879;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13056;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13225;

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
    rax = v13803;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13824;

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
    rdx = v13873;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140237c4c: lea rbp, [rsp + 0x80]
    rbp = 0x7fff001fefe0;

    // 0x140237c54: mov rsi, rdx
    rsi = v14100;

    // 0x140237c57: mov rax, rcx
    rax = v14044;

    // 0x140237c64: mov r10, rdx
    r10 = v14100;

    // 0x140237c67: imul r10, r9
    r10 = t359;

    // 0x140237c6b: mov rdx, r10
    rdx = v14164;

    // 0x140237c6e: shr rdx, 0x20
    rdx = t360;

    // 0x140237c72: mov rcx, r10
    rcx = v14164;

    // 0x140237c75: shr rcx, 0x3c
    rcx = t361;

    // 0x140237c79: shr rdx, cl
    rdx = t362;

    // 0x140237c7c: xor rdx, r10
    rdx = t363;

    // 0x140237c7f: imul rdx, r9
    rdx = t364;

    // 0x140237c83: xor rdx, rsi
    rdx = t365;

    // 0x140237c90: imul rcx, rdx
    rcx = t366;

    // 0x140237c9b: sub r9, rcx
    r9 = t367;

    // 0x140237cac: imul rcx, rdx
    rcx = t368;

    // 0x140237cb7: sub r9, rcx
    r9 = t369;

    // 0x140237cc8: imul rcx, rdx
    rcx = t370;

    // 0x140237cd6: xor r9, rcx
    r9 = t371;

    // 0x140237ce7: imul rcx, rdx
    rcx = t372;

    // 0x140237cf5: xor r9, rcx
    r9 = t373;

    // 0x140237cfc: imul ecx, edx, 0x80677bf3
    rcx = t374;

    // 0x140237d02: xor ecx, 0x49478de9
    rcx = t375;

    // 0x140237d15: imul rcx, rdx
    rcx = t376;

    // 0x140237d23: xor r9, rcx
    r9 = t377;

    // 0x140237d34: imul rcx, rdx
    rcx = t378;

    // 0x140237d42: xor rdx, rcx
    rdx = t379;

    // 0x140237d56: mov dl, byte ptr [rbp + 6]
    rdx = t380;

    // 0x140237d59: mov rcx, qword ptr [rbp - 8]
    rcx = v14158;

    // 0x140237d5d: mov r8, qword ptr [rbp - 0x28]
    r8 = v14273;

    // 0x140237d61: xor r8, rsi
    r8 = t381;

    // 0x140237d64: mov rax, qword ptr [rbp - 0x48]
    rax = v14246;

    // 0x140237d68: call rax
    rsp = 0x7fff001fef58;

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
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140490265: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429df6c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429df6d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14134aa54: push rbp
    *(uint8_t*)0x7fff001fee37 = t438;
    *(uint8_t*)0x7fff001fee36 = t439;
    *(uint8_t*)0x7fff001fee35 = t440;
    *(uint8_t*)0x7fff001fee34 = t441;
    *(uint8_t*)0x7fff001fee33 = t442;
    *(uint8_t*)0x7fff001fee32 = t443;
    *(uint8_t*)0x7fff001fee31 = t444;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14134aa6f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x14134aaa9: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x14134aab6: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x14134ab2a: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2922;

    // 0x14134ab68: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2914;

    // 0x14134abc2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134abcf: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3196;

    // 0x14134abe3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe921b1fab9be90f2;

    // 0x14134ac03: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3235;

    // 0x14134acd1: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3401;

    // 0x14134aced: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcd7120bed4214ca7;

    // 0x14134acf3: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3582;

    // 0x14134ad10: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3613;

    // 0x14134ad2b: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3642;

    // 0x14134ad3e: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v3671;

    // 0x14134ad61: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v3697;

    // 0x14134ad6b: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3716;

    // 0x14134ad76: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t466;
    *(uint8_t*)0x7fff001fedb6 = t467;
    *(uint8_t*)0x7fff001fedb5 = t468;
    *(uint8_t*)0x7fff001fedb4 = t469;
    *(uint8_t*)0x7fff001fedb3 = t470;
    *(uint8_t*)0x7fff001fedb2 = t471;
    *(uint8_t*)0x7fff001fedb1 = t472;
    *(uint64_t*)0x7fff001fedb0 = v3729;

    // 0x14134ad7e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3742;

    // 0x14134ad89: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3755;

    // 0x14134ad94: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v3768;

    // 0x14134ad9f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3781;

    // 0x14134adaa: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3794;

    // 0x14134adb1: mov ecx, dword ptr [rax + 0x120]
    *(bytes<0>*)<sym> = t473;

    // 0x14134adb7: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = t442;
    *(uint8_t*)0x7fff001fedfe = t443;
    *(uint8_t*)0x7fff001fedfd = t444;
    *(uint8_t*)0x7fff001fedfc = t474;
    *(uint32_t*)0x7fff001fedfc = v3807;

    // 0x14134adc1: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t475;
    *(uint8_t*)0x7fff001fecb6 = t476;
    *(uint8_t*)0x7fff001fecb5 = t477;
    *(uint8_t*)0x7fff001fecb4 = t478;
    *(uint8_t*)0x7fff001fecb3 = t479;
    *(uint8_t*)0x7fff001fecb2 = t480;
    *(uint8_t*)0x7fff001fecb1 = t481;
    *(uint64_t*)0x7fff001fecb0 = v3817;

    // 0x14134adf4: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3832;

    // 0x14134adfe: cmp rcx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134ae07: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3847;

    // 0x14134ae48: cmp rcx, r14
    *(bytes<0>*)<sym> = v3971;

    // 0x14134aed4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134aedb: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4158;

    // 0x14134aef2: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v4012;

    // 0x14134af1f: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v4118;

    // 0x14134af2d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134af7b: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134af86: mov dword ptr [rbp - 0xdc], eax
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x14134af91: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4367;

    // 0x14134afc2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4422;

    // 0x14134afc6: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4413;

    // 0x14134affc: cmp r8, r14
    *(bytes<0>*)<sym> = v4500;

    // 0x14134b095: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134b09b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4691;

    // 0x14134b0d7: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4672;

    // 0x14134b0e5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134b12e: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134b139: mov dword ptr [rbp - 0xd8], edx
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x14134b144: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4891;

    // 0x14134b14f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4909;

    // 0x14134b159: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4927;

    // 0x14134b179: cmp rsi, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134b218: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe957e447a492f5de;

    // 0x14134b258: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5148;

    // 0x14134b268: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7ff277e8108f6594;

    // 0x14134b29b: mov dword ptr [rbp - 0xd4], r11d
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x14134b2b6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x836a58f88b2e7582;

    // 0x14134b2c1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5355;

    // 0x14134b2f6: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5407;

    // 0x14134b313: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v4525;

    // 0x14134b32d: cmp ax, si
    *(bytes<0>*)<sym> = 0xfc01;

    // 0x14134b345: cmp di, r8w
    *(bytes<0>*)<sym> = 0xfc01;

    // 0x14134b3a8: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xfffffff800a00000;

    // 0x14134b3cd: cmp rcx, r15
    *(bytes<0>*)<sym> = v5430;

    // 0x14134b3d6: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xfffffff800000028;

    // 0x14134b3e8: cmp rax, 0x28
    *(bytes<0>*)<sym> = 0x7ffffffd8;

    // 0x14134b40f: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v5381;

    // 0x14134b42c: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x2c;

    // 0x14134b47c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5984;

    // 0x14134b48b: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x7e;
    *(uint8_t*)0x7fff001fecf6 = 0xad;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x3b;
    *(uint8_t*)0x7fff001fecf3 = 0xf;
    *(uint8_t*)0x7fff001fecf2 = 0x9;
    *(uint8_t*)0x7fff001fecf1 = 0x6d;
    *(uint64_t*)0x7fff001fecf0 = v6014;

    // 0x14134b4c7: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6087;

    // 0x14134b52b: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v6194;

    // 0x14134b585: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v6301;

    // 0x14134b611: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6467;

    // 0x14134b623: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6488;

    // 0x14134b64c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa622aef575ed627a;

    // 0x14134b699: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9022dd799759b4e7;

    // 0x14134b6e1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x25c114061efb03a1;

    // 0x14134b6f2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6716;

    // 0x14134b703: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6740;

    // 0x14134b73d: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6815;

    // 0x14134b7ab: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6936;

    // 0x14134b7fb: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7042;

    // 0x14134b809: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x8e;
    *(uint8_t*)0x7fff001fed1e = 0x7f;
    *(uint8_t*)0x7fff001fed1d = 0xfa;
    *(uint8_t*)0x7fff001fed1c = 0x38;
    *(uint8_t*)0x7fff001fed1b = 0x71;
    *(uint8_t*)0x7fff001fed1a = 0x81;
    *(uint8_t*)0x7fff001fed19 = 0x8b;
    *(uint64_t*)0x7fff001fed18 = v7064;

    // 0x14134b81a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7093;

    // 0x14134b82b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7115;

    // 0x14134b84b: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v7158;

    // 0x14134b856: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t482;
    *(uint8_t*)0x7fff001fed26 = t483;
    *(uint8_t*)0x7fff001fed25 = t484;
    *(uint8_t*)0x7fff001fed24 = t485;
    *(uint8_t*)0x7fff001fed23 = t486;
    *(uint8_t*)0x7fff001fed22 = t487;
    *(uint8_t*)0x7fff001fed21 = t488;
    *(uint64_t*)0x7fff001fed20 = v7180;

    // 0x14134b8d5: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7312;

    // 0x14134b91a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7381;

    // 0x14134b932: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v7411;

    // 0x14134b971: cmp cx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134b983: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14134b9a6: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134b9af: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134b9ed: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134b9fd: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134ba2e: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t442;
    *(uint8_t*)0x7fff001fee12 = t443;
    *(uint8_t*)0x7fff001fee11 = t444;
    *(uint32_t*)0x7fff001fee10 = v3807;

    // 0x14134ba42: imul eax, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x14134ba48: shr r11d, 0x1e
    *(bytes<0>*)<sym> = t490;

    // 0x14134ba4e: shr edi, 0x14
    *(bytes<0>*)<sym> = t491;

    // 0x14134ba56: shr eax, 0xa
    *(bytes<0>*)<sym> = t492;

    // 0x14134ba5e: and eax, r15d
    *(bytes<0>*)<sym> = t493;

    // 0x14134ba61: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t494;
    *(uint8_t*)0x7fff001fee1a = t495;
    *(uint8_t*)0x7fff001fee19 = t496;
    *(uint32_t*)0x7fff001fee18 = v7879;

    // 0x14134ba66: cmp r14w, ax
    *(bytes<0>*)<sym> = t497;

    // 0x14134ba6e: add ecx, esi
    *(bytes<0>*)<sym> = t498;

    // 0x14134ba74: and eax, r15d
    *(bytes<0>*)<sym> = t499;

    // 0x14134ba7a: cmp word ptr [rbp - 0x88], ax
    *(bytes<0>*)<sym> = t500;

    // 0x14134ba87: test ecx, 0x3ff
    *(bytes<0>*)<sym> = t499;

    // 0x14134ba90: mov r12d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x14134ba93: and r12d, esi
    *(bytes<0>*)<sym> = t502;

    // 0x14134ba96: or r12d, r14d
    *(bytes<0>*)<sym> = t503;

    // 0x14134ba9c: add r9d, r12d
    *(bytes<0>*)<sym> = t504;

    // 0x14134ba9f: and r15d, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x14134baa2: cmp r8w, r15w
    *(bytes<0>*)<sym> = t506;

    // 0x14134bab0: add r12d, edi
    *(bytes<0>*)<sym> = t507;

    // 0x14134bab3: test r12d, 0x3ff
    *(bytes<0>*)<sym> = t508;

    // 0x14134bac3: shl edx, 0xa
    *(bytes<0>*)<sym> = t509;

    // 0x14134bac6: add edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t510;

    // 0x14134bace: and edx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x14134bad0: shl r9d, 0x14
    *(bytes<0>*)<sym> = t512;

    // 0x14134bad4: or edx, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x14134badc: and edx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x14134bae4: movzx eax, r10b
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x14134bae8: mov r11d, r10d
    *(bytes<0>*)<sym> = t517;

    // 0x14134baeb: shl eax, 0x1e
    *(bytes<0>*)<sym> = t518;

    // 0x14134baee: or edx, eax
    *(bytes<0>*)<sym> = t519;

    // 0x14134bb18: mov ecx, edi
    *(bytes<0>*)<sym> = t520;

    // 0x14134bb44: mov ecx, edi
    *(bytes<0>*)<sym> = t521;

    // 0x14134bb7b: mov ecx, edi
    *(bytes<0>*)<sym> = t522;

    // 0x14134bbc5: mov ecx, edi
    *(bytes<0>*)<sym> = t523;

    // 0x14134bbef: shr edi, 0x1f
    *(bytes<0>*)<sym> = t524;

    // 0x14134bc11: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v8514;

    // 0x14134bc1c: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v8527;

    // 0x14134bc28: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8540;

    // 0x14134bc34: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8553;

    // 0x14134bc47: movzx eax, bl
    *(bytes<0>*)<sym> = t532;

    // 0x14134bc4a: imul eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t533;

    // 0x14134bc8b: mov qword ptr [r12 + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v8657;

    // 0x14134bcf4: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8729;

    // 0x14134bcf9: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8748;

    // 0x14134bd86: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v8896;

    // 0x14134bdb9: cmp rsi, rax
    *(bytes<0>*)<sym> = v8917;

    // 0x14134bdbf: cmp rcx, rax
    *(bytes<0>*)<sym> = v8946;

    // 0x14134bdfa: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t534;
    *(uint8_t*)0x7fff001fefb6 = t535;
    *(uint8_t*)0x7fff001fefb5 = t536;
    *(uint8_t*)0x7fff001fefb4 = t537;
    *(uint8_t*)0x7fff001fefb3 = t538;
    *(uint8_t*)0x7fff001fefb2 = t539;
    *(uint8_t*)0x7fff001fefb1 = t540;
    *(uint64_t*)0x7fff001fefb0 = v9024;

    // 0x14134bee3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9285;

    // 0x140d09047: push rbp
    *(uint8_t*)0x7fff001fee37 = t541;
    *(uint8_t*)0x7fff001fee36 = t542;
    *(uint8_t*)0x7fff001fee35 = t543;
    *(uint8_t*)0x7fff001fee34 = t544;
    *(uint8_t*)0x7fff001fee33 = t545;
    *(uint8_t*)0x7fff001fee32 = t546;
    *(uint8_t*)0x7fff001fee31 = t547;
    *(uint64_t*)0x7fff001fee30 = v9388;

    // 0x140d0906c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x61c7be4515b9c9cd;

    // 0x140d0907f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x61c7be4515b9c9ce;

    // 0x140d09085: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9455;

    // 0x140d09097: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t548;
    *(uint8_t*)0x7fff001fed86 = t549;
    *(uint8_t*)0x7fff001fed85 = t550;
    *(uint8_t*)0x7fff001fed84 = t551;
    *(uint8_t*)0x7fff001fed83 = t552;
    *(uint8_t*)0x7fff001fed82 = t553;
    *(uint8_t*)0x7fff001fed81 = t554;
    *(uint64_t*)0x7fff001fed80 = v9478;

    // 0x140d090aa: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeb7227bf646a4366;

    // 0x140d090c4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd37d4baec3afff72;

    // 0x140d090ca: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v9533;

    // 0x140d09103: mov ecx, eax
    *(bytes<0>*)<sym> = t555;

    // 0x140d09112: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v8512;

    // 0x140d09130: mov ecx, eax
    *(bytes<0>*)<sym> = t556;

    // 0x140d09155: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t557;
    *(uint8_t*)0x7fff001fedb6 = t558;
    *(uint8_t*)0x7fff001fedb5 = t559;
    *(uint8_t*)0x7fff001fedb4 = t560;
    *(uint8_t*)0x7fff001fedb3 = t561;
    *(uint8_t*)0x7fff001fedb2 = t562;
    *(uint8_t*)0x7fff001fedb1 = t563;
    *(uint64_t*)0x7fff001fedb0 = v9704;

    // 0x140d0915c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9722;

    // 0x140d0916a: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t564;
    *(uint8_t*)0x7fff001feda6 = t565;
    *(uint8_t*)0x7fff001feda5 = t566;
    *(uint8_t*)0x7fff001feda4 = t567;
    *(uint8_t*)0x7fff001feda3 = t568;
    *(uint8_t*)0x7fff001feda2 = t569;
    *(uint8_t*)0x7fff001feda1 = t570;
    *(uint64_t*)0x7fff001feda0 = v9550;

    // 0x140d0918f: mov ecx, eax
    *(bytes<0>*)<sym> = t571;

    // 0x140d0919b: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t572;
    *(uint8_t*)0x7fff001fed9e = t573;
    *(uint8_t*)0x7fff001fed9d = t574;
    *(uint8_t*)0x7fff001fed9c = t575;
    *(uint8_t*)0x7fff001fed9b = t576;
    *(uint8_t*)0x7fff001fed9a = t577;
    *(uint8_t*)0x7fff001fed99 = t578;
    *(uint64_t*)0x7fff001fed98 = v9673;

    // 0x140d091b4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t579;
    *(uint8_t*)0x7fff001fedbe = t580;
    *(uint8_t*)0x7fff001fedbd = t581;
    *(uint8_t*)0x7fff001fedbc = t582;
    *(uint8_t*)0x7fff001fedbb = t583;
    *(uint8_t*)0x7fff001fedba = t584;
    *(uint8_t*)0x7fff001fedb9 = t585;
    *(uint64_t*)0x7fff001fedb8 = v9833;

    // 0x140d091bb: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9851;

    // 0x140d091e3: mov ecx, eax
    *(bytes<0>*)<sym> = t586;

    // 0x140d09200: cmp r8, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x140d09206: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9951;

    // 0x140d0920d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v9964;

    // 0x140d09242: mov ecx, edx
    *(bytes<0>*)<sym> = t588;

    // 0x140d09271: mov ecx, edx
    *(bytes<0>*)<sym> = t589;

    // 0x140d0929a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t590;
    *(uint8_t*)0x7fff001fee2e = t591;
    *(uint8_t*)0x7fff001fee2d = t592;
    *(uint8_t*)0x7fff001fee2c = t593;
    *(uint8_t*)0x7fff001fee2b = t594;
    *(uint8_t*)0x7fff001fee2a = t595;
    *(uint8_t*)0x7fff001fee29 = t596;
    *(uint64_t*)0x7fff001fee28 = v9979;

    // 0x140d092b8: mov ecx, edx
    *(bytes<0>*)<sym> = t597;

    // 0x140d092c7: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t598;
    *(uint8_t*)0x7fff001fee0e = t599;
    *(uint8_t*)0x7fff001fee0d = t600;
    *(uint8_t*)0x7fff001fee0c = t601;
    *(uint8_t*)0x7fff001fee0b = t602;
    *(uint8_t*)0x7fff001fee0a = t603;
    *(uint8_t*)0x7fff001fee09 = t604;
    *(uint64_t*)0x7fff001fee08 = v10104;

    // 0x140d092db: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v9512;

    // 0x140d0930c: mov ecx, eax
    *(bytes<0>*)<sym> = t605;

    // 0x140d09328: cmp r12, rax
    *(bytes<0>*)<sym> = t606;

    // 0x140d09339: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10337;

    // 0x140d093d0: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v10357;

    // 0x140d09401: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v10493;

    // 0x140d09466: cmp r12, rax
    *(bytes<0>*)<sym> = 0x61fd97d58fe746fb;

    // 0x140d0947a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10706;

    // 0x140d09484: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10726;

    // 0x140d0949e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10767;

    // 0x140d094a9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10782;

    // 0x140d09525: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t607;
    *(uint8_t*)0x7fff001fed26 = t608;
    *(uint8_t*)0x7fff001fed25 = t609;
    *(uint8_t*)0x7fff001fed24 = t610;
    *(uint8_t*)0x7fff001fed23 = t611;
    *(uint8_t*)0x7fff001fed22 = t612;
    *(uint8_t*)0x7fff001fed21 = t613;
    *(uint64_t*)0x7fff001fed20 = v10901;

    // 0x140d0952f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x8e;
    *(uint8_t*)0x7fff001fed66 = 0x7f;
    *(uint8_t*)0x7fff001fed65 = 0xfa;
    *(uint8_t*)0x7fff001fed64 = 0x38;
    *(uint8_t*)0x7fff001fed63 = 0x71;
    *(uint8_t*)0x7fff001fed62 = 0x81;
    *(uint8_t*)0x7fff001fed61 = 0x8b;
    *(uint64_t*)0x7fff001fed60 = v10916;

    // 0x140d0953a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t614;
    *(uint8_t*)0x7fff001fed56 = t615;
    *(uint8_t*)0x7fff001fed55 = t616;
    *(uint8_t*)0x7fff001fed54 = t617;
    *(uint8_t*)0x7fff001fed53 = t618;
    *(uint8_t*)0x7fff001fed52 = t619;
    *(uint8_t*)0x7fff001fed51 = t620;
    *(uint64_t*)0x7fff001fed50 = v10929;

    // 0x140d09548: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v10942;

    // 0x140d09556: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10955;

    // 0x140d0956b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t621;
    *(uint8_t*)0x7fff001fede6 = t622;
    *(uint8_t*)0x7fff001fede5 = t623;
    *(uint8_t*)0x7fff001fede4 = t624;
    *(uint8_t*)0x7fff001fede3 = t625;
    *(uint8_t*)0x7fff001fede2 = t626;
    *(uint8_t*)0x7fff001fede1 = t627;
    *(uint64_t*)0x7fff001fede0 = v10970;

    // 0x140d0957d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t628;
    *(uint8_t*)0x7fff001fee26 = t629;
    *(uint8_t*)0x7fff001fee25 = t630;
    *(uint8_t*)0x7fff001fee24 = t631;
    *(uint8_t*)0x7fff001fee23 = t632;
    *(uint8_t*)0x7fff001fee22 = t633;
    *(uint8_t*)0x7fff001fee21 = t634;
    *(uint64_t*)0x7fff001fee20 = v10985;

    // 0x140d09590: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x8e;
    *(uint8_t*)0x7fff001fed86 = 0x7f;
    *(uint8_t*)0x7fff001fed85 = 0xfa;
    *(uint8_t*)0x7fff001fed84 = 0x38;
    *(uint8_t*)0x7fff001fed83 = 0x71;
    *(uint8_t*)0x7fff001fed82 = 0x81;
    *(uint8_t*)0x7fff001fed81 = 0x8b;
    *(uint64_t*)0x7fff001fed80 = v11002;

    // 0x140d095a5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x8e;
    *(uint8_t*)0x7fff001fed46 = 0x7f;
    *(uint8_t*)0x7fff001fed45 = 0xfa;
    *(uint8_t*)0x7fff001fed44 = 0x38;
    *(uint8_t*)0x7fff001fed43 = 0x71;
    *(uint8_t*)0x7fff001fed42 = 0x81;
    *(uint8_t*)0x7fff001fed41 = 0x8b;
    *(uint64_t*)0x7fff001fed40 = v11017;

    // 0x140d095cd: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v10843;

    // 0x140d095e8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x8e;
    *(uint8_t*)0x7fff001fed4e = 0x7f;
    *(uint8_t*)0x7fff001fed4d = 0xfa;
    *(uint8_t*)0x7fff001fed4c = 0x38;
    *(uint8_t*)0x7fff001fed4b = 0x71;
    *(uint8_t*)0x7fff001fed4a = 0x81;
    *(uint8_t*)0x7fff001fed49 = 0x8b;
    *(uint64_t*)0x7fff001fed48 = v11090;

    // 0x140d096d9: mov qword ptr [rax + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0x7c;
    *(uint64_t*)0x7fff001ff008 = v11357;

    // 0x140d096fe: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x9c;
    *(uint8_t*)0x7fff001fed6e = 0xc8;
    *(uint8_t*)0x7fff001fed6d = 0x10;
    *(uint8_t*)0x7fff001fed6c = 0xe6;
    *(uint8_t*)0x7fff001fed6b = 0x33;
    *(uint8_t*)0x7fff001fed6a = 0xc6;
    *(uint8_t*)0x7fff001fed69 = 0x18;
    *(uint64_t*)0x7fff001fed68 = v11188;

    // 0x140d09715: mov ecx, edi
    *(bytes<0>*)<sym> = t635;

    // 0x140d09744: mov ecx, edi
    *(bytes<0>*)<sym> = t636;

    // 0x140d09783: mov ecx, edi
    *(bytes<0>*)<sym> = t637;

    // 0x140d097ac: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t638;
    *(uint8_t*)0x7fff001fed5e = t639;
    *(uint8_t*)0x7fff001fed5d = t640;
    *(uint8_t*)0x7fff001fed5c = t641;
    *(uint8_t*)0x7fff001fed5b = t642;
    *(uint8_t*)0x7fff001fed5a = t643;
    *(uint8_t*)0x7fff001fed59 = t644;
    *(uint64_t*)0x7fff001fed58 = v10983;

    // 0x140d097c9: mov ecx, edi
    *(bytes<0>*)<sym> = t645;

    // 0x140d09810: mov ecx, edi
    *(bytes<0>*)<sym> = t646;

    // 0x140d09829: cmp rbx, rax
    *(bytes<0>*)<sym> = t647;

    // 0x140d09834: and eax, edx
    *(bytes<0>*)<sym> = t648;

    // 0x140d09836: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t649;
    *(uint8_t*)0x7fff001fedae = t650;
    *(uint8_t*)0x7fff001fedad = t651;
    *(uint8_t*)0x7fff001fedac = t652;
    *(uint8_t*)0x7fff001fedab = t653;
    *(uint8_t*)0x7fff001fedaa = t654;
    *(uint8_t*)0x7fff001feda9 = t655;
    *(uint64_t*)0x7fff001feda8 = v11784;

    // 0x140d0985d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11810;

    // 0x140d0986e: movzx eax, cl
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x140d09875: and edx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x140d09897: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t659;
    *(uint8_t*)0x7fff001fedb6 = t660;
    *(uint8_t*)0x7fff001fedb5 = t661;
    *(uint8_t*)0x7fff001fedb4 = t662;
    *(uint8_t*)0x7fff001fedb3 = t663;
    *(uint8_t*)0x7fff001fedb2 = t664;
    *(uint8_t*)0x7fff001fedb1 = t665;
    *(uint64_t*)0x7fff001fedb0 = v11896;

    // 0x140d098a8: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t666;
    *(uint8_t*)0x7fff001fedbe = t667;
    *(uint8_t*)0x7fff001fedbd = t668;
    *(uint8_t*)0x7fff001fedbc = t669;
    *(uint8_t*)0x7fff001fedbb = t670;
    *(uint8_t*)0x7fff001fedba = t671;
    *(uint8_t*)0x7fff001fedb9 = t672;
    *(uint64_t*)0x7fff001fedb8 = v11929;

    // 0x140d098af: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t673;
    *(uint8_t*)0x7fff001fedce = t674;
    *(uint8_t*)0x7fff001fedcd = t675;
    *(uint8_t*)0x7fff001fedcc = t676;
    *(uint8_t*)0x7fff001fedcb = t677;
    *(uint8_t*)0x7fff001fedca = t678;
    *(uint8_t*)0x7fff001fedc9 = t679;
    *(uint64_t*)0x7fff001fedc8 = v11948;

    // 0x140d098d7: mov ecx, esi
    *(bytes<0>*)<sym> = t680;

    // 0x140d09904: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t681;
    *(uint8_t*)0x7fff001fedfe = t682;
    *(uint8_t*)0x7fff001fedfd = t683;
    *(uint8_t*)0x7fff001fedfc = t684;
    *(uint8_t*)0x7fff001fedfb = t685;
    *(uint8_t*)0x7fff001fedfa = t686;
    *(uint8_t*)0x7fff001fedf9 = t687;
    *(uint64_t*)0x7fff001fedf8 = v12056;

    // 0x140d09944: mov ecx, esi
    *(bytes<0>*)<sym> = t688;

    // 0x140d099e3: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t689;
    *(uint8_t*)0x7fff001fee1e = t690;
    *(uint8_t*)0x7fff001fee1d = t691;
    *(uint8_t*)0x7fff001fee1c = t692;
    *(uint8_t*)0x7fff001fee1b = t693;
    *(uint8_t*)0x7fff001fee1a = t694;
    *(uint8_t*)0x7fff001fee19 = t695;
    *(uint64_t*)0x7fff001fee18 = v11869;

    // 0x140d099ef: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t696;
    *(uint8_t*)0x7fff001fedfe = t697;
    *(uint8_t*)0x7fff001fedfd = t698;
    *(uint8_t*)0x7fff001fedfc = t699;
    *(uint8_t*)0x7fff001fedfb = t700;
    *(uint8_t*)0x7fff001fedfa = t701;
    *(uint8_t*)0x7fff001fedf9 = t702;
    *(uint64_t*)0x7fff001fedf8 = v12331;

    // 0x140d09a00: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xf9;
    *(uint8_t*)0x7fff001fed8e = 0x5d;
    *(uint8_t*)0x7fff001fed8d = 0x28;
    *(uint8_t*)0x7fff001fed8c = 0xe;
    *(uint8_t*)0x7fff001fed8b = 0xe1;
    *(uint8_t*)0x7fff001fed8a = 0x89;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v12348;

    // 0x140d09a0d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t703;
    *(uint8_t*)0x7fff001fee06 = t704;
    *(uint8_t*)0x7fff001fee05 = t705;
    *(uint8_t*)0x7fff001fee04 = t706;
    *(uint8_t*)0x7fff001fee03 = t707;
    *(uint8_t*)0x7fff001fee02 = t708;
    *(uint8_t*)0x7fff001fee01 = t709;
    *(uint64_t*)0x7fff001fee00 = v12375;

    // 0x140d09a14: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t710;
    *(uint8_t*)0x7fff001fed9e = t711;
    *(uint8_t*)0x7fff001fed9d = t712;
    *(uint8_t*)0x7fff001fed9c = t713;
    *(uint8_t*)0x7fff001fed9b = t714;
    *(uint8_t*)0x7fff001fed9a = t715;
    *(uint8_t*)0x7fff001fed99 = t716;
    *(uint64_t*)0x7fff001fed98 = v12394;

    // 0x140d09acd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t717;
    *(uint8_t*)0x7fff001fed96 = t718;
    *(uint8_t*)0x7fff001fed95 = t719;
    *(uint8_t*)0x7fff001fed94 = t720;
    *(uint8_t*)0x7fff001fed93 = t721;
    *(uint8_t*)0x7fff001fed92 = t722;
    *(uint8_t*)0x7fff001fed91 = t723;
    *(uint64_t*)0x7fff001fed90 = v12634;

    // 0x140d09ad8: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t717;
    *(uint8_t*)0x7fff001fee46 = t718;
    *(uint8_t*)0x7fff001fee45 = t719;
    *(uint8_t*)0x7fff001fee44 = t720;
    *(uint8_t*)0x7fff001fee43 = t721;
    *(uint8_t*)0x7fff001fee42 = t722;
    *(uint8_t*)0x7fff001fee41 = t723;
    *(uint64_t*)0x7fff001fee40 = v12634;

    // 0x140d09adc: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t724;
    *(uint8_t*)0x7fff001fee4e = t725;
    *(uint8_t*)0x7fff001fee4d = t726;
    *(uint8_t*)0x7fff001fee4c = t727;
    *(uint8_t*)0x7fff001fee4b = t728;
    *(uint8_t*)0x7fff001fee4a = t729;
    *(uint8_t*)0x7fff001fee49 = t730;
    *(uint64_t*)0x7fff001fee48 = v12616;

    // 0x140d09b11: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t731;
    *(uint8_t*)0x7fff001feda6 = t732;
    *(uint8_t*)0x7fff001feda5 = t733;
    *(uint8_t*)0x7fff001feda4 = t734;
    *(uint8_t*)0x7fff001feda3 = t735;
    *(uint8_t*)0x7fff001feda2 = t736;
    *(uint8_t*)0x7fff001feda1 = t737;
    *(uint64_t*)0x7fff001feda0 = v12712;

    // 0x140d09b94: mov qword ptr [r13 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t738;
    *(uint8_t*)0x7fff001fee76 = t739;
    *(uint8_t*)0x7fff001fee75 = t740;
    *(uint8_t*)0x7fff001fee74 = t741;
    *(uint8_t*)0x7fff001fee73 = t742;
    *(uint8_t*)0x7fff001fee72 = t743;
    *(uint8_t*)0x7fff001fee71 = t744;
    *(uint64_t*)0x7fff001fee70 = v12879;

    // 0x140d09bd7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t745;
    *(uint8_t*)0x7fff001fee0e = t746;
    *(uint8_t*)0x7fff001fee0d = t747;
    *(uint8_t*)0x7fff001fee0c = t748;
    *(uint8_t*)0x7fff001fee0b = t749;
    *(uint8_t*)0x7fff001fee0a = t750;
    *(uint8_t*)0x7fff001fee09 = t751;
    *(uint64_t*)0x7fff001fee08 = v12941;

    // 0x140d09c02: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t752;
    *(uint8_t*)0x7fff001fedf6 = t753;
    *(uint8_t*)0x7fff001fedf5 = t754;
    *(uint8_t*)0x7fff001fedf4 = t755;
    *(uint8_t*)0x7fff001fedf3 = t756;
    *(uint8_t*)0x7fff001fedf2 = t757;
    *(uint8_t*)0x7fff001fedf1 = t758;
    *(uint64_t*)0x7fff001fedf0 = v12984;

    // 0x140d09c38: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t759;
    *(uint8_t*)0x7fff001fee8e = t760;
    *(uint8_t*)0x7fff001fee8d = t761;
    *(uint8_t*)0x7fff001fee8c = t762;
    *(uint8_t*)0x7fff001fee8b = t763;
    *(uint8_t*)0x7fff001fee8a = t764;
    *(uint8_t*)0x7fff001fee89 = t765;
    *(uint64_t*)0x7fff001fee88 = v13056;

    // 0x140d09cab: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t766;
    *(uint8_t*)0x7fff001fee96 = t767;
    *(uint8_t*)0x7fff001fee95 = t768;
    *(uint8_t*)0x7fff001fee94 = t769;
    *(uint8_t*)0x7fff001fee93 = t770;
    *(uint8_t*)0x7fff001fee92 = t771;
    *(uint8_t*)0x7fff001fee91 = t772;
    *(uint64_t*)0x7fff001fee90 = v13225;

    // 0x140d09cc5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x68;
    *(uint8_t*)0x7fff001fedde = 0x6b;
    *(uint8_t*)0x7fff001feddd = 0xe5;
    *(uint8_t*)0x7fff001feddc = 0xdc;
    *(uint8_t*)0x7fff001feddb = 0xec;
    *(uint8_t*)0x7fff001fedda = 0x50;
    *(uint8_t*)0x7fff001fedd9 = 0xdb;
    *(uint64_t*)0x7fff001fedd8 = v13248;

    // 0x140d09d7c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13403;

    // 0x140d09d97: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t773;
    *(uint8_t*)0x7fff001fee2e = t774;
    *(uint8_t*)0x7fff001fee2d = t775;
    *(uint8_t*)0x7fff001fee2c = t776;
    *(uint8_t*)0x7fff001fee2b = t777;
    *(uint8_t*)0x7fff001fee2a = t778;
    *(uint8_t*)0x7fff001fee29 = t779;
    *(uint64_t*)0x7fff001fee28 = v13430;

    // 0x140d09da9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t780;
    *(uint8_t*)0x7fff001fee26 = t781;
    *(uint8_t*)0x7fff001fee25 = t782;
    *(uint8_t*)0x7fff001fee24 = t783;
    *(uint8_t*)0x7fff001fee23 = t784;
    *(uint8_t*)0x7fff001fee22 = t785;
    *(uint8_t*)0x7fff001fee21 = t786;
    *(uint64_t*)0x7fff001fee20 = v13451;

    // 0x140d09dca: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t787;
    *(uint8_t*)0x7fff001fee1e = t788;
    *(uint8_t*)0x7fff001fee1d = t789;
    *(uint8_t*)0x7fff001fee1c = t790;
    *(uint8_t*)0x7fff001fee1b = t791;
    *(uint8_t*)0x7fff001fee1a = t792;
    *(uint8_t*)0x7fff001fee19 = t793;
    *(uint64_t*)0x7fff001fee18 = v13504;

    // 0x140d09df3: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t794;
    *(uint8_t*)0x7fff001fee0e = t795;
    *(uint8_t*)0x7fff001fee0d = t796;
    *(uint8_t*)0x7fff001fee0c = t797;
    *(uint8_t*)0x7fff001fee0b = t798;
    *(uint8_t*)0x7fff001fee0a = t799;
    *(uint8_t*)0x7fff001fee09 = t800;
    *(uint64_t*)0x7fff001fee08 = v13482;

    // 0x140d09e18: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13622;

    // 0x140d09e71: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13739;

    // 0x140d09e97: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t801;
    *(uint8_t*)0x7fff001fef36 = t802;
    *(uint8_t*)0x7fff001fef35 = t803;
    *(uint8_t*)0x7fff001fef34 = t804;
    *(uint8_t*)0x7fff001fef33 = t805;
    *(uint8_t*)0x7fff001fef32 = t806;
    *(uint8_t*)0x7fff001fef31 = t807;
    *(uint64_t*)0x7fff001fef30 = v13803;

    // 0x140d09ea6: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t808;
    *(uint8_t*)0x7fff001fef66 = t809;
    *(uint8_t*)0x7fff001fef65 = t810;
    *(uint8_t*)0x7fff001fef64 = t811;
    *(uint8_t*)0x7fff001fef63 = t812;
    *(uint8_t*)0x7fff001fef62 = t813;
    *(uint8_t*)0x7fff001fef61 = t814;
    *(uint64_t*)0x7fff001fef60 = v13824;

    // 0x140d09ec5: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t815;
    *(uint8_t*)0x7fff001fefb6 = t816;
    *(uint8_t*)0x7fff001fefb5 = t817;
    *(uint8_t*)0x7fff001fefb4 = t818;
    *(uint8_t*)0x7fff001fefb3 = t819;
    *(uint8_t*)0x7fff001fefb2 = t820;
    *(uint8_t*)0x7fff001fefb1 = t821;
    *(uint64_t*)0x7fff001fefb0 = v13873;

    // 0x140d09ee6: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t822;
    *(uint8_t*)0x7fff001fefde = t823;
    *(uint8_t*)0x7fff001fefdd = t824;
    *(uint8_t*)0x7fff001fefdc = t825;
    *(uint8_t*)0x7fff001fefdb = t826;
    *(uint8_t*)0x7fff001fefda = t827;
    *(uint8_t*)0x7fff001fefd9 = t828;
    *(uint64_t*)0x7fff001fefd8 = v13912;

    // 0x140d09ef5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe5 = 0x28;
    *(uint8_t*)0x7fff001fefe4 = 0xe;
    *(uint8_t*)0x7fff001fefe3 = 0xe1;
    *(uint8_t*)0x7fff001fefe2 = 0x89;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v13931;

    // 0x14040a821: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x14040a826;

    // 0x14040a82e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x14040a832;

    // 0x140237c43: push rbp
    *(uint8_t*)0x7fff001feff7 = t829;
    *(uint8_t*)0x7fff001feff6 = t830;
    *(uint8_t*)0x7fff001feff5 = t831;
    *(uint8_t*)0x7fff001feff4 = t832;
    *(uint8_t*)0x7fff001feff3 = t833;
    *(uint8_t*)0x7fff001feff2 = t834;
    *(uint8_t*)0x7fff001feff1 = t835;
    *(uint64_t*)0x7fff001feff0 = v14086;

    // 0x140237c44: push rsi
    *(uint8_t*)0x7fff001fefef = t836;
    *(uint8_t*)0x7fff001fefee = t837;
    *(uint8_t*)0x7fff001fefed = t838;
    *(uint8_t*)0x7fff001fefec = t839;
    *(uint8_t*)0x7fff001fefeb = t840;
    *(uint8_t*)0x7fff001fefea = t841;
    *(uint8_t*)0x7fff001fefe9 = t842;
    *(uint64_t*)0x7fff001fefe8 = v14064;

    // 0x140237c9e: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fef97 = t843;
    *(uint8_t*)0x7fff001fef96 = t844;
    *(uint8_t*)0x7fff001fef95 = t845;
    *(uint8_t*)0x7fff001fef94 = t846;
    *(uint8_t*)0x7fff001fef93 = t847;
    *(uint8_t*)0x7fff001fef92 = t848;
    *(uint8_t*)0x7fff001fef91 = t849;
    *(uint64_t*)0x7fff001fef90 = v14219;

    // 0x140237cba: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fef9f = t850;
    *(uint8_t*)0x7fff001fef9e = t851;
    *(uint8_t*)0x7fff001fef9d = t852;
    *(uint8_t*)0x7fff001fef9c = t853;
    *(uint8_t*)0x7fff001fef9b = t854;
    *(uint8_t*)0x7fff001fef9a = t855;
    *(uint8_t*)0x7fff001fef99 = t856;
    *(uint64_t*)0x7fff001fef98 = v14246;

    // 0x140237cd9: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fefbf = t857;
    *(uint8_t*)0x7fff001fefbe = t858;
    *(uint8_t*)0x7fff001fefbd = t859;
    *(uint8_t*)0x7fff001fefbc = t860;
    *(uint8_t*)0x7fff001fefbb = t861;
    *(uint8_t*)0x7fff001fefba = t862;
    *(uint8_t*)0x7fff001fefb9 = t863;
    *(uint64_t*)0x7fff001fefb8 = v14273;

    // 0x140237cf8: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fefb7 = t864;
    *(uint8_t*)0x7fff001fefb6 = t865;
    *(uint8_t*)0x7fff001fefb5 = t866;
    *(uint8_t*)0x7fff001fefb4 = t867;
    *(uint8_t*)0x7fff001fefb3 = t868;
    *(uint8_t*)0x7fff001fefb2 = t869;
    *(uint8_t*)0x7fff001fefb1 = t870;
    *(uint64_t*)0x7fff001fefb0 = v14299;

    // 0x140237cfc: imul ecx, edx, 0x80677bf3
    *(bytes<0>*)<sym> = t871;

    // 0x140237d02: xor ecx, 0x49478de9
    *(bytes<0>*)<sym> = t872;

    // 0x140237d08: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fefd3 = t873;
    *(uint8_t*)0x7fff001fefd2 = t874;
    *(uint8_t*)0x7fff001fefd1 = t875;
    *(uint8_t*)0x7fff001fefd0 = t876;
    *(uint32_t*)0x7fff001fefd0 = v14322;

    // 0x140237d26: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fefaf = t877;
    *(uint8_t*)0x7fff001fefae = t878;
    *(uint8_t*)0x7fff001fefad = t879;
    *(uint8_t*)0x7fff001fefac = t880;
    *(uint8_t*)0x7fff001fefab = t881;
    *(uint8_t*)0x7fff001fefaa = t882;
    *(uint8_t*)0x7fff001fefa9 = t883;
    *(uint64_t*)0x7fff001fefa8 = v14345;

    // 0x140237d45: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fefa7 = t884;
    *(uint8_t*)0x7fff001fefa6 = t885;
    *(uint8_t*)0x7fff001fefa5 = t886;
    *(uint8_t*)0x7fff001fefa4 = t887;
    *(uint8_t*)0x7fff001fefa3 = t888;
    *(uint8_t*)0x7fff001fefa2 = t889;
    *(uint8_t*)0x7fff001fefa1 = t890;
    *(uint64_t*)0x7fff001fefa0 = v14371;

    // 0x140237d49: mov byte ptr [rbp + 6], r8b
    *(uint8_t*)0x7fff001fefe6 = t891;
    *(uint8_t*)0x7fff001fefe6 = t891;

    // 0x140237d4d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fefdf = t892;
    *(uint8_t*)0x7fff001fefde = t893;
    *(uint8_t*)0x7fff001fefdd = t894;
    *(uint8_t*)0x7fff001fefdc = t895;
    *(uint8_t*)0x7fff001fefdb = t896;
    *(uint8_t*)0x7fff001fefda = t897;
    *(uint8_t*)0x7fff001fefd9 = t898;
    *(uint64_t*)0x7fff001fefd8 = v14158;

    // 0x140237d51: mov byte ptr [rbp + 7], 0
    *(uint8_t*)0x7fff001fefe7 = 0x0;

    // 0x140237d68: call rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x23;
    *(uint8_t*)0x7fff001fef59 = 0x7d;
    *(uint64_t*)0x7fff001fef58 = 0x140237d6a;

    // 0xfd4223f9dedf5edd: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t899;
    *(uint8_t*)0xfd4223f9dedf5edd = t899;

    // 0xfd4223f9dedf5edf: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t900;
    *(uint8_t*)0xfd4223f9dedf5edd = t900;

    // 0xfd4223f9dedf5ee1: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t901;
    *(uint8_t*)0xfd4223f9dedf5edd = t901;

    // 0xfd4223f9dedf5ee3: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t902;
    *(uint8_t*)0xfd4223f9dedf5edd = t902;

    // 0xfd4223f9dedf5ee5: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t903;
    *(uint8_t*)0xfd4223f9dedf5edd = t903;

    // 0xfd4223f9dedf5ee7: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t904;
    *(uint8_t*)0xfd4223f9dedf5edd = t904;

    // 0xfd4223f9dedf5ee9: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t905;
    *(uint8_t*)0xfd4223f9dedf5edd = t905;

    // 0xfd4223f9dedf5eeb: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t906;
    *(uint8_t*)0xfd4223f9dedf5edd = t906;

    // 0xfd4223f9dedf5eed: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t907;
    *(uint8_t*)0xfd4223f9dedf5edd = t907;

    // 0xfd4223f9dedf5eef: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t908;
    *(uint8_t*)0xfd4223f9dedf5edd = t908;

    // 0xfd4223f9dedf5ef1: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t909;
    *(uint8_t*)0xfd4223f9dedf5edd = t909;

    // 0xfd4223f9dedf5ef3: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t910;
    *(uint8_t*)0xfd4223f9dedf5edd = t910;

    // 0xfd4223f9dedf5ef5: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t911;
    *(uint8_t*)0xfd4223f9dedf5edd = t911;

    // 0xfd4223f9dedf5ef7: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t912;
    *(uint8_t*)0xfd4223f9dedf5edd = t912;

    // 0xfd4223f9dedf5ef9: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t913;
    *(uint8_t*)0xfd4223f9dedf5edd = t913;

    // 0xfd4223f9dedf5efb: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t914;
    *(uint8_t*)0xfd4223f9dedf5edd = t914;

    // 0xfd4223f9dedf5efd: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t915;
    *(uint8_t*)0xfd4223f9dedf5edd = t915;

    // 0xfd4223f9dedf5eff: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t916;
    *(uint8_t*)0xfd4223f9dedf5edd = t916;

    // 0xfd4223f9dedf5f01: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t917;
    *(uint8_t*)0xfd4223f9dedf5edd = t917;

    // 0xfd4223f9dedf5f03: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t918;
    *(uint8_t*)0xfd4223f9dedf5edd = t918;

    // 0xfd4223f9dedf5f05: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t919;
    *(uint8_t*)0xfd4223f9dedf5edd = t919;

    // 0xfd4223f9dedf5f07: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t920;
    *(uint8_t*)0xfd4223f9dedf5edd = t920;

    // 0xfd4223f9dedf5f09: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t921;
    *(uint8_t*)0xfd4223f9dedf5edd = t921;

    // 0xfd4223f9dedf5f0b: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t922;
    *(uint8_t*)0xfd4223f9dedf5edd = t922;

    // 0xfd4223f9dedf5f0d: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t923;
    *(uint8_t*)0xfd4223f9dedf5edd = t923;

    // 0xfd4223f9dedf5f0f: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t924;
    *(uint8_t*)0xfd4223f9dedf5edd = t924;

    // 0xfd4223f9dedf5f11: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t925;
    *(uint8_t*)0xfd4223f9dedf5edd = t925;

    // 0xfd4223f9dedf5f13: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t926;
    *(uint8_t*)0xfd4223f9dedf5edd = t926;

    // 0xfd4223f9dedf5f15: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t927;
    *(uint8_t*)0xfd4223f9dedf5edd = t927;

    // 0xfd4223f9dedf5f17: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t928;
    *(uint8_t*)0xfd4223f9dedf5edd = t928;

    // 0xfd4223f9dedf5f19: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t929;
    *(uint8_t*)0xfd4223f9dedf5edd = t929;

    // 0xfd4223f9dedf5f1b: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t930;
    *(uint8_t*)0xfd4223f9dedf5edd = t930;

    // 0xfd4223f9dedf5f1d: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t931;
    *(uint8_t*)0xfd4223f9dedf5edd = t931;

    // 0xfd4223f9dedf5f1f: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t932;
    *(uint8_t*)0xfd4223f9dedf5edd = t932;

    // 0xfd4223f9dedf5f21: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t933;
    *(uint8_t*)0xfd4223f9dedf5edd = t933;

    // 0xfd4223f9dedf5f23: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t934;
    *(uint8_t*)0xfd4223f9dedf5edd = t934;

    // 0xfd4223f9dedf5f25: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t935;
    *(uint8_t*)0xfd4223f9dedf5edd = t935;

    // 0xfd4223f9dedf5f27: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t936;
    *(uint8_t*)0xfd4223f9dedf5edd = t936;

    // 0xfd4223f9dedf5f29: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t937;
    *(uint8_t*)0xfd4223f9dedf5edd = t937;

    // 0xfd4223f9dedf5f2b: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t938;
    *(uint8_t*)0xfd4223f9dedf5edd = t938;

    // 0xfd4223f9dedf5f2d: add byte ptr [rax], al
    *(uint8_t*)0xfd4223f9dedf5edd = t939;
    *(uint8_t*)0xfd4223f9dedf5edd = t939;
```
