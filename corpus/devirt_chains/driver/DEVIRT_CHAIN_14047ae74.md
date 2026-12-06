# Devirtualized pseudocode — chain driver_14047ae74

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047ae74` |
| seed | `0x59c1a67e8547bffb` |
| insns_emulated | `4000` |
| expected_insns | `1101` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd250b2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2355 |
| raw mem_writes | 5244 |
| stmts after lifting | 4959 |
| constant-only writes before fold | 2714 |
| constant-only writes after fold  | 2714 |
| byte-stores coalesced | 259 |
| stmts killed by DCE | 1972 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd250b4
```

## CSE common sub-expressions

```
    t1 = (v2877 & v2875)
    t2 = (0xe8 + v2807)
    t3 = (v2886 & v2875)
    t4 = (v2895 >> 0x23)
    t5 = zext<?>(v2912)
    t6 = zext<?>(v2915)
    t7 = (v2916 << 0x23)
    t8 = (v2888 - v2931)
    t9 = (v2933 + v2924)
   t10 = (v3027 - v2949)
   t11 = (v3043 + v3035)
   t12 = (v3070 + v2795)
   t13 = (v3108 + 0xffffffffffffff80)
   t14 = -(v3070)
   t15 = (v2807 + v3360)
   t16 = (v3362 & v2875)
   t17 = zext<?>(v3379)
   t18 = zext<?>(v3382)
   t19 = (v3383 << 0x23)
   t20 = (v3391 | v3364)
   t21 = (v3414 - v3398)
   t22 = (v2807 + 0x418)
   t23 = (v3430 & v2875)
   t24 = zext<?>(v3453)
   t25 = (v3454 << 0x23)
   t26 = (v3502 | v3438)
   t27 = (v3687 - v3509)
   t28 = (v3817 - v3509)
   t29 = (v3509 + v3811)
   t30 = (v3819 - v3811)
   t31 = (v4717 ^ v4713)
   t32 = (v4719 * v4713)
   t33 = (v4730 >> 0x3c)
   t34 = (v4739 >> 0x20)
   t35 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t36 = (v4757 ^ v4755)
   t37 = (v4761 * v4755)
   t38 = (v4772 >> 0x3c)
   t39 = (v4781 >> 0x20)
   t40 = (v4783 >> (zext<64>(extract<7:0>(v4774)) & 0x3f))
   t41 = (v4748 ^ v4726)
   t42 = (v4797 * v4713)
   t43 = (v4790 ^ v4768)
   t44 = (v4808 * v4755)
   t45 = (v4815 ^ v4804)
   t46 = (v4826 + v4819)
   t47 = (v4838 ^ v4836)
   t48 = (v4840 * v4836)
   t49 = (v4851 >> 0x3c)
   t50 = (v4860 >> 0x20)
   t51 = (v4862 >> (zext<64>(extract<7:0>(v4853)) & 0x3f))
   t52 = (v4869 ^ v4847)
   t53 = (v4876 * v4836)
   t54 = (v4883 ^ v4804)
   t55 = (v4894 ^ v4887)
   t56 = (v4905 ^ v4903)
   t57 = (v4907 * v4903)
   t58 = (v4918 >> 0x3c)
   t59 = (v4927 >> 0x20)
   t60 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
   t61 = (v4936 ^ v4914)
   t62 = (v4943 * v4903)
   t63 = (v4950 ^ v4804)
   t64 = (v4961 ^ v4954)
   t65 = (v4963 | v4896)
   t66 = concat(0x0, ((v4982 == 1) ? 0x1 : 0x0))
   t67 = (v4988 ^ v4986)
   t68 = (v4990 * v4986)
   t69 = (v5001 >> 0x3c)
   t70 = (v5010 >> 0x20)
   t71 = (v5012 >> (zext<64>(extract<7:0>(v5003)) & 0x3f))
   t72 = (v5019 ^ v4997)
   t73 = (v5026 * v4986)
   t74 = (v5033 ^ v4804)
   t75 = concat(0x0, ((v5059 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v5063)
   t77 = (v5064 * v4828)
   t78 = (v5386 - v5071)
   t79 = (v5388 + 0xe59f2)
   t80 = (v5537 + v5071)
   t81 = (v5071 + v5417)
   t82 = (v5566 - v5558)
   t83 = (v5576 + v5568)
   t84 = (v5558 + v5694)
   t85 = (v5728 - v5720)
   t86 = (v6036 - v5720)
   t87 = (v6083 + v6075)
   t88 = (v6097 ^ v6093)
   t89 = (v6099 * v6093)
   t90 = (v6110 >> 0x3c)
   t91 = (v6119 >> 0x20)
   t92 = (v6121 >> (zext<64>(extract<7:0>(v6112)) & 0x3f))
   t93 = (v6180 - v6172)
   t94 = (v6128 ^ v6106)
   t95 = (v6190 * v6093)
   t96 = (v6203 ^ v6201)
   t97 = (v6205 * v6201)
   t98 = (v6216 >> 0x3c)
   t99 = (v6225 >> 0x20)
  t100 = (v6227 >> (zext<64>(extract<7:0>(v6218)) & 0x3f))
  t101 = (v6234 ^ v6212)
  t102 = (v6241 * v6201)
  t103 = (v6248 ^ v6197)
  t104 = concat(0x0, ((v6302 == 1) ? 0x1 : 0x0))
  t105 = (v6308 ^ v6306)
  t106 = (v6310 * v6306)
  t107 = (v6321 >> 0x3c)
  t108 = (v6330 >> 0x20)
  t109 = (v6332 >> (zext<64>(extract<7:0>(v6323)) & 0x3f))
  t110 = (v6339 ^ v6317)
  t111 = (v6356 * v6306)
  t112 = (v6363 ^ v6197)
  t113 = concat(0xebc17f31e294b9, ((v6382 == 1) ? 0x1 : 0x0))
  t114 = (v6392 ^ v6390)
  t115 = (v6394 * v6390)
  t116 = (v6405 >> 0x3c)
  t117 = (v6414 >> 0x20)
  t118 = (v6416 >> (zext<64>(extract<7:0>(v6407)) & 0x3f))
  t119 = (v6423 ^ v6401)
  t120 = (v6455 * v6390)
  t121 = zext<?>(v6466)
  t122 = concat(extract<63:8>(v6467), (((v6302 == 1) ? 0x1 : 0x0) & ((v6382 == 1) ? 0x1 : 0x0)))
  t123 = concat(extract<63:8>(v6467), 0x0)
  t124 = (v6462 ^ v6197)
  t125 = concat(0x0, ((v6505 == 1) ? 0x1 : 0x0))
  t126 = (v6095 ^ v6509)
  t127 = (v6511 * v6509)
  t128 = (v6522 >> 0x3c)
  t129 = (v6531 >> 0x20)
  t130 = (v6533 >> (zext<64>(extract<7:0>(v6524)) & 0x3f))
  t131 = (v6540 ^ v6518)
  t132 = (v6547 * v6509)
  t133 = (v6554 ^ v6197)
  t134 = (v6558 - v5720)
  t135 = (v6597 + v6589)
  t136 = (v5417 + v5539)
  t137 = (v6607 + v5694)
  t138 = (v6639 + v6631)
  t139 = (v6702 - v6694)
  t140 = (v6712 + v6704)
  t141 = (v6759 - v6746)
  t142 = (v6775 + v6767)
  t143 = (v6714 - v6746)
  t144 = (v6746 + v6694)
  t145 = (v6841 + v6833)
  t146 = concat(0x0, (((v6505 == 1) ? 0x1 : 0x0) & ((v6382 == 1) ? 0x1 : 0x0)))
  t147 = (v7103 & v7099)
  t148 = (v7105 * 0x2)
  t149 = (v7099 + v7101)
  t150 = (v7114 - v7112)
  t151 = (v7132 & v7134)
  t152 = (v7122 & v7134)
  t153 = (v7124 & v7134)
  t154 = (v7157 >> 0x23)
  t155 = (v7166 >> 0x22)
  t156 = zext<?>(v7177)
  t157 = concat(0x0, (((~(v7194) & ~(v7198)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v7202)
  t159 = zext<?>(v7266)
  t160 = zext<?>(v7275)
  t161 = zext<?>(v7284)
  t162 = (v7285 << 0x23)
  t163 = (v7293 | v7150)
  t164 = (v7307 - v7300)
  t165 = (v7327 - v7300)
  t166 = (v7334 - v7319)
  t167 = (v7350 + v7342)
  t168 = (v7319 + v7300)
  t169 = (v7168 - v7300)
  t170 = (v7463 + v7300)
  t171 = (v7513 - v7500)
  t172 = (v7529 + v7521)
  t173 = (v7717 - v7715)
  t174 = (v7752 - v7761)
  t175 = (v7811 + v7763)
  t176 = (v7907 + v7903)
  t177 = (v7899 - v7909)
  t178 = (v7925 + v7917)
  t179 = (v7909 + v7937)
  t180 = (v7937 + v7903)
  t181 = (v7968 - v7961)
  t182 = (v7970 + v7978)
  t183 = (v7992 - v7988)
  t184 = (v7994 - v7961)
  t185 = (v8002 + v7978)
  t186 = -(v7949)
  t187 = (v7988 + v7961)
  t188 = (v8098 + v8090)
  t189 = (v8201 + v5539)
  t190 = (v8366 + v6664)
  t191 = (v8815 * v8813)
  t192 = (v8817 + v8557)
  t193 = (v11536 ^ v11534)
  t194 = (v11538 * v11534)
  t195 = (v11549 >> 0x3c)
  t196 = (v11558 >> 0x20)
  t197 = (v11560 >> (zext<64>(extract<7:0>(v11551)) & 0x3f))
  t198 = (v11567 ^ v11545)
  t199 = (v11594 * v11534)
  t200 = (v11607 ^ v11605)
  t201 = (v11611 * v11605)
  t202 = (v11622 >> 0x3c)
  t203 = (v11631 >> 0x20)
  t204 = (v11633 >> (zext<64>(extract<7:0>(v11624)) & 0x3f))
  t205 = (v11640 ^ v11618)
  t206 = (v11647 * v11605)
  t207 = (v11601 ^ v11654)
  t208 = concat(extract<63:8>(v10895), ((v11711 == 1) ? 0x1 : 0x0))
  t209 = (v11721 ^ v11719)
  t210 = (v11723 * v11719)
  t211 = (v11734 >> 0x3c)
  t212 = (v11743 >> 0x20)
  t213 = (v11745 >> (zext<64>(extract<7:0>(v11736)) & 0x3f))
  t214 = (v11752 ^ v11730)
  t215 = (v11776 * v11719)
  t216 = (v11783 ^ v11654)
  t217 = concat(0x0, ((v11809 == 1) ? 0x1 : 0x0))
  t218 = (v11822 ^ v11820)
  t219 = (v11824 * v11820)
  t220 = (v11835 >> 0x3c)
  t221 = (v11844 >> 0x20)
  t222 = (v11846 >> (zext<64>(extract<7:0>(v11837)) & 0x3f))
  t223 = (v11853 ^ v11831)
  t224 = (v11877 * v11820)
  t225 = zext<?>(v11888)
  t226 = concat(extract<63:8>(v11889), (((v11711 == 1) ? 0x1 : 0x0) & ((v11809 == 1) ? 0x1 : 0x0)))
  t227 = concat(extract<63:8>(v11889), 0x0)
  t228 = (v11884 ^ v11654)
  t229 = concat(0x0, ((v11927 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v11931)
  t231 = (v11943 ^ v11941)
  t232 = (v11945 * v11941)
  t233 = (v11956 >> 0x3c)
  t234 = (v11965 >> 0x20)
  t235 = (v11967 >> (zext<64>(extract<7:0>(v11958)) & 0x3f))
  t236 = (v11974 ^ v11952)
  t237 = (v11981 * v11941)
  t238 = (v11988 ^ v11654)
  t239 = (v12028 + v12020)
  t240 = (v12074 ^ v12070)
  t241 = (v12076 * v12070)
  t242 = (v12087 >> 0x3c)
  t243 = (v12096 >> 0x20)
  t244 = (v12098 >> (zext<64>(extract<7:0>(v12089)) & 0x3f))
  t245 = (v12105 ^ v12083)
  t246 = (v12121 ^ v12119)
  t247 = (v12123 * v12119)
  t248 = (v12134 >> 0x3c)
  t249 = (v12143 >> 0x20)
  t250 = (v12145 >> (zext<64>(extract<7:0>(v12136)) & 0x3f))
  t251 = (v12112 * v12070)
  t252 = (v12152 ^ v12130)
  t253 = (v12163 * v12119)
  t254 = (v12170 ^ v12159)
  t255 = (v12183 ^ v12181)
  t256 = (v12187 * v12181)
  t257 = (v12198 >> 0x3c)
  t258 = (v12207 >> 0x20)
  t259 = (v12209 >> (zext<64>(extract<7:0>(v12200)) & 0x3f))
  t260 = (v12223 ^ v12174)
  t261 = (v12216 ^ v12194)
  t262 = (v12232 * v12181)
  t263 = (v12239 ^ v12159)
  t264 = (v12250 ^ v12243)
  t265 = (v12252 | v12225)
  t266 = concat(extract<63:8>(v12297), ((v12302 == 1) ? 0x1 : 0x0))
  t267 = (v12308 ^ v12306)
  t268 = (v12310 * v12306)
  t269 = (v12321 >> 0x3c)
  t270 = (v12330 >> 0x20)
  t271 = (v12332 >> (zext<64>(extract<7:0>(v12323)) & 0x3f))
  t272 = (v12339 ^ v12317)
  t273 = (v12361 * v12306)
  t274 = concat(extract<63:8>(v12297), 0x0)
  t275 = (v12368 ^ v12159)
  t276 = concat(0x0, ((v12394 == 1) ? 0x1 : 0x0))
  t277 = (v12424 ^ v12422)
  t278 = (v12426 * v12422)
  t279 = (v12437 >> 0x3c)
  t280 = (v12446 >> 0x20)
  t281 = (v12448 >> (zext<64>(extract<7:0>(v12439)) & 0x3f))
  t282 = (v12455 ^ v12433)
  t283 = (v12462 * v12422)
  t284 = (v12469 ^ v12159)
  t285 = (v12520 + v12512)
  t286 = zext<?>(v13331)
  t287 = concat(extract<63:8>(v13332), 0x0)
  t288 = zext<?>(v13350)
  t289 = (v13547 - v13545)
  t290 = (v13526 - v13545)
  t291 = (v13684 - v13686)
  t292 = -(v13686)
  t293 = zext<?>(v13766)
  t294 = zext<?>(v13769)
  t295 = zext<?>(v13777)
  t296 = zext<?>(v13780)
  t297 = (v13788 >> 0x15)
  t298 = zext<?>(v13797)
  t299 = zext<?>(v13800)
  t300 = zext<?>(v13816)
  t301 = (v13817 << 0x15)
  t302 = (v13781 | v13850)
  t303 = zext<?>(v13864)
  t304 = (v13872 >> 0x2a)
  t305 = zext<?>(v13881)
  t306 = zext<?>(v13884)
  t307 = zext<?>(v13900)
  t308 = (v13901 << 0x2a)
  t309 = (v13857 & v13918)
  t310 = (v13920 | v13911)
  t311 = zext<?>(v13934)
  t312 = (v13942 >> 0x3f)
  t313 = concat(extract<63:8>(v13935), (((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0))
  t314 = concat(extract<63:8>(v13935), ((((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v13944)))
  t315 = zext<?>(v13969)
  t316 = (v13970 << 0x3f)
  t317 = ((extract<0:0>((v13927 >> 0x3f)) == 0) ? v13927 : (v13927 & (v13927 - 0x8000000000000000)))
  t318 = (v13980 | v13972)
  t319 = (v14005 - v13982)
  t320 = (v14027 - v14019)
  t321 = (v14041 - v14019)
  t322 = zext<?>(v14190)
  t323 = zext<?>(v14198)
  t324 = zext<?>(v14224)
  t325 = (v14188 >> 0x15)
  t326 = zext<?>(v14270)
  t327 = zext<?>(v14273)
  t328 = concat(0x0, (((~(v14290) & ~(v14294)) == 1) ? 0x1 : 0x0))
  t329 = concat(0x0, (((~(v14307) & ~(v14311)) == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v14322)
  t331 = zext<?>(v14333)
  t332 = zext<?>(v14342)
  t333 = (v14343 << 0x15)
  t334 = zext<?>(v14380)
  t335 = zext<?>(v14388)
  t336 = (v14243 >> 0x2a)
  t337 = zext<?>(v14437)
  t338 = zext<?>(v14440)
  t339 = concat(0x0, (((~(v14457) & ~(v14461)) == 1) ? 0x1 : 0x0))
  t340 = zext<?>(v14489)
  t341 = concat(0x0, ((v14510 == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v14514)
  t343 = zext<?>(v14517)
  t344 = zext<?>(v14525)
  t345 = concat(0x0, (((~(v14542) & ~(v14546)) == 1) ? 0x1 : 0x0))
  t346 = zext<?>(v14550)
  t347 = zext<?>(v14553)
  t348 = zext<?>(v14562)
  t349 = concat(0x0, ((v14583 == 1) ? 0x1 : 0x0))
  t350 = (v14589 & v14587)
  t351 = zext<?>(v14598)
  t352 = zext<?>(v14601)
  t353 = zext<?>(v14609)
  t354 = zext<?>(v14617)
  t355 = zext<?>(v14630)
  t356 = zext<?>(v14638)
  t357 = zext<?>(v14647)
  t358 = zext<?>(v14656)
  t359 = (v14648 << 0x2a)
  t360 = (v14591 | v14664)
  t361 = (v14687 >> 0x3f)
  t362 = zext<?>(v14696)
  t363 = concat(extract<63:8>(v14697), extract<7:0>(v14689))
  t364 = concat(extract<63:8>(v14706), (extract<7:0>(v14706) ^ extract<7:0>(v14689)))
  t365 = concat(0x0, (((v14510 == 1) ? 0x1 : 0x0) & v14486))
  t366 = concat(0x0, ((((~(v14457) & ~(v14461)) == 1) ? 0x1 : 0x0) | (((v14510 == 1) ? 0x1 : 0x0) & v14486)))
  t367 = zext<?>(v14769)
  t368 = concat(0xb1989c14fee1be, ((v14783 == 1) ? 0x1 : 0x0))
  t369 = concat(0xb1989c14fee1be, (((v14783 == 1) ? 0x1 : 0x0) & ((((~(v14457) & ~(v14461)) == 1) ? 0x1 : 0x0) | (((v14510 == 1) ? 0x1 : 0x0) & v14486))))
  t370 = concat(0xb1989c14fee1be, ((((v14783 == 1) ? 0x1 : 0x0) & ((((~(v14457) & ~(v14461)) == 1) ? 0x1 : 0x0) | (((v14510 == 1) ? 0x1 : 0x0) & v14486))) | (((~(v14722) & ~(v14726)) == 1) ? 0x1 : 0x0)))
  t371 = concat(0xb1989c14fee1be, (((((v14783 == 1) ? 0x1 : 0x0) & ((((~(v14457) & ~(v14461)) == 1) ? 0x1 : 0x0) | (((v14510 == 1) ? 0x1 : 0x0) & v14486))) | (((~(v14722) & ~(v14726)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v14706) ^ extract<7:0>(v14689))))
  t372 = (0x588d6 + (v14816 + v14818))
  t373 = concat(extract<63:8>(v14818), (((~(v14810) & ~(v14814)) == 1) ? 0x1 : 0x0))
  t374 = concat(0x0, (((v14583 == 1) ? 0x1 : 0x0) & v14319))
  t375 = concat(0x0, ((((~(v14542) & ~(v14546)) == 1) ? 0x1 : 0x0) | (((v14583 == 1) ? 0x1 : 0x0) & v14319)))
  t376 = zext<?>(v14964)
  t377 = zext<?>(v14973)
  t378 = concat(extract<63:8>(v14924), ((v14987 == 1) ? 0x1 : 0x0))
  t379 = concat(extract<63:8>(v14924), (((v14987 == 1) ? 0x1 : 0x0) & ((((~(v14542) & ~(v14546)) == 1) ? 0x1 : 0x0) | (((v14583 == 1) ? 0x1 : 0x0) & v14319))))
  t380 = concat(extract<63:8>(v14924), ((((v14987 == 1) ? 0x1 : 0x0) & ((((~(v14542) & ~(v14546)) == 1) ? 0x1 : 0x0) | (((v14583 == 1) ? 0x1 : 0x0) & v14319))) | (((~(v14810) & ~(v14814)) == 1) ? 0x1 : 0x0)))
  t381 = concat(extract<63:8>(v14924), (((((v14987 == 1) ? 0x1 : 0x0) & ((((~(v14542) & ~(v14546)) == 1) ? 0x1 : 0x0) | (((v14583 == 1) ? 0x1 : 0x0) & v14319))) | (((~(v14810) & ~(v14814)) == 1) ? 0x1 : 0x0)) ^ (((((v14783 == 1) ? 0x1 : 0x0) & ((((~(v14457) & ~(v14461)) == 1) ? 0x1 : 0x0) | (((v14510 == 1) ? 0x1 : 0x0) & v14486))) | (((~(v14722) & ~(v14726)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v14706) ^ extract<7:0>(v14689)))))
  t382 = zext<?>(v15013)
  t383 = (v15014 << 0x3f)
  t384 = ((extract<0:0>((v15023 >> 0x3f)) == 0) ? v15023 : (v15023 & (v15023 - 0x8000000000000000)))
  t385 = (v15026 | v15016)
  t386 = (v15148 - v15028)
  t387 = zext<?>(v15356)
  t388 = (v15446 - v15444)
  t389 = (v15481 - v15479)
  t390 = (v15491 + v15483)
  t391 = (v15618 * v15354)
  t392 = (v15688 - v15690)
  t393 = (v15730 - v15732)
  t394 = (v15746 - v15732)
  t395 = (v15564 + v15836)
  t396 = (v15846 - v15838)
  t397 = -(v15838)
  t398 = (v15898 + v15896)
  t399 = (v15908 + v15836)
  t400 = (v15942 + v15934)
  t401 = (v15977 - v15836)
  t402 = (v15986 - v15994)
  t403 = (v16004 + v15996)
  t404 = (v15994 + v15836)
  t405 = (v16022 + v16014)
  t406 = (v15984 + v16069)
  t407 = (v16079 + v16071)
  t408 = (v16202 + v14820)
  t409 = (v16384 * v16382)
  t410 = (v16390 >> 0x20)
  t411 = (v16399 >> 0x3c)
  t412 = (v16392 >> (zext<64>(extract<7:0>(v16401)) & 0x3f))
  t413 = (v16408 ^ v16386)
  t414 = (v16417 * v16382)
  t415 = (v16424 ^ v16378)
  t416 = (v16449 * v16428)
  t417 = -(v16451)
  t418 = (v16467 * v16428)
  t419 = (v16473 ^ v16378)
  t420 = (v16475 ^ v16469)
  t421 = (v16489 * v16428)
  t422 = (v16495 - v16491)
  t423 = extract<63:56>(v2048)
  t424 = extract<55:48>(v2048)
  t425 = extract<47:40>(v2048)
  t426 = extract<39:32>(v2048)
  t427 = extract<31:24>(v2048)
  t428 = extract<23:16>(v2048)
  t429 = extract<15:8>(v2048)
  t430 = extract<63:56>(v2050)
  t431 = extract<55:48>(v2050)
  t432 = extract<47:40>(v2050)
  t433 = extract<39:32>(v2050)
  t434 = extract<31:24>(v2050)
  t435 = extract<23:16>(v2050)
  t436 = extract<15:8>(v2050)
  t437 = extract<63:56>(v2054)
  t438 = extract<55:48>(v2054)
  t439 = extract<47:40>(v2054)
  t440 = extract<39:32>(v2054)
  t441 = extract<31:24>(v2054)
  t442 = extract<23:16>(v2054)
  t443 = extract<15:8>(v2054)
  t444 = extract<63:56>(v2058)
  t445 = extract<55:48>(v2058)
  t446 = extract<47:40>(v2058)
  t447 = extract<39:32>(v2058)
  t448 = extract<31:24>(v2058)
  t449 = extract<23:16>(v2058)
  t450 = extract<15:8>(v2058)
  t451 = extract<63:56>(v2056)
  t452 = extract<55:48>(v2056)
  t453 = extract<47:40>(v2056)
  t454 = extract<39:32>(v2056)
  t455 = extract<31:24>(v2056)
  t456 = extract<23:16>(v2056)
  t457 = extract<15:8>(v2056)
  t458 = extract<63:56>(v2051)
  t459 = extract<55:48>(v2051)
  t460 = extract<47:40>(v2051)
  t461 = extract<39:32>(v2051)
  t462 = extract<31:24>(v2051)
  t463 = extract<23:16>(v2051)
  t464 = extract<15:8>(v2051)
  t465 = extract<63:56>(v2053)
  t466 = extract<55:48>(v2053)
  t467 = extract<47:40>(v2053)
  t468 = extract<39:32>(v2053)
  t469 = extract<31:24>(v2053)
  t470 = extract<23:16>(v2053)
  t471 = extract<15:8>(v2053)
  t472 = extract<63:56>(v2055)
  t473 = extract<55:48>(v2055)
  t474 = extract<47:40>(v2055)
  t475 = extract<39:32>(v2055)
  t476 = extract<31:24>(v2055)
  t477 = extract<23:16>(v2055)
  t478 = extract<15:8>(v2055)
  t479 = extract<63:56>(v2057)
  t480 = extract<55:48>(v2057)
  t481 = extract<47:40>(v2057)
  t482 = extract<39:32>(v2057)
  t483 = extract<31:24>(v2057)
  t484 = extract<23:16>(v2057)
  t485 = extract<15:8>(v2057)
  t486 = extract<63:56>(v2403)
  t487 = extract<55:48>(v2403)
  t488 = extract<47:40>(v2403)
  t489 = extract<39:32>(v2403)
  t490 = extract<31:24>(v2403)
  t491 = extract<23:16>(v2403)
  t492 = extract<15:8>(v2403)
  t493 = extract<63:56>(v2059)
  t494 = extract<55:48>(v2059)
  t495 = extract<47:40>(v2059)
  t496 = extract<39:32>(v2059)
  t497 = extract<31:24>(v2059)
  t498 = extract<23:16>(v2059)
  t499 = extract<15:8>(v2059)
  t500 = extract<63:56>(v2049)
  t501 = extract<55:48>(v2049)
  t502 = extract<47:40>(v2049)
  t503 = extract<39:32>(v2049)
  t504 = extract<31:24>(v2049)
  t505 = extract<23:16>(v2049)
  t506 = extract<15:8>(v2049)
  t507 = (v2888 - v2879)
  t508 = extract<31:0>(v2897)
  t509 = (v2912 + zext<?>(v2906))
  t510 = extract<63:56>(v3154)
  t511 = extract<55:48>(v3154)
  t512 = extract<47:40>(v3154)
  t513 = extract<39:32>(v3154)
  t514 = extract<31:24>(v3154)
  t515 = extract<23:16>(v3154)
  t516 = extract<15:8>(v3154)
  t517 = extract<63:56>(v3193)
  t518 = extract<55:48>(v3193)
  t519 = extract<47:40>(v3193)
  t520 = extract<39:32>(v3193)
  t521 = extract<31:24>(v3193)
  t522 = extract<23:16>(v3193)
  t523 = extract<15:8>(v3193)
  t524 = extract<63:56>(v3219)
  t525 = extract<55:48>(v3219)
  t526 = extract<47:40>(v3219)
  t527 = extract<39:32>(v3219)
  t528 = extract<31:24>(v3219)
  t529 = extract<23:16>(v3219)
  t530 = extract<15:8>(v3219)
  t531 = extract<63:56>(v3245)
  t532 = extract<55:48>(v3245)
  t533 = extract<47:40>(v3245)
  t534 = extract<39:32>(v3245)
  t535 = extract<31:24>(v3245)
  t536 = extract<23:16>(v3245)
  t537 = extract<15:8>(v3245)
  t538 = extract<63:56>(v3271)
  t539 = extract<55:48>(v3271)
  t540 = extract<47:40>(v3271)
  t541 = extract<39:32>(v3271)
  t542 = extract<31:24>(v3271)
  t543 = extract<23:16>(v3271)
  t544 = extract<15:8>(v3271)
  t545 = extract<63:56>(v3284)
  t546 = extract<55:48>(v3284)
  t547 = extract<47:40>(v3284)
  t548 = extract<39:32>(v3284)
  t549 = extract<31:24>(v3284)
  t550 = extract<23:16>(v3284)
  t551 = extract<15:8>(v3284)
  t552 = extract<63:56>(v3297)
  t553 = extract<55:48>(v3297)
  t554 = extract<47:40>(v3297)
  t555 = extract<39:32>(v3297)
  t556 = extract<31:24>(v3297)
  t557 = extract<23:16>(v3297)
  t558 = extract<15:8>(v3297)
  t559 = extract<63:56>(v3310)
  t560 = extract<55:48>(v3310)
  t561 = extract<47:40>(v3310)
  t562 = extract<39:32>(v3310)
  t563 = extract<31:24>(v3310)
  t564 = extract<23:16>(v3310)
  t565 = extract<15:8>(v3310)
  t566 = extract<63:56>(v3323)
  t567 = extract<55:48>(v3323)
  t568 = extract<47:40>(v3323)
  t569 = extract<39:32>(v3323)
  t570 = extract<31:24>(v3323)
  t571 = extract<23:16>(v3323)
  t572 = extract<15:8>(v3323)
  t573 = (v3364 - v3360)
  t574 = (v3379 + zext<?>(v3373))
  t575 = (v3438 - v2879)
  t576 = (extract<31:0>(v2897) + zext<?>(v3447))
  t577 = (v5037 - v5044)
  t578 = (extract<31:0>(v5061) & extract<31:0>(v4984))
  t579 = extract<63:56>(v5539)
  t580 = extract<55:48>(v5539)
  t581 = extract<47:40>(v5539)
  t582 = extract<39:32>(v5539)
  t583 = extract<31:24>(v5539)
  t584 = extract<23:16>(v5539)
  t585 = extract<15:8>(v5539)
  t586 = extract<63:56>(v5694)
  t587 = extract<55:48>(v5694)
  t588 = extract<47:40>(v5694)
  t589 = extract<39:32>(v5694)
  t590 = extract<31:24>(v5694)
  t591 = extract<23:16>(v5694)
  t592 = extract<15:8>(v5694)
  t593 = extract<63:56>(v5720)
  t594 = extract<55:48>(v5720)
  t595 = extract<47:40>(v5720)
  t596 = extract<39:32>(v5720)
  t597 = extract<31:24>(v5720)
  t598 = extract<23:16>(v5720)
  t599 = extract<15:8>(v5720)
  t600 = (v6280 - v6287)
  t601 = (v6367 - v6374)
  t602 = extract<31:0>(v6304)
  t603 = (v6483 - v6490)
  t604 = extract<63:56>(v6664)
  t605 = extract<55:48>(v6664)
  t606 = extract<47:40>(v6664)
  t607 = extract<39:32>(v6664)
  t608 = extract<31:24>(v6664)
  t609 = extract<23:16>(v6664)
  t610 = extract<15:8>(v6664)
  t611 = (extract<31:0>(v7170) & 0x1a80e726)
  t612 = (v7150 - v7143)
  t613 = (extract<31:0>(v7200) | v7177)
  t614 = (v7143 - v7136)
  t615 = extract<63:56>(v7220)
  t616 = extract<55:48>(v7220)
  t617 = extract<47:40>(v7220)
  t618 = extract<39:32>(v7220)
  t619 = extract<31:24>(v7220)
  t620 = extract<23:16>(v7220)
  t621 = extract<15:8>(v7220)
  t622 = extract<63:56>(v6862)
  t623 = extract<55:48>(v6862)
  t624 = extract<47:40>(v6862)
  t625 = extract<39:32>(v6862)
  t626 = extract<31:24>(v6862)
  t627 = extract<23:16>(v6862)
  t628 = extract<15:8>(v6862)
  t629 = (extract<31:0>(v7159) + zext<?>(v7212))
  t630 = (v7266 - v7202)
  t631 = (v7275 + 0x1d407393)
  t632 = extract<63:56>(v7404)
  t633 = extract<55:48>(v7404)
  t634 = extract<47:40>(v7404)
  t635 = extract<39:32>(v7404)
  t636 = extract<31:24>(v7404)
  t637 = extract<23:16>(v7404)
  t638 = extract<15:8>(v7404)
  t639 = extract<63:56>(v7467)
  t640 = extract<55:48>(v7467)
  t641 = extract<47:40>(v7467)
  t642 = extract<39:32>(v7467)
  t643 = extract<31:24>(v7467)
  t644 = extract<23:16>(v7467)
  t645 = extract<15:8>(v7467)
  t646 = extract<63:56>(v7581)
  t647 = extract<55:48>(v7581)
  t648 = extract<47:40>(v7581)
  t649 = extract<39:32>(v7581)
  t650 = extract<31:24>(v7581)
  t651 = extract<23:16>(v7581)
  t652 = extract<15:8>(v7581)
  t653 = extract<63:56>(v7731)
  t654 = extract<55:48>(v7731)
  t655 = extract<47:40>(v7731)
  t656 = extract<39:32>(v7731)
  t657 = extract<31:24>(v7731)
  t658 = extract<23:16>(v7731)
  t659 = extract<15:8>(v7731)
  t660 = extract<63:56>(v8063)
  t661 = extract<55:48>(v8063)
  t662 = extract<47:40>(v8063)
  t663 = extract<39:32>(v8063)
  t664 = extract<31:24>(v8063)
  t665 = extract<23:16>(v8063)
  t666 = extract<15:8>(v8063)
  t667 = extract<63:56>(v8108)
  t668 = extract<55:48>(v8108)
  t669 = extract<47:40>(v8108)
  t670 = extract<39:32>(v8108)
  t671 = extract<31:24>(v8108)
  t672 = extract<23:16>(v8108)
  t673 = extract<15:8>(v8108)
  t674 = extract<63:56>(v8209)
  t675 = extract<55:48>(v8209)
  t676 = extract<47:40>(v8209)
  t677 = extract<39:32>(v8209)
  t678 = extract<31:24>(v8209)
  t679 = extract<23:16>(v8209)
  t680 = extract<15:8>(v8209)
  t681 = extract<63:56>(v8392)
  t682 = extract<55:48>(v8392)
  t683 = extract<47:40>(v8392)
  t684 = extract<39:32>(v8392)
  t685 = extract<31:24>(v8392)
  t686 = extract<23:16>(v8392)
  t687 = extract<15:8>(v8392)
  t688 = extract<63:56>(v8419)
  t689 = extract<55:48>(v8419)
  t690 = extract<47:40>(v8419)
  t691 = extract<39:32>(v8419)
  t692 = extract<31:24>(v8419)
  t693 = extract<23:16>(v8419)
  t694 = extract<15:8>(v8419)
  t695 = extract<63:56>(v8432)
  t696 = extract<55:48>(v8432)
  t697 = extract<47:40>(v8432)
  t698 = extract<39:32>(v8432)
  t699 = extract<31:24>(v8432)
  t700 = extract<23:16>(v8432)
  t701 = extract<15:8>(v8432)
  t702 = extract<63:56>(v8565)
  t703 = extract<55:48>(v8565)
  t704 = extract<47:40>(v8565)
  t705 = extract<39:32>(v8565)
  t706 = extract<31:24>(v8565)
  t707 = extract<23:16>(v8565)
  t708 = extract<15:8>(v8565)
  t709 = extract<63:56>(v8595)
  t710 = extract<55:48>(v8595)
  t711 = extract<47:40>(v8595)
  t712 = extract<39:32>(v8595)
  t713 = extract<31:24>(v8595)
  t714 = extract<23:16>(v8595)
  t715 = extract<15:8>(v8595)
  t716 = extract<63:56>(v8608)
  t717 = extract<55:48>(v8608)
  t718 = extract<47:40>(v8608)
  t719 = extract<39:32>(v8608)
  t720 = extract<31:24>(v8608)
  t721 = extract<23:16>(v8608)
  t722 = extract<15:8>(v8608)
  t723 = extract<63:56>(v8623)
  t724 = extract<55:48>(v8623)
  t725 = extract<47:40>(v8623)
  t726 = extract<39:32>(v8623)
  t727 = extract<31:24>(v8623)
  t728 = extract<23:16>(v8623)
  t729 = extract<15:8>(v8623)
  t730 = extract<63:56>(v8649)
  t731 = extract<55:48>(v8649)
  t732 = extract<47:40>(v8649)
  t733 = extract<39:32>(v8649)
  t734 = extract<31:24>(v8649)
  t735 = extract<23:16>(v8649)
  t736 = extract<15:8>(v8649)
  t737 = extract<63:56>(v8662)
  t738 = extract<55:48>(v8662)
  t739 = extract<47:40>(v8662)
  t740 = extract<39:32>(v8662)
  t741 = extract<31:24>(v8662)
  t742 = extract<23:16>(v8662)
  t743 = extract<15:8>(v8662)
  t744 = extract<63:56>(v8675)
  t745 = extract<55:48>(v8675)
  t746 = extract<47:40>(v8675)
  t747 = extract<39:32>(v8675)
  t748 = extract<31:24>(v8675)
  t749 = extract<23:16>(v8675)
  t750 = extract<15:8>(v8675)
  t751 = extract<63:56>(v8688)
  t752 = extract<55:48>(v8688)
  t753 = extract<47:40>(v8688)
  t754 = extract<39:32>(v8688)
  t755 = extract<31:24>(v8688)
  t756 = extract<23:16>(v8688)
  t757 = extract<15:8>(v8688)
  t758 = extract<63:56>(v8701)
  t759 = extract<55:48>(v8701)
  t760 = extract<47:40>(v8701)
  t761 = extract<39:32>(v8701)
  t762 = extract<31:24>(v8701)
  t763 = extract<23:16>(v8701)
  t764 = extract<15:8>(v8701)
  t765 = extract<63:56>(v8714)
  t766 = extract<55:48>(v8714)
  t767 = extract<47:40>(v8714)
  t768 = extract<39:32>(v8714)
  t769 = extract<31:24>(v8714)
  t770 = extract<23:16>(v8714)
  t771 = extract<15:8>(v8714)
  t772 = extract<63:56>(v8821)
  t773 = extract<55:48>(v8821)
  t774 = extract<47:40>(v8821)
  t775 = extract<39:32>(v8821)
  t776 = extract<31:24>(v8821)
  t777 = extract<23:16>(v8821)
  t778 = extract<15:8>(v8821)
  t779 = extract<63:56>(v9461)
  t780 = extract<55:48>(v9461)
  t781 = extract<47:40>(v9461)
  t782 = extract<39:32>(v9461)
  t783 = extract<31:24>(v9461)
  t784 = extract<23:16>(v9461)
  t785 = extract<15:8>(v9461)
  t786 = extract<63:56>(v9525)
  t787 = extract<55:48>(v9525)
  t788 = extract<47:40>(v9525)
  t789 = extract<39:32>(v9525)
  t790 = extract<31:24>(v9525)
  t791 = extract<23:16>(v9525)
  t792 = extract<15:8>(v9525)
  t793 = extract<63:56>(v9589)
  t794 = extract<55:48>(v9589)
  t795 = extract<47:40>(v9589)
  t796 = extract<39:32>(v9589)
  t797 = extract<31:24>(v9589)
  t798 = extract<23:16>(v9589)
  t799 = extract<15:8>(v9589)
  t800 = extract<63:56>(v9717)
  t801 = extract<55:48>(v9717)
  t802 = extract<47:40>(v9717)
  t803 = extract<39:32>(v9717)
  t804 = extract<31:24>(v9717)
  t805 = extract<23:16>(v9717)
  t806 = extract<15:8>(v9717)
  t807 = extract<63:56>(v10895)
  t808 = extract<55:48>(v10895)
  t809 = extract<47:40>(v10895)
  t810 = extract<39:32>(v10895)
  t811 = extract<31:24>(v10895)
  t812 = extract<23:16>(v10895)
  t813 = extract<15:8>(v10895)
  t814 = extract<63:56>(v11480)
  t815 = extract<55:48>(v11480)
  t816 = extract<47:40>(v11480)
  t817 = extract<39:32>(v11480)
  t818 = extract<31:24>(v11480)
  t819 = extract<23:16>(v11480)
  t820 = extract<15:8>(v11480)
  t821 = (v11696 - v11703)
  t822 = ((v11711 == 1) ? 0x1 : 0x0)
  t823 = extract<63:56>(v11761)
  t824 = extract<55:48>(v11761)
  t825 = extract<47:40>(v11761)
  t826 = extract<39:32>(v11761)
  t827 = extract<31:24>(v11761)
  t828 = extract<23:16>(v11761)
  t829 = extract<15:8>(v11761)
  t830 = (v11787 - v11794)
  t831 = extract<31:0>(v11811)
  t832 = extract<31:0>(v11713)
  t833 = (v11905 - v11912)
  t834 = extract<31:0>(v11929)
  t835 = ((v11927 == 1) ? 0x1 : 0x0)
  t836 = extract<63:56>(v11992)
  t837 = extract<55:48>(v11992)
  t838 = extract<47:40>(v11992)
  t839 = extract<39:32>(v11992)
  t840 = extract<31:24>(v11992)
  t841 = extract<23:16>(v11992)
  t842 = extract<15:8>(v11992)
  t843 = (v12379 - v12386)
  t844 = extract<63:56>(v12473)
  t845 = extract<55:48>(v12473)
  t846 = extract<47:40>(v12473)
  t847 = extract<39:32>(v12473)
  t848 = extract<31:24>(v12473)
  t849 = extract<23:16>(v12473)
  t850 = extract<15:8>(v12473)
  t851 = extract<63:56>(v13130)
  t852 = extract<55:48>(v13130)
  t853 = extract<47:40>(v13130)
  t854 = extract<39:32>(v13130)
  t855 = extract<31:24>(v13130)
  t856 = extract<23:16>(v13130)
  t857 = extract<15:8>(v13130)
  t858 = extract<63:56>(v13621)
  t859 = extract<55:48>(v13621)
  t860 = extract<47:40>(v13621)
  t861 = extract<39:32>(v13621)
  t862 = extract<31:24>(v13621)
  t863 = extract<23:16>(v13621)
  t864 = extract<15:8>(v13621)
  t865 = extract<63:56>(v13743)
  t866 = extract<55:48>(v13743)
  t867 = extract<47:40>(v13743)
  t868 = extract<39:32>(v13743)
  t869 = extract<31:24>(v13743)
  t870 = extract<23:16>(v13743)
  t871 = extract<15:8>(v13743)
  t872 = extract<31:0>(v13764)
  t873 = (v13766 & 0x1fffff)
  t874 = extract<31:0>((0x498 + v13764))
  t875 = (v13777 & 0x1fffff)
  t876 = extract<31:0>(v13790)
  t877 = (v13797 & 0x1fffff)
  t878 = (v13780 - v13769)
  t879 = (extract<31:0>(v13790) + zext<?>(v13810))
  t880 = (v13816 & 0x1fffff)
  t881 = extract<31:0>(v13874)
  t882 = (v13881 & 0x1fffff)
  t883 = (v13864 - v13800)
  t884 = (extract<31:0>(v13874) + zext<?>(v13894))
  t885 = (v13900 & 0x1fffff)
  t886 = (v13884 - v13934)
  t887 = ((((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v13944))
  t888 = zext<?>(v13968)
  t889 = extract<63:56>(v14084)
  t890 = extract<55:48>(v14084)
  t891 = extract<47:40>(v14084)
  t892 = extract<39:32>(v14084)
  t893 = extract<31:24>(v14084)
  t894 = extract<23:16>(v14084)
  t895 = extract<15:8>(v14084)
  t896 = extract<31:0>(v14188)
  t897 = (v14198 & 0x1fffff)
  t898 = extract<31:0>(v14245)
  t899 = -(v14224)
  t900 = extract<31:0>(v14313)
  t901 = (v14270 + extract<31:0>(v14296))
  t902 = (v14322 - v14273)
  t903 = (v14333 - extract<31:0>(v14313))
  t904 = extract<63:56>(v14360)
  t905 = extract<55:48>(v14360)
  t906 = extract<47:40>(v14360)
  t907 = extract<39:32>(v14360)
  t908 = extract<31:24>(v14360)
  t909 = extract<23:16>(v14360)
  t910 = extract<15:8>(v14360)
  t911 = (v14322 & 0x1fffff)
  t912 = (v14342 & 0x1fffff)
  t913 = extract<63:56>(v14396)
  t914 = extract<55:48>(v14396)
  t915 = extract<47:40>(v14396)
  t916 = extract<39:32>(v14396)
  t917 = extract<31:24>(v14396)
  t918 = extract<23:16>(v14396)
  t919 = extract<15:8>(v14396)
  t920 = extract<31:0>(v14396)
  t921 = -(v14380)
  t922 = extract<31:0>(v14296)
  t923 = (extract<31:0>(v14245) + extract<31:0>(v14296))
  t924 = (v14489 & 0x1fffff)
  t925 = extract<31:0>(v14512)
  t926 = (v14514 & extract<31:0>(v14296))
  t927 = (v14517 | extract<31:0>(v14463))
  t928 = (v14388 - v14380)
  t929 = (v14273 + v14550)
  t930 = -(v14553)
  t931 = (v14562 & 0x1fffff)
  t932 = extract<31:0>(v14585)
  t933 = (v14598 & v14550)
  t934 = (v14601 | extract<31:0>(v14548))
  t935 = (v14437 + v14525)
  t936 = (v14617 & 0x1fffff)
  t937 = (v14617 - v14440)
  t938 = (v14638 - v14609)
  t939 = (0x1fffff & v14647)
  t940 = extract<31:0>(v14689)
  t941 = -(v14630)
  t942 = (v14525 + extract<31:0>(v14396))
  t943 = (v14769 & 0x1fffff)
  t944 = (v14656 - v14630)
  t945 = extract<63:56>(v14820)
  t946 = extract<55:48>(v14820)
  t947 = extract<47:40>(v14820)
  t948 = extract<39:32>(v14820)
  t949 = extract<31:24>(v14820)
  t950 = extract<23:16>(v14820)
  t951 = extract<15:8>(v14820)
  t952 = extract<63:56>(v14885)
  t953 = extract<55:48>(v14885)
  t954 = extract<47:40>(v14885)
  t955 = extract<39:32>(v14885)
  t956 = extract<31:24>(v14885)
  t957 = extract<23:16>(v14885)
  t958 = extract<15:8>(v14885)
  t959 = extract<63:56>(v14911)
  t960 = extract<55:48>(v14911)
  t961 = extract<47:40>(v14911)
  t962 = extract<39:32>(v14911)
  t963 = extract<31:24>(v14911)
  t964 = extract<23:16>(v14911)
  t965 = extract<15:8>(v14911)
  t966 = extract<63:56>(v14924)
  t967 = extract<55:48>(v14924)
  t968 = extract<47:40>(v14924)
  t969 = extract<39:32>(v14924)
  t970 = extract<31:24>(v14924)
  t971 = extract<23:16>(v14924)
  t972 = extract<15:8>(v14924)
  t973 = (v14609 + v14440)
  t974 = -(v14964)
  t975 = (v14973 & 0x1fffff)
  t976 = (((((v14987 == 1) ? 0x1 : 0x0) & ((((~(v14542) & ~(v14546)) == 1) ? 0x1 : 0x0) | (((v14583 == 1) ? 0x1 : 0x0) & v14319))) | (((~(v14810) & ~(v14814)) == 1) ? 0x1 : 0x0)) ^ (((((v14783 == 1) ? 0x1 : 0x0) & ((((~(v14457) & ~(v14461)) == 1) ? 0x1 : 0x0) | (((v14510 == 1) ? 0x1 : 0x0) & v14486))) | (((~(v14722) & ~(v14726)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v14706) ^ extract<7:0>(v14689))))
  t977 = zext<?>(v15012)
  t978 = extract<63:56>(v15028)
  t979 = extract<55:48>(v15028)
  t980 = extract<47:40>(v15028)
  t981 = extract<39:32>(v15028)
  t982 = extract<31:24>(v15028)
  t983 = extract<23:16>(v15028)
  t984 = extract<15:8>(v15028)
  t985 = extract<63:56>(v15173)
  t986 = extract<55:48>(v15173)
  t987 = extract<47:40>(v15173)
  t988 = extract<39:32>(v15173)
  t989 = extract<31:24>(v15173)
  t990 = extract<23:16>(v15173)
  t991 = extract<15:8>(v15173)
  t992 = extract<31:0>(v15354)
  t993 = extract<63:56>(v15460)
  t994 = extract<55:48>(v15460)
  t995 = extract<47:40>(v15460)
  t996 = extract<39:32>(v15460)
  t997 = extract<31:24>(v15460)
  t998 = extract<23:16>(v15460)
  t999 = extract<15:8>(v15460)
  t1000 = extract<63:56>(v15667)
  t1001 = extract<55:48>(v15667)
  t1002 = extract<47:40>(v15667)
  t1003 = extract<39:32>(v15667)
  t1004 = extract<31:24>(v15667)
  t1005 = extract<23:16>(v15667)
  t1006 = extract<15:8>(v15667)
  t1007 = extract<63:56>(v15704)
  t1008 = extract<55:48>(v15704)
  t1009 = extract<47:40>(v15704)
  t1010 = extract<39:32>(v15704)
  t1011 = extract<31:24>(v15704)
  t1012 = extract<23:16>(v15704)
  t1013 = extract<15:8>(v15704)
  t1014 = extract<63:56>(v15776)
  t1015 = extract<55:48>(v15776)
  t1016 = extract<47:40>(v15776)
  t1017 = extract<39:32>(v15776)
  t1018 = extract<31:24>(v15776)
  t1019 = extract<23:16>(v15776)
  t1020 = extract<15:8>(v15776)
  t1021 = extract<63:56>(v15956)
  t1022 = extract<55:48>(v15956)
  t1023 = extract<47:40>(v15956)
  t1024 = extract<39:32>(v15956)
  t1025 = extract<31:24>(v15956)
  t1026 = extract<23:16>(v15956)
  t1027 = extract<15:8>(v15956)
  t1028 = extract<63:56>(v16036)
  t1029 = extract<55:48>(v16036)
  t1030 = extract<47:40>(v16036)
  t1031 = extract<39:32>(v16036)
  t1032 = extract<31:24>(v16036)
  t1033 = extract<23:16>(v16036)
  t1034 = extract<15:8>(v16036)
  t1035 = extract<63:56>(v16089)
  t1036 = extract<55:48>(v16089)
  t1037 = extract<47:40>(v16089)
  t1038 = extract<39:32>(v16089)
  t1039 = extract<31:24>(v16089)
  t1040 = extract<23:16>(v16089)
  t1041 = extract<15:8>(v16089)
  t1042 = extract<63:56>(v16256)
  t1043 = extract<55:48>(v16256)
  t1044 = extract<47:40>(v16256)
  t1045 = extract<39:32>(v16256)
  t1046 = extract<31:24>(v16256)
  t1047 = extract<23:16>(v16256)
  t1048 = extract<15:8>(v16256)
  t1049 = extract<63:56>(v16264)
  t1050 = extract<55:48>(v16264)
  t1051 = extract<47:40>(v16264)
  t1052 = extract<39:32>(v16264)
  t1053 = extract<31:24>(v16264)
  t1054 = extract<23:16>(v16264)
  t1055 = extract<15:8>(v16264)
  t1056 = extract<63:56>(v16296)
  t1057 = extract<55:48>(v16296)
  t1058 = extract<47:40>(v16296)
  t1059 = extract<39:32>(v16296)
  t1060 = extract<31:24>(v16296)
  t1061 = extract<23:16>(v16296)
  t1062 = extract<15:8>(v16296)
  t1063 = extract<63:56>(v16294)
  t1064 = extract<55:48>(v16294)
  t1065 = extract<47:40>(v16294)
  t1066 = extract<39:32>(v16294)
  t1067 = extract<31:24>(v16294)
  t1068 = extract<23:16>(v16294)
  t1069 = extract<15:8>(v16294)
  t1070 = extract<7:0>(v16442)
  t1071 = (0x2 * extract<7:0>(v16442))
  t1072 = (0x3 * extract<7:0>(v16442))
  t1073 = (0x4 * extract<7:0>(v16442))
  t1074 = (0x5 * extract<7:0>(v16442))
  t1075 = (0x6 * extract<7:0>(v16442))
  t1076 = (0x7 * extract<7:0>(v16442))
  t1077 = (0x8 * extract<7:0>(v16442))
  t1078 = (0x9 * extract<7:0>(v16442))
  t1079 = (0xa * extract<7:0>(v16442))
  t1080 = (0xb * extract<7:0>(v16442))
  t1081 = (0xc * extract<7:0>(v16442))
  t1082 = (0xd * extract<7:0>(v16442))
  t1083 = (0xe * extract<7:0>(v16442))
  t1084 = (0xf * extract<7:0>(v16442))
  t1085 = (0x10 * extract<7:0>(v16442))
  t1086 = (0x11 * extract<7:0>(v16442))
  t1087 = (0x12 * extract<7:0>(v16442))
  t1088 = (0x13 * extract<7:0>(v16442))
  t1089 = (0x14 * extract<7:0>(v16442))
  t1090 = (0x15 * extract<7:0>(v16442))
  t1091 = (0x16 * extract<7:0>(v16442))
  t1092 = (0x17 * extract<7:0>(v16442))
  t1093 = (0x18 * extract<7:0>(v16442))
  t1094 = (0x19 * extract<7:0>(v16442))
  t1095 = (0x1a * extract<7:0>(v16442))
  t1096 = (0x1b * extract<7:0>(v16442))
  t1097 = (0x1c * extract<7:0>(v16442))
  t1098 = (0x1d * extract<7:0>(v16442))
  t1099 = (0x1e * extract<7:0>(v16442))
  t1100 = (0x1f * extract<7:0>(v16442))
  t1101 = (0x20 * extract<7:0>(v16442))
  t1102 = (0x21 * extract<7:0>(v16442))
  t1103 = (0x22 * extract<7:0>(v16442))
  t1104 = (0x23 * extract<7:0>(v16442))
  t1105 = (0x24 * extract<7:0>(v16442))
  t1106 = (0x25 * extract<7:0>(v16442))
  t1107 = (0x26 * extract<7:0>(v16442))
  t1108 = (0x27 * extract<7:0>(v16442))
  t1109 = (0x28 * extract<7:0>(v16442))
  t1110 = (0x29 * extract<7:0>(v16442))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b53871: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cf4ca5: mov rbp, rsp
    rbp = v2783;

    // 0x140cf4caf: mov r13, r12
    r13 = v2673;

    // 0x140cf4cb2: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140cf4cba: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x140cf4cd4: mov r15, rdx
    r15 = v2828;

    // 0x140cf4cf0: mov rsi, rdx
    rsi = v2860;

    // 0x140cf4d01: mov rcx, r8
    rcx = v2807;

    // 0x140cf4d04: and rcx, rbx
    rcx = t1;

    // 0x140cf4d07: lea r9, [r8 + 0xe8]
    r9 = t2;

    // 0x140cf4d0e: and r9, rbx
    r9 = t3;

    // 0x140cf4d11: mov rdi, r8
    rdi = v2807;

    // 0x140cf4d14: shr rdi, 0x23
    rdi = t4;

    // 0x140cf4d1b: mov eax, edi
    rax = t5;

    // 0x140cf4d1d: adc eax, 0
    rax = t6;

    // 0x140cf4d20: shl rax, 0x23
    rax = t7;

    // 0x140cf4d28: sub r9, rdx
    r9 = t8;

    // 0x140cf4d2b: add r9, rax
    r9 = t9;

    // 0x140cf4d2e: imul r9, rsi
    r9 = v2941;

    // 0x140cf4d57: mov r14, r10
    r14 = v2982;

    // 0x140cf4d67: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x140cf4d7c: sub r11, r9
    r11 = t10;

    // 0x140cf4d89: add r10, r11
    r10 = t11;

    // 0x140cf4d90: mov rax, r14
    rax = v2984;

    // 0x140cf4d97: add r10, r9
    r10 = v2949;

    // 0x140cf4db2: lea r9, [r10 + rbp]
    r9 = t12;

    // 0x140cf4db6: add r9, -0x80
    r9 = t13;

    // 0x140cf4dba: neg r10
    r10 = t14;

    // 0x140cf4dc8: mov r11, qword ptr [r13]
    r11 = v2710;

    // 0x140cf4dd3: mov r11, qword ptr [r13 + 8]
    r11 = v2048;

    // 0x140cf4df4: mov r11, qword ptr [r13 + 0x30]
    r11 = v2050;

    // 0x140cf4e07: mov r11, qword ptr [r13 + 0x50]
    r11 = v2054;

    // 0x140cf4e12: mov r11, qword ptr [r13 + 0xc0]
    r11 = v2390;

    // 0x140cf4e20: mov r11, qword ptr [r13 + 0xe8]
    r11 = v2051;

    // 0x140cf4e2e: mov r11, qword ptr [r13 + 0xf0]
    r11 = v2406;

    // 0x140cf4e39: mov r11, qword ptr [r13 + 0xf8]
    r11 = v2053;

    // 0x140cf4e44: mov r11, qword ptr [r13 + 0x100]
    r11 = v2055;

    // 0x140cf4e52: mov r11, qword ptr [r13 + 0x120]
    r11 = v2057;

    // 0x140cf4e60: mov r11, qword ptr [r13 + 0x150]
    r11 = v2403;

    // 0x140cf4e6e: mov r11, qword ptr [r13 + 0x170]
    r11 = v2049;

    // 0x140cf4e7c: mov r11, qword ptr [r13 + 0x198]
    r11 = v2729;

    // 0x140cf4e94: lea r10, [r8 + r9]
    r10 = t15;

    // 0x140cf4e98: and r10, rbx
    r10 = t16;

    // 0x140cf4e9e: mov r11d, edi
    r11 = t17;

    // 0x140cf4ea1: adc r11d, 0
    r11 = t18;

    // 0x140cf4ea5: shl r11, 0x23
    r11 = t19;

    // 0x140cf4ea9: or r11, r10
    r11 = t20;

    // 0x140cf4eac: mov r9, r15
    r9 = v2830;

    // 0x140cf4eaf: or r9, rax
    r9 = v3057;

    // 0x140cf4eb2: mov r10, rdx
    r10 = v2931;

    // 0x140cf4eb5: sub r10, r11
    r10 = t21;

    // 0x140cf4ec0: add r8, 0x418
    r8 = t22;

    // 0x140cf4ec7: and r8, rbx
    r8 = t23;

    // 0x140cf4ecd: adc edi, 0
    rdi = t24;

    // 0x140cf4eda: mov r11, r14
    r11 = v3428;

    // 0x140cf4edd: xor r11, r10
    r11 = v3462;

    // 0x140cf4ee4: mov rcx, r11
    rcx = v3473;

    // 0x140cf4eeb: mov rbx, r11
    rbx = v3473;

    // 0x140cf4ef5: shl rdi, 0x23
    rdi = t25;

    // 0x140cf4ef9: or rdi, r8
    rdi = t26;

    // 0x140cf4f0d: mov r11, r14
    r11 = v3428;

    // 0x140cf4f10: xor r11, r10
    r11 = v3527;

    // 0x140cf4f17: mov rcx, r11
    rcx = v3538;

    // 0x140cf4f1e: mov r8, r11
    r8 = v3538;

    // 0x140cf4f3c: mov r11, r14
    r11 = v3428;

    // 0x140cf4f3f: mov r15, r14
    r15 = v3428;

    // 0x140cf4f49: xor r11, r10
    r11 = v3585;

    // 0x140cf4f50: mov rcx, r11
    rcx = v3609;

    // 0x140cf4f57: mov r14, r11
    r14 = v3609;

    // 0x140cf4f90: mov r8, r10
    r8 = v3685;

    // 0x140cf4f93: sub r8, rdi
    r8 = t27;

    // 0x140cf4f99: or r11, rcx
    r11 = v3640;

    // 0x140cf4fb1: xor r15, r11
    r15 = v3724;

    // 0x140cf4fb8: mov rcx, r15
    rcx = v3733;

    // 0x140cf4fbf: mov r13, r15
    r13 = v3733;

    // 0x140cf4ff2: imul r8, rcx
    r8 = v3689;

    // 0x140cf4ff6: mov r11, rcx
    r11 = v3804;

    // 0x140cf4ff9: mov rcx, rdx
    rcx = v2931;

    // 0x140cf4ffc: sub rcx, rdi
    rcx = t28;

    // 0x140cf4fff: add rdi, r8
    rdi = t29;

    // 0x140cf5002: sub rcx, r8
    rcx = t30;

    // 0x140cf5021: mov r15, qword ptr [rbp - 0x20]
    r15 = v2995;

    // 0x140cf5028: mov rdi, r10
    rdi = v3871;

    // 0x140cf503b: mov rax, qword ptr [rbp - 0x58]
    rax = v3008;

    // 0x140cf504f: imul r8, r11
    r8 = v3891;

    // 0x140cf5053: mov r9, r11
    r9 = v3815;

    // 0x140cf505d: mov r13, qword ptr [rbp - 0x18]
    r13 = v2860;

    // 0x140cf5061: imul rdi, r13
    rdi = v3936;

    // 0x140cf5085: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2984;

    // 0x140cf508d: add r11, rdi
    r11 = v3946;

    // 0x140cf509d: mov r8, r15
    r8 = v3869;

    // 0x140cf50a3: mov rcx, rdx
    rcx = v4010;

    // 0x140cf50b6: mov r15, qword ptr [rbp - 0x78]
    r15 = v3095;

    // 0x140cf50c1: imul rdi, rcx
    rdi = v4030;

    // 0x140cf50ec: imul rsi, rcx
    rsi = v4099;

    // 0x140cf512a: imul rdx, r9
    rdx = v4157;

    // 0x140cf5141: imul rdi, r13
    rdi = v4187;

    // 0x140cf5159: mov r8, qword ptr [rbp - 0x70]
    r8 = v3258;

    // 0x140cf515d: mov rsi, r8
    rsi = v4238;

    // 0x140cf516e: mov rax, rsi
    rax = v4242;

    // 0x140cf5174: mov rcx, rax
    rcx = v4253;

    // 0x140cf5177: add r9, rdi
    r9 = v4212;

    // 0x140cf5181: add rdi, rdx
    rdi = v4254;

    // 0x140cf5191: mov rsi, rax
    rsi = v4282;

    // 0x140cf5198: sub rsi, rax
    rsi = v4291;

    // 0x140cf51a8: add rdx, rsi
    rdx = v4298;

    // 0x140cf51c2: mov r13, qword ptr [rbp - 0x88]
    r13 = v3847;

    // 0x140cf51c9: mov r8, qword ptr [rbp - 0x10]
    r8 = v3271;

    // 0x140cf51cd: sub r8, r13
    r8 = v4367;

    // 0x140cf51d4: add r8, r13
    r8 = v4365;

    // 0x140cf5205: add rax, rcx
    rax = v4258;

    // 0x140cf521a: mov r8, rax
    r8 = v4453;

    // 0x140cf5231: lea rcx, [rax + rdi]
    rcx = v4473;

    // 0x140cf5235: mov r8, rcx
    r8 = v4506;

    // 0x140cf5238: sub rcx, r10
    rcx = v4506;

    // 0x140cf523e: mov r10, rax
    r10 = v4453;

    // 0x140cf5283: mov rax, r10
    rax = v4634;

    // 0x140cf52b2: add rax, rcx
    rax = v4682;

    // 0x140cf52c6: mov r10, qword ptr [rbp - 0x90]
    r10 = v3323;

    // 0x140cf52cd: mov rsi, r10
    rsi = v4715;

    // 0x140cf52d0: xor rsi, rdx
    rsi = t31;

    // 0x140cf52d3: imul rsi, rdx
    rsi = t32;

    // 0x140cf52d7: mov rcx, rsi
    rcx = v4726;

    // 0x140cf52da: shr rcx, 0x3c
    rcx = t33;

    // 0x140cf52de: mov rax, rsi
    rax = v4726;

    // 0x140cf52e1: shr rax, 0x20
    rax = t34;

    // 0x140cf52e5: shr rax, cl
    rax = t35;

    // 0x140cf52f2: mov r8, r10
    r8 = v4715;

    // 0x140cf52f5: mov r15, r10
    r15 = v4715;

    // 0x140cf52f8: xor r8, rdi
    r8 = t36;

    // 0x140cf52fb: imul r8, rdi
    r8 = t37;

    // 0x140cf52ff: mov rcx, r8
    rcx = v4768;

    // 0x140cf5302: shr rcx, 0x3c
    rcx = t38;

    // 0x140cf5306: mov r10, r8
    r10 = v4768;

    // 0x140cf5309: shr r10, 0x20
    r10 = t39;

    // 0x140cf530d: shr r10, cl
    r10 = t40;

    // 0x140cf5310: xor rax, rsi
    rax = t41;

    // 0x140cf5313: imul rax, rdx
    rax = t42;

    // 0x140cf5317: xor r10, r8
    r10 = t43;

    // 0x140cf531a: imul r10, rdi
    r10 = t44;

    // 0x140cf531e: xor r10, rax
    r10 = t45;

    // 0x140cf532b: add rdx, r10
    rdx = t46;

    // 0x140cf5338: mov rdi, r15
    rdi = v4759;

    // 0x140cf533b: xor rdi, rsi
    rdi = t47;

    // 0x140cf533e: imul rdi, rsi
    rdi = t48;

    // 0x140cf5342: mov rcx, rdi
    rcx = v4847;

    // 0x140cf5345: shr rcx, 0x3c
    rcx = t49;

    // 0x140cf5349: mov r8, rdi
    r8 = v4847;

    // 0x140cf534c: shr r8, 0x20
    r8 = t50;

    // 0x140cf5350: shr r8, cl
    r8 = t51;

    // 0x140cf5353: xor r8, rdi
    r8 = t52;

    // 0x140cf5356: imul r8, rsi
    r8 = t53;

    // 0x140cf535a: xor r8, rax
    r8 = t54;

    // 0x140cf5367: xor rdi, r8
    rdi = t55;

    // 0x140cf5374: mov r8, r15
    r8 = v4759;

    // 0x140cf5377: xor r8, rsi
    r8 = t56;

    // 0x140cf537a: imul r8, rsi
    r8 = t57;

    // 0x140cf537e: mov rcx, r8
    rcx = v4914;

    // 0x140cf5381: shr rcx, 0x3c
    rcx = t58;

    // 0x140cf5385: mov r10, r8
    r10 = v4914;

    // 0x140cf5388: shr r10, 0x20
    r10 = t59;

    // 0x140cf538c: shr r10, cl
    r10 = t60;

    // 0x140cf538f: xor r10, r8
    r10 = t61;

    // 0x140cf5392: imul r10, rsi
    r10 = t62;

    // 0x140cf5396: xor r10, rax
    r10 = t63;

    // 0x140cf53a3: xor rcx, r10
    rcx = t64;

    // 0x140cf53a8: or rcx, rdi
    rcx = t65;

    // 0x140cf53ab: sete sil
    rsi = t66;

    // 0x140cf53b9: mov r8, r15
    r8 = v4759;

    // 0x140cf53bc: xor r8, rdi
    r8 = t67;

    // 0x140cf53bf: imul r8, rdi
    r8 = t68;

    // 0x140cf53c3: mov rcx, r8
    rcx = v4997;

    // 0x140cf53c6: shr rcx, 0x3c
    rcx = t69;

    // 0x140cf53ca: mov r10, r8
    r10 = v4997;

    // 0x140cf53cd: shr r10, 0x20
    r10 = t70;

    // 0x140cf53d1: shr r10, cl
    r10 = t71;

    // 0x140cf53d4: xor r10, r8
    r10 = t72;

    // 0x140cf53d7: imul r10, rdi
    r10 = t73;

    // 0x140cf53db: xor r10, rax
    r10 = t74;

    // 0x140cf53ee: sete r14b
    r14 = t75;

    // 0x140cf53f2: and r14d, esi
    r14 = t76;

    // 0x140cf53f5: imul r14, rdx
    r14 = t77;

    // 0x140cf5403: mov rax, r13
    rax = v4365;

    // 0x140cf5406: xor rax, rsi
    rax = v5075;

    // 0x140cf540d: mov rcx, rax
    rcx = v5086;

    // 0x140cf5414: mov rdx, rax
    rdx = v5086;

    // 0x140cf542b: mov r10, r13
    r10 = v4365;

    // 0x140cf542e: xor r10, rdi
    r10 = v5122;

    // 0x140cf5435: mov rcx, r10
    rcx = v5133;

    // 0x140cf543c: mov rax, r10
    rax = v5133;

    // 0x140cf545e: mov rdi, r13
    rdi = v4365;

    // 0x140cf5461: xor rdi, rsi
    rdi = v5184;

    // 0x140cf5468: mov rcx, rdi
    rcx = v5195;

    // 0x140cf546f: mov r10, rdi
    r10 = v5195;

    // 0x140cf5486: mov r9, rcx
    r9 = v5226;

    // 0x140cf54a7: mov r10, rcx
    r10 = v5266;

    // 0x140cf54bb: xor r13, rdx
    r13 = v5286;

    // 0x140cf54c2: mov rcx, r13
    rcx = v5295;

    // 0x140cf54c9: mov rdi, r13
    rdi = v5295;

    // 0x140cf54ea: mov rdx, rax
    rdx = v5344;

    // 0x140cf54f4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2860;

    // 0x140cf550b: sub r15, r14
    r15 = t78;

    // 0x140cf550e: add r15, 0xe59f2
    r15 = t79;

    // 0x140cf551f: imul r15, rax
    r15 = v5396;

    // 0x140cf5523: mov rax, r10
    rax = v5273;

    // 0x140cf5539: mov r8, rax
    r8 = v5448;

    // 0x140cf554a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3428;

    // 0x140cf5551: xor rdx, rax
    rdx = v5468;

    // 0x140cf5558: mov rcx, rdx
    rcx = v5479;

    // 0x140cf555f: mov rsi, rdx
    rsi = v5479;

    // 0x140cf557b: mov rax, qword ptr [rbp - 0xa8]
    rax = v3141;

    // 0x140cf5582: add rax, r14
    rax = t80;

    // 0x140cf5589: add r14, r15
    r14 = t81;

    // 0x140cf558c: mov rax, rsi
    rax = v5519;

    // 0x140cf558f: sub rax, r14
    rax = t82;

    // 0x140cf559c: add rsi, rax
    rsi = t83;

    // 0x140cf55a9: mov r13, qword ptr [rbp - 0x70]
    r13 = v3258;

    // 0x140cf55ad: mov rdi, r13
    rdi = v5588;

    // 0x140cf55b0: xor rdi, rdx
    rdi = v5586;

    // 0x140cf55b7: mov rcx, rdi
    rcx = v5599;

    // 0x140cf55be: mov rax, rdi
    rax = v5599;

    // 0x140cf55d2: mov r11, r13
    r11 = v5588;

    // 0x140cf55d5: mov r9, r13
    r9 = v5588;

    // 0x140cf55d8: xor r11, r10
    r11 = v5628;

    // 0x140cf55df: mov rcx, r11
    rcx = v5641;

    // 0x140cf55e6: mov rbx, r11
    rbx = v5641;

    // 0x140cf55fe: mov rdx, rsi
    rdx = v5578;

    // 0x140cf5601: imul rdx, r8
    rdx = v5692;

    // 0x140cf560c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2984;

    // 0x140cf5615: add r14, rdx
    r14 = t84;

    // 0x140cf5622: sub rdx, r14
    rdx = t85;

    // 0x140cf5630: mov r13, rdx
    r13 = v5751;

    // 0x140cf5653: mov rdi, r9
    rdi = v5632;

    // 0x140cf5656: xor rdi, rdx
    rdi = v5780;

    // 0x140cf565d: mov rcx, rdi
    rcx = v5791;

    // 0x140cf5664: mov r10, rdi
    r10 = v5791;

    // 0x140cf568a: mov r12, rdx
    r12 = v5855;

    // 0x140cf569e: mov rdi, r9
    rdi = v5632;

    // 0x140cf56a1: xor rdi, rdx
    rdi = v5870;

    // 0x140cf56a8: mov rcx, rdi
    rcx = v5881;

    // 0x140cf56af: mov r10, rdi
    r10 = v5881;

    // 0x140cf56b9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4323;

    // 0x140cf56bd: mov r8, qword ptr [rbp - 0x40]
    r8 = v4350;

    // 0x140cf56c1: mov r11, qword ptr [rbp - 0x10]
    r11 = v4381;

    // 0x140cf56fa: xor r9, rdi
    r9 = v5987;

    // 0x140cf5701: mov rcx, r9
    rcx = v5996;

    // 0x140cf5708: mov r10, r9
    r10 = v5996;

    // 0x140cf5723: sub r10, r14
    r10 = t86;

    // 0x140cf5726: mov rdi, r13
    rdi = v5755;

    // 0x140cf5730: sub r10, r13
    r10 = v6054;

    // 0x140cf573d: add r13, r10
    r13 = t87;

    // 0x140cf574a: mov r12, qword ptr [rbp - 0x138]
    r12 = v3310;

    // 0x140cf5751: mov rax, r12
    rax = v6095;

    // 0x140cf5754: xor rax, r10
    rax = t88;

    // 0x140cf5757: imul rax, r10
    rax = t89;

    // 0x140cf575b: mov rcx, rax
    rcx = v6106;

    // 0x140cf575e: shr rcx, 0x3c
    rcx = t90;

    // 0x140cf5762: mov rdx, rax
    rdx = v6106;

    // 0x140cf5765: shr rdx, 0x20
    rdx = t91;

    // 0x140cf5769: shr rdx, cl
    rdx = t92;

    // 0x140cf5784: add rcx, r14
    rcx = v5720;

    // 0x140cf5791: sub r11, rcx
    r11 = t93;

    // 0x140cf5794: xor rdx, rax
    rdx = t94;

    // 0x140cf5797: imul rdx, r10
    rdx = t95;

    // 0x140cf57a5: mov r10, r12
    r10 = v6095;

    // 0x140cf57a8: xor r10, rax
    r10 = t96;

    // 0x140cf57ab: imul r10, rax
    r10 = t97;

    // 0x140cf57af: mov rcx, r10
    rcx = v6212;

    // 0x140cf57b2: shr rcx, 0x3c
    rcx = t98;

    // 0x140cf57b6: mov rbx, r10
    rbx = v6212;

    // 0x140cf57b9: shr rbx, 0x20
    rbx = t99;

    // 0x140cf57bd: shr rbx, cl
    rbx = t100;

    // 0x140cf57c0: xor rbx, r10
    rbx = t101;

    // 0x140cf57c3: imul rbx, rax
    rbx = t102;

    // 0x140cf57c7: mov r8, qword ptr [rbp - 0x78]
    r8 = v3095;

    // 0x140cf57dc: xor rbx, rdx
    rbx = t103;

    // 0x140cf57ef: sete r10b
    r10 = t104;

    // 0x140cf57fd: mov rax, r12
    rax = v6095;

    // 0x140cf5800: xor rax, rsi
    rax = t105;

    // 0x140cf5803: imul rax, rsi
    rax = t106;

    // 0x140cf5807: mov rcx, rax
    rcx = v6317;

    // 0x140cf580a: shr rcx, 0x3c
    rcx = t107;

    // 0x140cf580e: mov rbx, rax
    rbx = v6317;

    // 0x140cf5811: shr rbx, 0x20
    rbx = t108;

    // 0x140cf5815: shr rbx, cl
    rbx = t109;

    // 0x140cf5822: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3206;

    // 0x140cf5826: mov r14, qword ptr [rbp - 0x50]
    r14 = v4061;

    // 0x140cf582e: xor rbx, rax
    rbx = t110;

    // 0x140cf5831: imul rbx, rsi
    rbx = t111;

    // 0x140cf5835: xor rbx, rdx
    rbx = t112;

    // 0x140cf5845: sete al
    rax = t113;

    // 0x140cf5855: mov rsi, r12
    rsi = v6095;

    // 0x140cf5858: xor rsi, r9
    rsi = t114;

    // 0x140cf585b: imul rsi, r9
    rsi = t115;

    // 0x140cf585f: mov rcx, rsi
    rcx = v6401;

    // 0x140cf5862: shr rcx, 0x3c
    rcx = t116;

    // 0x140cf5866: mov rbx, rsi
    rbx = v6401;

    // 0x140cf5869: shr rbx, 0x20
    rbx = t117;

    // 0x140cf586d: shr rbx, cl
    rbx = t118;

    // 0x140cf587a: mov r14, qword ptr [rbp - 0x120]
    r14 = v4119;

    // 0x140cf5885: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4402;

    // 0x140cf588c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4429;

    // 0x140cf5893: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4694;

    // 0x140cf589e: xor rbx, rsi
    rbx = t119;

    // 0x140cf58a1: imul rbx, r9
    rbx = t120;

    // 0x140cf58a5: mov esi, r10d
    rsi = t121;

    // 0x140cf58a8: and sil, al
    rsi = t122;

    // 0x140cf58ab: and sil, r8b
    rsi = t123;

    // 0x140cf58ae: xor rbx, rdx
    rbx = t124;

    // 0x140cf58c1: sete r14b
    r14 = t125;

    // 0x140cf58cf: xor r12, rdi
    r12 = t126;

    // 0x140cf58d2: imul r12, rdi
    r12 = t127;

    // 0x140cf58d6: mov rcx, r12
    rcx = v6518;

    // 0x140cf58d9: shr rcx, 0x3c
    rcx = t128;

    // 0x140cf58dd: mov rbx, r12
    rbx = v6518;

    // 0x140cf58e0: shr rbx, 0x20
    rbx = t129;

    // 0x140cf58e4: shr rbx, cl
    rbx = t130;

    // 0x140cf58e7: xor rbx, r12
    rbx = t131;

    // 0x140cf58ea: imul rbx, rdi
    rbx = t132;

    // 0x140cf58ee: xor rbx, rdx
    rbx = t133;

    // 0x140cf58f1: sub rbx, qword ptr [rbp - 0xb8]
    rbx = t134;

    // 0x140cf58f8: sub rbx, qword ptr [rbp - 0xc0]
    rbx = v6565;

    // 0x140cf58ff: sub rbx, r13
    rbx = v6573;

    // 0x140cf5902: sub rbx, r11
    rbx = v6581;

    // 0x140cf590f: add rcx, rbx
    rcx = t135;

    // 0x140cf5912: add r15, qword ptr [rbp - 0x38]
    r15 = t136;

    // 0x140cf5916: add r15, qword ptr [rbp - 0xd0]
    r15 = t137;

    // 0x140cf591d: add r15, qword ptr [rbp - 0xc8]
    r15 = v6615;

    // 0x140cf5924: add r15, r11
    r15 = v6623;

    // 0x140cf5931: add rax, r15
    rax = t138;

    // 0x140cf593f: mov rdi, rdx
    rdi = v6651;

    // 0x140cf5942: add rax, rcx
    rax = v6641;

    // 0x140cf5953: mov r12, qword ptr [rbp - 0x60]
    r12 = v2809;

    // 0x140cf595e: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3154;

    // 0x140cf5965: sub rcx, rdx
    rcx = t139;

    // 0x140cf5972: add rax, rcx
    rax = t140;

    // 0x140cf5975: mov r15, qword ptr [rbp - 0x118]
    r15 = v4486;

    // 0x140cf597c: mov rcx, r15
    rcx = v6722;

    // 0x140cf597f: mov rbx, qword ptr [rbp - 0x150]
    rbx = v2828;

    // 0x140cf5986: or rcx, rbx
    rcx = v6726;

    // 0x140cf5989: mov rsi, rcx
    rsi = v6728;

    // 0x140cf598c: or rsi, qword ptr [rbp - 0x18]
    rsi = v5448;

    // 0x140cf5990: mov r8, rsi
    r8 = v6737;

    // 0x140cf5993: imul r8, rax
    r8 = v6714;

    // 0x140cf59a7: sub r9, r8
    r9 = t141;

    // 0x140cf59b4: add r11, r9
    r11 = t142;

    // 0x140cf59b7: mov r9, rdi
    r9 = v6662;

    // 0x140cf59ba: or r9, qword ptr [rbp - 0x40]
    r9 = v6263;

    // 0x140cf59c2: sub rax, r8
    rax = t143;

    // 0x140cf59c5: add r8, rdx
    r8 = t144;

    // 0x140cf59cd: sub rax, r11
    rax = v6805;

    // 0x140cf59d0: add r8, r11
    r8 = v6813;

    // 0x140cf59dd: add r11, r8
    r11 = t145;

    // 0x140cf59e0: or r9, qword ptr [rbp - 0x10]
    r9 = v6137;

    // 0x140cf59e8: add r11, rax
    r11 = v6843;

    // 0x140cf59f1: mov rax, qword ptr [rbp - 0x68]
    rax = v2984;

    // 0x140cf59fc: or rax, rbx
    rax = v6726;

    // 0x140cf59ff: and r14b, byte ptr [rbp - 0x50]
    r14 = t146;

    // 0x140cf5a03: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3095;

    // 0x140cf5a0d: or rdx, rax
    rdx = v6897;

    // 0x140cf5a14: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5855;

    // 0x140cf5a1d: or rdi, rdx
    rdi = v6927;

    // 0x140cf5a27: or r10, rdi
    r10 = v6945;

    // 0x140cf5a2c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3782;

    // 0x140cf5a33: or rdx, qword ptr [rbp - 0x148]
    rdx = v3704;

    // 0x140cf5a3d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5344;

    // 0x140cf5a59: or rax, r10
    rax = v6961;

    // 0x140cf5a77: add rdx, r8
    rdx = v7027;

    // 0x140cf5a84: add rax, r8
    rax = v7046;

    // 0x140cf5a91: adc r8, rdx
    r8 = v7056;

    // 0x140cf5a94: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3180;

    // 0x140cf5a9f: mov r10, qword ptr [rbp - 0x168]
    r10 = v3167;

    // 0x140cf5aad: add rdx, r10
    rdx = v7074;

    // 0x140cf5ab0: add rdx, r8
    rdx = v7068;

    // 0x140cf5abd: mov r12, qword ptr [rbp - 0x170]
    r12 = v3219;

    // 0x140cf5ac4: mov r8, r12
    r8 = v7101;

    // 0x140cf5ac7: and r8, r10
    r8 = t147;

    // 0x140cf5aca: lea r8, [r15 + r8*2]
    r8 = t148;

    // 0x140cf5ace: add r10, r12
    r10 = t149;

    // 0x140cf5ad1: mov rbx, r10
    rbx = v7114;

    // 0x140cf5ad4: sub r10, r8
    r10 = t150;

    // 0x140cf5ad7: mov r14, r12
    r14 = v7101;

    // 0x140cf5ae4: and r14, r8
    r14 = t151;

    // 0x140cf5ae7: and rbx, r8
    rbx = t152;

    // 0x140cf5aea: and r10, r8
    r10 = t153;

    // 0x140cf5aed: mov r8, r12
    r8 = v7101;

    // 0x140cf5af0: shr r8, 0x23
    r8 = t154;

    // 0x140cf5af4: mov r15, r12
    r15 = v7101;

    // 0x140cf5af7: mov r13, r12
    r13 = v7101;

    // 0x140cf5afa: shr r15, 0x22
    r15 = t155;

    // 0x140cf5afe: and r15d, 0x1a80e726
    r15 = t156;

    // 0x140cf5b0b: seta r12b
    r12 = t157;

    // 0x140cf5b0f: or r12d, r15d
    r12 = t158;

    // 0x140cf5b15: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2805;

    // 0x140cf5b1c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6664;

    // 0x140cf5b2f: adc r8d, 0
    r8 = t159;

    // 0x140cf5b33: sub r8d, r12d
    r8 = t160;

    // 0x140cf5b36: add r8d, 0x1d407393
    r8 = t161;

    // 0x140cf5b3d: shl r8, 0x23
    r8 = t162;

    // 0x140cf5b41: or r8, r10
    r8 = t163;

    // 0x140cf5b44: mov r11, qword ptr [rbp - 0x178]
    r11 = v3193;

    // 0x140cf5b4b: sub r11, r8
    r11 = t164;

    // 0x140cf5b4e: mov rax, rsi
    rax = v6737;

    // 0x140cf5b51: imul rax, r11
    rax = v7309;

    // 0x140cf5b5f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2809;

    // 0x140cf5b66: sub rdx, r8
    rdx = t165;

    // 0x140cf5b69: sub rdx, rax
    rdx = t166;

    // 0x140cf5b76: add r10, rdx
    r10 = t167;

    // 0x140cf5b79: mov rdx, r11
    rdx = v7309;

    // 0x140cf5b7f: add rax, r8
    rax = t168;

    // 0x140cf5b82: mov r14, qword ptr [rbp - 0x28]
    r14 = v5738;

    // 0x140cf5b8a: add rax, r10
    rax = v7370;

    // 0x140cf5b8d: sub rdx, r10
    rdx = v7362;

    // 0x140cf5b94: add rdx, rax
    rdx = v7384;

    // 0x140cf5b9b: sub r13, r8
    r13 = t169;

    // 0x140cf5b9e: or rcx, r14
    rcx = v7378;

    // 0x140cf5ba1: or rcx, qword ptr [rbp - 0x10]
    rcx = v6137;

    // 0x140cf5ba5: mov r11, qword ptr [rbp - 0x20]
    r11 = v6787;

    // 0x140cf5ba9: or rcx, r11
    rcx = v7445;

    // 0x140cf5bac: mov r10, qword ptr [rbp - 0x18]
    r10 = v5448;

    // 0x140cf5bb0: or rcx, r10
    rcx = v7454;

    // 0x140cf5bb3: imul rcx, r13
    rcx = v7423;

    // 0x140cf5bb7: add rcx, r8
    rcx = t170;

    // 0x140cf5bbe: mov r12, qword ptr [rbp - 0x98]
    r12 = v3428;

    // 0x140cf5bc5: mov r8, qword ptr [rbp - 0x180]
    r8 = v3245;

    // 0x140cf5bcc: sub r8, r12
    r8 = v7488;

    // 0x140cf5bcf: mov rax, rsi
    rax = v6737;

    // 0x140cf5bd2: imul rax, r8
    rax = v7490;

    // 0x140cf5be3: sub rcx, r12
    rcx = v7506;

    // 0x140cf5be6: sub rcx, rax
    rcx = t171;

    // 0x140cf5bf3: add rdx, rcx
    rdx = t172;

    // 0x140cf5bf6: mov rcx, r8
    rcx = v7490;

    // 0x140cf5bfc: add rax, r12
    rax = v7500;

    // 0x140cf5c03: add rax, rdx
    rax = v7549;

    // 0x140cf5c06: sub rcx, rdx
    rcx = v7541;

    // 0x140cf5c0d: add rcx, rax
    rcx = v7561;

    // 0x140cf5c17: mov r8, qword ptr [rbp - 0x70]
    r8 = v3258;

    // 0x140cf5c1b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3847;

    // 0x140cf5c22: sub rcx, r8
    rcx = v7602;

    // 0x140cf5c25: mov r13, qword ptr [rbp - 0x110]
    r13 = v5404;

    // 0x140cf5c3e: sub rax, rcx
    rax = v7620;

    // 0x140cf5c45: add rax, rcx
    rax = v7614;

    // 0x140cf5c4f: mov rdx, rax
    rdx = v7646;

    // 0x140cf5c52: sub rdx, r8
    rdx = v7654;

    // 0x140cf5c55: add rdx, qword ptr [rbp - 0x58]
    rdx = v4634;

    // 0x140cf5c5d: add rcx, rdx
    rcx = v7672;

    // 0x140cf5c60: sub rax, rdx
    rax = v7646;

    // 0x140cf5c67: add rax, rcx
    rax = v7676;

    // 0x140cf5c71: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3284;

    // 0x140cf5c78: mov rax, qword ptr [rbp - 0x188]
    rax = v3336;

    // 0x140cf5c7f: sub rax, rcx
    rax = t173;

    // 0x140cf5c86: add rax, rcx
    rax = v7715;

    // 0x140cf5c9d: mov r14, rbx
    r14 = v7325;

    // 0x140cf5ca0: mov r15, qword ptr [rbp - 0x190]
    r15 = v3297;

    // 0x140cf5ca7: sub r11, r15
    r11 = t174;

    // 0x140cf5cb4: mov r10, r12
    r10 = v7486;

    // 0x140cf5cb7: xor r10, rdx
    r10 = v7771;

    // 0x140cf5cbe: mov rcx, r10
    rcx = v7782;

    // 0x140cf5cc5: mov r8, r10
    r8 = v7782;

    // 0x140cf5cd9: add rax, r11
    rax = t175;

    // 0x140cf5ce6: xor r12, r11
    r12 = v7821;

    // 0x140cf5ced: mov rcx, r12
    rcx = v7830;

    // 0x140cf5cf4: mov rbx, r12
    rbx = v7830;

    // 0x140cf5d2a: imul rax, r13
    rax = v7813;

    // 0x140cf5d2e: mov r11, r15
    r11 = v7761;

    // 0x140cf5d31: add r11, rax
    r11 = t176;

    // 0x140cf5d34: sub rdx, r11
    rdx = t177;

    // 0x140cf5d41: add rcx, rdx
    rcx = t178;

    // 0x140cf5d44: mov r12, qword ptr [rbp - 0x18]
    r12 = v5448;

    // 0x140cf5d48: imul rcx, r12
    rcx = v7927;

    // 0x140cf5d4c: add r11, rcx
    r11 = t179;

    // 0x140cf5d4f: add rcx, rax
    rcx = t180;

    // 0x140cf5d5c: mov r15, r14
    r15 = v7759;

    // 0x140cf5d62: mov r8, qword ptr [rbp - 0x90]
    r8 = v3323;

    // 0x140cf5d69: sub r8, rax
    r8 = t181;

    // 0x140cf5d76: add r8, rdx
    r8 = t182;

    // 0x140cf5d79: imul rsi, r8
    rsi = v7980;

    // 0x140cf5d7d: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3284;

    // 0x140cf5d84: sub r10, rsi
    r10 = t183;

    // 0x140cf5d87: sub r10, rax
    r10 = t184;

    // 0x140cf5d8a: add r10, rdx
    r10 = t185;

    // 0x140cf5d8d: mov r14, qword ptr [rbp - 0x28]
    r14 = v5738;

    // 0x140cf5d95: sub r8, r10
    r8 = v7980;

    // 0x140cf5d9f: or r9, r14
    r9 = v8018;

    // 0x140cf5da2: neg rcx
    rcx = t186;

    // 0x140cf5da9: add rcx, r11
    rcx = v7941;

    // 0x140cf5db3: add rsi, rax
    rsi = t187;

    // 0x140cf5db6: add rsi, r10
    rsi = v8082;

    // 0x140cf5dc3: add rax, rsi
    rax = t188;

    // 0x140cf5dc6: add rax, r8
    rax = v8100;

    // 0x140cf5ddd: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3141;

    // 0x140cf5e08: imul rcx, r12
    rcx = v8156;

    // 0x140cf5e20: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3232;

    // 0x140cf5e2a: add rax, qword ptr [rbp - 0x38]
    rax = t189;

    // 0x140cf5e3f: mov r8, r13
    r8 = v7612;

    // 0x140cf5e42: imul rax, r13
    rax = v8228;

    // 0x140cf5e50: imul r8, rcx
    r8 = v8236;

    // 0x140cf5e61: imul rcx, r12
    rcx = v8244;

    // 0x140cf5e79: sub r8, rdx
    r8 = v8256;

    // 0x140cf5e8e: sub r8, rsi
    r8 = v8278;

    // 0x140cf5e91: mov r10, r8
    r10 = v8300;

    // 0x140cf5eac: add rax, rdx
    rax = v8332;

    // 0x140cf5eaf: add rax, rsi
    rax = v8340;

    // 0x140cf5eb2: add rax, r8
    rax = v8348;

    // 0x140cf5ec2: add rcx, qword ptr [rbp - 0x30]
    rcx = t190;

    // 0x140cf5ec6: mov r12, rdi
    r12 = v7218;

    // 0x140cf5ed0: pop rbp
    rbp = v2057;

    // 0x140c11308: mov rbp, rsp
    rbp = v8397;

    // 0x140c11312: mov rax, qword ptr [r12]
    rax = v7220;

    // 0x140c1131d: mov rax, qword ptr [r12 + 8]
    rax = v6862;

    // 0x140c11326: mov rax, qword ptr [r12 + 0x18]
    rax = v7091;

    // 0x140c11332: mov rax, qword ptr [r12 + 0x10]
    rax = v7078;

    // 0x140c1133e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140c11346: mov r13, qword ptr [r12 + 0x198]
    r13 = v8178;

    // 0x140c11376: mov rdx, rcx
    rdx = v8471;

    // 0x140c11379: mov r15, rcx
    r15 = v8471;

    // 0x140c113ad: mov rax, qword ptr [r12 + 0x30]
    rax = v7404;

    // 0x140c113c6: mov rax, qword ptr [r12 + 0x50]
    rax = v7467;

    // 0x140c113d2: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140c113de: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x140c113e6: mov rax, qword ptr [r12 + 0xe8]
    rax = v7581;

    // 0x140c113f5: mov rax, qword ptr [r12 + 0xf0]
    rax = v7696;

    // 0x140c11404: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140c11413: mov rax, qword ptr [r12 + 0x100]
    rax = v7731;

    // 0x140c1141f: mov rax, qword ptr [r12 + 0x120]
    rax = v8063;

    // 0x140c1142e: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140c1143d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140c1144c: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8108;

    // 0x140c1149a: mov rcx, qword ptr [rsi + rbx]
    rcx = v8557;

    // 0x140c114b3: mov rcx, rax
    rcx = v8675;

    // 0x140c114b6: imul rcx, rsi
    rcx = t191;

    // 0x140c114ba: add rcx, qword ptr [rdi + rbx]
    rcx = t192;

    // 0x140c11570: mov rsi, rbx
    rsi = v8503;

    // 0x140c11576: mov rcx, rsi
    rcx = v9016;

    // 0x140c11591: mov rcx, r15
    rcx = v8507;

    // 0x140c11597: mov rax, r14
    rax = v8621;

    // 0x140c115ad: sub r14, r11
    r14 = v9088;

    // 0x140c115c0: add r10, r11
    r10 = v9114;

    // 0x140c115c3: mov r14, qword ptr [rbp - 0x30]
    r14 = v8492;

    // 0x140c115cb: add r10, r15
    r10 = v9122;

    // 0x140c115ce: mov rdi, qword ptr [rdi + rbx]
    rdi = v8557;

    // 0x140c115d9: mov rdi, qword ptr [r8 + rbx]
    rdi = v8557;

    // 0x140c115e4: mov rdi, qword ptr [r9 + rbx]
    rdi = v8557;

    // 0x140c115ef: mov rdx, qword ptr [rdx + rbx]
    rdx = v8557;

    // 0x140c1161c: mov rdi, rsi
    rdi = v9016;

    // 0x140c1163f: mov r15, qword ptr [rbp - 0x20]
    r15 = v9001;

    // 0x140c1164a: sub rdi, r8
    rdi = v9263;

    // 0x140c1165d: mov r11, rax
    r11 = v9069;

    // 0x140c11667: add rdx, r8
    rdx = v9289;

    // 0x140c1166a: mov r8, r14
    r8 = v9130;

    // 0x140c11671: add rdx, rcx
    rdx = v9310;

    // 0x140c11681: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8471;

    // 0x140c11688: mov rdi, rbx
    rdi = v9343;

    // 0x140c116ad: mov r14, rax
    r14 = v9388;

    // 0x140c116e0: imul r9, r10
    r9 = v9363;

    // 0x140c116f4: mov rax, qword ptr [rbp - 0x28]
    rax = v8662;

    // 0x140c11709: mov rcx, rbx
    rcx = v9343;

    // 0x140c1171c: imul rdx, r10
    rdx = v9495;

    // 0x140c11730: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8595;

    // 0x140c11748: mov rcx, rbx
    rcx = v9343;

    // 0x140c1175b: imul rdx, r10
    rdx = v9559;

    // 0x140c1176f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v8649;

    // 0x140c11787: mov rcx, rbx
    rcx = v9343;

    // 0x140c1179a: imul rdx, r10
    rdx = v9623;

    // 0x140c117ae: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8582;

    // 0x140c117c3: mov rcx, rbx
    rcx = v9343;

    // 0x140c117d6: imul rdx, r10
    rdx = v9687;

    // 0x140c117ea: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8608;

    // 0x140c117ff: mov rax, rbx
    rax = v9343;

    // 0x140c11812: imul rcx, r10
    rcx = v9751;

    // 0x140c1182d: mov rax, rbx
    rax = v9343;

    // 0x140c11840: imul rcx, r10
    rcx = v9811;

    // 0x140c1185b: mov rax, rbx
    rax = v9343;

    // 0x140c1186e: imul rcx, r10
    rcx = v9871;

    // 0x140c11889: mov rcx, rbx
    rcx = v9343;

    // 0x140c1189c: mov r9, rdx
    r9 = v9931;

    // 0x140c118de: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9016;

    // 0x140c118f2: imul rax, r10
    rax = v10021;

    // 0x140c1190d: mov rax, rbx
    rax = v9343;

    // 0x140c11920: imul rcx, r10
    rcx = v10081;

    // 0x140c11931: imul r9, r10
    r9 = v9939;

    // 0x140c11977: mov rax, rbx
    rax = v9343;

    // 0x140c1198a: imul rcx, r10
    rcx = v10212;

    // 0x140c119a8: mov rax, rbx
    rax = v9343;

    // 0x140c119bb: imul rcx, r10
    rcx = v10272;

    // 0x140c119d9: mov rax, rbx
    rax = v9343;

    // 0x140c119ec: imul rcx, r10
    rcx = v10332;

    // 0x140c119f3: mov rdi, rsi
    rdi = v9341;

    // 0x140c11a2e: add rsi, rax
    rsi = v10375;

    // 0x140c11a52: mov rax, rbx
    rax = v9343;

    // 0x140c11a58: sub rax, rcx
    rax = v10454;

    // 0x140c11a6b: add rsi, rcx
    rsi = v10480;

    // 0x140c11a72: add rsi, rdx
    rsi = v10488;

    // 0x140c11a7c: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8636;

    // 0x140c11a83: mov rax, rdx
    rax = v10519;

    // 0x140c11ab3: add r11, rcx
    r11 = v10532;

    // 0x140c11afe: mov rax, r11
    rax = v10551;

    // 0x140c11b0c: mov r12, r11
    r12 = v10551;

    // 0x140c11b51: mov rsi, r11
    rsi = v10551;

    // 0x140c11ba1: mov r13, qword ptr [rbp - 0x90]
    r13 = v8701;

    // 0x140c11ba8: mov r14, qword ptr [rbp - 0x78]
    r14 = v9771;

    // 0x140c11be0: mov rax, rcx
    rax = v10964;

    // 0x140c11bf3: mov r11, qword ptr [rbp - 0x20]
    r11 = v9001;

    // 0x140c11c05: mov r12, qword ptr [rbp - 0x50]
    r12 = v8473;

    // 0x140c11c0f: sub rax, rcx
    rax = v11027;

    // 0x140c11c1f: add rcx, r8
    rcx = v10982;

    // 0x140c11c34: add rax, rdx
    rax = v11063;

    // 0x140c11c5b: imul rax, r10
    rax = v11113;

    // 0x140c11c77: mov r8, qword ptr [rbp - 0x110]
    r8 = v9198;

    // 0x140c11c7e: mov rdx, r8
    rdx = v11154;

    // 0x140c11c81: xor rdx, rax
    rdx = v11152;

    // 0x140c11c88: mov rcx, rdx
    rcx = v11165;

    // 0x140c11c8f: mov rsi, rdx
    rsi = v11165;

    // 0x140c11c9c: mov r9, rsi
    r9 = v11194;

    // 0x140c11ca9: mov rdi, r8
    rdi = v11154;

    // 0x140c11cac: xor rdi, rdx
    rdi = v11203;

    // 0x140c11cb3: mov rcx, rdi
    rcx = v11214;

    // 0x140c11cba: mov rsi, rdi
    rsi = v11214;

    // 0x140c11cd9: mov rdx, r8
    rdx = v11154;

    // 0x140c11cdc: xor rdx, rax
    rdx = v11258;

    // 0x140c11ce3: mov rcx, rdx
    rcx = v11269;

    // 0x140c11cea: mov rdi, rdx
    rdi = v11269;

    // 0x140c11d15: mov rdi, r8
    rdi = v11154;

    // 0x140c11d18: mov r10, r8
    r10 = v11154;

    // 0x140c11d1b: xor rdi, rdx
    rdi = v11325;

    // 0x140c11d22: mov rcx, rdi
    rcx = v11338;

    // 0x140c11d29: mov r8, rdi
    r8 = v11338;

    // 0x140c11d72: mov rdi, r10
    rdi = v11329;

    // 0x140c11d75: xor rdi, rax
    rdi = v11438;

    // 0x140c11d7c: mov rcx, rdi
    rcx = v11449;

    // 0x140c11d83: mov r8, rdi
    r8 = v11449;

    // 0x140c11d97: mov r10, qword ptr [rbp - 0x140]
    r10 = v8675;

    // 0x140c11d9e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9831;

    // 0x140c11dc2: mov r10, rcx
    r10 = v11530;

    // 0x140c11dcf: mov rdi, r13
    rdi = v10895;

    // 0x140c11dd2: xor rdi, rsi
    rdi = t193;

    // 0x140c11dd5: imul rdi, rsi
    rdi = t194;

    // 0x140c11dd9: mov rcx, rdi
    rcx = v11545;

    // 0x140c11ddc: shr rcx, 0x3c
    rcx = t195;

    // 0x140c11de0: mov rax, rdi
    rax = v11545;

    // 0x140c11de3: shr rax, 0x20
    rax = t196;

    // 0x140c11de7: shr rax, cl
    rax = t197;

    // 0x140c11ded: mov rdx, r10
    rdx = v11574;

    // 0x140c11df7: xor rax, rdi
    rax = t198;

    // 0x140c11dfa: imul rax, rsi
    rax = t199;

    // 0x140c11e08: mov rdi, r13
    rdi = v10895;

    // 0x140c11e0b: mov rbx, r13
    rbx = v10895;

    // 0x140c11e0e: xor rdi, rsi
    rdi = t200;

    // 0x140c11e11: imul rdi, rsi
    rdi = t201;

    // 0x140c11e15: mov rcx, rdi
    rcx = v11618;

    // 0x140c11e18: shr rcx, 0x3c
    rcx = t202;

    // 0x140c11e1c: mov r10, rdi
    r10 = v11618;

    // 0x140c11e1f: shr r10, 0x20
    r10 = t203;

    // 0x140c11e23: shr r10, cl
    r10 = t204;

    // 0x140c11e26: xor r10, rdi
    r10 = t205;

    // 0x140c11e29: imul r10, rsi
    r10 = t206;

    // 0x140c11e45: sub r8, r14
    r8 = v11682;

    // 0x140c11e4c: xor rax, r10
    rax = t207;

    // 0x140c11e5c: sete r13b
    r13 = t208;

    // 0x140c11e6e: mov rsi, rbx
    rsi = v11609;

    // 0x140c11e71: xor rsi, rax
    rsi = t209;

    // 0x140c11e74: imul rsi, rax
    rsi = t210;

    // 0x140c11e78: mov rcx, rsi
    rcx = v11730;

    // 0x140c11e7b: shr rcx, 0x3c
    rcx = t211;

    // 0x140c11e7f: mov rdi, rsi
    rdi = v11730;

    // 0x140c11e82: shr rdi, 0x20
    rdi = t212;

    // 0x140c11e86: shr rdi, cl
    rdi = t213;

    // 0x140c11e93: mov r9, qword ptr [rbp - 0xf0]
    r9 = v8688;

    // 0x140c11e9a: mov r15, qword ptr [rbp - 0x58]
    r15 = v9891;

    // 0x140c11ea2: xor rdi, rsi
    rdi = t214;

    // 0x140c11ea5: imul rdi, rax
    rdi = t215;

    // 0x140c11ea9: xor rdi, r10
    rdi = t216;

    // 0x140c11ebb: sete dl
    rdx = t217;

    // 0x140c11ece: mov rdi, rbx
    rdi = v11609;

    // 0x140c11ed1: xor rdi, rax
    rdi = t218;

    // 0x140c11ed4: imul rdi, rax
    rdi = t219;

    // 0x140c11ed8: mov rcx, rdi
    rcx = v11831;

    // 0x140c11edb: shr rcx, 0x3c
    rcx = t220;

    // 0x140c11edf: mov r9, rdi
    r9 = v11831;

    // 0x140c11ee2: shr r9, 0x20
    r9 = t221;

    // 0x140c11ee6: shr r9, cl
    r9 = t222;

    // 0x140c11ee9: mov r15, qword ptr [rbp - 0x28]
    r15 = v9951;

    // 0x140c11eed: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9981;

    // 0x140c11ef1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v10120;

    // 0x140c11efc: xor r9, rdi
    r9 = t223;

    // 0x140c11eff: imul r9, rax
    r9 = t224;

    // 0x140c11f03: mov eax, r13d
    rax = t225;

    // 0x140c11f06: and al, dl
    rax = t226;

    // 0x140c11f08: and al, r11b
    rax = t227;

    // 0x140c11f0b: xor r9, r10
    r9 = t228;

    // 0x140c11f1d: sete dl
    rdx = t229;

    // 0x140c11f20: mov esi, edx
    rsi = t230;

    // 0x140c11f32: mov r11, rbx
    r11 = v11609;

    // 0x140c11f35: xor r11, r9
    r11 = t231;

    // 0x140c11f38: imul r11, r9
    r11 = t232;

    // 0x140c11f3c: mov rcx, r11
    rcx = v11952;

    // 0x140c11f3f: shr rcx, 0x3c
    rcx = t233;

    // 0x140c11f43: mov rbx, r11
    rbx = v11952;

    // 0x140c11f46: shr rbx, 0x20
    rbx = t234;

    // 0x140c11f4a: shr rbx, cl
    rbx = t235;

    // 0x140c11f4d: xor rbx, r11
    rbx = t236;

    // 0x140c11f50: imul rbx, r9
    rbx = t237;

    // 0x140c11f54: xor rbx, r10
    rbx = t238;

    // 0x140c11f5e: add r8, r14
    r8 = v11658;

    // 0x140c11f61: mov rcx, rbx
    rcx = v11992;

    // 0x140c11f64: sub rcx, r8
    rcx = v12018;

    // 0x140c11f71: add rdx, rcx
    rdx = t239;

    // 0x140c11f81: add rdx, r8
    rdx = v12010;

    // 0x140c11f8e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8714;

    // 0x140c11f92: mov r9, rbx
    r9 = v12072;

    // 0x140c11f95: xor r9, rax
    r9 = t240;

    // 0x140c11f98: imul r9, rax
    r9 = t241;

    // 0x140c11f9c: mov rcx, r9
    rcx = v12083;

    // 0x140c11f9f: shr rcx, 0x3c
    rcx = t242;

    // 0x140c11fa3: mov r8, r9
    r8 = v12083;

    // 0x140c11fa6: shr r8, 0x20
    r8 = t243;

    // 0x140c11faa: shr r8, cl
    r8 = t244;

    // 0x140c11fad: xor r8, r9
    r8 = t245;

    // 0x140c11fba: mov r11, rbx
    r11 = v12072;

    // 0x140c11fbd: xor r11, r10
    r11 = t246;

    // 0x140c11fc0: imul r11, r10
    r11 = t247;

    // 0x140c11fc4: mov rcx, r11
    rcx = v12130;

    // 0x140c11fc7: shr rcx, 0x3c
    rcx = t248;

    // 0x140c11fcb: mov r9, r11
    r9 = v12130;

    // 0x140c11fce: shr r9, 0x20
    r9 = t249;

    // 0x140c11fd2: shr r9, cl
    r9 = t250;

    // 0x140c11fd5: imul r8, rax
    r8 = t251;

    // 0x140c11fd9: xor r9, r11
    r9 = t252;

    // 0x140c11fdc: imul r9, r10
    r9 = t253;

    // 0x140c11fe0: xor r9, r8
    r9 = t254;

    // 0x140c11fed: mov r10, rbx
    r10 = v12072;

    // 0x140c11ff0: mov rsi, rbx
    rsi = v12072;

    // 0x140c11ff3: xor r10, rax
    r10 = t255;

    // 0x140c11ff6: imul r10, rax
    r10 = t256;

    // 0x140c11ffa: mov rcx, r10
    rcx = v12194;

    // 0x140c11ffd: shr rcx, 0x3c
    rcx = t257;

    // 0x140c12001: mov r11, r10
    r11 = v12194;

    // 0x140c12004: shr r11, 0x20
    r11 = t258;

    // 0x140c12008: shr r11, cl
    r11 = t259;

    // 0x140c12015: xor rcx, r9
    rcx = t260;

    // 0x140c12018: xor r11, r10
    r11 = t261;

    // 0x140c1201b: imul r11, rax
    r11 = t262;

    // 0x140c1201f: xor r11, r8
    r11 = t263;

    // 0x140c1202c: xor rax, r11
    rax = t264;

    // 0x140c12032: mov r14, qword ptr [rbp - 0x38]
    r14 = v9388;

    // 0x140c12043: sub r10, rdx
    r10 = v12270;

    // 0x140c12051: or rax, rcx
    rax = t265;

    // 0x140c12054: sete al
    rax = t266;

    // 0x140c12061: mov r11, rsi
    r11 = v12185;

    // 0x140c12064: xor r11, r9
    r11 = t267;

    // 0x140c12067: imul r11, r9
    r11 = t268;

    // 0x140c1206b: mov rcx, r11
    rcx = v12317;

    // 0x140c1206e: shr rcx, 0x3c
    rcx = t269;

    // 0x140c12072: mov rbx, r11
    rbx = v12317;

    // 0x140c12075: shr rbx, 0x20
    rbx = t270;

    // 0x140c12079: shr rbx, cl
    rbx = t271;

    // 0x140c12086: mov r12, qword ptr [rbp - 0x18]
    r12 = v10041;

    // 0x140c1208e: xor rbx, r11
    rbx = t272;

    // 0x140c12091: imul rbx, r9
    rbx = t273;

    // 0x140c12095: and al, r14b
    rax = t274;

    // 0x140c12098: xor rbx, r8
    rbx = t275;

    // 0x140c120ad: sete cl
    rcx = t276;

    // 0x140c120b5: mov rdi, rcx
    rdi = v12402;

    // 0x140c120c6: mov r9, rsi
    r9 = v12185;

    // 0x140c120c9: xor r9, rax
    r9 = t277;

    // 0x140c120cc: imul r9, rax
    r9 = t278;

    // 0x140c120d0: mov rcx, r9
    rcx = v12433;

    // 0x140c120d3: shr rcx, 0x3c
    rcx = t279;

    // 0x140c120d7: mov r11, r9
    r11 = v12433;

    // 0x140c120da: shr r11, 0x20
    r11 = t280;

    // 0x140c120de: shr r11, cl
    r11 = t281;

    // 0x140c120e1: xor r11, r9
    r11 = t282;

    // 0x140c120e4: imul r11, rax
    r11 = t283;

    // 0x140c120e8: xor r11, r8
    r11 = t284;

    // 0x140c120f2: mov rax, r11
    rax = v12473;

    // 0x140c120fc: sub rax, rdx
    rax = v12491;

    // 0x140c120ff: sub rax, r10
    rax = v12504;

    // 0x140c1210c: add r8, rax
    r8 = t285;

    // 0x140c12119: mov rbx, qword ptr [rbp - 0x118]
    rbx = v9144;

    // 0x140c12120: mov r9, rbx
    r9 = v12532;

    // 0x140c1212a: mov rcx, r9
    rcx = v12543;

    // 0x140c12131: mov r13, r9
    r13 = v12543;

    // 0x140c12148: mov r11, rbx
    r11 = v12532;

    // 0x140c1214b: mov r15, rbx
    r15 = v12532;

    // 0x140c12155: mov rcx, r11
    rcx = v12592;

    // 0x140c1215c: mov rbx, r11
    rbx = v12592;

    // 0x140c12175: mov rax, qword ptr [rbp - 0x50]
    rax = v8473;

    // 0x140c12179: mov r12, qword ptr [rbp - 0x30]
    r12 = v8492;

    // 0x140c12184: add rdi, rdx
    rdi = v12062;

    // 0x140c12191: sub r14, rdi
    r14 = v12661;

    // 0x140c121d2: mov r11, r15
    r11 = v12583;

    // 0x140c121dc: mov rcx, r11
    rcx = v12731;

    // 0x140c121e3: mov rbx, r11
    rbx = v12731;

    // 0x140c121f7: mov rax, qword ptr [rbp - 0xb8]
    rax = v10101;

    // 0x140c12229: mov rax, r15
    rax = v12583;

    // 0x140c1222c: mov r11, r15
    r11 = v12583;

    // 0x140c12236: mov rcx, r11
    rcx = v12830;

    // 0x140c1223d: mov r15, r11
    r15 = v12830;

    // 0x140c12251: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v10232;

    // 0x140c1228d: mov r15, rax
    r15 = v12819;

    // 0x140c12297: mov rcx, r15
    rcx = v12946;

    // 0x140c1229e: mov rax, r15
    rax = v12946;

    // 0x140c122b2: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v10292;

    // 0x140c122ce: mov rcx, rax
    rcx = v13009;

    // 0x140c122d1: sub rcx, qword ptr [rbp - 0x98]
    rcx = v13027;

    // 0x140c122d8: sub rcx, r10
    rcx = v13029;

    // 0x140c122db: sub rcx, r8
    rcx = v13037;

    // 0x140c122de: sub rcx, r14
    rcx = v13045;

    // 0x140c122ee: add rdi, qword ptr [rbp - 0x150]
    rdi = v8419;

    // 0x140c122f5: add rdi, r14
    rdi = v13071;

    // 0x140c122ff: mov r10, qword ptr [rbp - 0x50]
    r10 = v8473;

    // 0x140c1230c: mov r13, qword ptr [rbp - 0x110]
    r13 = v9198;

    // 0x140c12313: mov r8, r13
    r8 = v13115;

    // 0x140c1231d: add rdi, rdx
    rdi = v13079;

    // 0x140c12327: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8432;

    // 0x140c1232b: sub rcx, r8
    rcx = v13149;

    // 0x140c1232e: mov r15, qword ptr [rbp - 0x108]
    r15 = v11574;

    // 0x140c12335: mov rdx, r15
    rdx = v13159;

    // 0x140c1233c: mov rdi, rcx
    rdi = v13151;

    // 0x140c1233f: mov r9, qword ptr [rbp - 0x10]
    r9 = v8608;

    // 0x140c12343: sub r9, r8
    r9 = v13169;

    // 0x140c1234a: sub r9, rdx
    r9 = v13171;

    // 0x140c1234d: sub rdi, rdx
    rdi = v13167;

    // 0x140c12350: mov r11, qword ptr [rbp - 0x70]
    r11 = v11664;

    // 0x140c12358: add rcx, r9
    rcx = v13199;

    // 0x140c1235b: sub rdi, r9
    rdi = v13189;

    // 0x140c1235e: mov r9, qword ptr [rbp - 0x28]
    r9 = v12402;

    // 0x140c12362: mov rdx, r9
    rdx = v13219;

    // 0x140c12365: or rdx, qword ptr [rbp - 0x60]
    rdx = v12040;

    // 0x140c12370: mov r8, qword ptr [rbp - 0x18]
    r8 = v12671;

    // 0x140c12374: or r8, qword ptr [rbp - 0x58]
    r8 = v12280;

    // 0x140c12378: or r8, rdx
    r8 = v13223;

    // 0x140c1237b: or r8, rbx
    r8 = v13089;

    // 0x140c12389: mov r14, r8
    r14 = v13257;

    // 0x140c12393: add rdi, rcx
    rdi = v13203;

    // 0x140c1239d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9388;

    // 0x140c123a1: mov r8, qword ptr [rbp - 0x30]
    r8 = v8492;

    // 0x140c123a8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9001;

    // 0x140c123ae: mov eax, dword ptr [rbp - 0xfc]
    rax = t286;

    // 0x140c123b4: and al, cl
    rax = t287;

    // 0x140c123b6: and al, byte ptr [rbp - 2]
    rax = t287;

    // 0x140c123bc: mov eax, dword ptr [rbp - 0x100]
    rax = t288;

    // 0x140c123c7: mov rdi, r10
    rdi = v13096;

    // 0x140c123de: mov r8, r9
    r8 = v13219;

    // 0x140c123fb: mov rax, rsi
    rax = v13410;

    // 0x140c12401: add rdx, rcx
    rdx = v13419;

    // 0x140c1240e: add rax, rcx
    rax = v13440;

    // 0x140c1241b: adc rcx, rdx
    rcx = v13450;

    // 0x140c1241e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8458;

    // 0x140c12429: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8445;

    // 0x140c1243e: add rdx, rsi
    rdx = v13468;

    // 0x140c12441: add rdx, rcx
    rdx = v13462;

    // 0x140c12469: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8688;

    // 0x140c12470: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8565;

    // 0x140c12477: sub rsi, rdx
    rsi = t289;

    // 0x140c1247a: mov rax, r15
    rax = v13159;

    // 0x140c12481: sub rcx, rdx
    rcx = t290;

    // 0x140c12484: sub rcx, rax
    rcx = v13563;

    // 0x140c12487: sub rsi, rax
    rsi = v13549;

    // 0x140c1248a: add rax, rdx
    rax = v13545;

    // 0x140c1248d: mov r9, r11
    r9 = v13197;

    // 0x140c12494: add rax, rcx
    rax = v13587;

    // 0x140c12497: sub rsi, rcx
    rsi = v13579;

    // 0x140c1249e: add rsi, rax
    rsi = v13601;

    // 0x140c124a8: mov rax, qword ptr [rbp - 0xe8]
    rax = v9170;

    // 0x140c124af: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8582;

    // 0x140c124b6: mov r10, qword ptr [rbp - 0x18]
    r10 = v12671;

    // 0x140c124ba: or r10, rbx
    r10 = v13089;

    // 0x140c124c1: add rax, rcx
    rax = v13642;

    // 0x140c124cb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8714;

    // 0x140c124cf: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8595;

    // 0x140c124d6: sub rcx, rdx
    rcx = t291;

    // 0x140c124d9: mov rax, r8
    rax = v13408;

    // 0x140c124dc: mov r11, r8
    r11 = v13408;

    // 0x140c124df: mov r12, qword ptr [rbp - 0x58]
    r12 = v12280;

    // 0x140c124e3: or rax, r12
    rax = v13700;

    // 0x140c124ea: mov rsi, r13
    rsi = v13115;

    // 0x140c124ed: sub rsi, rdx
    rsi = t292;

    // 0x140c124f0: add rdx, rcx
    rdx = v13686;

    // 0x140c124f3: sub rsi, rcx
    rsi = v13715;

    // 0x140c124fa: add rsi, rdx
    rsi = v13723;

    // 0x140c1250a: mov r8, qword ptr [rbp - 0x10]
    r8 = v8608;

    // 0x140c1250e: mov edx, r8d
    rdx = t293;

    // 0x140c12511: and edx, r14d
    rdx = t294;

    // 0x140c12514: lea ecx, [r8 + 0x498]
    rcx = t295;

    // 0x140c1251b: and ecx, r14d
    rcx = t296;

    // 0x140c1251e: mov rsi, r8
    rsi = v13764;

    // 0x140c12521: shr rsi, 0x15
    rsi = t297;

    // 0x140c12525: mov edi, esi
    rdi = t298;

    // 0x140c12527: and edi, r14d
    rdi = t299;

    // 0x140c1252c: adc esi, 0
    rsi = t300;

    // 0x140c12539: mov rbx, qword ptr [rbp - 0x160]
    rbx = v10354;

    // 0x140c12544: mov edx, esi
    rdx = t300;

    // 0x140c12546: shl rsi, 0x15
    rsi = t301;

    // 0x140c1254a: or rcx, rsi
    rcx = t302;

    // 0x140c1254d: and edx, r14d
    rdx = t303;

    // 0x140c12550: mov rsi, r8
    rsi = v13764;

    // 0x140c12553: shr rsi, 0x2a
    rsi = t304;

    // 0x140c12557: mov ebx, esi
    rbx = t305;

    // 0x140c12559: and ebx, r14d
    rbx = t306;

    // 0x140c1255e: adc esi, 0
    rsi = t307;

    // 0x140c12561: mov edx, esi
    rdx = t307;

    // 0x140c12563: shl rsi, 0x2a
    rsi = t308;

    // 0x140c12571: and rcx, rdi
    rcx = t309;

    // 0x140c12574: or rcx, rsi
    rcx = t310;

    // 0x140c12577: and edx, r14d
    rdx = t311;

    // 0x140c1257a: mov rsi, r8
    rsi = v13764;

    // 0x140c1257d: shr rsi, 0x3f
    rsi = t312;

    // 0x140c12583: seta dl
    rdx = t313;

    // 0x140c12586: xor dl, sil
    rdx = t314;

    // 0x140c12589: movzx edx, dl
    rdx = t315;

    // 0x140c1258c: shl rdx, 0x3f
    rdx = t316;

    // 0x140c12590: btr rcx, 0x3f
    rcx = t317;

    // 0x140c12595: or rcx, rdx
    rcx = t318;

    // 0x140c12598: mov rdx, qword ptr [rbp - 0x60]
    rdx = v12040;

    // 0x140c1259c: or rdx, r9
    rdx = v13595;

    // 0x140c1259f: or rdx, r15
    rdx = v13159;

    // 0x140c125a2: mov rsi, r8
    rsi = v13764;

    // 0x140c125a5: sub rsi, rcx
    rsi = t319;

    // 0x140c125ac: add rsi, rcx
    rsi = v13982;

    // 0x140c125af: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8432;

    // 0x140c125b3: sub rcx, rsi
    rcx = t320;

    // 0x140c125ba: mov rax, qword ptr [rbp - 0xd0]
    rax = v9157;

    // 0x140c125c1: sub rax, rsi
    rax = t321;

    // 0x140c125c4: sub rax, rcx
    rax = v14043;

    // 0x140c125c7: add rcx, rsi
    rcx = v14019;

    // 0x140c125ca: mov rsi, r10
    rsi = v13654;

    // 0x140c125d5: add rcx, rax
    rcx = v14059;

    // 0x140c125e6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8471;

    // 0x140c1260d: sub rax, rcx
    rax = v14127;

    // 0x140c12621: add r10, rcx
    r10 = v14121;

    // 0x140c12624: lea rax, [r10 + rdx]
    rax = v14105;

    // 0x140c1262f: add r10, rax
    r10 = v14164;

    // 0x140c12635: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8701;

    // 0x140c1263c: or eax, ecx
    rax = t322;

    // 0x140c1263e: lea edx, [rcx + r13]
    rdx = t323;

    // 0x140c12642: mov ebx, edx
    rbx = t323;

    // 0x140c12649: mov r12, r13
    r12 = v13115;

    // 0x140c12653: and ebx, eax
    rbx = t324;

    // 0x140c1265d: mov r15, rdx
    r15 = v14232;

    // 0x140c12660: mov r14, rcx
    r14 = v14188;

    // 0x140c12663: shr rcx, 0x15
    rcx = t325;

    // 0x140c12667: mov rax, r13
    rax = v13115;

    // 0x140c12673: lea r9d, [rax + rcx]
    r9 = t326;

    // 0x140c12677: or eax, ecx
    rax = t327;

    // 0x140c1267e: seta r8b
    r8 = t328;

    // 0x140c12687: seta sil
    rsi = t329;

    // 0x140c1268e: add r9d, r8d
    r9 = t330;

    // 0x140c12691: mov ebx, r9d
    rbx = t330;

    // 0x140c12694: sub r9d, eax
    r9 = t331;

    // 0x140c12697: sub r9d, esi
    r9 = t332;

    // 0x140c1269a: mov r11d, r9d
    r11 = t332;

    // 0x140c1269d: shl r9, 0x15
    r9 = t333;

    // 0x140c126a1: or r15, r9
    r15 = v14353;

    // 0x140c126ad: and ebx, esi
    rbx = t334;

    // 0x140c126af: and r11d, esi
    r11 = t335;

    // 0x140c126b2: shr r14, 0x2a
    r14 = t336;

    // 0x140c126c6: lea edi, [r14 + r13]
    rdi = t337;

    // 0x140c126ca: or r13d, r14d
    r13 = t338;

    // 0x140c126d2: seta r14b
    r14 = t339;

    // 0x140c126e0: mov rsi, qword ptr [rbp - 0x178]
    rsi = v10500;

    // 0x140c126e7: mov r15, qword ptr [rbp - 0x158]
    r15 = v11075;

    // 0x140c126f9: add ecx, r8d
    rcx = t340;

    // 0x140c12704: sete sil
    rsi = t341;

    // 0x140c12708: mov edx, esi
    rdx = t342;

    // 0x140c1270a: and edx, r8d
    rdx = t343;

    // 0x140c1270d: or edx, r14d
    rdx = t344;

    // 0x140c12716: seta r15b
    r15 = t345;

    // 0x140c1271a: mov r8d, dword ptr [rbp - 0x38]
    r8 = t346;

    // 0x140c1271e: add eax, r8d
    rax = t347;

    // 0x140c12721: neg eax
    rax = t348;

    // 0x140c1272b: sete r9b
    r9 = t349;

    // 0x140c12739: mov rax, qword ptr [rbp - 0x10]
    rax = v14360;

    // 0x140c1273d: and rax, rcx
    rax = t350;

    // 0x140c12740: mov ebx, r9d
    rbx = t351;

    // 0x140c12743: and ebx, r8d
    rbx = t352;

    // 0x140c12746: or ebx, r15d
    rbx = t353;

    // 0x140c12749: add edi, edx
    rdi = t354;

    // 0x140c1274b: mov r8d, edi
    r8 = t354;

    // 0x140c12754: and r8d, r11d
    r8 = t355;

    // 0x140c12757: sub edi, r13d
    rdi = t356;

    // 0x140c1275a: sub edi, ebx
    rdi = t357;

    // 0x140c1275c: and r11d, edi
    r11 = t358;

    // 0x140c1275f: shl rdi, 0x2a
    rdi = t359;

    // 0x140c12763: or rax, rdi
    rax = t360;

    // 0x140c12766: mov rdi, rax
    rdi = v14671;

    // 0x140c1276d: mov rax, qword ptr [rbp - 0x90]
    rax = v8701;

    // 0x140c12774: shr rax, 0x3f
    rax = t361;

    // 0x140c12778: mov ecx, eax
    rcx = t362;

    // 0x140c1277a: xor cl, r12b
    rcx = t363;

    // 0x140c1277d: or al, r12b
    rax = v14689;

    // 0x140c12780: xor al, cl
    rax = t364;

    // 0x140c12794: mov r12, qword ptr [rbp - 0x168]
    r12 = v11133;

    // 0x140c127a0: and sil, byte ptr [rbp - 0xd0]
    rsi = t365;

    // 0x140c127a7: or r14b, sil
    r14 = t366;

    // 0x140c127aa: add edx, dword ptr [rbp - 0x20]
    rdx = t367;

    // 0x140c127b3: sete cl
    rcx = t368;

    // 0x140c127b6: and cl, r14b
    rcx = t369;

    // 0x140c127b9: or cl, byte ptr [rbp - 0x10]
    rcx = t370;

    // 0x140c127bc: xor cl, al
    rcx = t371;

    // 0x140c127cb: mov rax, qword ptr [rbp - 0xa0]
    rax = v13130;

    // 0x140c127d2: lea rdx, [rdx + rax + 0x588d6]
    rdx = t372;

    // 0x140c127de: mov r12, qword ptr [rbp - 0x120]
    r12 = v8382;

    // 0x140c127e9: mov rdx, qword ptr [rbp - 0x98]
    rdx = v13292;

    // 0x140c127f5: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v13496;

    // 0x140c12801: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v13472;

    // 0x140c1280d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v13621;

    // 0x140c12819: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v13665;

    // 0x140c12825: mov rdx, qword ptr [rbp - 0x88]
    rdx = v13743;

    // 0x140c12831: mov rdx, qword ptr [rbp - 0x48]
    rdx = v14084;

    // 0x140c12845: seta al
    rax = t373;

    // 0x140c12848: and r9b, byte ptr [rbp - 0x38]
    r9 = t374;

    // 0x140c1284c: or r15b, r9b
    r15 = t375;

    // 0x140c1284f: add ebx, r13d
    rbx = t376;

    // 0x140c12852: neg ebx
    rbx = t377;

    // 0x140c1285a: sete dl
    rdx = t378;

    // 0x140c1285d: and dl, r15b
    rdx = t379;

    // 0x140c12860: or dl, al
    rdx = t380;

    // 0x140c12862: xor dl, cl
    rdx = t381;

    // 0x140c12864: movzx eax, dl
    rax = t382;

    // 0x140c12867: shl rax, 0x3f
    rax = t383;

    // 0x140c1286b: mov rdx, rdi
    rdx = v14678;

    // 0x140c1286e: btr rdx, 0x3f
    rdx = t384;

    // 0x140c12873: or rdx, rax
    rdx = t385;

    // 0x140c12876: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8714;

    // 0x140c1287a: mov rax, qword ptr [rbp - 0x130]
    rax = v9405;

    // 0x140c12881: sub rdi, rax
    rdi = v15035;

    // 0x140c12884: mov r9, qword ptr [rbp - 0x108]
    r9 = v11574;

    // 0x140c1288b: mov rsi, r9
    rsi = v15047;

    // 0x140c12896: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13526;

    // 0x140c1289a: sub rcx, rax
    rcx = v15066;

    // 0x140c1289d: sub rcx, rsi
    rcx = v15068;

    // 0x140c128a0: mov r14, qword ptr [rbp - 0x70]
    r14 = v11664;

    // 0x140c128ac: sub rdi, rsi
    rdi = v15039;

    // 0x140c128af: sub rdi, rcx
    rdi = v15101;

    // 0x140c128b2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13257;

    // 0x140c128c1: or rcx, r14
    rcx = v15084;

    // 0x140c128c4: or rcx, r9
    rcx = v15047;

    // 0x140c128c7: mov rax, qword ptr [rbp - 0x190]
    rax = v8623;

    // 0x140c128d2: sub rax, rdx
    rax = t386;

    // 0x140c128d9: add rax, rdx
    rax = v15028;

    // 0x140c128ee: mov rax, qword ptr [rbp - 0x128]
    rax = v8636;

    // 0x140c12903: mov rsi, rax
    rsi = v15194;

    // 0x140c12911: mov rax, qword ptr [rbp - 0x180]
    rax = v10964;

    // 0x140c12918: add rax, rsi
    rax = v15219;

    // 0x140c1291f: add rcx, rax
    rcx = v15229;

    // 0x140c12922: sub rdx, rax
    rdx = v15215;

    // 0x140c12925: sub rsi, rax
    rsi = v15204;

    // 0x140c12928: mov r11, qword ptr [rbp - 0x60]
    r11 = v12040;

    // 0x140c1293a: mov rax, qword ptr [rbp - 0x40]
    rax = v8471;

    // 0x140c12942: add rdi, rsi
    rdi = v15267;

    // 0x140c12945: sub rdi, rdx
    rdi = v15271;

    // 0x140c12966: mov rbx, qword ptr [rbp - 0x58]
    rbx = v12280;

    // 0x140c1296e: add rdi, rsi
    rdi = v15306;

    // 0x140c12971: sub rdi, rdx
    rdi = v15320;

    // 0x140c12974: sub rdi, r8
    rdi = v15328;

    // 0x140c12984: mov rax, qword ptr [rbp - 0x140]
    rax = v8675;

    // 0x140c1298b: mov edi, eax
    rdi = t387;

    // 0x140c1298d: add rdi, rsi
    rdi = v15357;

    // 0x140c12990: add rcx, rdx
    rcx = v15259;

    // 0x140c12993: sub rdi, rdx
    rdi = v15359;

    // 0x140c12996: add rcx, r8
    rcx = v15316;

    // 0x140c12999: sub rdi, r8
    rdi = v15375;

    // 0x140c129a1: add rcx, r10
    rcx = v15399;

    // 0x140c129a4: sub rdi, r10
    rdi = v15391;

    // 0x140c129a7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v13654;

    // 0x140c129af: add rdi, rcx
    rdi = v15403;

    // 0x140c129ba: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8649;

    // 0x140c129c1: mov rdx, qword ptr [rbp - 0x188]
    rdx = v9183;

    // 0x140c129c8: sub rdx, rcx
    rdx = t388;

    // 0x140c129cf: add rdx, rcx
    rdx = v15444;

    // 0x140c129da: mov r8, qword ptr [rbp - 0x78]
    r8 = v11394;

    // 0x140c129de: mov rcx, qword ptr [rbp - 0x170]
    rcx = v11992;

    // 0x140c129e5: sub rcx, r8
    rcx = t389;

    // 0x140c129f2: add rdx, rcx
    rdx = t390;

    // 0x140c129f9: mov rsi, r9
    rsi = v15047;

    // 0x140c12a22: add r13, r10
    r13 = v15519;

    // 0x140c12a29: sub r10, r13
    r10 = v15515;

    // 0x140c12a2c: add rcx, r10
    rcx = v15507;

    // 0x140c12a37: lea r11, [r8 + rdx]
    r11 = v15479;

    // 0x140c12a4c: sub r10, rcx
    r10 = v15533;

    // 0x140c12a59: add rcx, r10
    rcx = v15588;

    // 0x140c12a60: or rbx, r14
    rbx = v15084;

    // 0x140c12a63: or rbx, qword ptr [rbp - 0xb8]
    rbx = v13223;

    // 0x140c12a78: imul r12, rax
    r12 = t391;

    // 0x140c12a91: add r14, r12
    r14 = v15620;

    // 0x140c12a98: add rax, qword ptr [rbp - 0x198]
    rax = v8821;

    // 0x140c12a9f: mov r8, qword ptr [rbp - 0x18]
    r8 = v13654;

    // 0x140c12aa7: add rax, r14
    rax = v15641;

    // 0x140c12aaa: mov r12, qword ptr [rbp - 0x120]
    r12 = v8382;

    // 0x140c12ab9: mov rax, qword ptr [rbp - 0x1a0]
    rax = v8796;

    // 0x140c12ac0: mov r14, qword ptr [rbp - 0xf0]
    r14 = v8688;

    // 0x140c12ac7: sub rax, r14
    rax = t392;

    // 0x140c12ace: add rax, r14
    rax = v15690;

    // 0x140c12ad9: or rbx, r9
    rbx = v15047;

    // 0x140c12adc: mov r15, qword ptr [rbp - 0x90]
    r15 = v8701;

    // 0x140c12ae3: mov r9, qword ptr [rbp - 0x10]
    r9 = v15028;

    // 0x140c12ae7: sub r15, r9
    r15 = t393;

    // 0x140c12aee: mov rax, qword ptr [rbp - 0x118]
    rax = v9144;

    // 0x140c12af5: sub rax, r9
    rax = t394;

    // 0x140c12af8: sub rax, r15
    rax = v15748;

    // 0x140c12aff: add rax, r15
    rax = v15742;

    // 0x140c12b02: add rax, r9
    rax = v15732;

    // 0x140c12b0d: mov r9, qword ptr [rbp - 0x130]
    r9 = v9405;

    // 0x140c12b14: mov rax, qword ptr [rbp - 0x48]
    rax = v15051;

    // 0x140c12b18: add rax, r9
    rax = v15795;

    // 0x140c12b1b: add rax, qword ptr [rbp - 0x30]
    rax = v15086;

    // 0x140c12b1f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v15119;

    // 0x140c12b23: add rbx, rax
    rbx = v15807;

    // 0x140c12b2e: mov r15, qword ptr [rbp - 0x150]
    r15 = v8419;

    // 0x140c12b35: add r11, r15
    r11 = t395;

    // 0x140c12b42: sub rbx, r11
    rbx = t396;

    // 0x140c12b45: sub rbx, rdi
    rbx = v15848;

    // 0x140c12b48: mov rax, r9
    rax = v15795;

    // 0x140c12b4b: sub rax, r11
    rax = t397;

    // 0x140c12b4e: mov r14, qword ptr [rbp - 0x28]
    r14 = v12402;

    // 0x140c12b56: sub rax, rdi
    rax = v15866;

    // 0x140c12b59: sub rax, rbx
    rax = v15880;

    // 0x140c12b5c: mov r9, rax
    r9 = v15888;

    // 0x140c12b69: add rax, r9
    rax = t398;

    // 0x140c12b6c: mov r9, qword ptr [rbp - 0x78]
    r9 = v11394;

    // 0x140c12b70: add r9, r15
    r9 = t399;

    // 0x140c12b73: add r9, rdx
    r9 = v15910;

    // 0x140c12b76: add r9, rdi
    r9 = v15918;

    // 0x140c12b79: add r9, rbx
    r9 = v15926;

    // 0x140c12b86: add rdx, r9
    rdx = t400;

    // 0x140c12b8d: add rdx, rax
    rdx = v15944;

    // 0x140c12ba6: mov rdi, r15
    rdi = v15836;

    // 0x140c12ba9: sub rax, r15
    rax = t401;

    // 0x140c12bac: mov r9, qword ptr [rbp - 0xc8]
    r9 = v12473;

    // 0x140c12bb3: sub rax, r9
    rax = t402;

    // 0x140c12bc0: add rdx, rax
    rdx = t403;

    // 0x140c12bc3: add r9, r15
    r9 = t404;

    // 0x140c12bd0: add rax, r9
    rax = t405;

    // 0x140c12bd7: add rax, rdx
    rax = v16024;

    // 0x140c12bfb: mov r9, qword ptr [rbp - 0x138]
    r9 = v9069;

    // 0x140c12c02: add rdi, r9
    rdi = t406;

    // 0x140c12c0f: add rdx, rdi
    rdx = t407;

    // 0x140c12c12: add rdx, rax
    rdx = v16081;

    // 0x140c12c1d: sub r10, rcx
    r10 = v15580;

    // 0x140c12c2a: add rax, r10
    rax = v16116;

    // 0x140c12c31: sub r10, rax
    r10 = v16108;

    // 0x140c12c3e: add rdx, r10
    rdx = v16138;

    // 0x140c12c45: add rsi, r9
    rsi = v16069;

    // 0x140c12c48: add rsi, r13
    rsi = v16152;

    // 0x140c12c4b: add rsi, qword ptr [rbp - 0x40]
    rsi = v16160;

    // 0x140c12c4f: add rsi, rcx
    rsi = v16168;

    // 0x140c12c52: add rsi, rax
    rsi = v16176;

    // 0x140c12c55: add rsi, rdx
    rsi = v16184;

    // 0x140c12c65: add rax, qword ptr [rbp - 0x20]
    rax = t408;

    // 0x140c12c70: pop rbp
    rbp = v8392;

    // 0x14041e972: mov rsp, r12
    rsp = v15675;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14846;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14885;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14898;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14911;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14924;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15173;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15425;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v15460;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7731;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15667;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15704;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15776;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15817;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16250;

    // 0x14014ff7b: mov rax, rcx
    rax = v16244;

    // 0x14014ff88: mov r10, rsi
    r10 = v16378;

    // 0x14014ff8b: imul r10, r8
    r10 = t409;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16386;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t410;

    // 0x14014ff96: mov rcx, r10
    rcx = v16386;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t411;

    // 0x14014ff9d: shr rbx, cl
    rbx = t412;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16300;

    // 0x14014ffa3: xor rbx, r10
    rbx = t413;

    // 0x14014ffa6: imul rbx, r8
    rbx = t414;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t415;

    // 0x14014ffb1: or rax, r9
    rax = v16274;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t416;

    // 0x14014ffc9: neg rcx
    rcx = t417;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t418;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t419;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t420;

    // 0x14014fff8: imul rdx, rbx
    rdx = t421;

    // 0x140150003: sub r9, rdx
    r9 = t422;

    // 0x140150006: mov rdx, rax
    rdx = v16442;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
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
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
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
    *(uint8_t*)0x7fff001fee97 = t437;
    *(uint8_t*)0x7fff001fee96 = t438;
    *(uint8_t*)0x7fff001fee95 = t439;
    *(uint8_t*)0x7fff001fee94 = t440;
    *(uint8_t*)0x7fff001fee93 = t441;
    *(uint8_t*)0x7fff001fee92 = t442;
    *(uint8_t*)0x7fff001fee91 = t443;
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
    *(uint8_t*)0x7fff001feecf = t444;
    *(uint8_t*)0x7fff001feece = t445;
    *(uint8_t*)0x7fff001feecd = t446;
    *(uint8_t*)0x7fff001feecc = t447;
    *(uint8_t*)0x7fff001feecb = t448;
    *(uint8_t*)0x7fff001feeca = t449;
    *(uint8_t*)0x7fff001feec9 = t450;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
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
    *(uint8_t*)0x7fff001fef2f = t458;
    *(uint8_t*)0x7fff001fef2e = t459;
    *(uint8_t*)0x7fff001fef2d = t460;
    *(uint8_t*)0x7fff001fef2c = t461;
    *(uint8_t*)0x7fff001fef2b = t462;
    *(uint8_t*)0x7fff001fef2a = t463;
    *(uint8_t*)0x7fff001fef29 = t464;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t472;
    *(uint8_t*)0x7fff001fef46 = t473;
    *(uint8_t*)0x7fff001fef45 = t474;
    *(uint8_t*)0x7fff001fef44 = t475;
    *(uint8_t*)0x7fff001fef43 = t476;
    *(uint8_t*)0x7fff001fef42 = t477;
    *(uint8_t*)0x7fff001fef41 = t478;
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
    *(uint8_t*)0x7fff001fef67 = t479;
    *(uint8_t*)0x7fff001fef66 = t480;
    *(uint8_t*)0x7fff001fef65 = t481;
    *(uint8_t*)0x7fff001fef64 = t482;
    *(uint8_t*)0x7fff001fef63 = t483;
    *(uint8_t*)0x7fff001fef62 = t484;
    *(uint8_t*)0x7fff001fef61 = t485;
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
    *(uint8_t*)0x7fff001fef97 = t486;
    *(uint8_t*)0x7fff001fef96 = t487;
    *(uint8_t*)0x7fff001fef95 = t488;
    *(uint8_t*)0x7fff001fef94 = t489;
    *(uint8_t*)0x7fff001fef93 = t490;
    *(uint8_t*)0x7fff001fef92 = t491;
    *(uint8_t*)0x7fff001fef91 = t492;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t493;
    *(uint8_t*)0x7fff001fef9e = t494;
    *(uint8_t*)0x7fff001fef9d = t495;
    *(uint8_t*)0x7fff001fef9c = t496;
    *(uint8_t*)0x7fff001fef9b = t497;
    *(uint8_t*)0x7fff001fef9a = t498;
    *(uint8_t*)0x7fff001fef99 = t499;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t500;
    *(uint8_t*)0x7fff001fefb6 = t501;
    *(uint8_t*)0x7fff001fefb5 = t502;
    *(uint8_t*)0x7fff001fefb4 = t503;
    *(uint8_t*)0x7fff001fefb3 = t504;
    *(uint8_t*)0x7fff001fefb2 = t505;
    *(uint8_t*)0x7fff001fefb1 = t506;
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

    // 0x14047ae8b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b53882: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b53890: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b538a5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140cf4ca4: push rbp
    *(uint8_t*)0x7fff001fee37 = t479;
    *(uint8_t*)0x7fff001fee36 = t480;
    *(uint8_t*)0x7fff001fee35 = t481;
    *(uint8_t*)0x7fff001fee34 = t482;
    *(uint8_t*)0x7fff001fee33 = t483;
    *(uint8_t*)0x7fff001fee32 = t484;
    *(uint8_t*)0x7fff001fee31 = t485;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cf4cce: cmp r12, rax
    *(bytes<0>*)<sym> = 0x164770b18c146b7b;

    // 0x140cf4cd7: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v2828;

    // 0x140cf4cea: cmp r12, rax
    *(bytes<0>*)<sym> = 0x164770b18c146b7c;

    // 0x140cf4cf3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2860;

    // 0x140cf4d18: cmp r9, rcx
    *(bytes<0>*)<sym> = t507;

    // 0x140cf4d1b: mov eax, edi
    *(bytes<0>*)<sym> = t508;

    // 0x140cf4d1d: adc eax, 0
    *(bytes<0>*)<sym> = t509;

    // 0x140cf4d3c: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfbe3484761cae36f;

    // 0x140cf4d50: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfbe3484761cae370;

    // 0x140cf4d6e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2995;

    // 0x140cf4d75: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3008;

    // 0x140cf4d93: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2984;

    // 0x140cf4da7: cmp r12, r9
    *(bytes<0>*)<sym> = 0x86582044a3d5d970;

    // 0x140cf4dae: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3095;

    // 0x140cf4dc1: mov qword ptr [rbp - 0x130], r13
    *(uint64_t*)0x7fff001fed00 = v2805;

    // 0x140cf4dcc: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3141;

    // 0x140cf4dd7: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t510;
    *(uint8_t*)0x7fff001fecde = t511;
    *(uint8_t*)0x7fff001fecdd = t512;
    *(uint8_t*)0x7fff001fecdc = t513;
    *(uint8_t*)0x7fff001fecdb = t514;
    *(uint8_t*)0x7fff001fecda = t515;
    *(uint8_t*)0x7fff001fecd9 = t516;
    *(uint64_t*)0x7fff001fecd8 = v3154;

    // 0x140cf4de2: mov qword ptr [rbp - 0x168], r11
    *(uint64_t*)0x7fff001fecc8 = v3167;

    // 0x140cf4ded: mov qword ptr [rbp - 0x160], r11
    *(uint64_t*)0x7fff001fecd0 = v3180;

    // 0x140cf4df8: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t517;
    *(uint8_t*)0x7fff001fecbe = t518;
    *(uint8_t*)0x7fff001fecbd = t519;
    *(uint8_t*)0x7fff001fecbc = t520;
    *(uint8_t*)0x7fff001fecbb = t521;
    *(uint8_t*)0x7fff001fecba = t522;
    *(uint8_t*)0x7fff001fecb9 = t523;
    *(uint64_t*)0x7fff001fecb8 = v3193;

    // 0x140cf4e03: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3206;

    // 0x140cf4e0b: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t524;
    *(uint8_t*)0x7fff001fecc6 = t525;
    *(uint8_t*)0x7fff001fecc5 = t526;
    *(uint8_t*)0x7fff001fecc4 = t527;
    *(uint8_t*)0x7fff001fecc3 = t528;
    *(uint8_t*)0x7fff001fecc2 = t529;
    *(uint8_t*)0x7fff001fecc1 = t530;
    *(uint64_t*)0x7fff001fecc0 = v3219;

    // 0x140cf4e19: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3232;

    // 0x140cf4e27: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t531;
    *(uint8_t*)0x7fff001fecb6 = t532;
    *(uint8_t*)0x7fff001fecb5 = t533;
    *(uint8_t*)0x7fff001fecb4 = t534;
    *(uint8_t*)0x7fff001fecb3 = t535;
    *(uint8_t*)0x7fff001fecb2 = t536;
    *(uint8_t*)0x7fff001fecb1 = t537;
    *(uint64_t*)0x7fff001fecb0 = v3245;

    // 0x140cf4e35: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3258;

    // 0x140cf4e40: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t538;
    *(uint8_t*)0x7fff001fee26 = t539;
    *(uint8_t*)0x7fff001fee25 = t540;
    *(uint8_t*)0x7fff001fee24 = t541;
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
    *(uint64_t*)0x7fff001fee20 = v3271;

    // 0x140cf4e4b: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t545;
    *(uint8_t*)0x7fff001fed96 = t546;
    *(uint8_t*)0x7fff001fed95 = t547;
    *(uint8_t*)0x7fff001fed94 = t548;
    *(uint8_t*)0x7fff001fed93 = t549;
    *(uint8_t*)0x7fff001fed92 = t550;
    *(uint8_t*)0x7fff001fed91 = t551;
    *(uint64_t*)0x7fff001fed90 = v3284;

    // 0x140cf4e59: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = t552;
    *(uint8_t*)0x7fff001feca6 = t553;
    *(uint8_t*)0x7fff001feca5 = t554;
    *(uint8_t*)0x7fff001feca4 = t555;
    *(uint8_t*)0x7fff001feca3 = t556;
    *(uint8_t*)0x7fff001feca2 = t557;
    *(uint8_t*)0x7fff001feca1 = t558;
    *(uint64_t*)0x7fff001feca0 = v3297;

    // 0x140cf4e67: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t559;
    *(uint8_t*)0x7fff001fecfe = t560;
    *(uint8_t*)0x7fff001fecfd = t561;
    *(uint8_t*)0x7fff001fecfc = t562;
    *(uint8_t*)0x7fff001fecfb = t563;
    *(uint8_t*)0x7fff001fecfa = t564;
    *(uint8_t*)0x7fff001fecf9 = t565;
    *(uint64_t*)0x7fff001fecf8 = v3310;

    // 0x140cf4e75: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t566;
    *(uint8_t*)0x7fff001feda6 = t567;
    *(uint8_t*)0x7fff001feda5 = t568;
    *(uint8_t*)0x7fff001feda4 = t569;
    *(uint8_t*)0x7fff001feda3 = t570;
    *(uint8_t*)0x7fff001feda2 = t571;
    *(uint8_t*)0x7fff001feda1 = t572;
    *(uint64_t*)0x7fff001feda0 = v3323;

    // 0x140cf4e83: mov qword ptr [rbp - 0x188], r11
    *(uint64_t*)0x7fff001feca8 = v3336;

    // 0x140cf4e8a: mov qword ptr [r10 + r9], r14
    *(uint8_t*)0xef = 0x0;
    *(uint8_t*)0xee = 0x0;
    *(uint8_t*)0xed = 0x60;
    *(uint8_t*)0xec = 0x0;
    *(uint8_t*)0xeb = 0x0;
    *(uint8_t*)0xea = 0x0;
    *(uint8_t*)0xe9 = 0x4;
    *(uint64_t*)0xe8 = v3206;

    // 0x140cf4e9b: cmp r10, r9
    *(bytes<0>*)<sym> = t573;

    // 0x140cf4e9e: mov r11d, edi
    *(bytes<0>*)<sym> = t508;

    // 0x140cf4ea1: adc r11d, 0
    *(bytes<0>*)<sym> = t574;

    // 0x140cf4eca: cmp r8, rcx
    *(bytes<0>*)<sym> = t575;

    // 0x140cf4ecd: adc edi, 0
    *(bytes<0>*)<sym> = t576;

    // 0x140cf4f42: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3428;

    // 0x140cf4f78: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3523;

    // 0x140cf4f9c: mov qword ptr [rbp - 0x148], r11
    *(uint64_t*)0x7fff001fece8 = v3704;

    // 0x140cf4fe0: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3782;

    // 0x140cf500d: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3847;

    // 0x140cf5056: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3815;

    // 0x140cf50cb: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4061;

    // 0x140cf50f6: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v4119;

    // 0x140cf51b3: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4323;

    // 0x140cf51be: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4350;

    // 0x140cf51d7: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4381;

    // 0x140cf51e3: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v4402;

    // 0x140cf51f1: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v4429;

    // 0x140cf5226: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4486;

    // 0x140cf5263: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf526b: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf5286: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4634;

    // 0x140cf52b5: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4694;

    // 0x140cf53eb: cmp r10, rax
    *(bytes<0>*)<sym> = t577;

    // 0x140cf53f2: and r14d, esi
    *(bytes<0>*)<sym> = t578;

    // 0x140cf5489: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5226;

    // 0x140cf54aa: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5266;

    // 0x140cf54ed: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5344;

    // 0x140cf54fa: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2809;

    // 0x140cf5518: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5404;

    // 0x140cf553c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5448;

    // 0x140cf5574: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v5519;

    // 0x140cf5585: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t579;
    *(uint8_t*)0x7fff001fedfe = t580;
    *(uint8_t*)0x7fff001fedfd = t581;
    *(uint8_t*)0x7fff001fedfc = t582;
    *(uint8_t*)0x7fff001fedfb = t583;
    *(uint8_t*)0x7fff001fedfa = t584;
    *(uint8_t*)0x7fff001fedf9 = t585;
    *(uint64_t*)0x7fff001fedf8 = v5539;

    // 0x140cf5605: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t586;
    *(uint8_t*)0x7fff001fed66 = t587;
    *(uint8_t*)0x7fff001fed65 = t588;
    *(uint8_t*)0x7fff001fed64 = t589;
    *(uint8_t*)0x7fff001fed63 = t590;
    *(uint8_t*)0x7fff001fed62 = t591;
    *(uint8_t*)0x7fff001fed61 = t592;
    *(uint64_t*)0x7fff001fed60 = v5694;

    // 0x140cf5628: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5738;

    // 0x140cf5640: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9543e04d81e251d1;

    // 0x140cf5684: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9f09aaa86a2d59ed;

    // 0x140cf568d: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5855;

    // 0x140cf56c5: mov qword ptr [r8 + rcx], r11
    *(uint64_t*)0x7fff001fec98 = v5914;

    // 0x140cf56e5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa775f0ecc058638f;

    // 0x140cf56ed: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140cf571c: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t593;
    *(uint8_t*)0x7fff001fed7e = t594;
    *(uint8_t*)0x7fff001fed7d = t595;
    *(uint8_t*)0x7fff001fed7c = t596;
    *(uint8_t*)0x7fff001fed7b = t597;
    *(uint8_t*)0x7fff001fed7a = t598;
    *(uint8_t*)0x7fff001fed79 = t599;
    *(uint64_t*)0x7fff001fed78 = v5720;

    // 0x140cf5729: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v5755;

    // 0x140cf5771: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6137;

    // 0x140cf577d: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6159;

    // 0x140cf57d4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6263;

    // 0x140cf57ec: cmp rbx, rax
    *(bytes<0>*)<sym> = t600;

    // 0x140cf5842: cmp rbx, rax
    *(bytes<0>*)<sym> = t601;

    // 0x140cf589a: mov qword ptr [rdi + rcx], r14
    *(uint64_t*)0x7fff001fec98 = v6442;

    // 0x140cf58a5: mov esi, r10d
    *(bytes<0>*)<sym> = t602;

    // 0x140cf58be: cmp rbx, rcx
    *(bytes<0>*)<sym> = t603;

    // 0x140cf5945: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t604;
    *(uint8_t*)0x7fff001fee06 = t605;
    *(uint8_t*)0x7fff001fee05 = t606;
    *(uint8_t*)0x7fff001fee04 = t607;
    *(uint8_t*)0x7fff001fee03 = t608;
    *(uint8_t*)0x7fff001fee02 = t609;
    *(uint8_t*)0x7fff001fee01 = t610;
    *(uint64_t*)0x7fff001fee00 = v6664;

    // 0x140cf59be: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6787;

    // 0x140cf5afe: and r15d, 0x1a80e726
    *(bytes<0>*)<sym> = t611;

    // 0x140cf5b08: cmp r10, rbx
    *(bytes<0>*)<sym> = t612;

    // 0x140cf5b0f: or r12d, r15d
    *(bytes<0>*)<sym> = t613;

    // 0x140cf5b12: cmp rbx, r14
    *(bytes<0>*)<sym> = t614;

    // 0x140cf5b20: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t615;
    *(uint8_t*)0x7fff001fee46 = t616;
    *(uint8_t*)0x7fff001fee45 = t617;
    *(uint8_t*)0x7fff001fee44 = t618;
    *(uint8_t*)0x7fff001fee43 = t619;
    *(uint8_t*)0x7fff001fee42 = t620;
    *(uint8_t*)0x7fff001fee41 = t621;
    *(uint64_t*)0x7fff001fee40 = v7220;

    // 0x140cf5b23: mov qword ptr [rdi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t622;
    *(uint8_t*)0x7fff001fee4e = t623;
    *(uint8_t*)0x7fff001fee4d = t624;
    *(uint8_t*)0x7fff001fee4c = t625;
    *(uint8_t*)0x7fff001fee4b = t626;
    *(uint8_t*)0x7fff001fee4a = t627;
    *(uint8_t*)0x7fff001fee49 = t628;
    *(uint64_t*)0x7fff001fee48 = v6862;

    // 0x140cf5b27: mov qword ptr [rdi + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v7078;

    // 0x140cf5b2b: mov qword ptr [rdi + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v7091;

    // 0x140cf5b2f: adc r8d, 0
    *(bytes<0>*)<sym> = t629;

    // 0x140cf5b33: sub r8d, r12d
    *(bytes<0>*)<sym> = t630;

    // 0x140cf5b36: add r8d, 0x1d407393
    *(bytes<0>*)<sym> = t631;

    // 0x140cf5b97: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t632;
    *(uint8_t*)0x7fff001fee76 = t633;
    *(uint8_t*)0x7fff001fee75 = t634;
    *(uint8_t*)0x7fff001fee74 = t635;
    *(uint8_t*)0x7fff001fee73 = t636;
    *(uint8_t*)0x7fff001fee72 = t637;
    *(uint8_t*)0x7fff001fee71 = t638;
    *(uint64_t*)0x7fff001fee70 = v7404;

    // 0x140cf5bba: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t639;
    *(uint8_t*)0x7fff001fee96 = t640;
    *(uint8_t*)0x7fff001fee95 = t641;
    *(uint8_t*)0x7fff001fee94 = t642;
    *(uint8_t*)0x7fff001fee93 = t643;
    *(uint8_t*)0x7fff001fee92 = t644;
    *(uint8_t*)0x7fff001fee91 = t645;
    *(uint64_t*)0x7fff001fee90 = v7467;

    // 0x140cf5c10: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t646;
    *(uint8_t*)0x7fff001fef2e = t647;
    *(uint8_t*)0x7fff001fef2d = t648;
    *(uint8_t*)0x7fff001fef2c = t649;
    *(uint8_t*)0x7fff001fef2b = t650;
    *(uint8_t*)0x7fff001fef2a = t651;
    *(uint8_t*)0x7fff001fef29 = t652;
    *(uint64_t*)0x7fff001fef28 = v7581;

    // 0x140cf5c6a: mov qword ptr [rdi + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7696;

    // 0x140cf5c89: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t653;
    *(uint8_t*)0x7fff001fef46 = t654;
    *(uint8_t*)0x7fff001fef45 = t655;
    *(uint8_t*)0x7fff001fef44 = t656;
    *(uint8_t*)0x7fff001fef43 = t657;
    *(uint8_t*)0x7fff001fef42 = t658;
    *(uint8_t*)0x7fff001fef41 = t659;
    *(uint64_t*)0x7fff001fef40 = v7731;

    // 0x140cf5dac: mov qword ptr [rdi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t660;
    *(uint8_t*)0x7fff001fef66 = t661;
    *(uint8_t*)0x7fff001fef65 = t662;
    *(uint8_t*)0x7fff001fef64 = t663;
    *(uint8_t*)0x7fff001fef63 = t664;
    *(uint8_t*)0x7fff001fef62 = t665;
    *(uint8_t*)0x7fff001fef61 = t666;
    *(uint64_t*)0x7fff001fef60 = v8063;

    // 0x140cf5dc9: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t667;
    *(uint8_t*)0x7fff001fefb6 = t668;
    *(uint8_t*)0x7fff001fefb5 = t669;
    *(uint8_t*)0x7fff001fefb4 = t670;
    *(uint8_t*)0x7fff001fefb3 = t671;
    *(uint8_t*)0x7fff001fefb2 = t672;
    *(uint8_t*)0x7fff001fefb1 = t673;
    *(uint64_t*)0x7fff001fefb0 = v8108;

    // 0x140cf5e0f: mov qword ptr [rdi + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8178;

    // 0x140cf5e2e: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v8209;

    // 0x140c11307: push rbp
    *(uint8_t*)0x7fff001fee37 = t681;
    *(uint8_t*)0x7fff001fee36 = t682;
    *(uint8_t*)0x7fff001fee35 = t683;
    *(uint8_t*)0x7fff001fee34 = t684;
    *(uint8_t*)0x7fff001fee33 = t685;
    *(uint8_t*)0x7fff001fee32 = t686;
    *(uint8_t*)0x7fff001fee31 = t687;
    *(uint64_t*)0x7fff001fee30 = v8392;

    // 0x140c11316: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t688;
    *(uint8_t*)0x7fff001fece6 = t689;
    *(uint8_t*)0x7fff001fece5 = t690;
    *(uint8_t*)0x7fff001fece4 = t691;
    *(uint8_t*)0x7fff001fece3 = t692;
    *(uint8_t*)0x7fff001fece2 = t693;
    *(uint8_t*)0x7fff001fece1 = t694;
    *(uint64_t*)0x7fff001fece0 = v8419;

    // 0x140c11322: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t695;
    *(uint8_t*)0x7fff001fedee = t696;
    *(uint8_t*)0x7fff001feded = t697;
    *(uint8_t*)0x7fff001fedec = t698;
    *(uint8_t*)0x7fff001fedeb = t699;
    *(uint8_t*)0x7fff001fedea = t700;
    *(uint8_t*)0x7fff001fede9 = t701;
    *(uint64_t*)0x7fff001fede8 = v8432;

    // 0x140c1132b: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v8445;

    // 0x140c11337: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v8458;

    // 0x140c1135b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x649148eada145284;

    // 0x140c1137c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8471;

    // 0x140c113b2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t702;
    *(uint8_t*)0x7fff001fed3e = t703;
    *(uint8_t*)0x7fff001fed3d = t704;
    *(uint8_t*)0x7fff001fed3c = t705;
    *(uint8_t*)0x7fff001fed3b = t706;
    *(uint8_t*)0x7fff001fed3a = t707;
    *(uint8_t*)0x7fff001fed39 = t708;
    *(uint64_t*)0x7fff001fed38 = v8565;

    // 0x140c113c2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8582;

    // 0x140c113cb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t709;
    *(uint8_t*)0x7fff001fedae = t710;
    *(uint8_t*)0x7fff001fedad = t711;
    *(uint8_t*)0x7fff001fedac = t712;
    *(uint8_t*)0x7fff001fedab = t713;
    *(uint8_t*)0x7fff001fedaa = t714;
    *(uint8_t*)0x7fff001feda9 = t715;
    *(uint64_t*)0x7fff001feda8 = v8595;

    // 0x140c113da: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t716;
    *(uint8_t*)0x7fff001fee26 = t717;
    *(uint8_t*)0x7fff001fee25 = t718;
    *(uint8_t*)0x7fff001fee24 = t719;
    *(uint8_t*)0x7fff001fee23 = t720;
    *(uint8_t*)0x7fff001fee22 = t721;
    *(uint8_t*)0x7fff001fee21 = t722;
    *(uint64_t*)0x7fff001fee20 = v8608;

    // 0x140c113ee: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t723;
    *(uint8_t*)0x7fff001feca6 = t724;
    *(uint8_t*)0x7fff001feca5 = t725;
    *(uint8_t*)0x7fff001feca4 = t726;
    *(uint8_t*)0x7fff001feca3 = t727;
    *(uint8_t*)0x7fff001feca2 = t728;
    *(uint8_t*)0x7fff001feca1 = t729;
    *(uint64_t*)0x7fff001feca0 = v8623;

    // 0x140c113fd: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8636;

    // 0x140c1140c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t730;
    *(uint8_t*)0x7fff001fecee = t731;
    *(uint8_t*)0x7fff001feced = t732;
    *(uint8_t*)0x7fff001fecec = t733;
    *(uint8_t*)0x7fff001feceb = t734;
    *(uint8_t*)0x7fff001fecea = t735;
    *(uint8_t*)0x7fff001fece9 = t736;
    *(uint64_t*)0x7fff001fece8 = v8649;

    // 0x140c1141b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t737;
    *(uint8_t*)0x7fff001fee0e = t738;
    *(uint8_t*)0x7fff001fee0d = t739;
    *(uint8_t*)0x7fff001fee0c = t740;
    *(uint8_t*)0x7fff001fee0b = t741;
    *(uint8_t*)0x7fff001fee0a = t742;
    *(uint8_t*)0x7fff001fee09 = t743;
    *(uint64_t*)0x7fff001fee08 = v8662;

    // 0x140c11427: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t744;
    *(uint8_t*)0x7fff001fecf6 = t745;
    *(uint8_t*)0x7fff001fecf5 = t746;
    *(uint8_t*)0x7fff001fecf4 = t747;
    *(uint8_t*)0x7fff001fecf3 = t748;
    *(uint8_t*)0x7fff001fecf2 = t749;
    *(uint8_t*)0x7fff001fecf1 = t750;
    *(uint64_t*)0x7fff001fecf0 = v8675;

    // 0x140c11436: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t751;
    *(uint8_t*)0x7fff001fed46 = t752;
    *(uint8_t*)0x7fff001fed45 = t753;
    *(uint8_t*)0x7fff001fed44 = t754;
    *(uint8_t*)0x7fff001fed43 = t755;
    *(uint8_t*)0x7fff001fed42 = t756;
    *(uint8_t*)0x7fff001fed41 = t757;
    *(uint64_t*)0x7fff001fed40 = v8688;

    // 0x140c11445: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t758;
    *(uint8_t*)0x7fff001feda6 = t759;
    *(uint8_t*)0x7fff001feda5 = t760;
    *(uint8_t*)0x7fff001feda4 = t761;
    *(uint8_t*)0x7fff001feda3 = t762;
    *(uint8_t*)0x7fff001feda2 = t763;
    *(uint8_t*)0x7fff001feda1 = t764;
    *(uint64_t*)0x7fff001feda0 = v8701;

    // 0x140c11454: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t765;
    *(uint8_t*)0x7fff001fedce = t766;
    *(uint8_t*)0x7fff001fedcd = t767;
    *(uint8_t*)0x7fff001fedcc = t768;
    *(uint8_t*)0x7fff001fedcb = t769;
    *(uint8_t*)0x7fff001fedca = t770;
    *(uint8_t*)0x7fff001fedc9 = t771;
    *(uint64_t*)0x7fff001fedc8 = v8714;

    // 0x140c11458: mov qword ptr [rcx + rbx], rsi
    *(uint64_t*)0x7fff001fec80 = v8557;

    // 0x140c1149e: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x8e;
    *(uint8_t*)0x7fff001fec96 = 0x68;
    *(uint8_t*)0x7fff001fec95 = 0xad;
    *(uint8_t*)0x7fff001fec94 = 0xa2;
    *(uint8_t*)0x7fff001fec93 = 0xfc;
    *(uint8_t*)0x7fff001fec92 = 0xc9;
    *(uint8_t*)0x7fff001fec91 = 0x28;
    *(uint64_t*)0x7fff001fec90 = v8796;

    // 0x140c114be: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t772;
    *(uint8_t*)0x7fff001fec9e = t773;
    *(uint8_t*)0x7fff001fec9d = t774;
    *(uint8_t*)0x7fff001fec9c = t775;
    *(uint8_t*)0x7fff001fec9b = t776;
    *(uint8_t*)0x7fff001fec9a = t777;
    *(uint8_t*)0x7fff001fec99 = t778;
    *(uint64_t*)0x7fff001fec98 = v8821;

    // 0x140c11539: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v8492;

    // 0x140c11566: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x772baa88b0e4e05c;

    // 0x140c1156c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9001;

    // 0x140c11579: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9016;

    // 0x140c115d2: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x8e;
    *(uint8_t*)0x7fff001fed1e = 0x68;
    *(uint8_t*)0x7fff001fed1d = 0xad;
    *(uint8_t*)0x7fff001fed1c = 0xa2;
    *(uint8_t*)0x7fff001fed1b = 0xfc;
    *(uint8_t*)0x7fff001fed1a = 0xc9;
    *(uint8_t*)0x7fff001fed19 = 0x28;
    *(uint64_t*)0x7fff001fed18 = v9144;

    // 0x140c115dd: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x8e;
    *(uint8_t*)0x7fff001fed66 = 0x68;
    *(uint8_t*)0x7fff001fed65 = 0xad;
    *(uint8_t*)0x7fff001fed64 = 0xa2;
    *(uint64_t*)0x7fff001fed60 = v9157;

    // 0x140c115e8: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v9170;

    // 0x140c115f3: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x8e;
    *(uint8_t*)0x7fff001fecae = 0x68;
    *(uint8_t*)0x7fff001fecad = 0xad;
    *(uint8_t*)0x7fff001fecac = 0xa2;
    *(uint8_t*)0x7fff001fecab = 0xfc;
    *(uint8_t*)0x7fff001fecaa = 0xc9;
    *(uint8_t*)0x7fff001feca9 = 0x28;
    *(uint64_t*)0x7fff001feca8 = v9183;

    // 0x140c11608: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9198;

    // 0x140c11660: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v9069;

    // 0x140c116a7: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x6b0f1573882fdbb2;

    // 0x140c116b0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9388;

    // 0x140c116c2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9405;

    // 0x140c116d3: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x6b0f1573882fdbb1;

    // 0x140c116f8: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fec87 = t779;
    *(uint8_t*)0x7fff001fec86 = t780;
    *(uint8_t*)0x7fff001fec85 = t781;
    *(uint8_t*)0x7fff001fec84 = t782;
    *(uint8_t*)0x7fff001fec83 = t783;
    *(uint8_t*)0x7fff001fec82 = t784;
    *(uint8_t*)0x7fff001fec81 = t785;
    *(uint64_t*)0x7fff001fec80 = v9461;

    // 0x140c11737: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t786;
    *(uint8_t*)0x7fff001fec86 = t787;
    *(uint8_t*)0x7fff001fec85 = t788;
    *(uint8_t*)0x7fff001fec84 = t789;
    *(uint8_t*)0x7fff001fec83 = t790;
    *(uint8_t*)0x7fff001fec82 = t791;
    *(uint8_t*)0x7fff001fec81 = t792;
    *(uint64_t*)0x7fff001fec80 = v9525;

    // 0x140c11776: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t793;
    *(uint8_t*)0x7fff001fec86 = t794;
    *(uint8_t*)0x7fff001fec85 = t795;
    *(uint8_t*)0x7fff001fec84 = t796;
    *(uint8_t*)0x7fff001fec83 = t797;
    *(uint8_t*)0x7fff001fec82 = t798;
    *(uint8_t*)0x7fff001fec81 = t799;
    *(uint64_t*)0x7fff001fec80 = v9589;

    // 0x140c117b2: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fec80 = v9653;

    // 0x140c117ee: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t800;
    *(uint8_t*)0x7fff001fec86 = t801;
    *(uint8_t*)0x7fff001fec85 = t802;
    *(uint8_t*)0x7fff001fec84 = t803;
    *(uint8_t*)0x7fff001fec83 = t804;
    *(uint8_t*)0x7fff001fec82 = t805;
    *(uint8_t*)0x7fff001fec81 = t806;
    *(uint64_t*)0x7fff001fec80 = v9717;

    // 0x140c1181c: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v9771;

    // 0x140c1184a: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v9831;

    // 0x140c11878: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v9891;

    // 0x140c118af: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9951;

    // 0x140c118cd: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v9981;

    // 0x140c118fc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10041;

    // 0x140c1192a: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v10101;

    // 0x140c11935: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v10120;

    // 0x140c11958: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v10153;

    // 0x140c11963: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v10172;

    // 0x140c11994: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v10232;

    // 0x140c119c5: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v10292;

    // 0x140c119f9: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x7f;
    *(uint8_t*)0x7fff001fecd6 = 0xaf;
    *(uint8_t*)0x7fff001fecd5 = 0x3e;
    *(uint8_t*)0x7fff001fecd4 = 0x6e;
    *(uint8_t*)0x7fff001fecd3 = 0x70;
    *(uint8_t*)0x7fff001fecd2 = 0xc9;
    *(uint8_t*)0x7fff001fecd1 = 0x2b;
    *(uint64_t*)0x7fff001fecd0 = v10354;

    // 0x140c11a75: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x3a;
    *(uint8_t*)0x7fff001fecbe = 0xcf;
    *(uint8_t*)0x7fff001fecbd = 0xef;
    *(uint8_t*)0x7fff001fecbc = 0x58;
    *(uint8_t*)0x7fff001fecbb = 0xe1;
    *(uint8_t*)0x7fff001fecba = 0x9b;
    *(uint8_t*)0x7fff001fecb9 = 0x2d;
    *(uint64_t*)0x7fff001fecb8 = v10500;

    // 0x140c11ab6: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x49;
    *(uint8_t*)0x7fff001fede6 = 0x3c;
    *(uint8_t*)0x7fff001fede5 = 0x1e;
    *(uint8_t*)0x7fff001fede4 = 0x2b;
    *(uint8_t*)0x7fff001fede3 = 0xd2;
    *(uint8_t*)0x7fff001fede2 = 0x62;
    *(uint8_t*)0x7fff001fede1 = 0x1c;
    *(uint64_t*)0x7fff001fede0 = v8473;

    // 0x140c11b05: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v8382;

    // 0x140c11b1c: cmp edx, 0xaa3e8f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11b29: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11b65: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11b71: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11b81: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11b90: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11bac: mov qword ptr [rdx + r14], r13
    *(uint8_t*)0x7fff001fec87 = t807;
    *(uint8_t*)0x7fff001fec86 = t808;
    *(uint8_t*)0x7fff001fec85 = t809;
    *(uint8_t*)0x7fff001fec84 = t810;
    *(uint8_t*)0x7fff001fec83 = t811;
    *(uint8_t*)0x7fff001fec82 = t812;
    *(uint8_t*)0x7fff001fec81 = t813;
    *(uint64_t*)0x7fff001fec80 = v10895;

    // 0x140c11bd2: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xe3;
    *(uint8_t*)0x7fff001fecb6 = 0xb3;
    *(uint8_t*)0x7fff001fecb5 = 0x6e;
    *(uint8_t*)0x7fff001fecb4 = 0x38;
    *(uint8_t*)0x7fff001fecb3 = 0x35;
    *(uint8_t*)0x7fff001fecb2 = 0xaa;
    *(uint8_t*)0x7fff001fecb1 = 0x3e;
    *(uint64_t*)0x7fff001fecb0 = v10964;

    // 0x140c11c37: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x14;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v11075;

    // 0x140c11c66: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x4e;
    *(uint8_t*)0x7fff001fecce = 0x67;
    *(uint8_t*)0x7fff001feccd = 0xe3;
    *(uint8_t*)0x7fff001feccc = 0xea;
    *(uint8_t*)0x7fff001feccb = 0x1;
    *(uint8_t*)0x7fff001fecca = 0x3e;
    *(uint8_t*)0x7fff001fecc9 = 0x2d;
    *(uint64_t*)0x7fff001fecc8 = v11133;

    // 0x140c11d4d: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x42;
    *(uint8_t*)0x7fff001fedbe = 0x90;
    *(uint8_t*)0x7fff001fedbd = 0x4c;
    *(uint8_t*)0x7fff001fedbc = 0x29;
    *(uint8_t*)0x7fff001fedbb = 0x36;
    *(uint8_t*)0x7fff001fedba = 0xa8;
    *(uint8_t*)0x7fff001fedb9 = 0xb0;
    *(uint64_t*)0x7fff001fedb8 = v11394;

    // 0x140c11da2: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001fec87 = t814;
    *(uint8_t*)0x7fff001fec86 = t815;
    *(uint8_t*)0x7fff001fec85 = t816;
    *(uint8_t*)0x7fff001fec84 = t817;
    *(uint8_t*)0x7fff001fec83 = t818;
    *(uint8_t*)0x7fff001fec82 = t819;
    *(uint8_t*)0x7fff001fec81 = t820;
    *(uint64_t*)0x7fff001fec80 = v11480;

    // 0x140c11dbc: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5b3cec39d2dedf58;

    // 0x140c11df0: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11574;

    // 0x140c11e37: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11664;

    // 0x140c11e59: cmp rax, rcx
    *(bytes<0>*)<sym> = t821;

    // 0x140c11e60: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t822;
    *(uint8_t*)0x7fff001fee2e = t822;

    // 0x140c11e9e: mov qword ptr [rcx + r15], r9
    *(uint8_t*)0x7fff001fec87 = t823;
    *(uint8_t*)0x7fff001fec86 = t824;
    *(uint8_t*)0x7fff001fec85 = t825;
    *(uint8_t*)0x7fff001fec84 = t826;
    *(uint8_t*)0x7fff001fec83 = t827;
    *(uint8_t*)0x7fff001fec82 = t828;
    *(uint8_t*)0x7fff001fec81 = t829;
    *(uint64_t*)0x7fff001fec80 = v11761;

    // 0x140c11eb8: cmp rdi, rax
    *(bytes<0>*)<sym> = t830;

    // 0x140c11ebe: mov dword ptr [rbp - 0x100], edx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = t831;

    // 0x140c11ef8: mov qword ptr [rsi + r15], rcx
    *(uint64_t*)0x7fff001fec80 = v11862;

    // 0x140c11f03: mov eax, r13d
    *(bytes<0>*)<sym> = t832;

    // 0x140c11f1a: cmp r9, rcx
    *(bytes<0>*)<sym> = t833;

    // 0x140c11f20: mov esi, edx
    *(bytes<0>*)<sym> = t834;

    // 0x140c11f22: mov dword ptr [rbp - 0xfc], edx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = t835;
    *(uint32_t*)0x7fff001fed34 = t834;

    // 0x140c11f57: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = t836;
    *(uint8_t*)0x7fff001fecc6 = t837;
    *(uint8_t*)0x7fff001fecc5 = t838;
    *(uint8_t*)0x7fff001fecc4 = t839;
    *(uint8_t*)0x7fff001fecc3 = t840;
    *(uint8_t*)0x7fff001fecc2 = t841;
    *(uint8_t*)0x7fff001fecc1 = t842;
    *(uint64_t*)0x7fff001fecc0 = v11992;

    // 0x140c11f79: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12040;

    // 0x140c12049: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12280;

    // 0x140c1208a: mov qword ptr [rcx + r12], r15
    *(uint64_t*)0x7fff001fec80 = v11860;

    // 0x140c120a5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t843;

    // 0x140c120b8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12402;

    // 0x140c120eb: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t844;
    *(uint8_t*)0x7fff001fed6e = t845;
    *(uint8_t*)0x7fff001fed6d = t846;
    *(uint8_t*)0x7fff001fed6c = t847;
    *(uint8_t*)0x7fff001fed6b = t848;
    *(uint8_t*)0x7fff001fed6a = t849;
    *(uint8_t*)0x7fff001fed69 = t850;
    *(uint64_t*)0x7fff001fed68 = v12473;

    // 0x140c120f5: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v12062;

    // 0x140c12197: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v12671;

    // 0x140c121ae: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3eb9861bd50b1b8f;

    // 0x140c12216: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7a2e02aedd021100;

    // 0x140c1221c: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140c1227c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd89af558243fac7e;

    // 0x140c122c7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x65;
    *(uint8_t*)0x7fff001fed76 = 0x43;
    *(uint8_t*)0x7fff001fed75 = 0x12;
    *(uint8_t*)0x7fff001fed74 = 0xd4;
    *(uint8_t*)0x7fff001fed73 = 0x54;
    *(uint8_t*)0x7fff001fed72 = 0x18;
    *(uint8_t*)0x7fff001fed71 = 0xc;
    *(uint64_t*)0x7fff001fed70 = v13009;

    // 0x140c12320: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t851;
    *(uint8_t*)0x7fff001fed96 = t852;
    *(uint8_t*)0x7fff001fed95 = t853;
    *(uint8_t*)0x7fff001fed94 = t854;
    *(uint8_t*)0x7fff001fed93 = t855;
    *(uint8_t*)0x7fff001fed92 = t856;
    *(uint8_t*)0x7fff001fed91 = t857;
    *(uint64_t*)0x7fff001fed90 = v13130;

    // 0x140c12369: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13223;

    // 0x140c1237e: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13089;

    // 0x140c1238c: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13257;

    // 0x140c12396: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13292;

    // 0x140c123ae: mov eax, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = t834;

    // 0x140c123bc: mov eax, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t831;

    // 0x140c12437: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13472;

    // 0x140c12444: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13496;

    // 0x140c12465: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13526;

    // 0x140c124a1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t858;
    *(uint8_t*)0x7fff001fed3e = t859;
    *(uint8_t*)0x7fff001fed3d = t860;
    *(uint8_t*)0x7fff001fed3c = t861;
    *(uint8_t*)0x7fff001fed3b = t862;
    *(uint8_t*)0x7fff001fed3a = t863;
    *(uint8_t*)0x7fff001fed39 = t864;
    *(uint64_t*)0x7fff001fed38 = v13621;

    // 0x140c124c4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v13665;

    // 0x140c124fd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t865;
    *(uint8_t*)0x7fff001fedae = t866;
    *(uint8_t*)0x7fff001fedad = t867;
    *(uint8_t*)0x7fff001fedac = t868;
    *(uint8_t*)0x7fff001fedab = t869;
    *(uint8_t*)0x7fff001fedaa = t870;
    *(uint8_t*)0x7fff001feda9 = t871;
    *(uint64_t*)0x7fff001feda8 = v13743;

    // 0x140c1250e: mov edx, r8d
    *(bytes<0>*)<sym> = t872;

    // 0x140c12511: and edx, r14d
    *(bytes<0>*)<sym> = t873;

    // 0x140c12514: lea ecx, [r8 + 0x498]
    *(bytes<0>*)<sym> = t874;

    // 0x140c1251b: and ecx, r14d
    *(bytes<0>*)<sym> = t875;

    // 0x140c12525: mov edi, esi
    *(bytes<0>*)<sym> = t876;

    // 0x140c12527: and edi, r14d
    *(bytes<0>*)<sym> = t877;

    // 0x140c1252a: cmp ecx, edx
    *(bytes<0>*)<sym> = t878;

    // 0x140c1252c: adc esi, 0
    *(bytes<0>*)<sym> = t879;

    // 0x140c1254d: and edx, r14d
    *(bytes<0>*)<sym> = t880;

    // 0x140c12557: mov ebx, esi
    *(bytes<0>*)<sym> = t881;

    // 0x140c12559: and ebx, r14d
    *(bytes<0>*)<sym> = t882;

    // 0x140c1255c: cmp edx, edi
    *(bytes<0>*)<sym> = t883;

    // 0x140c1255e: adc esi, 0
    *(bytes<0>*)<sym> = t884;

    // 0x140c12577: and edx, r14d
    *(bytes<0>*)<sym> = t885;

    // 0x140c12581: cmp ebx, edx
    *(bytes<0>*)<sym> = t886;

    // 0x140c12589: movzx edx, dl
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x140c125cd: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13654;

    // 0x140c125d8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t889;
    *(uint8_t*)0x7fff001fedee = t890;
    *(uint8_t*)0x7fff001feded = t891;
    *(uint8_t*)0x7fff001fedec = t892;
    *(uint8_t*)0x7fff001fedeb = t893;
    *(uint8_t*)0x7fff001fedea = t894;
    *(uint8_t*)0x7fff001fede9 = t895;
    *(uint64_t*)0x7fff001fede8 = v14084;

    // 0x140c1263c: or eax, ecx
    *(bytes<0>*)<sym> = t896;

    // 0x140c1263e: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t896;

    // 0x140c12653: and ebx, eax
    *(bytes<0>*)<sym> = t897;

    // 0x140c12673: lea r9d, [rax + rcx]
    *(bytes<0>*)<sym> = t898;

    // 0x140c12677: or eax, ecx
    *(bytes<0>*)<sym> = t898;

    // 0x140c1267c: cmp edi, ebx
    *(bytes<0>*)<sym> = t899;

    // 0x140c12684: cmp r15d, ebx
    *(bytes<0>*)<sym> = t899;

    // 0x140c1268b: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t900;

    // 0x140c1268e: add r9d, r8d
    *(bytes<0>*)<sym> = t901;

    // 0x140c12694: sub r9d, eax
    *(bytes<0>*)<sym> = t902;

    // 0x140c12697: sub r9d, esi
    *(bytes<0>*)<sym> = t903;

    // 0x140c126a4: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t904;
    *(uint8_t*)0x7fff001fee26 = t905;
    *(uint8_t*)0x7fff001fee25 = t906;
    *(uint8_t*)0x7fff001fee24 = t907;
    *(uint8_t*)0x7fff001fee23 = t908;
    *(uint8_t*)0x7fff001fee22 = t909;
    *(uint8_t*)0x7fff001fee21 = t910;
    *(uint64_t*)0x7fff001fee20 = v14360;

    // 0x140c126ad: and ebx, esi
    *(bytes<0>*)<sym> = t911;

    // 0x140c126af: and r11d, esi
    *(bytes<0>*)<sym> = t912;

    // 0x140c126b6: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t913;
    *(uint8_t*)0x7fff001fee16 = t914;
    *(uint8_t*)0x7fff001fee15 = t915;
    *(uint8_t*)0x7fff001fee14 = t916;
    *(uint8_t*)0x7fff001fee13 = t917;
    *(uint8_t*)0x7fff001fee12 = t918;
    *(uint8_t*)0x7fff001fee11 = t919;
    *(uint64_t*)0x7fff001fee10 = v14396;

    // 0x140c126c3: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140c126c6: lea edi, [r14 + r13]
    *(bytes<0>*)<sym> = t920;

    // 0x140c126ca: or r13d, r14d
    *(bytes<0>*)<sym> = t920;

    // 0x140c126d0: cmp edx, ebx
    *(bytes<0>*)<sym> = t921;

    // 0x140c126ee: mov qword ptr [rdx + rsi], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v14469;

    // 0x140c126f2: mov dword ptr [rbp - 0xd0], r8d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = t922;

    // 0x140c126f9: add ecx, r8d
    *(bytes<0>*)<sym> = t923;

    // 0x140c126fe: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t924;

    // 0x140c12708: mov edx, esi
    *(bytes<0>*)<sym> = t925;

    // 0x140c1270a: and edx, r8d
    *(bytes<0>*)<sym> = t926;

    // 0x140c1270d: or edx, r14d
    *(bytes<0>*)<sym> = t927;

    // 0x140c12713: cmp r11d, ebx
    *(bytes<0>*)<sym> = t928;

    // 0x140c1271a: mov r8d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t900;

    // 0x140c1271e: add eax, r8d
    *(bytes<0>*)<sym> = t929;

    // 0x140c12721: neg eax
    *(bytes<0>*)<sym> = t930;

    // 0x140c12726: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t931;

    // 0x140c12740: mov ebx, r9d
    *(bytes<0>*)<sym> = t932;

    // 0x140c12743: and ebx, r8d
    *(bytes<0>*)<sym> = t933;

    // 0x140c12746: or ebx, r15d
    *(bytes<0>*)<sym> = t934;

    // 0x140c12749: add edi, edx
    *(bytes<0>*)<sym> = t935;

    // 0x140c12754: and r8d, r11d
    *(bytes<0>*)<sym> = t936;

    // 0x140c12757: sub edi, r13d
    *(bytes<0>*)<sym> = t937;

    // 0x140c1275a: sub edi, ebx
    *(bytes<0>*)<sym> = t938;

    // 0x140c1275c: and r11d, edi
    *(bytes<0>*)<sym> = t939;

    // 0x140c12778: mov ecx, eax
    *(bytes<0>*)<sym> = t940;

    // 0x140c12782: cmp dword ptr [rbp - 0x80], r8d
    *(bytes<0>*)<sym> = t941;

    // 0x140c1279b: movups xmmword ptr [rcx + r12], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x55;
    *(uint8_t*)0x7fff001fec86 = 0xf7;
    *(uint8_t*)0x7fff001fec85 = 0x23;
    *(uint8_t*)0x7fff001fec84 = 0x14;
    *(uint8_t*)0x7fff001fec83 = 0x41;
    *(uint8_t*)0x7fff001fec82 = 0xa1;
    *(uint8_t*)0x7fff001fec81 = 0xb2;
    *(uint128_t*)0x7fff001fec80 = 0x55f7231441a1b22a;

    // 0x140c127aa: add edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t942;

    // 0x140c127ad: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t943;

    // 0x140c127be: cmp r11d, r8d
    *(bytes<0>*)<sym> = t944;

    // 0x140c127da: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t945;
    *(uint8_t*)0x7fff001fee16 = t946;
    *(uint8_t*)0x7fff001fee15 = t947;
    *(uint8_t*)0x7fff001fee14 = t948;
    *(uint8_t*)0x7fff001fee13 = t949;
    *(uint8_t*)0x7fff001fee12 = t950;
    *(uint8_t*)0x7fff001fee11 = t951;
    *(uint64_t*)0x7fff001fee10 = v14820;

    // 0x140c127e5: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t945;
    *(uint8_t*)0x7fff001fee46 = t946;
    *(uint8_t*)0x7fff001fee45 = t947;
    *(uint8_t*)0x7fff001fee44 = t948;
    *(uint8_t*)0x7fff001fee43 = t949;
    *(uint8_t*)0x7fff001fee42 = t950;
    *(uint8_t*)0x7fff001fee41 = t951;
    *(uint64_t*)0x7fff001fee40 = v14820;

    // 0x140c127f0: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v14846;

    // 0x140c127fc: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v14859;

    // 0x140c12808: mov qword ptr [r12 + 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v14872;

    // 0x140c12814: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t952;
    *(uint8_t*)0x7fff001fee76 = t953;
    *(uint8_t*)0x7fff001fee75 = t954;
    *(uint8_t*)0x7fff001fee74 = t955;
    *(uint8_t*)0x7fff001fee73 = t956;
    *(uint8_t*)0x7fff001fee72 = t957;
    *(uint8_t*)0x7fff001fee71 = t958;
    *(uint64_t*)0x7fff001fee70 = v14885;

    // 0x140c12820: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v14898;

    // 0x140c1282c: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t959;
    *(uint8_t*)0x7fff001fee96 = t960;
    *(uint8_t*)0x7fff001fee95 = t961;
    *(uint8_t*)0x7fff001fee94 = t962;
    *(uint8_t*)0x7fff001fee93 = t963;
    *(uint8_t*)0x7fff001fee92 = t964;
    *(uint8_t*)0x7fff001fee91 = t965;
    *(uint64_t*)0x7fff001fee90 = v14911;

    // 0x140c12835: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t966;
    *(uint8_t*)0x7fff001feece = t967;
    *(uint8_t*)0x7fff001feecd = t968;
    *(uint8_t*)0x7fff001feecc = t969;
    *(uint8_t*)0x7fff001feecb = t970;
    *(uint8_t*)0x7fff001feeca = t971;
    *(uint8_t*)0x7fff001feec9 = t972;
    *(uint64_t*)0x7fff001feec8 = v14924;

    // 0x140c1283d: mov qword ptr [r12 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v14178;

    // 0x140c1284f: add ebx, r13d
    *(bytes<0>*)<sym> = t973;

    // 0x140c12852: neg ebx
    *(bytes<0>*)<sym> = t974;

    // 0x140c12854: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t975;

    // 0x140c12864: movzx eax, dl
    *(bytes<0>*)<sym> = t976;
    *(bytes<0>*)<sym> = t977;

    // 0x140c12892: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15051;

    // 0x140c128a8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15086;

    // 0x140c128bd: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v15119;

    // 0x140c128ce: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t978;
    *(uint8_t*)0x7fff001fee26 = t979;
    *(uint8_t*)0x7fff001fee25 = t980;
    *(uint8_t*)0x7fff001fee24 = t981;
    *(uint8_t*)0x7fff001fee23 = t982;
    *(uint8_t*)0x7fff001fee22 = t983;
    *(uint8_t*)0x7fff001fee21 = t984;
    *(uint64_t*)0x7fff001fee20 = v15028;

    // 0x140c128dc: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t985;
    *(uint8_t*)0x7fff001fef2e = t986;
    *(uint8_t*)0x7fff001fef2d = t987;
    *(uint8_t*)0x7fff001fef2c = t988;
    *(uint8_t*)0x7fff001fef2b = t989;
    *(uint8_t*)0x7fff001fef2a = t990;
    *(uint8_t*)0x7fff001fef29 = t991;
    *(uint64_t*)0x7fff001fef28 = v15173;

    // 0x140c1298b: mov edi, eax
    *(bytes<0>*)<sym> = t992;

    // 0x140c129b2: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v15425;

    // 0x140c129d2: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t993;
    *(uint8_t*)0x7fff001fef3e = t994;
    *(uint8_t*)0x7fff001fef3d = t995;
    *(uint8_t*)0x7fff001fef3c = t996;
    *(uint8_t*)0x7fff001fef3b = t997;
    *(uint8_t*)0x7fff001fef3a = t998;
    *(uint8_t*)0x7fff001fef39 = t999;
    *(uint64_t*)0x7fff001fef38 = v15460;

    // 0x140c12a33: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15549;

    // 0x140c12ab1: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1000;
    *(uint8_t*)0x7fff001fef66 = t1001;
    *(uint8_t*)0x7fff001fef65 = t1002;
    *(uint8_t*)0x7fff001fef64 = t1003;
    *(uint8_t*)0x7fff001fef63 = t1004;
    *(uint8_t*)0x7fff001fef62 = t1005;
    *(uint8_t*)0x7fff001fef61 = t1006;
    *(uint64_t*)0x7fff001fef60 = v15667;

    // 0x140c12ad1: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1007;
    *(uint8_t*)0x7fff001fef96 = t1008;
    *(uint8_t*)0x7fff001fef95 = t1009;
    *(uint8_t*)0x7fff001fef94 = t1010;
    *(uint8_t*)0x7fff001fef93 = t1011;
    *(uint8_t*)0x7fff001fef92 = t1012;
    *(uint8_t*)0x7fff001fef91 = t1013;
    *(uint64_t*)0x7fff001fef90 = v15704;

    // 0x140c12b05: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1014;
    *(uint8_t*)0x7fff001fef9e = t1015;
    *(uint8_t*)0x7fff001fef9d = t1016;
    *(uint8_t*)0x7fff001fef9c = t1017;
    *(uint8_t*)0x7fff001fef9b = t1018;
    *(uint8_t*)0x7fff001fef9a = t1019;
    *(uint8_t*)0x7fff001fef99 = t1020;
    *(uint64_t*)0x7fff001fef98 = v15776;

    // 0x140c12b26: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15817;

    // 0x140c12b90: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1021;
    *(uint8_t*)0x7fff001fefde = t1022;
    *(uint8_t*)0x7fff001fefdd = t1023;
    *(uint8_t*)0x7fff001fefdc = t1024;
    *(uint8_t*)0x7fff001fefdb = t1025;
    *(uint8_t*)0x7fff001fefda = t1026;
    *(uint8_t*)0x7fff001fefd9 = t1027;
    *(uint64_t*)0x7fff001fefd8 = v15956;

    // 0x140c12bda: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1028;
    *(uint8_t*)0x7fff001fefe6 = t1029;
    *(uint8_t*)0x7fff001fefe5 = t1030;
    *(uint8_t*)0x7fff001fefe4 = t1031;
    *(uint8_t*)0x7fff001fefe3 = t1032;
    *(uint8_t*)0x7fff001fefe2 = t1033;
    *(uint8_t*)0x7fff001fefe1 = t1034;
    *(uint64_t*)0x7fff001fefe0 = v16036;

    // 0x140c12c15: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t1035;
    *(uint8_t*)0x7fff001fefee = t1036;
    *(uint8_t*)0x7fff001fefed = t1037;
    *(uint8_t*)0x7fff001fefec = t1038;
    *(uint8_t*)0x7fff001fefeb = t1039;
    *(uint8_t*)0x7fff001fefea = t1040;
    *(uint8_t*)0x7fff001fefe9 = t1041;
    *(uint64_t*)0x7fff001fefe8 = v16089;

    // 0x14041e975: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x14041e97a;

    // 0x14041e982: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x14041e986;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1042;
    *(uint8_t*)0x7fff001feff6 = t1043;
    *(uint8_t*)0x7fff001feff5 = t1044;
    *(uint8_t*)0x7fff001feff4 = t1045;
    *(uint8_t*)0x7fff001feff3 = t1046;
    *(uint8_t*)0x7fff001feff2 = t1047;
    *(uint8_t*)0x7fff001feff1 = t1048;
    *(uint64_t*)0x7fff001feff0 = v16256;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1049;
    *(uint8_t*)0x7fff001fefee = t1050;
    *(uint8_t*)0x7fff001fefed = t1051;
    *(uint8_t*)0x7fff001fefec = t1052;
    *(uint8_t*)0x7fff001fefeb = t1053;
    *(uint8_t*)0x7fff001fefea = t1054;
    *(uint8_t*)0x7fff001fefe9 = t1055;
    *(uint64_t*)0x7fff001fefe8 = v16264;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1056;
    *(uint8_t*)0x7fff001fefe6 = t1057;
    *(uint8_t*)0x7fff001fefe5 = t1058;
    *(uint8_t*)0x7fff001fefe4 = t1059;
    *(uint8_t*)0x7fff001fefe3 = t1060;
    *(uint8_t*)0x7fff001fefe2 = t1061;
    *(uint8_t*)0x7fff001fefe1 = t1062;
    *(uint64_t*)0x7fff001fefe0 = v16296;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1063;
    *(uint8_t*)0x7fff001fefde = t1064;
    *(uint8_t*)0x7fff001fefdd = t1065;
    *(uint8_t*)0x7fff001fefdc = t1066;
    *(uint8_t*)0x7fff001fefdb = t1067;
    *(uint8_t*)0x7fff001fefda = t1068;
    *(uint8_t*)0x7fff001fefd9 = t1069;
    *(uint64_t*)0x7fff001fefd8 = v16294;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;
```
