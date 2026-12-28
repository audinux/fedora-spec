# Status: active
# Tag: Jack
# Type: Standalone, Plugin, VST3, CLAP
# Category: Audio, Tool
# Screenshot: luma.png

Name: luma
Version: 0.3.0
Release: 2%{?dist}
Summary: A minimal LV2 host for Linux that runs LV2 plugins with X11 user interfaces using JACK for audio
License: GPL-2.0-or-later
URL: https://github.com/brummer10/luma
ExclusiveArch: x86_64

Vendor:       Audinux
Distribution: Audinux

# ./brummer10-source.sh <project> <tag>
# ./brummer10-source.sh luma v0.3.0

Source0: luma.tar.gz
Source1: brummer10-source.sh

BuildRequires: gcc gcc-c++
BuildRequires: make
BuildRequires: cairo-devel
BuildRequires: libX11-devel
BuildRequires: gtk2-devel
BuildRequires: lilv-devel
BuildRequires: pkgconfig(jack)

Requires: license-%{name}

%description
Luma is a lightweight, multi-instance LV2 host for Linux designed for clarity, correctness, and debugging.
It supports real-world LV2 plugins including X11 and GTK2 user interfaces, advanced LV2 extensions such
as data-access, and a fully functional terminal-based NO-GUI mode.
Luma is intentionally compact, readable, and suitable as both:
- a minimal plugin launcher
- a reference LV2 host implementation
- a development and debugging tool
- a headless LV2 runner
- a testbed for LV2 UI and Atom interaction

%package -n license-%{name}
Summary: License and documentation for %{name}
License: GPL-2.0-or-later

%description -n license-%{name}
License and documentation for %{name}

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: GPL-2.0-or-later
Requires: license-%{name}

%description -n vst3-%{name}
VST3 version of %{name}

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: GPL-2.0-or-later
Requires: license-%{name}

%description -n clap-%{name}
CLAP version of %{name}

%prep
%autosetup -n luma

%build

%set_build_flags
export CFLAGS="-fPIC $CFLAGS"
export CXXFLAGS="-fPIC $CXXFLAGS"

%make_build STRIP=true

%install

install -m 755 -d %{buildroot}%{_bindir}/
install -m 755 bin/luma %{buildroot}%{_bindir}/

install -m 755 -d %{buildroot}%{_libdir}/vst3/
cp -ra bin/Luma.vst3 %{buildroot}/%{_libdir}/vst3/

install -m 755 -d %{buildroot}%{_libdir}/clap/
install -m 644 bin/Luma.clap %{buildroot}%{_libdir}/clap/

%files
%{_bindir}/*

%files -n license-%{name}
%doc ReadMe.md

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.0-2
- update to 0.3.0-2

* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-2
- update to 0.2.0-2

* Tue Dec 08 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.0-2
- update to 0.1.0-2

* Sat Mar 07 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-2
- update to 0.0.1-2

* Wed Feb 25 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-1
- Initial build
