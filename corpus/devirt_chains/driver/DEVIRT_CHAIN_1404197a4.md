# Devirtualized pseudocode — chain driver_1404197a4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404197a4` |
| seed | `0xa58d5019613fb28e` |
| insns_emulated | `4000` |
| expected_insns | `6332` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1427c09e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3645 |
| raw mem_writes | 2124 |
| stmts after lifting | 5769 |
| constant-only writes before fold | 4133 |
| constant-only writes after fold  | 4133 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 2801 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x42494bc46288e191
   rcx = 0x4
   rdx = 0x924eb9cd2a4b6e57
   r12 = 0x70e8ab8f3185c8cd
   r13 = 0xe52ea1a9cf5e1102
   rsp = 0x7fff001fea60
   rip = 0x1427c09e8
```

## CSE common sub-expressions

```
    t1 = (v3989 * v2996)
    t2 = (v4026 & v3928)
    t3 = (v4022 + v4035)
    t4 = (v4037 & v3928)
    t5 = (v4022 >> 0x28)
    t6 = zext<?>(v4068)
    t7 = (v4069 << 0x28)
    t8 = (v4039 - v4084)
    t9 = (v4086 + v4077)
   t10 = (v12194 - v12174)
   t11 = (v12174 + v12184)
   t12 = zext<?>(v12219)
   t13 = (v12291 >> 0x28)
   t14 = (v12289 + 0x18)
   t15 = (v12300 & v12308)
   t16 = zext<?>(v12325)
   t17 = (v12326 << 0x28)
   t18 = (v12334 | v12310)
   t19 = (v12220 * 0x4)
   t20 = (v12357 & v12308)
   t21 = zext<?>(v12381)
   t22 = (v12382 << 0x28)
   t23 = (v12359 - v12341)
   t24 = (v12397 + v12390)
   t25 = (v12417 - v12341)
   t26 = (v12341 + v12413)
   t27 = (v12419 - v12413)
   t28 = (v12660 * v2805)
   t29 = (v13085 * v13239)
   t30 = (v13241 >> 0x28)
   t31 = (v13247 & v13256)
   t32 = zext<?>(v13273)
   t33 = zext<?>(v13292)
   t34 = (v13274 << 0x28)
   t35 = (v13320 | v13258)
   t36 = zext<?>(v13334)
   t37 = zext<?>(v13342)
   t38 = zext<?>(v13350)
   t39 = (v13358 + v13239)
   t40 = (v13360 >> 0x3f)
   t41 = zext<?>(v13375)
   t42 = concat(extract<63:8>(v13376), (extract<7:0>(v13368) & extract<7:0>(v13350)))
   t43 = (v13387 ^ v13385)
   t44 = (v13389 * v13385)
   t45 = (v13400 >> 0x3c)
   t46 = (v13409 >> 0x20)
   t47 = (v13411 >> (zext<64>(extract<7:0>(v13402)) & 0x3f))
   t48 = concat(extract<63:8>(v13376), ((extract<7:0>(v13368) & extract<7:0>(v13350)) ^ extract<7:0>(v13350)))
   t49 = (v13418 ^ v13396)
   t50 = (v13432 * v13385)
   t51 = (v13445 ^ v13443)
   t52 = (v13447 * v13443)
   t53 = (v13458 >> 0x3c)
   t54 = (v13467 >> 0x20)
   t55 = (v13469 >> (zext<64>(extract<7:0>(v13460)) & 0x3f))
   t56 = (v13476 ^ v13454)
   t57 = (v13483 * v13443)
   t58 = (v13439 ^ v13490)
   t59 = (v13501 ^ v13494)
   t60 = (v13512 ^ v13510)
   t61 = (v13514 * v13510)
   t62 = (v13525 >> 0x3c)
   t63 = (v13534 >> 0x20)
   t64 = (v13536 >> (zext<64>(extract<7:0>(v13527)) & 0x3f))
   t65 = (v13543 ^ v13521)
   t66 = (v13550 * v13510)
   t67 = (v13557 ^ v13490)
   t68 = (v13568 ^ v13561)
   t69 = (v13327 ^ v13577)
   t70 = (v13579 * v13577)
   t71 = (v13590 >> 0x3c)
   t72 = (v13599 >> 0x20)
   t73 = (v13601 >> (zext<64>(extract<7:0>(v13592)) & 0x3f))
   t74 = (v13570 | v13503)
   t75 = (v13608 ^ v13586)
   t76 = (v13622 * v13577)
   t77 = (v13629 ^ v13490)
   t78 = (v13640 ^ v13633)
   t79 = (v13642 | v13615)
   t80 = concat(extract<63:8>(v13615), ((v13654 == 0) ? 0x1 : 0x0))
   t81 = (v13662 ^ v13658)
   t82 = (v13664 * v13658)
   t83 = (v13675 >> 0x3c)
   t84 = (v13684 >> 0x20)
   t85 = (v13686 >> (zext<64>(extract<7:0>(v13677)) & 0x3f))
   t86 = (v13702 ^ v13700)
   t87 = (v13706 * v13700)
   t88 = (v13717 >> 0x3c)
   t89 = (v13726 >> 0x20)
   t90 = (v13728 >> (zext<64>(extract<7:0>(v13719)) & 0x3f))
   t91 = (v13693 ^ v13671)
   t92 = (v13742 * v13658)
   t93 = (v13735 ^ v13713)
   t94 = (v13753 * v13700)
   t95 = concat(extract<63:8>(v13376), ~(((extract<7:0>(v13368) & extract<7:0>(v13350)) ^ extract<7:0>(v13350))))
   t96 = concat(extract<63:8>(v13615), (((v13654 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13368) & extract<7:0>(v13350)) ^ extract<7:0>(v13350)))))
   t97 = concat(extract<63:8>(v13368), (extract<7:0>(v13368) & (((v13654 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13368) & extract<7:0>(v13350)) ^ extract<7:0>(v13350))))))
   t98 = concat(extract<63:8>(v13368), ((extract<7:0>(v13368) & (((v13654 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13368) & extract<7:0>(v13350)) ^ extract<7:0>(v13350))))) ^ (((v13654 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13368) & extract<7:0>(v13350)) ^ extract<7:0>(v13350))))))
   t99 = zext<?>(v13788)
  t100 = (v13804 * v13789)
  t101 = (v13760 ^ v13749)
  t102 = concat(0x38eb1388b4d729, ((v13842 == 1) ? 0x1 : 0x0))
  t103 = (v13852 ^ v13850)
  t104 = (v13854 * v13850)
  t105 = (v13865 >> 0x3c)
  t106 = (v13874 >> 0x20)
  t107 = (v13876 >> (zext<64>(extract<7:0>(v13867)) & 0x3f))
  t108 = (v13883 ^ v13861)
  t109 = (v13890 * v13850)
  t110 = (v13897 ^ v13749)
  t111 = concat(0x0, ((v13923 == 1) ? 0x1 : 0x0))
  t112 = (v13942 ^ v13940)
  t113 = (v13946 * v13940)
  t114 = (v13957 >> 0x3c)
  t115 = (v13966 >> 0x20)
  t116 = (v13968 >> (zext<64>(extract<7:0>(v13959)) & 0x3f))
  t117 = (v13975 ^ v13953)
  t118 = (v13982 * v13940)
  t119 = zext<?>(v13993)
  t120 = concat(extract<63:8>(v13994), (((v13923 == 1) ? 0x1 : 0x0) & ((v13842 == 1) ? 0x1 : 0x0)))
  t121 = (v13989 ^ v13749)
  t122 = concat(0x0, ((v14025 == 1) ? 0x1 : 0x0))
  t123 = (v13944 ^ v14036)
  t124 = (v14038 * v14036)
  t125 = (v14049 >> 0x3c)
  t126 = (v14058 >> 0x20)
  t127 = (v14060 >> (zext<64>(extract<7:0>(v14051)) & 0x3f))
  t128 = (v14067 ^ v14045)
  t129 = (v14074 * v14036)
  t130 = (v14081 ^ v13749)
  t131 = (v14130 + v14085)
  t132 = zext<?>(v14311)
  t133 = zext<?>(v14314)
  t134 = (v14335 * v13789)
  t135 = (v14132 + v14337)
  t136 = (v14341 * v14315)
  t137 = (v14337 - v14349)
  t138 = (v14302 + v14364)
  t139 = (v14404 - v14380)
  t140 = (v14455 >> 0x30)
  t141 = (v14464 >> 0x18)
  t142 = zext<?>(v14473)
  t143 = zext<?>(v14478)
  t144 = zext<?>(v14486)
  t145 = zext<?>(v14489)
  t146 = zext<?>(v14516)
  t147 = zext<?>(v14525)
  t148 = zext<?>(v14606)
  t149 = zext<?>(v14617)
  t150 = zext<?>(v14719)
  t151 = zext<?>(v14740)
  t152 = zext<?>(v14748)
  t153 = (v14756 >> 0x3f)
  t154 = concat(0x0, extract<7:0>(v14758))
  t155 = zext<?>(v14805)
  t156 = concat(extract<63:8>(v14806), (extract<7:0>(v14758) ^ extract<7:0>(v14748)))
  t157 = concat(extract<63:8>(v14806), ((extract<7:0>(v14758) ^ extract<7:0>(v14748)) & extract<7:0>(v14758)))
  t158 = concat(extract<63:8>(v14806), (((extract<7:0>(v14758) ^ extract<7:0>(v14748)) & extract<7:0>(v14758)) ^ extract<7:0>(v14748)))
  t159 = (v14607 << 0x18)
  t160 = (v14526 | v14829)
  t161 = (v14728 << 0x30)
  t162 = (v14836 & v14850)
  t163 = (v14852 | v14843)
  t164 = (v14868 ^ v14866)
  t165 = (v14870 * v14866)
  t166 = (v14881 >> 0x3c)
  t167 = (v14890 >> 0x20)
  t168 = (v14892 >> (zext<64>(extract<7:0>(v14883)) & 0x3f))
  t169 = (v14899 ^ v14877)
  t170 = (v14915 ^ v14913)
  t171 = (v14917 * v14913)
  t172 = (v14928 >> 0x3c)
  t173 = (v14937 >> 0x20)
  t174 = (v14939 >> (zext<64>(extract<7:0>(v14930)) & 0x3f))
  t175 = (v14906 * v14866)
  t176 = (v14946 ^ v14924)
  t177 = (v14957 * v14913)
  t178 = (v14953 ^ v14964)
  t179 = (v14977 ^ v14975)
  t180 = (v14979 * v14975)
  t181 = (v14990 >> 0x3c)
  t182 = (v14999 >> 0x20)
  t183 = (v15001 >> (zext<64>(extract<7:0>(v14992)) & 0x3f))
  t184 = (v15015 ^ v14968)
  t185 = (v15008 ^ v14986)
  t186 = (v15024 * v14975)
  t187 = (v15031 ^ v14964)
  t188 = (v15042 ^ v15035)
  t189 = (v15044 | v15017)
  t190 = (v14859 ^ v15058)
  t191 = (v15060 * v15058)
  t192 = (v15071 >> 0x3c)
  t193 = (v15080 >> 0x20)
  t194 = (v15082 >> (zext<64>(extract<7:0>(v15073)) & 0x3f))
  t195 = (v15089 ^ v15067)
  t196 = (v15096 * v15058)
  t197 = (v15103 ^ v14964)
  t198 = (v15114 ^ v15107)
  t199 = (v15116 | v15051)
  t200 = concat(extract<63:8>(v14806), ~((((extract<7:0>(v14758) ^ extract<7:0>(v14748)) & extract<7:0>(v14758)) ^ extract<7:0>(v14748))))
  t201 = concat(extract<63:8>(v15123), ((v15128 == 0) ? 0x1 : 0x0))
  t202 = concat(extract<63:8>(v15123), (((v15128 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14758) ^ extract<7:0>(v14748)) & extract<7:0>(v14758)) ^ extract<7:0>(v14748)))))
  t203 = concat(extract<63:8>(v15141), (extract<7:0>(v15141) ^ (((v15128 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14758) ^ extract<7:0>(v14748)) & extract<7:0>(v14758)) ^ extract<7:0>(v14748))))))
  t204 = concat(extract<63:8>(v15141), ((extract<7:0>(v15141) ^ (((v15128 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14758) ^ extract<7:0>(v14748)) & extract<7:0>(v14758)) ^ extract<7:0>(v14748))))) & extract<7:0>(v14758)))
  t205 = concat(extract<63:8>(v15141), (((extract<7:0>(v15141) ^ (((v15128 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14758) ^ extract<7:0>(v14748)) & extract<7:0>(v14758)) ^ extract<7:0>(v14748))))) & extract<7:0>(v14758)) ^ (((v15128 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14758) ^ extract<7:0>(v14748)) & extract<7:0>(v14758)) ^ extract<7:0>(v14748))))))
  t206 = zext<?>(v15165)
  t207 = (v15207 + v15188)
  t208 = (v15223 >> 0x30)
  t209 = (v15232 >> 0x18)
  t210 = zext<?>(v15241)
  t211 = zext<?>(v15254)
  t212 = concat(0x0, (((~(v15271) & ~(v15275)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v15279)
  t214 = zext<?>(v15282)
  t215 = zext<?>(v15291)
  t216 = zext<?>(v15302)
  t217 = concat(0x0, (((~(v15319) & ~(v15323)) == 1) ? 0x1 : 0x0))
  t218 = concat(0x0, ((v15339 == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v15343)
  t220 = zext<?>(v15351)
  t221 = zext<?>(v15359)
  t222 = zext<?>(v15368)
  t223 = zext<?>(v15381)
  t224 = zext<?>(v15389)
  t225 = (v15397 >> 0x3f)
  t226 = concat(0x0, extract<7:0>(v15399))
  t227 = zext<?>(v15415)
  t228 = concat(extract<63:8>(v15416), (extract<7:0>(v15399) ^ extract<7:0>(v15389)))
  t229 = concat(extract<63:8>(v15416), ((extract<7:0>(v15399) ^ extract<7:0>(v15389)) & extract<7:0>(v15399)))
  t230 = concat(extract<63:8>(v15416), (((extract<7:0>(v15399) ^ extract<7:0>(v15389)) & extract<7:0>(v15399)) ^ extract<7:0>(v15389)))
  t231 = (v15292 << 0x18)
  t232 = (v15255 | v15439)
  t233 = (v15369 << 0x30)
  t234 = (v15446 & v15460)
  t235 = (v15462 | v15453)
  t236 = (v15478 ^ v15476)
  t237 = (v15480 * v15476)
  t238 = (v15491 >> 0x3c)
  t239 = (v15500 >> 0x20)
  t240 = (v15502 >> (zext<64>(extract<7:0>(v15493)) & 0x3f))
  t241 = (v15509 ^ v15487)
  t242 = (v15525 ^ v15523)
  t243 = (v15527 * v15523)
  t244 = (v15538 >> 0x3c)
  t245 = (v15547 >> 0x20)
  t246 = (v15549 >> (zext<64>(extract<7:0>(v15540)) & 0x3f))
  t247 = (v15516 * v15476)
  t248 = (v15556 ^ v15534)
  t249 = (v15567 * v15523)
  t250 = (v15574 ^ v15563)
  t251 = (v15587 ^ v15585)
  t252 = (v15589 * v15585)
  t253 = (v15600 >> 0x3c)
  t254 = (v15609 >> 0x20)
  t255 = (v15611 >> (zext<64>(extract<7:0>(v15602)) & 0x3f))
  t256 = (v15625 ^ v15578)
  t257 = (v15618 ^ v15596)
  t258 = (v15634 * v15585)
  t259 = (v15641 ^ v15563)
  t260 = (v15652 ^ v15645)
  t261 = (v15654 | v15627)
  t262 = (v15469 ^ v15668)
  t263 = (v15670 * v15668)
  t264 = (v15681 >> 0x3c)
  t265 = (v15690 >> 0x20)
  t266 = (v15692 >> (zext<64>(extract<7:0>(v15683)) & 0x3f))
  t267 = (v15699 ^ v15677)
  t268 = (v15706 * v15668)
  t269 = (v15713 ^ v15563)
  t270 = (v15724 ^ v15717)
  t271 = (v15726 | v15661)
  t272 = concat(extract<63:8>(v15416), ~((((extract<7:0>(v15399) ^ extract<7:0>(v15389)) & extract<7:0>(v15399)) ^ extract<7:0>(v15389))))
  t273 = concat(extract<63:8>(v15733), ((v15738 == 0) ? 0x1 : 0x0))
  t274 = concat(extract<63:8>(v15733), (((v15738 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15399) ^ extract<7:0>(v15389)) & extract<7:0>(v15399)) ^ extract<7:0>(v15389)))))
  t275 = (v15755 ^ v15751)
  t276 = (v15757 * v15751)
  t277 = (v15768 >> 0x3c)
  t278 = (v15777 >> 0x20)
  t279 = (v15779 >> (zext<64>(extract<7:0>(v15770)) & 0x3f))
  t280 = concat(extract<63:8>(v15399), (extract<7:0>(v15399) ^ (((v15738 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15399) ^ extract<7:0>(v15389)) & extract<7:0>(v15399)) ^ extract<7:0>(v15389))))))
  t281 = concat(extract<63:8>(v15399), ((extract<7:0>(v15399) ^ (((v15738 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15399) ^ extract<7:0>(v15389)) & extract<7:0>(v15399)) ^ extract<7:0>(v15389))))) & extract<7:0>(v15399)))
  t282 = (v15786 ^ v15764)
  t283 = (v15807 * v15751)
  t284 = (v15820 ^ v15818)
  t285 = (v15822 * v15818)
  t286 = (v15833 >> 0x3c)
  t287 = (v15842 >> 0x20)
  t288 = (v15844 >> (zext<64>(extract<7:0>(v15835)) & 0x3f))
  t289 = (v15851 ^ v15829)
  t290 = (v15858 * v15818)
  t291 = concat(extract<63:8>(v15399), (((extract<7:0>(v15399) ^ (((v15738 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15399) ^ extract<7:0>(v15389)) & extract<7:0>(v15399)) ^ extract<7:0>(v15389))))) & extract<7:0>(v15399)) ^ (((v15738 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15399) ^ extract<7:0>(v15389)) & extract<7:0>(v15399)) ^ extract<7:0>(v15389))))))
  t292 = zext<?>(v15877)
  t293 = (v15814 ^ v15865)
  t294 = concat(extract<63:8>(v15645), ((v15938 == 1) ? 0x1 : 0x0))
  t295 = (v15948 ^ v15946)
  t296 = (v15950 * v15946)
  t297 = (v15961 >> 0x3c)
  t298 = (v15970 >> 0x20)
  t299 = (v15972 >> (zext<64>(extract<7:0>(v15963)) & 0x3f))
  t300 = (v15979 ^ v15957)
  t301 = (v15986 * v15946)
  t302 = (v15993 ^ v15865)
  t303 = concat(0x62704fed483291, ((v16012 == 1) ? 0x1 : 0x0))
  t304 = (v16022 ^ v16020)
  t305 = (v16024 * v16020)
  t306 = (v16037 >> 0x3c)
  t307 = (v16046 >> 0x20)
  t308 = (v16048 >> (zext<64>(extract<7:0>(v16039)) & 0x3f))
  t309 = (v16055 ^ v16031)
  t310 = (v16062 * v16035)
  t311 = (v16069 ^ v15865)
  t312 = zext<?>(v16080)
  t313 = concat(extract<63:8>(v16081), (((v16012 == 1) ? 0x1 : 0x0) & ((v15938 == 1) ? 0x1 : 0x0)))
  t314 = concat(0x62704fed483291, ((v16098 == 1) ? 0x1 : 0x0))
  t315 = concat(extract<63:8>(v16081), ((((v16012 == 1) ? 0x1 : 0x0) & ((v15938 == 1) ? 0x1 : 0x0)) & ((v16098 == 1) ? 0x1 : 0x0)))
  t316 = zext<?>(v16114)
  t317 = zext<?>(v16117)
  t318 = (v14364 + v16178)
  t319 = (v16196 - v16204)
  t320 = (v16240 + v16232)
  t321 = (v16250 + v2792)
  t322 = (v16252 + v14349)
  t323 = (v16260 + v16204)
  t324 = (v16292 + v16324)
  t325 = (v16355 * v16357)
  t326 = (v16363 | v14315)
  t327 = (v16365 * v16357)
  t328 = (v16387 * v16389)
  t329 = (v16391 + v16359)
  t330 = (v16383 * v16353)
  t331 = (v16407 + v16403)
  t332 = (v16421 * v16357)
  t333 = (v16403 - v16417)
  t334 = (v16423 + v16427)
  t335 = (v16449 * v16357)
  t336 = (v16451 + v16427)
  t337 = (v16493 * v16357)
  t338 = (v16495 + v16427)
  t339 = (v16515 + v16417)
  t340 = extract<63:56>(v2048)
  t341 = extract<55:48>(v2048)
  t342 = extract<47:40>(v2048)
  t343 = extract<39:32>(v2048)
  t344 = extract<31:24>(v2048)
  t345 = extract<23:16>(v2048)
  t346 = extract<15:8>(v2048)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2054)
  t355 = extract<55:48>(v2054)
  t356 = extract<47:40>(v2054)
  t357 = extract<39:32>(v2054)
  t358 = extract<31:24>(v2054)
  t359 = extract<23:16>(v2054)
  t360 = extract<15:8>(v2054)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2056)
  t369 = extract<55:48>(v2056)
  t370 = extract<47:40>(v2056)
  t371 = extract<39:32>(v2056)
  t372 = extract<31:24>(v2056)
  t373 = extract<23:16>(v2056)
  t374 = extract<15:8>(v2056)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2053)
  t383 = extract<55:48>(v2053)
  t384 = extract<47:40>(v2053)
  t385 = extract<39:32>(v2053)
  t386 = extract<31:24>(v2053)
  t387 = extract<23:16>(v2053)
  t388 = extract<15:8>(v2053)
  t389 = extract<63:56>(v2055)
  t390 = extract<55:48>(v2055)
  t391 = extract<47:40>(v2055)
  t392 = extract<39:32>(v2055)
  t393 = extract<31:24>(v2055)
  t394 = extract<23:16>(v2055)
  t395 = extract<15:8>(v2055)
  t396 = extract<63:56>(v2057)
  t397 = extract<55:48>(v2057)
  t398 = extract<47:40>(v2057)
  t399 = extract<39:32>(v2057)
  t400 = extract<31:24>(v2057)
  t401 = extract<23:16>(v2057)
  t402 = extract<15:8>(v2057)
  t403 = extract<63:56>(v2403)
  t404 = extract<55:48>(v2403)
  t405 = extract<47:40>(v2403)
  t406 = extract<39:32>(v2403)
  t407 = extract<31:24>(v2403)
  t408 = extract<23:16>(v2403)
  t409 = extract<15:8>(v2403)
  t410 = extract<63:56>(v2059)
  t411 = extract<55:48>(v2059)
  t412 = extract<47:40>(v2059)
  t413 = extract<39:32>(v2059)
  t414 = extract<31:24>(v2059)
  t415 = extract<23:16>(v2059)
  t416 = extract<15:8>(v2059)
  t417 = extract<63:56>(v2049)
  t418 = extract<55:48>(v2049)
  t419 = extract<47:40>(v2049)
  t420 = extract<39:32>(v2049)
  t421 = extract<31:24>(v2049)
  t422 = extract<23:16>(v2049)
  t423 = extract<15:8>(v2049)
  t424 = extract<63:56>(v2805)
  t425 = extract<55:48>(v2805)
  t426 = extract<47:40>(v2805)
  t427 = extract<39:32>(v2805)
  t428 = extract<31:24>(v2805)
  t429 = extract<23:16>(v2805)
  t430 = extract<15:8>(v2805)
  t431 = extract<63:56>(v2955)
  t432 = extract<55:48>(v2955)
  t433 = extract<47:40>(v2955)
  t434 = extract<39:32>(v2955)
  t435 = extract<31:24>(v2955)
  t436 = extract<23:16>(v2955)
  t437 = extract<15:8>(v2955)
  t438 = extract<63:56>(v2983)
  t439 = extract<55:48>(v2983)
  t440 = extract<47:40>(v2983)
  t441 = extract<39:32>(v2983)
  t442 = extract<31:24>(v2983)
  t443 = extract<23:16>(v2983)
  t444 = extract<15:8>(v2983)
  t445 = extract<63:56>(v2996)
  t446 = extract<55:48>(v2996)
  t447 = extract<47:40>(v2996)
  t448 = extract<39:32>(v2996)
  t449 = extract<31:24>(v2996)
  t450 = extract<23:16>(v2996)
  t451 = extract<15:8>(v2996)
  t452 = extract<63:56>(v3022)
  t453 = extract<55:48>(v3022)
  t454 = extract<47:40>(v3022)
  t455 = extract<39:32>(v3022)
  t456 = extract<31:24>(v3022)
  t457 = extract<23:16>(v3022)
  t458 = extract<15:8>(v3022)
  t459 = extract<63:56>(v3048)
  t460 = extract<55:48>(v3048)
  t461 = extract<47:40>(v3048)
  t462 = extract<39:32>(v3048)
  t463 = extract<31:24>(v3048)
  t464 = extract<23:16>(v3048)
  t465 = extract<15:8>(v3048)
  t466 = extract<63:56>(v3061)
  t467 = extract<55:48>(v3061)
  t468 = extract<47:40>(v3061)
  t469 = extract<39:32>(v3061)
  t470 = extract<31:24>(v3061)
  t471 = extract<23:16>(v3061)
  t472 = extract<15:8>(v3061)
  t473 = extract<63:56>(v3074)
  t474 = extract<55:48>(v3074)
  t475 = extract<47:40>(v3074)
  t476 = extract<39:32>(v3074)
  t477 = extract<31:24>(v3074)
  t478 = extract<23:16>(v3074)
  t479 = extract<15:8>(v3074)
  t480 = extract<63:56>(v3087)
  t481 = extract<55:48>(v3087)
  t482 = extract<47:40>(v3087)
  t483 = extract<39:32>(v3087)
  t484 = extract<31:24>(v3087)
  t485 = extract<23:16>(v3087)
  t486 = extract<15:8>(v3087)
  t487 = extract<63:56>(v3126)
  t488 = extract<55:48>(v3126)
  t489 = extract<47:40>(v3126)
  t490 = extract<39:32>(v3126)
  t491 = extract<31:24>(v3126)
  t492 = extract<23:16>(v3126)
  t493 = extract<15:8>(v3126)
  t494 = (v4039 - v4028)
  t495 = ((extract<31:0>(v4053) + 0x60) + zext<?>(v4062))
  t496 = extract<63:56>(v4094)
  t497 = extract<55:48>(v4094)
  t498 = extract<47:40>(v4094)
  t499 = extract<39:32>(v4094)
  t500 = extract<31:24>(v4094)
  t501 = extract<23:16>(v4094)
  t502 = extract<15:8>(v4094)
  t503 = concat(v1027, v1025)
  t504 = zext<?>(v12218)
  t505 = (v12310 - 0x18)
  t506 = (extract<31:0>(v12293) + zext<?>(v12319))
  t507 = zext<?>(v12375)
  t508 = extract<63:56>(v12666)
  t509 = extract<55:48>(v12666)
  t510 = extract<47:40>(v12666)
  t511 = extract<39:32>(v12666)
  t512 = extract<31:24>(v12666)
  t513 = extract<23:16>(v12666)
  t514 = extract<15:8>(v12666)
  t515 = (extract<31:0>(v13249) + zext<?>(v13267))
  t516 = (v13258 - 0x1)
  t517 = (v13273 - (0xffffffff + zext<?>(v13284)))
  t518 = (v13292 - 0x1)
  t519 = (v13334 >> 0x17)
  t520 = (v13342 & 0x1)
  t521 = extract<31:0>(v13368)
  t522 = ((extract<7:0>(v13368) & (((v13654 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13368) & extract<7:0>(v13350)) ^ extract<7:0>(v13350))))) ^ (((v13654 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13368) & extract<7:0>(v13350)) ^ extract<7:0>(v13350)))))
  t523 = zext<?>(v13787)
  t524 = extract<63:56>(v13789)
  t525 = extract<55:48>(v13789)
  t526 = extract<47:40>(v13789)
  t527 = extract<39:32>(v13789)
  t528 = extract<31:24>(v13788)
  t529 = extract<23:16>(v13788)
  t530 = extract<15:8>(v13788)
  t531 = extract<63:56>(v13812)
  t532 = extract<55:48>(v13812)
  t533 = extract<47:40>(v13812)
  t534 = extract<39:32>(v13812)
  t535 = extract<31:24>(v13812)
  t536 = extract<23:16>(v13812)
  t537 = extract<15:8>(v13812)
  t538 = (v13827 - v13834)
  t539 = ((v13842 == 1) ? 0x1 : 0x0)
  t540 = (v13901 - v13908)
  t541 = extract<31:0>(v13927)
  t542 = (v14003 - v14010)
  t543 = ((v14025 == 1) ? 0x1 : 0x0)
  t544 = extract<31:0>(v14027)
  t545 = (((v13923 == 1) ? 0x1 : 0x0) & ((v13842 == 1) ? 0x1 : 0x0))
  t546 = zext<?>(v14310)
  t547 = (v14311 & extract<31:0>(v14027))
  t548 = extract<63:56>(v14315)
  t549 = extract<55:48>(v14315)
  t550 = extract<47:40>(v14315)
  t551 = extract<39:32>(v14315)
  t552 = extract<31:24>(v14314)
  t553 = extract<23:16>(v14314)
  t554 = extract<15:8>(v14314)
  t555 = extract<63:56>(v14349)
  t556 = extract<55:48>(v14349)
  t557 = extract<47:40>(v14349)
  t558 = extract<39:32>(v14349)
  t559 = extract<31:24>(v14349)
  t560 = extract<23:16>(v14349)
  t561 = extract<15:8>(v14349)
  t562 = extract<63:56>(v14380)
  t563 = extract<55:48>(v14380)
  t564 = extract<47:40>(v14380)
  t565 = extract<39:32>(v14380)
  t566 = extract<31:24>(v14380)
  t567 = extract<23:16>(v14380)
  t568 = extract<15:8>(v14380)
  t569 = extract<63:56>(v14406)
  t570 = extract<55:48>(v14406)
  t571 = extract<47:40>(v14406)
  t572 = extract<39:32>(v14406)
  t573 = extract<31:24>(v14406)
  t574 = extract<23:16>(v14406)
  t575 = extract<15:8>(v14406)
  t576 = extract<31:0>(v14466)
  t577 = (v14473 & 0xffffff)
  t578 = extract<31:0>(v14453)
  t579 = (v14486 & 0xffffff)
  t580 = (v14516 & 0xffffff)
  t581 = (v14606 & 0xffffff)
  t582 = extract<31:0>(v14457)
  t583 = (v14719 & 0xffff)
  t584 = (v14740 >> 0xf)
  t585 = extract<63:56>(v14758)
  t586 = extract<55:48>(v14758)
  t587 = extract<47:40>(v14758)
  t588 = extract<39:32>(v14758)
  t589 = extract<31:24>(v14758)
  t590 = extract<23:16>(v14758)
  t591 = extract<15:8>(v14758)
  t592 = extract<31:0>(v14758)
  t593 = (((extract<7:0>(v15141) ^ (((v15128 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14758) ^ extract<7:0>(v14748)) & extract<7:0>(v14758)) ^ extract<7:0>(v14748))))) & extract<7:0>(v14758)) ^ (((v15128 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14758) ^ extract<7:0>(v14748)) & extract<7:0>(v14758)) ^ extract<7:0>(v14748)))))
  t594 = zext<?>(v15164)
  t595 = extract<63:56>(v15188)
  t596 = extract<55:48>(v15188)
  t597 = extract<47:40>(v15188)
  t598 = extract<39:32>(v15188)
  t599 = extract<31:24>(v15188)
  t600 = extract<23:16>(v15188)
  t601 = extract<15:8>(v15188)
  t602 = extract<31:0>(v15221)
  t603 = (v15241 & 0xffffff)
  t604 = -(v15254)
  t605 = extract<31:0>((v15277 + v15234))
  t606 = extract<31:0>(v15234)
  t607 = (v15282 + extract<31:0>(v15277))
  t608 = (v15291 & 0xffffff)
  t609 = -(v15302)
  t610 = (v15279 & 0xffffff)
  t611 = (extract<31:0>(v15341) & extract<31:0>(v15277))
  t612 = (v15343 | extract<31:0>(v15325))
  t613 = extract<31:0>(v15225)
  t614 = (v15359 + v15351)
  t615 = (v15368 & 0xffff)
  t616 = (v15381 >> 0xf)
  t617 = extract<31:0>(v15399)
  t618 = (((extract<7:0>(v15399) ^ (((v15738 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15399) ^ extract<7:0>(v15389)) & extract<7:0>(v15399)) ^ extract<7:0>(v15389))))) & extract<7:0>(v15399)) ^ (((v15738 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v15399) ^ extract<7:0>(v15389)) & extract<7:0>(v15399)) ^ extract<7:0>(v15389)))))
  t619 = zext<?>(v15876)
  t620 = extract<31:24>(v15877)
  t621 = extract<23:16>(v15877)
  t622 = extract<15:8>(v15877)
  t623 = (v15923 - v15930)
  t624 = ((v15938 == 1) ? 0x1 : 0x0)
  t625 = (v15997 - v16004)
  t626 = extract<31:0>(v16014)
  t627 = (v16073 - v16090)
  t628 = ((v16098 == 1) ? 0x1 : 0x0)
  t629 = ((((v16012 == 1) ? 0x1 : 0x0) & ((v15938 == 1) ? 0x1 : 0x0)) & ((v16098 == 1) ? 0x1 : 0x0))
  t630 = zext<?>(v16113)
  t631 = (v16114 | 0x1)
  t632 = extract<63:56>(v16334)
  t633 = extract<55:48>(v16334)
  t634 = extract<47:40>(v16334)
  t635 = extract<39:32>(v16334)
  t636 = extract<31:24>(v16334)
  t637 = extract<23:16>(v16334)
  t638 = extract<15:8>(v16334)
  t639 = extract<63:56>(v16365)
  t640 = extract<55:48>(v16365)
  t641 = extract<47:40>(v16365)
  t642 = extract<39:32>(v16365)
  t643 = extract<31:24>(v16365)
  t644 = extract<23:16>(v16365)
  t645 = extract<15:8>(v16365)
  t646 = extract<63:56>(v16571)
  t647 = extract<55:48>(v16571)
  t648 = extract<47:40>(v16571)
  t649 = extract<39:32>(v16571)
  t650 = extract<31:24>(v16571)
  t651 = extract<23:16>(v16571)
  t652 = extract<15:8>(v16571)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14011a906: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427bccba: mov rbp, rsp
    rbp = v2770;

    // 0x1427bccbd: sub rsp, 0x3d0
    rsp = 0x7fff001fea60;

    // 0x1427bccc4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1427bcccf: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1427bcce7: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1427bcd24: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1427bcd33: mov rax, rdx
    rax = v2877;

    // 0x1427bcd36: mov r10, rdx
    r10 = v2877;

    // 0x1427bcd3c: mov rdx, rax
    rdx = v2883;

    // 0x1427bcd69: add rcx, rsi
    rcx = v2928;

    // 0x1427bcd6c: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1427bcd78: movups xmm0, xmmword ptr [r12 + 0xd8]
    zmm0 = 0x0;

    // 0x1427bcd8d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1427bcd99: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1427bcda8: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x1427bcdb7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1427bcdc6: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1427bcdd5: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1427bcde4: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1427bcdf0: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1427bcdff: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1427bce2c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1427bce63: movdqu xmm2, xmmword ptr [rdx + rcx]
    zmm2 = 0x0;

    // 0x1427bce79: mov rcx, rax
    rcx = v2883;

    // 0x1427bce93: add rdx, rsi
    rdx = v3213;

    // 0x1427bceb9: mov r8, rdi
    r8 = v3233;

    // 0x1427bcebc: mov r14, rdi
    r14 = v3233;

    // 0x1427bcecd: mov rbx, r8
    rbx = v3272;

    // 0x1427bcef5: mov rsi, r14
    rsi = v3259;

    // 0x1427bcefc: mov r14, rsi
    r14 = v3352;

    // 0x1427bcf50: mov rdi, r13
    rdi = v3009;

    // 0x1427bcf56: mov r13, rdx
    r13 = v3451;

    // 0x1427bcf6f: mov r9, rcx
    r9 = v3477;

    // 0x1427bcf72: mov r10, rcx
    r10 = v3477;

    // 0x1427bcf75: xor r9, r8
    r9 = v3479;

    // 0x1427bcf7c: mov rcx, r9
    rcx = v3492;

    // 0x1427bcf83: mov rdx, r9
    rdx = v3492;

    // 0x1427bcfab: mov r9, r10
    r9 = v3483;

    // 0x1427bcfae: xor r9, r8
    r9 = v3542;

    // 0x1427bcfb5: mov rcx, r9
    rcx = v3553;

    // 0x1427bcfbc: mov rdi, r9
    rdi = v3553;

    // 0x1427bcfda: mov r9, r10
    r9 = v3483;

    // 0x1427bcfdd: mov rbx, r10
    rbx = v3483;

    // 0x1427bcfe7: xor r9, r8
    r9 = v3600;

    // 0x1427bcfee: mov rcx, r9
    rcx = v3624;

    // 0x1427bcff5: mov r10, r9
    r10 = v3624;

    // 0x1427bd016: mov r14, rdx
    r14 = v3538;

    // 0x1427bd02d: sub r13, r15
    r13 = v3463;

    // 0x1427bd032: or r8, rcx
    r8 = v3655;

    // 0x1427bd048: mov r9, rbx
    r9 = v3604;

    // 0x1427bd04b: xor r9, r8
    r9 = v3733;

    // 0x1427bd052: mov rcx, r9
    rcx = v3744;

    // 0x1427bd059: mov r10, r9
    r10 = v3744;

    // 0x1427bd091: imul rsi, rdx
    rsi = v3523;

    // 0x1427bd09c: movdqu xmm1, xmmword ptr [rsi + r15]
    zmm1 = 0x0;

    // 0x1427bd0ac: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2831;

    // 0x1427bd0d2: add rdx, rcx
    rdx = v3892;

    // 0x1427bd0fa: or r15, rax
    r15 = v3930;

    // 0x1427bd12d: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t1;

    // 0x1427bd135: mov rax, rcx
    rax = v4022;

    // 0x1427bd138: and rax, rdx
    rax = t2;

    // 0x1427bd13b: mov r8, qword ptr [rbp - 0x120]
    r8 = v2970;

    // 0x1427bd142: lea rsi, [rcx + r8]
    rsi = t3;

    // 0x1427bd146: and rsi, rdx
    rsi = t4;

    // 0x1427bd14d: shr rcx, 0x28
    rcx = t5;

    // 0x1427bd154: adc ecx, r8d
    rcx = t6;

    // 0x1427bd157: shl rcx, 0x28
    rcx = t7;

    // 0x1427bd162: sub rsi, rax
    rsi = t8;

    // 0x1427bd165: add rsi, rcx
    rsi = t9;

    // 0x1427bd16f: pshufd xmm3, xmm2, 0xee
    zmm3 = 0x0;

    // 0x1427bd174: pshufd xmm4, xmm1, 0xee
    zmm4 = 0x0;

    // 0x1427bd250: mov r8, rdi
    r8 = v4128;

    // 0x1427bd25d: mov rax, r13
    rax = v4117;

    // 0x1427bd29f: mov r11, rdi
    r11 = v4128;

    // 0x1427bd2a6: mov r14, r13
    r14 = v4117;

    // 0x1427bd3ba: mov rax, rbx
    rax = v5076;

    // 0x1427bd3c6: mov r14, r9
    r14 = v5087;

    // 0x1427bd3e4: mov rax, rdi
    rax = v4128;

    // 0x1427bd3f3: mov rax, r13
    rax = v4117;

    // 0x1427bd404: mov rax, rdi
    rax = v4128;

    // 0x1427bd413: mov r8, rbx
    r8 = v5076;

    // 0x1427bd421: mov rax, r13
    rax = v4117;

    // 0x1427bd433: mov rcx, r9
    rcx = v5087;

    // 0x1427bd47f: mov rdx, rbx
    rdx = v5076;

    // 0x1427bd48e: mov rax, r9
    rax = v5087;

    // 0x1427bd4e3: mov rdx, rsi
    rdx = v5546;

    // 0x1427bd4e6: mov r14, rsi
    r14 = v5546;

    // 0x1427bd4e9: xor rdx, rax
    rdx = v5553;

    // 0x1427bd4f0: mov rcx, rdx
    rcx = v5566;

    // 0x1427bd4f7: mov rsi, rdx
    rsi = v5566;

    // 0x1427bd512: mov rdx, r14
    rdx = v5557;

    // 0x1427bd515: xor rdx, rax
    rdx = v5606;

    // 0x1427bd51c: mov rcx, rdx
    rcx = v5617;

    // 0x1427bd523: mov r8, rdx
    r8 = v5617;

    // 0x1427bd537: mov r15, rsi
    r15 = v5602;

    // 0x1427bd565: mov rsi, r14
    rsi = v5557;

    // 0x1427bd56c: mov rdx, r14
    rdx = v5557;

    // 0x1427bd56f: xor rdx, rax
    rdx = v5702;

    // 0x1427bd576: mov rcx, rdx
    rcx = v5726;

    // 0x1427bd57d: mov r8, rdx
    r8 = v5726;

    // 0x1427bd5c3: mov rdx, rsi
    rdx = v5704;

    // 0x1427bd5c6: xor rdx, rax
    rdx = v5820;

    // 0x1427bd5cd: mov rcx, rdx
    rcx = v5831;

    // 0x1427bd5d4: mov r8, rdx
    r8 = v5831;

    // 0x1427bd604: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3900;

    // 0x1427bd60c: mov rax, qword ptr [rbp - 0x38]
    rax = v3960;

    // 0x1427bd610: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4007;

    // 0x1427bd6c0: mov r13, rbx
    r13 = v5076;

    // 0x1427bd936: mov r12, r13
    r12 = v6224;

    // 0x1427bd946: mov rax, r8
    rax = v7267;

    // 0x1427bd94d: or r14, rax
    r14 = v7271;

    // 0x1427bd9a0: or r14, r8
    r14 = v7394;

    // 0x1427bd9ff: or r14, rax
    r14 = v7560;

    // 0x1427bda02: mov r13, qword ptr [rbp - 0x250]
    r13 = v4117;

    // 0x1427bda09: mov rax, r13
    rax = v7583;

    // 0x1427bda10: mov r11, qword ptr [rbp - 0x30]
    r11 = v4128;

    // 0x1427bda14: mov rsi, r11
    rsi = v7594;

    // 0x1427bda21: mov rax, rdi
    rax = v7613;

    // 0x1427bda35: or r14, rax
    r14 = v7617;

    // 0x1427bda3f: mov rdx, r13
    rdx = v7583;

    // 0x1427bda46: mov rcx, r11
    rcx = v7594;

    // 0x1427bda8e: or r14, rax
    r14 = v7749;

    // 0x1427bda9a: mov rax, r13
    rax = v7583;

    // 0x1427bdaa1: mov r10, r11
    r10 = v7594;

    // 0x1427bdaf0: or r14, rax
    r14 = v7915;

    // 0x1427bdaf3: mov rax, r13
    rax = v7583;

    // 0x1427bdafa: mov rcx, r11
    rcx = v7594;

    // 0x1427bdb0a: mov rax, r10
    rax = v7966;

    // 0x1427bdb1e: or r14, rax
    r14 = v7970;

    // 0x1427bdb27: mov rdx, r13
    rdx = v7583;

    // 0x1427bdb34: mov rsi, r11
    rsi = v7594;

    // 0x1427bdb77: or r14, rax
    r14 = v8109;

    // 0x1427bdb81: mov r10, r13
    r10 = v7583;

    // 0x1427bdb88: mov r15, r11
    r15 = v7594;

    // 0x1427bdbda: or r14, rax
    r14 = v8272;

    // 0x1427bdbdd: mov rax, r13
    rax = v7583;

    // 0x1427bdbe4: mov r15, r11
    r15 = v7594;

    // 0x1427bdbe7: mov rsi, r11
    rsi = v7594;

    // 0x1427bdbf4: mov rax, rdi
    rax = v8323;

    // 0x1427bdc08: or r14, rax
    r14 = v8327;

    // 0x1427bdc12: mov rdx, r13
    rdx = v7583;

    // 0x1427bdc19: mov rcx, r11
    rcx = v7594;

    // 0x1427bdc5f: or r14, r8
    r14 = v8459;

    // 0x1427bdc69: mov r8, r13
    r8 = v7583;

    // 0x1427bdc70: mov r10, r11
    r10 = v7594;

    // 0x1427bdcba: or r14, rax
    r14 = v8625;

    // 0x1427bdcc7: mov rdx, r14
    rdx = v8641;

    // 0x1427bdcca: xor rdx, rax
    rdx = v8648;

    // 0x1427bdcd1: mov rcx, rdx
    rcx = v8659;

    // 0x1427bdcd8: mov rsi, rdx
    rsi = v8659;

    // 0x1427bdce9: mov rdi, rsi
    rdi = v8695;

    // 0x1427bdcf6: mov rdx, r14
    rdx = v8641;

    // 0x1427bdcf9: xor rdx, rax
    rdx = v8701;

    // 0x1427bdd00: mov rcx, rdx
    rcx = v8712;

    // 0x1427bdd07: mov rsi, rdx
    rsi = v8712;

    // 0x1427bdd4d: mov rdx, r14
    rdx = v8641;

    // 0x1427bdd50: xor rdx, rax
    rdx = v8816;

    // 0x1427bdd57: mov rcx, rdx
    rcx = v8827;

    // 0x1427bdd5e: mov rsi, rdx
    rsi = v8827;

    // 0x1427bdd94: mov rax, qword ptr [rbp - 0x178]
    rax = v5164;

    // 0x1427bdd9b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5137;

    // 0x1427bddaa: mov r8, rax
    r8 = v8951;

    // 0x1427bddb5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5203;

    // 0x1427bddbc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5252;

    // 0x1427bde0a: mov rax, r12
    rax = v7248;

    // 0x1427bde11: mov r11, r9
    r11 = v5087;

    // 0x1427bde14: mov rcx, r9
    rcx = v5087;

    // 0x1427bde37: mov rsi, r12
    rsi = v7248;

    // 0x1427bde3e: mov rax, r9
    rax = v5087;

    // 0x1427bde7e: mov rdi, r12
    rdi = v7248;

    // 0x1427bded0: mov rax, r11
    rax = v9159;

    // 0x1427bded7: mov rdx, r12
    rdx = v7248;

    // 0x1427bdefc: mov rax, r13
    rax = v7583;

    // 0x1427bdf0a: mov rcx, r15
    rcx = v8304;

    // 0x1427bdf4e: mov rdi, r11
    rdi = v9159;

    // 0x1427bdf55: mov r10, r12
    r10 = v7248;

    // 0x1427bdfa1: mov rdi, r11
    rdi = v9159;

    // 0x1427bdfd0: mov r10, r13
    r10 = v7583;

    // 0x1427bdfff: mov rdx, r15
    rdx = v8304;

    // 0x1427be00b: mov r15, r12
    r15 = v7248;

    // 0x1427be05b: mov r12, qword ptr [rbp - 0x248]
    r12 = v9159;

    // 0x1427be0b6: mov rdi, r15
    rdi = v10000;

    // 0x1427be0b9: mov rax, r15
    rax = v10000;

    // 0x1427be0c0: mov r15, r12
    r15 = v10131;

    // 0x1427be0c3: mov rdx, r12
    rdx = v10131;

    // 0x1427be0cf: mov rax, rsi
    rax = v10313;

    // 0x1427be0d6: or rbx, rax
    rbx = v10317;

    // 0x1427be0de: mov rcx, rdi
    rcx = v10283;

    // 0x1427be0e1: mov r9, rdi
    r9 = v10283;

    // 0x1427be0ef: mov rax, r12
    rax = v10131;

    // 0x1427be135: or rbx, rdi
    rbx = v10462;

    // 0x1427be13c: mov rdi, r9
    rdi = v10348;

    // 0x1427be143: mov r9, r12
    r9 = v10131;

    // 0x1427be196: or rbx, rax
    rbx = v10628;

    // 0x1427be1a4: mov rax, rcx
    rax = v10654;

    // 0x1427be1b8: or rbx, rax
    rbx = v10658;

    // 0x1427be201: or rbx, rsi
    rbx = v10789;

    // 0x1427be25a: or rbx, rax
    rbx = v10937;

    // 0x1427be265: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5906;

    // 0x1427be273: mov rax, r9
    rax = v10965;

    // 0x1427be287: or rbx, rax
    rbx = v10969;

    // 0x1427be2a5: mov r10, rdi
    r10 = v10955;

    // 0x1427be2eb: or rbx, r9
    rbx = v11127;

    // 0x1427be343: or rbx, rax
    rbx = v11267;

    // 0x1427be346: mov r9, qword ptr [rbp - 0x170]
    r9 = v10283;

    // 0x1427be360: mov rax, rdx
    rax = v11320;

    // 0x1427be363: mov r8, rdx
    r8 = v11320;

    // 0x1427be377: or rbx, rax
    rbx = v11326;

    // 0x1427be380: mov rsi, r9
    rsi = v11290;

    // 0x1427be383: mov r10, r9
    r10 = v11290;

    // 0x1427be38f: mov rax, r12
    rax = v10131;

    // 0x1427be3d5: or rbx, r9
    rbx = v11478;

    // 0x1427be3e2: mov r9, r12
    r9 = v10131;

    // 0x1427be42e: or rbx, rax
    rbx = v11627;

    // 0x1427be43b: mov rsi, rbx
    rsi = v11634;

    // 0x1427be43e: xor rsi, rax
    rsi = v11641;

    // 0x1427be445: mov rcx, rsi
    rcx = v11652;

    // 0x1427be44c: mov rdx, rsi
    rdx = v11652;

    // 0x1427be467: mov rdi, rbx
    rdi = v11634;

    // 0x1427be46a: xor rdi, rsi
    rdi = v11692;

    // 0x1427be471: mov rcx, rdi
    rcx = v11703;

    // 0x1427be478: mov rax, rdi
    rax = v11703;

    // 0x1427be48c: mov r8, rax
    r8 = v11739;

    // 0x1427be4bb: mov rsi, rbx
    rsi = v11634;

    // 0x1427be4be: xor rsi, rdx
    rsi = v11798;

    // 0x1427be4c5: mov rcx, rsi
    rcx = v11809;

    // 0x1427be4cc: mov rdi, rsi
    rdi = v11809;

    // 0x1427be4e0: mov r10, r8
    r10 = v11750;

    // 0x1427be519: mov rsi, r14
    rsi = v8641;

    // 0x1427be51c: xor rsi, rdx
    rsi = v11917;

    // 0x1427be523: mov rcx, rsi
    rcx = v11928;

    // 0x1427be52a: mov rdi, rsi
    rdi = v11928;

    // 0x1427be571: mov rsi, rbx
    rsi = v11634;

    // 0x1427be574: xor rsi, rdx
    rsi = v12023;

    // 0x1427be57b: mov rcx, rsi
    rcx = v12034;

    // 0x1427be582: mov rdi, rsi
    rdi = v12034;

    // 0x1427be5da: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4094;

    // 0x1427be5e1: imul rsi, rcx
    rsi = v12172;

    // 0x1427be5e5: mov r11, rcx
    r11 = v12165;

    // 0x1427be5ef: mov rax, r10
    rax = v12180;

    // 0x1427be5fc: mov rcx, rax
    rcx = v12186;

    // 0x1427be5ff: sub rcx, rsi
    rcx = t10;

    // 0x1427be602: add rsi, r13
    rsi = t11;

    // 0x1427be605: mov r12, qword ptr [rbp - 0x40]
    r12 = v2873;

    // 0x1427be60d: movzx edi, word ptr [rcx + rsi]
    rdi = t12;

    // 0x1427be611: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2875;

    // 0x1427be625: mov r15, qword ptr [rbp - 0x58]
    r15 = v2831;

    // 0x1427be63c: imul rsi, r11
    rsi = v12253;

    // 0x1427be640: mov rdx, rax
    rdx = v12186;

    // 0x1427be651: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2983;

    // 0x1427be658: mov rsi, r8
    rsi = v12289;

    // 0x1427be65b: shr rsi, 0x28
    rsi = t13;

    // 0x1427be65f: add r8, 0x18
    r8 = t14;

    // 0x1427be66d: and r8, r9
    r8 = t15;

    // 0x1427be674: adc esi, 0
    rsi = t16;

    // 0x1427be677: shl rsi, 0x28
    rsi = t17;

    // 0x1427be67b: or rsi, r8
    rsi = t18;

    // 0x1427be67e: mov r8, rdx
    r8 = v12287;

    // 0x1427be684: lea rdi, [rdx + rdi*4]
    rdi = t19;

    // 0x1427be688: and rdi, r9
    rdi = t20;

    // 0x1427be692: adc edx, 0
    rdx = t21;

    // 0x1427be695: shl rdx, 0x28
    rdx = t22;

    // 0x1427be699: sub rdi, rsi
    rdi = t23;

    // 0x1427be69c: add rdi, rdx
    rdi = t24;

    // 0x1427be69f: imul rdi, r11
    rdi = v12405;

    // 0x1427be6a3: mov rdx, r10
    rdx = v12180;

    // 0x1427be6a6: sub rdx, rsi
    rdx = t25;

    // 0x1427be6a9: add rsi, rdi
    rsi = t26;

    // 0x1427be6ac: sub rdx, rdi
    rdx = t27;

    // 0x1427be6d7: mov r9, r11
    r9 = v12178;

    // 0x1427be6da: imul rsi, r11
    rsi = v12479;

    // 0x1427be6de: mov r10, rax
    r10 = v12186;

    // 0x1427be6e1: mov rdx, rax
    rdx = v12186;

    // 0x1427be716: imul rsi, r11
    rsi = v12549;

    // 0x1427be71a: mov rdx, rax
    rdx = v12186;

    // 0x1427be748: imul rsi, r11
    rsi = v12613;

    // 0x1427be750: mov rdx, rax
    rdx = v12186;

    // 0x1427be76b: imul rdi, qword ptr [rbp - 0x88]
    rdi = t28;

    // 0x1427be773: add rdi, qword ptr [rdx + rsi]
    rdi = v12662;

    // 0x1427be788: mov rsi, r15
    rsi = v12234;

    // 0x1427be891: imul rax, r9
    rax = v12706;

    // 0x1427be895: mov r9, r10
    r9 = v12493;

    // 0x1427be8b6: mov rax, qword ptr [rbp - 0x90]
    rax = v3812;

    // 0x1427be8bd: imul r11, rax
    r11 = v12771;

    // 0x1427be8c4: imul rdi, rax
    rdi = v12798;

    // 0x1427be8cb: imul r12, rax
    r12 = v12825;

    // 0x1427be8d2: imul r8, rax
    r8 = v12852;

    // 0x1427be8d9: imul r15, rax
    r15 = v12879;

    // 0x1427be8e0: imul r13, rax
    r13 = v12906;

    // 0x1427be8e7: imul rcx, rax
    rcx = v12933;

    // 0x1427be8ee: mov rdx, rcx
    rdx = v13064;

    // 0x1427be90b: mov rax, qword ptr [rbp - 0x40]
    rax = v2873;

    // 0x1427be97b: mov rax, qword ptr [rbp - 0xd0]
    rax = v2996;

    // 0x1427be982: imul r10, rax
    r10 = t29;

    // 0x1427be986: mov r9, qword ptr [rbp - 0x50]
    r9 = v12447;

    // 0x1427be98a: lea rcx, [r9 + r10]
    rcx = v13241;

    // 0x1427be98e: shr r10, 0x28
    r10 = t30;

    // 0x1427be99c: and rcx, rdx
    rcx = t31;

    // 0x1427be9a2: adc r10d, 0
    r10 = t32;

    // 0x1427be9aa: mov r8d, r10d
    r8 = t32;

    // 0x1427be9ad: sbb r8d, -1
    r8 = t33;

    // 0x1427be9cb: shl r10, 0x28
    r10 = t34;

    // 0x1427be9cf: or r10, rcx
    r10 = t35;

    // 0x1427be9d2: dec r8d
    r8 = t36;

    // 0x1427be9d5: shr r8d, 0x17
    r8 = t37;

    // 0x1427be9d9: and r8d, 1
    r8 = t38;

    // 0x1427be9dd: mov r9, rsi
    r9 = v13312;

    // 0x1427be9e0: add r9, rax
    r9 = t39;

    // 0x1427be9e3: shr r9, 0x3f
    r9 = t40;

    // 0x1427be9e7: mov edx, r9d
    rdx = t41;

    // 0x1427be9ea: and dl, r8b
    rdx = t42;

    // 0x1427be9f7: mov r11, r10
    r11 = v13327;

    // 0x1427be9fa: xor r11, rdi
    r11 = t43;

    // 0x1427be9fd: imul r11, rdi
    r11 = t44;

    // 0x1427bea01: mov rcx, r11
    rcx = v13396;

    // 0x1427bea04: shr rcx, 0x3c
    rcx = t45;

    // 0x1427bea08: mov r15, r11
    r15 = v13396;

    // 0x1427bea0b: shr r15, 0x20
    r15 = t46;

    // 0x1427bea0f: shr r15, cl
    r15 = t47;

    // 0x1427bea12: xor dl, r8b
    rdx = t48;

    // 0x1427bea15: xor r15, r11
    r15 = t49;

    // 0x1427bea18: imul r15, rdi
    r15 = t50;

    // 0x1427bea26: mov r8, r10
    r8 = v13327;

    // 0x1427bea29: xor r8, rdi
    r8 = t51;

    // 0x1427bea2c: imul r8, rdi
    r8 = t52;

    // 0x1427bea30: mov rcx, r8
    rcx = v13454;

    // 0x1427bea33: shr rcx, 0x3c
    rcx = t53;

    // 0x1427bea37: mov r11, r8
    r11 = v13454;

    // 0x1427bea3a: shr r11, 0x20
    r11 = t54;

    // 0x1427bea3e: shr r11, cl
    r11 = t55;

    // 0x1427bea41: xor r11, r8
    r11 = t56;

    // 0x1427bea44: imul r11, rdi
    r11 = t57;

    // 0x1427bea48: xor r15, r11
    r15 = t58;

    // 0x1427bea55: xor rdi, r15
    rdi = t59;

    // 0x1427bea62: mov r15, r10
    r15 = v13327;

    // 0x1427bea65: xor r15, r8
    r15 = t60;

    // 0x1427bea68: imul r15, r8
    r15 = t61;

    // 0x1427bea6c: mov rcx, r15
    rcx = v13521;

    // 0x1427bea6f: shr rcx, 0x3c
    rcx = t62;

    // 0x1427bea73: mov r12, r15
    r12 = v13521;

    // 0x1427bea76: shr r12, 0x20
    r12 = t63;

    // 0x1427bea7a: shr r12, cl
    r12 = t64;

    // 0x1427bea7d: xor r12, r15
    r12 = t65;

    // 0x1427bea80: imul r12, r8
    r12 = t66;

    // 0x1427bea84: xor r12, r11
    r12 = t67;

    // 0x1427bea91: xor r8, r12
    r8 = t68;

    // 0x1427bea9e: xor r10, r15
    r10 = t69;

    // 0x1427beaa1: imul r10, r15
    r10 = t70;

    // 0x1427beaa5: mov rcx, r10
    rcx = v13586;

    // 0x1427beaa8: shr rcx, 0x3c
    rcx = t71;

    // 0x1427beaac: mov r12, r10
    r12 = v13586;

    // 0x1427beaaf: shr r12, 0x20
    r12 = t72;

    // 0x1427beab3: shr r12, cl
    r12 = t73;

    // 0x1427beab6: or r8, rdi
    r8 = t74;

    // 0x1427beab9: xor r12, r10
    r12 = t75;

    // 0x1427beabc: imul r12, r15
    r12 = t76;

    // 0x1427beac0: xor r12, r11
    r12 = t77;

    // 0x1427beacd: xor rcx, r12
    rcx = t78;

    // 0x1427bead0: or rcx, r8
    rcx = t79;

    // 0x1427bead3: setne r8b
    r8 = t80;

    // 0x1427beae1: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2983;

    // 0x1427beae8: mov r11, r13
    r11 = v13660;

    // 0x1427beaeb: xor r11, rdi
    r11 = t81;

    // 0x1427beaee: imul r11, rdi
    r11 = t82;

    // 0x1427beaf2: mov rcx, r11
    rcx = v13671;

    // 0x1427beaf5: shr rcx, 0x3c
    rcx = t83;

    // 0x1427beaf9: mov r10, r11
    r10 = v13671;

    // 0x1427beafc: shr r10, 0x20
    r10 = t84;

    // 0x1427beb00: shr r10, cl
    r10 = t85;

    // 0x1427beb0d: mov r12, r13
    r12 = v13660;

    // 0x1427beb10: mov rax, r13
    rax = v13660;

    // 0x1427beb13: xor r12, r15
    r12 = t86;

    // 0x1427beb16: imul r12, r15
    r12 = t87;

    // 0x1427beb1a: mov rcx, r12
    rcx = v13713;

    // 0x1427beb1d: shr rcx, 0x3c
    rcx = t88;

    // 0x1427beb21: mov r13, r12
    r13 = v13713;

    // 0x1427beb24: shr r13, 0x20
    r13 = t89;

    // 0x1427beb28: shr r13, cl
    r13 = t90;

    // 0x1427beb2b: xor r10, r11
    r10 = t91;

    // 0x1427beb2e: imul r10, rdi
    r10 = t92;

    // 0x1427beb32: xor r13, r12
    r13 = t93;

    // 0x1427beb35: imul r13, r15
    r13 = t94;

    // 0x1427beb39: not dl
    rdx = t95;

    // 0x1427beb3b: and r8b, dl
    r8 = t96;

    // 0x1427beb3e: and r9b, r8b
    r9 = t97;

    // 0x1427beb41: xor r9b, r8b
    r9 = t98;

    // 0x1427beb44: movzx edx, r9b
    rdx = t99;

    // 0x1427beb5d: imul rcx, rdx
    rcx = t100;

    // 0x1427beb68: xor r13, r10
    r13 = t101;

    // 0x1427beb78: sete r15b
    r15 = t102;

    // 0x1427beb8a: mov rdi, rax
    rdi = v13704;

    // 0x1427beb8d: xor rdi, rdx
    rdi = t103;

    // 0x1427beb90: imul rdi, rdx
    rdi = t104;

    // 0x1427beb94: mov rcx, rdi
    rcx = v13861;

    // 0x1427beb97: shr rcx, 0x3c
    rcx = t105;

    // 0x1427beb9b: mov r8, rdi
    r8 = v13861;

    // 0x1427beb9e: shr r8, 0x20
    r8 = t106;

    // 0x1427beba2: shr r8, cl
    r8 = t107;

    // 0x1427beba5: xor r8, rdi
    r8 = t108;

    // 0x1427beba8: imul r8, rdx
    r8 = t109;

    // 0x1427bebac: xor r8, r10
    r8 = t110;

    // 0x1427bebbe: sete dl
    rdx = t111;

    // 0x1427bebc1: mov r11, rdx
    r11 = v13925;

    // 0x1427bebd5: mov rdi, rax
    rdi = v13704;

    // 0x1427bebd8: mov r9, rax
    r9 = v13704;

    // 0x1427bebdb: xor rdi, rdx
    rdi = t112;

    // 0x1427bebde: imul rdi, rdx
    rdi = t113;

    // 0x1427bebe2: mov rcx, rdi
    rcx = v13953;

    // 0x1427bebe5: shr rcx, 0x3c
    rcx = t114;

    // 0x1427bebe9: mov r8, rdi
    r8 = v13953;

    // 0x1427bebec: shr r8, 0x20
    r8 = t115;

    // 0x1427bebf0: shr r8, cl
    r8 = t116;

    // 0x1427bebf3: xor r8, rdi
    r8 = t117;

    // 0x1427bebf6: imul r8, rdx
    r8 = t118;

    // 0x1427bebfa: mov edx, r11d
    rdx = t119;

    // 0x1427bebfd: and dl, r15b
    rdx = t120;

    // 0x1427bec00: xor r8, r10
    r8 = t121;

    // 0x1427bec12: sete al
    rax = t122;

    // 0x1427bec25: xor r9, rdi
    r9 = t123;

    // 0x1427bec28: imul r9, rdi
    r9 = t124;

    // 0x1427bec2c: mov rcx, r9
    rcx = v14045;

    // 0x1427bec2f: shr rcx, 0x3c
    rcx = t125;

    // 0x1427bec33: mov r8, r9
    r8 = v14045;

    // 0x1427bec36: shr r8, 0x20
    r8 = t126;

    // 0x1427bec3a: shr r8, cl
    r8 = t127;

    // 0x1427bec3d: xor r8, r9
    r8 = t128;

    // 0x1427bec40: imul r8, rdi
    r8 = t129;

    // 0x1427bec44: xor r8, r10
    r8 = t130;

    // 0x1427bec51: xor r14, rdi
    r14 = v14092;

    // 0x1427bec58: mov rcx, r14
    rcx = v14101;

    // 0x1427bec5f: mov r9, r14
    r9 = v14101;

    // 0x1427bec73: add r15, r8
    r15 = t131;

    // 0x1427bec80: mov r11, qword ptr [rbp - 0x70]
    r11 = v5557;

    // 0x1427bec84: xor r11, r10
    r11 = v14140;

    // 0x1427bec8b: mov rcx, r11
    rcx = v14151;

    // 0x1427bec92: mov r8, r11
    r8 = v14151;

    // 0x1427becc0: xor rbx, rdi
    rbx = v14215;

    // 0x1427becc7: mov rcx, rbx
    rcx = v14224;

    // 0x1427becce: mov r10, rbx
    r10 = v14224;

    // 0x1427becff: movzx ecx, dl
    rcx = t132;

    // 0x1427bed02: and ecx, eax
    rcx = t133;

    // 0x1427bed1c: imul r12, qword ptr [rbp - 0x30]
    r12 = t134;

    // 0x1427bed21: add r15, r12
    r15 = t135;

    // 0x1427bed24: imul r15, rcx
    r15 = t136;

    // 0x1427bed2f: sub r12, r15
    r12 = t137;

    // 0x1427bed32: add rsi, r12
    rsi = t138;

    // 0x1427bed35: imul rsi, qword ptr [rbp - 0x38]
    rsi = v14372;

    // 0x1427bed41: mov rax, qword ptr [rbp - 0x40]
    rax = v2873;

    // 0x1427bed48: mov rcx, r12
    rcx = v14364;

    // 0x1427bed4b: sub rcx, rsi
    rcx = t139;

    // 0x1427bed61: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3061;

    // 0x1427bed65: mov rcx, rdx
    rcx = v14453;

    // 0x1427bed68: shr rcx, 0x30
    rcx = t140;

    // 0x1427bed6c: mov rax, rdx
    rax = v14453;

    // 0x1427bed6f: shr rax, 0x18
    rax = t141;

    // 0x1427bed73: mov esi, eax
    rsi = t142;

    // 0x1427bed7a: and esi, edi
    rsi = t143;

    // 0x1427bed7c: mov ebx, edx
    rbx = t144;

    // 0x1427bed7e: and ebx, edi
    rbx = t145;

    // 0x1427bed80: mov r11, qword ptr [rbp - 0x100]
    r11 = v3233;

    // 0x1427bed90: sub edx, r11d
    rdx = t146;

    // 0x1427bed93: and edx, edi
    rdx = t147;

    // 0x1427beda7: mov r8, qword ptr [rbp - 0x130]
    r8 = v3272;

    // 0x1427bedca: add eax, r8d
    rax = t148;

    // 0x1427bedcd: mov r10d, eax
    r10 = t148;

    // 0x1427bedd0: and r10d, ebx
    r10 = t149;

    // 0x1427bee0e: sub ecx, r8d
    rcx = t150;

    // 0x1427bee11: add ecx, r10d
    rcx = t150;

    // 0x1427bee14: mov edi, ecx
    rdi = t150;

    // 0x1427bee1b: and edi, esi
    rdi = t151;

    // 0x1427bee1d: shr edi, 0xf
    rdi = t152;

    // 0x1427bee20: mov r9, qword ptr [rbp - 0x20]
    r9 = v3061;

    // 0x1427bee24: shr r9, 0x3f
    r9 = t153;

    // 0x1427bee2c: mov rsi, r11
    rsi = v14497;

    // 0x1427bee3d: xor r10b, r9b
    r10 = t154;

    // 0x1427bee40: mov esi, r9d
    rsi = t155;

    // 0x1427bee43: xor sil, dil
    rsi = t156;

    // 0x1427bee46: and sil, r10b
    rsi = t157;

    // 0x1427bee49: xor sil, dil
    rsi = t158;

    // 0x1427bee4c: shl rax, 0x18
    rax = t159;

    // 0x1427bee50: or rdx, rax
    rdx = t160;

    // 0x1427bee53: shl rcx, 0x30
    rcx = t161;

    // 0x1427bee61: and rdx, rax
    rdx = t162;

    // 0x1427bee64: or rdx, rcx
    rdx = t163;

    // 0x1427bee71: mov rax, rdx
    rax = v14859;

    // 0x1427bee74: xor rax, r9
    rax = t164;

    // 0x1427bee77: imul rax, r9
    rax = t165;

    // 0x1427bee7b: mov rcx, rax
    rcx = v14877;

    // 0x1427bee7e: shr rcx, 0x3c
    rcx = t166;

    // 0x1427bee82: mov r14, rax
    r14 = v14877;

    // 0x1427bee85: shr r14, 0x20
    r14 = t167;

    // 0x1427bee89: shr r14, cl
    r14 = t168;

    // 0x1427bee8c: xor r14, rax
    r14 = t169;

    // 0x1427bee99: mov rbx, rdx
    rbx = v14859;

    // 0x1427bee9c: xor rbx, rdi
    rbx = t170;

    // 0x1427bee9f: imul rbx, rdi
    rbx = t171;

    // 0x1427beea3: mov rcx, rbx
    rcx = v14924;

    // 0x1427beea6: shr rcx, 0x3c
    rcx = t172;

    // 0x1427beeaa: mov rax, rbx
    rax = v14924;

    // 0x1427beead: shr rax, 0x20
    rax = t173;

    // 0x1427beeb1: shr rax, cl
    rax = t174;

    // 0x1427beeb4: imul r14, r9
    r14 = t175;

    // 0x1427beeb8: xor rax, rbx
    rax = t176;

    // 0x1427beebb: imul rax, rdi
    rax = t177;

    // 0x1427beebf: xor r14, rax
    r14 = t178;

    // 0x1427beecc: mov r9, rdx
    r9 = v14859;

    // 0x1427beecf: xor r9, rdi
    r9 = t179;

    // 0x1427beed2: imul r9, rdi
    r9 = t180;

    // 0x1427beed6: mov rcx, r9
    rcx = v14986;

    // 0x1427beed9: shr rcx, 0x3c
    rcx = t181;

    // 0x1427beedd: mov rbx, r9
    rbx = v14986;

    // 0x1427beee0: shr rbx, 0x20
    rbx = t182;

    // 0x1427beee4: shr rbx, cl
    rbx = t183;

    // 0x1427beef1: xor rcx, r14
    rcx = t184;

    // 0x1427beef4: xor rbx, r9
    rbx = t185;

    // 0x1427beef7: imul rbx, rdi
    rbx = t186;

    // 0x1427beefb: xor rbx, rax
    rbx = t187;

    // 0x1427bef08: xor rdi, rbx
    rdi = t188;

    // 0x1427bef0b: or rdi, rcx
    rdi = t189;

    // 0x1427bef18: xor rdx, r9
    rdx = t190;

    // 0x1427bef1b: imul rdx, r9
    rdx = t191;

    // 0x1427bef1f: mov rcx, rdx
    rcx = v15067;

    // 0x1427bef22: shr rcx, 0x3c
    rcx = t192;

    // 0x1427bef26: mov rbx, rdx
    rbx = v15067;

    // 0x1427bef29: shr rbx, 0x20
    rbx = t193;

    // 0x1427bef2d: shr rbx, cl
    rbx = t194;

    // 0x1427bef30: xor rbx, rdx
    rbx = t195;

    // 0x1427bef33: imul rbx, r9
    rbx = t196;

    // 0x1427bef37: xor rbx, rax
    rbx = t197;

    // 0x1427bef44: xor rax, rbx
    rax = t198;

    // 0x1427bef47: or rax, rdi
    rax = t199;

    // 0x1427bef4a: not sil
    rsi = t200;

    // 0x1427bef4d: setne al
    rax = t201;

    // 0x1427bef50: and al, sil
    rax = t202;

    // 0x1427bef53: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14758;

    // 0x1427bef57: xor cl, al
    rcx = t203;

    // 0x1427bef59: and cl, r10b
    rcx = t204;

    // 0x1427bef5c: xor cl, al
    rcx = t205;

    // 0x1427bef5e: movzx eax, cl
    rax = t206;

    // 0x1427bef68: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14406;

    // 0x1427bef6c: sub rcx, qword ptr [rbp - 0x48]
    rcx = v15186;

    // 0x1427bef7e: add rbx, rcx
    rbx = t207;

    // 0x1427bef85: mov r14, qword ptr [rbp - 0x150]
    r14 = v3087;

    // 0x1427bef8c: mov rcx, r14
    rcx = v15221;

    // 0x1427bef8f: shr rcx, 0x30
    rcx = t208;

    // 0x1427bef93: mov rdi, r14
    rdi = v15221;

    // 0x1427bef96: shr rdi, 0x18
    rdi = t209;

    // 0x1427bef9a: mov eax, r14d
    rax = t210;

    // 0x1427bef9d: sub eax, r11d
    rax = t210;

    // 0x1427befa6: and eax, r10d
    rax = t211;

    // 0x1427befae: seta dl
    rdx = t212;

    // 0x1427befb1: lea esi, [rdx + rdi]
    rsi = t213;

    // 0x1427befb4: sub edi, dword ptr [rbp - 0x18]
    rdi = t214;

    // 0x1427befb7: add edi, edx
    rdi = t215;

    // 0x1427befb9: mov r9d, edi
    r9 = t215;

    // 0x1427befbc: and r9d, r10d
    r9 = t216;

    // 0x1427befc5: seta r10b
    r10 = t217;

    // 0x1427befd2: sete r9b
    r9 = t218;

    // 0x1427befd6: and r9d, edx
    r9 = t219;

    // 0x1427befd9: or r9d, r10d
    r9 = t220;

    // 0x1427befdc: sub ecx, r8d
    rcx = t221;

    // 0x1427befdf: add ecx, r9d
    rcx = t222;

    // 0x1427befe2: mov esi, ecx
    rsi = t222;

    // 0x1427befe9: and esi, edx
    rsi = t223;

    // 0x1427befeb: shr esi, 0xf
    rsi = t224;

    // 0x1427befee: mov r11, r14
    r11 = v15221;

    // 0x1427beff1: shr r11, 0x3f
    r11 = t225;

    // 0x1427beff5: mov r14, qword ptr [rbp - 0x148]
    r14 = v14778;

    // 0x1427beffc: xor r14b, r11b
    r14 = t226;

    // 0x1427befff: mov edx, r11d
    rdx = t227;

    // 0x1427bf002: xor dl, sil
    rdx = t228;

    // 0x1427bf005: and dl, r14b
    rdx = t229;

    // 0x1427bf008: xor dl, sil
    rdx = t230;

    // 0x1427bf00b: shl rdi, 0x18
    rdi = t231;

    // 0x1427bf00f: or rax, rdi
    rax = t232;

    // 0x1427bf012: shl rcx, 0x30
    rcx = t233;

    // 0x1427bf020: and rax, r13
    rax = t234;

    // 0x1427bf023: or rax, rcx
    rax = t235;

    // 0x1427bf030: mov r8, rax
    r8 = v15469;

    // 0x1427bf033: xor r8, rdi
    r8 = t236;

    // 0x1427bf036: imul r8, rdi
    r8 = t237;

    // 0x1427bf03a: mov rcx, r8
    rcx = v15487;

    // 0x1427bf03d: shr rcx, 0x3c
    rcx = t238;

    // 0x1427bf041: mov rsi, r8
    rsi = v15487;

    // 0x1427bf044: shr rsi, 0x20
    rsi = t239;

    // 0x1427bf048: shr rsi, cl
    rsi = t240;

    // 0x1427bf04b: xor rsi, r8
    rsi = t241;

    // 0x1427bf058: mov r10, rax
    r10 = v15469;

    // 0x1427bf05b: xor r10, r9
    r10 = t242;

    // 0x1427bf05e: imul r10, r9
    r10 = t243;

    // 0x1427bf062: mov rcx, r10
    rcx = v15534;

    // 0x1427bf065: shr rcx, 0x3c
    rcx = t244;

    // 0x1427bf069: mov r8, r10
    r8 = v15534;

    // 0x1427bf06c: shr r8, 0x20
    r8 = t245;

    // 0x1427bf070: shr r8, cl
    r8 = t246;

    // 0x1427bf073: imul rsi, rdi
    rsi = t247;

    // 0x1427bf077: xor r8, r10
    r8 = t248;

    // 0x1427bf07a: imul r8, r9
    r8 = t249;

    // 0x1427bf07e: xor r8, rsi
    r8 = t250;

    // 0x1427bf08b: mov r9, rax
    r9 = v15469;

    // 0x1427bf08e: xor r9, rdi
    r9 = t251;

    // 0x1427bf091: imul r9, rdi
    r9 = t252;

    // 0x1427bf095: mov rcx, r9
    rcx = v15596;

    // 0x1427bf098: shr rcx, 0x3c
    rcx = t253;

    // 0x1427bf09c: mov r10, r9
    r10 = v15596;

    // 0x1427bf09f: shr r10, 0x20
    r10 = t254;

    // 0x1427bf0a3: shr r10, cl
    r10 = t255;

    // 0x1427bf0b0: xor rcx, r8
    rcx = t256;

    // 0x1427bf0b3: xor r10, r9
    r10 = t257;

    // 0x1427bf0b6: imul r10, rdi
    r10 = t258;

    // 0x1427bf0ba: xor r10, rsi
    r10 = t259;

    // 0x1427bf0c7: xor rdi, r10
    rdi = t260;

    // 0x1427bf0ca: or rdi, rcx
    rdi = t261;

    // 0x1427bf0d7: xor rax, r8
    rax = t262;

    // 0x1427bf0da: imul rax, r8
    rax = t263;

    // 0x1427bf0de: mov rcx, rax
    rcx = v15677;

    // 0x1427bf0e1: shr rcx, 0x3c
    rcx = t264;

    // 0x1427bf0e5: mov r9, rax
    r9 = v15677;

    // 0x1427bf0e8: shr r9, 0x20
    r9 = t265;

    // 0x1427bf0ec: shr r9, cl
    r9 = t266;

    // 0x1427bf0ef: xor r9, rax
    r9 = t267;

    // 0x1427bf0f2: imul r9, r8
    r9 = t268;

    // 0x1427bf0f6: xor r9, rsi
    r9 = t269;

    // 0x1427bf103: xor rax, r9
    rax = t270;

    // 0x1427bf106: or rax, rdi
    rax = t271;

    // 0x1427bf109: not dl
    rdx = t272;

    // 0x1427bf10b: setne al
    rax = t273;

    // 0x1427bf10e: and al, dl
    rax = t274;

    // 0x1427bf11a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3074;

    // 0x1427bf121: mov rdi, r9
    rdi = v15753;

    // 0x1427bf124: xor rdi, rdx
    rdi = t275;

    // 0x1427bf127: imul rdi, rdx
    rdi = t276;

    // 0x1427bf12b: mov rcx, rdi
    rcx = v15764;

    // 0x1427bf12e: shr rcx, 0x3c
    rcx = t277;

    // 0x1427bf132: mov rsi, rdi
    rsi = v15764;

    // 0x1427bf135: shr rsi, 0x20
    rsi = t278;

    // 0x1427bf139: shr rsi, cl
    rsi = t279;

    // 0x1427bf13c: xor r11b, al
    r11 = t280;

    // 0x1427bf13f: and r11b, r14b
    r11 = t281;

    // 0x1427bf142: xor rsi, rdi
    rsi = t282;

    // 0x1427bf145: imul rsi, rdx
    rsi = t283;

    // 0x1427bf153: mov r8, r9
    r8 = v15753;

    // 0x1427bf156: xor r8, rdi
    r8 = t284;

    // 0x1427bf159: imul r8, rdi
    r8 = t285;

    // 0x1427bf15d: mov rcx, r8
    rcx = v15829;

    // 0x1427bf160: shr rcx, 0x3c
    rcx = t286;

    // 0x1427bf164: mov rdx, r8
    rdx = v15829;

    // 0x1427bf167: shr rdx, 0x20
    rdx = t287;

    // 0x1427bf16b: shr rdx, cl
    rdx = t288;

    // 0x1427bf16e: xor rdx, r8
    rdx = t289;

    // 0x1427bf171: imul rdx, rdi
    rdx = t290;

    // 0x1427bf175: xor r11b, al
    r11 = t291;

    // 0x1427bf178: movzx eax, r11b
    rax = t292;

    // 0x1427bf182: mov r8, qword ptr [rbp - 0x40]
    r8 = v2873;

    // 0x1427bf189: mov r14, qword ptr [rbp - 0x10]
    r14 = v15188;

    // 0x1427bf18d: sub r14, rbx
    r14 = v15896;

    // 0x1427bf194: mov r11, rax
    r11 = v15889;

    // 0x1427bf19b: xor rsi, rdx
    rsi = t293;

    // 0x1427bf1ab: sete r10b
    r10 = t294;

    // 0x1427bf1bd: mov rsi, r9
    rsi = v15753;

    // 0x1427bf1c0: xor rsi, rax
    rsi = t295;

    // 0x1427bf1c3: imul rsi, rax
    rsi = t296;

    // 0x1427bf1c7: mov rcx, rsi
    rcx = v15957;

    // 0x1427bf1ca: shr rcx, 0x3c
    rcx = t297;

    // 0x1427bf1ce: mov rdi, rsi
    rdi = v15957;

    // 0x1427bf1d1: shr rdi, 0x20
    rdi = t298;

    // 0x1427bf1d5: shr rdi, cl
    rdi = t299;

    // 0x1427bf1d8: xor rdi, rsi
    rdi = t300;

    // 0x1427bf1db: imul rdi, rax
    rdi = t301;

    // 0x1427bf1df: xor rdi, rdx
    rdi = t302;

    // 0x1427bf1ef: sete al
    rax = t303;

    // 0x1427bf202: mov rsi, r9
    rsi = v15753;

    // 0x1427bf205: xor rsi, rcx
    rsi = t304;

    // 0x1427bf208: imul rsi, rcx
    rsi = t305;

    // 0x1427bf20c: mov r9, rcx
    r9 = v16020;

    // 0x1427bf20f: mov rcx, rsi
    rcx = v16031;

    // 0x1427bf212: shr rcx, 0x3c
    rcx = t306;

    // 0x1427bf216: mov rdi, rsi
    rdi = v16031;

    // 0x1427bf219: shr rdi, 0x20
    rdi = t307;

    // 0x1427bf21d: shr rdi, cl
    rdi = t308;

    // 0x1427bf220: xor rdi, rsi
    rdi = t309;

    // 0x1427bf223: imul rdi, r9
    rdi = t310;

    // 0x1427bf227: xor rdi, rdx
    rdi = t311;

    // 0x1427bf22a: mov ecx, eax
    rcx = t312;

    // 0x1427bf22c: and cl, r10b
    rcx = t313;

    // 0x1427bf23c: sete al
    rax = t314;

    // 0x1427bf242: and cl, al
    rcx = t315;

    // 0x1427bf244: movzx eax, cl
    rax = t316;

    // 0x1427bf247: or eax, dword ptr [rbp - 0x90]
    rax = t317;

    // 0x1427bf24d: mov rdi, rax
    rdi = v16118;

    // 0x1427bf25a: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3483;

    // 0x1427bf261: xor rsi, rdx
    rsi = v16127;

    // 0x1427bf268: mov rcx, rsi
    rcx = v16138;

    // 0x1427bf26f: mov rax, rsi
    rax = v16138;

    // 0x1427bf28e: add r12, rax
    r12 = t318;

    // 0x1427bf291: mov rdx, qword ptr [rbp - 0x298]
    rdx = v14380;

    // 0x1427bf298: sub r12, rdx
    r12 = t319;

    // 0x1427bf29b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14438;

    // 0x1427bf29f: sub r12, rsi
    r12 = v16206;

    // 0x1427bf2a2: sub r12, rbx
    r12 = v16216;

    // 0x1427bf2a5: sub r12, r14
    r12 = v16224;

    // 0x1427bf2b2: add rcx, r12
    rcx = t320;

    // 0x1427bf2b5: mov rax, qword ptr [rbp - 0xa8]
    rax = v13812;

    // 0x1427bf2bc: add rax, qword ptr [rbp - 0x278]
    rax = t321;

    // 0x1427bf2c3: add rax, qword ptr [rbp - 0x2a0]
    rax = t322;

    // 0x1427bf2ca: add rax, rdx
    rax = t323;

    // 0x1427bf2cd: add rax, rsi
    rax = v16268;

    // 0x1427bf2d0: add rax, rbx
    rax = v16276;

    // 0x1427bf2d3: add rax, r14
    rax = v16284;

    // 0x1427bf2dd: mov r9, rdi
    r9 = v16300;

    // 0x1427bf2f1: add rax, rdx
    rax = t324;

    // 0x1427bf2f4: add rax, rcx
    rax = v16326;

    // 0x1427bf30c: mov rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x1427bf313: imul rdi, rax
    rdi = t325;

    // 0x1427bf317: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13789;

    // 0x1427bf31b: or rsi, qword ptr [rbp - 0xd8]
    rsi = t326;

    // 0x1427bf326: imul rsi, rax
    rsi = t327;

    // 0x1427bf32a: mov rcx, rsi
    rcx = v16383;

    // 0x1427bf337: imul rcx, r10
    rcx = t328;

    // 0x1427bf33b: add rcx, rdi
    rcx = t329;

    // 0x1427bf33e: imul rsi, rdx
    rsi = t330;

    // 0x1427bf342: mov rbx, qword ptr [rbp - 0x2a8]
    rbx = v12666;

    // 0x1427bf349: add rbx, rsi
    rbx = t331;

    // 0x1427bf34c: imul rbx, qword ptr [rbp - 0x38]
    rbx = v16409;

    // 0x1427bf35b: imul rdx, rax
    rdx = t332;

    // 0x1427bf35f: sub rsi, rbx
    rsi = t333;

    // 0x1427bf362: add rdx, rsi
    rdx = t334;

    // 0x1427bf365: mov r8, rdx
    r8 = v16435;

    // 0x1427bf36d: mov rdi, r10
    rdi = v16389;

    // 0x1427bf370: imul rdi, rax
    rdi = t335;

    // 0x1427bf374: add rdi, rsi
    rdi = t336;

    // 0x1427bf377: sub rdi, r8
    rdi = v16455;

    // 0x1427bf37f: mov r10, rdi
    r10 = v16471;

    // 0x1427bf382: add rdi, r8
    rdi = v16445;

    // 0x1427bf385: sub rdx, rdi
    rdx = v16435;

    // 0x1427bf392: imul rdi, rax
    rdi = t337;

    // 0x1427bf396: add rdi, rsi
    rdi = t338;

    // 0x1427bf399: sub rdi, r8
    rdi = v16499;

    // 0x1427bf39c: add r8, rcx
    r8 = v16395;

    // 0x1427bf39f: add r8, rbx
    r8 = t339;

    // 0x1427bf3a6: sub rdi, rdx
    rdi = v16507;

    // 0x1427bf3a9: sub rdi, r10
    rdi = v16535;

    // 0x1427bf3ac: add r8, r10
    r8 = v16523;

    // 0x1427bf3af: add r8, rdx
    r8 = v16551;

    // 0x1427bf3b6: add r8, rdi
    r8 = v16559;

    // 0x1427bf3c0: mov rax, qword ptr [rbp - 0x2b8]
    rax = v11114;

    // 0x1427bf3d0: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v11254;

    // 0x1427bf3eb: mov r8, rdx
    r8 = v16630;

    // 0x1427bf3ee: xor r8, rdi
    r8 = v16632;

    // 0x1427bf3f5: mov rcx, r8
    rcx = v16643;

    // 0x1427bf3fc: mov rsi, r8
    rsi = v16643;

    // 0x1427bf410: mov r10, rdx
    r10 = v16630;

    // 0x1427bf413: xor r10, r9
    r10 = v16672;

    // 0x1427bf41a: mov rcx, r10
    rcx = v16683;

    // 0x1427bf421: mov r11, r10
    r11 = v16683;

    // 0x1427bf453: mov r9, rdx
    r9 = v16630;

    // 0x1427bf456: xor r9, r8
    r9 = v16750;

    // 0x1427bf45d: mov rcx, r9
    rcx = v16761;

    // 0x1427bf464: mov r10, r9
    r10 = v16761;

    // 0x1427bf485: or r8, rdi
    r8 = v16743;

    // 0x1427bf492: xor rdx, rdi
    rdx = v16824;

    // 0x1427bf499: mov rcx, rdx
    rcx = v16833;

    // 0x1427bf4a0: mov r9, rdx
    r9 = v16833;

    // 0x1427bf4c1: or rcx, r8
    rcx = v16817;

    // 0x1427bf4d1: mov rax, qword ptr [rbp - 0x2f8]
    rax = v6262;

    // 0x1427bf4d8: mov rsi, rax
    rsi = v16900;

    // 0x1427bf4db: xor rsi, r8
    rsi = v16898;

    // 0x1427bf4e2: mov rcx, rsi
    rcx = v16911;

    // 0x1427bf4e9: mov rdi, rsi
    rdi = v16911;

    // 0x1427bf500: mov r10, rax
    r10 = v16900;

    // 0x1427bf503: xor r10, r9
    r10 = v16947;

    // 0x1427bf50a: mov rcx, r10
    rcx = v16958;

    // 0x1427bf511: mov rsi, r10
    rsi = v16958;

    // 0x1427bf533: mov r9, rax
    r9 = v16900;

    // 0x1427bf536: xor r9, r8
    r9 = v17009;

    // 0x1427bf53d: mov rcx, r9
    rcx = v17020;

    // 0x1427bf544: mov r10, r9
    r10 = v17020;

    // 0x1427bf572: or r8, rcx
    r8 = v17051;

    // 0x1427bf57f: xor rax, rdi
    rax = v17092;

    // 0x1427bf586: mov rcx, rax
    rcx = v17101;

    // 0x1427bf58d: mov r9, rax
    r9 = v17101;

    // 0x1427bf5b2: or rcx, r8
    rcx = v17085;

    // 0x1427bf5e5: mov r10, rsi
    r10 = v17228;

    // 0x1427bf5e8: xor r10, r8
    r10 = v17230;

    // 0x1427bf5ef: mov rcx, r10
    rcx = v17241;

    // 0x1427bf5f6: mov r9, r10
    r9 = v17241;

    // 0x1427bf616: mov r10, rsi
    r10 = v17228;

    // 0x1427bf619: xor r10, r8
    r10 = v17291;

    // 0x1427bf620: mov rcx, r10
    rcx = v17302;

    // 0x1427bf627: mov rdi, r10
    rdi = v17302;

    // 0x1427bf652: mov r10, rsi
    r10 = v17228;

    // 0x1427bf655: xor r10, r9
    r10 = v17358;

    // 0x1427bf65c: mov rcx, r10
    rcx = v17369;

    // 0x1427bf663: mov r11, r10
    r11 = v17369;

    // 0x1427bf68e: xor rsi, r10
    rsi = v17425;

    // 0x1427bf695: mov rcx, rsi
    rcx = v17434;

    // 0x1427bf69c: mov r11, rsi
    r11 = v17434;

    // 0x1427bf6a6: or r9, r8
    r9 = v17351;

    // 0x1427bf6c2: or rcx, r9
    rcx = v17463;

    // 0x1427bf6fb: mov r10, rsi
    r10 = v17562;

    // 0x1427bf6fe: xor r10, r9
    r10 = v17564;

    // 0x1427bf705: mov rcx, r10
    rcx = v17575;

    // 0x1427bf70c: mov r8, r10
    r8 = v17575;

    // 0x1427bf72c: mov r10, rsi
    r10 = v17562;

    // 0x1427bf72f: xor r10, r9
    r10 = v17630;

    // 0x1427bf736: mov rcx, r10
    rcx = v17641;

    // 0x1427bf73d: mov rdi, r10
    rdi = v17641;

    // 0x1427bf75b: mov r11, rsi
    r11 = v17562;

    // 0x1427bf75e: xor r11, r10
    r11 = v17688;

    // 0x1427bf765: mov rcx, r11
    rcx = v17699;

    // 0x1427bf76c: mov r9, r11
    r9 = v17699;

    // 0x1427bf797: xor rsi, r8
    rsi = v17755;

    // 0x1427bf79e: mov rcx, rsi
    rcx = v17764;

    // 0x1427bf7a5: mov r10, rsi
    r10 = v17764;

    // 0x1427bf7bc: or rcx, rbx
    rcx = v17730;

    // 0x1427bf7d8: or rsi, rcx
    rsi = v17802;

    // 0x1427bf816: mov r10, rsi
    r10 = v17916;

    // 0x1427bf819: xor r10, r9
    r10 = v17918;

    // 0x1427bf820: mov rcx, r10
    rcx = v17929;

    // 0x1427bf827: mov rdi, r10
    rdi = v17929;

    // 0x1427bf84f: mov r9, rsi
    r9 = v17916;

    // 0x1427bf852: xor r9, rdx
    r9 = v17978;

    // 0x1427bf859: mov rcx, r9
    rcx = v17989;

    // 0x1427bf860: mov r10, r9
    r10 = v17989;

    // 0x1427bf867: shr r10, cl
    r10 = v18004;

    // 0x1427bf88b: mov r10, rsi
    r10 = v17916;

    // 0x1427bf88e: xor r10, r9
    r10 = v18045;

    // 0x1427bf895: mov rcx, r10
    rcx = v18056;

    // 0x1427bf89c: mov r11, r10
    r11 = v18056;

    // 0x1427bf8c7: xor rsi, r10
    rsi = v18112;

    // 0x1427bf8ce: mov rcx, rsi
    rcx = v18121;

    // 0x1427bf8d5: mov r11, rsi
    r11 = v18121;

    // 0x1427bf8df: or r9, rdx
    r9 = v18038;

    // 0x1427bf8f9: mov rdx, r8
    rdx = v17960;

    // 0x1427bf909: or rcx, r9
    rcx = v18150;

    // 0x1427bf90f: mov rcx, qword ptr [rbp - 0x308]
    rcx = v7381;

    // 0x1427bf91f: mov rsi, qword ptr [rbp - 0x300]
    rsi = v7547;

    // 0x1427bf93d: mov r10, rsi
    r10 = v18244;

    // 0x1427bf940: xor r10, r9
    r10 = v18246;

    // 0x1427bf947: mov rcx, r10
    rcx = v18257;

    // 0x1427bf94e: mov rdi, r10
    rdi = v18257;

    // 0x1427bf969: mov r11, rsi
    r11 = v18244;

    // 0x1427bf96c: xor r11, r9
    r11 = v18297;

    // 0x1427bf973: mov rcx, r11
    rcx = v18308;

    // 0x1427bf97a: mov r10, r11
    r10 = v18308;

    // 0x1427bf998: mov r14, rsi
    r14 = v18244;

    // 0x1427bf99b: xor r14, r11
    r14 = v18355;

    // 0x1427bf9a2: mov rcx, r14
    rcx = v18366;

    // 0x1427bf9a9: mov r9, r14
    r9 = v18366;

    // 0x1427bf9d4: xor rsi, r10
    rsi = v18422;

    // 0x1427bf9db: mov rcx, rsi
    rcx = v18431;

    // 0x1427bf9e2: mov r11, rsi
    r11 = v18431;

    // 0x1427bf9f9: or rcx, r15
    rcx = v18397;

    // 0x1427bfa17: or rsi, rcx
    rsi = v18469;

    // 0x1427bfa54: mov r10, rsi
    r10 = v18584;

    // 0x1427bfa57: xor r10, r9
    r10 = v18586;

    // 0x1427bfa5e: mov rcx, r10
    rcx = v18597;

    // 0x1427bfa65: mov rdi, r10
    rdi = v18597;

    // 0x1427bfa79: mov rbx, rsi
    rbx = v18584;

    // 0x1427bfa7c: xor rbx, r11
    rbx = v18626;

    // 0x1427bfa83: mov rcx, rbx
    rcx = v18637;

    // 0x1427bfa8a: mov r14, rbx
    r14 = v18637;

    // 0x1427bfabc: mov r11, rsi
    r11 = v18584;

    // 0x1427bfabf: xor r11, r9
    r11 = v18704;

    // 0x1427bfac6: mov rcx, r11
    rcx = v18715;

    // 0x1427bfacd: mov rbx, r11
    rbx = v18715;

    // 0x1427bfaee: or r9, r10
    r9 = v18697;

    // 0x1427bfafb: xor rsi, r10
    rsi = v18778;

    // 0x1427bfb02: mov rcx, rsi
    rcx = v18787;

    // 0x1427bfb09: mov r11, rsi
    r11 = v18787;

    // 0x1427bfb2c: or rcx, r9
    rcx = v18771;

    // 0x1427bfb32: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v11465;

    // 0x1427bfb42: mov rsi, qword ptr [rbp - 0x2c8]
    rsi = v11614;

    // 0x1427bfb66: mov r10, rsi
    r10 = v18913;

    // 0x1427bfb69: xor r10, r9
    r10 = v18915;

    // 0x1427bfb70: mov rcx, r10
    rcx = v18926;

    // 0x1427bfb77: mov rdi, r10
    rdi = v18926;

    // 0x1427bfb7e: shr rdi, cl
    rdi = v18941;

    // 0x1427bfb95: mov r10, rsi
    r10 = v18913;

    // 0x1427bfb98: xor r10, r9
    r10 = v18974;

    // 0x1427bfb9f: mov rcx, r10
    rcx = v18985;

    // 0x1427bfba6: mov r11, r10
    r11 = v18985;

    // 0x1427bfbd1: mov r11, rsi
    r11 = v18913;

    // 0x1427bfbd4: xor r11, r10
    r11 = v19041;

    // 0x1427bfbdb: mov rcx, r11
    rcx = v19052;

    // 0x1427bfbe2: mov rbx, r11
    rbx = v19052;

    // 0x1427bfc0d: xor rsi, r11
    rsi = v19108;

    // 0x1427bfc14: mov rcx, rsi
    rcx = v19117;

    // 0x1427bfc1b: mov rbx, rsi
    rbx = v19117;

    // 0x1427bfc25: or r10, r9
    r10 = v19034;

    // 0x1427bfc41: or rcx, r10
    rcx = v19146;

    // 0x1427bfc76: mov r10, rsi
    r10 = v19243;

    // 0x1427bfc79: xor r10, r9
    r10 = v19245;

    // 0x1427bfc80: mov rcx, r10
    rcx = v19256;

    // 0x1427bfc87: mov rdi, r10
    rdi = v19256;

    // 0x1427bfca8: mov r11, rsi
    r11 = v19243;

    // 0x1427bfcab: xor r11, r9
    r11 = v19311;

    // 0x1427bfcb2: mov rcx, r11
    rcx = v19322;

    // 0x1427bfcb9: mov r10, r11
    r10 = v19322;

    // 0x1427bfcd7: mov rbx, rsi
    rbx = v19243;

    // 0x1427bfcda: xor rbx, r11
    rbx = v19369;

    // 0x1427bfce1: mov rcx, rbx
    rcx = v19380;

    // 0x1427bfce8: mov r9, rbx
    r9 = v19380;

    // 0x1427bfd13: xor rsi, r10
    rsi = v19436;

    // 0x1427bfd1a: mov rcx, rsi
    rcx = v19445;

    // 0x1427bfd21: mov r11, rsi
    r11 = v19445;

    // 0x1427bfd38: or rcx, r14
    rcx = v19411;

    // 0x1427bfd54: or rsi, rcx
    rsi = v19483;

    // 0x1427bfd8d: mov rdi, rsi
    rdi = v19595;

    // 0x1427bfd90: xor rdi, r10
    rdi = v19597;

    // 0x1427bfd97: mov rcx, rdi
    rcx = v19608;

    // 0x1427bfd9e: mov r9, rdi
    r9 = v19608;

    // 0x1427bfdb5: mov rbx, rsi
    rbx = v19595;

    // 0x1427bfdb8: xor rbx, r11
    rbx = v19644;

    // 0x1427bfdbf: mov rcx, rbx
    rcx = v19655;

    // 0x1427bfdc6: mov rdi, rbx
    rdi = v19655;

    // 0x1427bfde8: mov r11, rsi
    r11 = v19595;

    // 0x1427bfdeb: xor r11, r10
    r11 = v19706;

    // 0x1427bfdf2: mov rcx, r11
    rcx = v19717;

    // 0x1427bfdf9: mov rbx, r11
    rbx = v19717;

    // 0x1427bfe27: or r10, rcx
    r10 = v19748;

    // 0x1427bfe34: xor rsi, r9
    rsi = v19789;

    // 0x1427bfe3b: mov rcx, rsi
    rcx = v19798;

    // 0x1427bfe42: mov r11, rsi
    r11 = v19798;

    // 0x1427bfe66: or rcx, r10
    rcx = v19782;

    // 0x1427bfe6d: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v10449;

    // 0x1427bfe7d: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v10615;

    // 0x1427bfe8e: mov rsi, rcx
    rsi = v19903;

    // 0x1427bfea2: and r15, rcx
    r15 = v19927;

    // 0x1427bfeb3: mov r11, rsi
    r11 = v19936;

    // 0x1427bfeb6: xor r11, r10
    r11 = v19938;

    // 0x1427bfebd: mov rcx, r11
    rcx = v19949;

    // 0x1427bfec4: mov rdi, r11
    rdi = v19949;

    // 0x1427bfecb: shr rdi, cl
    rdi = v19964;

    // 0x1427bfee2: mov r10, rsi
    r10 = v19936;

    // 0x1427bfee5: xor r10, r9
    r10 = v19996;

    // 0x1427bfeec: mov rcx, r10
    rcx = v20007;

    // 0x1427bfef3: mov r11, r10
    r11 = v20007;

    // 0x1427bff1e: mov r11, rsi
    r11 = v19936;

    // 0x1427bff21: xor r11, r10
    r11 = v20063;

    // 0x1427bff28: mov rcx, r11
    rcx = v20074;

    // 0x1427bff2f: mov rbx, r11
    rbx = v20074;

    // 0x1427bff5a: xor rsi, r11
    rsi = v20130;

    // 0x1427bff61: mov rcx, rsi
    rcx = v20139;

    // 0x1427bff68: mov rbx, rsi
    rbx = v20139;

    // 0x1427bff72: or r10, r9
    r10 = v20056;

    // 0x1427bff8e: or rcx, r10
    rcx = v20168;

    // 0x1427bffa6: and r15, rsi
    r15 = v20235;

    // 0x1427bffba: mov r13, rsi
    r13 = v20262;

    // 0x1427bffed: mov r11, r8
    r11 = v20321;

    // 0x1427bfff0: xor r11, r10
    r11 = v20323;

    // 0x1427bfff7: mov rcx, r11
    rcx = v20334;

    // 0x1427bfffe: mov r9, r11
    r9 = v20334;

    // 0x1427c0012: mov r15, r8
    r15 = v20321;

    // 0x1427c0015: xor r15, r14
    r15 = v20363;

    // 0x1427c001c: mov rcx, r15
    rcx = v20374;

    // 0x1427c0023: mov r12, r15
    r12 = v20374;

    // 0x1427c0055: mov r14, r8
    r14 = v20321;

    // 0x1427c0058: xor r14, r10
    r14 = v20441;

    // 0x1427c005f: mov rcx, r14
    rcx = v20452;

    // 0x1427c0066: mov r15, r14
    r15 = v20452;

    // 0x1427c0087: or r10, r11
    r10 = v20434;

    // 0x1427c0094: xor r8, r11
    r8 = v20515;

    // 0x1427c009b: mov rcx, r8
    rcx = v20524;

    // 0x1427c00a2: mov r14, r8
    r14 = v20524;

    // 0x1427c00cb: or rcx, r10
    rcx = v20508;

    // 0x1427c00ee: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v4456;

    // 0x1427c00f5: mov r9, rdi
    r9 = v20639;

    // 0x1427c00f8: xor r9, r11
    r9 = v20637;

    // 0x1427c00ff: mov rcx, r9
    rcx = v20650;

    // 0x1427c0106: mov r10, r9
    r10 = v20650;

    // 0x1427c011d: mov r14, rdi
    r14 = v20639;

    // 0x1427c0120: xor r14, rbx
    r14 = v20686;

    // 0x1427c0127: mov rcx, r14
    rcx = v20697;

    // 0x1427c012e: mov r9, r14
    r9 = v20697;

    // 0x1427c0150: mov rbx, rdi
    rbx = v20639;

    // 0x1427c0153: xor rbx, r11
    rbx = v20748;

    // 0x1427c015a: mov rcx, rbx
    rcx = v20759;

    // 0x1427c0161: mov r14, rbx
    r14 = v20759;

    // 0x1427c018f: or r10, rcx
    r10 = v20790;

    // 0x1427c019c: xor rdi, r11
    rdi = v20831;

    // 0x1427c01a3: mov rcx, rdi
    rcx = v20840;

    // 0x1427c01aa: mov rbx, rdi
    rbx = v20840;

    // 0x1427c01d6: or rcx, r10
    rcx = v20824;

    // 0x1427c0210: mov rbx, r9
    rbx = v20985;

    // 0x1427c0213: xor rbx, r11
    rbx = v20987;

    // 0x1427c021a: mov rcx, rbx
    rcx = v20998;

    // 0x1427c0221: mov r10, rbx
    r10 = v20998;

    // 0x1427c0244: mov r14, r9
    r14 = v20985;

    // 0x1427c0247: xor r14, r11
    r14 = v21055;

    // 0x1427c024e: mov rcx, r14
    rcx = v21066;

    // 0x1427c0255: mov rbx, r14
    rbx = v21066;

    // 0x1427c0273: mov r15, r9
    r15 = v20985;

    // 0x1427c0276: xor r15, r14
    r15 = v21113;

    // 0x1427c027d: mov rcx, r15
    rcx = v21124;

    // 0x1427c0284: mov r11, r15
    r11 = v21124;

    // 0x1427c02af: xor r9, rbx
    r9 = v21180;

    // 0x1427c02b6: mov rcx, r9
    rcx = v21189;

    // 0x1427c02bd: mov r14, r9
    r14 = v21189;

    // 0x1427c02d4: or rcx, r12
    rcx = v21155;

    // 0x1427c02ee: or r9, rcx
    r9 = v21227;

    // 0x1427c0309: mov rax, qword ptr [rbp - 0x320]
    rax = v10776;

    // 0x1427c0319: mov rcx, qword ptr [rbp - 0x318]
    rcx = v10924;

    // 0x1427c0335: mov r14, r9
    r14 = v21341;

    // 0x1427c0338: xor r14, rbx
    r14 = v21343;

    // 0x1427c033f: mov rcx, r14
    rcx = v21354;

    // 0x1427c0346: mov r11, r14
    r11 = v21354;

    // 0x1427c035a: mov r12, r9
    r12 = v21341;

    // 0x1427c035d: xor r12, r15
    r12 = v21383;

    // 0x1427c0364: mov rcx, r12
    rcx = v21394;

    // 0x1427c036b: mov r10, r12
    r10 = v21394;

    // 0x1427c039d: mov r14, r9
    r14 = v21341;

    // 0x1427c03a0: xor r14, r11
    r14 = v21461;

    // 0x1427c03a7: mov rcx, r14
    rcx = v21472;

    // 0x1427c03ae: mov r15, r14
    r15 = v21472;

    // 0x1427c03b5: shr r15, cl
    r15 = v21487;

    // 0x1427c03cf: or r11, rbx
    r11 = v21454;

    // 0x1427c03dc: xor r9, rbx
    r9 = v21535;

    // 0x1427c03e3: mov rcx, r9
    rcx = v21544;

    // 0x1427c03ea: mov r14, r9
    r14 = v21544;

    // 0x1427c040e: or rcx, r11
    rcx = v21528;

    // 0x1427c0443: mov r14, r9
    r14 = v21663;

    // 0x1427c0446: xor r14, rbx
    r14 = v21665;

    // 0x1427c044d: mov rcx, r14
    rcx = v21676;

    // 0x1427c0454: mov r11, r14
    r11 = v21676;

    // 0x1427c0479: mov r14, r9
    r14 = v21663;

    // 0x1427c047c: xor r14, rbx
    r14 = v21733;

    // 0x1427c0483: mov rcx, r14
    rcx = v21744;

    // 0x1427c048a: mov r10, r14
    r10 = v21744;

    // 0x1427c04a8: mov r14, r9
    r14 = v21663;

    // 0x1427c04ab: xor r14, rbx
    r14 = v21791;

    // 0x1427c04b2: mov rcx, r14
    rcx = v21802;

    // 0x1427c04b9: mov r15, r14
    r15 = v21802;

    // 0x1427c04f1: xor r9, rax
    r9 = v21867;

    // 0x1427c04f8: mov rcx, r9
    rcx = v21876;

    // 0x1427c04ff: mov rbx, r9
    rbx = v21876;

    // 0x1427c0509: or r11, r12
    r11 = v21833;

    // 0x1427c052b: or rax, r11
    rax = v21905;

    // 0x1427c053c: and rax, r8
    rax = v21970;

    // 0x1427c053f: mov rcx, qword ptr [rbp - 0x370]
    rcx = v7736;

    // 0x1427c054f: mov rdi, qword ptr [rbp - 0x368]
    rdi = v7902;

    // 0x1427c0575: mov rbx, r8
    rbx = v22028;

    // 0x1427c0578: xor rbx, r10
    rbx = v22030;

    // 0x1427c057f: mov rcx, rbx
    rcx = v22041;

    // 0x1427c0586: mov r11, rbx
    r11 = v22041;

    // 0x1427c05a4: mov rbx, r8
    rbx = v22028;

    // 0x1427c05a7: xor rbx, r10
    rbx = v22089;

    // 0x1427c05ae: mov rcx, rbx
    rcx = v22100;

    // 0x1427c05b5: mov r9, rbx
    r9 = v22100;

    // 0x1427c05e0: mov rbx, r8
    rbx = v22028;

    // 0x1427c05e3: xor rbx, r11
    rbx = v22156;

    // 0x1427c05ea: mov rcx, rbx
    rcx = v22167;

    // 0x1427c05f1: mov r14, rbx
    r14 = v22167;

    // 0x1427c061c: xor r8, rbx
    r8 = v22223;

    // 0x1427c0623: mov rcx, r8
    rcx = v22232;

    // 0x1427c062a: mov r14, r8
    r14 = v22232;

    // 0x1427c0634: or r11, r10
    r11 = v22149;

    // 0x1427c0656: or rcx, r11
    rcx = v22261;

    // 0x1427c0667: and r8, rax
    r8 = v22326;

    // 0x1427c067e: mov rdi, qword ptr [rbp - 0x358]
    rdi = v9204;

    // 0x1427c0685: mov rax, rdi
    rax = v22354;

    // 0x1427c0688: xor rax, r10
    rax = v22352;

    // 0x1427c068f: mov rcx, rax
    rcx = v22365;

    // 0x1427c0696: mov r9, rax
    r9 = v22365;

    // 0x1427c06ad: mov rbx, rdi
    rbx = v22354;

    // 0x1427c06b0: xor rbx, r11
    rbx = v22401;

    // 0x1427c06b7: mov rcx, rbx
    rcx = v22412;

    // 0x1427c06be: mov rax, rbx
    rax = v22412;

    // 0x1427c06e0: mov r11, rdi
    r11 = v22354;

    // 0x1427c06e3: xor r11, r10
    r11 = v22463;

    // 0x1427c06ea: mov rcx, r11
    rcx = v22474;

    // 0x1427c06f1: mov rbx, r11
    rbx = v22474;

    // 0x1427c071f: or r9, rcx
    r9 = v22505;

    // 0x1427c072c: xor rdi, r10
    rdi = v22546;

    // 0x1427c0733: mov rcx, rdi
    rcx = v22555;

    // 0x1427c073a: mov r11, rdi
    r11 = v22555;

    // 0x1427c0767: or rax, r9
    rax = v22539;

    // 0x1427c0777: and r9, r8
    r9 = v22646;

    // 0x1427c0783: sub r9, rcx
    r9 = 0xffffffffffffffff;

    // 0x1427c0798: seta r10b
    r10 = 0x1;

    // 0x1427c07a6: and rsi, rdx
    rsi = v20273;

    // 0x1427c07af: seta r8b
    r8 = 0x1;

    // 0x1427c07c1: mov rbx, rax
    rbx = v22757;

    // 0x1427c07c4: mov rdi, rax
    rdi = v22757;

    // 0x1427c07d2: mov rax, qword ptr [rbp - 0x180]
    rax = v8096;

    // 0x1427c07e2: mov rcx, qword ptr [rbp - 0x3a0]
    rcx = v8259;

    // 0x1427c07fd: mov r12, rax
    r12 = v22834;

    // 0x1427c0800: xor r12, r15
    r12 = v22836;

    // 0x1427c0807: mov rcx, r12
    rcx = v22847;

    // 0x1427c080e: mov r14, r12
    r14 = v22847;

    // 0x1427c0825: mov rsi, rax
    rsi = v22834;

    // 0x1427c0828: xor rsi, r13
    rsi = v22883;

    // 0x1427c082f: mov rcx, rsi
    rcx = v22894;

    // 0x1427c0836: mov r12, rsi
    r12 = v22894;

    // 0x1427c0858: mov r15, rax
    r15 = v22834;

    // 0x1427c085b: xor r15, rsi
    r15 = v22945;

    // 0x1427c0862: mov rcx, r15
    rcx = v22956;

    // 0x1427c0869: mov r13, r15
    r13 = v22956;

    // 0x1427c0897: or r15, rcx
    r15 = v22987;

    // 0x1427c08a4: xor rax, rsi
    rax = v23028;

    // 0x1427c08ab: mov rcx, rax
    rcx = v23037;

    // 0x1427c08b2: mov r12, rax
    r12 = v23037;

    // 0x1427c08d3: and rbx, rdx
    rbx = v22718;

    // 0x1427c08e3: or rax, r15
    rax = v23021;

    // 0x1427c08f0: mov edi, ecx
    rdi = 0x1;

    // 0x1427c08f5: sub esi, ecx
    rsi = 0xffffffff;

    // 0x1427c08f7: mov rax, qword ptr [rbp - 0x188]
    rax = v8446;

    // 0x1427c0907: mov rcx, qword ptr [rbp - 0x3a8]
    rcx = v8612;

    // 0x1427c0922: mov r12, rax
    r12 = v23200;

    // 0x1427c0925: xor r12, r15
    r12 = v23202;

    // 0x1427c092c: mov rcx, r12
    rcx = v23213;

    // 0x1427c0933: mov r14, r12
    r14 = v23213;

    // 0x1427c093a: shr r14, cl
    r14 = v23228;

    // 0x1427c0947: mov r11, rax
    r11 = v23200;

    // 0x1427c094a: xor r11, rdx
    r11 = v23242;

    // 0x1427c0951: mov rcx, r11
    rcx = v23253;

    // 0x1427c0958: mov r13, r11
    r13 = v23253;

    // 0x1427c0965: imul r14, r15
    r14 = 0xdfe216174d09faf2;

    // 0x1427c0970: xor r13, r14
    r13 = 0xe52ea1a9cf5e1102;

    // 0x1427c098a: mov r15, rax
    r15 = v23200;

    // 0x1427c098d: xor r15, r11
    r15 = v23320;

    // 0x1427c0994: mov rcx, r15
    rcx = v23331;

    // 0x1427c099b: mov r12, r15
    r12 = v23331;

    // 0x1427c09ac: xor r12, r14
    r12 = 0x70e8ab8f3185c8cd;

    // 0x1427c09bc: or r15, rdx
    r15 = v23313;

    // 0x1427c09bf: movabs rdx, 0x924eb9cd2a4b6e57
    rdx = 0x924eb9cd2a4b6e57;

    // 0x1427c09c9: xor rax, rdx
    rax = v23394;

    // 0x1427c09cc: imul rax, rdx
    rax = 0x42494bc46288e191;

    // 0x1427c09d0: mov rcx, rax
    rcx = v23403;

    // 0x1427c09d3: shr rcx, 0x3c
    rcx = 0x4;

    // 0x1427c09d7: mov r11, rax
    r11 = v23403;

    // 0x1427c09e4: imul r11, rdx
    r11 = 0xa756dda5b524284b;

    // 0x1404197ac: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1404197b1;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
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
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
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
    *(uint8_t*)0x7fff001fee97 = t354;
    *(uint8_t*)0x7fff001fee96 = t355;
    *(uint8_t*)0x7fff001fee95 = t356;
    *(uint8_t*)0x7fff001fee94 = t357;
    *(uint8_t*)0x7fff001fee93 = t358;
    *(uint8_t*)0x7fff001fee92 = t359;
    *(uint8_t*)0x7fff001fee91 = t360;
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
    *(uint8_t*)0x7fff001feecf = t361;
    *(uint8_t*)0x7fff001feece = t362;
    *(uint8_t*)0x7fff001feecd = t363;
    *(uint8_t*)0x7fff001feecc = t364;
    *(uint8_t*)0x7fff001feecb = t365;
    *(uint8_t*)0x7fff001feeca = t366;
    *(uint8_t*)0x7fff001feec9 = t367;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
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
    *(uint8_t*)0x7fff001fef2f = t375;
    *(uint8_t*)0x7fff001fef2e = t376;
    *(uint8_t*)0x7fff001fef2d = t377;
    *(uint8_t*)0x7fff001fef2c = t378;
    *(uint8_t*)0x7fff001fef2b = t379;
    *(uint8_t*)0x7fff001fef2a = t380;
    *(uint8_t*)0x7fff001fef29 = t381;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t382;
    *(uint8_t*)0x7fff001fef3e = t383;
    *(uint8_t*)0x7fff001fef3d = t384;
    *(uint8_t*)0x7fff001fef3c = t385;
    *(uint8_t*)0x7fff001fef3b = t386;
    *(uint8_t*)0x7fff001fef3a = t387;
    *(uint8_t*)0x7fff001fef39 = t388;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t389;
    *(uint8_t*)0x7fff001fef46 = t390;
    *(uint8_t*)0x7fff001fef45 = t391;
    *(uint8_t*)0x7fff001fef44 = t392;
    *(uint8_t*)0x7fff001fef43 = t393;
    *(uint8_t*)0x7fff001fef42 = t394;
    *(uint8_t*)0x7fff001fef41 = t395;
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
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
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
    *(uint8_t*)0x7fff001fef97 = t403;
    *(uint8_t*)0x7fff001fef96 = t404;
    *(uint8_t*)0x7fff001fef95 = t405;
    *(uint8_t*)0x7fff001fef94 = t406;
    *(uint8_t*)0x7fff001fef93 = t407;
    *(uint8_t*)0x7fff001fef92 = t408;
    *(uint8_t*)0x7fff001fef91 = t409;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t410;
    *(uint8_t*)0x7fff001fef9e = t411;
    *(uint8_t*)0x7fff001fef9d = t412;
    *(uint8_t*)0x7fff001fef9c = t413;
    *(uint8_t*)0x7fff001fef9b = t414;
    *(uint8_t*)0x7fff001fef9a = t415;
    *(uint8_t*)0x7fff001fef99 = t416;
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
    *(uint8_t*)0x7fff001fefb7 = t417;
    *(uint8_t*)0x7fff001fefb6 = t418;
    *(uint8_t*)0x7fff001fefb5 = t419;
    *(uint8_t*)0x7fff001fefb4 = t420;
    *(uint8_t*)0x7fff001fefb3 = t421;
    *(uint8_t*)0x7fff001fefb2 = t422;
    *(uint8_t*)0x7fff001fefb1 = t423;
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

    // 0x1404197bb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14011a917: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xfa;
    *(uint8_t*)0x7fff001fee46 = 0x3;
    *(uint8_t*)0x7fff001fee45 = 0xf;
    *(uint8_t*)0x7fff001fee44 = 0x21;
    *(uint8_t*)0x7fff001fee43 = 0x70;
    *(uint8_t*)0x7fff001fee42 = 0x7d;
    *(uint8_t*)0x7fff001fee41 = 0x55;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14011a928: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x1;
    *(uint8_t*)0x7fff001fefde = 0xd8;
    *(uint8_t*)0x7fff001fefdd = 0x1d;
    *(uint8_t*)0x7fff001fefdc = 0x37;
    *(uint8_t*)0x7fff001fefdb = 0x63;
    *(uint8_t*)0x7fff001fefda = 0x54;
    *(uint8_t*)0x7fff001fefd9 = 0xd4;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427bccb9: push rbp
    *(uint8_t*)0x7fff001fee37 = t396;
    *(uint8_t*)0x7fff001fee36 = t397;
    *(uint8_t*)0x7fff001fee35 = t398;
    *(uint8_t*)0x7fff001fee34 = t399;
    *(uint8_t*)0x7fff001fee33 = t400;
    *(uint8_t*)0x7fff001fee32 = t401;
    *(uint8_t*)0x7fff001fee31 = t402;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427bccc8: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0xfa;
    *(uint8_t*)0x7fff001febbe = 0x3;
    *(uint8_t*)0x7fff001febbd = 0xf;
    *(uint8_t*)0x7fff001febbc = 0x21;
    *(uint8_t*)0x7fff001febbb = 0x70;
    *(uint8_t*)0x7fff001febba = 0x7d;
    *(uint8_t*)0x7fff001febb9 = 0x55;
    *(uint64_t*)0x7fff001febb8 = v2792;

    // 0x1427bccd4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t424;
    *(uint8_t*)0x7fff001fedae = t425;
    *(uint8_t*)0x7fff001fedad = t426;
    *(uint8_t*)0x7fff001fedac = t427;
    *(uint8_t*)0x7fff001fedab = t428;
    *(uint8_t*)0x7fff001fedaa = t429;
    *(uint8_t*)0x7fff001feda9 = t430;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1427bcce0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x1427bcd06: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf5a65afe040e5d99;

    // 0x1427bcd09: setb byte ptr [rbp - 0x1c0]
    *(uint8_t*)0x7fff001fec70 = 0x1;

    // 0x1427bcd1d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf5a65afe040e5d9a;

    // 0x1427bcd54: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2911;

    // 0x1427bcd62: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2875;

    // 0x1427bcd71: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t431;
    *(uint8_t*)0x7fff001fec7e = t432;
    *(uint8_t*)0x7fff001fec7d = t433;
    *(uint8_t*)0x7fff001fec7c = t434;
    *(uint8_t*)0x7fff001fec7b = t435;
    *(uint8_t*)0x7fff001fec7a = t436;
    *(uint8_t*)0x7fff001fec79 = t437;
    *(uint64_t*)0x7fff001fec78 = v2955;

    // 0x1427bcd86: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v2970;

    // 0x1427bcd92: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t438;
    *(uint8_t*)0x7fff001fed6e = t439;
    *(uint8_t*)0x7fff001fed6d = t440;
    *(uint8_t*)0x7fff001fed6c = t441;
    *(uint8_t*)0x7fff001fed6b = t442;
    *(uint8_t*)0x7fff001fed6a = t443;
    *(uint8_t*)0x7fff001fed69 = t444;
    *(uint64_t*)0x7fff001fed68 = v2983;

    // 0x1427bcda1: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t445;
    *(uint8_t*)0x7fff001fed66 = t446;
    *(uint8_t*)0x7fff001fed65 = t447;
    *(uint8_t*)0x7fff001fed64 = t448;
    *(uint8_t*)0x7fff001fed63 = t449;
    *(uint8_t*)0x7fff001fed62 = t450;
    *(uint8_t*)0x7fff001fed61 = t451;
    *(uint64_t*)0x7fff001fed60 = v2996;

    // 0x1427bcdb0: mov qword ptr [rbp - 0x270], r13
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x1;
    *(uint8_t*)0x7fff001febc3 = 0x40;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x3d;
    *(uint64_t*)0x7fff001febc0 = v3009;

    // 0x1427bcdbf: mov qword ptr [rbp - 0x3c0], rdx
    *(uint8_t*)0x7fff001fea77 = t452;
    *(uint8_t*)0x7fff001fea76 = t453;
    *(uint8_t*)0x7fff001fea75 = t454;
    *(uint8_t*)0x7fff001fea74 = t455;
    *(uint8_t*)0x7fff001fea73 = t456;
    *(uint8_t*)0x7fff001fea72 = t457;
    *(uint8_t*)0x7fff001fea71 = t458;
    *(uint64_t*)0x7fff001fea70 = v3022;

    // 0x1427bcdce: mov qword ptr [rbp - 0x3d0], r8
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v3035;

    // 0x1427bcddd: mov qword ptr [rbp - 0x3c8], rdx
    *(uint8_t*)0x7fff001fea6f = t459;
    *(uint8_t*)0x7fff001fea6e = t460;
    *(uint8_t*)0x7fff001fea6d = t461;
    *(uint8_t*)0x7fff001fea6c = t462;
    *(uint8_t*)0x7fff001fea6b = t463;
    *(uint8_t*)0x7fff001fea6a = t464;
    *(uint8_t*)0x7fff001fea69 = t465;
    *(uint64_t*)0x7fff001fea68 = v3048;

    // 0x1427bcdec: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t466;
    *(uint8_t*)0x7fff001fee16 = t467;
    *(uint8_t*)0x7fff001fee15 = t468;
    *(uint8_t*)0x7fff001fee14 = t469;
    *(uint8_t*)0x7fff001fee13 = t470;
    *(uint8_t*)0x7fff001fee12 = t471;
    *(uint8_t*)0x7fff001fee11 = t472;
    *(uint64_t*)0x7fff001fee10 = v3061;

    // 0x1427bcdf8: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t473;
    *(uint8_t*)0x7fff001fed96 = t474;
    *(uint8_t*)0x7fff001fed95 = t475;
    *(uint8_t*)0x7fff001fed94 = t476;
    *(uint8_t*)0x7fff001fed93 = t477;
    *(uint8_t*)0x7fff001fed92 = t478;
    *(uint8_t*)0x7fff001fed91 = t479;
    *(uint64_t*)0x7fff001fed90 = v3074;

    // 0x1427bce07: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t480;
    *(uint8_t*)0x7fff001fece6 = t481;
    *(uint8_t*)0x7fff001fece5 = t482;
    *(uint8_t*)0x7fff001fece4 = t483;
    *(uint8_t*)0x7fff001fece3 = t484;
    *(uint8_t*)0x7fff001fece2 = t485;
    *(uint8_t*)0x7fff001fece1 = t486;
    *(uint64_t*)0x7fff001fece0 = v3087;

    // 0x1427bce16: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3100;

    // 0x1427bce25: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3113;

    // 0x1427bce34: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t487;
    *(uint8_t*)0x7fff001fec66 = t488;
    *(uint8_t*)0x7fff001fec65 = t489;
    *(uint8_t*)0x7fff001fec64 = t490;
    *(uint8_t*)0x7fff001fec63 = t491;
    *(uint8_t*)0x7fff001fec62 = t492;
    *(uint8_t*)0x7fff001fec61 = t493;
    *(uint64_t*)0x7fff001fec60 = v3126;

    // 0x1427bce43: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v3139;

    // 0x1427bce52: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3152;

    // 0x1427bce75: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x1;
    *(uint8_t*)0x7fff001fedde = 0xd8;
    *(uint8_t*)0x7fff001feddd = 0x1d;
    *(uint8_t*)0x7fff001feddc = 0x37;
    *(uint8_t*)0x7fff001feddb = 0x63;
    *(uint8_t*)0x7fff001fedda = 0x54;
    *(uint8_t*)0x7fff001fedd9 = 0xd4;
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x1427bcebf: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3233;

    // 0x1427bced0: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3272;

    // 0x1427bcedd: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1427bceff: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3352;

    // 0x1427bcf06: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1427bcfe0: mov qword ptr [rbp - 0x160], r10
    *(uint64_t*)0x7fff001fecd0 = v3483;

    // 0x1427bd019: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v3538;

    // 0x1427bd038: mov dword ptr [rbp - 0x240], edx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x1;
    *(uint32_t*)0x7fff001febf0 = 0x1;

    // 0x1427bd077: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd082: mov dword ptr [rbp - 0x23c], ecx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x1;
    *(uint32_t*)0x7fff001febf4 = 0x1;

    // 0x1427bd08a: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3812;

    // 0x1427bd0c7: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2873;

    // 0x1427bd0d5: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3900;

    // 0x1427bd0ee: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd0fd: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3960;

    // 0x1427bd129: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4007;

    // 0x1427bd151: cmp rsi, rax
    *(bytes<0>*)<sym> = t494;

    // 0x1427bd154: adc ecx, r8d
    *(bytes<0>*)<sym> = t495;

    // 0x1427bd168: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t496;
    *(uint8_t*)0x7fff001fed8e = t497;
    *(uint8_t*)0x7fff001fed8d = t498;
    *(uint8_t*)0x7fff001fed8c = t499;
    *(uint8_t*)0x7fff001fed8b = t500;
    *(uint8_t*)0x7fff001fed8a = t501;
    *(uint8_t*)0x7fff001fed89 = t502;
    *(uint64_t*)0x7fff001fed88 = v4094;

    // 0x1427bd1a6: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd1b2: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd1e2: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd1ea: mov qword ptr [rbp - 0x258], r12
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x7f;
    *(uint8_t*)0x7fff001febdc = 0xff;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x1f;
    *(uint8_t*)0x7fff001febd9 = 0xee;
    *(uint64_t*)0x7fff001febd8 = v2673;

    // 0x1427bd1fb: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd207: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd247: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v4456;

    // 0x1427bd264: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd271: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd2ad: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd2b3: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd2c1: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd2da: mov dword ptr [rbp - 0x1b0], eax
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1427bd32f: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd335: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd34d: mov dword ptr [rbp - 0x1a0], r11d
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1427bd375: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd387: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd38c: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd3a3: mov dword ptr [rbp - 0x198], eax
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1427bd3eb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5137;

    // 0x1427bd3fa: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v5164;

    // 0x1427bd407: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4128;

    // 0x1427bd40f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5203;

    // 0x1427bd424: mov qword ptr [rbp - 0x250], r13
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v4117;

    // 0x1427bd42f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5252;

    // 0x1427bd440: cmp r15b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd447: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd45f: mov dword ptr [rbp - 0x234], eax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x1427bd47b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5385;

    // 0x1427bd48a: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v5412;

    // 0x1427bd495: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd49c: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd4aa: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd4c7: mov dword ptr [rbp - 0x230], eax
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1427bd546: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd54c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5683;

    // 0x1427bd557: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1427bd568: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v5557;

    // 0x1427bd591: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v5664;

    // 0x1427bd5a4: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd5aa: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v5801;

    // 0x1427bd5b5: mov byte ptr [rbp - 6], r14b
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1427bd5f7: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd61b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5914;

    // 0x1427bd625: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1427bd64f: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd659: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd68a: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd68f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd69d: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd6dd: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v6262;

    // 0x1427bd6f5: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1427bd6fb: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd702: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd719: mov dword ptr [rbp - 0x218], eax
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x1427bd746: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd74f: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd759: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd773: mov dword ptr [rbp - 0x214], eax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x1427bd7cb: mov dword ptr [rbp - 0x1f8], r10d
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x1427bd7d2: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd7d9: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd7ef: mov dword ptr [rbp - 0x1f0], r10d
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x1427bd818: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd81e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd828: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd841: mov dword ptr [rbp - 0x1e4], eax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x1427bd884: mov dword ptr [rbp - 0x98], r11d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1427bd897: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5906;

    // 0x1427bd8a1: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd8ab: mov dword ptr [rbp - 0x204], r10d
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x1427bd8b2: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd8c7: mov dword ptr [rbp - 0x1fc], r10d
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x1427bd8ee: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd8f5: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd900: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd91c: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x1427bd963: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd96d: mov qword ptr [rbp - 0x310], r8
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v7327;

    // 0x1427bd974: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd988: mov qword ptr [rbp - 0x308], r8
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v7381;

    // 0x1427bd9b8: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd9c0: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd9ce: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bd9e7: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v7547;

    // 0x1427bda51: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v7673;

    // 0x1427bda58: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bda5f: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bda76: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v7736;

    // 0x1427bdaab: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdab4: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdabe: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdad8: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v7902;

    // 0x1427bdb3b: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdb45: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v8044;

    // 0x1427bdb4c: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdb5f: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8096;

    // 0x1427bdb8f: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdb9b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdba9: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdbc2: mov qword ptr [rbp - 0x3a0], rax
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v8259;

    // 0x1427bdc24: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v8383;

    // 0x1427bdc2b: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdc32: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdc47: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v8446;

    // 0x1427bdc77: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdc7f: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdc8a: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdca2: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v8612;

    // 0x1427bdd1b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v8699;

    // 0x1427bdd2d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdd33: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v8794;

    // 0x1427bdd3d: mov dword ptr [rbp - 0x108], edx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x1;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x1427bdd80: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdd86: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8898;

    // 0x1427bdd90: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8911;

    // 0x1427bdda8: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bddb0: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdddc: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdde2: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bddeb: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bde2e: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v9204;

    // 0x1427bde48: mov dword ptr [rbp - 0x1f4], edx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x1427bde4e: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bde53: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bde6f: mov dword ptr [rbp - 0x1e8], edi
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1427bde89: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bde9a: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdea3: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdec5: mov dword ptr [rbp - 0x1e0], eax
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1427bdf16: mov dword ptr [rbp - 0x210], r8d
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x1427bdf1d: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdf24: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdf3f: mov dword ptr [rbp - 0x20c], edi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x1427bdf5c: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdf62: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdf70: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bdf96: mov dword ptr [rbp - 0x208], eax
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x1427bdfa4: mov qword ptr [rbp - 0x248], r11
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v9159;

    // 0x1427bdfd9: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1427bdfe4: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1427be005: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1427be015: mov dword ptr [rbp - 0x1dc], r9d
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x1427be01c: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be023: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be041: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1427be058: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1427be06b: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10142;

    // 0x1427be076: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be07c: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be08a: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be0ab: mov dword ptr [rbp - 0x1d4], eax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1427be0e4: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v10283;

    // 0x1427be0fa: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v10377;

    // 0x1427be101: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be108: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be12a: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v10449;

    // 0x1427be150: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be157: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be163: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be18b: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v10615;

    // 0x1427be1c1: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be1cb: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v10709;

    // 0x1427be1d2: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be1f6: mov qword ptr [rbp - 0x320], rsi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v10776;

    // 0x1427be207: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be21c: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be225: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be24f: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v10924;

    // 0x1427be2af: mov qword ptr [rbp - 0x2c0], r9
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v11042;

    // 0x1427be2b6: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be2bd: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be2e0: mov qword ptr [rbp - 0x2b8], r9
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v11114;

    // 0x1427be2fe: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be304: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be312: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be32b: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v11254;

    // 0x1427be396: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be3a0: mov qword ptr [rbp - 0x2d8], r8
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v11402;

    // 0x1427be3a7: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be3ca: mov qword ptr [rbp - 0x2d0], r9
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v11465;

    // 0x1427be3e9: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be3ef: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be3fd: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be423: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v11614;

    // 0x1427be49d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be4a4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11776;

    // 0x1427be4ab: mov dword ptr [rbp - 0x224], eax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint32_t*)0x7fff001fec0c = 0x1;

    // 0x1427be4e3: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v11750;

    // 0x1427be4f5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be4fb: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v11893;

    // 0x1427be509: mov dword ptr [rbp - 0x22c], esi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint32_t*)0x7fff001fec04 = 0x1;

    // 0x1427be54d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be553: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v11999;

    // 0x1427be561: mov dword ptr [rbp - 0x220], esi
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x1;
    *(uint32_t*)0x7fff001fec10 = 0x1;

    // 0x1427be5a2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427be5a8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12098;

    // 0x1427be5b4: mov dword ptr [rbp - 0x228], edx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x1;
    *(uint32_t*)0x7fff001fec08 = 0x1;

    // 0x1427be60d: movzx edi, word ptr [rcx + rsi]
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x1427be670: cmp r8, 0x18
    *(bytes<0>*)<sym> = t505;

    // 0x1427be674: adc esi, 0
    *(bytes<0>*)<sym> = t506;

    // 0x1427be68f: cmp rdi, r8
    *(bytes<0>*)<sym> = v12359;

    // 0x1427be692: adc edx, 0
    *(bytes<0>*)<sym> = t507;

    // 0x1427be6b6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12447;

    // 0x1427be6f2: mov qword ptr [rbp - 0x360], rdi
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v12517;

    // 0x1427be727: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v12517;

    // 0x1427be74c: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12178;

    // 0x1427be777: mov qword ptr [rbp - 0x2a8], rdi
    *(uint8_t*)0x7fff001feb8f = t508;
    *(uint8_t*)0x7fff001feb8e = t509;
    *(uint8_t*)0x7fff001feb8d = t510;
    *(uint8_t*)0x7fff001feb8c = t511;
    *(uint8_t*)0x7fff001feb8b = t512;
    *(uint8_t*)0x7fff001feb8a = t513;
    *(uint8_t*)0x7fff001feb89 = t514;
    *(uint64_t*)0x7fff001feb88 = v12666;

    // 0x1427be7bf: mov qword ptr [rbp - 0x340], rdi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x1;
    *(uint8_t*)0x7fff001feaf3 = 0x40;
    *(uint8_t*)0x7fff001feaf2 = 0x23;
    *(uint8_t*)0x7fff001feaf1 = 0x43;
    *(uint64_t*)0x7fff001feaf0 = v12733;

    // 0x1427be8a5: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x7f;
    *(uint8_t*)0x7fff001feafc = 0xff;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x1f;
    *(uint8_t*)0x7fff001feaf9 = 0xf0;
    *(uint64_t*)0x7fff001feaf8 = v12957;

    // 0x1427be913: mov qword ptr [rbp - 0x330], r9
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v13095;

    // 0x1427be91e: mov qword ptr [rbp - 0x378], r11
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v13110;

    // 0x1427be929: mov qword ptr [rbp - 0x380], rdi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v13125;

    // 0x1427be93e: mov dword ptr [rbp - 0x238], edi
    *(uint8_t*)0x7fff001febfb = 0x1c;
    *(uint8_t*)0x7fff001febfa = 0x1f;
    *(uint8_t*)0x7fff001febf9 = 0xef;
    *(uint8_t*)0x7fff001febf8 = 0x5c;
    *(uint32_t*)0x7fff001febf8 = 0x1c1fef5c;

    // 0x1427be948: mov qword ptr [rbp - 0x388], r12
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v13164;

    // 0x1427be953: mov qword ptr [rbp - 0x390], r8
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v13179;

    // 0x1427be95e: mov qword ptr [rbp - 0x398], r15
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v13194;

    // 0x1427be969: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v13209;

    // 0x1427be974: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v13224;

    // 0x1427be99f: cmp rcx, r9
    *(bytes<0>*)<sym> = v13258;

    // 0x1427be9a2: adc r10d, 0
    *(bytes<0>*)<sym> = t515;

    // 0x1427be9a6: cmp rcx, 1
    *(bytes<0>*)<sym> = t516;

    // 0x1427be9ad: sbb r8d, -1
    *(bytes<0>*)<sym> = t517;

    // 0x1427be9d2: dec r8d
    *(bytes<0>*)<sym> = t518;

    // 0x1427be9d5: shr r8d, 0x17
    *(bytes<0>*)<sym> = t519;

    // 0x1427be9d9: and r8d, 1
    *(bytes<0>*)<sym> = t520;

    // 0x1427be9e7: mov edx, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x1427beb44: movzx edx, r9b
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x1427beb48: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t524;
    *(uint8_t*)0x7fff001fee06 = t525;
    *(uint8_t*)0x7fff001fee05 = t526;
    *(uint8_t*)0x7fff001fee04 = t527;
    *(uint8_t*)0x7fff001fee03 = t528;
    *(uint8_t*)0x7fff001fee02 = t529;
    *(uint8_t*)0x7fff001fee01 = t530;
    *(uint64_t*)0x7fff001fee00 = v13789;

    // 0x1427beb61: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t531;
    *(uint8_t*)0x7fff001fed8e = t532;
    *(uint8_t*)0x7fff001fed8d = t533;
    *(uint8_t*)0x7fff001fed8c = t534;
    *(uint8_t*)0x7fff001fed8b = t535;
    *(uint8_t*)0x7fff001fed8a = t536;
    *(uint8_t*)0x7fff001fed89 = t537;
    *(uint64_t*)0x7fff001fed88 = v13812;

    // 0x1427beb75: cmp r13, rcx
    *(bytes<0>*)<sym> = t538;

    // 0x1427beb7c: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t539;
    *(uint8_t*)0x7fff001fee2d = t539;

    // 0x1427bebbb: cmp r8, rcx
    *(bytes<0>*)<sym> = t540;

    // 0x1427bebc4: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13925;

    // 0x1427bebfa: mov edx, r11d
    *(bytes<0>*)<sym> = t541;

    // 0x1427bec0f: cmp r8, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x1427bec15: mov dword ptr [rbp - 0x200], eax
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = t543;
    *(uint32_t*)0x7fff001fec30 = t544;

    // 0x1427becff: movzx ecx, dl
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x1427bed02: and ecx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x1427bed04: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t548;
    *(uint8_t*)0x7fff001fed5e = t549;
    *(uint8_t*)0x7fff001fed5d = t550;
    *(uint8_t*)0x7fff001fed5c = t551;
    *(uint8_t*)0x7fff001fed5b = t552;
    *(uint8_t*)0x7fff001fed5a = t553;
    *(uint8_t*)0x7fff001fed59 = t554;
    *(uint64_t*)0x7fff001fed58 = v14315;

    // 0x1427bed28: mov qword ptr [rbp - 0x2a0], r15
    *(uint8_t*)0x7fff001feb97 = t555;
    *(uint8_t*)0x7fff001feb96 = t556;
    *(uint8_t*)0x7fff001feb95 = t557;
    *(uint8_t*)0x7fff001feb94 = t558;
    *(uint8_t*)0x7fff001feb93 = t559;
    *(uint8_t*)0x7fff001feb92 = t560;
    *(uint8_t*)0x7fff001feb91 = t561;
    *(uint64_t*)0x7fff001feb90 = v14349;

    // 0x1427bed3a: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = t562;
    *(uint8_t*)0x7fff001feb9e = t563;
    *(uint8_t*)0x7fff001feb9d = t564;
    *(uint8_t*)0x7fff001feb9c = t565;
    *(uint8_t*)0x7fff001feb9b = t566;
    *(uint8_t*)0x7fff001feb9a = t567;
    *(uint8_t*)0x7fff001feb99 = t568;
    *(uint64_t*)0x7fff001feb98 = v14380;

    // 0x1427bed4e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t569;
    *(uint8_t*)0x7fff001fee26 = t570;
    *(uint8_t*)0x7fff001fee25 = t571;
    *(uint8_t*)0x7fff001fee24 = t572;
    *(uint8_t*)0x7fff001fee23 = t573;
    *(uint8_t*)0x7fff001fee22 = t574;
    *(uint8_t*)0x7fff001fee21 = t575;
    *(uint64_t*)0x7fff001fee20 = v14406;

    // 0x1427bed55: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14425;

    // 0x1427bed5d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v14438;

    // 0x1427bed73: mov esi, eax
    *(bytes<0>*)<sym> = t576;

    // 0x1427bed7a: and esi, edi
    *(bytes<0>*)<sym> = t577;

    // 0x1427bed7c: mov ebx, edx
    *(bytes<0>*)<sym> = t578;

    // 0x1427bed7e: and ebx, edi
    *(bytes<0>*)<sym> = t579;

    // 0x1427bed90: sub edx, r11d
    *(bytes<0>*)<sym> = t578;

    // 0x1427bed93: and edx, edi
    *(bytes<0>*)<sym> = t580;

    // 0x1427bed97: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427beda0: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bedb2: mov dword ptr [rbp - 0x18], r10d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1427bedca: add eax, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x1427bedd0: and r10d, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x1427bedd6: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bede0: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bedf6: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427bee0e: sub ecx, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x1427bee1b: and edi, esi
    *(bytes<0>*)<sym> = t583;

    // 0x1427bee1d: shr edi, 0xf
    *(bytes<0>*)<sym> = t584;

    // 0x1427bee28: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t585;
    *(uint8_t*)0x7fff001fee16 = t586;
    *(uint8_t*)0x7fff001fee15 = t587;
    *(uint8_t*)0x7fff001fee14 = t588;
    *(uint8_t*)0x7fff001fee13 = t589;
    *(uint8_t*)0x7fff001fee12 = t590;
    *(uint8_t*)0x7fff001fee11 = t591;
    *(uint64_t*)0x7fff001fee10 = v14758;

    // 0x1427bee33: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14778;

    // 0x1427bee40: mov esi, r9d
    *(bytes<0>*)<sym> = t592;

    // 0x1427bef5e: movzx eax, cl
    *(bytes<0>*)<sym> = t593;
    *(bytes<0>*)<sym> = t594;

    // 0x1427bef64: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15168;

    // 0x1427bef70: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t595;
    *(uint8_t*)0x7fff001fee26 = t596;
    *(uint8_t*)0x7fff001fee25 = t597;
    *(uint8_t*)0x7fff001fee24 = t598;
    *(uint8_t*)0x7fff001fee23 = t599;
    *(uint8_t*)0x7fff001fee22 = t600;
    *(uint8_t*)0x7fff001fee21 = t601;
    *(uint64_t*)0x7fff001fee20 = v15188;

    // 0x1427bef9a: mov eax, r14d
    *(bytes<0>*)<sym> = t602;

    // 0x1427befa6: and eax, r10d
    *(bytes<0>*)<sym> = t603;

    // 0x1427befab: cmp r15d, eax
    *(bytes<0>*)<sym> = t604;

    // 0x1427befb1: lea esi, [rdx + rdi]
    *(bytes<0>*)<sym> = t605;

    // 0x1427befb4: sub edi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t606;

    // 0x1427befb7: add edi, edx
    *(bytes<0>*)<sym> = t607;

    // 0x1427befbc: and r9d, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x1427befc2: cmp r13d, r9d
    *(bytes<0>*)<sym> = t609;

    // 0x1427befcc: test esi, 0xffffff
    *(bytes<0>*)<sym> = t610;

    // 0x1427befd6: and r9d, edx
    *(bytes<0>*)<sym> = t611;

    // 0x1427befd9: or r9d, r10d
    *(bytes<0>*)<sym> = t612;

    // 0x1427befdc: sub ecx, r8d
    *(bytes<0>*)<sym> = t613;

    // 0x1427befdf: add ecx, r9d
    *(bytes<0>*)<sym> = t614;

    // 0x1427befe9: and esi, edx
    *(bytes<0>*)<sym> = t615;

    // 0x1427befeb: shr esi, 0xf
    *(bytes<0>*)<sym> = t616;

    // 0x1427befff: mov edx, r11d
    *(bytes<0>*)<sym> = t617;

    // 0x1427bf178: movzx eax, r11b
    *(bytes<0>*)<sym> = t618;
    *(bytes<0>*)<sym> = t619;

    // 0x1427bf17c: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = t620;
    *(uint8_t*)0x7fff001fece2 = t621;
    *(uint8_t*)0x7fff001fece1 = t622;
    *(uint32_t*)0x7fff001fece0 = v15877;

    // 0x1427bf197: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15889;

    // 0x1427bf1a8: cmp rsi, rax
    *(bytes<0>*)<sym> = t623;

    // 0x1427bf1af: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = t624;
    *(uint8_t*)0x7fff001fee2e = t624;

    // 0x1427bf1ec: cmp rdi, rax
    *(bytes<0>*)<sym> = t625;

    // 0x1427bf22a: mov ecx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x1427bf239: cmp rdi, rdx
    *(bytes<0>*)<sym> = t627;

    // 0x1427bf23f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t628;
    *(uint8_t*)0x7fff001fee2f = t628;

    // 0x1427bf244: movzx eax, cl
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x1427bf247: or eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t631;

    // 0x1427bf287: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x74;
    *(uint8_t*)0x7fff001fecd6 = 0x58;
    *(uint8_t*)0x7fff001fecd5 = 0x48;
    *(uint8_t*)0x7fff001fecd4 = 0xca;
    *(uint8_t*)0x7fff001fecd3 = 0x23;
    *(uint8_t*)0x7fff001fecd2 = 0x6e;
    *(uint8_t*)0x7fff001fecd1 = 0xa3;
    *(uint64_t*)0x7fff001fecd0 = v16178;

    // 0x1427bf2e0: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v16300;

    // 0x1427bf2f7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t632;
    *(uint8_t*)0x7fff001fed8e = t633;
    *(uint8_t*)0x7fff001fed8d = t634;
    *(uint8_t*)0x7fff001fed8c = t635;
    *(uint8_t*)0x7fff001fed8b = t636;
    *(uint8_t*)0x7fff001fed8a = t637;
    *(uint8_t*)0x7fff001fed89 = t638;
    *(uint64_t*)0x7fff001fed88 = v16334;

    // 0x1427bf322: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t639;
    *(uint8_t*)0x7fff001fee26 = t640;
    *(uint8_t*)0x7fff001fee25 = t641;
    *(uint8_t*)0x7fff001fee24 = t642;
    *(uint8_t*)0x7fff001fee23 = t643;
    *(uint8_t*)0x7fff001fee22 = t644;
    *(uint8_t*)0x7fff001fee21 = t645;
    *(uint64_t*)0x7fff001fee20 = v16365;

    // 0x1427bf3b9: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t646;
    *(uint8_t*)0x7fff001fecde = t647;
    *(uint8_t*)0x7fff001fecdd = t648;
    *(uint8_t*)0x7fff001fecdc = t649;
    *(uint8_t*)0x7fff001fecdb = t650;
    *(uint8_t*)0x7fff001fecda = t651;
    *(uint8_t*)0x7fff001fecd9 = t652;
    *(uint64_t*)0x7fff001fecd8 = v16571;

    // 0x1427bffac: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v20244;

    // 0x1427c01cd: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint64_t*)0x7fff001fec88 = v20896;

    // 0x1427c01dc: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x1427c02f9: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x1;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x1427c0525: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint8_t*)0x7fff001fedb0 = 0xff;
    *(uint32_t*)0x7fff001fedb0 = 0xffffffff;

    // 0x1427c0650: mov dword ptr [rbp - 0x7c], edi
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint32_t*)0x7fff001fedb4 = 0xffffffff;

    // 0x1427c075e: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0xff;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xff;
    *(uint64_t*)0x7fff001fec80 = v22611;

    // 0x1427c078b: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xff;
    *(uint64_t*)0x7fff001fec90 = v22682;

    // 0x1427c0795: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x1;

    // 0x1427c07ac: cmp rsi, r13
    *(bytes<0>*)<sym> = 0x1;

    // 0x1427c07b7: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v22744;

    // 0x1427c07ce: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v22776;

    // 0x1427c08da: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x3f;
    *(uint8_t*)0x7fff001fed85 = 0xff;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v23100;
```
