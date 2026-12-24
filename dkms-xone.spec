%global debug_package %{nil}
%global dkms_name xone

Name:       dkms-%{dkms_name}
Version:    0.6.0
Release:    1%{?dist}
Summary:    Linux kernel driver for Xbox One and Xbox Series X|S accessories
License:    GPLv2
URL:        https://github.com/dlundqvist/xone
BuildArch:  noarch

Source0:    %{url}/archive/v%{version}.tar.gz#/%{dkms_name}-%{version}.tar.gz

BuildRequires:  sed

Provides:   %{dkms_name}-kmod = %{?epoch:%{epoch}:}%{version}
Requires:   %{dkms_name}-kmod-common = %{?epoch:%{epoch}:}%{version}
Requires:   dkms
Requires(post): dkms
Requires(preun): dkms

%description
Linux kernel driver for Xbox One and Xbox Series X|S accessories.

%prep
%autosetup -p1 -n %{dkms_name}-%{version}

sed -i \
    -e 's|#VERSION#|%{version}|g' \
    -e 's|kernel/drivers/input/joystick|extra|g' \
    dkms.conf

# Dongle only, leave wired controllers to xpad:
sed -i -e 's/^XONE_WIRED ?= 1$/XONE_WIRED := 0/' Kbuild
wired=$(sed -n 's/^BUILT_MODULE_NAME\[\([0-9]*\)\]="xone_wired"$/\1/p' dkms.conf)
sed -i -e "/\[${wired:?}\]=/d" dkms.conf

find . -type f -name '*.c' -exec sed -i "s/#VERSION#/%{version}/" {} \;

%install
# Create empty tree:
mkdir -p %{buildroot}%{_usrsrc}/%{dkms_name}-%{version}/
cp -fr auth bus driver transport Kbuild dkms.conf %{buildroot}%{_usrsrc}/%{dkms_name}-%{version}/

%post
dkms add -m %{dkms_name} -v %{version} -q --rpm_safe_upgrade || :
# Rebuild and make available for the currently running kernel:
dkms build -m %{dkms_name} -v %{version} -q --force
dkms install -m %{dkms_name} -v %{version} -q --force

%preun
# Remove all versions from DKMS registry:
dkms remove -m %{dkms_name} -v %{version} -q --all --rpm_safe_upgrade || :

%files
%{_usrsrc}/%{dkms_name}-%{version}

%changelog
* Thu Dec 24 2026 Simone Caronni <negativo17@gmail.com> - 0.6.0-1
- Update to 0.6.0.
- Replace the wired removal patch with the upstream dongle only option.

* Mon Nov 30 2026 Simone Caronni <negativo17@gmail.com> - 0.5.8-3
- Require dkms for the scriptlets.

* Thu Jul 16 2026 Simone Caronni <negativo17@gmail.com> - 0.5.8-2
- Do not override xpad for wired use case.

* Tue Mar 17 2026 Simone Caronni <negativo17@gmail.com> - 0.5.8-1
- Update to 0.5.8.

* Sun Mar 01 2026 Simone Caronni <negativo17@gmail.com> - 0.5.7-1
- Update to 0.5.7.

* Wed Feb 25 2026 Simone Caronni <negativo17@gmail.com> - 0.5.6-1
- Update to 0.5.6.

* Thu Feb 05 2026 Simone Caronni <negativo17@gmail.com> - 0.5.5-1
- Update to 0.5.5.

* Mon Jan 26 2026 Simone Caronni <negativo17@gmail.com> - 0.5.4-1
- Update to 0.5.4.

* Mon Jan 12 2026 Simone Caronni <negativo17@gmail.com> - 0.5.2-1
- Update to 0.5.2.

* Mon Dec 15 2025 Simone Caronni <negativo17@gmail.com> - 0.5.0-1
- Update to 0.5.0.

* Sat Nov 15 2025 Simone Caronni <negativo17@gmail.com> - 0.4.11-1
- Update to 0.4.11.

* Tue Nov 11 2025 Simone Caronni <negativo17@gmail.com> - 0.4.10-1
- Update to 0.4.10.

* Sat Nov 08 2025 Simone Caronni <negativo17@gmail.com> - 0.4.9-1
- Update to 0.4.9.

* Wed Oct 08 2025 Simone Caronni <negativo17@gmail.com> - 0.4.8-2
- Fix modules not getting rebuilt when reinstalling package.
- Do not filter out as success module build steps.

* Tue Oct 07 2025 Simone Caronni <negativo17@gmail.com> - 0.4.8-1
- Update to 0.4.8.

* Tue Sep 09 2025 Simone Caronni <negativo17@gmail.com> - 0.4.5-1
- Update to 0.4.5.

* Tue Sep 02 2025 Simone Caronni <negativo17@gmail.com> - 0.4.4-1
- Update to 0.4.4.

* Wed Aug 20 2025 Simone Caronni <negativo17@gmail.com> - 0.4.3-1
- Update to 0.4.3.

* Sun Aug 10 2025 Simone Caronni <negativo17@gmail.com> - 0.4.2-1
- Update to 0.4.2.

* Sun Aug 03 2025 Simone Caronni <negativo17@gmail.com> - 0.4.1-1
- Update to 0.4.1.

* Fri Aug 01 2025 Simone Caronni <negativo17@gmail.com> - 0.3.5-1
- Update to 0.3.5.

* Tue May 20 2025 Simone Caronni <negativo17@gmail.com> - 0.3^20250502git197b160-18
- Drop weak modules configuration, it's already disabled in Fedora.

* Sat May 10 2025 Simone Caronni <negativo17@gmail.com> - 0.3^20250502git197b160-17
- Update to latest snapshot.

* Wed Dec 25 2024 Simone Caronni <negativo17@gmail.com> - 0.3^20241223git6b9d59a-16
- Switch to https://github.com/dlundqvist/xone fork.

* Wed Oct 16 2024 Simone Caronni <negativo17@gmail.com> - 0.3^20240425git29ec357-15
- Fix build on 6.11/6.12 kernels.
- Do not uninstall in preun scriptlet in case of an upgrade.

* Tue Sep 24 2024 Simone Caronni <negativo17@gmail.com> - 0.3^20240425git29ec357-14
- Use new packaging guidelines for snapshots.

* Tue Jun 25 2024 Simone Caronni <negativo17@gmail.com> - 0.3-13.20240425git29ec357
- Set appropriate version into modules.

* Mon Jun 24 2024 Simone Caronni <negativo17@gmail.com> - 0.3-12.20240425git29ec357
- Adjust path in DKMS configuration file.

* Mon Jun 24 2024 Simone Caronni <negativo17@gmail.com> - 0.3-11.20240425git29ec357
- Use bundled DKMS configuration file.

* Mon May 13 2024 Simone Caronni <negativo17@gmail.com> - 0.3-10.20240425git29ec357
- Update to latest snapshot.

* Wed Mar 13 2024 Simone Caronni <negativo17@gmail.com> - 0.3-9.20240310gite9a7291
- Update to the latest snapshot.

* Thu Feb 22 2024 Simone Caronni <negativo17@gmail.com> - 0.3-8.20240214gitab688dd
- Fix build.

* Sat Feb 17 2024 Simone Caronni <negativo17@gmail.com> - 0.3-7.20240214gitab688dd
- Update to latest snapshot.

* Mon Feb 12 2024 Simone Caronni <negativo17@gmail.com> - 0.3-6.20240211git2388401
- Update to latest snapshot.

* Tue Feb 06 2024 Simone Caronni <negativo17@gmail.com> - 0.3-5.20240127gitd93b4d5
- Update to latest snapshot.

* Tue Jan 23 2024 Simone Caronni <negativo17@gmail.com> - 0.3-4.20240118giteaa55d0
- Update to latest snapshot.

* Wed Jan 17 2024 Simone Caronni <negativo17@gmail.com> - 0.3-3.20240116gitaf5e344
- Update to latest snapshot.

* Sun Jun 04 2023 Simone Caronni <negativo17@gmail.com> - 0.3-2.20230517gitbbf0dcc
- Update to latest snapshot.

* Tue Aug 9 2022 Simone Caronni <negativo17@gmail.com> - 0.3-1
- First build.
