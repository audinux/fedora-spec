# Status: active
# Tag: Tool
# Type: Driver
# Category: Tool
# Kernel major version
%global kmaj  7
# Kernel minor version
%global kmin  3
# Kernel patch version
%global kpat  9
# RT patch version
%global krt   1
# package version
%global krel  20

%global kver  %{kmaj}.%{kmin}.%{kpat}
%global fcver %{dist}.%{_arch}

Name: kernel-lqx-mao
Summary: The Linux Liquorix Real Time Kernel
Version: %{kver}.lqx%{krt}
Release: %{krel}%{?dist}
License: GPL-2.0-only
URL: https://liquorix.net/
ExclusiveArch: x86_64 

Vendor:       Audinux
Distribution: Audinux

Source0: https://cdn.kernel.org/pub/linux/kernel/v%{kmaj}.x/linux-%{kmaj}.%{kmin}.tar.gz
Source1: https://github.com/damentz/liquorix-package/raw/%{kmaj}.%{kmin}/master/linux-liquorix/debian/config/kernelarch-x86/config-arch-64
Patch0: https://github.com/zen-kernel/zen-kernel/releases/download/v%{kmaj}.%{kmin}.%{kpat}-lqx%{krt}/v%{kmaj}.%{kmin}.%{kpat}-lqx%{krt}.patch.xz

%if 0%{?fedora} > 40 && 0%{?fedora} < 45
# openssl-devel-engine existed only in OpenSSL 3.x (Fedora 41-44)
BuildRequires: openssl-devel-engine
%else
BuildRequires: openssl-devel
%endif
BuildRequires: openssl
BuildRequires: kmod
BuildRequires: patch
BuildRequires: bash
BuildRequires: tar
BuildRequires: bzip2
BuildRequires: xz
BuildRequires: findutils
BuildRequires: gzip
BuildRequires: zlib-devel
BuildRequires: m4
BuildRequires: perl-interpreter
BuildRequires: perl-Carp
BuildRequires: perl-devel
BuildRequires: perl-generators
BuildRequires: make
BuildRequires: diffutils
BuildRequires: gawk
BuildRequires: gcc
BuildRequires: binutils
BuildRequires: redhat-rpm-config
BuildRequires: bison
BuildRequires: flex
BuildRequires: net-tools
BuildRequires: hostname
BuildRequires: bc
BuildRequires: elfutils-devel
BuildRequires: rpm-build
BuildRequires: rpm
BuildRequires: elfutils
BuildRequires: elfutils-libelf-devel
BuildRequires: rsync
BuildRequires: dwarves
BuildRequires: rust
BuildRequires: rust-src
BuildRequires: rustfmt
BuildRequires: bindgen
BuildRequires: clippy

Provides: kernel = %{version}
Provides: kernel-lqx-mao = %{version}
Provides: kernel-uname-r = %{kver}-lqx%{krt}.%{krel}%{fcver}

%global __spec_install_post /usr/lib/rpm/brp-compress || :
%global debug_package %{nil}

%description
The Linux Real Time Kernel, the operating system core itself

%package headers
Summary: Header files for the Linux real time kernel for use by glibc

%description headers
Kernel-headers includes the C header files that specify the interface
between the Linux kernel and userspace libraries and programs.  The
header files define structures and constants that are needed for
building most standard programs and are also needed for rebuilding the
glibc package.

%package devel
Summary: Development package for building real time kernel modules to match the %{version} kernel
AutoReqProv: no
# For NVidia driver build
Provides: kernel-devel-uname-r = %{kver}-lqx%{krt}.%{krel}%{fcver}

%description devel
This package provides real time kernel headers and makefiles sufficient to build modules
against the %{version} kernel package.

%prep
%autosetup -p1 -n linux-%{kmaj}.%{kmin}

cp %{SOURCE1} .config

# Activate some missing SELINUX options
cat <<EOF >.config-fragment
CONFIG_DEFAULT_SECURITY_SELINUX=y
CONFIG_LSM="lockdown,yama,integrity,selinux,bpf,landlock"
EOF

scripts/kconfig/merge_config.sh .config .config-fragment

make olddefconfig

sed -i -e "s/EXTRAVERSION =.*/EXTRAVERSION = -lqx%{krt}.%{krel}%{fcver}/g" Makefile
sed -i -e "s/SUBLEVEL = 0/SUBLEVEL = %{kpat}/g" Makefile

%build

%{make_build}

%install

KBUILD_IMAGE=$(make image_name)

mkdir -p %{buildroot}/boot %{buildroot}/lib/modules

make %{?_smp_mflags} INSTALL_MOD_PATH=%{buildroot} KBUILD_SRC= mod-fw= INSTALL_MOD_STRIP=1 CONFIG_MODULE_COMPRESS=1 CONFIG_MODULE_COMPRESS_XZ=1 modules_install

# We estimate the size of the initramfs because rpm needs to take this size
# into consideration when performing disk space calculations. (See bz #530778)
dd if=/dev/zero of=%{buildroot}/boot/initramfs-%{kver}-lqx%{krt}.%{krel}%{fcver}.img bs=1M count=20

cp $KBUILD_IMAGE %{buildroot}/boot/vmlinuz-%{kver}-lqx%{krt}.%{krel}%{fcver}
chmod a+x %{buildroot}/boot/vmlinuz-%{kver}-lqx%{krt}.%{krel}%{fcver}

make %{?_smp_mflags} INSTALL_HDR_PATH=%{buildroot}/usr KBUILD_SRC= headers_install
cp System.map %{buildroot}/boot/System.map-%{kver}-lqx%{krt}.%{krel}%{fcver}
cp .config    %{buildroot}/boot/config-%{kver}-lqx%{krt}.%{krel}%{fcver}

cp %{buildroot}/boot/vmlinuz-%{kver}-lqx%{krt}.%{krel}%{fcver} %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/vmlinuz

rm -f %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/build
rm -f %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/source

mkdir -p %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/build
(cd %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver} ; ln -s build source)

# dirs for additional modules per module-init-tools, kbuild/modules.txt
mkdir -p %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/extra
mkdir -p %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/internal
mkdir -p %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/updates

# CONFIG_KERNEL_HEADER_TEST generates some extra files in the process of
# testing so just delete
find . -name "*.h.s" -delete

# first copy everything
cp --parents $(find -type f \( -name "Makefile*" -o -name "Kconfig*" \)) %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/build
cp Module.symvers %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/build
cp System.map %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/build
if [ -s Module.markers ]; then
  cp Module.markers %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/build
fi

# Move the devel headers out of the root file system

DevelDir=/usr/src/kernels/%{kver}-lqx%{krt}.%{krel}%{fcver}

mkdir -p %{buildroot}/usr/src/kernels/%{kver}-lqx%{krt}.%{krel}%{fcver}
mv %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/build %{buildroot}/$DevelDir

# This is going to create a broken link during the build, but we don't use
# it after this point.  We need the link to actually point to something
# when kernel-devel is installed, and a relative link doesn't work across
# the F17 UsrMove feature.

ln -sf $DevelDir %{buildroot}/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/build

# prune junk from kernel-devel

find %{buildroot}/usr/src/kernels -name ".*.cmd" -delete

EXCLUDES="--exclude SCCS --exclude BitKeeper --exclude .svn --exclude CVS --exclude .pc --exclude .hg --exclude .git --exclude .tmp_versions --exclude=*vmlinux* --exclude=*.o --exclude=*.ko --exclude=*.ko.xz --exclude=*.cmd --exclude=Documentation --exclude=firmware --exclude .config.old --exclude .missing-syscalls.d"
tar $EXCLUDES -cf- . | (cd %{buildroot}/usr/src/kernels/%{kver}-lqx%{krt}.%{krel}%{fcver}; tar xvf -)

%post
# Create the initramfs file; kernel-install also updates the bootloader (BLS)
/bin/kernel-install add %{kver}-lqx%{krt}.%{krel}%{fcver} /lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/vmlinuz

%preun
# $1=0: full removal; $1=1: upgrade (new RPM release, same kernel version)
# Only remove when fully uninstalling to avoid wiping the just-installed initramfs
if [ "$1" = "0" ]; then
    /bin/kernel-install remove %{kver}-lqx%{krt}.%{krel}%{fcver} /lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}/vmlinuz
fi

%files
/lib/modules/%{kver}-lqx%{krt}.%{krel}%{fcver}
/boot/vmlinuz-%{kver}-lqx%{krt}.%{krel}%{fcver}
/boot/System.map-%{kver}-lqx%{krt}.%{krel}%{fcver}
/boot/config-%{kver}-lqx%{krt}.%{krel}%{fcver}
%ghost /boot/initramfs-%{kver}-lqx%{krt}.%{krel}%{fcver}.img

%files headers
/usr/include

%files devel
/usr/src/kernels/%{kver}-lqx%{krt}.%{krel}%{fcver}

%changelog
* Fri Dec 18 2026 Yann Collette <ycollette.nospam@free.fr> - 7.3.9-lqx1-20
- update to 7.3.9-lqx1-20

* Sat Oct 03 2026 Yann Collette <ycollette.nospam@free.fr> - 7.2.8-lqx1-20
- update to 7.2.8-lqx1-20

* Wed Aug 26 2026 Yann Collette <ycollette.nospam@free.fr> - 7.1.9-lqx1-20
- fix invalid version string: use '.' instead of '-' before %%{krel}

* Wed Aug 26 2026 Yann Collette <ycollette.nospam@free.fr> - 7.1.9-lqx1-19
- embed RPM release (%{krel}) in EXTRAVERSION and all module/boot paths so
  each RPM release installs to its own unique /lib/modules/ path

* Tue Aug 25 2026 Yann Collette <ycollette.nospam@free.fr> - 7.1.9-lqx1-18
- update to 7.1.9-lqx1-18 - add a missing provides

* Mon Aug 24 2026 Yann Collette <ycollette.nospam@free.fr> - 7.1.9-lqx1-17
- update to 7.1.9-lqx1-17 - vanilla Liquorix kernel

* Mon Aug 24 2026 Yann Collette <ycollette.nospam@free.fr> - 7.1.7-lqx1-17
- update to 7.1.7-lqx1-17 - add a missing provides

* Mon Aug 10 2026 Yann Collette <ycollette.nospam@free.fr> - 7.1.7-lqx1-16
- update to 7.1.7-lqx1-16 - vanilla Liquorix kernel

* Mon Aug 10 2026 Yann Collette <ycollette.nospam@free.fr> - 6.19.14-lqx1-16
- fix kernel-install on RPM-release-only upgrades: replace postun with preun
  guarded by $1=0 so kernel-install remove is skipped during upgrades

* Mon Aug 10 2026 Yann Collette <ycollette.nospam@free.fr> - 6.19.14-lqx1-15
- modernize spec: define→global, GPL→SPDX, make olddefconfig, {make_build},
  remove ia64 dead code, drop grub2-mkconfig, fix find quoting and parentheses,
  explicit files instead of /boot/*

* Fri May 08 2026 Yann Collette <ycollette.nospam@free.fr> - 6.19.14-lqx1-14
- update to 6.19.14-lqx1-14 - vanilla Liquorix kernel

* Wed Mar 11 2026 Yann Collette <ycollette.nospam@free.fr> - 6.18.16-lqx1-14
- update to 6.18.16-lqx1-14 - vanilla Liquorix kernel

* Wed Dec 10 2025 Yann Collette <ycollette.nospam@free.fr> - 6.17.11-lqx1-14
- update to 6.17.11-lqx1-14 - vanilla Liquorix kernel

* Sun Oct 12 2025 Yann Collette <ycollette.nospam@free.fr> - 6.16.10-lqx1-14
- update to 6.16.10-lqx1-14 - vanilla Liquorix kernel

* Thu May 08 2025 Yann Collette <ycollette.nospam@free.fr> - 6.14.5-lqx1-14
- update to 6.14.5-lqx1-14 - vanilla Liquorix kernel

* Wed Nov 27 2024 Yann Collette <ycollette.nospam@free.fr> - 6.11.10-lqx1-14
- update to 6.11.10-lqx1-14 - vanilla Liquorix kernel

* Fri Oct 11 2024 Yann Collette <ycollette.nospam@free.fr> - 6.10.12-lqx1-14
- update to 6.10.12-lqx1-14 - vanilla Liquorix kernel

* Fri Jul 19 2024 Yann Collette <ycollette.nospam@free.fr> - 6.9.9-lqx1-14
- update to 6.9.9-lqx1-14 - vanilla Liquorix kernel

* Fri May 03 2024 Yann Collette <ycollette.nospam@free.fr> - 6.8.9-lqx1-14
- update to 6.8.9-lqx1-14 - vanilla Liquorix kernel

* Fri Feb 23 2024 Yann Collette <ycollette.nospam@free.fr> - 6.7.6-lqx1-14
- update to 6.7.6-lqx1-14 - vanilla Liquorix kernel

* Fri Jan 19 2024 Yann Collette <ycollette.nospam@free.fr> - 6.6.11-lqx1-14
- update to 6.6.11-lqx1-14 - vanilla Liquorix kernel

* Wed Jan 17 2024 Yann Collette <ycollette.nospam@free.fr> - 6.6.9-lqx1-14
- update to 6.6.9-lqx1-14 - add a missing SELINUX option

* Tue Jan 16 2024 Yann Collette <ycollette.nospam@free.fr> - 6.6.9-lqx1-13
- update to 6.6.9-lqx1-13 - add a missing SELINUX option

* Mon Jan 01 2024 Yann Collette <ycollette.nospam@free.fr> - 6.6.9-lqx1-12
- update to 6.6.9-lqx1-12 - vanilla Liquorix kernel

* Thu Nov 09 2023 Yann Collette <ycollette.nospam@free.fr> - 6.5.11-lqx1-12
- update to 6.5.11-lqx1-12 - vanilla Liquorix kernel

* Wed Oct 04 2023 Yann Collette <ycollette.nospam@free.fr> - 6.5.5-lqx1-12
- update to 6.5.5-lqx1-12 - vanilla Liquorix kernel

* Wed Aug 02 2023 Yann Collette <ycollette.nospam@free.fr> - 6.4.7-lqx1-12
- update to 6.4.7-lqx1-12 - vanilla Liquorix kernel

* Mon May 01 2023 Yann Collette <ycollette.nospam@free.fr> - 6.2.13-lqx1-12
- update to 6.2.13-lqx1-12 - vanilla Liquorix kernel

* Tue Mar 07 2023 Yann Collette <ycollette.nospam@free.fr> - 6.1.14-lqx1-12
- update to 6.1.14-lqx1-12 - vanilla Liquorix kernel

* Mon Feb 13 2023 Yann Collette <ycollette.nospam@free.fr> - 6.1.11-lqx1-12
- update to 6.1.11-lqx1-12 - vanilla Liquorix kernel

* Sat Dec 10 2022 Yann Collette <ycollette.nospam@free.fr> - 6.0.12-lqx1-12
- update to 6.0.12-lqx1-12 - vanilla Liquorix kernel

* Tue Nov 22 2022 Yann Collette <ycollette.nospam@free.fr> - 6.0.9-lqx1-12
- update to 6.0.9-lqx1-12 - vanilla Liquorix kernel

* Thu Nov 10 2022 Yann Collette <ycollette.nospam@free.fr> - 6.0.7-lqx1-12
- update to 6.0.7-lqx1-12 - vanilla Liquorix kernel

* Wed Nov 09 2022 Yann Collette <ycollette.nospam@free.fr> - 6.0.7-lqx1-11
- update to 6.0.7-lqx1-11 - vanilla Liquorix kernel
