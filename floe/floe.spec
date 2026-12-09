# Status: active
# Tag: Synthesizer
# Type: Plugin, VST3, CLAP
# Category: Audio, Synthesizer

%global debug_package %{nil}
%global zig_version 0.14.0

Name: floe
Version: 2.0.9
Release: 2%{?dist}
Summary: Sample library platform with a simple, powerful interface
License: GPL-3.0-or-later
URL: https://github.com/floe-audio/Floe
ExclusiveArch: x86_64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/floe-audio/Floe/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1: https://ziglang.org/download/%{zig_version}/zig-linux-x86_64-%{zig_version}.tar.xz

BuildRequires: gcc gcc-c++
BuildRequires: wget
BuildRequires: git
BuildRequires: llvm-devel
BuildRequires: xcb-util-wm-devel
BuildRequires: libXcursor-devel
BuildRequires: mesa-libGL-devel
BuildRequires: libX11-devel
BuildRequires: libXext-devel
BuildRequires: libcurl-devel
BuildRequires: openssl-devel
BuildRequires: vulkan-loader-devel
BuildRequires: pkgconfig(jack)
BuildRequires: alsa-lib-devel

%description
Streamlined sample-based instrument platform
Floe is a CLAP, VST3 and AU plugin for Windows, macOS, and Linux.
It loads and plays sample libraries in the Floe format.

%package -n license-%{name}
Summary: License and documentation for %{name}
License: GPL-3.0-or-later

%description -n license-%{name}
License and documentation for %{name}

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n vst3-%{name}
VST3 version of %{name}

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n clap-%{name}
CLAP version of %{name}

%prep
%autosetup -n Floe-%{version}

tar xvfJ %{SOURCE1}
mv zig-linux-%{_arch}-%{zig_version} zig-bin

git config --global user.email "yc@example.com"
git config --global user.name "Yann Collette"

git init .
git add .
git commit -m "init"

%build

%set_build_flags

zig-bin/zig build install -Dbuild-mode=production

%install

install -m 755 -d %{buildroot}/%{_libdir}/vst3/
install -m 755 -d %{buildroot}/%{_libdir}/clap/
cp -vfr zig-out/.vst3/* %{buildroot}/%{_libdir}/vst3/
cp -vfr zig-out/.clap/* %{buildroot}/%{_libdir}/clap/

%files -n license-%{name}
%doc readme.md 
%license LICENSES/*

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Tue Dec 08 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.9-2
- update to 2.0.9-2

* Sat Nov 28 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.8-2
- update to 2.0.8-2

* Wed Nov 25 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.7-2
- update to 2.0.7-2

* Wed Nov 25 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.6-2
- update to 2.0.6-2

* Sun Nov 08 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.5-2
- update to 2.0.5-2

* Tue Oct 20 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.4-2
- update to 2.0.4-2

* Tue Sep 01 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.3-2
- update to 2.0.3-2

* Mon Jul 27 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.2-2
- update to 2.0.2-2

* Tue Jan 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.2-2
- update to 1.1.2-2

* Tue Jan 13 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.1-2
- update to 1.1.1-2 - fix package

* Mon Jan 12 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.1-1
- Initial spec file
