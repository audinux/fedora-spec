# Status: active
# Tag: MIDI, Jack
# Type: Standalone, Plugin, VST, DSSI
# Category: Synthesizer

Summary: Software Synthesizer
Name: amsynth-mao
Version: 2.0.1
Release: 1%{?dist}
License: GPL-2.0-or-later
URL: https://github.com/amsynth/amsynth
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

# Usage: ./amsynth-source.sh <TAG>
#        ./amsynth-source.sh release-2.0.1

Source0: amsynth.tar.gz
Source1: amsynth-source.sh

BuildRequires: gcc gcc-c++
BuildRequires: autoconf-archive
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: libtool
BuildRequires: pandoc
BuildRequires: intltool
BuildRequires: alsa-lib-devel
BuildRequires: gtkmm24-devel
BuildRequires: pkgconfig(jack)
BuildRequires: libsndfile-devel
BuildRequires: dssi-devel
BuildRequires: liblo-devel
BuildRequires: lv2-devel
BuildRequires: gettext-devel
BuildRequires: desktop-file-utils
BuildRequires: libappstream-glib

# This package is intentionally named amsynth-mao (instead of amsynth) so it
# never shadows/conflicts with Fedora's own amsynth/amsynth-data/lv2-amsynth-plugin
# packages during a normal `dnf upgrade` (see audinux/fedora-spec#100).
Requires: license-amsynth-mao
Conflicts: amsynth
Conflicts: amsynth-data
Conflicts: lv2-amsynth-plugin

%description
amSynth is a software synthesizer, taking inspiration from the
original synths and latest digital ones, while keeping an intuitive
interface.

%package -n license-amsynth-mao
Summary: License and documentations for %{name}

%description -n license-amsynth-mao
License and documentations for %{name}

%package -n lv2-amsynth-mao
Summary: amsynth lv2 plugin
Requires: license-amsynth-mao
Conflicts: lv2-amsynth-plugin

%description -n lv2-amsynth-mao
Amsynth LV2 plugin

%package -n vst-amsynth-mao
Summary: amsynth vst plugin
Requires: license-amsynth-mao
Conflicts: vst-amsynth-plugin

%description -n vst-amsynth-mao
Amsynth VST plugin

%package -n dssi-amsynth-mao
Summary: amsynth DSSI plugin
Requires: license-amsynth-mao
Conflicts: dssi-amsynth-plugin

%description -n dssi-amsynth-mao
Amsynth DSSI plugin

%prep
%autosetup -n amsynth

%build

autoreconf --install --force
intltoolize

%configure --with-nsm --with-jack
%make_build

%install

%make_install

desktop-file-install                         \
  --add-category="Audio;AudioVideo"	     \
  --delete-original                          \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/amsynth.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/amsynth.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/appdata/amsynth.appdata.xml

%files
%{_bindir}/amsynth
%dir %{_datadir}/amsynth/
%{_datadir}/appdata/amsynth.appdata.xml
%{_datadir}/applications/*amsynth.desktop
%{_datadir}/icons/hicolor/48x48/apps/amsynth.png
%{_datadir}/icons/hicolor/scalable/apps/amsynth.svg
%{_datadir}/locale/*
%{_mandir}/*
%{_datadir}/amsynth/banks/*
%{_datadir}/amsynth/skins/*

%files -n license-amsynth-mao
%doc AUTHORS CHANGELOG.md README.md CONTRIBUTING.md
%license COPYING

%files -n dssi-amsynth-mao
%{_libdir}/dssi/*
%{_datadir}/appdata/dssi-amsynth-plugin.metainfo.xml

%files -n lv2-amsynth-mao
%{_libdir}/lv2/*
%{_datadir}/appdata/lv2-amsynth-plugin.metainfo.xml

%files -n vst-amsynth-mao
%{_libdir}/vst/*
%{_datadir}/appdata/vst-amsynth-plugin.metainfo.xml

%changelog
* Thu Nov 26 2026 Yann Collette <ycollette dot nospam at free.fr> 2.0.1-1
- rename package to amsynth-mao to avoid conflicting with Fedora's own
  amsynth/amsynth-data/lv2-amsynth-plugin packages during dnf upgrades
  (fixes audinux/fedora-spec#100)

* Sun Nov 22 2026 Yann Collette <ycollette dot nospam at free.fr> 2.0.1-3
- update to 2.0.1-3

* Sat Jul 11 2026 Yann Collette <ycollette dot nospam at free.fr> 2.0.0-3
- update to 2.0.0-3

* Thu May 02 2024 Yann Collette <ycollette dot nospam at free.fr> 1.13.4-3
- update to 1.13.4-3

* Mon Apr 15 2024 Yann Collette <ycollette dot nospam at free.fr> 1.13.3-3
- update to 1.13.3-3

* Sun Mar 12 2023 Yann Collette <ycollette dot nospam at free.fr> 1.13.2-3
- update to 1.13.2-3

* Tue Jan 24 2023 Yann Collette <ycollette dot nospam at free.fr> 1.13.1-3
- update to 1.13.1-3

* Sun Jul 17 2022 Yann Collette <ycollette dot nospam at free.fr> 1.13.0-3
- update to 1.13.0-3

* Sat Jan 08 2022 Yann Collette <ycollette dot nospam at free.fr> 1.12.4-3
- update to 1.12.4-3

* Sat Jan 01 2022 Yann Collette <ycollette dot nospam at free.fr> 1.12.3-3
- update to 1.12.3-3

* Fri Nov 05 2021 Yann Collette <ycollette dot nospam at free.fr> 1.12.2-3
- update to 1.12.2-3 - install desktop file

* Sat Nov 21 2020 Yann Collette <ycollette dot nospam at free.fr> 1.12.2-2
- update to 1.12.2-2

* Sat Nov 14 2020 Yann Collette <ycollette dot nospam at free.fr> 1.12.1-2
- update to 1.12.1-2

* Mon Nov 09 2020 Yann Collette <ycollette dot nospam at free.fr> 1.12.0-2
- update to 1.12.0-2

* Sun Sep 20 2020 Yann Collette <ycollette dot nospam at free.fr> 1.11.0-2
- update to 1.11.0-2

* Sat May 9 2020 Yann Collette <ycollette dot nospam at free.fr> 1.10.0-1
- update to 1.10.0-1

* Sun Apr 14 2019 Yann Collette <ycollette dot nospam at free.fr> 1.9.0-1
- update to 1.9.0-1

* Mon Oct 15 2018 Yann Collette <ycollette dot nospam at free.fr> 1.8.0-1
- update for Fedora 29

* Tue Oct 24 2017 Yann Collette <ycollette dot nospam at free.fr> 1.8.0-1
- update to 1.8.0-1

* Thu Jun 04 2015 Yann Collette <ycollette dot nospam at free.fr> 1.5.1-1
- updated to 1.5.1-1
- added a DSSI package
- added a LV2 package

* Mon Aug 06 2012 Martin Tarenskeen <m.tarenskeen at zonnet.nl> 1.3.1-1
- updated to 1.3.1
- removed old patches (now fixed upstream)
- small patch to include unistd.h in Config.cc
- dssi version included

* Tue Jan  2 2007 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.2.0-1
- updated to 1.2.0, fixed install target for skeleton files (they
  install in /usr/share instead of /usr/share/amsynth)

* Fri Nov 24 2006 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.1.0-0.4.cvs
- spec file tweaks, use separate desktop file

* Thu Aug 24 2006 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.1.0-0.3.cvs
- wrong group (typo: Application instead of Applications, thanks to jos
  for the tip)

* Fri Jul 14 2006 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.1.0-0.2.cvs
- added explicit gtkmm24 requires for gtkmm24, keeping the previous version
  allows amsynth to install but it does not run

* Mon Jun 19 2006 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.1.0-0.2.cvs
- added Planet CCRMA categories to desktop file

* Wed Jan 25 2006 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.1.0-0.1.cvs
- updated to 1.1.0, uses gtkmm2
- needs a cvs snapshot and a patch for the gtkmm include and signal.h include

* Fri Feb 18 2005 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.0.0-3
- do not install main executable suid root

* Fri Dec 24 2004 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.0.0-2
- use rpm optimization flags

* Mon Dec 20 2004 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu>
- spec file cleanup

* Sat May  8 2004 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu>
- added proper buildrequires

* Tue Mar  2 2004 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.0.0-1
- bumped epoch to 1 to transition from 1.0rc4 to 1.0.0 (darn...)

* Sun Feb 29 2004 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.0.0-1
- updated to 1.0.0

* Wed Nov 12 2003 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.0rc4-1
- added release tags, spec file tweaks
- added patch1 with defines for using old alsa API

* Sat Jul 26 2003 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.0rc4-1
- updated t0 1.0rc4

* Wed Apr  2 2003 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.0rc2-2
- rebuild for jack 0.66.3, added explicit requires for it

* Mon Jan 27 2003 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.0rc2-1
- added patch to make it compile on 7.3

* Sun Jan 26 2003 Fernando Lopez-Lezcano <nando at ccrma.stanford.edu> 1.0rc2-1
- Initial build.
